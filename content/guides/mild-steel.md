---
id: mild-steel
hub: materials
order: 10
nav: Acier doux : A36, 44W, 1018 | Mild steel: A36, 44W, 1018
kicker: Matériaux · acier au carbone | Materials · carbon steel
level: debutant
schema: Article
prices: yes
tags: mild steel, acier doux, a36, 44w, 50w, csa g40.21, 1018, 1020, hot rolled, cold rolled, hrpo, mill scale, a1011, a1008, plasma, laser, oxyfuel, welding
related: steel-1018-hr-cr, materials-grades, sheet-gauges, plasma-cutting
fr_slug: acier-doux-a36-44w-1018
en_slug: mild-steel-a36-44w-1018
fr_title: Acier doux en atelier : A36, 44W, 1018, laminé à chaud ou à froid, et comment le couper
en_title: Mild steel in the shop: A36, 44W, 1018, hot- or cold-rolled, and how to cut it
fr_desc: L’acier le plus coupé au Québec : normes A36 et CSA G40.21 44W/50W, tôle laminée à chaud, décapée (HRPO) ou à froid, calamine, coupe plasma/laser/oxycoupage, pliage et soudage, avec lien vers les prix publiés.
en_desc: The most-cut steel in Quebec: A36 and CSA G40.21 44W/50W, hot-rolled, pickled (HRPO) or cold-rolled sheet, mill scale, plasma/laser/oxyfuel cutting, bending and welding, linked to published prices.
reviewed: 2026-11-28
---
=== fr
« Acier doux » désigne les aciers au carbone à bas carbone, faciles à couper, plier et souder. Sur un bon de commande, il faut pourtant un nom précis : une **norme de construction** (ASTM A36, CSA G40.21 300W/44W ou 350W/50W) pour la plaque et les profilés, une **norme de produit plat** pour la tôle mince (ASTM A1011 laminé à chaud, A1008 laminé à froid), et souvent du **1018** pour les barres usinées (voir [[steel-1018-hr-cr]]). Ce guide explique les désignations, les états de surface, le calcul du poids et de la résistance, et ce qu’il faut vérifier à la commande.

## Module 1 — Quelle désignation pour quoi ?

| Désignation | Norme | Où on la voit | À retenir |
|---|---|---|---|
| A36 | ASTM A36 | Plaque, profilés, barres plates | Limite élastique minimale 36 ksi (250 MPa) |
| 300W (44W) | CSA G40.21 | Plaque, barre plate, profilés légers au Canada | 300 MPa (44 ksi) minimum ; souvent double certification avec A36 |
| 350W (50W) | CSA G40.21 | Profilés, HSS, plaque | 350 MPa (50 ksi) minimum |
| HR / HRPO (A1011) | ASTM A1011 | Tôle laminée à chaud, décapée et huilée (PO) | Calamine retirée en HRPO : meilleur pour peinture et laser |
| CR (A1008) | ASTM A1008 | Tôle laminée à froid | Surface lisse, tolérances serrées, minces épaisseurs |
| Galvanisé (A653) | ASTM A653 | Tôle revêtue de zinc (G60, G90…) | Fumées de zinc à la coupe et au soudage : ventilation (voir [[safety]]) |

Dans CSA G40.21, le nombre métrique (300, 350) est la limite élastique minimale en MPa ; l’ancien nom (44W, 50W) la donne en ksi. « W » signifie soudable ; « T » ajoute des essais de résilience (Charpy). Portland Bolt rappelle que beaucoup de barres marchandes sont produites pour répondre à la fois à 44W et à A36.

## Module 2 — Laminé à chaud, décapé ou à froid ?

| Critère | Laminé à chaud (HR) | Décapé-huilé (HRPO) | Laminé à froid (CR) |
|---|---|---|---|
| Surface | Calamine bleu-gris | Propre, légèrement huilée | Lisse, brillante |
| Tolérances | Plus larges | Comme HR | Plus serrées |
| Laser | La calamine peut nuire à la régularité | Très bien | Très bien |
| Peinture / poudre | Calamine à retirer | Dégraisser | Dégraisser |
| Prix | Le plus bas | Intermédiaire | Plus élevé |

## Module 3 — Poids et résistance : les calculs utiles

> [!FORMULA]
> - Masse (kg) = épaisseur (m) × largeur (m) × longueur (m) × 7 850 kg/m³
> - En pouces : poids (lb) = volume (po³) × 0,2836 lb/po³
> - Effort à la limite élastique (N) = section (mm²) × limite élastique (MPa)

> [!EXAMPLE] **Feuille de 1/4 po, 4 × 8 pi** (valeurs d’illustration).
> - 0,25 × 48 × 96 = 1 152 po³ × 0,2836 ≈ **327 lb** (≈ 148 kg).
> - La même feuille en 1/8 po pèse la moitié, environ **163 lb** : utile pour vérifier la capacité d’un pont roulant ou d’une table.

