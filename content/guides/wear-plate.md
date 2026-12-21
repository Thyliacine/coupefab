---
id: wear-plate
hub: materials
order: 12
nav: Tôle anti-abrasion : Hardox, AR400 | Wear plate: Hardox, AR400
kicker: Matériaux · plaque d’usure | Materials · wear plate
level: intermediaire
schema: HowTo
status: brouillon
tags: wear plate, hardox, ar400, ar450, abrasion, anti-abrasion, plaque d'usure, bending, welding, plasma, oxyfuel, waterjet
related: plasma-cutting, oxyfuel, waterjet, weld-prep, press-brake, fiber-laser, heat-treatment, mild-steel
fr_slug: tole-anti-abrasion-hardox-ar400
en_slug: wear-plate-hardox-ar400
fr_title: Tôle anti-abrasion : couper, plier et souder le Hardox et l’AR400
en_title: Wear plate: cutting, bending and welding Hardox and AR400
fr_desc: Hardox et AR400 : coupe plasma, laser, oxycoupage ou jet d’eau, pliage et soudage. Chiffres des brochures SSAB, pas une charte pour toutes les plaques « AR ».
en_desc: Hardox and AR400: plasma, laser, oxyfuel or waterjet, bending and welding. Figures from SSAB brochures, not a chart for every plate sold as AR.
reviewed: 2026-12-21
published: 2026-12-21
---
=== fr
> [!NOTE] **Brouillon — à valider par Michaël.** Les chiffres viennent des brochures SSAB citées (consultées le 21 décembre 2026). Ils décrivent le **Hardox**, pas toutes les plaques vendues « AR400 ».

Sur un bon de commande au Québec, « AR400 » veut souvent dire « une plaque d’usure autour de 400 Brinell ». Ce n’est pas un grade CSA G40.21, et ce n’est pas automatiquement du Hardox 400. Hardox est une marque de SSAB. Une plaque d’un autre laminoir a sa propre fiche : ne recopiez pas les tableaux ci-dessous sur un autre nom. Pour l’acier de construction (A36, 44W), voir [[mild-steel]].

## Module 1 — Ce que « 400 » veut dire chez SSAB

La fiche produit 151en (15 août 2023) donne au Hardox 400 une dureté nominale de **400 HBW**, garantie **370 à 430 HBW** selon EN ISO 6506-1, mesurée sur une surface fraisée sous la peau. La plaque va de 4,0 à 130 mm, la tôle de 2,0 à 8,0 mm. La limite élastique typique indiquée est 1 100 MPa, **non garantie**. La plaque est trempée à cœur : la dureté minimale à cœur est 90 % de la dureté minimale garantie.

En dessous de 2,5 mm, SSAB ne garantit pas l’essai Brinell : la valeur du tableau est une conversion de la résistance à la traction (fiche 2067).

## Module 2 — Couper : plasma, laser, oxycoupage, jet d’eau

La brochure *Cutting Hardox* (106, anglais, V3, 2025) dit que les grades Hardox passent à l’oxycoupage, au plasma, au laser, au jet d’eau abrasif et au sciage. Le cisaillement et le poinçonnage sont limités au Hardox 400 et au Hardox 450, jusqu’à **10 mm**.

Les gaz se choisissent comme pour un acier non allié ou faiblement allié jusqu’à 355 MPa de limite élastique. SSAB n’ajoute pas de recette de gaz. À épaisseur modérée, plusieurs grades se coupent avec les mêmes paramètres que l’acier doux. Il faut quand même adapter quand le risque de fissure d’hydrogène apparaît. Voir [[plasma-cutting]], [[fiber-laser]], [[oxyfuel]] et [[waterjet]].

| Procédé | Saignée | Zone affectée (ZAT) | Tolérance annoncée | Épaisseur |
|---|---|---|---|---|
| Oxycoupage (coupe à la flamme) | 2 à 5 mm | 4 à 10 mm | ± 2,0 mm | Minimum recommandé 10 mm ; jusqu’à 1 000 mm |
| Plasma | 2 à 6,5 mm | 2 à 5 mm | ± 1,0 mm | Surtout sous 50 mm, selon la machine |
| Laser | moins de 1 mm | 0,2 à 2 mm | ± 0,2 mm | Maximum d’environ 30 mm selon l’équipement ; le plus souvent sous 25 mm |
| Jet d’eau abrasif | — | aucune | — | Méthode à froid : pas de ZAT |

Ce tableau reprend les « caractéristiques générales » de la brochure, pas la capacité de votre table. L’oxycoupage met le plus de chaleur, puis le plasma, puis le laser. Monter la pression d’oxygène « parce que c’est dur » ne sert à rien : l’oxycoupage ne dépend pas de la dureté, et le Hardox est peu allié.

