# Mini Train Store, carte de visite

Présenter la boutique et transmettre ses coordonnées, lors de rencontres, salons ou échanges.

![Aperçu recto verso](minitrainstore-apercu.png)

## Design

Même système graphique que la [carte d’expédition](../cartes-expedition/) : couleurs du site (marine `#133a57`, bleu `#31aadf`, fond `#faf7f2`), bandeau marine avec onglet bleu ciel, voie ferrée en pied de carte, Montserrat (police du site) pour les informations et Nimbus Roman Italic pour la devise. Le bleu ciel sert au logo et au décor, jamais au texte.

- **Recto** : logo, devise du site « Par un passionné, pour les passionnés. », cinq étoiles et « 5/5 · plus de 1 500 avis sur leboncoin (nov. 2026) », adresse du site, voie ferrée.
- **Verso** : « Trains miniatures HO d’occasion », « Vérifiés avec soin avant la vente. », « Locomotives, voitures, wagons, surtout Jouef. », puis « Arnaud ANNERAUD EI, fondateur », téléphone, e-mail et site à gauche, QR code « Voir la boutique » à droite, SIREN et adresse en pied de carte.

La date suit le nombre d’avis, car la carte sert plusieurs années. Le relevé est dans `storefront/content/avis.yml` du dépôt de la boutique.

## Fichiers

- [PDF d’impression recto verso](minitrainstore-impression.pdf) : format fini 85 × 55 mm, fond perdu de 3 mm de chaque côté ; pages de 91 × 61 mm et TrimBox au format fini.
- [Planche A4 recto-verso, 8 cartes par face](minitrainstore-planche-A4.pdf) ([aperçu](minitrainstore-planche-A4-apercu.png)) et [planche A4 simple face, 4 paires](minitrainstore-planche-A4-simple-face.pdf) ([aperçu](minitrainstore-planche-A4-simple-face-apercu.png)) : voir [Imprimer chez soi](#imprimer-chez-soi).
- SVG vectoriels avec textes en tracés : [recto](minitrainstore-recto.svg) et [verso](minitrainstore-verso.svg).
- [Sources avec textes éditables](sources-editables/).
- [Kit complet ZIP](minitrainstore-kit-carte.zip).
- [Consignes d’impression](LIRE-AVANT-IMPRESSION.txt).

## Imprimer chez un imprimeur

Demander un format fini de 85 × 55 mm, sans ajustement. Le fichier est en couleurs RVB et n’est pas certifié PDF/X : commander une épreuve avant le tirage. Suggestion : papier mat 300 à 350 g/m².

## Imprimer chez soi

Vérifier le grammage maximal de l’imprimante. Pour des paires à coller dos à dos, utiliser 160 à 200 g/m². Choisir le type de papier dans le pilote, imprimer à 100 %, puis couper à la règle et au cutter, en alignant la règle sur les repères. Ne pas couper les marges blanches : arrêter chaque coupe au bord des cartes, pour garder tous les repères jusqu'à la dernière coupe.

Le QR code pointe vers https://www.minitrainstore.fr/?utm_source=carte-visite (suivi des scans dans le rapport UTM d’Umami). Le choix des textes est dans la décision [0013](../../docs/decisions/0013-textes-et-mise-en-page-des-cartes.md).

## Modifier la carte

La mise en page est décrite dans [`scripts/build_card_sources.py`](../../scripts/build_card_sources.py) (positions en millimètres, couleurs et polices partagées avec la carte d’expédition). Voir [Reproduire les exports](../cartes-expedition/README.md#reproduire-les-exports).