> [!EXAMPLE] **Barre plate 50 × 10 mm en traction** (calcul de principe, sans coefficient de sécurité).
> - Section : 500 mm².
> - En A36 : 500 × 250 = **125 kN** à la limite élastique.
> - En 350W : 500 × 350 = **175 kN**, soit 40 % de plus.
> Substituer un grade à un autre change la résistance : c’est une décision d’ingénieur, pas d’acheteur.

## Module 4 — Couper, plier et souder

- **Plasma** : le procédé roi de l’acier doux en atelier ; chartes selon l’épaisseur (voir [[cut-charts]]).
- **Laser fibre** : O₂ pour l’épaisseur (bord oxydé), N₂ ou air en mince pour un bord propre (voir [[laser-troubleshooting]]).
- **Oxycoupage** : très économique en plaque épaisse (voir [[oxyfuel]]).
- **Calamine et rouille** : nuisent au palpage ohmique et à la qualité ; nettoyez le point de palpage si nécessaire.
- **Pliage** facile ; le rayon minimal dépend de l’épaisseur, du grade et du sens de laminage (voir [[press-brake]] et [[bend-allowance]]).
- **Soudage** facile par tous les procédés courants ; nettoyer calamine et oxyde de coupe selon la procédure (voir [[weld-prep]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Couper du HR avec calamine épaisse au laser sans essai | Qualité irrégulière | Essai, ou HRPO |
| Oublier les fumées de zinc du galvanisé | Risque pour la santé (fièvre des fondeurs) | Captage à la source ([[zinc-fumees-galvanise]]) |
| Commander « 1/4 A36 » sans format | Mauvais format, plus de chute | Préciser format et quantité |
| Peindre sur la calamine | Écaillage | Grenailler ou HRPO |
| Remplacer 350W par A36 « parce que c’est de l’acier doux » | Résistance 29 % plus faible | Demander l’accord de l’ingénieur |

## Liste de vérification de commande

- [ ] Norme et grade (A36, 300W/44W, A1011 HRPO…)
- [ ] Épaisseur en calibre **et** décimale (voir [[sheet-gauges]])
- [ ] Format de feuille (4×8, 5×10, 4×10 pi…)
- [ ] Certificat d’usine si structural
- [ ] Comparer les prix publiés dans le [[prix]]

## FAQ

### A36 et 44W, c’est pareil ?
Proches en usage, mais normes et limites différentes (250 MPa contre 300 MPa) ; beaucoup de plaques et barres vendues au Canada sont doublement certifiées. Si le dessin exige l’une, demandez le certificat.

### Pourquoi le HRPO coûte-t-il plus cher ?
Le décapage et l’huilage ajoutent une étape ; en échange, pas de calamine à enlever avant la coupe laser ou la peinture.

## À valider en atelier (Michaël)

- Les grades et formats d’acier doux que vous stockez.
- HR contre HRPO sur votre laser : différence observée.

## Sources

- [ASTM — A36/A36M Standard specification for carbon structural steel](https://www.astm.org/a0036_a0036m-19.html), consulté le 28 novembre 2026.
- [CSA Group — G40.20-13/G40.21-13 (R2023), aciers de construction](https://store.csastandards.org/store/product/G40.20-13-G40.21-13/), consulté le 28 novembre 2026.
- [Portland Bolt — CSA G40.21 (grades, conversion ksi–MPa, équivalences ASTM)](https://www.portlandbolt.com/technical/specifications/csa-g40-21/), consulté le 28 novembre 2026.
- [Noramark — A36 vs 1018 steel](https://www.noramark.com/resources/grades/a36-vs-1018/), consulté le 28 novembre 2026.
- [Russel Metals — Barres laminées à chaud (A36, CSA G40.21 44W)](https://www.russelmetals.com/en/product/hot-rolled-steel-bars/), consulté le 28 novembre 2026.

=== en
“Mild steel” means low-carbon steels that are easy to cut, bend and weld. A purchase order still needs a precise name: a **structural standard** (ASTM A36, CSA G40.21 300W/44W or 350W/50W) for plate and shapes, a **flat-product standard** for thin sheet (ASTM A1011 hot rolled, A1008 cold rolled), and often **1018** for machined bar (see [[steel-1018-hr-cr]]). This guide explains the designations, surface conditions, weight and strength math, and what to check when ordering.

## Module 1 — Which designation for what?

| Designation | Standard | Where you see it | Key point |
|---|---|---|---|
| A36 | ASTM A36 | Plate, shapes, flat bar | Minimum yield 36 ksi (250 MPa) |
| 300W (44W) | CSA G40.21 | Plate, flat bar, light shapes in Canada | 300 MPa (44 ksi) minimum; often dual-certified with A36 |
| 350W (50W) | CSA G40.21 | Shapes, HSS, plate | 350 MPa (50 ksi) minimum |
| HR / HRPO (A1011) | ASTM A1011 | Hot-rolled sheet, pickled and oiled (PO) | Scale removed in HRPO: better for paint and laser |
| CR (A1008) | ASTM A1008 | Cold-rolled sheet | Smooth surface, tight tolerances, thin gauges |
| Galvanized (A653) | ASTM A653 | Zinc-coated sheet (G60, G90…) | Zinc fumes when cutting and welding: ventilate (see [[safety]]) |

In CSA G40.21 the metric number (300, 350) is minimum yield in MPa; the older name (44W, 50W) gives it in ksi. “W” means weldable; “T” adds impact (Charpy) testing. Portland Bolt notes that many merchant bars are produced to meet both 44W and A36.

## Module 2 — Hot rolled, pickled or cold rolled?

| Criterion | Hot rolled (HR) | Pickled & oiled (HRPO) | Cold rolled (CR) |
|---|---|---|---|
| Surface | Blue-grey mill scale | Clean, lightly oiled | Smooth, bright |
| Tolerances | Wider | Same as HR | Tighter |
| Laser | Scale can hurt consistency | Very good | Very good |
| Paint / powder | Remove scale | Degrease | Degrease |
| Price | Lowest | Middle | Higher |

## Module 3 — Weight and strength: the useful math

> [!FORMULA]
> - Mass (kg) = thickness (m) × width (m) × length (m) × 7,850 kg/m³
> - In inches: weight (lb) = volume (in³) × 0.2836 lb/in³
> - Force at yield (N) = section (mm²) × yield strength (MPa)

> [!EXAMPLE] **1/4 in sheet, 4 × 8 ft** (illustrative values).
> - 0.25 × 48 × 96 = 1,152 in³ × 0.2836 ≈ **327 lb** (≈ 148 kg).
> - The same sheet in 1/8 in weighs half, about **163 lb**: handy for checking crane or table capacity.

> [!EXAMPLE] **50 × 10 mm flat bar in tension** (principle calculation, no safety factor).
> - Section: 500 mm².
> - In A36: 500 × 250 = **125 kN** at yield.
> - In 350W: 500 × 350 = **175 kN**, 40% more.
> Substituting one grade for another changes strength: that’s an engineer’s decision, not a buyer’s.

## Module 4 — Cutting, bending and welding

- **Plasma**: the go-to process for mild steel in the shop; charts by thickness (see [[cut-charts]]).
- **Fiber laser**: O₂ for thick plate (oxidized edge), N₂ or air in thin gauges for a clean edge (see [[laser-troubleshooting]]).
- **Oxyfuel**: very economical on thick plate (see [[oxyfuel]]).
- **Scale and rust**: hurt ohmic sensing and quality; clean the sensing spot if needed.
- **Bending** is easy; minimum radius depends on thickness, grade and rolling direction (see [[press-brake]] and [[bend-allowance]]).
- **Welding** is easy with all common processes; clean scale and cut oxide per the procedure (see [[weld-prep]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Laser-cutting heavy-scale HR without a test | Inconsistent quality | Test, or HRPO |
| Forgetting galvanized zinc fumes | Health risk (metal fume fever) | Capture at the source ([[zinc-fumees-galvanise]]) |
| Ordering “1/4 A36” with no size | Wrong sheet size, more scrap | Give size and quantity |
| Painting over mill scale | Flaking | Blast or HRPO |
| Swapping 350W for A36 “because it’s mild steel” | 29% lower strength | Get the engineer’s approval |

## Ordering checklist

- [ ] Standard and grade (A36, 300W/44W, A1011 HRPO…)
- [ ] Thickness in gauge **and** decimal (see [[sheet-gauges]])
- [ ] Sheet size (4×8, 5×10, 4×10 ft…)
- [ ] Mill certificate if structural
- [ ] Compare published prices in [[prix]]

## FAQ

### Are A36 and 44W the same?
Close in use, but different standards and limits (250 MPa versus 300 MPa); a lot of plate and bar sold in Canada is dual-certified. If the drawing calls for one, ask for the certificate.

### Why does HRPO cost more?
Pickling and oiling add a step; in return there is no scale to remove before laser cutting or painting.

## For Michaël to review

- The mild-steel grades and sizes you stock.
- HR versus HRPO on your laser: observed difference.

## Sources

- [ASTM — A36/A36M Standard specification for carbon structural steel](https://www.astm.org/a0036_a0036m-19.html), consulted November 28, 2026.
- [CSA Group — G40.20-13/G40.21-13 (R2023), structural steels](https://store.csastandards.org/store/product/G40.20-13-G40.21-13/), consulted November 28, 2026.
- [Portland Bolt — CSA G40.21 (grades, ksi–MPa conversion, ASTM equivalents)](https://www.portlandbolt.com/technical/specifications/csa-g40-21/), consulted November 28, 2026.
- [Noramark — A36 vs 1018 steel](https://www.noramark.com/resources/grades/a36-vs-1018/), consulted November 28, 2026.
- [Russel Metals — Hot rolled steel bars (A36, CSA G40.21 44W)](https://www.russelmetals.com/en/product/hot-rolled-steel-bars/), consulted November 28, 2026.
