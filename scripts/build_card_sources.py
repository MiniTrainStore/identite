#!/usr/bin/env python3
"""Compose the SVG masters of the business card and the shipping card.

Both cards share one graphic system (website colours and Montserrat font, navy
band with a sky tab, rail track, Nimbus Roman Italic / Z003 accents). Edit the
layout here, then run:

    uv run scripts/build_card_sources.py      # SVG masters
    uv run scripts/generate_cards.py          # PDF, A4 sheets, previews, ZIP

The main SVGs have their text converted to outlines, so every export looks the
same on any machine (cairosvg draws live text of weight 500 as Regular). The
SVGs in sources-editables keep live text. Positions are millimetres.

Needs Montserrat, Z003 and Nimbus Roman (Debian/Ubuntu: fonts-montserrat and
fonts-urw-base35), found with fc-match.
"""
from __future__ import annotations

from pathlib import Path
import math
import re
import sys
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import segno

from build_logo import Line, font_path

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "ressources"
LOGO = RESOURCES / "logo" / "minitrainstore-logo.svg"  # drawing spans 0..1050 x 0..213
LOGO_NAME_ONLY = RESOURCES / "logo" / "minitrainstore-logo-sans-signature.svg"
URL = "https://www.minitrainstore.fr/"
# One utm_source per card, so Umami's UTM report tells which card brings visits.
URL_BUSINESS = URL + "?utm_source=carte-visite"
URL_SHIPPING = URL + "?utm_source=carte-colis"
SITE = "minitrainstore.fr"
EMAIL = "arnaud@minitrainstore.fr"
PHONE = "06 06 43 83 44"
PHONE_INTERNATIONAL = "+33 6 06 43 83 44"

# Identification of the business (Code de commerce R526-27 and rules for
# advertising documents).
OWNER = "Arnaud ANNERAUD EI"
SIREN = "SIREN 394 965 867"
# "RCS Rouen" or "RNE", after the owner confirms it. The layout has room for it.
REGISTRATION = ""
ADDRESS = "9 route d’Houppeville, 76770 Le Houlme"

# Design tokens (millimetres, colours and font of the shop website).
NAVY = "#133a57"
SKY = "#31aadf"  # logo and decoration only, never text
PAPER = "#faf7f2"  # page colour of the shop
MUTED = "#4d6578"
RULE = "#cdd8dc"
WRITING_LINE = "#9db4c0"
SANS = "Montserrat,DejaVu Sans,Arial,sans-serif"  # font of minitrainstore.fr
SERIF_ITALIC = "Nimbus Roman,Times New Roman,serif"
SCRIPT = "Z003,URW Chancery L,cursive"
# (family, weight) -> installed font used for the outlines.
FONTS = {
    (SANS, "500"): ("Montserrat", "Medium"),
    (SANS, "700"): ("Montserrat", "Bold"),
    (SERIF_ITALIC, "400"): ("Nimbus Roman", "Italic"),
    (SCRIPT, "400"): ("Z003", "Medium Italic"),
}
W, H, BLEED = 85, 55, 3
MARGIN = 6
SMALL = 2.0  # 5.7 pt: the smallest text of the cards (never under 5.5 pt)
LOGO_TAGLINE_MIN = 40  # narrower, "modélisme ferroviaire" cannot be read

LOGO_W = 1050
outline = True  # False while the editable sources are written


def logo(x: float, y: float, width: float) -> str:
    tagline = width >= LOGO_TAGLINE_MIN
    source = LOGO if tagline else LOGO_NAME_ONLY
    paths = re.findall(r"<path [^>]+/>", source.read_text())
    scale = width / LOGO_W
    label = "MiniTrainStore, modélisme ferroviaire" if tagline else "MiniTrainStore"
    return (
        f'<g aria-label="{label}" '
        f'transform="translate({x:g} {y:g}) scale({scale:.6f})">'
        + "".join(paths) + "</g>"
    )


def logo_centered(y: float, width: float) -> str:
    return logo((W - width) / 2, y, width)


