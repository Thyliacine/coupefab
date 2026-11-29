---
id: fixturing
hub: shop
order: 44
nav: Montage et serrage | Fixturing and workholding
kicker: Atelier · montage | Shop · workholding
level: intermediaire
schema: HowTo
tags: fixturing, workholding, montage, serrage, étau, vise, kurt, mors doux, soft jaws, parallèles, parallels, dummy part, jaw lift, 3-2-1, butée, stop, répétabilité, 5 axes
related: cnc-mill, five-axis, work-offsets, tolerances
fr_slug: montage-serrage-etau-mors-doux
en_slug: fixturing-workholding-vise-soft-jaws
fr_title: Montage et serrage : étau, mors doux et butées pour des pièces répétables
en_title: Fixturing and workholding: vises, soft jaws and stops for repeatable parts
fr_desc: Serrer correctement dans un étau (centrage, hauteur, pièce factice), utiliser parallèles et mors doux, poser des butées pour la répétabilité, et préparer un montage pour le 5 axes.
en_desc: Clamping correctly in a vise (centering, height, dummy part), using parallels and soft jaws, adding stops for repeatability, and preparing a fixture for 5-axis work.
reviewed: 2026-11-28
---
=== fr
Le montage décide de la précision avant même le premier copeau. Une pièce qui bouge, un mors qui se soulève ou une butée absente coûtent plus cher qu’un mauvais outil. Ce guide couvre l’étau de fraisage, l’outil de serrage le plus courant en atelier, avec les chiffres de serrage d’un fabricant, un calcul de tenue de la pièce, les mors doux, la répétabilité et les montages pour le 5 axes.

## Module 1 — Serrer correctement dans un étau

D’après le manuel des étaux Kurt :

1. **Monter l’étau** sur une table propre et plane ; nettoyer le dessous de l’étau.
2. **Centrer la pièce** dans les mors, appuyée sur les glissières ou sur des parallèles.
3. **Hauteur** : avec des parallèles ou des mors à gradins, le dessous de la pièce doit rester **au niveau ou sous le haut des mors**. Serrer trop haut ou d’un seul côté fait soulever le mors mobile (*jaw lift*) et fait perdre la précision.
4. **Serrage d’un seul côté** : ajouter une **pièce factice** (*dummy*) de même épaisseur de l’autre côté.
5. **Couple** : utiliser la manivelle fournie. Rallonges, clés à chocs, barres de levier et coups de marteau abîment la vis et la butée à billes (et annulent la garantie). Besoin de plus de force ? Il faut un étau plus gros.
6. **Plaques de mors** : toujours les utiliser pour protéger les surfaces d’appui des mors.

> [!WARN] Un mors qui se soulève donne une pièce qui n’est plus d’équerre, sans signe évident pendant l’usinage. Vérifiez au comparateur après serrage sur une pièce critique.

## Module 2 — Couple, force de serrage et tenue de la pièce

Le manuel du Kurt D100 donne la force de serrage selon le couple appliqué à la manivelle :

| Couple (pi·lb) | Force de serrage (lb) |
|---|---|
| 20 | 1 698 |
| 40 | 3 300 |
| 80 | 6 623 |
| 120 | 9 970 |

Sur cet étau à conception AngLock, chaque livre de force horizontale induit environ **une demi-livre vers le bas**, ce qui plaque la pièce et limite le soulèvement du mors.

> [!EXAMPLE] **La pièce va-t-elle glisser ?** (calcul de principe ; coefficient de frottement de 0,2 supposé).
> - Serrage à 40 pi·lb : 3 300 lb.
> - Deux faces de contact : résistance au glissement ≈ 0,2 × 3 300 × 2 = **1 320 lb** (≈ 5,9 kN).
> - Effort de coupe estimé pour une passe de 3 mm × 0,1 mm/dent dans un acier doux (Sandvik : kc1 = 1 500 N/mm², mc = 0,25, d’où kc ≈ 1 500 × 0,1^−0,25 ≈ 2 700 N/mm² à 0,1 mm d’épaisseur de copeau) : 2 700 × 0,3 ≈ 810 N ≈ **180 lb**.
> - Marge confortable ici ; elle fond si la surface de contact est réduite (pièce mince, mors trop haut) ou si la passe est beaucoup plus lourde.
> Monter le couple au-delà de ce que prévoit le fabricant n’est pas la réponse : agrandissez la surface d’appui, ajoutez une butée qui reprend l’effort, ou passez à un étau plus gros.

