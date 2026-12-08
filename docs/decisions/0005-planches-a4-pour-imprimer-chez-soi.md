# 0005. Fournir des planches A4 pour imprimer les cartes chez soi

- Statut : Acceptée
- Date : 2026-10-18

## Contexte

Le PDF à l'unité vise un imprimeur. Il faut aussi pouvoir imprimer quelques cartes avec une imprimante domestique, avec ou sans recto-verso.

## Décision

Les scripts produisent deux planches A4 avec traits de coupe : une planche recto-verso de 8 cartes par face, et une planche simple face de 4 paires recto et verso à assembler dos à dos. La carte de visite les reçoit aussi le 2026-11-16.

## Options écartées

- La seule planche recto-verso : elle exige une imprimante duplex.

## Conséquences

- Les cartes s'impriment à la maison, à 100 %.
- La planche simple face demande de découper et de coller chaque paire.
- Une imprimante domestique peut décaler les faces : il faut un essai sur papier ordinaire.

## Références

- [Mode d'emploi](../../ressources/cartes-expedition/README.md)
- [`generate_cards.py`](../../scripts/generate_cards.py)
- Commits `f831f10`, `d46c901`, `6bc7a39`
