# 0007. Donner aux deux cartes un système graphique commun, aligné sur le site

- Statut : Acceptée
- Date : 2026-11-16

## Contexte

Les deux cartes ont des styles différents. La boutique a une direction artistique pour son site.

## Décision

Les deux cartes partagent un système : marine, bleu ciel et fond papier du site, police Montserrat, bandeau marine avec onglet bleu ciel et voie ferrée en pied de carte. Nimbus Roman Italic et Z003 servent d'accents. La carte d'expédition est allégée, écrite à la première personne et sans photo.

Cette décision remplace [0006](0006-photo-de-locomotive-sur-la-carte-d-expedition.md).

## Options écartées

- Garder la photo de locomotive : la refonte allège le recto et le rend vectoriel. Raison non documentée au-delà.
- DejaVu Sans pour le texte courant, comme sur les premières cartes : Montserrat est la police du site.

## Conséquences

- Les cartes et le site se reconnaissent.
- La carte d'expédition redevient entièrement vectorielle.
- Un changement de couleur ou de police du site est à reporter dans les scripts.

## Références

- [Carte de visite](../../ressources/cartes-de-visite/README.md), [carte d'expédition](../../ressources/cartes-expedition/README.md)
- Palette de la boutique : `docs/conception/11-interface.md` du dépôt privé [boutique](https://github.com/MiniTrainStore/boutique)
- Commit `6bc7a39`