## Module 3 — Mors doux

Les **mors doux** (aluminium ou acier doux) sont usinés sur la machine à la forme de la pièce. Ils servent pour :

- les pièces de forme ou déjà usinées (deuxième opération) ;
- les séries, avec une butée intégrée ;
- les pièces fragiles qu’il ne faut pas marquer.

Bonne pratique d’atelier (ce n’est pas une consigne tirée du manuel Kurt) : usiner les mors **serrés sur une cale** à la même force de serrage que la production, pour que la forme corresponde à l’état serré.

## Module 4 — Répétabilité : butées et origines

- **Butée fixe** sur le mors fixe ou l’étau : chaque pièce se place au même endroit, l’origine (voir [[work-offsets]]) reste valide.
- **Principe 3-2-1** pour les montages dédiés : trois appuis définissent un plan, deux une ligne, un un point ; le serrage pousse la pièce vers ces appuis, jamais contre eux.
- **Placer les appuis** pour que l’effort de coupe pousse vers la butée et le mors fixe, pas vers le mors mobile.
- **Repérer** les montages (numéro, origine, programme) pour les remonter sans repalper (voir [[probing]]).

## Module 5 — Montage pour le 5 axes

En 5 axes, l’accès à la pièce compte autant que la force de serrage. Étaux 5 axes, queues d’aronde et montages surélevés dégagent l’outil des mors et de la table. Simulez toujours le montage dans la FAO (voir [[five-axis]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Petite pièce serrée tout en haut des mors | Soulèvement et vibrations | Parallèles, dessous au niveau du haut des mors |
| Frapper la pièce au marteau après serrage complet | Pièce mal assise, mors marqué | Serrer légèrement, asseoir, puis serrer |
| Copeaux sous la pièce ou les parallèles | Pièce hors d’équerre | Nettoyer avant chaque pièce |
| Mors doux usinés sans cale ni serrage | Forme fausse une fois serrée | Usiner à l’état serré |
| Rallonge sur la manivelle | Vis et butée abîmées | Couple du fabricant, étau plus gros au besoin |

## Liste de vérification

- [ ] Étau propre, aligné au comparateur
- [ ] Pièce centrée, dessous au niveau ou sous le haut des mors
- [ ] Pièce factice si serrage d’un seul côté
- [ ] Couple conforme au tableau du fabricant
- [ ] Butée en place pour les séries ; effort de coupe vers le mors fixe
- [ ] Montage modélisé dans la FAO (collisions)

## FAQ

### Mors doux en aluminium ou en acier ?
Aluminium pour usiner vite et protéger les pièces ; acier doux pour les séries longues ou les pièces lourdes.

### Comment savoir si mon mors se soulève ?
Comparateur sur le haut du mors mobile pendant le serrage, ou contrôle d’équerre de la pièce après usinage.

### Quand passer à un montage dédié ?
Quand l’étau ne tient pas la pièce de façon stable, quand plusieurs pièces par cycle sont rentables, ou pour le 5 axes.

## À valider en atelier (Michaël)

- Étaux et systèmes de montage utilisés chez vous (marques, mors doux).
- Couple de serrage habituel par type de pièce.

## Sources

- [Kurt Workholding — Manuel de l’étau D100 AngLock (PDF)](https://www.kurtworkholding.com/wp-content/uploads/2026/03/Kurt_D100_Manual_2026-03-24.pdf) : montage, centrage, hauteur des parallèles, pièce factice, manivelle seulement, tableau couple–force, effet AngLock. Consulté le 28 novembre 2026.
- [Kurt Workholding — How to Machine Better Parts with Soft Jaws (webinaire)](https://www.kurtworkholding.com/workholding-tips/how-to-machine-better-parts-with-soft-jaws-webinar/), consulté le 28 novembre 2026.
- [Carr Lane — Locating & clamping principles](https://www.carrlane.com/engineering-resources/fixture-design-principles/locating-clamping-principles) : méthode 3-2-1, effort de coupe vers le mors fixe, serrage dirigé vers les appuis. Consulté le 28 novembre 2026.
- [Enerpac — The 3-2-1 locating principle](https://www.enerpac.com/en-US/resources/education/the-321-locating-principle). Consulté le 28 novembre 2026.
- [Tormach — John Saunders’ guide to CNC vises](https://tormach.com/articles/john-saunders-talks-vises) : soulèvement du mors, cales, couple constant. Consulté le 28 novembre 2026.
- [CIMCO — Vise and accessories](https://www.cimco.com/documentation/online/cncbook/en/Ch10_ViseAndAccessories.html) : mors doux usinés sur une cale serrée au même couple. Consulté le 28 novembre 2026.
- [VersaBuilt — MultiGrip workholding design manual (PDF)](https://www.versabuilt.com/wp-content/uploads/2026/04/09f-MultiGrip-Workholding-Design-Manual.pdf) : poche usinée avec cale entre les mors. Consulté le 28 novembre 2026.
- [Sandvik Coromant — Workpiece materials (kc1 table, P1.1.Z.AN = 1500 N/mm², mc 0.25)](https://www.sandvik.coromant.com/en-gb/knowledge/materials/workpiece-materials) et [ISCAR — Milling Applications and Cutter Basics Guide (PDF)](https://www.iscar.com/Catalogs/Publication/Reference_Guide/english_1/Milling_Applications_and_Cutter_Basics_Guide/Milling_Applications_and_Cutter_Basics_Guide.pdf) : kc = kc1 × hm^−mc. Consulté le 28 novembre 2026.

=== en
Workholding decides accuracy before the first chip. A part that moves, a jaw that lifts or a missing stop cost more than a bad tool. This guide covers the milling vise, the most common workholding in the shop, with a builder’s clamping figures, a part-holding calculation, soft jaws, repeatability and fixturing for 5-axis.

## Module 1 — Clamping correctly in a vise

From Kurt’s vise manual:

1. **Mount the vise** on a clean, flat table; clean the underside of the vise.
2. **Centre the part** in the jaws, resting on the ways or on parallels.
3. **Height**: with parallels or step jaws, the bottom of the part must stay **level with or below the top of the jaws**. Clamping too high or on one side lifts the moving jaw (*jaw lift*) and costs accuracy.
4. **One-sided clamping**: add a **dummy part** of the same thickness on the other side.
5. **Torque**: use the supplied handle. Extensions, impact wrenches, breaker bars and hammer blows damage the screw and thrust bearing (and void the warranty). Need more force? You need a bigger vise.
6. **Jaw plates**: always use them to protect the jaw seating surfaces.

> [!WARN] A lifting jaw gives a part that is no longer square, with no obvious sign during machining. Check with an indicator after clamping on a critical part.

## Module 2 — Torque, clamping force and part holding

The Kurt D100 manual gives clamping force by handle torque:

| Torque (ft-lb) | Clamping force (lb) |
|---|---|
| 20 | 1,698 |
| 40 | 3,300 |
| 80 | 6,623 |
| 120 | 9,970 |

On this AngLock design, each pound of horizontal force induces about **half a pound downward**, pulling the part down and limiting jaw lift.

> [!EXAMPLE] **Will the part slide?** (principle calculation; friction coefficient of 0.2 assumed).
> - Clamped at 40 ft-lb: 3,300 lb.
> - Two contact faces: slip resistance ≈ 0.2 × 3,300 × 2 = **1,320 lb** (≈ 5.9 kN).
> - Estimated cutting force for a 3 mm × 0.1 mm/tooth pass in low-carbon steel (Sandvik: kc1 = 1,500 N/mm², mc = 0.25, so kc ≈ 1,500 × 0.1^−0.25 ≈ 2,700 N/mm² at a 0.1 mm chip thickness): 2,700 × 0.3 ≈ 810 N ≈ **180 lb**.
> - Comfortable margin here; it shrinks if contact area is small (thin part, jaws too high) or the pass is much heavier.
> Cranking past the builder’s torque is not the answer: increase seating area, add a stop that takes the load, or move to a bigger vise.

## Module 3 — Soft jaws

**Soft jaws** (aluminum or mild steel) are machined on the machine to the part’s shape. They’re used for:

- shaped or already-machined parts (second operation);
- production runs, with a built-in stop;
- delicate parts that must not be marked.

Shop practice (not an instruction from the Kurt manual): machine the jaws **clamped on a spacer** at production clamping force, so the shape matches the clamped state.

## Module 4 — Repeatability: stops and offsets

- **Fixed stop** on the fixed jaw or vise: each part sits in the same place and the work offset (see [[work-offsets]]) stays valid.
- **3-2-1 principle** for dedicated fixtures: three supports define a plane, two a line, one a point; clamping pushes the part toward those supports, never against them.
- **Place supports** so cutting force pushes toward the stop and fixed jaw, not toward the moving jaw.
- **Label** fixtures (number, offset, program) so they can be reinstalled without re-probing (see [[probing]]).

## Module 5 — Fixturing for 5-axis

In 5-axis, access to the part matters as much as clamping force. 5-axis vises, dovetails and raised fixtures keep the tool clear of jaws and table. Always simulate the fixture in CAM (see [[five-axis]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Small part clamped at the very top of the jaws | Lift and chatter | Parallels, bottom level with jaw top |
| Hammering the part down after full clamping | Badly seated part, marked jaw | Snug, seat, then clamp |
| Chips under the part or parallels | Part out of square | Clean before every part |
| Soft jaws cut without a spacer or clamping | Wrong shape once clamped | Machine in the clamped state |
| Extension on the handle | Damaged screw and bearing | Builder’s torque, bigger vise if needed |

## Checklist

- [ ] Vise clean, indicated in
- [ ] Part centred, bottom level with or below jaw top
- [ ] Dummy part if clamping on one side
- [ ] Torque per the builder’s table
- [ ] Stop in place for runs; cutting force toward the fixed jaw
- [ ] Fixture modelled in CAM (collisions)

## FAQ

### Aluminum or steel soft jaws?
Aluminum to machine fast and protect parts; mild steel for long runs or heavy parts.

### How do I know if my jaw is lifting?
Indicator on top of the moving jaw while clamping, or a squareness check on the part after machining.

### When do I move to a dedicated fixture?
When the vise can’t hold the part stably, when several parts per cycle pay off, or for 5-axis.

## For Michaël to review

- Vises and workholding systems you use (brands, soft jaws).
- Usual clamping torque by part type.

## Sources

- [Kurt Workholding — D100 AngLock vise manual (PDF)](https://www.kurtworkholding.com/wp-content/uploads/2026/03/Kurt_D100_Manual_2026-03-24.pdf): mounting, centring, parallel height, dummy part, handle only, torque–force table, AngLock effect. Consulted November 28, 2026.
- [Kurt Workholding — How to Machine Better Parts with Soft Jaws (webinar)](https://www.kurtworkholding.com/workholding-tips/how-to-machine-better-parts-with-soft-jaws-webinar/), consulted November 28, 2026.
- [Carr Lane — Locating & clamping principles](https://www.carrlane.com/engineering-resources/fixture-design-principles/locating-clamping-principles): 3-2-1 method, cutting force into the solid jaw, clamping toward the locators. Consulted November 28, 2026.
- [Enerpac — The 3-2-1 locating principle](https://www.enerpac.com/en-US/resources/education/the-321-locating-principle). Consulted November 28, 2026.
- [Tormach — John Saunders’ guide to CNC vises](https://tormach.com/articles/john-saunders-talks-vises): jaw lift, parallels, repeatable torque. Consulted November 28, 2026.
- [CIMCO — Vise and accessories](https://www.cimco.com/documentation/online/cncbook/en/Ch10_ViseAndAccessories.html): soft jaws cut on a spacer clamped at the same torque. Consulted November 28, 2026.
- [VersaBuilt — MultiGrip workholding design manual (PDF)](https://www.versabuilt.com/wp-content/uploads/2026/04/09f-MultiGrip-Workholding-Design-Manual.pdf): pocket machined with a spacer between the jaws. Consulted November 28, 2026.
- [Sandvik Coromant — Workpiece materials (kc1 table, P1.1.Z.AN = 1500 N/mm², mc 0.25)](https://www.sandvik.coromant.com/en-gb/knowledge/materials/workpiece-materials) and [ISCAR — Milling Applications and Cutter Basics Guide (PDF)](https://www.iscar.com/Catalogs/Publication/Reference_Guide/english_1/Milling_Applications_and_Cutter_Basics_Guide/Milling_Applications_and_Cutter_Basics_Guide.pdf): kc = kc1 × hm^−mc. Consulted November 28, 2026.
