# Mini Train Store, dessins des catégories

Un dessin au trait par rayon de la boutique, dans l'esprit des anciennes planches techniques de la SNCF, et une couleur de livrée par rayon (le code couleur du site).

![Tuiles](apercu.png)

| Rayon | Fichiers | Couleur |
| --- | --- | --- |
| Matériel roulant | [trait](materiel-roulant.svg), [tuile](materiel-roulant-tuile.svg) | Orange TGV Sud-Est `#f08c2e` (trait marine) |
| Locomotives | [trait](locomotives.svg), [tuile](locomotives-tuile.svg) | Rouge vermillon, BB 9200 « Capitole » `#c8372d` |
| Autorails | [trait](autorails.svg), [tuile](autorails-tuile.svg) | Rouge de l'autorail X 3800 « Picasso » `#8c1d35` |
| Voitures | [trait](voitures.svg), [tuile](voitures-tuile.svg) | Vert 301 des voitures UIC `#2f5d50` |
| Wagons | [trait](wagons.svg), [tuile](wagons-tuile.svg) | Brun wagon UIC `#7a4a2e` |
| Coffrets | [trait](coffrets.svg), [tuile](coffrets-tuile.svg) | Bleu CIWL des Wagons-Lits `#1f3f75` |
| Voie | [trait](voie.svg), [tuile](voie-tuile.svg) | Gris ballast `#6d665c` |
| Rails | [trait](rails.svg), [tuile](rails-tuile.svg) | Gris acier `#3f4a55` |
| Bifurcations | [trait](bifurcations.svg), [tuile](bifurcations-tuile.svg) | Jaune signal `#ebb92b` (trait marine) |
| Décor | [trait](decor.svg), [tuile](decor-tuile.svg) | Vert prairie `#4e7a3a` |
| Bâtiments | [trait](batiments.svg), [tuile](batiments-tuile.svg) | Rouge brique `#9c3d2b` |
| Conteneurs | [trait](conteneurs.svg), [tuile](conteneurs-tuile.svg) | Bleu conteneur `#6db3e0` (trait marine) |
| Personnages | [trait](personnages.svg), [tuile](personnages-tuile.svg) | Rose des trains Ouigo `#d1046c` |
| Véhicules | [trait](vehicules.svg), [tuile](vehicules-tuile.svg) | Vert amande `#b5d3b1` (trait marine) |
| Paysage | [trait](paysage.svg), [tuile](paysage-tuile.svg) | Beige sable `#c9a96a` (trait marine) |
| Signalisation | [trait](signalisation.svg), [tuile](signalisation-tuile.svg) | Violet du signal de manœuvre `#6046b0` |
| Pilotage | [trait](pilotage.svg), [tuile](pilotage-tuile.svg) | Prune `#9c407f` |
| Alimentations | [trait](alimentations.svg), [tuile](alimentations-tuile.svg) | Bleu pétrole `#155a6e` |
| Rétro-signalisation et digital | [trait](retro-signalisation-et-digital.svg), [tuile](retro-signalisation-et-digital-tuile.svg) | Vert écran `#8fc04a` (trait marine) |
| Pièces détachées | [trait](pieces-detachees.svg), [tuile](pieces-detachees-tuile.svg) | Noir châssis `#2d2d2d` |
| Documentation | [trait](revues.svg), [tuile](revues-tuile.svg) | Bleu des plans `#2b5f9e` |
| Catalogues | [trait](catalogues.svg), [tuile](catalogues-tuile.svg) | Encre turquoise `#59dac7` (trait marine) |
| Revues | [trait](magazines.svg), [tuile](magazines-tuile.svg) | Mauve `#e8b4fc` (trait marine) |
| Livres et manuels | [trait](livres.svg), [tuile](livres-tuile.svg) | Papier jauni `#fff0ad` (trait marine) |

- `<rayon>.svg` : le dessin seul, trait marine sur fond transparent (impression, documents). Le catalogue cache une partie de ses lignes derrière un aplat crème `#faf7f2`, la couleur du papier des cartes.
- `<rayon>-tuile.svg` : le dessin sur sa couleur de livrée, comme sur l'accueil du site.

## Régénérer

Les dessins vivent dans le code du site (`boutique/storefront/src/features/collections/category-art.tsx`) et les couleurs dans sa feuille de style. Ne pas retoucher ces SVG à la main : depuis `boutique/storefront`, lancer

```sh
npm run export:category-art
```

qui réécrit ce dossier, puis régénérer l'aperçu :

```sh
mkdir apercu-tuiles
for f in *-tuile.svg; do magick -background none -density 60 "$f" "apercu-tuiles/${f%.svg}.png"; done
montage -background none apercu-tuiles/*-tuile.png -tile 6x4 -geometry +4+4 apercu.png
rm -r apercu-tuiles
```
