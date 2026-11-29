---
id: cnc-router
hub: process
order: 4
nav: Routeur CNC | CNC router
kicker: Procédé · usinage | Process · machining
level: debutant
schema: Article
tags: router, cnc router, wood, aluminum, plastics, spoilboard, vacuum table, vectric, ugs, grbl, chip load
related: feeds-speeds, vectric, ugs-grbl, work-offsets
fr_slug: routeur-cnc
en_slug: cnc-router
fr_title: Routeur CNC : bois, plastiques et aluminium, de la fixation au premier fichier
en_title: CNC router: wood, plastics and aluminum, from workholding to the first file
fr_desc: Comment fonctionne un routeur CNC, choisir les fraises, fixer la pièce (table à vide, martyr, brides), régler l’origine, calculer la charge de copeau et éviter les brûlures et les pièces qui bougent.
en_desc: How a CNC router works, choosing bits, holding the work (vacuum table, spoilboard, clamps), setting zero, computing chip load and avoiding burns and moving parts.
reviewed: 2026-11-28
---
=== fr
Le routeur CNC est une machine à portique, à broche rapide, conçue pour les grands panneaux : bois, MDF, contreplaqué, plastiques, composites et, avec prudence, aluminium. Il est moins rigide qu’une fraiseuse : on compense par des passes moins engagées et une bonne gestion des copeaux. La moitié de la qualité vient du choix de la fraise et de la fixation de la pièce ; l’autre moitié, de l’avance calculée à partir de la charge de copeau. Ce guide suit cet ordre.

## Module 1 — La chaîne type

| Étape | Outils courants |
|---|---|
| Dessin et parcours | Vectric VCarve/Aspire, Fusion, Carbide Create, FreeCAD CAM |
| Envoi du G-code | Commande de la machine, UGS (grbl), Mach4, LinuxCNC, Masso |
| Origine et outils | Plaque de touche, palpeur, mesureur d’outil |

Voir [[vectric]], [[ugs-grbl]], [[fusion-cam]] et [[masso]].

## Module 2 — Choisir la fraise

| Type | Effet | Quand |
|---|---|---|
| Hélice montante (*up-cut*) | Évacue les copeaux vers le haut ; arrache un peu le dessus | Rainures profondes, aluminium |
| Hélice descendante (*down-cut*) | Dessus net ; pousse les copeaux vers le bas | Contreplaqué, mélamine, faibles profondeurs |
| Compression | Dessus et dessous nets | Panneaux plaqués, découpe traversante (profondeur ≥ partie montante) |
| Simple goujure « O-flute » | Grande évacuation | Plastiques, aluminium |
| Fraise en V | Gravure, V-carving | Lettrage, chanfreins |

Voir [[router-tearout]] pour les arrachements et le choix de l’hélice selon la face visible.

## Module 3 — Fixer la pièce

1. **Table martyre** (*spoilboard*) surfacée pour être parallèle aux axes.
2. **Table à vide** pour les panneaux : efficace sur les grandes pièces, moins sur les petites qui se détachent en fin de coupe.
3. **Brides, vis, ruban double face** pour les pièces isolées, loin de la trajectoire.
4. **Attaches** (*tabs*) dans la FAO, ou une **peau** de 0,3 à 0,5 mm, pour retenir les pièces jusqu’à la fin.

> [!WARN] Une pièce qui se libère en fin de coupe peut être projetée. Attaches, ordre de coupe et lunettes, toujours.

## Module 4 — Charge de copeau, avance et brûlures

Les fabricants de fraises (Amana, Onsrud, Harvey…) donnent une **charge de copeau** par diamètre et matière.

> [!FORMULA] avance = tr/min × nombre de goujures × charge de copeau

> [!EXAMPLE] **Fraise droite Ø 1/4 po (6,35 mm), 2 goujures, 18 000 tr/min, contreplaqué** (tableau Amana).
> - Charge de copeau : 0,0031 po (≈ 0,079 mm) par dent.
> - Avance : 18 000 × 2 × 0,0031 ≈ **112 po/min** (Amana arrondit à 110 po/min, ≈ 2 800 mm/min).
> - Même fraise, même régime, à 50 po/min : charge = 50 ÷ (18 000 × 2) ≈ **0,0014 po**, moins de la moitié. L’outil frotte et chauffe : **brûlures**.
> - Profondeur de 2 × D : Amana et Onsrud recommandent de réduire l’avance (ou la charge par dent) de **25 %** ; à 3 × D, de **50 %**.

> [!NOTE] Des brûlures sur le bois signalent presque toujours une avance trop **lente** pour le régime, ou une fraise émoussée, pas une avance trop rapide. Avant de baisser le régime, augmentez l’avance. Voir [[feeds-speeds]] et l’amincissement du copeau en petite prise latérale dans [[milling-troubleshooting]].

## Module 5 — L’origine Z et la coupe traversante

