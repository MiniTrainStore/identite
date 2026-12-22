# Mini Train Store, carte de remerciement pour les expéditions

Carte recto-verso à glisser dans les colis, en conservant le verso largement libre pour ajouter un message manuscrit.

![Aperçu recto-verso](minitrainstore-apercu.png)

## Design

Même système graphique que la [carte de visite](../cartes-de-visite/) : couleurs du site (marine `#133a57`, bleu `#31aadf`, fond `#faf7f2`), bandeau marine avec onglet bleu ciel, voie ferrée, Montserrat (police du site) pour les informations et Z003 pour les titres manuscrits. Palette réduite au marine et au bleu ciel du logo : le bleu ciel sert au logo et au décor, jamais au texte.

- **Recto** : logo sans « modélisme ferroviaire » (illisible à cette taille), grand « Merci ! », remerciement et « Thank you · Danke · Bedankt · Grazie · Gracias » ; sous un filet, « Un souci, une question, un avis ? », « Écrivez-moi, avec une photo si besoin. », e-mail et téléphone à gauche, **QR code** « Voir la boutique » vers https://www.minitrainstore.fr/?utm_source=carte-colis à droite (suivi des scans dans le rapport UTM d’Umami). Le texte est à la première personne, comme sur le site.
- **Verso** : petit logo, « Un petit mot pour vous… », quatre lignes pour écrire au stylo, identification de l’entreprise sur deux lignes et voie ferrée en couleurs claires en pied de carte.

## Fichiers

- [SVG du recto](minitrainstore-recto.svg) et [SVG du verso](minitrainstore-verso.svg) : entièrement vectoriels, textes en tracés.
- [Sources avec textes éditables](sources-editables/).
- **[Planche A4 simple face, 4 paires recto/verso](minitrainstore-planche-A4-simple-face.pdf)** : **1 page A4**, 4 lignes de 2 panneaux (recto à gauche, verso à droite), avec 3 mm de fond perdu et des repères de coupe. [Aperçu](minitrainstore-planche-A4-simple-face-apercu.png). **Recommandée sans imprimante recto-verso**.
- **[Planche A4 recto-verso, 8 cartes par face](minitrainstore-planche-A4.pdf)** : 2 pages A4 portrait (2 colonnes × 4 rangées) avec fonds perdus, traits de coupe et rectos/versos alignés géométriquement. [Aperçu](minitrainstore-planche-A4-apercu.png).
- [PDF d'impression recto-verso](minitrainstore-impression.pdf) : 2 pages, format fini **85 × 55 mm**, fond perdu de **3 mm** de chaque côté et TrimBox au format fini.
- [Aperçu recto-verso](minitrainstore-apercu.png).
- [Kit complet ZIP](minitrainstore-kit-carte.zip).
- [Consignes d'impression](LIRE-AVANT-IMPRESSION.txt).

**Polices** : les SVG principaux ont des textes en tracés et ne demandent aucune police. Les [sources éditables](sources-editables/) demandent Montserrat et Z003.

**Écriture** : papier mat non couché conseillé (300 à 350 g/m² chez un imprimeur), sans pelliculage ni vernis au verso. Le fond papier très clair reste compatible avec l'écriture ; faire un essai avec le stylo utilisé en boutique.

## Imprimer chez un imprimeur

Demander un format fini de 85 × 55 mm, sans ajustement. Le fichier est en couleurs RVB et n’est pas certifié PDF/X : commander une épreuve avant le tirage.

## Imprimer chez soi

Vérifier le grammage maximal de l’imprimante. Pour des paires à coller dos à dos, utiliser 160 à 200 g/m². Choisir le type de papier dans le pilote, imprimer à 100 %, puis couper à la règle et au cutter, en alignant la règle sur les repères. Ne pas couper les marges blanches : arrêter chaque coupe au bord des cartes, pour garder tous les repères jusqu'à la dernière coupe.

## Impression A4 simple face (sans imprimante recto-verso)

Imprimer **`minitrainstore-planche-A4-simple-face.pdf`** sur une seule face d'une feuille **A4 portrait, à 100 % / taille réelle**, sans mise à l'échelle. Chaque ligne contient un **recto à gauche** et un **verso à droite** : **4 paires par feuille**. Les repères dans les marges blanches indiquent où couper : poser la règle sur les deux repères d’une même ligne. Pour obtenir quatre cartes réellement recto-verso, découper les huit panneaux et **assembler chaque recto avec son verso dos à dos**, par exemple avec de l'adhésif double face. L'imprimante n'a pas besoin de gérer le duplex.

Vérifier un exemplaire imprimé avant la découpe en série : taille finale **85 × 55 mm par panneau**, marges imprimables et qualité du QR code.

## Variante pour imprimante recto-verso

Imprimer `minitrainstore-planche-A4.pdf` **à 100 % / taille réelle**, sur **papier A4 portrait**, en **recto-verso, retournement sur les bords longs**, sans option « ajuster à la page ». Page 1 = huit rectos ; page 2 = huit versos. Aligner la règle sur les repères pour couper (chaque carte finie mesure 85 × 55 mm). Ne pas couper les marges blanches : arrêter chaque coupe au bord des cartes, pour garder tous les repères jusqu'à la dernière coupe. Les fonds perdus occupent 3 mm tout autour.

Les deux faces utilisent exactement la même grille centrée, mais les imprimantes domestiques peuvent introduire un décalage entre les faces. **Faire d'abord un test sur papier ordinaire** pour confirmer le retournement, le sens et l'alignement avant un tirage sur papier épais.

## Reproduire les exports

Les deux cartes (visite et expédition) sont décrites dans [`scripts/build_card_sources.py`](../../scripts/build_card_sources.py) : positions en millimètres, couleurs, polices, logo ([`ressources/logo/`](../logo/)) et QR code généré. Modifier ce script plutôt que les SVG, puis :

```sh
uv run scripts/build_card_sources.py   # SVG maîtres des deux cartes
uv run scripts/generate_cards.py       # PDF, planches A4, aperçus et ZIP
```

Le script convertit les textes des SVG principaux en tracés. Il s’arrête si une police manque. Sous Debian/Ubuntu, installer `fonts-montserrat`, `fonts-dejavu-core` et `fonts-urw-base35`. La [GitHub Action](../../.github/workflows/card-assets.yml) régénère les exports des deux cartes après une modification des SVG, du logo, de `build_logo.py`, de `generate_cards.py`, de `build_board.py`, des dépendances ou du workflow. Une modification de `build_card_sources.py` ne la lance pas : exécuter ce script et valider les SVG.

La mention « RCS Rouen » ou « RNE » est la constante `REGISTRATION` du script. Elle est vide tant que le propriétaire ne l’a pas confirmée ; la mise en page lui réserve sa place.

Les QR codes pointent vers l'URL officielle avec un paramètre `utm_source` propre à chaque carte (`carte-visite`, `carte-colis`), sans service de redirection : le rapport UTM d'Umami indique quelle carte amène des visites.