def qr(url: str, x: float, y: float, size: float) -> str:
    """QR code as a single vector path, modules only.

    The paper is the quiet zone: keep 4 modules (4/33 of `size`) free around it.
    """
    code = segno.make(url, error="m", micro=False)
    matrix = list(code.matrix_iter(scale=1, border=0))
    module = size / len(matrix)
    runs = []
    for row, line in enumerate(matrix):
        col = 0
        while col < len(line):
            if line[col]:
                start = col
                while col < len(line) and line[col]:
                    col += 1
                runs.append(f"M{start} {row}h{col - start}v1h{start - col}z")
            else:
                col += 1
    return (
        f'<path aria-label="QR code vers {url}" fill="{NAVY}" '
        f'transform="translate({x:g} {y:g}) scale({module:.6f})" '
        f'd="{"".join(runs)}"/>'
    )


def band() -> str:
    return (
        f'<rect x="-3" y="-3" width="91" height="5.1" fill="{NAVY}"/>'
        f'<rect x="{MARGIN}" y="2.1" width="15" height=".75" fill="{SKY}"/>'
    )


def on_paper(colour: str, share: float) -> str:
    """Solid equivalent of `colour` at opacity `share` over the paper."""
    channels = (
        round(int(colour[i:i + 2], 16) * share + int(PAPER[i:i + 2], 16) * (1 - share))
        for i in (1, 3, 5)
    )
    return "#" + "".join(f"{c:02x}" for c in channels)


def rails(y: float, strength: float = 1) -> str:
    """Straight track running into the bottom bleed: sky sleepers, navy rails."""
    sleepers = "".join(
        f"M{x:.2f} {y:g}v{H + BLEED - y:g}" for x in (-2.5 + 3.6 * i for i in range(26))
    )
    return (
        '<g fill="none">'
        f'<path d="{sleepers}" stroke="{on_paper(SKY, strength)}" stroke-width=".75"/>'
        f'<path d="M-3 {y + .8:g}H88M-3 {y + 2.4:g}H88" '
        f'stroke="{on_paper(NAVY, strength)}" stroke-width=".4"/></g>'
    )


def stars(cx: float, cy: float, radius: float, count: int = 5) -> str:
    """Row of five-pointed stars centred on (cx, cy)."""
    step = radius * 2.5
    shapes = []
    for i in range(count):
        x0 = cx + (i - (count - 1) / 2) * step
        points = []
        for k in range(10):
            r = radius if k % 2 == 0 else radius * .45
            angle = math.pi * (-.5 + k / 5)
            points.append(f"{x0 + r * math.cos(angle):.3f},{cy + r * math.sin(angle):.3f}")
        shapes.append("M" + "L".join(points) + "Z")
    return f'<path fill="{SKY}" d="{"".join(shapes)}"/>'


def sparks(cx: float, cy: float, gap: float, size: float = 1) -> str:
    """Little burst marks on both sides of a script title."""
    s = size
    left = (
        f"M{cx - gap:g} {cy - 2.4 * s:g}l{-2.1 * s:g} {-1.1 * s:g}"
        f"M{cx - gap:g} {cy:g}l{-2.4 * s:g} 0"
        f"M{cx - gap:g} {cy + 2.4 * s:g}l{-2.1 * s:g} {1.1 * s:g}"
    )
    right = (
        f"M{cx + gap:g} {cy - 2.4 * s:g}l{2.1 * s:g} {-1.1 * s:g}"
        f"M{cx + gap:g} {cy:g}l{2.4 * s:g} 0"
        f"M{cx + gap:g} {cy + 2.4 * s:g}l{2.1 * s:g} {1.1 * s:g}"
    )
    return (
        f'<path d="{left}{right}" fill="none" stroke="{SKY}" '
        f'stroke-width="{.55 * s:g}" stroke-linecap="round"/>'
    )


def font_line(content: str, family: str, weight: str) -> Line:
    name, style = FONTS[family, weight]
    return Line(content, style, family=name)


def layout_line(content: str, size: float, family: str, weight: str, spacing: float):
    """Shape one line: (font, [(glyph, x in font units)], width in mm)."""
    line = font_line(content, family, weight)
    glyphs = [(name, x) for name, _, x in line.glyphs(spacing * line.upem / size)]
    last, x = glyphs[-1]
    return line, glyphs, (x + line.font["hmtx"][last][0]) * size / line.upem


