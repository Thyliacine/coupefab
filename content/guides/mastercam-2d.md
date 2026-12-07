---
id: mastercam-2d
hub: software
group: cam
order: 30
mono: Mc
nav: Mastercam 2D | Mastercam 2D
kicker: Logiciel · FAO | Software · CAM
level: intermediaire
schema: HowTo
tags: mastercam, dynamic motion, dynamic mill, peel mill, dynamic contour, 2d high speed, chaining, stock, verify, router
related: mastercam-posts-lathe, feeds-speeds, milling-troubleshooting, cnc-mill
fr_slug: mastercam-parcours-2d-dynamic
en_slug: mastercam-2d-toolpaths-dynamic-milling
fr_title: Mastercam : parcours 2D et fraisage dynamique (Dynamic Motion) sans se tromper
en_title: Mastercam: 2D toolpaths and dynamic milling (Dynamic Motion) done right
fr_desc: Définition machine, brut, chaînage, Dynamic Mill, Peel Mill, Dynamic Contour, Face et vérification : la démarche Mastercam en 2D, les niveaux de licence et les pièges de chaînage les plus courants.
en_desc: Machine definition, stock, chaining, Dynamic Mill, Peel Mill, Dynamic Contour, Face and verification: the Mastercam 2D workflow, licence levels and the most common chaining pitfalls.
reviewed: 2026-12-07
status: brouillon
---
=== fr
Mastercam est l’un des logiciels de FAO les plus répandus en atelier d’usinage. Sa force en 2D est la technologie **Dynamic Motion** : des parcours qui tiennent compte de la matière restante pour garder une charge de copeau constante, ce qui permet de petits pas latéraux, de grandes profondeurs et l’usage de toute la longueur de coupe de l’outil. Ce guide couvre les niveaux de licence, la démarche, le choix du parcours dynamique, le chaînage, et le calcul d’avance corrigée pour l’amincissement du copeau.

## Module 1 — Niveaux de licence (fraisage)

| Niveau | Ce qu’il couvre en bref |
|---|---|
| Mill Entry | Parcours 2D de base |
| Mill | 2D, dont les parcours **Dynamic Motion** 2D |
| Mill 3D | Parcours 3D avancés |
| Router | Équivalent orienté routeur (imbrication, panneaux) selon les options |

Vérifiez le détail exact auprès de votre revendeur : le contenu des niveaux change d’une version à l’autre.

## Module 2 — Démarche

1. **Définition machine** : choisir la machine (et donc le post) dans le gestionnaire de groupes de machines. Un mauvais choix ici produit un mauvais G-code plus loin (voir [[mastercam-posts-lathe]] et [[post-processors]]).
2. **Brut** (*Stock setup*) : dimensions et origine ; l’origine du plan de travail doit correspondre à votre G54 (voir [[work-offsets]]).
3. **Plans** : vérifier le plan d’outil et le plan de construction (WCS).
4. **Outils** : depuis une bibliothèque ou le catalogue d’un fabricant d’outils, avec les vraies longueurs de sortie.
5. **Parcours** (menu 2D, groupe 2D High Speed pour les dynamiques) : choisir le parcours, **chaîner** la géométrie, régler les paramètres.
6. **Vérifier** : *Backplot* puis *Verify* (simulation matière).
7. **Post-traiter** et relire le programme.

## Module 3 — Quel parcours 2D dynamique choisir

| Parcours | Usage |
|---|---|
| **Dynamic Mill** | Poches, matière restante, bossages ; stratégie *Stay inside* (poche) ou *From outside* (surfaçage avec îlots) |
| **Peel Mill** | Fraiser entre des chaînes ouvertes (rainures, bandes) avec retours accélérés hors matière |
| **Dynamic Contour** | Contour avec mouvement dynamique ; évite d’enterrer l’outil dans les petits rayons |
| **Face** (style Dynamic) | Surfaçage du dessus du brut |
| Area Mill / Contour / Pocket classiques | Finition, géométrie simple, machines peu dynamiques |

