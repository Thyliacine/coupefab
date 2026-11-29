---
id: quoting
hub: shop
order: 20
nav: Soumission de pièces coupées | Quoting cut parts
kicker: Atelier · prix de revient | Shop · costing
level: intermediaire
schema: HowTo
prices: yes
tags: quoting, quote, costing, cost per part, machine hourly rate, cut length, pierce count, nesting utilization, material cost, setup, deburring, margin, laser, plasma
related: nesting, shop-rates-quebec, deburring, sheet-gauges
fr_slug: soumission-pieces-coupees
en_slug: quoting-cut-parts
fr_title: Soumissionner des pièces coupées au laser ou au plasma : méthode de calcul complète
en_title: Quoting laser and plasma cut parts: a complete costing method
fr_desc: Matière avec taux d’utilisation réel, temps de coupe (longueur + perçages), taux horaire machine, consommables, mise en course, ébavurage, pliage et marge : la méthode pas à pas avec une feuille de calcul type, sans chiffres inventés.
en_desc: Material with real nesting utilization, cut time (length + pierces), machine hourly rate, consumables, setup, deburring, bending and margin: the step-by-step method with a template worksheet, no made-up numbers.
reviewed: 2026-11-28
---
=== fr
Un prix de pièce coupée n’est pas « le poids de la pièce fois le prix de l’acier ». Il additionne la **matière réellement consommée**, le **temps machine**, les **opérations secondaires** et la **mise en course**, puis une **marge**. Les logiciels de soumission spécialisés utilisent la même logique ; la voici à la main. Ce guide donne la formule, la démarche, un exemple chiffré sans prix, une feuille de calcul type et les erreurs qui font perdre de l’argent.

## Module 1 — La formule de base

**Coût par pièce = matière + temps de coupe × taux machine + consommables + (mise en course ÷ quantité) + secondaires**

| Bloc | Comment le calculer | D’où vient la donnée |
|---|---|---|
| Matière | Surface de la pièce ÷ **taux d’utilisation** de l’imbrication × épaisseur × densité × prix au poids | Imbrication réelle (voir [[nesting]]) ; densité et prix publiés dans le [[prix]] |
| Temps de coupe | Longueur de coupe ÷ vitesse **+** nombre de perçages × temps de perçage **+** déplacements rapides | Charte de coupe (voir [[cut-charts]]) ou estimation de la FAO |
| Taux machine | $/h incluant amortissement, énergie, gaz, entretien, opérateur, frais généraux | Les chiffres de l’atelier (voir [[shop-rates-quebec]]) |
| Consommables | Coût par perçage ou par heure d’arc (plasma), buses et fenêtres (laser) | Relevés d’usure de l’atelier |
| Mise en course | Programmation, chargement de la tôle, réglage, première pièce | Temps réel mesuré |
| Secondaires | Ébavurage, pliage, taraudage, soudure, peinture, emballage | Temps standard par opération |

> [!TIP] Une pièce compte **un perçage par contour fermé** (contour extérieur + chaque trou). Une pièce avec 40 petits trous peut coûter plus cher en perçages qu’en longueur de coupe.

## Module 2 — Démarche pas à pas

1. **Lire le dessin** : matière, grade, épaisseur (calibre **et** décimale, voir [[sheet-gauges]]), quantité, tolérances, fini.
2. **Mesurer la géométrie** : longueur totale de coupe et nombre de contours (la FAO ou le logiciel d’imbrication les donne).
3. **Imbriquer** sur le format de tôle réel pour obtenir le taux d’utilisation et le nombre de pièces par tôle.
4. **Chiffrer la matière** : décider si la chute est facturée, en tout ou en partie ; utiliser un **prix courant** du fournisseur.
5. **Chiffrer le temps** : vitesse de la charte pour l’épaisseur, temps de perçage, marge pour les ralentissements (coins, petits trous).
6. **Ajouter consommables, mise en course, secondaires.**
7. **Appliquer la marge** et vérifier le prix au marché.
8. **Écrire les hypothèses** sur la soumission (matière fournie ou non, tolérances, fini d’arête, délai, validité du prix matière).

## Module 3 — Exemple chiffré (sans prix)

