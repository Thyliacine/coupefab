---
id: router-tearout
hub: troubleshooting
order: 40
nav: Arrachements au routeur | Router tear-out
kicker: Dépannage · routeur | Troubleshooting · router
level: debutant
schema: HowTo
tags: router, routeur, tear-out, arrachement, éclats, plywood, contreplaqué, mélamine, laminate, upcut, downcut, compression bit, fraise à compression, ramp, rampe, chip load, mdf, fuzzing
related: cnc-router, feeds-speeds, vectric, milling-troubleshooting
fr_slug: routeur-arrachements-eclats
en_slug: router-tear-out-chipping
fr_title: Routeur CNC : éliminer les arrachements et les éclats dans le contreplaqué et la mélamine
en_title: CNC router: eliminating tear-out and chipping in plywood and melamine
fr_desc: Choisir entre fraise montante, descendante et à compression, régler la première passe d’une fraise à compression, entrer en rampe, et diagnostiquer les éclats en dessus ou en dessous du panneau.
en_desc: Choosing between upcut, downcut and compression bits, setting a compression bit’s first pass, ramping in, and diagnosing chipping on the top or bottom face of the sheet.
reviewed: 2026-11-28
---
=== fr
Les **arrachements** (éclats de placage, fibres soulevées) au routeur viennent surtout du **sens de l’hélice** de la fraise par rapport à la face visible, puis de l’usure et des conditions de coupe. La bonne nouvelle : la plupart se règlent en choisissant la bonne géométrie et en l’utilisant correctement. Ce guide compare les trois géométries, chiffre la règle de la fraise à compression, montre le calcul de charge par dent qui évite le frottement, et donne un tableau de diagnostic.

## Module 1 — Montante, descendante ou compression

| Géométrie | Effet | Bon pour | Attention |
|---|---|---|---|
| **Montante** (*upcut*) | Remonte les copeaux, bonne évacuation | Bois, plastiques, mousses ; rainures profondes ; **MDF** | Peut arracher la face du dessus et soulever la pièce si le vacuum est faible |
| **Descendante** (*downcut*) | Pousse vers le bas, dessus net, pièce plaquée | Contreplaqué plaqué, découpe de pièces en bois massif à passes légères ; poches peu profondes | Copeaux repoussés dans la coupe, chaleur |
| **Compression** | Montante au bout, descendante au-dessus : les deux faces sont comprimées vers le centre | Panneaux plaqués ou mélaminés des deux côtés, découpe traversante | Inutile si la passe est moins profonde que la partie montante |

> [!WARN] **MDF et HDF : fraise montante.** Popular Woodworking rapporte qu’une fraise descendante à basse vitesse dans le MDF recompacte une poussière très fine et surchauffe l’outil, avec un risque réel de départ de feu.

## Module 2 — La règle de la fraise à compression

Selon AXYZ, la partie montante occupe typiquement environ **le tiers** de la longueur de coupe ; Popular Woodworking cite environ **0,250 po** (6,35 mm) sur les fraises courantes. Vérifiez la fiche du fabricant.

> [!EXAMPLE] **Première passe** (exemple de Popular Woodworking).
> - Partie montante : 0,250 po.
> - Première passe **légèrement plus profonde**, par exemple 0,260 po (≈ 6,6 mm) : la partie descendante touche le dessus et le garde net.
> - À 0,200 po, seule la partie montante travaille sur le dessus : il s’arrache comme avec une fraise montante.
> - En découpe traversante, la partie montante tire les fibres du dessous vers l’intérieur : les deux faces restent nettes.

Idéalement, découpez en une seule passe pleine profondeur quand la machine et le serrage le permettent. En bois très dur, une première passe de 0,250 po peut être trop lourde pour la machine.

> [!TIP] Entrez **en rampe** plutôt qu’en plongée verticale avec une fraise descendante ou à compression (AXYZ) : en plongée, les copeaux se tassent sous l’outil et la chaleur abîme l’arête et la pièce. Longueur de rampe = profondeur ÷ tan(angle) : pour 6,6 mm à 5°, environ 75 mm ; à 10°, environ 37 mm (valeurs d’illustration ; suivez l’angle conseillé par le fabricant de l’outil).

## Module 3 — Charge par dent : éviter le frottement

Baisser l’avance « pour un meilleur fini » fait souvent l’inverse : la fraise frotte au lieu de couper, chauffe, s’émousse et laisse des bords « poilus ».

> [!FORMULA] Charge par dent = avance ÷ (tr/min × nombre de dents)

> [!EXAMPLE] **Fraise à compression 1/4 po, 2 dents, 18 000 tr/min** (valeurs d’illustration).
> - À 150 po/min : 150 ÷ (18 000 × 2) ≈ **0,0042 po** par dent.
> - À 75 po/min « pour être prudent » : ≈ **0,0021 po** : la charge est divisée par deux, l’outil frotte davantage.
> - Si la fiche du fabricant donne une plage, restez dedans ; pour garder la charge en baissant l’avance, baissez aussi la vitesse de broche (voir [[feeds-speeds]] et [[cnc-router]]).

## Module 4 — Diagnostic rapide

