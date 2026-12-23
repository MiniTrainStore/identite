# 0013. Fixer les textes, la lisibilité et la production des deux cartes

- Statut : Acceptée
- Date : 2026-12-22

## Contexte

Une relecture des deux cartes a trouvé des textes trop petits ou en bleu ciel, des repères de coupe invisibles sur le bandeau marine, et des exports produits sans erreur avec une police de remplacement. Les cartes n'identifiaient pas l'entreprise. Or le nom doit porter la mention « EI » sur les documents professionnels (Code de commerce, article R526-27). Un document publicitaire doit aussi porter le SIREN, l'immatriculation et le lieu de l'entreprise. La clientèle est souvent âgée.

## Décision

Textes :

- La carte d'expédition dit merci en six langues et invite à écrire en cas de souci, de question ou d'avis. Le verso a quatre lignes d'écriture et n'a plus de signature.
- La carte de visite annonce « Trains miniatures HO d’occasion » et « Vérifiés avec soin avant la vente. ».
- La ligne des avis donne la note et la date : « 5/5 · plus de 1 500 avis sur leboncoin (nov. 2026) ». Cinq étoiles seules ne disent pas ce qu'elles signifient.
- L'e-mail des cartes reste `arnaud@minitrainstore.fr`.
- Les deux cartes portent « EI », le SIREN et l'adresse. La mention « RCS Rouen » ou « RNE » attend la confirmation du propriétaire (constante `REGISTRATION`).

Lisibilité :

- Aucun texte sous 5,5 pt. Le plus petit corps est de 5,7 pt.
- Aucun texte en bleu ciel. Montserrat Medium pour le texte courant. Z003 pour les titres de la carte d'expédition, Nimbus Roman Italic pour la devise de la carte de visite seulement.
- Le papier prend la couleur de page du site, `#faf7f2`.
- Sous 40 mm de large, le logo s'affiche sans « modélisme ferroviaire ».
- Le QR code garde une marge libre de 4 modules.

Production :

- Le script convertit les textes des SVG maîtres en tracés. `cairosvg` dessine en effet en Regular un texte de graisse 500, et remplace sans erreur une police absente.
- Chaque script s'arrête si une police manque.
- Les repères de coupe sont dans les marges blanches de la planche, au bout de chaque ligne de coupe.
- Le kit ZIP ne contient plus le README, qui renvoie à des fichiers du dépôt.

## Options écartées

- Une carte d'expédition qui commence par « Un souci à l’arrivée ? » : le propriétaire a choisi le recto qui garde le grand « Merci ! ».
- « Essayés sur circuit » : un article sous blister, une revue ou une pièce n'est pas essayé.
- L'identification sur une seule ligne de la carte d'expédition : elle mesure 83 mm à 5,5 pt, pour 85 mm de carte.
- L'identification au recto de la carte d'expédition : la place manque pour deux lignes.
- Des repères de coupe près des angles des cartes, avec un liseré clair : ils restent dans le fond perdu et sont plus difficiles à suivre à la règle.
- Des textes vivants avec la famille « Montserrat Medium » : le rendu dépend toujours des polices de la machine.

## Conséquences

- Les exports ne dépendent plus des polices pour le contenu des cartes. Seuls les titres des aperçus demandent DejaVu Sans.
- Inkscape ne sert plus. Cela remplace la dernière conséquence de la décision [0008](0008-composer-les-svg-maitres-par-script.md).
- Un nouveau relevé d'avis demande de changer le nombre et la date, puis de réimprimer.
- Les fichiers restent en couleurs RVB : une épreuve est nécessaire chez l'imprimeur.

## Références

- [`build_card_sources.py`](../../scripts/build_card_sources.py), [`generate_cards.py`](../../scripts/generate_cards.py)
- [Formalités sur les documents de l'entreprise](https://entreprendre.service-public.gouv.fr/vosdroits/F36008)
