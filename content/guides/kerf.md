---
id: kerf
hub: fundamentals
order: 20
nav: Kerf et qualité de coupe | Kerf and cut quality
kicker: Fondamentaux · plasma | Fundamentals · plasma
level: debutant
schema: HowTo
tags: kerf, plasma, cut chart, hypertherm, quality, compensation
related: cut-charts, lead-ins-pierce, plasma-troubleshooting, sheetcam, plasma-cutting, gcode
prices: no
status: brouillon
fr_slug: kerf-qualite-coupe
en_slug: kerf-and-cut-quality
fr_title: Kerf et qualité de coupe : lire une charte, mesurer, compenser
en_title: Kerf and cut quality: read a chart, measure, compensate
fr_desc: Ce qu’est le kerf, comment lire une charte de coupe de fabricant sans mélanger les manuels, et comment mesurer puis compenser le kerf réel de votre table.
en_desc: What kerf is, how to read a manufacturer cut chart without mixing manuals, and how to measure and compensate your table’s real kerf.
reviewed: 2026-11-30
---
=== fr
Le **kerf** est la largeur de matière enlevée par le jet (plasma, laser, jet d’eau) ou par l’outil. Si le parcours ne le compense pas, les contours extérieurs sortent trop petits et les trous trop grands — d’environ un kerf au diamètre. La qualité de coupe (scories, biseau, fini) dépend de la vitesse, de la hauteur, de l’usure des consommables et de l’état de la table. Ce guide montre comment lire une charte, un exemple de kerfs publiés, la mesure du kerf réel avec un coupon chiffré et la compensation.

## Module 1 — Lire une charte de coupe

Hypertherm, dans ses chartes et dans « How to use the cut charts », présente les valeurs comme un **point de départ**. On y trouve typiquement :

| Colonne | Ce qu’elle veut dire |
|---|---|
| Épaisseur | Épaisseur de la tôle pour cette ligne |
| Hauteur de coupe (cut height) | Distance torche-tôle pendant la coupe |
| Hauteur et délai de perçage | Hauteur et temps d’attente au perçage |
| Meilleure qualité (best quality) | Vitesse et tension pour l’angle et le fini |
| Production | Plus rapide, pas forcément le meilleur fini |
| Kerf | Largeur de saignée de référence |

La tension d’arc monte à mesure que les consommables s’usent ; certaines commandes ajustent la hauteur automatiquement (contrôle de hauteur de torche, THC). Hypertherm précise aussi que les largeurs de kerf publiées sont **de référence**, mesurées aux réglages « best quality », et que l’installation et la composition de la matière changent le résultat réel. La lecture colonne par colonne est dans [[cut-charts]].

> [!WARN] **Ne mélangez pas les manuels.** Deux documents officiels pour la même famille de source peuvent donner des kerfs différents, parce que la torche, le jeu de consommables ou la révision du manuel diffèrent. La bonne charte est celle de la source, de la torche et des consommables réellement installés.

## Module 2 — Un exemple cité : une charte, une configuration

Le tableau reprend les kerfs publiés dans la charte officielle [Mild steel — 125 A — air](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/vkl1065237733940.html) du manuel de la torche de rattrapage Powermax125 (acier doux, air, 125 A, consommables blindés). Ce n’est **pas** une table universelle.

| Épaisseur | Kerf (best quality, selon cette charte) |
|---|--:|
| 6 mm (1/4 po) | 1,0 mm (0,040 po) |
| 10 mm (≈ 3/8 po) | 1,1 mm (0,042 po à 3/8 po) |
| 12 mm (1/2 po) | 1,3 mm (0,051 po) |
| 25 mm (1 po) | 2,6 mm (0,105 po) |
| 40 mm (≈ 1-1/2 po) | 3,2 mm (0,122 po à 1-1/2 po) |

À titre d’avertissement : le manuel d’opération Powermax125 808080 publie un tableau distinct de « compensation estimée de largeur de kerf » pour une configuration « 125 A shielded », par exemple 2,2 mm à 6 mm — un autre chiffre, dans un autre contexte documentaire.

