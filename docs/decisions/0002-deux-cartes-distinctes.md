# 0002. Faire deux cartes : visite et expédition

- Statut : Acceptée
- Date : 2026-10-17

## Contexte

La première carte servait à glisser un mot dans les colis. La boutique a aussi besoin de transmettre ses coordonnées lors de rencontres et de salons.

## Décision

Le dépôt a deux cartes, chacune dans son dossier : `cartes-de-visite/` pour présenter la boutique, `cartes-expedition/` pour remercier l'acheteur dans le colis.

## Options écartées

- Une seule carte pour les deux usages : raison non documentée.

## Conséquences

- Chaque carte a ses sources, ses exports et ses consignes d'impression.
- Les deux cartes peuvent diverger. La décision [0007](0007-systeme-graphique-commun-aligne-sur-le-site.md) leur donne ensuite un système graphique commun.

## Références

- [Carte de visite](../../ressources/cartes-de-visite/README.md), [carte d'expédition](../../ressources/cartes-expedition/README.md)
- Commit `39b04d3`
