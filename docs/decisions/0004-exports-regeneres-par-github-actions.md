# 0004. Régénérer et versionner les exports avec GitHub Actions

- Statut : Acceptée
- Date : 2026-10-18

## Contexte

Chaque modification d'un SVG maître rend les PDF, les aperçus et les kits ZIP périmés. Le rendu dépend des polices installées.

## Décision

Un workflow GitHub Actions installe les polices, régénère les exports et les valide dans la branche par un commit. Le workflow couvre d'abord la carte d'expédition, puis les deux cartes (2026-11-16) et la planche d'identité (2026-11-17).

## Options écartées

- Générer les exports seulement à la main : raison non documentée.

## Conséquences

- Les fichiers prêts à imprimer sont dans le dépôt, sans installation à faire.
- On modifie les sources ou les scripts, jamais les exports.
- L'historique contient des fichiers binaires et des commits automatiques : après un `git push`, il faut un `git pull`.
- Le workflow lance `generate_cards.py` et `build_board.py`. Il ne lance ni `build_logo.py` ni `build_card_sources.py` : leurs sorties se produisent en local et se valident à la main.

## Références

- [Workflow](../../.github/workflows/card-assets.yml)
- Commits `7754c07`, `6bc7a39`, `33acd0e`, `69e01aa`