## Module 4 — Chaînage : les régions de Dynamic Mill

Dynamic Mill accepte plusieurs types de chaînes dans une même opération :

- **Régions à usiner** : la zone à vider.
- **Régions d’évitement** : îlots à ne pas toucher.
- **Régions d’air** : zones sans matière où l’outil peut circuler et entrer.

> [!TIP] Une chaîne ouverte ou un doublon de géométrie est la cause numéro un des parcours qui « ne se calculent pas ». Nettoyez la géométrie importée (DXF) avant de chaîner (voir [[dxf-best-practices]]).

## Module 5 — Les paramètres qui comptent en dynamique

- **Pas latéral** faible (Harvey Performance donne 7 à 30 % du diamètre pour l’usinage à haute efficacité, selon matière et machine ; autour de 10 % est courant) et **profondeur** grande : suivez la fiche du fabricant d’outil.
- **Avance** recalculée pour l’amincissement du copeau (voir [[feeds-speeds]]).
- **Entrée** : hélice ou entrée par l’extérieur (régions d’air).
- **Matière restante** activée pour reprendre derrière un gros outil.

> [!FORMULA] Avance par dent corrigée = avance par dent visée × D ÷ (2 × √(D × ae − ae²)), valable quand ae < D ÷ 2.

> [!EXAMPLE] **Fraise de 12 mm, 3 dents, 8 000 tr/min, pas latéral de 10 % (1,2 mm), profondeur 24 mm** (valeurs d’illustration).
> - Facteur : 12 ÷ (2 × √(12 × 1,2 − 1,2²)) = 12 ÷ (2 × 3,6) ≈ **1,67**.
> - Copeau visé 0,05 mm/dent → avance programmée 0,05 × 1,67 ≈ **0,083 mm/dent**.
> - Avance : 8 000 × 3 × 0,083 ≈ **2 000 mm/min**.
> - Débit de copeaux : 1,2 × 24 × 2 000 ≈ **57,6 cm³/min**, contre 12 × 3 × 600 ≈ 21,6 cm³/min pour une rainure pleine largeur de 3 mm à 600 mm/min.
> Sans la correction, l’outil frotte avec un copeau trop mince. Mastercam annonce des gains de temps de cycle de 25 à 75 % en ébauche avec Dynamic Motion ; vos résultats dépendent de la machine et de l’outil.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Mauvais groupe de machine | Mauvais post, mauvais code | Recréer le groupe avec la bonne définition |
| Plan d’outil incorrect | Parcours dans le mauvais plan | Vérifier WCS et plan d’outil avant chaque opération |
| Parcours dynamique sur une machine qui ne suit pas | Avance réelle bien plus faible que programmée | Lisser, réduire l’avance de raccordement, tester |
| Pas latéral trop grand | Surcharge, casse | Petit pas, grande profondeur |
| Avance non corrigée pour l’amincissement | Frottement, usure rapide | Appliquer le facteur |

## Liste de vérification

- [ ] Définition machine (et donc le post) choisie avant de programmer
- [ ] Brut et origine du plan de travail alignés sur le G54 de la machine
- [ ] Plans d’outil et de construction (WCS) vérifiés
- [ ] Outils avec les vraies longueurs de sortie, pas des longueurs de bibliothèque génériques
- [ ] Géométrie fermée, sans doublon, avant le chaînage
- [ ] Backplot puis Verify avant le post
- [ ] Programme relu après le post (unités, origine, changement d’outil)

## FAQ

### Mastercam convient-il à la découpe plasma ?
Mastercam a des solutions pour le profilage, mais pour un atelier plasma, un logiciel dédié (SheetCam, ProNest) est souvent plus simple (voir [[sheetcam]] et [[pronest]]).

### Dynamic Motion est-il une option payante ?
Mastercam indique que les parcours Dynamic Motion sont inclus dans ses solutions ; en 2D, ils demandent le niveau Mill plutôt que Mill Entry.

## À valider en atelier (Michaël)

- Vos parcours et paramètres types pour l’acier doux et l’aluminium.