> [!EXAMPLE] **Plaque 300 × 200 mm en A36 de 6,35 mm (1/4 po), un contour et 12 trous de Ø20 mm, 50 pièces.** Vitesse, temps de perçage, utilisation et mise en course sont **illustratifs** ; les prix restent des variables, à remplacer par les valeurs de l’atelier et du fournisseur.
> - Matière nette : 0,3 × 0,2 × 0,00635 m³ × 7 850 kg/m³ ≈ **2,99 kg**. Avec une utilisation de 75 % : 2,99 ÷ 0,75 ≈ **3,99 kg** facturés par pièce.
> - Longueur de coupe : 1 000 mm (contour) + 12 × π × 20 ≈ 754 mm (trous) = **1 754 mm**.
> - Temps de coupe à 1 000 mm/min : 1,75 min. Perçages : 13 × 0,5 s ≈ 0,11 min. Total ≈ **1,86 min** par pièce.
> - Mise en course de 30 min répartie sur 50 pièces : **0,6 min** par pièce.
> - Coût par pièce ≈ 3,99 kg × prix matière + (1,86 + 0,6) ÷ 60 × taux machine + consommables + secondaires, puis la marge.

## Module 4 — Feuille de calcul type (colonnes)

| Colonne | Exemple de contenu |
|---|---|
| Pièce / révision | P-1024 rév. B |
| Matière, grade, épaisseur | A36, 1/4 po |
| Quantité | 50 |
| Surface pièce | (de la FAO) |
| Taux d’utilisation | (de l’imbrication) |
| Longueur de coupe | (de la FAO) |
| Nombre de perçages | (de la FAO) |
| Temps de coupe calculé | formule |
| Taux machine | votre valeur |
| Coût matière | formule |
| Secondaires | minutes × taux |
| Mise en course répartie | minutes ÷ quantité |
| Prix unitaire, prix total | formule + marge |

## Liste de vérification avant d’envoyer

- [ ] Prix de la matière vérifié **cette semaine** (les prix publiés bougent ; voir le [[prix]])
- [ ] Format de tôle disponible chez le fournisseur
- [ ] Ébavurage et tolérances d’arête compris (voir [[deburring]])
- [ ] Quantité minimale ou frais de mise en course indiqués
- [ ] Validité de la soumission et conditions de transport

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Matière au poids net de la pièce | Chute non payée, marge perdue | Diviser par le taux d’utilisation de l’imbrication |
| Ignorer les perçages | Pièces très perforées sous-évaluées | Un perçage par contour fermé dans le temps |
| Utiliser la vitesse maximale de la charte | Temps sous-estimé ; la machine ralentit dans les détails | Temps estimé par la FAO ou marge de ralentissement |
| Oublier l’ébavurage | Temps de main-d’œuvre non facturé | Ligne « secondaires » obligatoire |
| Prix matière périmé | Perte quand le prix monte entre soumission et achat | Prix de la semaine et durée de validité écrite |

## FAQ

### Faut-il facturer la chute ?
C’est une décision commerciale. Les options courantes : facturer la tôle entière, la matière divisée par le taux d’utilisation de l’imbrication (méthode de l’exemple), ou seulement le poids net. Écrivez le choix dans la soumission.

### Comment obtenir le taux horaire d’une machine ?
En divisant tous les coûts annuels de la machine et de son opérateur par les heures réellement facturables ; voir [[shop-rates-quebec]].

## À valider en atelier (Michaël)

- La structure de soumission réelle de l’atelier (logiciel ou feuille Excel).
- Les règles pour la chute et la mise en course minimale.
- Les valeurs illustratives de l’exemple (1 000 mm/min, 0,5 s par perçage, 75 % d’utilisation, 30 min de mise en course).

## Sources

