---
id: deburring
hub: process
order: 72
nav: Ébavurage et finition | Deburring and finishing
kicker: Procédé · après la coupe | Process · after cutting
level: debutant
schema: HowTo
tags: deburring, dross removal, slag, edge rounding, edge break, oxide removal, wide belt, brush, tumbling, vibratory, chamfer, burr, finishing, powder coating
related: laser-troubleshooting, plasma-troubleshooting, weld-prep, quoting
fr_slug: ebavurage-finition
en_slug: deburring-finishing
fr_title: Ébavurage et finition des pièces coupées : scories, bavures, arêtes et oxyde
en_title: Deburring and finishing cut parts: dross, burrs, edges and oxide
fr_desc: Quoi enlever (scories, bavure, arête vive, oxyde de coupe), dans quel ordre, avec quelle méthode (marteau, ponceuse à bande, brosses, tribofinition, machine à large bande), et comment le spécifier sur un dessin.
en_desc: What to remove (dross, burr, sharp edge, cutting oxide), in what order, with which method (hammer, belt sander, brushes, tumbling, wide-belt machine), and how to specify it on a drawing.
reviewed: 2026-11-28
---
=== fr
La découpe laisse presque toujours quelque chose à reprendre : **scories** (métal resolidifié sous la pièce), **bavure** (petite lèvre), **arête vive** qui coupe les mains et accroche mal la peinture, et parfois **oxyde** de coupe sur le chant. L’ébavurage coûte du temps : il doit être prévu dans la soumission (voir [[quoting]]) et réduit à la source par un bon réglage de coupe. Ce guide couvre la réduction à la source, les méthodes par défaut, le choix de l’équipement, la façon de spécifier une arête (ISO 13715) et le calcul du temps.

## Module 1 — D’abord : réduire à la source

- Plasma : vitesse, hauteur et consommables selon la charte ; voir [[plasma-troubleshooting]].
- Laser : buse, centrage, focale, gaz ; voir [[laser-troubleshooting]].
- Une bonne coupe ne demande qu’un léger passage ; une mauvaise coupe peut coûter plus en ébavurage qu’en coupe.

> [!EXAMPLE] **Le temps d’ébavurage se multiplie** (valeurs d’illustration).
> - 200 pièces à 90 s d’ébavurage chacune : 200 × 90 = 18 000 s = **5 h**.
> - Après correction de la vitesse de coupe, 30 s par pièce : 200 × 30 = 6 000 s ≈ **1,7 h**.
> - Gain : environ **3,3 h** sur le lot, sans acheter de machine. Chronométrez une pièce type avant de soumissionner.

## Module 2 — Quoi enlever et comment

| Défaut | Méthode courante | Remarques |
|---|---|---|
| Scories lourdes (plasma, oxycoupage) | Marteau à piquer, burin, poste de décrassage par impact | Les fabricants d’équipements de finition recommandent d’enlever les scories **avant** le ponçage pour ne pas user les abrasifs |
| Bavure fine (laser, poinçonnage) | Ponceuse à bande, machine à large bande, brosses rotatives | Une ou deux passes selon la machine |
| Arête vive → arête cassée ou arrondie | Brosses, tribofinition (vibrateur), lime, chanfreineur | Préciser la valeur voulue (module 4) |
| Oxyde sur le chant (coupe à l’O₂) | Brossage abrasif, meulage | Important avant peinture en poudre ou soudure selon la procédure |
| Coloration thermique sur inox | Décapage/passivation selon les règles de l’art, brossage dédié | Outils réservés à l’inox (voir [[stainless-steel]]) |

## Module 3 — Choisir l’équipement selon le volume

| Volume | Équipement typique |
|---|---|
| Quelques pièces | Lime, meuleuse avec disque à lamelles, ponceuse à bande manuelle |
| Petites séries | Ponceuse à bande stationnaire, outil d’ébavurage de chant, tribofinition |
| Production | Machine à large bande avec brosses (ébavurage et arrondi des deux faces selon modèle) |

> [!TIP] La tribofinition convient surtout aux petites pièces en vrac ; les grandes tôles passent mieux sur machine à large bande ou à la main.

## Module 4 — Spécifier l’arête : ISO 13715

« Casser les arêtes » sans valeur laisse place à l’interprétation. La norme **ISO 13715:2017** donne un symbole d’arête avec un signe et une taille en millimètres :

