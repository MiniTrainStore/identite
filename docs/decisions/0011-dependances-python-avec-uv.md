# 0011. Gérer les dépendances Python avec uv

- Statut : Acceptée
- Date : 2026-11-17

## Contexte

Les scripts dépendent de plusieurs paquets Python. Le poste local et la CI doivent utiliser les mêmes.

## Décision

`pyproject.toml` et `uv.lock` décrivent les dépendances. On lance chaque script avec `uv run`, et la CI avec `uv run --locked`.

## Options écartées

- Un fichier `scripts/requirements.txt` avec `pip` : raison non documentée.

## Conséquences

- Les versions sont verrouillées.
- uv est nécessaire. Les polices système restent à installer à part.

## Références

- [`pyproject.toml`](../../pyproject.toml)
- Commit `5500d9f`
