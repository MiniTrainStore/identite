# 0010. Retracer le logo en courbes et le composer par script

- Statut : Acceptée
- Date : 2026-11-16

## Contexte

L'ancien tracé vectoriel, tiré du PNG d'origine, avait des marches d'escalier. Le logo doit se décliner sur plusieurs supports.

## Décision

La locomotive est retracée une fois en courbes lisses, sans changer le dessin. `scripts/build_logo.py` compose le logo avec les vrais contours Montserrat et produit les variantes : couleurs, une couleur, blanc, sur marine, symbole seul et icônes. Les icônes carrées et le favicon s'ajoutent le 2026-11-17.

## Options écartées

- Garder l'ancien tracé : ses marches d'escalier. Il est retiré le 2026-11-17.
- La locomotive entière dans le favicon : seul un cadrage sur l'avant du train reste lisible en 16 px.

## Conséquences

- Toutes les variantes viennent de `locomotive.svg`, à ne pas retoucher à la main.
- La génération demande la police Montserrat.
- Après un changement, il faut aussi relancer les scripts des cartes.

## Références

- [Logo](../../ressources/logo/README.md), [`build_logo.py`](../../scripts/build_logo.py)
- Commits `f7d3df4`, `587d1ed`, `179c289`, `69e01aa`
