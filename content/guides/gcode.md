---
id: gcode
hub: fundamentals
order: 1
nav: G-code et M-code | G-code & M-code
kicker: Fondamentaux · référence | Fundamentals · reference
level: debutant
schema: Article
tags: g-code, m-code, cnc, mill, router, plasma, lathe, linuxcnc, fanuc
related: canned-cycles, work-offsets, post-processors, feeds-speeds, linuxcnc, haas
status: brouillon
fr_slug: reference-g-code-m-code
en_slug: g-code-m-code-reference
fr_title: Référence G-code et M-code : les codes à connaître par cœur
en_title: G-code and M-code reference: the codes to know by heart
fr_desc: Les codes G et M courants (mouvements, plans, unités, compensation, cycles, broche, arrosage) avec leur sens, un exemple commenté et les pièges entre commandes.
en_desc: Common G and M codes (motion, planes, units, compensation, canned cycles, spindle, coolant) with their meaning, an annotated example and the traps between controls.
reviewed: 2026-11-30
---
=== fr
Le G-code (normalisé à l’origine par l’EIA RS-274 et l’ISO 6983) est la langue des machines CNC. Les **codes G** décrivent la géométrie et les modes ; les **codes M** pilotent les fonctions machine (broche, arrosage, fin de programme). Chaque commande a son dialecte : ce tableau suit la documentation **LinuxCNC**, très proche des conventions de type Fanuc, et signale les écarts courants. Le manuel de la commande a toujours le dernier mot. Ce guide se termine par un exemple chiffré qui lit un programme comme la machine.

## Module 1 — Codes modaux : la notion clé

La plupart des codes sont **modaux** : ils restent actifs jusqu’à ce qu’un autre code du même groupe les remplace. Un `G1` reste actif ligne après ligne ; un `G91` oublié rend tout le reste du programme incrémental. C’est la source n° 1 des collisions « inexplicables ».

## Module 2 — Mouvements

| Code | Sens | Notes |
|---|---|---|
| `G0` | Déplacement rapide | Vitesse max de la machine ; trajectoire pas forcément en ligne droite sur toutes les commandes |
| `G1` | Interpolation linéaire à l’avance `F` | Le mouvement de coupe de base |
| `G2` / `G3` | Arc horaire / antihoraire | Centre en `I J K` (ou rayon `R`) |
| `G4` | Temporisation | `P` en secondes sur LinuxCNC ; en millisecondes sur certaines commandes de type Fanuc selon le réglage — à vérifier |

## Module 3 — Plans, unités, distances

| Code | Sens |
|---|---|
| `G17` / `G18` / `G19` | Plan XY / XZ / YZ (G18 est le plan habituel du tour) |
| `G20` / `G21` | Pouces / millimètres |
| `G90` / `G91` | Coordonnées absolues / incrémentales |
| `G90.1` / `G91.1` | Centres d’arc `I J K` absolus / incrémentaux (LinuxCNC, Mach) |
| `G93` / `G94` / `G95` | Avance en temps inverse / par minute / par tour |

## Module 4 — Origines et positions machine

| Code | Sens |
|---|---|
| `G53` | Déplacement en coordonnées machine (non modal) |
| `G54` à `G59` | Systèmes de coordonnées pièce 1 à 6 — voir [[work-offsets]] |
| `G28` / `G30` | Retour à une position de référence (souvent via un point intermédiaire : attention à l’ordre des axes) |
| `G92` | Décalage de coordonnées « temporaire » — puissant et piégeux, à éviter sans maîtriser son annulation |

## Module 5 — Compensation d’outil

| Code | Sens |
|---|---|
| `G40` | Annule la compensation de rayon |
| `G41` / `G42` | Compensation à gauche / à droite de la trajectoire |
| `G43 H…` | Compensation de longueur d’outil |
| `G49` | Annule la compensation de longueur |

## Module 6 — Cycles fixes (perçage)

| Code | Sens |
|---|---|
| `G81` | Perçage simple |
| `G82` | Perçage avec temporisation au fond |
| `G83` | Perçage par débourrage (peck : le foret sort pour casser le copeau) |
| `G73` | Débourrage court / brise-copeaux (selon commande) |
| `G84` | Taraudage (rigide ou flottant selon la machine) |
| `G80` | Annule le cycle fixe |
| `G98` / `G99` | Retour au plan initial / au plan de retrait R |

