#!/usr/bin/env python3
"""Regenerate print-ready exports of the business and shipping cards.

The SVG masters come from scripts/build_card_sources.py.

Run: uv run scripts/generate_cards.py
"""
from __future__ import annotations

from functools import lru_cache
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import cairosvg
from PIL import Image, ImageDraw, ImageFont
from pypdf import PageObject, PdfReader, PdfWriter
from pypdf.generic import (
    DecodedStreamObject,
    DictionaryObject,
    IndirectObject,
    NameObject,
    RectangleObject,
)

from build_card_sources import warn_if_unregistered
from build_logo import font_path

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "ressources" / "cartes-expedition"  # rebound per card in main()
MM_TO_PT = 72 / 25.4
FINISHED_WIDTH_MM = 85
FINISHED_HEIGHT_MM = 55
BLEED_MM = 3


def load_svg(face: str) -> bytes:
    path = CARDS / f"minitrainstore-{face}.svg"
    svg = path.read_bytes()
    # cairosvg silently substitutes a missing font or weight.
    if b"<text" in svg:
        raise SystemExit(
            f"{path.relative_to(ROOT)} has live text: "
            "run scripts/build_card_sources.py to convert it to outlines."
        )
    return svg


@lru_cache(maxsize=None)
def label_font(size: int) -> ImageFont.FreeTypeFont:
    """Font of the preview titles."""
    return ImageFont.truetype(font_path("Book", "DejaVu Sans"), size)


def svg_with_bleed(svg: bytes) -> bytes:
    """Expose the existing 3 mm bleed outside the finished SVG viewBox."""
    opening_tag = (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="91mm" height="61mm" viewBox="-3 -3 91 61">'
    )
    updated, count = re.subn(rb"<svg\b[^>]*>", opening_tag.encode(), svg, count=1)
    if count != 1:
        raise ValueError("SVG opening tag not found")
    return updated


def write_pdf() -> None:
    writer = PdfWriter()
    for face in ("recto", "verso"):
        pdf_page = cairosvg.svg2pdf(bytestring=svg_with_bleed(load_svg(face)))
        page = PdfReader(BytesIO(pdf_page)).pages[0]
        page.trimbox = RectangleObject(
            [
                BLEED_MM * MM_TO_PT,
                BLEED_MM * MM_TO_PT,
                (BLEED_MM + FINISHED_WIDTH_MM) * MM_TO_PT,
                (BLEED_MM + FINISHED_HEIGHT_MM) * MM_TO_PT,
            ]
        )
        writer.add_page(page)
    kind = "Carte de visite" if CARDS.name == "cartes-de-visite" else "Carte de remerciement"
    writer.add_metadata({"/Title": f"Mini Train Store | {kind}", "/Author": "Mini Train Store"})
    with (CARDS / "minitrainstore-impression.pdf").open("wb") as fp:
        writer.write(fp)



# A4 imposed sheets: 2 columns x 4 rows, with independent 3 mm bleed per card.
A4_WIDTH_MM = 210
A4_HEIGHT_MM = 297
A4_COLUMNS = 2
A4_ROWS = 4
SLOT_WIDTH_MM = FINISHED_WIDTH_MM + 2 * BLEED_MM
SLOT_HEIGHT_MM = FINISHED_HEIGHT_MM + 2 * BLEED_MM


def _a4_geometry() -> tuple[float, float]:
    margin_x = (A4_WIDTH_MM - A4_COLUMNS * SLOT_WIDTH_MM) / 2
    margin_y = (A4_HEIGHT_MM - A4_ROWS * SLOT_HEIGHT_MM) / 2
    if margin_x < 0 or margin_y < 0:
        raise ValueError("Card imposes outside an A4 sheet")
    return margin_x, margin_y


# Crop marks: 1 mm away from the outer bleed, 5 mm long.
MARK_GAP_MM = 1
MARK_LENGTH_MM = 5