def text_width(content: str, size: float, weight: str = "500") -> float:
    return layout_line(content, size, SANS, weight, 0)[2]


def text(x, y, content, size, *, family=SANS, weight=None, fill=NAVY,
         anchor="start", spacing=0, style="normal") -> str:
    weight = weight or ("500" if family == SANS else "400")
    if outline:
        line, glyphs, width = layout_line(content, size, family, weight, spacing)
        scale = size / line.upem
        left = x - width * {"start": 0, "middle": .5, "end": 1}[anchor]
        glyph_set = line.font.getGlyphSet()
        pen = SVGPathPen(glyph_set, ntos=lambda v: f"{v:.3f}".rstrip("0").rstrip("."))
        for name, offset in glyphs:
            glyph_set[name].draw(TransformPen(
                pen, (scale, 0, 0, -scale, left + offset * scale, y)))
        return (f'<path aria-label="{escape(content)}" fill="{fill}" '
                f'd="{pen.getCommands()}"/>')
    attrs = [
        f'x="{x:g}"', f'y="{y:g}"', f'font-family="{family}"',
        f'font-size="{size:g}"', f'fill="{fill}"',
    ]
    if weight != "400":
        attrs.append(f'font-weight="{weight}"')
    if style != "normal":
        attrs.append(f'font-style="{style}"')
    if anchor != "start":
        attrs.append(f'text-anchor="{anchor}"')
    if spacing:
        attrs.append(f'letter-spacing="{spacing:g}"')
    return f"<text {' '.join(attrs)}>{escape(content)}</text>"


def svg(title: str, body: list[str]) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="85mm" height="55mm" '
        f'viewBox="0 0 85 55" role="img" aria-label="{title}">\n'
        f"<title>{title}</title>\n"
        f'<rect x="-3" y="-3" width="91" height="61" fill="{PAPER}"/>\n'
        + "\n".join(body) + "\n</svg>\n"
    )


# --- Carte de visite -------------------------------------------------------

def identification() -> str:
    return " ".join(filter(None, (SIREN, REGISTRATION)))


def business_recto() -> str:
    return svg("Mini Train Store, carte de visite, recto", [
        band(),
        logo_centered(8.4, 62),
        text(42.5, 28.6, "Par un passionné,", 4.3,
             family=SERIF_ITALIC, style="italic", anchor="middle"),
        text(42.5, 33.6, "pour les passionnés.", 4.3,
             family=SERIF_ITALIC, style="italic", anchor="middle"),
        stars(42.5, 38.2, 1.1),
        # The date stays with the number: the card stays in use for years.
        # Record: boutique/storefront/content/avis.yml.
        text(42.5, 42.4, "5/5 · plus de 1 500 avis sur leboncoin (nov. 2026)", 2.3,
             fill=MUTED, anchor="middle"),
        text(42.5, 47.9, SITE, 3.2, weight="700", anchor="middle",
             spacing=.12),
        rails(51.2),
    ])


def business_verso() -> str:
    qr_size, qr_x, qr_y = 17, W - MARGIN - 17, 27.2
    name_size = 3.2
    return svg("Mini Train Store, carte de visite, verso", [
        band(),
        text(MARGIN, 11.6, "Trains miniatures HO d’occasion", 4, weight="700"),
        text(MARGIN, 17.2, "Vérifiés avec soin avant la vente.", 2.8),
        text(MARGIN, 21.4, "Locomotives, voitures, wagons, surtout Jouef.",
             2.6, fill=MUTED),
        f'<path d="M{MARGIN} 25H{W - MARGIN}" stroke="{RULE}" '
        'stroke-width=".2"/>',
        text(MARGIN, 31.2, OWNER, name_size, weight="700"),
        text(MARGIN + text_width(OWNER, name_size, "700") + 1.2, 31.2,
             "fondateur", 2.4, fill=MUTED),
        text(MARGIN, 36.8, PHONE, 3.6, weight="700"),
        text(MARGIN, 41.8, EMAIL, 2.9),
        text(MARGIN, 46.4, SITE, 2.9, weight="700"),
        qr(URL_BUSINESS, qr_x, qr_y, qr_size),
        text(qr_x + qr_size / 2, 47.8, "Voir la boutique", SMALL,
             fill=MUTED, anchor="middle"),
        text(MARGIN, 51.1, f"{identification()} · {ADDRESS}", SMALL),
    ])