Au plasma, SSAB écrit qu’il n’y a pas de différence avec l’acier doux. Le préchauffage est moins souvent nécessaire qu’à l’oxycoupage. Exception : plaque épaisse coupée au plasma **avec l’oxygène comme gaz plasma** — le préchauffage ou le postchauffage peut être requis, avec les mêmes températures que le tableau d’oxycoupage ci-dessous.

Au laser, les paramètres normaux de l’épaisseur conviennent, y compris ceux de l’acier doux. Le préchauffage **nuit** au bord. Le primaire ralentit la coupe : on le vaporise d’abord, puis on coupe le contour à pleine vitesse.

## Module 3 — Fissures de bord et préchauffage

Une fissure de bord liée à l’hydrogène se voit entre **48 heures et plusieurs semaines** après la coupe. Le risque monte avec la dureté et l’épaisseur. Trois choses doivent être là en même temps : assez d’éléments d’alliage, des contraintes de traction, et de l’hydrogène. Un chanfrein fissure plus qu’un bord droit. Sauf le Hardox HiTuf et le Hardox HiTemp, tous les grades sont sensibles aux coins vifs, y compris au jet d’eau.

La brochure donne un risque relatif selon la taille de la pièce (200 mm de côté = 1, puis 10, 100, 1 000 et 5 000 en doublant le côté à chaque fois). Ce n’est pas une probabilité en pourcentage.

Pour limiter les fissures :

- Éviter les coins rentrants vifs ; préférer une forme douce.
- Sur un coin sortant, faire une boucle arrondie quand le parcours le permet.
- Si la coupe s’arrête pour la nuit, finir par une coupe franche qui enlève l’amorce de contrainte.
- Ne jamais remettre en stock une plaque qui garde un coin vif. Le Hardox 550, 600 et Extreme y sont particulièrement sensibles.
- À l’empilage du 550, du 600 et de l’Extreme, aligner les cales de bois d’une rangée sur l’autre (pas de flexion en trois points).

Le préchauffage aide à l’oxycoupage et au plasma à l’oxygène. Il n’est **pas** recommandé au laser, ni au plasma à l’azote : le bord en souffre. On mesure la température du côté opposé à la flamme de préchauffage, et on ne dépasse pas le maximum du grade.

Tableau 6 de la brochure, oxycoupage. Le plasma à l’oxygène reprend les mêmes températures. Seuls le Hardox 400 et le Hardox 450 sont recopiés ici, ce sont les grades qu’un atelier appelle souvent AR400 et AR450.

| Grade | Épaisseur | Préchauffage minimal | Maximum |
|---|---|---|---|
| Hardox 400 | moins de 45 mm | aucun | 225 °C |
| Hardox 400 | 45 à 59,9 mm | 100 °C | 225 °C |
| Hardox 400 | 60 à 80 mm | 150 °C | 225 °C |
| Hardox 400 | plus de 80 mm | 175 °C | 225 °C |
| Hardox 450 | moins de 40 mm | aucun | 225 °C |
| Hardox 450 | 40 à 49,9 mm | 100 °C | 225 °C |
| Hardox 450 | 50 à 69,9 mm | 150 °C | 225 °C |
| Hardox 450 | 70 mm et plus | 175 °C | 225 °C |

Les grades plus durs ont des seuils plus bas et, pour l’Extreme, SSAB recommande le jet d’eau. Le tableau complet est dans la brochure.

Le postchauffage se fait tout de suite, **au plus 60 minutes** après le début de la coupe. Au four, on ne dépasse pas le maximum du tableau ; la brochure donne au moins **5 minutes par millimètre** d’épaisseur (50 minutes pour 10 mm). Au chalumeau, le bord ne doit pas dépasser 700 °C, de préférence 300 à 500 °C : il commence à peine à rougir (rouge très sombre). Un rouge cerise vif est déjà trop chaud.

Ralentir l’oxycoupage réduit le risque, moins sûrement qu’un préchauffage. SSAB ne le garantit pas et ne l’applique pas au plasma. Les vitesses maximales sont au tableau 7 de la brochure : elles ne sont pas recopiées ici. Un refroidissement lent (pièces encore chaudes empilées sous une couverture isolante) aide aussi.

## Module 4 — Ne pas adoucir la pièce

La ZAT a deux zones. Vers 1 à 2 mm du bord, le métal a dépassé 900 °C puis s’est retrempé en refroidissant dans la plaque : il est plus dur que le métal de base. Juste derrière, une zone revenue est plus douce, et c’est là que la fissure d’hydrogène démarre. Le profil exact est un schéma dans la brochure, pas une dureté à reporter sur un certificat.