def _crop_mark_segments() -> list[tuple[float, float, float, float]]:
    """One mark at both ends of every cut line, in the white sheet margins.

    A mark next to a card corner would lie on the bleed of this card or of its
    neighbour, where the navy band hides it. Lay a ruler from mark to mark.
    """
    margin_x, margin_y = _a4_geometry()
    cuts_x = [margin_x + column * SLOT_WIDTH_MM + offset
              for column in range(A4_COLUMNS)
              for offset in (BLEED_MM, BLEED_MM + FINISHED_WIDTH_MM)]
    cuts_y = [margin_y + row * SLOT_HEIGHT_MM + offset
              for row in range(A4_ROWS)
              for offset in (BLEED_MM, BLEED_MM + FINISHED_HEIGHT_MM)]

    def ends(margin: float, size: float):
        far = size - margin + MARK_GAP_MM
        return ((margin - MARK_GAP_MM - MARK_LENGTH_MM, margin - MARK_GAP_MM),
                (far, far + MARK_LENGTH_MM))

    return (
        [(x, y1, x, y2) for x in cuts_x for y1, y2 in ends(margin_y, A4_HEIGHT_MM)]
        + [(x1, y, x2, y) for y in cuts_y for x1, x2 in ends(margin_x, A4_WIDTH_MM)]
    )


def _crop_marks_pdf_page():
    paths = " ".join(
        f"M{x1:g} {y1:g}L{x2:g} {y2:g}"
        for x1, y1, x2, y2 in _crop_mark_segments()
    )
    overlay = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" '
        'viewBox="0 0 210 297"><path d="' + paths +
        '" fill="none" stroke="#485563" stroke-width="0.17"/></svg>'
    )
    return PdfReader(BytesIO(cairosvg.svg2pdf(bytestring=overlay.encode()))).pages[0]


def card_form(writer: PdfWriter, card: PageObject) -> IndirectObject:
    """Store a card page one time, as a form that the sheet draws many times."""
    form = DecodedStreamObject()
    form.set_data(card.get_contents().get_data())
    form = form.flate_encode()
    form.update({
        NameObject("/Type"): NameObject("/XObject"),
        NameObject("/Subtype"): NameObject("/Form"),
        NameObject("/BBox"): card.mediabox,
        NameObject("/Resources"): card["/Resources"].clone(writer),
    })
    return writer._add_object(form)


def impose(sheet: PageObject, placements: list[tuple[IndirectObject, float, float]]) -> None:
    """Draw each form with its lower left corner at (x, y), in millimetres."""
    names: dict[IndirectObject, str] = {}
    operators = []
    for form, x, y in placements:
        name = names.setdefault(form, f"/Card{len(names)}")
        operators.append(f"q 1 0 0 1 {x * MM_TO_PT:.4f} {y * MM_TO_PT:.4f} cm {name} Do Q")
    content = DecodedStreamObject()
    content.set_data("\n".join(operators).encode())
    sheet.replace_contents(content)
    sheet[NameObject("/Resources")] = DictionaryObject({
        NameObject("/XObject"): DictionaryObject(
            {NameObject(name): form for form, name in names.items()}
        ),
    })


def write_a4_sheet() -> None:
    """Two A4 portrait pages, eight cards on each, ready for long-edge duplex."""
    single_cards = PdfReader(CARDS / "minitrainstore-impression.pdf")
    if len(single_cards.pages) != 2:
        raise ValueError("Expected single-card PDF with recto and verso")
    margin_x, margin_y = _a4_geometry()
    writer = PdfWriter()
    marks = _crop_marks_pdf_page()
    for source in single_cards.pages:
        sheet = writer.add_blank_page(
            width=A4_WIDTH_MM * MM_TO_PT,
            height=A4_HEIGHT_MM * MM_TO_PT,
        )
        form = card_form(writer, source)
        impose(sheet, [
            (form,
             margin_x + column * SLOT_WIDTH_MM,
             A4_HEIGHT_MM - (margin_y + (row + 1) * SLOT_HEIGHT_MM))
            for row in range(A4_ROWS)
            for column in range(A4_COLUMNS)
        ])
        sheet.merge_page(marks)
        sheet.compress_content_streams()
    target = CARDS / "minitrainstore-planche-A4.pdf"
    with target.open("wb") as fp:
        writer.write(fp)
    verify = PdfReader(target)
    if len(verify.pages) != 2:
        raise AssertionError("The A4 print sheet must have two sides")
    for page in verify.pages:
        if (abs(float(page.mediabox.width) - A4_WIDTH_MM * MM_TO_PT) > 0.1
                or abs(float(page.mediabox.height) - A4_HEIGHT_MM * MM_TO_PT) > 0.1):
            raise AssertionError("The print sheet is not A4")