Le détail des cycles (répétition, profondeur, taraudage) est dans [[canned-cycles]].

## Module 7 — Tour

| Code | Sens |
|---|---|
| `G96` | Vitesse de coupe constante (CSS, constant surface speed : le régime change pour garder la même vitesse d’arête) |
| `G97` | Vitesse de broche constante en tr/min |
| `G7` / `G8` | Mode diamètre / rayon (LinuxCNC) |
| `G76` | Cycle de filetage (paramètres très différents selon la commande) |

## Module 8 — Codes M courants

| Code | Sens |
|---|---|
| `M0` / `M1` | Arrêt programme / arrêt optionnel |
| `M2` / `M30` | Fin de programme (`M30` rembobine sur la plupart des commandes) |
| `M3` / `M4` / `M5` | Broche horaire / antihoraire / arrêt — en plasma, souvent torche ON / OFF |
| `M6` | Changement d’outil (avec `T…`) |
| `M7` / `M8` / `M9` | Brouillard / arrosage / arrêt arrosage |
| `M62`–`M65` | Sorties numériques synchronisées ou immédiates (LinuxCNC), utilisées notamment pour le contrôle de hauteur de torche plasma (THC) |

> [!WARN] En plasma, chaque commande a ses propres codes pour la torche, le palpage de hauteur initial (IHS, initial height sense) et le contrôle de hauteur (THC) : FireControl utilise par exemple `H0`/`H1` selon la documentation Langmuir. Le post-processeur du fabricant s’impose — voir [[post-processors]].

## Module 9 — Exemple commenté (fraisage, mm)

```gcode
%
O1001 (PLAQUE 100x60 - CONTOUR)
G21 G17 G40 G49 G80 G90     (mm, plan XY, annulations, absolu)
G54                         (origine piece 1)
T1 M6                       (outil 1 : fraise 10 mm)
S8000 M3                    (broche 8000 tr/min, sens horaire)
G43 H1 Z25.                 (compensation de longueur, Z securite)
M8                          (arrosage)
G0 X-8. Y-8.
Z2.
G1 Z-3. F300.               (plongee)
G41 D1 X0. F800.            (entree avec compensation de rayon)
Y60.
X100.
Y0.
X-2.
G40 X-8. Y-8.               (sortie, annulation)
G0 Z25. M9
M5
G28 G91 Z0.                 (retour Z reference)
G90
M30
%
```

Les vitesses et avances de cet exemple ne sont **pas** des recommandations : elles viennent du calcul de [[feeds-speeds]] et des données du fabricant d’outils.

## Module 10 — Ligne de sécurité

Chaque programme commence par une ligne qui remet les modes dans un état connu, par exemple `G21 G17 G40 G49 G80 G90` (adapter `G20`/`G21`). Elle protège contre les modes laissés actifs par le programme précédent ou par une saisie manuelle (MDI).

## Module 11 — Exemple : lire le programme comme la machine

> [!EXAMPLE] **Le programme commenté ci-dessus, fraise de 10 mm.**
> - Plongée : de `Z2.` à `Z-3.` = 5 mm à `F300` → 5 ÷ 300 × 60 = **1 s**.
> - Contour programmé : (0, −8) → (0, 60) → (100, 60) → (100, 0) → (−2, 0) = 68 + 100 + 60 + 102 = **330 mm** à `F800` → 330 ÷ 800 × 60 ≈ **24,8 s**.
> - `G41 D1` avec un registre `D1` = 5 mm (rayon) : le centre de la fraise passe à 5 mm à l’extérieur de la ligne programmée, la plaque sort à 100 × 60.
> - Piège modal : sans le `G90` après `G28 G91 Z0.`, un programme suivant qui commence par `G0 X-8. Y-8.` sans ligne de sécurité se déplacerait de **8 mm depuis la position actuelle** au lieu d’aller au point (−8, −8).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| `G91` resté actif après un retour `G28 G91 Z0` | Tous les mouvements suivants deviennent incrémentaux | `G90` tout de suite après |
| Centres `I J` incrémentaux alors que la commande attend de l’absolu (`G90.1`), ou l’inverse | Arc refusé (« arc radius error ») ou arc faux | Régler le mode d’arc dans le post |
| `G4 P1` interprété selon un autre dialecte | Attente de 1 ms au lieu de 1 s, ou l’inverse | Vérifier l’unité de `P` dans le manuel |
| `G41` activé sur un mouvement trop court | Alarme ou entaille à l’entrée | Mouvement d’entrée plus long que le rayon d’outil |

