---
id: tolerances
hub: fundamentals
order: 31
nav: Tolérances | Tolerances
kicker: Fondamentaux · dessin | Fundamentals · drawings
level: intermediaire
schema: Article
tags: tolerances, iso 2768, fits, drawings, gd&t, plasma, laser, machining
related: solidworks-drawings-cam, bend-allowance, dxf-best-practices, cnc-mill
fr_slug: tolerances-cnc
en_slug: cnc-tolerances
fr_title: Tolérances en fabrication : ISO 2768, ajustements et ce que chaque procédé tient
en_title: Tolerances in fabrication: ISO 2768, fits and what each process can hold
fr_desc: Tolérances générales ISO 2768-1, ajustements ISO 286, cotation fonctionnelle et tolérances réalistes selon le procédé (plasma, laser, pliage, usinage) — pour des dessins qui coûtent le juste prix.
en_desc: ISO 2768-1 general tolerances, ISO 286 fits, functional dimensioning and realistic tolerances by process (plasma, laser, bending, machining) — for drawings that cost the right price.
reviewed: 2026-11-28
---
=== fr
Une tolérance trop large donne une pièce qui ne s’assemble pas ; une tolérance trop serrée multiplie le prix (procédé plus lent, contrôle, rebuts). Le bon dessin ne serre que ce qui est **fonctionnel** et renvoie le reste à une tolérance générale. Ce guide présente ISO 2768-1, les ajustements ISO 286 avec un exemple chiffré, l’empilement de tolérances et ce que chaque procédé peut tenir.

## Module 1 — Tolérances générales ISO 2768-1

La norme ISO 2768-1 définit des tolérances par défaut pour les cotes linéaires sans tolérance indiquée, en quatre classes : **f** (fine), **m** (moyenne), **c** (grossière), **v** (très grossière). Elle s’appelle dans le cartouche, par exemple « ISO 2768-m ». Valeurs pour les cotes linéaires (mm) :

| Plage de cote (mm) | f | m | c | v |
|---|--:|--:|--:|--:|
| 0,5 à 3 | ±0,05 | ±0,1 | ±0,2 | — |
| > 3 à 6 | ±0,05 | ±0,1 | ±0,3 | ±0,5 |
| > 6 à 30 | ±0,1 | ±0,2 | ±0,5 | ±1 |
| > 30 à 120 | ±0,15 | ±0,3 | ±0,8 | ±1,5 |
| > 120 à 400 | ±0,2 | ±0,5 | ±1,2 | ±2,5 |
| > 400 à 1000 | ±0,3 | ±0,8 | ±2 | ±4 |
| > 1000 à 2000 | ±0,5 | ±1,2 | ±3 | ±6 |
| > 2000 à 4000 | — | ±2 | ±4 | ±8 |

> [!NOTE] Ce tableau reprend les valeurs de la norme telles qu’elles sont largement reproduites ; la norme officielle (achetée auprès de l’ISO ou du CCN) fait foi. ISO 2768-2 couvre les tolérances géométriques générales (classes H, K, L).

> [!EXAMPLE] **Cartouche « ISO 2768-m »** : une cote de 150 mm sans tolérance vaut 150 ± 0,5 mm ; une cote de 25 mm vaut 25 ± 0,2 mm. En classe « c », les mêmes cotes passent à ±1,2 et ±0,5 mm.

## Module 2 — Ajustements ISO 286 (arbres et alésages)

Pour un roulement, une goupille ou un arbre, on utilise un **ajustement** : une lettre (position) et un chiffre (qualité IT). Exemples courants : **H7/g6** (glissant), **H7/h6** (glissant juste), **H7/p6** (serré). Les écarts dépendent du diamètre.

> [!EXAMPLE] **H7/g6 à Ø 20 mm** (valeurs du tableau ISO 286-2 pour la plage 18 à 30 mm ; vérifiez dans la norme ou le tableau de votre fournisseur).
> - Alésage H7 : 20,000 à **20,021** mm (IT7 = 21 µm).
> - Arbre g6 : 19,980 à **19,993** mm (écart supérieur −7 µm, IT6 = 13 µm).
> - Jeu : de 20,000 − 19,993 = **0,007 mm** à 20,021 − 19,980 = **0,041 mm**.

Ces tolérances relèvent de l’usinage (alésage, rectification), pas de la découpe.

## Module 3 — Empilement de tolérances : chaîne ou référence

> [!EXAMPLE] **Quatre trous espacés de 50 mm, chaque cote à ±0,2 mm.**
> - Cotés **en chaîne** (bord → trou 1 → trou 2 → trou 3 → trou 4, soit quatre cotes) : la position du dernier trou par rapport au bord peut varier de 4 × 0,2 = **±0,8 mm** au pire cas (±0,6 mm par rapport au premier trou, qui ne compte que trois cotes).
> - Cotés **depuis une référence** (tous depuis le bord) : chaque trou reste à **±0,2 mm** de la référence.
> - Une estimation statistique (somme quadratique) de la chaîne donne 0,2 × √4 = ±0,4 mm, mais le pire cas reste possible.

