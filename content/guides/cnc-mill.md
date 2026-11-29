---
id: cnc-mill
hub: process
order: 5
nav: Fraiseuse CNC | CNC mill
kicker: Procédé · usinage | Process · machining
level: intermediaire
schema: HowTo
tags: mill, vmc, machining, workholding, vise, end mill, adaptive, mastercam, fusion, setup sheet
related: work-offsets, feeds-speeds, mastercam-2d, milling-troubleshooting
fr_slug: fraiseuse-cnc
en_slug: cnc-mill
fr_title: Fraiseuse CNC : de la feuille de réglage à la première pièce bonne
en_title: CNC mill: from setup sheet to the first good part
fr_desc: Le déroulé complet d’un premier programme sur centre d’usinage : FAO, feuille de réglage, montage dans l’étau, outils, origines, essai à blanc, première pièce et contrôle.
en_desc: The complete flow of a first program on a machining centre: CAM, setup sheet, vise setup, tools, offsets, dry run, first article and inspection.
reviewed: 2026-11-28
---
=== fr
Une fraiseuse CNC (ou centre d’usinage vertical) enlève la matière avec un outil qui tourne, en 3 axes ou plus. Entre une première pièce bonne et une collision, la différence se joue rarement dans le programme lui-même : elle se joue dans la **préparation**. Dessin bien lu, montage rigide, outils mesurés, origine vérifiée, premier passage prudent. Ce guide suit une pièce du dessin à la première pièce bonne, avec les calculs de base et les contrôles qui évitent les mauvaises surprises.

## Module 1 — Lire le dessin avant de programmer

| Question | Pourquoi |
|---|---|
| Quelles cotes sont critiques et à quelle tolérance ? | Elles décident de l’ordre des opérations et de la finition |
| Quel état de surface ? | Une Ra fine demande une passe de finition dédiée |
| Quelle matière, quel état (recuit, traité) ? | Outils, vitesses, arrosage |
| Quelles références (datums) ? | Le montage doit s’appuyer sur elles |
| Combien de pièces ? | Un montage dédié se justifie en série, pas pour une pièce |

Voir [[reading-drawings-gdt]] et [[tolerances]].

> [!TIP] Surlignez les cotes tolérancées et les références sur une copie du dessin. Elles deviennent la liste de contrôle de la première pièce.

## Module 2 — Tenir la pièce

| Montage | Pour | Point clé |
|---|---|---|
| Étau | Pièces prismatiques | Serrer sur des faces parallèles, pièce assise sur des cales |
| Mors doux usinés | Pièces de forme, deuxième opération | Usinés en place : répétables |
| Brides sur table | Grandes pièces, plaques | Bride presque horizontale, appui près de la pièce |
| Montage dédié | Séries | Locating 3-2-1, butées, détrompage |
| Table à vide | Plaques minces, plastiques | Surface étanche, petits contours = perte de vide |

- Sortir la pièce de l’étau le moins possible : la vibration augmente vite avec le porte-à-faux.
- Une **butée** fixe rend les pièces suivantes identiques sans reprendre l’origine.
- Vérifiez qu’aucun parcours ne croise les mors, les brides ou les vis.

Voir [[fixturing]] et [[printed-fixtures]].

## Module 3 — Outils et calculs de base

| Outil | Usage |
|---|---|
| Fraise carbure 2 à 3 dents | Aluminium : grandes goujures pour évacuer |
| Fraise carbure 4 dents et plus | Aciers, inox, finition |
| Fraise à surfacer | Grandes faces |
| Foret à pointer | Positionner les trous |
| Foret, taraud, alésoir | Trous et filets ; voir [[drilling-reaming]] |
| Fraise à chanfreiner | Ébavurage programmé |

Les vitesses viennent du fabricant de l’outil. Les formules, elles, sont toujours les mêmes (Sandvik Coromant) :

> [!FORMULA] n (tr/min) = Vc × 1 000 ÷ (π × D)  ·  Vf (mm/min) = fz × z × n