Pour l’oxycoupage de plaque de **30 mm et plus**, la brochure donne une règle : si deux coupes sont à moins de **200 mm**, toute la pièce peut perdre de la dureté. Sous 30 mm, des pièces plus petites restent possibles. Le contrôle simple : mesurer la température dès que la pièce est détachée, et rester sous le maximum du tableau 6.

Couper sous l’eau (plasma ou oxycoupage) limite l’adoucissement global et la déformation, mais une bande molle d’environ **5 à 10 mm** reste au bord : l’eau n’atteint pas le front de coupe. Le préchauffage n’est plus possible sous l’eau ; il reste le postchauffage et, à l’oxycoupage, une vitesse réduite.

Chauffer cette plaque comme un 4140 qui part au four, c’est la revenir. Voir [[heat-treatment]].

## Module 5 — Plier : pas la règle du 8×

La règle du V ≈ 8 × l’épaisseur, dans [[press-brake]], est écrite pour l’acier doux. Pour le Hardox, la brochure *Bending Hardox* (105, anglais, V3, copyright 2023) demande des ouvertures plus larges. Les tableaux 2 et 3 valent pour des matrices à rouleaux, frottement normal (sans lubrification), un seul pli à 90° après décharge. Placer le pli **perpendiculaire au sens du laminage** quand c’est possible : le rayon minimal est plus petit. Ébavurer et arrondir les bords cisaillés ou coupés à chaud. Le rayon d’entrée de matrice vaut au moins la moitié de l’épaisseur. L’outillage doit être plus dur que la plaque. Personne ne se tient devant la presse. Ne pas replier pour rattraper l’angle : un pli déjà fait enlève de la capacité de pliage. Ne pas poser le pli sur le marquage d’identification.

Rp/t est le rayon de poinçon divisé par l’épaisseur. W/t est l’ouverture de matrice divisée par l’épaisseur.

| Grade | Épaisseur | Rp/t min., travers au laminage | Rp/t min., dans le sens du laminage | W/t min. |
|---|---|---|---|---|
| Hardox 400 | moins de 8 mm | 2,5 | 3,0 | 12 |
| Hardox 400 | 8 à moins de 20 mm | 3,0 | 4,0 | 14 |
| Hardox 400 | 20 à moins de 50 mm | 4,0 | 5,0 | 16 |
| Hardox 450 | moins de 8 mm | 3,0 | 3,5 | 12 |
| Hardox 450 | 8 à moins de 20 mm | 3,5 | 4,5 | 14 |
| Hardox 450 | 20 mm et plus | 4,5 | 5,0 | 16 |

> [!EXAMPLE] **Plaque Hardox 400 de 10 mm, pli perpendiculaire au laminage** (tableau 2 : 8 ≤ t < 20).
> - Rayon de poinçon minimal : 3,0 × 10 = **30 mm**. Dans le sens du laminage : 4,0 × 10 = **40 mm**.
> - Ouverture de matrice minimale : 14 × 10 = **140 mm**.
> - Rayon d’entrée de matrice : au moins 10 / 2 = **5 mm**.

La force estimée (formule SSAB, vérifiée pour des plis à 90°, charge de pointe supposée à 120° d’ouverture, sans lubrification) :

P (tonnes métriques) = (b × t² × Rm) / ((W − Rd − Rp) × 9 800)

avec b, t, W, Rd et Rp en mm, et Rm en MPa. Les Rm du tableau 1 sont **typiques, pas pour le calcul de conception** : 1 250 MPa pour le Hardox 400, 1 400 MPa pour le Hardox 450. SSAB demande un essai.

> [!EXAMPLE] **1 m de pli, Hardox 400, 10 mm, les minimums ci-dessus** (Rd = 5 mm, Rp = 30 mm, W = 140 mm, Rm = 1 250 MPa).
> - P = (1 000 × 10² × 1 250) / ((140 − 5 − 30) × 9 800) = 125 000 000 / 1 029 000 ≈ **121 tonnes métriques**.
> - Comparer à la presse **et** à l’outillage. Ce n’est pas une charge de conception.

Sous 10 mm, si l’ouverture vaut environ 10 à 12 fois l’épaisseur, le retour élastique en degrés s’estime par Rm / 100. Pour le Hardox 400 : 1 250 / 100 = **12,5°**. C’est une estimation de la brochure, pas une mesure sur votre matrice. Au-delà, faire un essai.

## Module 6 — Souder sans inventer une procédure

