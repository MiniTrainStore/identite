# 0012. Tirer les dessins des rayons du code de la boutique

- Statut : Acceptée
- Date : 2026-11-17

## Contexte

Le dépôt avait des photos pour les rayons. Le site dessine désormais ses rayons au trait, avec une couleur de livrée par rayon.

## Décision

La source des dessins est le code du site (`boutique/storefront`). La commande `npm run export:category-art` écrit les SVG au trait et les tuiles dans `ressources/categories/`. On ne les retouche pas à la main.

## Options écartées

- Garder les photos des rayons : les dessins les remplacent. Raison non documentée.
- Tenir la source des dessins dans ce dépôt : raison non documentée.

## Conséquences

- Le site fait foi.
- La copie de ce dépôt ne suit le site qu'après un nouvel export, qui demande l'accès au dépôt privé. Au 2026-12-08, elle contient 11 rayons, et le site en a davantage.
- La CI ne régénère ni les dessins ni leur aperçu.

## Références

- [Dessins des rayons](../../ressources/categories/README.md)
- Nuancier : `docs/conception/11-interface.md` du dépôt privé [boutique](https://github.com/MiniTrainStore/boutique)
- Commits `a1928cd`, `94d60c5`, `dbe6592`