> [!EXAMPLE] **Fraise carbure Ø 10 mm, 3 dents, aluminium.** Valeurs de départ prises chez le fabricant de l’outil (ici, pour l’illustration) : Vc = 300 m/min, fz = 0,05 mm.
> - n = 300 × 1 000 ÷ (π × 10) ≈ **9 549 tr/min**.
> - Vf = 0,05 × 3 × 9 549 ≈ **1 432 mm/min**.
> - Si la broche plafonne à 8 000 tr/min, on garde fz : Vf = 0,05 × 3 × 8 000 = 1 200 mm/min. On réduit le régime **et** l’avance ensemble, pas seulement l’un des deux.
> Voir [[feeds-speeds]].

> [!NOTE] **Porte-à-faux.** Une fraise se comporte comme une poutre en console : sa flèche augmente avec le **cube** de la longueur de sortie. Doubler la sortie multiplie la flèche par environ 8 à effort égal. Sortez l’outil juste assez pour la profondeur et le dégagement du porte-outil.

## Module 4 — Programmer et simuler

1. **FAO** : [[mastercam-2d]], [[fusion-cam]], [[solidworks-drawings-cam]] ou autre.
2. **Ébauche à engagement constant** (Dynamic, Adaptive) : petite prise latérale, grande profondeur, moins de chaleur et d’usure.
3. **Finition** : passe dédiée sur les parois et les fonds critiques.
4. **Perçage** : pointage, perçage, taraudage ou alésage ; voir [[canned-cycles]].
5. **Chanfreins** programmés pour l’ébavurage.
6. **Simuler** avec le brut, le montage et les **porte-outils réels**.
7. **Post-traiter** avec le post de la machine ; voir [[post-processors]].

> [!WARN] Une simulation sans porte-outil ne voit pas le porte-outil frapper le mors. Modélisez porte-outils et montage, même grossièrement.

## Module 5 — Régler la machine

1. **Feuille de réglage** : origine, montage, liste d’outils avec numéro, sortie minimale, temps de cycle.
2. **Outils** : monter, mesurer les longueurs (présetteur ou palpeur), entrer dans la table. `T` et `H` cohérents.
3. **Pièce** : monter, prendre l’origine dans le bon décalage ; voir [[work-offsets]] et [[probing]].
4. **Essai à blanc** : Z relevé (décalage temporaire) ou bloc par bloc, rapides et avance réduits.
5. **Première pièce** : main près de l’arrêt d’avance, écoute, regard sur la distance restante.

## Module 6 — Première pièce et série