Les dimensions du joint viennent de la procédure qualifiée de l’atelier (WPS), pas de cette page. Au Canada, la certification des entreprises relève de CSA W47.1 via le Bureau canadien de soudage, et la charpente de CSA W59. Voir [[weld-prep]]. La brochure *Welding of Hardox wear plate* (103, anglais, V5, 2024) donne les limites du fabricant pour éviter la fissure d’hydrogène et l’adoucissement. Ce n’est pas une WPS.

- Métal d’apport non allié ou faiblement allié : en général limite élastique d’au plus **500 MPa**. Jusqu’à 900 MPa seulement pour le Hardox 400 et 450 entre 0,7 et 6,0 mm. Les désignations AWS et EN sont au tableau 5 de la brochure (le « X » y est un caractère à compléter, pas une référence à commander telle quelle).
- Hydrogène : au plus **5 ml / 100 g** de métal déposé pour ces apports.
- Écartement : pas plus de **3 mm**.
- Départs et arrêts : de préférence à **50 à 100 mm** d’un coin.
- Pointages : au moins 50 mm de long ; plus courts acceptés jusqu’à 8 mm d’épaisseur. Les mêmes températures valent pour le pointage et la passe de fond.
- Deux épaisseurs du même grade : c’est la plus épaisse qui fixe le préchauffage. Deux métaux différents : c’est celui qui demande le plus.
- Apport de chaleur de 1,0 à 1,69 kJ/mm : ajouter **25 °C** au préchauffage recommandé. Sous 1,0 kJ/mm, SSAB renvoie à l’application WeldCalc plutôt qu’à un chiffre unique.
- Humidité élevée, ou atelier sous **5 °C** : ajouter 25 °C aux minimums des tableaux 4a et 4b.
- Température maximale entre passes, et plafond de préchauffage : **225 °C** pour le Hardox 400 et le Hardox 450 (tableau 3). L’Extreme est à 100 °C. HiTuf et HiTemp sont à 300 °C, avec une note jusqu’à environ 400 °C dans certains cas via WeldCalc.

Le préchauffage **minimal** selon l’épaisseur est un graphique (tableaux 4a et 4b), pas une colonne de chiffres. Il n’est pas recopié ici pour ne pas inventer une lecture de courbe. Ouvrir la brochure ou WeldCalc avant de régler le four ou la couverture chauffante. Un apport trop fort élargit la ZAT et use moins bien ; un apport très bas (t8/5 sous 3 secondes) peut nuire à la résilience.

## Démarche avant de couper

1. Lire la marque et le grade sur le certificat, pas seulement « AR400 » sur le bon.
2. Choisir le procédé selon l’épaisseur et la chaleur tolérée (tableau du module 2).
3. Si oxycoupage ou plasma à l’oxygène : appliquer le tableau 6 du grade, ou le postchauffage dans les 60 minutes.
4. Éviter les coins vifs et mesurer la température des petites pièces épaisses avant de les empiler.
5. Au pliage, prendre Rp/t et W/t du tableau 2, pas la règle du 8× de l’acier doux.
6. À la soudure, rester sous 225 °C entre passes pour le 400 et le 450, écartement d’au plus 3 mm, et suivre la WPS de l’atelier.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Commander « AR400 » sans marque | Autre chimie, autres rayons, autre préchauffage | Hardox 400, ou la fiche du laminoir réel |
| Même programme plasma que l’acier doux sur une plaque épaisse à l’oxygène | Fissure de bord des heures ou des semaines plus tard | Tableau 6, ou postchauffage |
| Préchauffer avant un laser | Bord moins beau | Pas de préchauffage au laser |
| Pli avec un V de 8× l’épaisseur | Fissure au pli | W/t de 12 à 16 selon le tableau 2 |
| Replier pour rattraper l’angle | Le deuxième pli casse | Prévoir le retour, un seul coup |
| Souder comme de l’acier doux, écartement large, sans préchauffage | Fissure d’hydrogène | Écartement ≤ 3 mm, températures de la brochure, WPS |
| Laisser un coin vif sur la retaille | Fissure différée dans la plaque en stock | Coupe franche avant de ranger |

## Liste de vérification

- [ ] Certificat : marque, grade, épaisseur (pas seulement « AR400 »)
- [ ] Procédé choisi selon l’épaisseur et la ZAT acceptable
- [ ] Préchauffage du tableau 6 si oxycoupage ou plasma à l’oxygène, pas au laser
- [ ] Coins vifs évités ; retaille sans amorce avant le stock
- [ ] Température de la pièce sous le maximum du grade
- [ ] Pli : sens du laminage, Rp/t, W/t, outillage plus dur que la plaque
- [ ] Soudure : WPS de l’atelier, écartement ≤ 3 mm, 225 °C max entre passes pour le 400 et le 450

