---
id: sheetcam
hub: software
group: cam
order: 10
mono: SC
nav: SheetCam | SheetCam
kicker: Logiciel · FAO plasma | Software · plasma CAM
level: debutant
schema: HowTo
tags: sheetcam, plasma, cam, dxf, nesting, post-processor
related: bricscad, kerf, lead-ins-pierce, nesting
prices: no
fr_slug: debuter-sheetcam
en_slug: getting-started-sheetcam
fr_title: Débuter avec SheetCam : du DXF au G-code plasma
en_title: Getting started with SheetCam: from DXF to plasma G-code
fr_desc: Unités, job, import DXF, outil plasma, opération, imbrication et post-processeur : la démarche SheetCam pas à pas, avec les pièges que l’équipe SheetCam documente elle-même.
en_desc: Units, job, DXF import, plasma tool, operation, nesting and post processor: the SheetCam workflow step by step, with the pitfalls the SheetCam team documents itself.
reviewed: 2026-11-28
---
=== fr
SheetCam est un logiciel de **FAO 2D** : il transforme un dessin (DXF, SVG…) en parcours de coupe pour plasma, oxycoupage, jet d’eau ou laser. Ce n’est pas un logiciel de dessin. Les manuels officiels sont en anglais ; ce guide en est un compagnon francophone, pas un substitut : réglages d’unités, démarche pas à pas, un job chiffré, imbrication et erreurs courantes.

## Module 1 — En bref

| Question | Réponse courte |
|---|---|
| À quoi sert SheetCam ? | Générer le G-code de découpe 2D à partir d’un DXF |
| Version d’essai ? | Même exécutable que la version payante, sans limite de temps, mais limitée à environ 180 lignes de G-code (équipe SheetCam, forum officiel) |
| Où sont les manuels ? | Page *Support Manuals* de SheetCam LLC, et **Help → Tutorials** dans le logiciel |
| Le piège n° 1 ? | Deux réglages d’unités indépendants |

## Module 2 — Les deux réglages d’unités

L’équipe SheetCam le répète sur son forum : il y a **deux** endroits pour les unités, et ils sont indépendants.

- **Options → Application options** : unités d’affichage et de saisie (le canevas).
- **Options → Machine → Post Processor** : unités du G-code envoyé à la machine.

Ils n’ont pas à être identiques, mais un décalage mal compris donne des pièces 25,4 fois trop grandes ou trop petites. Les deux se vérifient avant la première coupe.

> [!WARN] Les tutoriels intégrés **modifient les Options et Job options** (matière, zone de travail, taille de table). Remettre les réglages de la machine après un tutoriel.

## Module 3 — Démarche pas à pas

1. **Créer le job.** File → New job, puis Options → Job options : taille de la tôle, épaisseur, origine (souvent le coin avant gauche, X0 Y0) et hauteur de dégagement des rapides.
2. **Importer le dessin.** File → Import drawing. Dans la boîte de dialogue, faire correspondre l’échelle et les unités au fichier. Pièce minuscule ou énorme : c’est un conflit d’unités, réimportez.
3. **Vérifier la géométrie.** Contours ouverts, traits en double ou blocs non explosés se règlent idéalement dans le DAO (voir [[bricscad]] et [[dxf-best-practices]]).
4. **Créer l’outil plasma.** Tools → New tool → Plasma. Saisir le kerf, la vitesse, la hauteur de coupe, la hauteur et le délai de perçage **de la charte de la source** — pas d’une valeur trouvée au hasard (voir [[kerf]]).
5. **Créer l’opération.** Operations → opération de découpe au jet (*Jet cutting*, celle qu’utilise le plasma selon l’équipe SheetCam). Choisir la couche, l’outil et le côté : **extérieur** pour le profil, **intérieur** pour les trous, **sur la ligne** pour un traçage.
6. **Régler entrées, sorties et ordre.** Lead-in, lead-out et sens de coupe dépendent de la torche et de la charte (voir [[lead-ins-pierce]]). Les trous se coupent avant le contour extérieur.
7. **Imbriquer** s’il y a plusieurs pièces (voir plus bas).
8. **Choisir le post-processeur.** Options → Machine → Post Processor : celui qui correspond à la commande (Mach3, LinuxCNC, FireControl, etc.).
9. **Simuler, puis écrire le fichier.** Vérifier la simulation (ordre, entrées, rapides), puis File → Post process.

## Module 4 — Le minimum pour qu’un parcours existe

D’après l’équipe SheetCam, il faut au moins : une **pièce** (Part — un import DXF en crée une), une **couche** (Layer), un **outil** et une **opération**. Sans opération, rien ne s’affiche et l’imbrication automatique ne fait rien.

## Module 5 — Exemple : un job de 10 mm, de l’import au post

