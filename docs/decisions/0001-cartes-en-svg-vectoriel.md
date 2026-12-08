# 0001. Livrer les cartes en SVG vectoriel avec des exports prêts à imprimer

- Statut : Acceptée
- Date : 2026-10-17

## Contexte

La boutique a besoin d'une carte à imprimer, avec son logo, ses couleurs et un QR code. Le fichier doit convenir à un imprimeur.

## Décision

Les cartes sont des SVG vectoriels au format fini de 85 × 55 mm, avec 3 mm de fond perdu de chaque côté. Le dépôt livre un PDF d'impression avec TrimBox, un aperçu PNG, des sources avec textes éditables et un kit ZIP.

## Options écartées

- Des images bitmap dans la carte : la première version vérifie leur absence dans le PDF et les SVG principaux. Raison non documentée.

## Conséquences

- Les SVG principaux de la carte de visite ont des textes convertis en tracés : l'imprimeur n'a besoin d'aucune police.
- Le PDF utilise les couleurs RVB du site. Il n'est pas certifié PDF/X : il faut confirmer le profil couleur avec l'imprimeur.

## Références

- [Carte de visite](../../ressources/cartes-de-visite/README.md)
- Commit `987089b`