## FAQ

### AR400 et Hardox 400, c’est la même plaque ?
Non. AR400 est le nom d’atelier pour une plaque d’usure autour de 400 Brinell. Hardox 400 est le grade SSAB, garantie 370 à 430 HBW sur la fiche 151en. Un autre laminoir publie sa propre fourchette.

### Faut-il changer les paramètres plasma ?
Sur une épaisseur modérée, SSAB dit d’utiliser les mêmes paramètres que l’acier doux. Le changement, c’est le préchauffage ou le postchauffage quand la plaque est épaisse et que le gaz plasma est l’oxygène, plus la surveillance des fissures après la coupe.

### Pourquoi la pièce a fissuré deux jours plus tard ?
C’est le délai décrit pour une fissure d’hydrogène au bord : de 48 heures à plusieurs semaines. Le bord était peut-être déjà fissuré à cœur avant que la fissure sorte.

### Peut-on percer et usiner le Hardox ?
Oui, mais les avances et les outils sont dans la brochure d’usinage SSAB, pas ici. Aucune vitesse n’est inventée sur cette page.

## À valider en atelier (Michaël)

- Les marques réellement stockées (Hardox, ou un AR400 d’un autre laminoir) et les épaisseurs courantes.
- Si la table plasma coupe à l’oxygène ou à l’azote : le préchauffage ne s’applique pas de la même façon.
- Le tonnage réel de la presse et de l’outillage devant l’exemple à 121 tonnes.

## Sources