| Symptôme | Cause probable | Correctif |
|---|---|---|
| Éclats sur le **dessus** | Fraise montante, ou compression trop peu profonde | Descendante ou compression, première passe plus profonde que la partie montante |
| Éclats sur le **dessous** | Fraise descendante en sortie de panneau | Compression ou montante ; martyr en bon état |
| Bords « poilus » partout | Arête usée, charge par dent trop faible (frottement) | Outil neuf ; recalculer la charge par dent |
| Bords brûlés | Copeaux recompactés, avance trop lente | Rampe, meilleure aspiration, avance plus forte |
| Pièces qui bougent | Fraise montante + vacuum faible | Descendante/compression, onglets, ruban ou vis |

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Poches peu profondes à la fraise à compression | Dessus arraché | Fraise descendante |
| Baisser l’avance sans baisser la vitesse | Frottement, chaleur, usure | Garder la charge par dent |
| Garder une fraise usée sur la mélamine | Éclats | Changer l’outil avant d’accuser la géométrie |
| Fraise descendante dans le MDF | Surchauffe, risque de feu | Fraise montante |

## Liste de vérification

- [ ] Géométrie adaptée au matériau et à la face visible
- [ ] Longueur de la partie montante connue (fiche du fabricant)
- [ ] Première passe plus profonde que cette longueur
- [ ] Charge par dent dans la plage du fabricant
- [ ] Entrées en rampe ; aspiration active ; martyr plat

## FAQ

### Compression pour le MDF ?
Possible, mais le MDF est très abrasif : beaucoup d’ateliers gardent une fraise montante pour le MDF brut et réservent la compression aux panneaux plaqués ou mélaminés.

### Pourquoi ma fraise à compression arrache-t-elle quand même ?
Presque toujours parce que la passe est moins profonde que la partie montante, ou que l’outil est usé.

### En avalant ou en opposition ?
Sur une CNC où la pièce est bien tenue, l’avalant donne généralement moins d’arrachement ; certains bois tendres à fil marqué font exception.

## À valider en atelier (Michaël)

- Fraises et avances utilisées chez vous pour la mélamine et le contreplaqué de bouleau.
- Profondeur de première passe retenue selon le modèle de fraise.

## Sources