- Pour une **gravure** ou une poche : origine Z sur le **dessus de la pièce**.
- Pour une **découpe traversante** dans un panneau d’épaisseur variable : origine Z sur le **dessus du martyr** (par exemple dans `G55`) et profondeur à quelques dixièmes sous zéro. L’épaisseur réelle du panneau ne compte plus.
- Faites l’origine Z sur la **même surface** que celle choisie dans la FAO.

## Module 6 — Aluminium au routeur

Possible avec : fraise 1 ou 2 goujures pour l’aluminium, faible profondeur ou engagement réduit (parcours adaptatif), lubrification par brouillard ou air, et une machine rigide. Commencez prudemment et écoutez. Voir [[aluminum]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Origine Z sur le dessus d’un panneau variable pour une coupe traversante | Coupe incomplète ou martyr entamé | Origine sur le martyr |
| Coins intérieurs vifs dessinés | La fraise laisse son rayon | Rayons au dessin ; voir [[dxf-best-practices]] |
| Pas d’attaches | Pièces qui bougent et se font entamer | Attaches ou peau |
| Avance trop lente | Brûlures, fraise usée | Avance = tr/min × goujures × charge |
| Poussière fine sans captation | Santé, risque d’incendie | Captation en marche ; voir [[safety]] |

## Liste de vérification

- [ ] Table martyre surfacée et parallèle aux axes
- [ ] Fraise adaptée (montante, descendante, compression, O-flute, V) à la matière et à la coupe
- [ ] Avance calculée à partir de la charge de copeau du fabricant de fraise, réduite en grande profondeur
- [ ] Pièce tenue (vide, brides, vis, ruban) loin de la trajectoire ; attaches dans la FAO
- [ ] Origine Z prise au bon endroit (dessus du martyr pour une coupe traversante)
- [ ] Captation de poussière en marche
- [ ] Lunettes de protection

## FAQ

### Un routeur peut-il couper de l’acier ?
Pas comme mode de travail normal. Pour l’acier, voyez plasma, laser, jet d’eau ou fraiseuse.

### Table à vide ou brides ?
Table à vide pour les panneaux répétitifs ; brides pour les pièces uniques et épaisses. Beaucoup d’ateliers combinent les deux.

### Mon régime maximal est 12 000 tr/min, pas 18 000. Que faire ?
Gardez la même charge de copeau et recalculez l’avance : 12 000 × 2 × 0,0031 ≈ 74 po/min pour l’exemple ci-dessus.

## À valider en atelier (Michaël)

- Fraises et charges de copeau utilisées chez nous par matière.
- Méthode de fixation privilégiée (vide, brides, ruban).

## Sources

- [Amana Tool — Solid carbide straight plunge router bits, speed chart (PDF)](https://www.amanatool.com/pub/media/productattachments/Solid-Carbide-and-Carbide-Tipped-Straight-Plunge-Speed-Chart.pdf) : 18 000 tr/min, charges de copeau par matière, formules. Consulté le 28 novembre 2026.
- [Amana Tool — Spektra spiral ball nose speed chart (PDF)](https://www.amanatool.com/pub/media/productattachments/Spektra-Spiral-Ball-Nose-Speed-Chart-v11.pdf) : réduction d’avance à 2 × D et 3 × D.
- [Onsrud — Data recommendations, softwood (PDF)](https://onsrud.com/images/Soft%20Wood.pdf) : formules de charge par dent, réduction de 25 % à 2 × D et 50 % à 3 × D. Consulté le 28 novembre 2026.
- [Vectric — VCarve](https://www.vectric.com/products/vcarve/), consulté le 28 novembre 2026.
- [Harvey Performance — Combattre l’amincissement du copeau](https://www.harveyperformance.com/in-the-loupe/combat-chip-thinning/).
- [grbl — Wiki](https://github.com/gnea/grbl/wiki).

=== en
A CNC router is a gantry machine with a fast spindle, built for large panels: wood, MDF, plywood, plastics, composites and, with care, aluminium. It is less rigid than a mill: you compensate with lighter engagement and good chip management. Half the quality comes from the choice of bit and how the part is held; the other half from a feed calculated from chip load. This guide follows that order.

## Module 1 — The typical chain

| Step | Common tools |
|---|---|
| Design and toolpaths | Vectric VCarve/Aspire, Fusion, Carbide Create, FreeCAD CAM |
| Sending G-code | Machine control, UGS (grbl), Mach4, LinuxCNC, Masso |
| Zero and tools | Touch plate, probe, tool setter |

See [[vectric]], [[ugs-grbl]], [[fusion-cam]] and [[masso]].

## Module 2 — Choosing the bit

| Type | Effect | When |
|---|---|---|
| Up-cut spiral | Lifts chips out; slightly tears the top | Deep slots, aluminium |
| Down-cut spiral | Clean top; pushes chips down | Plywood, melamine, shallow depths |
| Compression | Clean top and bottom | Veneered panels, through cuts (depth ≥ up-cut portion) |
| Single-flute “O-flute” | Big chip clearance | Plastics, aluminium |
| V-bit | Engraving, V-carving | Lettering, chamfers |

See [[router-tearout]] for tear-out and choosing the spiral by visible face.

## Module 3 — Holding the part

1. **Spoilboard** surfaced parallel to the axes.
2. **Vacuum table** for panels: effective on large parts, less so on small ones that break free at the end.
3. **Clamps, screws, double-sided tape** for single parts, away from the toolpath.
4. **Tabs** in CAM, or an **onion skin** of 0.3 to 0.5 mm, to hold parts until the end.

> [!WARN] A part that breaks free at the end of a cut can be thrown. Tabs, cut order and safety glasses, always.

## Module 4 — Chip load, feed and burning

Bit makers (Amana, Onsrud, Harvey…) publish a **chip load** by diameter and material.

> [!FORMULA] feed = RPM × number of flutes × chip load

> [!EXAMPLE] **1/4 in (6.35 mm) straight bit, 2 flutes, 18,000 RPM, plywood** (Amana chart).
> - Chip load: 0.0031 in (≈ 0.079 mm) per tooth.
> - Feed: 18,000 × 2 × 0.0031 ≈ **112 in/min** (Amana rounds to 110 in/min, ≈ 2,800 mm/min).
> - Same bit, same RPM, at 50 in/min: chip load = 50 ÷ (18,000 × 2) ≈ **0.0014 in**, less than half. The tool rubs and heats: **burning**.
> - At 2 × D depth, Amana and Onsrud recommend cutting feed (or chip load) by **25%**; at 3 × D, by **50%**.

> [!NOTE] Burn marks on wood almost always mean a feed too **slow** for the RPM, or a dull bit, not a feed too fast. Before lowering RPM, raise the feed. See [[feeds-speeds]] and chip thinning at light stepover in [[milling-troubleshooting]].

## Module 5 — Z zero and through cuts

- For **engraving** or a pocket: Z zero on the **top of the part**.
- For a **through cut** in a panel of variable thickness: Z zero on the **top of the spoilboard** (in `G55`, for example) and depth a few tenths below zero. The panel’s real thickness no longer matters.
- Set Z zero on the **same surface** chosen in CAM.

## Module 6 — Aluminium on a router

Possible with: a 1- or 2-flute aluminium bit, shallow depth or reduced engagement (adaptive toolpath), mist or air, and a rigid machine. Start cautiously and listen. See [[aluminum]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Z zero on top of a variable panel for a through cut | Incomplete cut or spoilboard gouged | Zero on the spoilboard |
| Sharp inside corners drawn | The bit leaves its radius | Radii in the drawing; see [[dxf-best-practices]] |
| No tabs | Parts shift and get cut into | Tabs or onion skin |
| Feed too slow | Burning, worn bit | Feed = RPM × flutes × chip load |
| Fine dust with no extraction | Health, fire risk | Extraction running; see [[safety]] |

## Checklist

- [ ] Spoilboard surfaced and parallel to the axes
- [ ] Bit suited (up-cut, down-cut, compression, O-flute, V) to material and cut
- [ ] Feed calculated from the bit maker’s chip load, reduced at deep cuts
- [ ] Part held (vacuum, clamps, screws, tape) away from the toolpath; tabs in CAM
- [ ] Z zero in the right place (spoilboard top for a through cut)
- [ ] Dust extraction running
- [ ] Safety glasses

## FAQ

### Can a router cut steel?
Not as normal work. For steel, look at plasma, laser, waterjet or a mill.

### Vacuum table or clamps?
Vacuum for repetitive panels; clamps for single, thick parts. Many shops combine both.

### My max RPM is 12,000, not 18,000. What now?
Keep the same chip load and recalculate the feed: 12,000 × 2 × 0.0031 ≈ 74 in/min for the example above.

## For Michaël to review

- Bits and chip loads we use by material.
- Preferred workholding (vacuum, clamps, tape).

## Sources

- [Amana Tool — Solid carbide straight plunge router bits, speed chart (PDF)](https://www.amanatool.com/pub/media/productattachments/Solid-Carbide-and-Carbide-Tipped-Straight-Plunge-Speed-Chart.pdf): 18,000 RPM, chip loads by material, formulas. Consulted November 28, 2026.
- [Amana Tool — Spektra spiral ball nose speed chart (PDF)](https://www.amanatool.com/pub/media/productattachments/Spektra-Spiral-Ball-Nose-Speed-Chart-v11.pdf): feed reduction at 2 × D and 3 × D.
- [Onsrud — Data recommendations, softwood (PDF)](https://onsrud.com/images/Soft%20Wood.pdf): chip-load formulas, 25% reduction at 2 × D and 50% at 3 × D. Consulted November 28, 2026.
- [Vectric — VCarve](https://www.vectric.com/products/vcarve/), consulted November 28, 2026.
- [Harvey Performance — How to combat chip thinning](https://www.harveyperformance.com/in-the-loupe/combat-chip-thinning/).
- [grbl — Wiki](https://github.com/gnea/grbl/wiki).