## Module 4 — Ce que chaque procédé tient

Les capacités réelles dépendent de la machine, de l’épaisseur et de l’atelier. Demandez toujours au fabricant ou au sous-traitant sa capacité publiée ; à défaut, raisonnez ainsi :

| Procédé | Ce qui limite la précision | Conseil de dessin |
|---|---|---|
| Plasma | Largeur et biseau de saignée, chaleur, état de la torche | Tolérances larges ; percer ou aléser les trous critiques |
| Laser fibre | Dilatation, épaisseur, réglages | Plus serré que le plasma ; vérifier avec l’atelier |
| Jet d’eau | Conicité, vitesse | Indiquer la face de référence ; tête à compensation de conicité si critique |
| Pliage | Angle, rayon, variation de l’épaisseur | Coter depuis une seule référence ; éviter les chaînes de cotes à travers plusieurs plis |
| Fraisage / tournage | Machine, outil, montage, température | Serrer seulement les surfaces fonctionnelles |

## Module 5 — Cotation fonctionnelle : les règles de base

1. **Choisir les références** qui correspondent à l’assemblage réel.
2. **Coter depuis ces références**, pas en chaîne (module 3).
3. **Ne tolérancer serré que ce qui touche** une autre pièce.
4. **Renvoyer le reste** à une tolérance générale dans le cartouche.
5. **Indiquer l’état de surface** seulement où il compte.
6. **En tôlerie pliée**, coter les ailes à l’extérieur ou à l’intérieur de façon cohérente avec la méthode de l’atelier (voir [[bend-allowance]]).

