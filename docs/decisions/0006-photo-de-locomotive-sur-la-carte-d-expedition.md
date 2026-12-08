# 0006. Mettre une photo de locomotive sur la carte d'expédition

- Statut : Remplacée par [0007](0007-systeme-graphique-commun-aligne-sur-le-site.md)
- Date : 2026-10-18

## Contexte

Le recto de la carte d'expédition avait une illustration ferroviaire dessinée en SVG.

## Décision

Le recto reçoit une photographie discrète de locomotive, stockée comme image bitmap.

## Options écartées

- Garder l'illustration dessinée : raison non documentée.

## Conséquences

- La carte n'est plus entièrement vectorielle.
- La photo a demandé des corrections : qualité d'impression et distance avec les coordonnées.

## Références

- Commits `f7bca65`, `b22ace9`, `e9c0560`, `ab3ae5a`
