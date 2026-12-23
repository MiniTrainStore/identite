# Registre des décisions

Une ADR (« architecture decision record ») est un court fichier qui note une décision : le contexte, la décision, les options écartées et les conséquences. Ce dossier trace les décisions sur l'identité visuelle de Mini Train Store : logo, cartes, dessins des rayons et scripts qui les produisent. Pour en ajouter une : copier [le modèle](modele.md) sous le nom `NNNN-titre-court.md` avec le numéro suivant, remplir toutes les rubriques et ajouter une ligne au tableau. Le statut est « Acceptée », « Remplacée par NNNN » ou « Obsolète ». On ne réécrit pas une décision passée : si elle change, on écrit une nouvelle ADR et on modifie seulement le statut de l'ancienne.

Les décisions communes à plusieurs dépôts sont dans le [registre de l'espace de travail](https://github.com/MiniTrainStore/espace-de-travail/tree/main/docs/decisions).

| N° | Décision | Statut | Date |
| --- | --- | --- | --- |
| [0001](0001-cartes-en-svg-vectoriel.md) | Livrer les cartes en SVG vectoriel avec des exports prêts à imprimer | Acceptée | 2026-10-17 |
| [0002](0002-deux-cartes-distinctes.md) | Faire deux cartes : visite et expédition | Acceptée | 2026-10-17 |
| [0003](0003-verso-libre-pour-un-mot-manuscrit.md) | Garder le verso de la carte d'expédition pour un mot manuscrit | Acceptée | 2026-10-18 |
| [0004](0004-exports-regeneres-par-github-actions.md) | Régénérer et versionner les exports avec GitHub Actions | Acceptée | 2026-10-18 |
| [0005](0005-planches-a4-pour-imprimer-chez-soi.md) | Fournir des planches A4 pour imprimer les cartes chez soi | Acceptée | 2026-10-18 |
| [0006](0006-photo-de-locomotive-sur-la-carte-d-expedition.md) | Mettre une photo de locomotive sur la carte d'expédition | Remplacée par 0007 | 2026-10-18 |
| [0007](0007-systeme-graphique-commun-aligne-sur-le-site.md) | Donner aux deux cartes un système graphique commun, aligné sur le site | Acceptée | 2026-11-16 |
| [0008](0008-composer-les-svg-maitres-par-script.md) | Composer les SVG maîtres des cartes par script | Acceptée | 2026-11-16 |
| [0009](0009-qr-code-direct-avec-un-suivi-par-carte.md) | Pointer le QR code vers le site, avec un suivi par carte | Acceptée | 2026-11-16 |
| [0010](0010-logo-retrace-et-compose-par-script.md) | Retracer le logo en courbes et le composer par script | Acceptée | 2026-11-16 |
| [0011](0011-dependances-python-avec-uv.md) | Gérer les dépendances Python avec uv | Acceptée | 2026-11-17 |
| [0012](0012-dessins-des-rayons-venus-du-code-de-la-boutique.md) | Tirer les dessins des rayons du code de la boutique | Acceptée | 2026-11-17 |
| [0013](0013-textes-et-mise-en-page-des-cartes.md) | Fixer les textes, la lisibilité et la production des deux cartes | Acceptée | 2026-12-22 |
