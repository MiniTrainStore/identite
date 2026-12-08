# 0008. Composer les SVG maîtres des cartes par script

- Statut : Acceptée
- Date : 2026-11-16

## Contexte

Les deux cartes ont les mêmes couleurs, polices et éléments. Chaque SVG existait comme un fichier à retoucher séparément.

## Décision

`scripts/build_card_sources.py` décrit les deux cartes : positions en millimètres, couleurs, polices, logo et QR code. Il écrit les SVG maîtres. On modifie le script, pas les SVG.

## Options écartées

- Retoucher les SVG à la main : raison non documentée, hors le partage du système graphique.

## Conséquences

- Un réglage commun se fait à un seul endroit.
- Une retouche manuelle d'un SVG est perdue à l'exécution suivante.
- Les textes en tracés de la carte de visite demandent Inkscape.

## Références

- [`build_card_sources.py`](../../scripts/build_card_sources.py)
- Commit `6bc7a39`