- [Quotation Factory — How to quote a laser cutting job](https://www.quotationfactory.com/en/blog/how-to-quote-a-laser-cutting-job), consulté le 28 novembre 2026.
- [Quotometry — How to price laser cutting: cut length, pierces, material and sheet use](https://quotometry.com/learn/laser-cutting-cost/), consulté le 28 novembre 2026.
- [Hypertherm — Powermax cut charts (vitesses de référence)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP254756), consulté le 28 novembre 2026.
=== en
A cut part price isn’t “part weight times the price of steel”. It adds up the **material actually consumed**, **machine time**, **secondary operations** and **setup**, then a **margin**. Specialized quoting software uses the same logic; here it is by hand. This guide gives the formula, the steps, a worked example without prices, a template worksheet and the mistakes that lose money.

## Module 1 — The basic formula

**Cost per part = material + cut time × machine rate + consumables + (setup ÷ quantity) + secondaries**

| Block | How to calculate it | Where the data comes from |
|---|---|---|
| Material | Part area ÷ nesting **utilization** × thickness × density × price per weight | Real nest (see [[nesting]]); density and published prices in the [[prix]] |
| Cut time | Cut length ÷ speed **+** pierce count × pierce time **+** rapid moves | Cut chart (see [[cut-charts]]) or CAM estimate |
| Machine rate | $/h including depreciation, power, gas, maintenance, operator, overhead | The shop’s own figures (see [[shop-rates-quebec]]) |
| Consumables | Cost per pierce or per arc-hour (plasma), nozzles and windows (laser) | The shop’s wear records |
| Setup | Programming, loading the sheet, adjustment, first article | Measured actual time |
| Secondaries | Deburring, bending, tapping, welding, paint, packing | Standard time per operation |

> [!TIP] A part has **one pierce per closed contour** (outer profile + each hole). A part with 40 small holes can cost more in pierces than in cut length.

## Module 2 — Step by step

1. **Read the drawing**: material, grade, thickness (gauge **and** decimal, see [[sheet-gauges]]), quantity, tolerances, finish.
2. **Measure the geometry**: total cut length and contour count (CAM or nesting software provides them).
3. **Nest** on the real sheet size to get utilization and parts per sheet.
4. **Price material**: decide whether scrap is billed, fully or partly; use a **current** supplier price.
5. **Price time**: chart speed for the thickness, pierce time, allowance for slowdowns (corners, small holes).
6. **Add consumables, setup, secondaries.**
7. **Apply margin** and sanity-check against the market.
8. **Write assumptions** on the quote (material supplied or not, tolerances, edge finish, lead time, material price validity).

## Module 3 — Worked example (no prices)

> [!EXAMPLE] **12 × 8 in plate in 1/4 in A36, one outline and 12 holes of Ø3/4 in, 50 parts.** Speed, pierce time, utilization and setup are **illustrative**; prices stay as variables, to be replaced with the shop’s and supplier’s values.
> - Net material: 12 × 8 × 0.25 in³ × 0.2836 lb/in³ ≈ **6.81 lb**. At 75% utilization: 6.81 ÷ 0.75 ≈ **9.08 lb** billed per part.
> - Cut length: 40 in (outline) + 12 × π × 0.75 ≈ 28.3 in (holes) = **68.3 in**.
> - Cut time at 40 in/min: 1.71 min. Pierces: 13 × 0.5 s ≈ 0.11 min. Total ≈ **1.82 min** per part.
> - A 30 min setup spread over 50 parts: **0.6 min** per part.
> - Cost per part ≈ 9.08 lb × material price + (1.82 + 0.6) ÷ 60 × machine rate + consumables + secondaries, then margin.

## Module 4 — Template worksheet (columns)

| Column | Example content |
|---|---|
| Part / revision | P-1024 rev. B |
| Material, grade, thickness | A36, 1/4 in |
| Quantity | 50 |
| Part area | (from CAM) |
| Utilization | (from nest) |
| Cut length | (from CAM) |
| Pierce count | (from CAM) |
| Calculated cut time | formula |
| Machine rate | your value |
| Material cost | formula |
| Secondaries | minutes × rate |
| Setup per part | minutes ÷ quantity |
| Unit price, total price | formula + margin |

## Checklist before sending

- [ ] Material price checked **this week** (published prices move; see the [[prix]])
- [ ] Sheet size available from the supplier
- [ ] Deburring and edge requirements included (see [[deburring]])
- [ ] Minimum quantity or setup charge stated
- [ ] Quote validity and shipping terms

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Material at net part weight | Scrap unpaid, margin lost | Divide by the nest utilization |
| Ignoring pierces | Heavily perforated parts underpriced | One pierce per closed contour in the time |
| Using the chart’s maximum speed | Time underestimated; the machine slows in details | CAM time estimate or a slowdown allowance |
| Forgetting deburring | Unbilled labour | Mandatory “secondaries” line |
| Stale material price | Loss when price rises between quote and purchase | This week’s price and a written validity period |

## FAQ

### Should scrap be billed?
It’s a business decision. Common options: bill the full sheet, bill material divided by the nest utilization (the example’s method), or bill net weight only. Put the choice in the quote.

### How is a machine hourly rate calculated?
Divide all annual costs of the machine and its operator by truly billable hours; see [[shop-rates-quebec]].

## For Michaël to review

- The shop’s actual quoting structure (software or Excel sheet).
- The rules for scrap and minimum setup.
- The illustrative values in the example (40 in/min, 0.5 s per pierce, 75% utilization, 30 min setup).

## Sources

- [Quotation Factory — How to quote a laser cutting job](https://www.quotationfactory.com/en/blog/how-to-quote-a-laser-cutting-job), consulted November 28, 2026.
- [Quotometry — How to price laser cutting: cut length, pierces, material and sheet use](https://quotometry.com/learn/laser-cutting-cost/), consulted November 28, 2026.
- [Hypertherm — Powermax cut charts (reference speeds)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP254756), consulted November 28, 2026.