## Module 3 — Mesurer le kerf réel de la table

1. **Dessiner un coupon** : un carré de 50 mm (ou 2 po) avec un trou de 25 mm (1 po) au centre.
2. **Le couper sans compensation** (parcours sur la ligne), avec les réglages de la charte pour cette épaisseur.
3. **Mesurer au pied à coulisse** la largeur du carré et le diamètre du trou, sur la face supérieure.
4. **Calculer** : kerf ≈ (cote dessinée − cote mesurée du carré), ou (diamètre mesuré du trou − diamètre dessiné). Les deux doivent concorder à peu près.
5. **Saisir ce kerf** dans l’outil du FAO (SheetCam : Tools → kerf width), puis recouper le coupon **avec** compensation.
6. **Noter la valeur** avec l’épaisseur, l’ampérage, les consommables et la date. Refaire l’essai quand les consommables, l’air ou le grade changent.

> [!TIP] Mesurer en haut et en bas de la coupe : l’écart donne le biseau. Hypertherm associe un angle positif (plus de matière enlevée en haut qu’en bas) à une torche trop haute — voir [[plasma-troubleshooting]].

## Module 4 — Exemple : du coupon au réglage

> [!EXAMPLE] **Acier doux de 12 mm, Powermax125 à 125 A, coupon carré de 50 mm avec trou de Ø25 mm, coupé sans compensation.** Les mesures sont illustratives.
> - Kerf de la charte : 1,3 mm → attendu : carré ≈ 50 − 1,3 = **48,7 mm**, trou ≈ 25 + 1,3 = **Ø26,3 mm**.
> - Mesuré : carré **48,5 mm**, trou **Ø26,5 mm** → kerf réel ≈ 50 − 48,5 = 1,5 mm, et 26,5 − 25 = 1,5 mm : les deux concordent.
> - Saisir **1,5 mm** dans l’outil du FAO : le parcours se décale de 0,75 mm de chaque côté.
> - Recoupe avec compensation : si le carré mesure 50,4 mm, le kerf saisi est trop grand de 0,4 mm → le ramener à 1,1 mm et recouper.

## Module 5 — Kerf et compensation dans le FAO ou la commande