> [!EXAMPLE] **Bride de 200 × 200 mm en acier doux de 10 mm, Powermax125 à 125 A, air.** Valeurs d’outil tirées de la charte Hypertherm « Mild steel – 125 A – air ».
> - Import : le DXF est en mm. Importé en pouces par erreur, la pièce mesure 200 po, soit 5 080 mm : **25,4 fois trop grande**. On réimporte en mm.
> - Outil plasma : saignée **1,1 mm** ; avance **2 750 mm/min** ; hauteur de perçage **9 mm** ; délai **0,4 s** ; hauteur de coupe **4,6 mm**.
> - Opération : trous en **intérieur** coupés d’abord, profil en **extérieur** en dernier ; SheetCam décale chaque parcours de 1,1 ÷ 2 = **0,55 mm** vers la chute.
> - Post : celui de la commande de la table ; unités du G-code vérifiées dans Options → Machine → Post Processor avant d’écrire le fichier.

## Module 6 — Imbrication automatique (version 8)

Selon la FAQ et le démarrage rapide v8, l’imbrication automatique part des **parcours déjà créés** (décalage de kerf, entrées et sorties compris), pas seulement du contour. Le logiciel calcule plusieurs variantes ; on en choisit une, puis Apply. L’imbrication manuelle reste possible. Voir aussi [[nesting]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Unités d’import ou du post mal réglées | Pièce 25,4× trop grande ou petite | Vérifier les deux réglages d’unités, réimporter |
| Contours ouverts, mauvaise couche | Rien ne s’affiche après l’opération | Fermer les contours dans le DAO, vérifier la couche choisie |
| Kerf absent ou trop petit | Trous trop grands, pièces trop petites | Mesurer un coupon, corriger le kerf de l’outil |
| Version d’essai (≈ 180 lignes) | G-code tronqué | Licence, ou tester avec une petite pièce |
| Post qui n’est pas celui de la commande | La machine ignore la hauteur de torche | Utiliser le post fourni par le fabricant de la table |

## Liste de vérification avant de couper

- [ ] Les deux réglages d’unités sont confirmés
- [ ] Tôle, épaisseur et origine du job correspondent à la table
- [ ] Outil créé avec les valeurs de la charte de la source et des consommables installés
- [ ] Trous en intérieur, profil en extérieur, trous coupés en premier
- [ ] Entrées hors des arêtes fonctionnelles de la pièce
- [ ] Post-processeur de la commande, simulation vérifiée

## FAQ

### SheetCam peut-il dessiner des pièces ?
Il a des outils 2D simples, mais ce n’est pas un DAO. Le dessin se fait dans BricsCAD, AutoCAD, SolidWorks, Fusion ou autre, puis s’exporte en DXF.

### Quel post-processeur choisir ?
Celui de la commande. Les fabricants de tables fournissent souvent le leur (par exemple Langmuir pour FireControl). Si la commande n’est pas dans la bibliothèque, SheetCam documente une API de post-processeur et peut réaliser un post sur mesure (sales@sheetcam.com, selon le forum officiel).

### La version d’essai suffit-elle pour apprendre ?
Oui pour apprendre l’interface : c’est le même logiciel. La limite d’environ 180 lignes empêche seulement de produire des programmes longs.

## À valider en atelier (Michaël)

- Les post-processeurs les plus courants dans les ateliers québécois (Machitech, FastCAM, contrôleurs courants).
- Un modèle de job type (taille de table, origine, unités) à proposer en exemple.
- Toute différence de menus entre la v8 et la copie de travail de l’atelier.

## Sources

- [SheetCam LLC — Support Manuals](https://sheetcamshop.myshopify.com/pages/support) (guides 8.0, manuels A4 et US Letter), consulté le 28 novembre 2026.
- [Forum SheetCam — « Where to learn Sheetcam »](https://forum.sheetcam.com/t/where-to-learn-sheetcam/8102), réponse de l’équipe (sheetcamCS2), 10 septembre 2024, consulté le 28 novembre 2026.
- [Hypertherm — Powermax125, mild steel 125 A air cut chart](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/vkl1065237733940.html), consulté le 28 novembre 2026.
- FAQ et démarrage rapide SheetCam v8 (l’opération doit exister avant l’imbrication automatique).
=== en
SheetCam is **2D CAM** software: it turns a drawing (DXF, SVG…) into cut paths for plasma, oxy-fuel, waterjet or laser. It is not a drawing program. The official manuals are in English; this guide is a companion, not a substitute: unit settings, step-by-step workflow, a worked job, nesting and common mistakes.

## Module 1 — At a glance

| Question | Short answer |
|---|---|
| What is SheetCam for? | Generating 2D cutting G-code from a DXF |
| Trial version? | Same executable as the paid version, no time limit, but capped at about 180 lines of G-code (SheetCam team, official forum) |
| Where are the manuals? | SheetCam LLC *Support Manuals* page, and **Help → Tutorials** in the software |
| Pitfall no. 1? | Two independent unit settings |

## Module 2 — The two unit settings

The SheetCam team repeats it on its forum: there are **two** places for units, and they are independent.

- **Options → Application options**: display and input units (the canvas).
- **Options → Machine → Post Processor**: units of the G-code sent to the machine.

They do not have to match, but a misunderstood mismatch gives parts 25.4 times too large or too small. Check both before the first cut.

> [!WARN] The built-in tutorials **change Options and Job options** (material, work area, table size). Restore the machine settings after a tutorial.

## Module 3 — Step by step

1. **Create the job.** File → New job, then Options → Job options: sheet size, thickness, origin (often the front-left corner, X0 Y0) and rapid clearance height.
2. **Import the drawing.** File → Import drawing. In the dialog, match scale and units to the file. Tiny or huge part: that is a units conflict, re-import.
3. **Check the geometry.** Open contours, duplicate lines or unexploded blocks are best fixed in CAD (see [[bricscad]] and [[dxf-best-practices]]).
4. **Create the plasma tool.** Tools → New tool → Plasma. Enter kerf, speed, cut height, pierce height and pierce delay **from the power supply’s cut chart** — not a number found at random (see [[kerf]]).
5. **Create the operation.** Operations → jet cutting operation (*Jet cutting*, the one plasma uses according to the SheetCam team). Pick the layer, tool and side: **outside** for the profile, **inside** for holes, **on the line** for marking.
6. **Set lead-ins, lead-outs and order.** Lead-in, lead-out and cut direction depend on the torch and chart (see [[lead-ins-pierce]]). Holes are cut before the outside profile.
7. **Nest** when there are several parts (see below).
8. **Choose the post processor.** Options → Machine → Post Processor: the one matching the control (Mach3, LinuxCNC, FireControl, etc.).
9. **Simulate, then write the file.** Check the simulation (order, leads, rapids), then File → Post process.

## Module 4 — The minimum for a toolpath to exist

According to the SheetCam team you need at least: a **part** (a DXF import creates one), a **layer**, a **tool** and an **operation**. Without an operation nothing shows and auto-nesting does nothing.

## Module 5 — Example: a 3/8 in job, from import to post

> [!EXAMPLE] **8 × 8 in flange in 3/8 in mild steel, Powermax125 at 125 A, air.** Tool values from the Hypertherm “Mild steel – 125 A – air” chart.
> - Import: the DXF is in inches. Imported as mm by mistake, the part measures 8 mm: **25.4 times too small**. Re-import in inches.
> - Plasma tool: kerf **0.042 in**; feed **114 in/min**; pierce height **0.36 in**; delay **0.4 s**; cut height **0.18 in**.
> - Operation: holes **inside** cut first, profile **outside** last; SheetCam offsets each path by 0.042 ÷ 2 = **0.021 in** toward the scrap.
> - Post: the one for the table’s control; G-code units checked in Options → Machine → Post Processor before writing the file.

## Module 6 — Auto-nesting (version 8)

Per the v8 FAQ and quick start, auto-nesting works from the **toolpaths already created** (kerf offset, leads included), not just the outline. The software computes several variants; pick one, then Apply. Manual nesting is still available. See also [[nesting]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Import or post units set wrong | Part 25.4× too big or small | Check both unit settings, re-import |
| Open contours, wrong layer | Nothing shows after the operation | Close contours in CAD, check the selected layer |
| Kerf missing or too small | Holes oversize, parts undersize | Measure a coupon, correct the tool kerf |
| Trial version (≈ 180 lines) | Truncated G-code | License it, or test with a small part |
| Post does not match the control | Machine ignores torch height | Use the post supplied by the table maker |

## Pre-cut checklist

- [ ] Both unit settings confirmed
- [ ] Job sheet, thickness and origin match the table
- [ ] Tool built from the chart for the installed power supply and consumables
- [ ] Holes inside, profile outside, holes cut first
- [ ] Lead-ins kept off functional edges
- [ ] Post processor for the control, simulation checked

## FAQ

### Can SheetCam draw parts?
It has simple 2D tools, but it is not CAD. Drawing happens in BricsCAD, AutoCAD, SolidWorks, Fusion or similar, then gets exported as DXF.

### Which post processor?
The one for the control. Table makers often supply their own (for example Langmuir for FireControl). If the control is missing, SheetCam documents a post-processor API and can quote a custom post (sales@sheetcam.com, per the official forum).

### Is the trial enough to learn?
Yes, for learning the interface: it is the same software. The roughly 180-line cap only prevents producing long programs.

## For Michaël to review

- The post processors most used in Quebec shops (Machitech, FastCAM, common controls).
- A typical job template (table size, origin, units) to offer as an example.
- Any menu differences between v8 and the shop’s working copy.

## Sources

- [SheetCam LLC — Support Manuals](https://sheetcamshop.myshopify.com/pages/support) (8.0 guides, A4 and US Letter manuals), consulted November 28, 2026.
- [SheetCam forum — “Where to learn Sheetcam”](https://forum.sheetcam.com/t/where-to-learn-sheetcam/8102), team reply (sheetcamCS2), September 10, 2024, consulted November 28, 2026.
- [Hypertherm — Powermax125, mild steel 125 A air cut chart](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/vkl1065237733940.html), consulted November 28, 2026.
- SheetCam v8 FAQ and quick start (the operation must exist before auto-nesting).