def write_a4_single_face_sheet() -> None:
    """Four recto + verso pairs on one A4 face, for a simplex printer.

    Each row contains a separate recto at left and verso at right.
    Cut the eight printed panels and join each pair back-to-back if
    a physical two-sided card is wanted.
    """
    cards = PdfReader(CARDS / "minitrainstore-impression.pdf")
    if len(cards.pages) != 2:
        raise ValueError("Expected one recto and one verso page")
    margin_x, margin_y = _a4_geometry()
    writer = PdfWriter()
    sheet = writer.add_blank_page(
        width=A4_WIDTH_MM * MM_TO_PT,
        height=A4_HEIGHT_MM * MM_TO_PT,
    )
    forms = [card_form(writer, face) for face in cards.pages]
    impose(sheet, [
        (form,
         margin_x + column * SLOT_WIDTH_MM,
         A4_HEIGHT_MM - (margin_y + (row + 1) * SLOT_HEIGHT_MM))
        for row in range(A4_ROWS)
        for column, form in enumerate(forms)
    ])
    sheet.merge_page(_crop_marks_pdf_page())
    sheet.compress_content_streams()
    output = CARDS / "minitrainstore-planche-A4-simple-face.pdf"
    with output.open("wb") as f:
        writer.write(f)
    check = PdfReader(output)
    if len(check.pages) != 1:
        raise AssertionError("Simplex A4 sheet must have exactly one page")
    page = check.pages[0]
    if (
        abs(float(page.mediabox.width) - A4_WIDTH_MM * MM_TO_PT) > 0.1
        or abs(float(page.mediabox.height) - A4_HEIGHT_MM * MM_TO_PT) > 0.1
    ):
        raise AssertionError("Simplex sheet is not A4")


def write_a4_single_face_preview() -> None:
    """Preview the four pairs on one sheet; unlike the PDF, it has a title."""
    density = 3
    page_w = A4_WIDTH_MM * density
    page_h = A4_HEIGHT_MM * density
    outer = 24
    header = 44
    canvas = Image.new(
        "RGB", (page_w + 2 * outer, page_h + header + outer), "#e7ebee"
    )
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((outer, header, outer + page_w, header + page_h), fill="white")
    font = label_font(17)
    draw.text(
        (outer, 10), "A4 simple face : 4 rectos et 4 versos",
        font=font, fill="#133a57",
    )
    margin_x, margin_y = _a4_geometry()
    cards = []
    for face in ("recto", "verso"):
        png = cairosvg.svg2png(
            bytestring=svg_with_bleed(load_svg(face)),
            output_width=round(SLOT_WIDTH_MM * density),
            output_height=round(SLOT_HEIGHT_MM * density),
        )
        cards.append(Image.open(BytesIO(png)).convert("RGB"))
    for row in range(A4_ROWS):
        for column, card in enumerate(cards):
            x = outer + round((margin_x + column * SLOT_WIDTH_MM) * density)
            y = header + round((margin_y + row * SLOT_HEIGHT_MM) * density)
            canvas.paste(card, (x, y))
    for x1, y1, x2, y2 in _crop_mark_segments():
        draw.line(
            (
                outer + round(x1 * density), header + round(y1 * density),
                outer + round(x2 * density), header + round(y2 * density),
            ),
            fill="#485563", width=1,
        )
    canvas.save(
        CARDS / "minitrainstore-planche-A4-simple-face-apercu.png",
        optimize=True,
    )

