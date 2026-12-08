# 0009. Pointer le QR code vers le site, avec un suivi par carte

- Statut : Acceptée
- Date : 2026-11-16

## Contexte

Les cartes portent un QR code. Une carte imprimée ne se corrige pas. La boutique veut savoir quelle carte amène des visites.

## Décision

Le QR code pointe directement vers l'adresse officielle du site, sans service de redirection (acquis depuis le 2026-10-17). Chaque carte ajoute son paramètre `utm_source` : `carte-visite` ou `carte-colis`.

## Options écartées

- Un service de redirection tiers : raison non documentée.
- La même adresse sur les deux cartes : on ne distinguerait pas les scans.

## Conséquences

- Le rapport UTM d'Umami montre les visites par carte.
- La destination est figée à l'impression : un changement de domaine demande une réimpression ou une redirection côté site.

## Références

- [Carte d'expédition](../../ressources/cartes-expedition/README.md)
- Commits `987089b`, `6bc7a39`