## Liste de vérification

Avant de lancer un programme, à partir des pièges déjà décrits plus haut :

- [ ] Une ligne de sécurité en tête remet des modes connus : unités (`G20` ou `G21`), plan (`G17` au fraisage), annulation de compensation (`G40`, `G49`), annulation de cycle (`G80`), absolu (`G90`).
- [ ] Après un `G28 G91 Z0`, un `G90` rétablit l’absolu.
- [ ] L’unité de `G4 P` est celle du manuel de **cette** commande (secondes ou millisecondes).
- [ ] En plasma, le post-processeur est celui du fabricant de la commande (torche, palpage, contrôle de hauteur) — pas un post générique.
- [ ] Les cycles de perçage (`G81`, `G83`, `G84`, `G98`/`G99`) sont ceux documentés pour la commande. Le détail est dans [[canned-cycles]].

## FAQ

### G-code Fanuc, Haas, LinuxCNC, grbl : est-ce la même chose ?
Le cœur (G0–G3, G17–G21, G90/G91, M3/M5…) est commun. Les cycles, les macros, les sous-programmes et les codes machine diffèrent. grbl implémente un sous-ensemble ; sa liste de codes supportés fait foi.

### Faut-il écrire le G-code à la main ?
Pour comprendre, corriger et faire de petites opérations en MDI, oui. Pour les pièces, le FAO et un bon post-processeur font le travail.

## À valider en atelier (Michaël)

- Le dialecte des commandes les plus courantes dans les ateliers visés (plasma et usinage).
- Une ligne de sécurité type pour les machines de l’atelier.

## Sources

