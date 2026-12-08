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
- La copie de ce dépôt ne suit le site qu'après un nouvel export, qui demande l'accès au dépôt privé. Elle peut donc contenir moins de rayons que le site.
- La CI ne régénère ni les dessins ni leur aperçu.

## Références

- [Dessins des rayons](../../ressources/categories/README.md)
- Nuancier : visible sur [minitrainstore.fr](https://www.minitrainstore.fr/)
- Commits `a1928cd`, `94d60c5`, `dbe6592`