- [SSAB — Cutting Hardox wear plate, brochure 106, anglais, V3, 2025 (PDF)](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf), consulté le 21 décembre 2026.
- [SSAB — Bending Hardox wear plate, brochure 105, anglais, V3, copyright 2023 (PDF)](https://www.ssab.com/en/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf), consulté le 21 décembre 2026.
- [SSAB — Welding of Hardox wear plate, brochure 103, anglais, V5, 2024 (PDF)](https://www.ssab.com/-/media/files/en/hardox/hardox-welding-103env52024.pdf), consulté le 21 décembre 2026.
- [SSAB — Hardox 400, fiche produit 151en, 15 août 2023](https://www.ssab.com/en/brands-and-products/hardox/product-program/400) (370–430 HBW, EN ISO 6506-1), consulté le 21 décembre 2026.
- [SSAB — Téléchargements Hardox (coupage, pliage, soudage, usinage)](https://www.ssab.com/en/brands-and-products/hardox/download), consulté le 21 décembre 2026.

=== en
> [!NOTE] **Draft — for Michaël to review.** The figures come from the SSAB brochures cited (consulted December 21, 2026). They describe **Hardox**, not every plate sold as “AR400.”

On a Quebec purchase order, “AR400” often means “wear plate around 400 Brinell.” It is not a CSA G40.21 grade, and it is not automatically Hardox 400. Hardox is an SSAB trademark. Plate from another mill has its own data sheet: do not copy the tables below onto another name. For structural steel (A36, 44W), see [[mild-steel]].

## Module 1 — What “400” means at SSAB

Data sheet 151en (August 15, 2023) gives Hardox 400 a nominal hardness of **400 HBW**, guaranteed **370 to 430 HBW** to EN ISO 6506-1, measured on a milled surface below the skin. Plate runs from 4.0 to 130 mm, sheet from 2.0 to 8.0 mm. The typical yield strength shown is 1,100 MPa, **not guaranteed**. The plate is through-hardened: minimum core hardness is 90% of the guaranteed minimum hardness.

Below 2.5 mm, SSAB does not guarantee a Brinell test: the tabulated value is converted from tensile strength (data sheet 2067).

## Module 2 — Cutting: plasma, laser, oxyfuel, waterjet

The *Cutting Hardox* brochure (106, English, V3, 2025) says Hardox grades can be oxyfuel cut, plasma cut, laser cut, abrasive-waterjet cut and sawn. Shearing and punching are limited to Hardox 400 and Hardox 450, up to **10 mm**.

Gases are chosen as for unalloyed or low-alloy steel up to 355 MPa yield. SSAB adds no further gas recipe. At moderate thickness, many grades cut with the same parameters as mild steel. You still have to adapt when hydrogen cracking is a risk. See [[plasma-cutting]], [[fiber-laser]], [[oxyfuel]] and [[waterjet]].

| Process | Kerf | Heat-affected zone | Stated tolerance | Thickness |
|---|---|---|---|---|
| Oxyfuel (flame cutting) | 2 to 5 mm | 4 to 10 mm | ± 2.0 mm | Recommended minimum 10 mm; up to 1,000 mm |
| Plasma | 2 to 6.5 mm | 2 to 5 mm | ± 1.0 mm | Mainly under 50 mm, depending on the machine |
| Laser | under 1 mm | 0.2 to 2 mm | ± 0.2 mm | About 30 mm maximum depending on the equipment; most often under 25 mm |
| Abrasive waterjet | — | none | — | Cold process: no HAZ |

This table is the brochure’s “general features,” not your table’s capacity. Oxyfuel puts in the most heat, then plasma, then laser. Raising the oxygen pressure “because it’s hard” does nothing: oxyfuel does not depend on hardness, and Hardox is leanly alloyed.

For plasma, SSAB writes that there is no difference from mild steel. Preheat is needed less often than for oxyfuel. Exception: thick plate cut with **oxygen as the plasma gas** — preheat or postheat may be required, at the same temperatures as the oxyfuel table below.

For laser, normal parameters for the thickness are fine, including mild-steel parameters. Preheat **hurts** the edge. Primer slows the cut: vaporize it first, then cut the contour at full speed.

## Module 3 — Cut-edge cracks and preheat

A hydrogen cut-edge crack shows up between **48 hours and several weeks** after cutting. Risk rises with hardness and thickness. Three things have to be present together: enough alloy, tensile stress, and hydrogen. A bevel cracks more readily than a square edge. Except Hardox HiTuf and Hardox HiTemp, every grade is sensitive to sharp corners, including with waterjet.

The brochure gives a relative risk by part size (200 mm square = 1, then 10, 100, 1,000 and 5,000 as the side doubles). That is not a percent probability.

To limit cracks:

- Avoid sharp inside corners; use a smooth shape.
- On an outside corner, make a rounded loop when the path allows.
- If cutting stops overnight, finish with a clean cut that removes the stress raiser.
- Never return a plate to stock with a sharp corner left on it. Hardox 550, 600 and Extreme are especially sensitive.
- When stacking 550, 600 and Extreme, line the wood dunnage up from row to row (no three-point bending).

Preheat helps oxyfuel and oxygen plasma. It is **not** recommended for laser, or for nitrogen plasma: the edge suffers. Measure temperature on the side opposite the preheat flame, and do not pass the grade’s maximum.

Table 6 of the brochure, for oxyfuel. Oxygen plasma uses the same temperatures. Only Hardox 400 and Hardox 450 are copied here; those are the grades a shop often calls AR400 and AR450.

| Grade | Thickness | Minimum preheat | Maximum |
|---|---|---|---|
| Hardox 400 | under 45 mm | none | 225 °C |
| Hardox 400 | 45 to 59.9 mm | 100 °C | 225 °C |
| Hardox 400 | 60 to 80 mm | 150 °C | 225 °C |
| Hardox 400 | over 80 mm | 175 °C | 225 °C |
| Hardox 450 | under 40 mm | none | 225 °C |
| Hardox 450 | 40 to 49.9 mm | 100 °C | 225 °C |
| Hardox 450 | 50 to 69.9 mm | 150 °C | 225 °C |
| Hardox 450 | 70 mm and up | 175 °C | 225 °C |

Harder grades have lower thresholds and, for Extreme, SSAB recommends waterjet. The full table is in the brochure.

Postheat is done immediately, **no more than 60 minutes** after cutting starts. In a furnace, do not exceed the table maximum; the brochure allows at least **5 minutes per millimetre** of thickness (50 minutes for 10 mm). With a torch, the edge must not exceed 700 °C, preferably 300 to 500 °C: it is just starting to glow (very dark red). Bright cherry red is already too hot.

Slowing oxyfuel reduces the risk, less reliably than preheat. SSAB does not guarantee it and does not apply it to plasma. Maximum speeds are in Table 7 of the brochure and are not copied here. Slow cooling (parts stacked while still warm, under an insulating blanket) also helps.

## Module 4 — Don’t soften the part

The HAZ has two zones. About 1 to 2 mm from the edge, the metal went above 900 °C and then re-quenched as heat sank into the plate: it is harder than the parent metal. Just behind that, a tempered zone is softer, and that is where the hydrogen crack starts. The exact profile is a schematic in the brochure, not a hardness to write on a certificate.

For oxyfuel on plate **30 mm and thicker**, the brochure’s rule is: if two cuts are less than **200 mm** apart, the whole part can lose hardness. Under 30 mm, smaller parts can still be cut. The simple check: measure the temperature as soon as the part is free, and stay under the Table 6 maximum.

Cutting under water (plasma or oxyfuel) limits overall softening and distortion, but a soft band about **5 to 10 mm** wide remains at the edge: water never reaches the cut front. Preheat is not available under water; postheat remains and, for oxyfuel, a reduced speed.

Heating this plate the way you would send 4140 to a furnace tempers it. See [[heat-treatment]].

## Module 5 — Bending: not the 8× rule

The V ≈ 8 × thickness rule in [[press-brake]] is written for mild steel. For Hardox, the *Bending Hardox* brochure (105, English, V3, copyright 2023) asks for wider openings. Tables 2 and 3 are for dies with rolls, normal friction (no lubrication), one bend to 90° after unloading. Put the bend **across the rolling direction** when you can: the minimum radius is smaller. Deburr and round sheared or thermally cut edges. Die edge radius is at least half the thickness. Tooling has to be harder than the plate. Nobody stands in front of the brake. Do not rebend to chase the angle: a bend already made uses up bendability. Do not put the bend line on the identity stamp.

Rp/t is punch radius divided by thickness. W/t is die opening divided by thickness.

| Grade | Thickness | Min. Rp/t, across the rolling direction | Min. Rp/t, along the rolling direction | Min. W/t |
|---|---|---|---|---|
| Hardox 400 | under 8 mm | 2.5 | 3.0 | 12 |
| Hardox 400 | 8 to under 20 mm | 3.0 | 4.0 | 14 |
| Hardox 400 | 20 to under 50 mm | 4.0 | 5.0 | 16 |
| Hardox 450 | under 8 mm | 3.0 | 3.5 | 12 |
| Hardox 450 | 8 to under 20 mm | 3.5 | 4.5 | 14 |
| Hardox 450 | 20 mm and up | 4.5 | 5.0 | 16 |

> [!EXAMPLE] **10 mm Hardox 400 plate, bend across the rolling direction** (Table 2: 8 ≤ t < 20).
> - Minimum punch radius: 3.0 × 10 = **30 mm**. Along the rolling direction: 4.0 × 10 = **40 mm**.
> - Minimum die opening: 14 × 10 = **140 mm**.
> - Die edge radius: at least 10 / 2 = **5 mm**.

Estimated force (SSAB formula, verified for 90° bends, peak load assumed at a 120° opening angle, no lubrication):

P (metric tons) = (b × t² × Rm) / ((W − Rd − Rp) × 9,800)

with b, t, W, Rd and Rp in mm, and Rm in MPa. The Table 1 Rm values are **typical, not for design**: 1,250 MPa for Hardox 400, 1,400 MPa for Hardox 450. SSAB asks for a trial.

> [!EXAMPLE] **1 m of bend, Hardox 400, 10 mm, the minimums above** (Rd = 5 mm, Rp = 30 mm, W = 140 mm, Rm = 1,250 MPa).
> - P = (1,000 × 10² × 1,250) / ((140 − 5 − 30) × 9,800) = 125,000,000 / 1,029,000 ≈ **121 metric tons**.
> - Compare that with the brake **and** the tooling. It is not a structural design load.

Under 10 mm, if the opening is about 10 to 12 times the thickness, springback in degrees is estimated as Rm / 100. For Hardox 400: 1,250 / 100 = **12.5°**. That is the brochure’s estimate, not a reading off your die. Above that thickness, run a trial.

## Module 6 — Welding without inventing a procedure

Joint dimensions come from the shop’s qualified procedure (WPS), not from this page. In Canada, company certification falls under CSA W47.1 through the Canadian Welding Bureau, and structural steel under CSA W59. See [[weld-prep]]. The *Welding of Hardox wear plate* brochure (103, English, V5, 2024) gives the maker’s limits for avoiding hydrogen cracks and softening. It is not a WPS.

- Unalloyed or low-alloy filler: generally a yield strength of at most **500 MPa**. Up to 900 MPa only for Hardox 400 and 450 from 0.7 to 6.0 mm. AWS and EN designations are in Table 5 of the brochure (the “X” there is a character to fill in, not a part number to order as written).
- Hydrogen: at most **5 ml / 100 g** of weld metal for those fillers.
- Root opening: no more than **3 mm**.
- Starts and stops: preferably **50 to 100 mm** from a corner.
- Tacks: at least 50 mm long; shorter tacks are allowed up to 8 mm thickness. The same temperatures apply to tacks and the root pass.
- Two thicknesses of the same grade: the thicker one sets the preheat. Two different metals: the one that needs more preheat sets it.
- Heat input of 1.0 to 1.69 kJ/mm: add **25 °C** to the recommended preheat. Under 1.0 kJ/mm, SSAB sends you to the WeldCalc app instead of a single number.
- High humidity, or a shop below **5 °C**: add 25 °C to the minimums in Tables 4a and 4b.
- Maximum interpass temperature, and the preheat ceiling: **225 °C** for Hardox 400 and Hardox 450 (Table 3). Extreme is 100 °C. HiTuf and HiTemp are 300 °C, with a note up to about 400 °C in some cases via WeldCalc.

The **minimum** preheat by thickness is a chart (Tables 4a and 4b), not a column of numbers. It is not copied here, so a curve is not misread. Open the brochure or WeldCalc before setting a furnace or a heating blanket. Too much heat input widens the HAZ and wears worse; a very low heat input (t8/5 under 3 seconds) can hurt toughness.

## Steps before you cut

1. Read the brand and grade on the certificate, not only “AR400” on the order.
2. Pick the process from thickness and how much heat you can accept (Module 2 table).
3. For oxyfuel or oxygen plasma: apply Table 6 for the grade, or postheat within 60 minutes.
4. Avoid sharp corners, and measure the temperature of small thick parts before stacking them.
5. For bending, take Rp/t and W/t from Table 2, not the mild-steel 8× rule.
6. For welding, stay at or under 225 °C interpass for 400 and 450, root opening of at most 3 mm, and follow the shop WPS.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Ordering “AR400” with no brand | Different chemistry, radii and preheat | Hardox 400, or the actual mill’s sheet |
| Same plasma program as mild steel on thick plate with oxygen | Cut-edge crack hours or weeks later | Table 6, or postheat |
| Preheating before a laser | Worse edge | No preheat for laser |
| Bending with a V of 8× thickness | Crack in the bend | W/t of 12 to 16 from Table 2 |
| Rebending to chase the angle | The second bend breaks | Allow for springback, one hit |
| Welding like mild steel, wide gap, no preheat | Hydrogen crack | Opening ≤ 3 mm, brochure temperatures, WPS |
| Leaving a sharp corner on the remnant | Delayed crack in plate in stock | Clean cut before you put it away |

## Checklist

- [ ] Certificate: brand, grade, thickness (not only “AR400”)
- [ ] Process chosen for the thickness and the HAZ you can accept
- [ ] Table 6 preheat for oxyfuel or oxygen plasma, not for laser
- [ ] Sharp corners avoided; remnant cleaned up before it goes back to stock
- [ ] Part temperature under the grade’s maximum
- [ ] Bend: rolling direction, Rp/t, W/t, tooling harder than the plate
- [ ] Weld: shop WPS, opening ≤ 3 mm, 225 °C max interpass for 400 and 450

## FAQ

### Are AR400 and Hardox 400 the same plate?
No. AR400 is the shop name for wear plate around 400 Brinell. Hardox 400 is the SSAB grade, guaranteed 370 to 430 HBW on data sheet 151en. Another mill publishes its own range.

### Do plasma parameters change?
At moderate thickness, SSAB says to use the same parameters as mild steel. What changes is preheat or postheat when the plate is thick and the plasma gas is oxygen, plus watching for cracks after the cut.

### Why did the part crack two days later?
That is the delay the brochure describes for a hydrogen cut-edge crack: from 48 hours to several weeks. The edge may already have been cracked inside before the crack reached the surface.

### Can Hardox be drilled and machined?
Yes, but feeds and tools are in SSAB’s machining brochure, not here. No speed is invented on this page.

## For Michaël to review

- The brands actually in stock (Hardox, or an AR400 from another mill) and the usual thicknesses.
- Whether the plasma table cuts on oxygen or nitrogen: preheat does not apply the same way.
- The real tonnage of the brake and the tooling against the 121-ton example.

## Sources

- [SSAB — Cutting Hardox wear plate, brochure 106, English, V3, 2025 (PDF)](https://www.ssab.com/-/media/files/en/hardox/cutting-recommendations-for-hardox-wear-plate-106env32025.pdf), consulted December 21, 2026.
- [SSAB — Bending Hardox wear plate, brochure 105, English, V3, copyright 2023 (PDF)](https://www.ssab.com/en/-/media/files/en/hardox/bending-hardox-wear-plate-105-en-v3-2024.pdf), consulted December 21, 2026.
- [SSAB — Welding of Hardox wear plate, brochure 103, English, V5, 2024 (PDF)](https://www.ssab.com/-/media/files/en/hardox/hardox-welding-103env52024.pdf), consulted December 21, 2026.
- [SSAB — Hardox 400, data sheet 151en, August 15, 2023](https://www.ssab.com/en/brands-and-products/hardox/product-program/400) (370–430 HBW, EN ISO 6506-1), consulted December 21, 2026.
- [SSAB — Hardox downloads (cutting, bending, welding, machining)](https://www.ssab.com/en/brands-and-products/hardox/download), consulted December 21, 2026.