- [C.R. Onsrud — Finding the Right Tool for the Job on Your CNC Router](https://cronsrud.com/finding-the-right-tool-for-the-job-on-your-cnc-router/) : géométries montante, descendante et compression ; nombre de dents et avance. Consulté le 28 novembre 2026.
- [AXYZ — How to Use a Compression Bit](https://www.axyz.com/us/en/blog/using-a-compression-bit/) : partie montante d’environ un tiers, entrée en rampe. Consulté le 28 novembre 2026.
- [Popular Woodworking — Compression Bits (CNC Tooling Basics, part 3)](https://www.popularwoodworking.com/techniques/cnc-tooling-basics-for-woodworkers-part-three/) : première passe de 0,260 po pour une partie montante de 0,250 po ; MDF en fraise montante. Consulté le 28 novembre 2026.
- [ShopBot — Feeds and Speeds (PDF)](https://shopbottools.com/wp-content/uploads/2024/01/FeedsandSpeeds.pdf) : charge par dent = avance ÷ (tr/min × nombre de dents) ; charge trop faible = fraise qui chauffe et s’émousse. Consulté le 28 novembre 2026.
- [CNCCookbook — 16 tips to avoid tearout and splintering in plywood](https://www.cnccookbook.com/16-cnc-router-tips-to-avoid-tearout-and-splintering/) : coupe en avalant contre l’arrachement. Consulté le 28 novembre 2026.
- [The Workshop Life — Climb vs. conventional cutting on a CNC router](https://theworkshoplife.com/articles/climb-vs-conventional-cutting-cnc-router) : en avalant souvent plus propre sur une machine rigide ; le fil du bois peut faire exception. Consulté le 28 novembre 2026.

=== en
Router **tear-out** (chipped veneer, lifted fibres) comes mostly from the **helix direction** of the bit relative to the visible face, then from wear and cutting conditions. The good news: most of it is fixed by picking the right geometry and using it correctly. This guide compares the three geometries, puts numbers on the compression-bit rule, shows the chip-load math that prevents rubbing, and gives a diagnostic table.

## Module 1 — Upcut, downcut or compression

| Geometry | Effect | Good for | Watch out |
|---|---|---|---|
| **Upcut** | Lifts chips, good evacuation | Wood, plastics, foams; deep slots; **MDF** | Can tear the top face and lift the part if vacuum is weak |
| **Downcut** | Pushes down, clean top, part held down | Veneered plywood, solid-wood part cutting with light passes; shallow pockets | Chips pushed back into the cut, heat |
| **Compression** | Upcut at the tip, downcut above: both faces pushed toward the centre | Panels veneered or melamine on both sides, through cuts | Pointless if the pass is shallower than the upcut section |

> [!WARN] **MDF and HDF: upcut.** Popular Woodworking reports that a downcut bit at low speed in MDF packs very fine dust back into the cut and overheats the tool, with a real fire risk.

## Module 2 — The compression-bit rule

Per AXYZ, the upcut section is typically about **one third** of the cutting length; Popular Woodworking cites about **0.250 in** (6.35 mm) on common bits. Check the maker’s data sheet.

> [!EXAMPLE] **First pass** (Popular Woodworking’s example).
> - Upcut section: 0.250 in.
> - First pass **slightly deeper**, for example 0.260 in (≈ 6.6 mm): the downcut section touches the top and keeps it clean.
> - At 0.200 in, only the upcut section works on the top: it tears like with an upcut bit.
> - In a through cut, the upcut section pulls bottom fibres inward: both faces stay clean.

Ideally cut in a single full-depth pass when machine and hold-down allow. In very hard wood, a 0.250 in first pass may be too heavy for the machine.

> [!TIP] **Ramp** in rather than plunging straight down with a downcut or compression bit (AXYZ): plunging packs chips under the tool and the heat damages the edge and the part. Ramp length = depth ÷ tan(angle): for 6.6 mm at 5°, about 75 mm; at 10°, about 37 mm (illustrative values; follow the tool maker’s recommended angle).

## Module 3 — Chip load: avoid rubbing

Dropping feed “for a better finish” often does the opposite: the bit rubs instead of cutting, heats up, dulls and leaves fuzzy edges.

> [!FORMULA] Chip load = feed ÷ (rpm × number of flutes)

> [!EXAMPLE] **1/4 in 2-flute compression bit at 18,000 rpm** (illustrative values).
> - At 150 in/min: 150 ÷ (18,000 × 2) ≈ **0.0042 in** per tooth.
> - At 75 in/min “to be safe”: ≈ **0.0021 in**: chip load halves and the tool rubs more.
> - If the maker’s sheet gives a range, stay inside it; to keep chip load while slowing feed, slow the spindle too (see [[feeds-speeds]] and [[cnc-router]]).

## Module 4 — Quick diagnosis

| Symptom | Likely cause | Fix |
|---|---|---|
| Chipping on the **top** | Upcut bit, or compression too shallow | Downcut or compression, first pass deeper than the upcut section |
| Chipping on the **bottom** | Downcut bit exiting the panel | Compression or upcut; spoilboard in good shape |
| Fuzzy edges everywhere | Worn edge, chip load too low (rubbing) | New tool; recalculate chip load |
| Burnt edges | Packed chips, feed too slow | Ramp, better extraction, higher feed |
| Parts moving | Upcut + weak vacuum | Downcut/compression, tabs, tape or screws |

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Shallow pockets with a compression bit | Torn top | Downcut bit |
| Slowing feed without slowing rpm | Rubbing, heat, wear | Keep chip load |
| Keeping a worn bit on melamine | Chipping | Change the tool before blaming geometry |
| Downcut bit in MDF | Overheating, fire risk | Upcut bit |

## Checklist

- [ ] Geometry suited to the material and visible face
- [ ] Upcut section length known (maker’s sheet)
- [ ] First pass deeper than that length
- [ ] Chip load within the maker’s range
- [ ] Ramped entries; extraction on; flat spoilboard

## FAQ

### Compression for MDF?
Possible, but MDF is very abrasive: many shops keep an upcut for raw MDF and save compression bits for veneered or melamine panels.

### Why does my compression bit still tear?
Almost always because the pass is shallower than the upcut section, or the tool is worn.

### Climb or conventional?
On a CNC with the part held firmly, climb usually gives less tear-out; some soft woods with strong grain are the exception.

## For Michaël to review

- Bits and feeds you use for melamine and birch plywood.
- First-pass depth chosen per bit model.

## Sources

- [C.R. Onsrud — Finding the Right Tool for the Job on Your CNC Router](https://cronsrud.com/finding-the-right-tool-for-the-job-on-your-cnc-router/): upcut, downcut and compression geometries; flute count and feed. Consulted November 28, 2026.
- [AXYZ — How to Use a Compression Bit](https://www.axyz.com/us/en/blog/using-a-compression-bit/): upcut section about one third, ramp entry. Consulted November 28, 2026.
- [Popular Woodworking — Compression Bits (CNC Tooling Basics, part 3)](https://www.popularwoodworking.com/techniques/cnc-tooling-basics-for-woodworkers-part-three/): 0.260 in first pass for a 0.250 in upcut section; upcut for MDF. Consulted November 28, 2026.
- [ShopBot — Feeds and Speeds (PDF)](https://shopbottools.com/wp-content/uploads/2024/01/FeedsandSpeeds.pdf): chip load = feed ÷ (rpm × flutes); too small a chip load makes bits run hot and dull faster. Consulted November 28, 2026.
- [CNCCookbook — 16 tips to avoid tearout and splintering in plywood](https://www.cnccookbook.com/16-cnc-router-tips-to-avoid-tearout-and-splintering/): climb cutting to reduce tear-out. Consulted November 28, 2026.
- [The Workshop Life — Climb vs. conventional cutting on a CNC router](https://theworkshoplife.com/articles/climb-vs-conventional-cutting-cnc-router): climb often cleaner on a rigid machine; grain can be the exception. Consulted November 28, 2026.