| Indication | Arête extérieure |
|---|---|
| **+0,3** | Bavure (matière en excès) jusqu’à 0,3 mm acceptée ; pas de retrait de matière |
| **−0,3** | Retrait de matière (arête cassée) jusqu’à 0,3 mm ; **aucune bavure** |
| **−0,1 / −0,5** (deux valeurs) | Retrait entre 0,1 et 0,5 mm ; aucune bavure |
| **±0,05** | Arête « vive » : écart de 0,05 mm au plus, dans un sens ou dans l’autre |

Une forme définie (par exemple chanfrein 1 × 45°) se cote normalement, hors ISO 13715.

> [!EXAMPLE] **Bavure et ajustement** (valeurs d’illustration).
> - Une patte de 20,0 mm doit entrer dans une fente de 20,2 mm : jeu de 0,2 mm.
> - Avec une arête « +0,3 », une bavure de 0,3 mm de chaque côté peut porter la patte à 20,6 mm : elle n’entre plus.
> - Sur cette arête, il faut une indication **−** (aucune bavure), par exemple −0,3.

Indiquez aussi les faces où **aucune** bavure n’est acceptée (faces d’appui, faces visibles) et si l’**oxyde** de coupe doit être retiré (peinture, soudure). Voir [[reading-drawings-gdt]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Poncer des scories lourdes | Abrasifs usés en minutes, pièces chauffées | Décrasser d’abord |
| Mêmes brosses pour acier et inox | Contamination, rouille sur l’inox | Outils dédiés |
| Ne pas chiffrer l’ébavurage | Marge perdue sur le travail | Chronométrer une pièce type |
| « Casser les arêtes » sans valeur | Chacun fait à sa façon | Indication ISO 13715 |
| Arrondir trop les arêtes de pièces de précision | Cotes fonctionnelles hors tolérance | Limiter le retrait (−0,1/−0,3) |

## Liste de vérification avant expédition

- [ ] Aucune scorie détachable au toucher
- [ ] Arêtes conformes au dessin (indication ISO 13715 ou chanfrein coté)
- [ ] Faces visibles sans rayures d’ébavurage si exigé
- [ ] Oxyde retiré si la pièce va en peinture
- [ ] Pièces inox manipulées avec outils dédiés

## FAQ

### Faut-il ébavurer les pièces destinées à la peinture en poudre ?
En général oui : la poudre se retire des arêtes vives (effet de bord) et l’oxyde peut nuire à l’adhérence. Vérifiez avec votre peintre.

### Que veut dire « −0,3 » dans un symbole d’arête ?
Que l’arête doit être sans bavure, avec un retrait de matière de 0 à 0,3 mm ; une arête vive sans bavure est conforme aussi.

## À valider en atelier (Michaël)

- Votre équipement et vos temps d’ébavurage types par épaisseur.
- Les exigences d’arête de vos clients (ISO 13715 ou mentions maison).

## Sources

- [ISO — ISO 13715:2017, Edges of undefined shape: indication and dimensioning](https://www.iso.org/standard/61328.html), consulté le 28 novembre 2026.
- [PartRelay — Edge breaks and deburring: ISO 13715 explained](https://www.partrelay.eu/articles/edge-breaks-deburring-iso-13715), consulté le 28 novembre 2026.
- [Teqram — Sheet metal deburring: methods and process steps](https://teqram.com/en/insights/sheet-metal-deburring/), consulté le 28 novembre 2026.
- [Timesavers — Dross removal machine for sheet metal](https://www.timesaversint.com/knowledge-base/dross-removal-machine/), consulté le 28 novembre 2026.
- [Evotec — Heavy slag removal guide for plasma-cut parts](https://www.evotecgroup.com/newsroom/how-to-remove-heavy-slag-after-plasma-cutting-without-damaging-the-part), consulté le 28 novembre 2026.

=== en
Cutting almost always leaves something to clean up: **dross** (resolidified metal under the part), **burr** (a small lip), a **sharp edge** that cuts hands and holds paint poorly, and sometimes cut **oxide** on the edge. Deburring costs time: it belongs in the quote (see [[quoting]]) and should be reduced at the source with good cut settings. This guide covers reducing it at the source, methods by defect, equipment choice, how to specify an edge (ISO 13715) and the time math.

## Module 1 — First: reduce it at the source

- Plasma: speed, height and consumables per the chart; see [[plasma-troubleshooting]].
- Laser: nozzle, centring, focus, gas; see [[laser-troubleshooting]].
- A good cut needs only a light pass; a bad cut can cost more in deburring than in cutting.

> [!EXAMPLE] **Deburring time multiplies** (illustrative values).
> - 200 parts at 90 s of deburring each: 200 × 90 = 18,000 s = **5 h**.
> - After fixing cut speed, 30 s per part: 200 × 30 = 6,000 s ≈ **1.7 h**.
> - Saving: about **3.3 h** on the batch, without buying a machine. Time a typical part before quoting.

## Module 2 — What to remove and how

| Defect | Common method | Notes |
|---|---|---|
| Heavy dross (plasma, oxyfuel) | Chipping hammer, chisel, impact dross-removal station | Finishing-equipment makers recommend removing dross **before** sanding so abrasives don’t wear out |
| Fine burr (laser, punching) | Belt sander, wide-belt machine, rotary brushes | One or two passes depending on the machine |
| Sharp edge → broken or rounded edge | Brushes, vibratory finishing, file, edge chamfering tool | Specify the value wanted (Module 4) |
| Oxide on the edge (O₂ cut) | Abrasive brushing, grinding | Important before powder coat or welding per the procedure |
| Heat tint on stainless | Pickling/passivation per good practice, dedicated brushing | Stainless-only tools (see [[stainless-steel]]) |

## Module 3 — Equipment by volume

| Volume | Typical equipment |
|---|---|
| A few parts | File, grinder with flap disc, handheld belt sander |
| Small batches | Stationary belt sander, edge deburring tool, vibratory finishing |
| Production | Wide-belt machine with brushes (deburring and rounding both sides depending on model) |

> [!TIP] Vibratory finishing suits small parts in bulk; large sheets do better on a wide-belt machine or by hand.

## Module 4 — Specifying the edge: ISO 13715

“Break edges” with no value is open to interpretation. **ISO 13715:2017** gives an edge symbol with a sign and a size in millimetres:

| Indication | External edge |
|---|---|
| **+0.3** | Burr (excess material) up to 0.3 mm accepted; no material removal |
| **−0.3** | Material removed (broken edge) up to 0.3 mm; **no burr** |
| **−0.1 / −0.5** (two values) | Removal between 0.1 and 0.5 mm; no burr |
| **±0.05** | “Sharp” edge: within 0.05 mm either way |

A defined shape (for example a 1 × 45° chamfer) is dimensioned normally, outside ISO 13715.

> [!EXAMPLE] **Burr and fit** (illustrative values).
> - A 20.0 mm tab must enter a 20.2 mm slot: 0.2 mm clearance.
> - With a “+0.3” edge, a 0.3 mm burr on each side can bring the tab to 20.6 mm: it no longer fits.
> - That edge needs a **−** indication (no burr), for example −0.3.

Also show the faces where **no** burr is accepted (bearing faces, visible faces) and whether cut **oxide** must be removed (paint, welding). See [[reading-drawings-gdt]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Sanding heavy dross | Abrasives gone in minutes, hot parts | De-dross first |
| Same brushes for steel and stainless | Contamination, rust on stainless | Dedicated tools |
| Not costing deburring | Margin lost on the job | Time a typical part |
| “Break edges” with no value | Everyone does it differently | ISO 13715 indication |
| Over-rounding edges on precision parts | Functional dimensions out of tolerance | Limit removal (−0.1/−0.3) |

## Pre-shipping checklist

- [ ] No dross that comes off by hand
- [ ] Edges per the drawing (ISO 13715 indication or dimensioned chamfer)
- [ ] Visible faces free of deburring scratches if required
- [ ] Oxide removed if the part goes to paint
- [ ] Stainless parts handled with dedicated tools

## FAQ

### Should parts going to powder coat be deburred?
Generally yes: powder pulls back from sharp edges (edge effect) and oxide can hurt adhesion. Check with your coater.

### What does “−0.3” mean in an edge symbol?
That the edge must be burr-free, with material removed from 0 to 0.3 mm; a sharp, burr-free edge also conforms.

## For Michaël to review

- Your equipment and typical deburring times by thickness.
- Your customers’ edge requirements (ISO 13715 or in-house notes).

## Sources

- [ISO — ISO 13715:2017, Edges of undefined shape: indication and dimensioning](https://www.iso.org/standard/61328.html), consulted November 28, 2026.
- [PartRelay — Edge breaks and deburring: ISO 13715 explained](https://www.partrelay.eu/articles/edge-breaks-deburring-iso-13715), consulted November 28, 2026.
- [Teqram — Sheet metal deburring: methods and process steps](https://teqram.com/en/insights/sheet-metal-deburring/), consulted November 28, 2026.
- [Timesavers — Dross removal machine for sheet metal](https://www.timesaversint.com/knowledge-base/dross-removal-machine/), consulted November 28, 2026.
- [Evotec — Heavy slag removal guide for plasma-cut parts](https://www.evotecgroup.com/newsroom/how-to-remove-heavy-slag-after-plasma-cutting-without-damaging-the-part), consulted November 28, 2026.