Deux façons de compenser : le **FAO** décale le parcours d’un demi-kerf (le plus courant en plasma), ou la **commande** le fait avec G41/G42 et une valeur d’outil. Jamais les deux en même temps : le décalage serait doublé. Voir [[gcode]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Kerf « standard » trouvé en ligne | Cotes fausses dès la première pièce | Kerf de la charte de la torche, puis coupon |
| Calculer le kerf sur un coupon coupé avec compensation | On mesure l’erreur résiduelle, pas le kerf | Coupon sans compensation pour la mesure |
| Même valeur après un changement de consommables ou d’ampérage | Dérive des cotes | Nouveau coupon à chaque changement |
| Compensation dans le FAO **et** dans la commande | Pièces trop grandes, trous trop petits d’environ un kerf | Un seul endroit |

## Liste de vérification

- [ ] La charte ouverte est celle de **cette** source, **cette** torche et **ces** consommables — pas un autre manuel de la même famille.
- [ ] Le coupon (carré et trou) est coupé **sans** compensation, aux réglages de la charte pour cette épaisseur.
- [ ] Le kerf calculé sur le carré et celui calculé sur le trou concordent à peu près.
- [ ] La compensation est saisie **soit** dans le FAO, **soit** dans la commande (G41/G42), jamais les deux.
- [ ] La valeur est notée avec l’épaisseur, l’ampérage, les consommables et la date.

Aucun chiffre de cette liste n’est nouveau : il reprend la charte du fabricant et la mesure sur coupon décrites plus haut.

## FAQ

### Le kerf change-t-il avec l’usure ?
Oui. La tension d’arc et le jet changent avec l’usure de la buse et de l’électrode ; la largeur de saignée suit. Remesurez périodiquement.

### Le kerf est-il le même pour les trous et les contours ?
La largeur du jet est la même, mais les petits trous plasma ont souvent un fini et un biseau différents. Les fabricants publient des recommandations pour les trous ; suivre celles du système utilisé.

## À valider en atelier (Michaël)

- Les sources et torches les plus courantes chez les ateliers visés, pour citer les bonnes chartes.
- La méthode réelle de mesure du kerf et de mise à jour dans SheetCam.
- Les mesures du coupon de l’exemple (48,5 mm / Ø26,5 mm) sont illustratives.
- Toute formulation trop générale sur les scories ou le biseau.

## Sources

- [Hypertherm — Mild steel, 125 A, air (torche de rattrapage Powermax125)](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/vkl1065237733940.html), consulté le 28 novembre 2026.
- [Hypertherm — How to use the cut charts](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/bzv0315406918125.html), consulté le 28 novembre 2026.
- [Hypertherm — Powermax125, compensation estimée de largeur de kerf (manuel 808070, p. 78, reproduction ManualsDir)](https://www.manualsdir.com/manuals/772331/hypertherm-powermax125-service-manua.html?page=78) ; même tableau dans le manuel d’opération 808080. Consulté le 28 novembre 2026.
- [Hypertherm — How to improve plasma cut quality (HYP105860, PDF)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP105860), consulté le 28 novembre 2026.
=== en
**Kerf** is the width of material removed by the jet (plasma, laser, waterjet) or the tool. If the toolpath does not compensate for it, outside profiles come out small and holes come out large — by about one kerf on the diameter. Cut quality (dross, bevel, finish) depends on speed, height, consumable wear and the state of the table. This guide shows how to read a chart, an example of published kerfs, measuring real kerf with a worked coupon, and compensation.

## Module 1 — Reading a cut chart

Hypertherm, in its charts and in “How to use the cut charts,” presents the values as a **starting point**. You typically get:

| Column | Meaning |
|---|---|
| Thickness | Plate thickness for this row |
| Cut height | Torch-to-plate distance while cutting |
| Pierce height and delay | Height and dwell time at pierce |
| Best quality | Speed and voltage for angle and finish |
| Production | Faster, not necessarily the best finish |
| Kerf | Reference kerf width |

Arc voltage rises as consumables wear; some controls adjust height automatically (torch height control, THC). Hypertherm also states published kerf widths are **for reference**, taken at Best Quality settings, and that installation and material composition change the real result. Column-by-column reading is in [[cut-charts]].

> [!WARN] **Do not mix manuals.** Two official documents for the same source family can list different kerfs, because the torch, consumable set or manual revision differs. The right chart is the one for the power supply, torch and consumables actually installed.

## Module 2 — A cited example: one chart, one setup

The table copies kerfs published in the official [Mild steel — 125 A — air](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/vkl1065237733940.html) chart from the Powermax125 retrofit-torch manual (mild steel, air, 125 A, shielded consumables). It is **not** a universal table.

| Thickness | Kerf (best quality, per this chart) |
|---|--:|
| 6 mm (1/4 in) | 1.0 mm (0.040 in) |
| 10 mm (≈ 3/8 in) | 1.1 mm (0.042 in at 3/8 in) |
| 12 mm (1/2 in) | 1.3 mm (0.051 in) |
| 25 mm (1 in) | 2.6 mm (0.105 in) |
| 40 mm (≈ 1-1/2 in) | 3.2 mm (0.122 in at 1-1/2 in) |

As a warning: Powermax125 Operator Manual 808080 publishes a separate “estimated kerf-width compensation” table for a “125 A shielded” setup, for example 2.2 mm at 6 mm — a different number in a different documentary context.

## Module 3 — Measuring the table’s real kerf

1. **Draw a coupon**: a 50 mm (or 2 in) square with a 25 mm (1 in) hole in the middle.
2. **Cut it without compensation** (path on the line), with the chart settings for that thickness.
3. **Measure with calipers** the square width and hole diameter, on the top face.
4. **Calculate**: kerf ≈ (drawn size − measured square size), or (measured hole − drawn hole). Both should roughly agree.
5. **Enter that kerf** in the CAM tool (SheetCam: Tools → kerf width), then recut the coupon **with** compensation.
6. **Record the value** with thickness, amperage, consumables and date. Redo the test when consumables, air or grade change.

> [!TIP] Measure top and bottom of the cut: the difference is the bevel. Hypertherm links a positive cut angle (more material removed at the top than at the bottom) to a torch that is too high — see [[plasma-troubleshooting]].

## Module 4 — Example: from coupon to setting

> [!EXAMPLE] **1/2 in mild steel, Powermax125 at 125 A, 2 in square coupon with a Ø1 in hole, cut without compensation.** The measurements are illustrative.
> - Chart kerf: 0.051 in → expected: square ≈ 2 − 0.051 = **1.949 in**, hole ≈ 1 + 0.051 = **Ø1.051 in**.
> - Measured: square **1.940 in**, hole **Ø1.060 in** → real kerf ≈ 2 − 1.940 = 0.060 in, and 1.060 − 1 = 0.060 in: both agree.
> - Enter **0.060 in** in the CAM tool: the path shifts 0.030 in on each side.
> - Recut with compensation: if the square measures 2.016 in, the kerf entered is 0.016 in too large → bring it down to 0.044 in and recut.

## Module 5 — Kerf compensation in CAM or in the control

Two ways to compensate: the **CAM** offsets the path by half a kerf (most common in plasma), or the **control** does it with G41/G42 and a tool value. Never both at once: the offset would be doubled. See [[gcode]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| “Standard” kerf found online | Wrong sizes from the first part | The torch chart kerf, then a coupon |
| Computing kerf from a coupon cut with compensation | You measure the residual error, not the kerf | Uncompensated coupon for the measurement |
| Same value after changing consumables or amperage | Size drift | New coupon at each change |
| Compensation in CAM **and** in the control | Parts too big, holes too small by about one kerf | One place only |

## Checklist

- [ ] The open chart is for **this** power supply, **this** torch and **these** consumables — not another manual from the same family.
- [ ] The coupon (square and hole) is cut **without** compensation, at the chart settings for that thickness.
- [ ] Kerf computed from the square and kerf computed from the hole roughly agree.
- [ ] Compensation is entered **either** in CAM **or** in the control (G41/G42), never both.
- [ ] The value is written down with thickness, amperage, consumables and the date.

Nothing in this list is a new number: it restates the manufacturer chart and the coupon measurement described above.

## FAQ

### Does kerf change with wear?
Yes. Arc voltage and jet shape change as nozzle and electrode wear; kerf width follows. Re-measure periodically.

### Is kerf the same for holes and outsides?
The jet width is the same, but small plasma holes often have a different finish and bevel. Manufacturers publish hole-cutting guidance; follow those for the system in use.

## For Michaël to review

- Which sources and torches are most common among the target shops, so the right charts get cited.
- The real method for measuring kerf and updating SheetCam.
- The coupon measurements in the example (1.940 in / Ø1.060 in) are illustrative.
- Any wording on dross or bevel that is too sweeping.

## Sources

- [Hypertherm — Mild steel, 125 A, air (Powermax125 retrofit torch)](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/vkl1065237733940.html), consulted November 28, 2026.
- [Hypertherm — How to use the cut charts](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/bzv0315406918125.html), consulted November 28, 2026.
- [Hypertherm — Powermax125 estimated kerf-width compensation (manual 808070, p. 78, ManualsDir copy)](https://www.manualsdir.com/manuals/772331/hypertherm-powermax125-service-manua.html?page=78); same table in Operator Manual 808080. Accessed November 28, 2026.
- [Hypertherm — How to improve plasma cut quality (HYP105860, PDF)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP105860), accessed November 28, 2026.