def write_a4_preview() -> None:
    """Side-by-side preview of the two imposed pages (not for printing)."""
    pixels_per_mm = 3
    page_w = A4_WIDTH_MM * pixels_per_mm
    page_h = A4_HEIGHT_MM * pixels_per_mm
    outer = 20
    gap = 32
    top = 40
    preview = Image.new(
        "RGB", (page_w * 2 + gap + outer * 2, page_h + top + outer),
        "#e7ebee",
    )
    draw = ImageDraw.Draw(preview)
    font = label_font(21)
    margin_x, margin_y = _a4_geometry()
    for face_index, face in enumerate(("recto", "verso")):
        offset_x = outer + face_index * (page_w + gap)
        offset_y = top
        draw.rectangle(
            (offset_x, offset_y, offset_x + page_w, offset_y + page_h),
            fill="white",
        )
        draw.text(
            (offset_x + 2, 8),
            "RECTO - 8 cartes" if face_index == 0 else "VERSO - 8 cartes",
            font=font, fill="#133a57",
        )
        img = Image.open(BytesIO(cairosvg.svg2png(
            bytestring=svg_with_bleed(load_svg(face)),
            output_width=int(SLOT_WIDTH_MM * pixels_per_mm),
            output_height=int(SLOT_HEIGHT_MM * pixels_per_mm),
        ))).convert("RGB")
        for row in range(A4_ROWS):
            for column in range(A4_COLUMNS):
                x = offset_x + round((margin_x + column * SLOT_WIDTH_MM) * pixels_per_mm)
                y = offset_y + round((margin_y + row * SLOT_HEIGHT_MM) * pixels_per_mm)
                preview.paste(img, (x, y))
        for x1, y1, x2, y2 in _crop_mark_segments():
            draw.line(
                (offset_x + round(x1 * pixels_per_mm),
                 offset_y + round(y1 * pixels_per_mm),
                 offset_x + round(x2 * pixels_per_mm),
                 offset_y + round(y2 * pixels_per_mm)),
                fill="#485563", width=1,
            )
    preview.save(CARDS / "minitrainstore-planche-A4-apercu.png", optimize=True)

PREVIEW_LABELS = {
    "cartes-de-visite": ("RECTO", "VERSO : contact et QR code"),
    "cartes-expedition": ("RECTO : merci et contact", "VERSO : message manuscrit"),
}


def write_preview() -> None:
    width, height, margin, gap, header = 1020, 660, 40, 50, 75
    canvas = Image.new(
        "RGB", (2 * width + gap + 2 * margin, height + header + margin), "#e6e9eb"
    )
    draw = ImageDraw.Draw(canvas)
    font = label_font(27)

    for i, (face, label) in enumerate(
        zip(("recto", "verso"), PREVIEW_LABELS[CARDS.name])
    ):
        x = margin + i * (width + gap)
        y = header
        png = cairosvg.svg2png(
            bytestring=load_svg(face), output_width=width, output_height=height
        )
        card = Image.open(BytesIO(png)).convert("RGB")
        canvas.paste(card, (x, y))
        draw.rectangle([x, y, x + width - 1, y + height - 1], outline="#b6c2ca", width=2)
        draw.text((x, 23), label, fill="#133a57", font=font)

    canvas.save(CARDS / "minitrainstore-apercu.png", optimize=True)


def write_zip() -> None:
    files = [
        "minitrainstore-recto.svg",
        "minitrainstore-verso.svg",
        "sources-editables/minitrainstore-recto.svg",
        "sources-editables/minitrainstore-verso.svg",
        "minitrainstore-impression.pdf",
        "minitrainstore-planche-A4.pdf",
        "minitrainstore-planche-A4-apercu.png",
        "minitrainstore-planche-A4-simple-face.pdf",
        "minitrainstore-planche-A4-simple-face-apercu.png",
        "minitrainstore-apercu.png",
        "LIRE-AVANT-IMPRESSION.txt",
    ]
    # Fixed timestamps: the archive only changes when its content does.
    with ZipFile(CARDS / "minitrainstore-kit-carte.zip", "w", ZIP_DEFLATED) as archive:
        for relative_path in files:
            info = ZipInfo(relative_path, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, (CARDS / relative_path).read_bytes())


def main() -> None:
    global CARDS
    label_font(17)  # stop before the first export if the font is missing
    for folder in PREVIEW_LABELS:
        CARDS = ROOT / "ressources" / folder
        generate()
    print("Created both cards: PDF, 8-up duplex and 4-pair simplex A4 sheets, previews and ZIP.")
    warn_if_unregistered()


def generate() -> None:
    write_pdf()
    write_a4_sheet()
    write_a4_preview()
    write_a4_single_face_sheet()
    write_a4_single_face_preview()
    write_preview()
    write_zip()


if __name__ == "__main__":
    main()