## Sources

- [Mastercam — Dynamic Motion](https://www.mastercam.com/solutions/products/dynamic-motion/) : charge de copeau constante, gains annoncés de 25 à 75 %. Consulté le 28 novembre 2026.
- [Mastercam Canada — Mill 2D (niveaux de licence)](https://www.mastercam.ca/products/mastercam/mill-2d/), consulté le 28 novembre 2026.
- [Mastercam — Getting Started Series, Basic 2D Machining (PDF)](https://www.mastercam.dk/download/mastercam/tutorials/Basic_2D_Machining_Tutorial.pdf), consulté le 28 novembre 2026.
- [Harvey Performance — HEM Guidebook (PDF, via Bass Tool)](https://www.basstool.com/pdf/promos/HEM_Guidebook.pdf) : 7 à 30 % du diamètre en radial, amincissement sous 50 %. Consulté le 28 novembre 2026.
- [Cutting Tool Engineering — Chip thinning (mai 2005, PDF)](https://ctemag.com/wp-content/uploads/legacy/archive_pdf/0505-ChipThinning.pdf) : correction de l’avance en faible engagement radial. Consulté le 28 novembre 2026.
- [Machining Doctor — Chip thinning calculator](https://www.machiningdoctor.com/calculators/chip-thinning-calculator/) : facteur d’amincissement radial (RCTF). Consulté le 28 novembre 2026.

=== en
Mastercam is one of the most widely used CAM systems in machine shops. Its 2D strength is **Dynamic Motion** technology: toolpaths that account for remaining stock to keep a constant chip load, allowing small stepovers, deep cuts and use of the tool’s full flute length. This guide covers licence levels, the routine, choosing a dynamic toolpath, chaining, and the chip-thinning feed correction.

## Module 1 — Licence levels (milling)

| Level | What it covers in brief |
|---|---|
| Mill Entry | Basic 2D toolpaths |
| Mill | 2D, including 2D **Dynamic Motion** toolpaths |
| Mill 3D | Advanced 3D toolpaths |
| Router | Router-oriented equivalent (nesting, panels) depending on options |

Confirm the details with your reseller: level contents change between versions.

## Module 2 — Routine

1. **Machine definition**: choose the machine (and therefore the post) in the machine group manager. A wrong choice here produces wrong G-code later (see [[mastercam-posts-lathe]] and [[post-processors]]).
2. **Stock setup**: size and origin; the work plane origin must match your G54 (see [[work-offsets]]).
3. **Planes**: check the tool plane and construction plane (WCS).
4. **Tools**: from a library or a tool maker’s catalogue, with real stick-out lengths.
5. **Toolpaths** (2D menu, 2D High Speed group for dynamics): pick the toolpath, **chain** the geometry, set parameters.
6. **Verify**: *Backplot* then *Verify* (stock simulation).
7. **Post** and read the program.

## Module 3 — Which 2D dynamic toolpath

| Toolpath | Use |
|---|---|
| **Dynamic Mill** | Pockets, rest material, bosses; *Stay inside* (pocket) or *From outside* (facing with islands) |
| **Peel Mill** | Cutting between open chains (slots, strips) with fast returns out of material |
| **Dynamic Contour** | Contour with dynamic motion; avoids burying the tool in small radii |
| **Face** (Dynamic style) | Facing the top of the stock |
| Classic Area Mill / Contour / Pocket | Finishing, simple geometry, less dynamic machines |

## Module 4 — Chaining: Dynamic Mill regions

Dynamic Mill accepts several chain types in one operation:

- **Machining regions**: the area to clear.
- **Avoidance regions**: islands not to touch.
- **Air regions**: stock-free areas where the tool can travel and enter.

> [!TIP] An open chain or duplicate geometry is the number-one reason toolpaths “won’t calculate”. Clean imported geometry (DXF) before chaining (see [[dxf-best-practices]]).

## Module 5 — Parameters that matter in dynamic milling

- **Small stepover** (Harvey Performance gives 7 to 30% of diameter for high-efficiency milling, depending on material and machine; around 10% is common) and **deep** axial cut: follow the tool maker’s data.
- **Feed** recalculated for chip thinning (see [[feeds-speeds]]).
- **Entry**: helix or from outside (air regions).
- **Rest material** on to clean up behind a large tool.

> [!FORMULA] Corrected feed per tooth = target feed per tooth × D ÷ (2 × √(D × ae − ae²)), valid when ae < D ÷ 2.

> [!EXAMPLE] **12 mm end mill, 3 flutes, 8,000 rpm, 10% stepover (1.2 mm), 24 mm depth** (illustrative values).
> - Factor: 12 ÷ (2 × √(12 × 1.2 − 1.2²)) = 12 ÷ (2 × 3.6) ≈ **1.67**.
> - Target chip 0.05 mm/tooth → programmed 0.05 × 1.67 ≈ **0.083 mm/tooth**.
> - Feed: 8,000 × 3 × 0.083 ≈ **2,000 mm/min**.
> - Removal rate: 1.2 × 24 × 2,000 ≈ **57.6 cm³/min**, versus 12 × 3 × 600 ≈ 21.6 cm³/min for a 3 mm full-width slot at 600 mm/min.
> Without the correction, the tool rubs with too thin a chip. Mastercam claims 25 to 75% cycle-time savings in roughing with Dynamic Motion; your results depend on machine and tool.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Wrong machine group | Wrong post, wrong code | Recreate the group with the right definition |
| Wrong tool plane | Toolpath in the wrong plane | Check WCS and tool plane before every operation |
| Dynamic toolpath on a machine that can’t keep up | Actual feed far below programmed | Smooth, reduce linking feed, test |
| Stepover too large | Overload, breakage | Small stepover, deep cut |
| Feed not corrected for chip thinning | Rubbing, fast wear | Apply the factor |

## Checklist

- [ ] Machine definition (and therefore the post) chosen before programming
- [ ] Stock and work-plane origin lined up with the machine’s G54
- [ ] Tool and construction planes (WCS) checked
- [ ] Tools with the real stick-out, not generic library lengths
- [ ] Geometry closed, no duplicates, before chaining
- [ ] Backplot then Verify before posting
- [ ] Program reread after the post (units, origin, tool change)

## FAQ

### Is Mastercam good for plasma cutting?
Mastercam has profiling solutions, but for a plasma shop dedicated software (SheetCam, ProNest) is often simpler (see [[sheetcam]] and [[pronest]]).

### Is Dynamic Motion a paid add-on?
Mastercam states Dynamic Motion toolpaths are included in its solutions; in 2D they need the Mill level rather than Mill Entry.

## For Michaël to review

- Your typical toolpaths and parameters for mild steel and aluminum.

## Sources

- [Mastercam — Dynamic Motion](https://www.mastercam.com/solutions/products/dynamic-motion/): constant chip load, claimed 25–75% savings. Consulted November 28, 2026.
- [Mastercam Canada — Mill 2D (licence levels)](https://www.mastercam.ca/products/mastercam/mill-2d/), consulted November 28, 2026.
- [Mastercam — Getting Started Series, Basic 2D Machining (PDF)](https://www.mastercam.dk/download/mastercam/tutorials/Basic_2D_Machining_Tutorial.pdf), consulted November 28, 2026.
- [Harvey Performance — HEM Guidebook (PDF, via Bass Tool)](https://www.basstool.com/pdf/promos/HEM_Guidebook.pdf): 7–30% of diameter radially, chip thinning below 50%. Consulted November 28, 2026.
- [Cutting Tool Engineering — Chip thinning (May 2005, PDF)](https://ctemag.com/wp-content/uploads/legacy/archive_pdf/0505-ChipThinning.pdf): feed correction at light radial engagement. Consulted November 28, 2026.
- [Machining Doctor — Chip thinning calculator](https://www.machiningdoctor.com/calculators/chip-thinning-calculator/): radial chip thinning factor (RCTF). Consulted November 28, 2026.