- [LinuxCNC — G-codes](https://linuxcnc.org/docs/stable/html/gcode/g-code.html), consulté le 28 novembre 2026.
- [LinuxCNC — M-codes](https://linuxcnc.org/docs/stable/html/gcode/m-code.html), consulté le 28 novembre 2026.
- [LinuxCNC — Coordinate systems](https://linuxcnc.org/docs/stable/html/gcode/coordinates.html), consulté le 28 novembre 2026.
- [grbl — Wiki (codes supportés)](https://github.com/gnea/grbl/wiki), consulté le 28 novembre 2026.
- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf) : liste des codes G et M Haas (G04 P en secondes, G53 non modal, G92…). Consulté le 28 novembre 2026.
- [NIST — The RS274NGC Interpreter, Version 3 (NISTIR 6556)](https://www.nist.gov/publications/nist-rs274ngc-interpreter-version-3) : langage RS274/NGC à l’origine de LinuxCNC. Consulté le 28 novembre 2026.
- [Langmuir Systems — Post Processing for FireControl (PDF)](https://assets.langmuirsystems.com/doc/Post+Processing+for+FireControl.pdf), consulté le 28 novembre 2026.
=== en
G-code (originally standardized as EIA RS-274 and ISO 6983) is the language of CNC machines. **G codes** describe geometry and modes; **M codes** drive machine functions (spindle, coolant, program end). Every control has its dialect: this table follows the **LinuxCNC** documentation, close to Fanuc-style conventions, and flags common differences. The control manual always has the last word. The guide ends with a worked example that reads a program the way the machine does.

## Module 1 — Modal codes: the key idea

Most codes are **modal**: they stay active until another code from the same group replaces them. A `G1` stays active line after line; a forgotten `G91` makes the rest of the program incremental. That is the no. 1 source of “unexplainable” crashes.

## Module 2 — Motion

| Code | Meaning | Notes |
|---|---|---|
| `G0` | Rapid move | Machine max speed; path is not necessarily straight on every control |
| `G1` | Linear interpolation at feed `F` | The basic cutting move |
| `G2` / `G3` | Clockwise / counter-clockwise arc | Centre in `I J K` (or radius `R`) |
| `G4` | Dwell | `P` in seconds on LinuxCNC; milliseconds on some Fanuc-style controls depending on settings — check |

## Module 3 — Planes, units, distances

| Code | Meaning |
|---|---|
| `G17` / `G18` / `G19` | XY / XZ / YZ plane (G18 is the usual lathe plane) |
| `G20` / `G21` | Inches / millimetres |
| `G90` / `G91` | Absolute / incremental coordinates |
| `G90.1` / `G91.1` | Absolute / incremental arc centres `I J K` (LinuxCNC, Mach) |
| `G93` / `G94` / `G95` | Inverse-time / per-minute / per-revolution feed |

## Module 4 — Origins and machine positions

| Code | Meaning |
|---|---|
| `G53` | Move in machine coordinates (non-modal) |
| `G54` to `G59` | Work coordinate systems 1 to 6 — see [Work offsets](/en/guides/work-offsets-g54/) |
| `G28` / `G30` | Return to a reference position (often via an intermediate point: watch axis order) |
| `G92` | “Temporary” coordinate offset — powerful and tricky, avoid unless you master cancelling it |

## Module 5 — Tool compensation

| Code | Meaning |
|---|---|
| `G40` | Cancel cutter radius compensation |
| `G41` / `G42` | Compensation left / right of the path |
| `G43 H…` | Tool length compensation |
| `G49` | Cancel length compensation |

## Module 6 — Canned cycles (drilling)

| Code | Meaning |
|---|---|
| `G81` | Simple drilling |
| `G82` | Drilling with dwell at bottom |
| `G83` | Peck drilling (the drill pulls out to break the chip) |
| `G73` | Chip-break peck (control-dependent) |
| `G84` | Tapping (rigid or floating depending on machine) |
| `G80` | Cancel canned cycle |
| `G98` / `G99` | Retract to the initial plane / to the R retract plane |

Cycle details (repeat, depth, tapping) are in [[canned-cycles]].

## Module 7 — Lathe

| Code | Meaning |
|---|---|
| `G96` | Constant surface speed (CSS: rpm changes to keep the same edge speed) |
| `G97` | Constant spindle RPM |
| `G7` / `G8` | Diameter / radius mode (LinuxCNC) |
| `G76` | Threading cycle (parameters differ a lot between controls) |

## Module 8 — Common M codes

| Code | Meaning |
|---|---|
| `M0` / `M1` | Program stop / optional stop |
| `M2` / `M30` | Program end (`M30` rewinds on most controls) |
| `M3` / `M4` / `M5` | Spindle CW / CCW / stop — in plasma, often torch ON / OFF |
| `M6` | Tool change (with `T…`) |
| `M7` / `M8` / `M9` | Mist / flood / coolant off |
| `M62`–`M65` | Synchronized or immediate digital outputs (LinuxCNC), used among other things for plasma torch height control (THC) |

> [!WARN] In plasma, each control has its own codes for the torch, initial height sensing (IHS) and torch height control (THC): FireControl, for example, uses `H0`/`H1` per Langmuir’s documentation. Use the manufacturer’s post processor — see [[post-processors]].

## Module 9 — Annotated example (milling, mm)

```gcode
%
O1001 (PLATE 100x60 - PROFILE)
G21 G17 G40 G49 G80 G90     (mm, XY plane, cancels, absolute)
G54                         (work offset 1)
T1 M6                       (tool 1: 10 mm end mill)
S8000 M3                    (spindle 8000 rpm, clockwise)
G43 H1 Z25.                 (length comp, safe Z)
M8                          (flood coolant)
G0 X-8. Y-8.
Z2.
G1 Z-3. F300.               (plunge)
G41 D1 X0. F800.            (lead-in with radius comp)
Y60.
X100.
Y0.
X-2.
G40 X-8. Y-8.               (lead-out, cancel)
G0 Z25. M9
M5
G28 G91 Z0.                 (Z reference return)
G90
M30
%
```

The speeds and feeds in this example are **not** recommendations: they come from the [[feeds-speeds]] math and the tool maker’s data.

## Module 10 — Safety line

Start every program with a line that resets modes to a known state, for example `G21 G17 G40 G49 G80 G90` (adapt `G20`/`G21`). It protects against modes left active by the previous program or a manual (MDI) entry.

## Module 11 — Example: reading the program like the machine

> [!EXAMPLE] **The annotated program above, 10 mm end mill.**
> - Plunge: from `Z2.` to `Z-3.` = 5 mm at `F300` → 5 ÷ 300 × 60 = **1 s**.
> - Programmed profile: (0, −8) → (0, 60) → (100, 60) → (100, 0) → (−2, 0) = 68 + 100 + 60 + 102 = **330 mm** at `F800` → 330 ÷ 800 × 60 ≈ **24.8 s**.
> - `G41 D1` with register `D1` = 5 mm (radius): the cutter centre runs 5 mm outside the programmed line, and the plate comes out at 100 × 60.
> - Modal trap: without the `G90` after `G28 G91 Z0.`, a following program that starts with `G0 X-8. Y-8.` and no safety line would move **8 mm from the current position** instead of going to the point (−8, −8).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| `G91` left active after a `G28 G91 Z0` return | Every following move becomes incremental | `G90` immediately after |
| Incremental `I J` centres while the control expects absolute (`G90.1`), or vice versa | Arc rejected (“arc radius error”) or wrong arc | Set the arc mode in the post |
| `G4 P1` read in another dialect | Waits 1 ms instead of 1 s, or the reverse | Check the unit of `P` in the manual |
| `G41` activated on a move that’s too short | Alarm or gouge at the entry | Entry move longer than the tool radius |

## Checklist

Before running a program, from the traps already described above:

- [ ] A safety line at the top sets known modes: units (`G20` or `G21`), plane (`G17` on a mill), cancel compensation (`G40`, `G49`), cancel the cycle (`G80`), absolute (`G90`).
- [ ] After `G28 G91 Z0`, a `G90` puts the program back in absolute.
- [ ] The unit of `G4 P` is the one in **this** control’s manual (seconds or milliseconds).
- [ ] On plasma, the post processor is the control builder’s (torch, height sense, torch height control) — not a generic post.
- [ ] Drilling cycles (`G81`, `G83`, `G84`, `G98`/`G99`) are the ones documented for the control. Details are in [[canned-cycles]].

## FAQ

### Fanuc, Haas, LinuxCNC, grbl G-code: is it the same?
The core (G0–G3, G17–G21, G90/G91, M3/M5…) is shared. Cycles, macros, subprograms and machine codes differ. grbl implements a subset; its supported-code list is the reference.

### Should I write G-code by hand?
To understand, fix, and run small MDI jobs, yes. For parts, CAM and a good post processor do the work.

## For Michaël to review

- The dialect of the most common controls in the target shops (plasma and machining).
- A standard safety line for the shop’s machines.

## Sources

- [LinuxCNC — G-codes](https://linuxcnc.org/docs/stable/html/gcode/g-code.html), consulted November 28, 2026.
- [LinuxCNC — M-codes](https://linuxcnc.org/docs/stable/html/gcode/m-code.html), consulted November 28, 2026.
- [LinuxCNC — Coordinate systems](https://linuxcnc.org/docs/stable/html/gcode/coordinates.html), consulted November 28, 2026.
- [grbl — Wiki (supported codes)](https://github.com/gnea/grbl/wiki), consulted November 28, 2026.
- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf): Haas G and M code list (G04 P in seconds, G53 non-modal, G92…). Consulted November 28, 2026.
- [NIST — The RS274NGC Interpreter, Version 3 (NISTIR 6556)](https://www.nist.gov/publications/nist-rs274ngc-interpreter-version-3): the RS274/NGC language LinuxCNC grew from. Consulted November 28, 2026.
- [Langmuir Systems — Post Processing for FireControl (PDF)](https://assets.langmuirsystems.com/doc/Post+Processing+for+FireControl.pdf), consulted November 28, 2026.