Pour la cotation géométrique (GD&T), voir [[reading-drawings-gdt]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| « ±0,01 » partout par habitude | Prix qui explose, pièce pas meilleure | Tolérance générale + cotes fonctionnelles seulement |
| Chaîne de cotes à travers trois plis | Impossible à tenir | Coter depuis une référence |
| Aucune tolérance générale au cartouche | Chaque cote devient une discussion | Indiquer ISO 2768-m (ou votre bloc) |
| Ajustement H7 sur un trou plasma | Rebut ou litige | Couper sous-cote, puis aléser |
| Ajustement sans vérifier le tableau | Jeu ou serrage faux | Lire les écarts ISO 286-2 pour le diamètre |

## Liste de vérification

- [ ] Tolérance générale indiquée au cartouche
- [ ] Références choisies selon l’assemblage
- [ ] Cotes depuis les références, pas en chaîne
- [ ] Tolérances serrées seulement sur les surfaces fonctionnelles
- [ ] Ajustements vérifiés dans le tableau ISO 286-2
- [ ] Capacité du procédé confirmée avec l’atelier

## FAQ

### ISO 2768 ou ASME Y14.5 ?
ISO 2768 donne des tolérances générales par défaut ; ASME Y14.5 (et ISO 1101 / GPS) définissent la cotation géométrique (GD&T). En Amérique du Nord, beaucoup de dessins suivent ASME pour la géométrie et indiquent une tolérance de bloc au cartouche.

### Quelle classe ISO 2768 pour de la tôlerie découpée ?
Souvent « m » ou « c » selon le procédé et l’épaisseur. Confirmez avec la capacité de l’atelier qui fabrique.

## À valider en atelier (Michaël)

- Les tolérances réellement tenues sur vos tables plasma et en pliage.
- Le bloc de tolérances utilisé dans vos dessins.

## Sources

- [ISO 2768-1:1989 — Tolérances générales (fiche ISO)](https://www.iso.org/standard/7748.html), consulté le 28 novembre 2026.
- [ISO 286-2 — Système de codification ISO des tolérances (fiche ISO)](https://www.iso.org/standard/54915.html), consulté le 28 novembre 2026.
- [ASME Y14.5 — Dimensioning and Tolerancing](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing), consulté le 28 novembre 2026.

=== en
Too loose a tolerance gives a part that does not assemble; too tight multiplies the price (slower process, inspection, scrap). A good drawing tightens only what is **functional** and sends the rest to a general tolerance. This guide covers ISO 2768-1, ISO 286 fits with a worked example, tolerance stack-up, and what each process can hold.

## Module 1 — ISO 2768-1 general tolerances

ISO 2768-1 defines default tolerances for linear dimensions without an indicated tolerance, in four classes: **f** (fine), **m** (medium), **c** (coarse), **v** (very coarse). It is called up in the title block, for example “ISO 2768-m”. Values for linear dimensions (mm):

| Size range (mm) | f | m | c | v |
|---|--:|--:|--:|--:|
| 0.5 to 3 | ±0.05 | ±0.1 | ±0.2 | — |
| > 3 to 6 | ±0.05 | ±0.1 | ±0.3 | ±0.5 |
| > 6 to 30 | ±0.1 | ±0.2 | ±0.5 | ±1 |
| > 30 to 120 | ±0.15 | ±0.3 | ±0.8 | ±1.5 |
| > 120 to 400 | ±0.2 | ±0.5 | ±1.2 | ±2.5 |
| > 400 to 1000 | ±0.3 | ±0.8 | ±2 | ±4 |
| > 1000 to 2000 | ±0.5 | ±1.2 | ±3 | ±6 |
| > 2000 to 4000 | — | ±2 | ±4 | ±8 |

> [!NOTE] This table reproduces the standard’s values as widely published; the official standard (bought from ISO or the Standards Council of Canada) governs. ISO 2768-2 covers general geometric tolerances (classes H, K, L).

> [!EXAMPLE] **Title block “ISO 2768-m”**: an untoleranced 150 mm dimension means 150 ± 0.5 mm; a 25 mm dimension means 25 ± 0.2 mm. In class “c”, the same dimensions become ±1.2 and ±0.5 mm.

## Module 2 — ISO 286 fits (shafts and holes)

For a bearing, pin or shaft you use a **fit**: a letter (position) and a number (IT grade). Common examples: **H7/g6** (sliding), **H7/h6** (locational clearance), **H7/p6** (interference). Deviations depend on diameter.

> [!EXAMPLE] **H7/g6 at Ø 20 mm** (ISO 286-2 table values for the 18 to 30 mm range; check the standard or your supplier’s table).
> - H7 hole: 20.000 to **20.021** mm (IT7 = 21 µm).
> - g6 shaft: 19.980 to **19.993** mm (upper deviation −7 µm, IT6 = 13 µm).
> - Clearance: from 20.000 − 19.993 = **0.007 mm** to 20.021 − 19.980 = **0.041 mm**.

These are machining tolerances (boring, grinding), not cutting tolerances.

## Module 3 — Tolerance stack-up: chain or datum

> [!EXAMPLE] **Four holes spaced 50 mm apart, each dimension ±0.2 mm.**
> - Dimensioned **in a chain** (edge → hole 1 → hole 2 → hole 3 → hole 4, four dimensions): the last hole’s position relative to the edge can vary by 4 × 0.2 = **±0.8 mm** worst case (±0.6 mm relative to the first hole, which involves only three dimensions).
> - Dimensioned **from a datum** (all from the edge): each hole stays within **±0.2 mm** of the datum.
> - A statistical estimate (root sum square) of the chain gives 0.2 × √4 = ±0.4 mm, but the worst case is still possible.

## Module 4 — What each process holds

Real capability depends on the machine, thickness and shop. Always ask the maker or job shop for its published capability; failing that, reason like this:

| Process | What limits precision | Drawing advice |
|---|---|---|
| Plasma | Kerf width and bevel, heat, torch condition | Loose tolerances; drill or ream critical holes |
| Fiber laser | Expansion, thickness, settings | Tighter than plasma; check with the shop |
| Waterjet | Taper, speed | State the reference face; taper-compensating head if critical |
| Press brake | Angle, radius, thickness variation | Dimension from one datum; avoid chains across several bends |
| Milling / turning | Machine, tool, fixturing, temperature | Tighten only functional surfaces |

## Module 5 — Functional dimensioning: the basics

1. **Choose datums** that match the real assembly.
2. **Dimension from those datums**, not in a chain (Module 3).
3. **Tighten only what touches** another part.
4. **Send the rest** to a general tolerance in the title block.
5. **Specify surface finish** only where it matters.
6. **In bent sheet metal**, dimension flanges outside or inside consistently with the shop’s method (see [[bend-allowance]]).

For geometric tolerancing (GD&T), see [[reading-drawings-gdt]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| “±0.01” everywhere out of habit | Price explodes, part no better | General tolerance + functional dimensions only |
| Dimension chain across three bends | Impossible to hold | Dimension from a datum |
| No general tolerance in the title block | Every dimension becomes a discussion | State ISO 2768-m (or your block) |
| H7 fit on a plasma hole | Scrap or dispute | Cut undersize, then ream |
| Fit without checking the table | Wrong clearance or interference | Read ISO 286-2 deviations for the diameter |

## Checklist

- [ ] General tolerance stated in the title block
- [ ] Datums chosen from the assembly
- [ ] Dimensions from datums, not chained
- [ ] Tight tolerances only on functional surfaces
- [ ] Fits checked in the ISO 286-2 table
- [ ] Process capability confirmed with the shop

## FAQ

### ISO 2768 or ASME Y14.5?
ISO 2768 gives default general tolerances; ASME Y14.5 (and ISO 1101 / GPS) define geometric dimensioning (GD&T). In North America many drawings follow ASME for geometry and state a block tolerance in the title block.

### Which ISO 2768 class for cut sheet metal?
Often “m” or “c” depending on process and thickness. Confirm with the fabricating shop’s capability.

## For Michaël to review

- Tolerances actually held on your plasma tables and press brake.
- The tolerance block used on your drawings.

## Sources

- [ISO 2768-1:1989 — General tolerances (ISO page)](https://www.iso.org/standard/7748.html), consulted November 28, 2026.
- [ISO 286-2 — ISO code system for tolerances (ISO page)](https://www.iso.org/standard/54915.html), consulted November 28, 2026.
- [ASME Y14.5 — Dimensioning and Tolerancing](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing), consulted November 28, 2026.