# --- Carte d'expédition ----------------------------------------------------

def shipping_recto() -> str:
    qr_size = 12.8
    qr_x, qr_y = W - MARGIN - qr_size, 35.1
    return svg("Mini Train Store, carte de remerciement, recto", [
        band(),
        logo_centered(5.4, 34),
        text(42.5, 22.6, "Merci !", 8.6, family=SCRIPT, style="italic",
             anchor="middle"),
        sparks(42.5, 19.2, 14.5, .85),
        text(42.5, 27.4, "Merci pour votre commande et votre confiance.",
             2.3, anchor="middle"),
        text(42.5, 31, "Thank you · Danke · Bedankt · Grazie · Gracias",
             2.05, fill=MUTED, anchor="middle"),
        f'<path d="M{MARGIN} 33.4H{W - MARGIN}" stroke="{RULE}" '
        'stroke-width=".2"/>',
        text(MARGIN, 38.4, "Un souci, une question, un avis ?", 2.6,
             weight="700"),
        text(MARGIN, 42.2, "Écrivez-moi, avec une photo si besoin.", 2.3),
        text(MARGIN, 46.6, EMAIL, 2.9, weight="700"),
        text(MARGIN, 50.8, PHONE_INTERNATIONAL, 2.9),
        qr(URL_SHIPPING, qr_x, qr_y, qr_size),
        # Wider than the QR code: aligned on the right margin.
        text(W - MARGIN, 51, "Voir la boutique", SMALL,
             fill=MUTED, anchor="end"),
    ])


def shipping_verso() -> str:
    lines = "".join(f"M{MARGIN} {y:g}H{W - MARGIN}"
                    for y in (23.2, 29.2, 35.2, 41.2))
    return svg("Mini Train Store, carte de remerciement, verso", [
        band(),
        logo_centered(5.4, 24),
        text(42.5, 16.4, "Un petit mot pour vous…", 4.4, family=SCRIPT,
             style="italic", anchor="middle"),
        sparks(42.5, 15, 23.5, .55),
        f'<path d="{lines}" fill="none" stroke="{WRITING_LINE}" '
        'stroke-width=".2"/>',
        # Two lines: in one line the identification does not fit on the card.
        text(42.5, 45.8, f"{OWNER} · {identification()}", SMALL,
             anchor="middle"),
        text(42.5, 48.3, ADDRESS, SMALL, anchor="middle"),
        rails(51.2, .5),
    ])


def warn_if_unregistered() -> None:
    """The law asks for the registration: say so while it is missing."""
    if not REGISTRATION:
        print("WARNING: REGISTRATION is empty in scripts/build_card_sources.py. "
              "The cards lack \"RCS Rouen\" or \"RNE\", which the law asks for. "
              "Do not order a print run before the owner confirms it.",
              file=sys.stderr)


def check_fonts() -> None:
    """Stop before anything is written if a font is missing."""
    for family, style in FONTS.values():
        font_path(style, family)


def main() -> None:
    global outline
    check_fonts()
    cards = {
        "cartes-de-visite": (business_recto, business_verso),
        "cartes-expedition": (shipping_recto, shipping_verso),
    }
    for folder, builders in cards.items():
        base = RESOURCES / folder
        editable = base / "sources-editables"
        editable.mkdir(exist_ok=True)
        for face, build in zip(("recto", "verso"), builders):
            name = f"minitrainstore-{face}.svg"
            outline = False
            (editable / name).write_text(build(), encoding="utf-8")
            outline = True
            (base / name).write_text(build(), encoding="utf-8")
    print("SVG masters written.")
    warn_if_unregistered()


if __name__ == "__main__":
    main()