- Mesurer **toutes** les cotes surlignées avant de lancer la série ; voir [[measuring-inspection]].
- Corriger par les **correcteurs d’usure**, pas en modifiant le programme.
- Noter les corrections sur la feuille de réglage pour la prochaine fois.
- Pendant la série : contrôle à fréquence fixe (par exemple une pièce sur dix, à définir selon la tolérance), surveillance de l’usure ; voir [[tool-life]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Sortie d’outil insuffisante | Le porte-outil touche la pièce | Sortie minimale sur la feuille de réglage |
| Sortie excessive | Broutage, cotes hors tolérance | Sortie juste nécessaire |
| Mauvais décalage ou `H` ≠ `T` | Collision | Vérifier les correcteurs actifs |
| Copeaux non évacués en poche profonde | Recoupe, casse | Air ou arrosage dirigé, ébauche à engagement constant |
| Correction faite dans le programme | Programme qui ne correspond plus au modèle | Correcteurs d’usure |
| Pièce mal assise dans l’étau | Faces non parallèles | Cales, maillet, contrôle au papier |

## Liste de vérification avant le cycle

- [ ] Cotes critiques surlignées
- [ ] Montage rigide, aucun parcours ne croise le montage
- [ ] Programme simulé avec montage et porte-outils
- [ ] Outils mesurés, `T` et `H` cohérents
- [ ] Origine réglée dans le bon décalage
- [ ] Arrosage dirigé, évacuation des copeaux prévue
- [ ] Rapides et avance réduits pour le premier passage

## FAQ

### 3 axes, 3+2 ou 5 axes ?
La plupart des pièces se font en 3 axes avec plusieurs montages. Le 3+2 (positionnement) réduit les montages ; le 5 axes continu sert aux formes complexes. Voir [[five-axis]].

### Pourquoi ma paroi n’est-elle pas d’équerre ?
Flèche de l’outil, outil usé ou sortie trop longue. Une passe de finition légère à pleine profondeur, avec un outil court et en bon état, règle la plupart des cas. Voir [[milling-troubleshooting]].

### Avalant ou en opposition ?
Sur une machine CNC sans jeu, l’**avalant** (climb) est la norme : meilleur état de surface, moins d’usure. L’opposition reste utile sur une croûte dure ou une machine avec du jeu.

## À valider en atelier (Michaël)

- La fréquence de contrôle en série que vous utilisez selon la tolérance.
- Votre méthode de mesure des longueurs d’outil.

## Sources

- [Sandvik Coromant — Formules de fraisage](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions), consulté le 28 novembre 2026.
- [Harvey Performance — In The Loupe : optimiser l’usinage avec des fraises miniatures (porte-à-faux, flexion, avalant)](https://www.harveyperformance.com/in-the-loupe/how-to-optimize-results-while-machining-with-miniature-end-mills/), consulté le 28 novembre 2026.
- [Mitsubishi Materials — Length of cut (flexion proportionnelle au cube du porte-à-faux)](https://www.mmc-carbide.com/permanent/courses/70/length-of-cut.html), consulté le 28 novembre 2026.
- [LinuxCNC — Systèmes de coordonnées](https://linuxcnc.org/docs/stable/html/gcode/coordinates.html).

=== en
A CNC mill (or vertical machining centre) removes material with a rotating tool, in 3 or more axes. Between a good first part and a crash, the difference rarely lies in the program itself: it lies in the **preparation**. Drawing read properly, rigid workholding, measured tools, verified origin, cautious first pass. This guide follows a part from drawing to first good part, with the basic arithmetic and the checks that prevent nasty surprises.

## Module 1 — Read the drawing before programming

| Question | Why |
|---|---|
| Which dimensions are critical, and to what tolerance? | They decide the order of operations and the finishing |
| What surface finish? | A fine Ra needs a dedicated finishing pass |
| What material, what condition (annealed, heat-treated)? | Tools, speeds, coolant |
| What datums? | Workholding must locate on them |
| How many parts? | A dedicated fixture pays off on runs, not on one part |

See [[reading-drawings-gdt]] and [[tolerances]].

> [!TIP] Highlight toleranced dimensions and datums on a copy of the drawing. They become the first-part inspection list.

## Module 2 — Holding the part

| Workholding | For | Key point |
|---|---|---|
| Vise | Prismatic parts | Clamp on parallel faces, part seated on parallels |
| Machined soft jaws | Shaped parts, second ops | Machined in place: repeatable |
| Strap clamps on the table | Large parts, plates | Clamp nearly level, support close to the part |
| Dedicated fixture | Runs | 3-2-1 locating, stops, foolproofing |
| Vacuum table | Thin plates, plastics | Sealed surface; small contours lose vacuum |

- Keep the part as low in the vise as you can: vibration rises fast with overhang.
- A fixed **stop** makes the next parts identical without re-indicating.
- Check that no toolpath crosses jaws, clamps or bolts.

See [[fixturing]] and [[printed-fixtures]].

## Module 3 — Tools and basic arithmetic

| Tool | Use |
|---|---|
| 2–3 flute carbide end mill | Aluminium: big flutes to clear chips |
| 4+ flute carbide end mill | Steels, stainless, finishing |
| Face mill | Large faces |
| Spot drill | Locating holes |
| Drill, tap, reamer | Holes and threads; see [[drilling-reaming]] |
| Chamfer mill | Programmed deburring |

Speeds come from the tool maker. The formulas never change (Sandvik Coromant):

> [!FORMULA] n (RPM) = Vc × 1,000 ÷ (π × D)  ·  Vf (mm/min) = fz × z × n

> [!EXAMPLE] **Ø 10 mm carbide end mill, 3 flutes, aluminium.** Starting values from the tool maker (here, for illustration): Vc = 300 m/min, fz = 0.05 mm.
> - n = 300 × 1,000 ÷ (π × 10) ≈ **9,549 RPM**.
> - Vf = 0.05 × 3 × 9,549 ≈ **1,432 mm/min**.
> - If the spindle tops out at 8,000 RPM, keep fz: Vf = 0.05 × 3 × 8,000 = 1,200 mm/min. Lower speed **and** feed together, not just one of them.
> See [[feeds-speeds]].

> [!NOTE] **Stick-out.** An end mill behaves like a cantilever beam: deflection grows with the **cube** of stick-out. Doubling stick-out multiplies deflection by about 8 at the same load. Extend the tool just enough for the depth and holder clearance.

## Module 4 — Programming and simulation

1. **CAM**: [[mastercam-2d]], [[fusion-cam]], [[solidworks-drawings-cam]] or another.
2. **Constant-engagement roughing** (Dynamic, Adaptive): small stepover, big depth, less heat and wear.
3. **Finishing**: a dedicated pass on critical walls and floors.
4. **Holes**: spot, drill, tap or ream; see [[canned-cycles]].
5. **Programmed chamfers** for deburring.
6. **Simulate** with the stock, fixture and **real holders**.
7. **Post** with the machine’s post; see [[post-processors]].

> [!WARN] A simulation without holders will not see the holder hit the jaw. Model holders and fixture, even roughly.

## Module 5 — Setting up the machine

1. **Setup sheet**: origin, workholding, tool list with number, minimum stick-out, cycle time.
2. **Tools**: load, measure lengths (presetter or probe), enter in the table. `T` and `H` matching.
3. **Part**: load, set the origin in the right offset; see [[work-offsets]] and [[probing]].
4. **Dry run**: Z raised (temporary offset) or single block, rapids and feed reduced.
5. **First part**: hand near feed hold, listen, watch distance-to-go.

## Module 6 — First part and the run

- Measure **every** highlighted dimension before starting the run; see [[measuring-inspection]].
- Correct with **wear offsets**, not by editing the program.
- Write corrections on the setup sheet for next time.
- During the run: inspection at a fixed frequency (for example one part in ten, set according to tolerance), watch tool wear; see [[tool-life]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Not enough stick-out | Holder hits the part | Minimum stick-out on the setup sheet |
| Too much stick-out | Chatter, dimensions out | Only what is needed |
| Wrong offset or `H` ≠ `T` | Crash | Check active offsets |
| Chips not cleared in deep pockets | Recutting, breakage | Air or aimed coolant, constant-engagement roughing |
| Correction made in the program | Program no longer matches the model | Wear offsets |
| Part not seated in the vise | Faces not parallel | Parallels, dead-blow mallet, paper check |

## Checklist before cycle start

- [ ] Critical dimensions highlighted
- [ ] Rigid workholding, no toolpath crosses it
- [ ] Program simulated with fixture and holders
- [ ] Tools measured, `T` and `H` matching
- [ ] Origin set in the right offset
- [ ] Coolant aimed, chip clearing planned
- [ ] Rapids and feed reduced for the first pass

## FAQ

### 3-axis, 3+2 or 5-axis?
Most parts are made in 3 axes with several setups. 3+2 (positioning) cuts setups; continuous 5-axis is for complex shapes. See [[five-axis]].

### Why is my wall not square?
Tool deflection, a worn tool or too much stick-out. A light full-depth finishing pass with a short, sharp tool fixes most cases. See [[milling-troubleshooting]].

### Climb or conventional?
On a backlash-free CNC, **climb** milling is the norm: better finish, less wear. Conventional still helps on hard scale or a machine with backlash.

## For Michaël to review

- The in-run inspection frequency you use by tolerance.
- Your tool length measuring method.

## Sources

- [Sandvik Coromant — Milling formulas](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions), consulted November 28, 2026.
- [Harvey Performance — In The Loupe: optimized machining with miniature end mills (stick-out, deflection, climb milling)](https://www.harveyperformance.com/in-the-loupe/how-to-optimize-results-while-machining-with-miniature-end-mills/), consulted November 28, 2026.
- [Mitsubishi Materials — Length of cut (deflection proportional to overhang cubed)](https://www.mmc-carbide.com/permanent/courses/70/length-of-cut.html), consulted November 28, 2026.
- [LinuxCNC — Coordinate systems](https://linuxcnc.org/docs/stable/html/gcode/coordinates.html).
