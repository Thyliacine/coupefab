---
id: freecad-cam
hub: software
group: cam
order: 50
mono: FC
nav: FreeCAD (CAM) | FreeCAD CAM
kicker: Logiciel libre · FAO | Open source · CAM
level: intermediaire
schema: HowTo
tags: freecad, cam, path, open source, job, tool controller, profile, pocket, adaptive, dressup, tags, dogbone, simulator, sanity, post processor, grbl, linuxcnc, mach, masso, sheetmetal addon
related: post-processors, gcode, ugs-grbl, linuxcnc
fr_slug: freecad-cam
en_slug: freecad-cam
fr_title: FreeCAD CAM : la FAO libre et gratuite, de la tâche au G-code
en_title: FreeCAD CAM: free open-source CAM, from job to G-code
fr_desc: L’atelier CAM de FreeCAD 1.0 (anciennement Path) : tâche, outils, opérations Profil, Poche et Adaptive, simulation, choix du post-processeur pour grbl, LinuxCNC ou Mach, et tôlerie avec l’extension SheetMetal.
en_desc: FreeCAD 1.0’s CAM workbench (formerly Path): job, tools, Profile, Pocket and Adaptive operations, simulation, choosing a post processor for grbl, LinuxCNC or Mach, and sheet metal with the SheetMetal add-on.
reviewed: 2026-11-28
---
=== fr
FreeCAD est un modeleur 3D paramétrique **libre et gratuit**, sans restriction d’usage commercial. Son atelier **CAM** (appelé **Path** avant la version 1.0) fait de la FAO 2,5 axes sérieuse : poches, contours, évidement adaptatif, perçage, gravure. Ce n’est pas le logiciel le plus rapide à apprendre, mais une fois la tâche bien montée, on obtient un G-code propre et on peut lire et modifier le post soi-même. Traitez-le comme n’importe quelle FAO : le programme n’est bon que si l’origine, l’outil et le brut correspondent à ce qui est réellement sur la machine.

## Module 1 — Ce qu’il faut savoir avant de commencer

- **Versions** : la 1.0 (novembre 2024) a renommé Path en CAM et ajouté un nouveau simulateur ; la 1.1 (mars 2026) a remplacé la gestion d’outils par une nouvelle bibliothèque (Better Tool Library), ajouté le profil en plusieurs passes et amélioré l’Adaptive. Les captures d’écran des vieux tutoriels ne correspondent donc plus toujours.
- **Chaîne** : pièce (Part Design ou STEP importé) → **Tâche** (Job) → **contrôleurs d’outil** → **opérations** → **habillages** (dressups) → **simulation** → **post-processeur** → G-code.
- **Ce qui ne vient pas avec** : pas de gestion de hauteur de torche pour le plasma, et pas de FAO 3D aussi poussée que les logiciels commerciaux.

> [!TIP] Travaillez sur une pièce **entièrement contrainte**. Quand une esquisse bouge, FreeCAD recalcule les faces ; une opération attachée à une face qui a changé de nom peut perdre sa référence. La 1.0 a beaucoup amélioré ce problème de « nommage topologique », mais une esquisse bien contrainte reste la meilleure protection.

## Module 2 — Monter la Tâche (Job) comme on monte la pièce

La Tâche est l’équivalent du montage sur la machine. Elle regroupe le modèle, le brut, l’origine, les outils et le post. Ses onglets : **Général**, **Sortie**, **Montage** (Setup), **Outils** et **Plan de travail**.

1. **Modèle** : sélectionnez le corps à usiner.
2. **Brut** (Stock) : une boîte ou un cylindre aux dimensions réelles, ou « à partir de la base » avec une surépaisseur. Mesurez le vrai brut au pied à coulisse ; ne devinez pas.
3. **Orientation et alignement** : choisissez une face ou une arête pour orienter, puis un **sommet** pour placer l’origine.
4. **Sortie** : nom et dossier du fichier G-code, et **post-processeur**.

> [!WARN] L’origine de la Tâche doit être **exactement** le point que vous allez palper ou toucher sur la machine (coin du brut, dessus de la pièce, centre d’un alésage). Si la FAO met le zéro au fond de la pièce et que la machine a son zéro sur le dessus, la première plongée se fait dans le brut à pleine vitesse. Voir [[work-offsets]].

> [!TIP] Prenez l’habitude de mettre le Z0 **sur le dessus du brut**. Toutes les profondeurs deviennent négatives, et un Z positif veut dire « dans les airs ». C’est la convention la plus courante en atelier, et elle se vérifie d’un coup d’œil dans le G-code.

## Module 3 — Outils et contrôleurs d’outil

FreeCAD sépare deux choses :

| Élément | Contenu | Pourquoi |
|---|---|---|
| **Outil** (ToolBit) | Forme et dimensions : diamètre, longueur de coupe, nombre de dents | La géométrie du parcours |
| **Contrôleur d’outil** | Un outil + vitesse de broche + avances horizontale et verticale (+ numéro d’outil) | Le même outil peut servir avec des vitesses différentes dans une même tâche |

- Saisissez le **vrai** diamètre de l’outil. Pour une fraise reprise ou affûtée, mesurez-la.
- L’avance verticale sert aux plongées : réglez-la nettement plus bas que l’avance horizontale, ou évitez les plongées droites (voir le module 5).
- Les vitesses se calculent comme dans [[feeds-speeds]] ; FreeCAD ne les invente pas pour vous.

> [!NOTE] Le G0 (déplacement rapide) n’a pas de mot F dans le G-code : la machine le fait à sa vitesse rapide réglée dans la commande. Les vitesses rapides du contrôleur d’outil servent à l’estimation du temps, pas à brider la machine.

## Module 4 — Les opérations, dans l’ordre d’usinage

| Opération | Usage en atelier |
|---|---|
| **Surfaçage** (Face) | Mettre le dessus du brut à plat et à la cote |
| **Adaptive** | Évider une poche ou dégrossir autour d’un contour avec un engagement d’outil limité |
| **Poche** (Pocket Shape) | Poche classique en zigzag ou en offset, souvent en finition |
| **Profil** | Contour intérieur ou extérieur ; plusieurs passes possibles depuis la 1.1 |
| **Hélice** (Helix) | Trous de gros diamètre interpolés à la fraise |
| **Perçage** | Cycles de perçage sur des trous détectés automatiquement |
| **Gravure** | Suivre une ligne ou un texte |

L’**Adaptive** fait varier l’engagement de l’outil pour que l’enlèvement de matière ne dépasse jamais une valeur maximale. On règle l’**écart (step over) en pourcentage du diamètre** : c’est le même principe que l’usinage trochoïdal des logiciels commerciaux. Il permet de prendre toute la longueur de coupe en profondeur avec une petite passe latérale.

> [!EXAMPLE] **Une plaque de 100 × 60 × 12,7 mm avec une poche et un contour.** Z0 sur le dessus, brut mesuré 12,9 mm (il y a 0,2 mm à surfacer).
> 1. Surfaçage à Z −0,2.
> 2. Adaptive dans la poche, en laissant une surépaisseur sur les parois.
> 3. Poche ou Profil de finition sur les parois, pleine profondeur.
> 4. Profil extérieur jusqu’à Z −13,1 (un peu sous l’épaisseur, dans la martyre), avec des attaches (module 5).
> Les valeurs de passe et de surépaisseur viennent de votre fiche outil, pas de la FAO.

## Module 5 — Les habillages (dressups)

Un habillage modifie un parcours existant sans refaire l’opération.

- **Attaches** (Tag) : laisse des petits ponts de matière sur un contour pour que la pièce ne parte pas au dernier tour. On les casse ensuite à la main ou au ciseau et on lime à plat.
- **Dogbone** : surcoupe les coins intérieurs. Une fraise ronde ne peut pas faire un coin vif intérieur ; le dogbone enlève la matière dans le coin pour qu’une pièce carrée puisse s’y emboîter.
- **Entrée/Sortie** (LeadInOut) : ajoute une entrée en arc pour éviter la marque d’arrêt sur la paroi.
- **Rampe** : remplace la plongée droite par une descente en rampe, plus douce pour une fraise qui ne coupe pas au centre.

> [!WARN] Sans attaches ni bridage de la pièce, une pièce découpée dans une plaque peut être projetée au dernier passage et se coincer contre la fraise. Attaches, vis dans la martyre ou bridage : choisissez avant de lancer le contour.

## Module 6 — Vérifier avant de couper

1. **Simulateur** : regardez le brut se faire usiner. Cherchez les plongées dans la pièce, les poches oubliées, les déplacements rapides trop bas.
2. **Inspecter** (CAM Inspect) : affiche le G-code interne d’une opération. Pratique pour vérifier une profondeur précise.
3. **Sanity** (CAM Sanity) : produit un rapport HTML avec images — outils, brut, origine, opérations. C’est l’équivalent d’une fiche de réglage pour l’opérateur.

> [!TIP] Imprimez le rapport Sanity et gardez-le avec la pièce. Le G-code dit « T3 », mais pas quel outil est le T3, ni comment le brut est orienté.

## Module 7 — Choisir et tester le post-processeur

Chaque commande parle son propre dialecte de G-code. Le post traduit le G-code interne de FreeCAD dans ce dialecte : extension du fichier, entête (unités, plan de travail, système de coordonnées), changements d’outil, fin de programme.

| Commande | Post typique |
|---|---|
| grbl / grblHAL | `grbl` |
| LinuxCNC | `linuxcnc` |
| Mach3 / Mach4 | `mach3_mach4` |
| Masso | post Masso (ajouté en 1.1) |
| Autre | `centroid`, `fanuc` ou un autre de la liste ; à adapter |

Première exécution d’un nouveau post :

1. Lisez l’**entête** : unités (G20/G21), G90, plan G17, décalage (G54).
2. Vérifiez les **changements d’outil** (M6 que votre machine accepte ou non) et le **démarrage de broche** (M3 Sxxxx).
3. Faites un essai **à vide**, Z décalé au-dessus de la pièce, la main près de l’arrêt d’urgence.

> [!WARN] Un post générique ne connaît pas les particularités de votre machine (changeur d’outil, broche commandée ou manuelle, plasma). Voir [[post-processors]] et [[gcode]].

## Module 8 — Tôlerie et plasma

- L’extension communautaire **SheetMetal** (gestionnaire d’extensions) ajoute brides, plis et **déplié**, avec export du déplié en DXF. Ce DXF se traite ensuite comme n’importe quel autre : voir [[dxf-best-practices]] et [[bend-allowance]].
- Pour le **plasma**, FreeCAD ne gère pas la hauteur de torche ni les cycles de perçage plasma. Utilisez [[sheetcam]] ou une commande qui s’en charge, comme QtPlasmaC sous [[linuxcnc]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Origine de la Tâche différente du zéro machine | Plongée dans la pièce ou coupe dans le vide | Même point en FAO et à la machine, vérifié au simulateur |
| Brut deviné | Rapides dans la matière, passes d’air | Mesurer le brut et le saisir |
| Diamètre d’outil faux | Cotes décalées du double de l’erreur sur le rayon | Mesurer l’outil |
| Plongée droite avec une fraise qui ne coupe pas au centre | Outil cassé | Rampe ou hélice |
| Contour sans attaches ni bridage | Pièce projetée | Attaches ou vis |
| Post jamais testé | Commande inconnue, broche qui ne démarre pas | Lire l’entête, essai à vide |

## Liste de vérification avant de lancer

- [ ] Pièce entièrement contrainte, opérations recalculées après toute modification
- [ ] Brut mesuré et saisi
- [ ] Origine de la Tâche = zéro palpé sur la machine
- [ ] Bon diamètre et bon numéro pour chaque outil
- [ ] Attaches, rampe et entrées en place
- [ ] Simulation sans plongée suspecte
- [ ] Rapport Sanity imprimé
- [ ] Entête du G-code lu, premier essai à vide

## FAQ

### FreeCAD peut-il remplacer Fusion ?
Pour du fraisage 2,5 axes et un usage commercial sans abonnement, oui, avec plus d’effort. La FAO 3D avancée et l’ergonomie restent en retrait. Voir [[fusion-cam]].

### Mes opérations sont devenues fausses après une modification de la pièce. Pourquoi ?
Une face ou une arête de référence a changé. Rouvrez l’opération, resélectionnez la géométrie et recalculez.

### Pourquoi mes tutoriels ne ressemblent plus à mon écran ?
Path est devenu CAM en 1.0, et la bibliothèque d’outils a changé en 1.1. Cherchez la documentation de votre version.

## À valider en atelier (Michaël)

- Un essai complet FreeCAD → votre machine pour confirmer le post (entête, changement d’outil, broche).
- La profondeur de sortie habituelle dans la martyre pour les contours débouchants.

## Sources

- [FreeCAD — CAM Workbench](https://wiki.freecad.org/CAM_Workbench), consulté le 28 novembre 2026.
- [FreeCAD — Notes de version 1.0](https://wiki.freecad.org/Release_notes_1.0) et [1.1](https://wiki.freecad.org/Release_notes_1.1), consulté le 28 novembre 2026.
- [FreeCAD — CAM Job](https://wiki.freecad.org/CAM_Job) et [CAM ToolController](https://wiki.freecad.org/CAM_ToolController), consulté le 28 novembre 2026.
- [FreeCAD — CAM Adaptive](https://wiki.freecad.org/CAM_Adaptive), consulté le 28 novembre 2026.
- [FreeCAD — CAM DressupTag](https://wiki.freecad.org/CAM_DressupTag) et [CAM DressupDogbone](https://wiki.freecad.org/CAM_DressupDogbone), consulté le 28 novembre 2026.
- [FreeCAD — CAM Sanity](https://wiki.freecad.org/CAM_Sanity) et [CAM Post](https://wiki.freecad.org/CAM_Post), consulté le 28 novembre 2026.
- [FreeCAD — SheetMetal Workbench](https://wiki.freecad.org/SheetMetal_Workbench), consulté le 28 novembre 2026.
- [9to5Linux — FreeCAD 1.1 Released](https://9to5linux.com/freecad-1-1-released-with-improved-wayland-support-new-tools-and-more) : sortie le 25 mars 2026, nouveau système de bibliothèque d’outils CAM. Consulté le 28 novembre 2026.

=== en
FreeCAD is a **free, open-source** parametric 3D modeller with no restriction on commercial use. Its **CAM** workbench (called **Path** before version 1.0) does serious 2.5-axis CAM: pockets, contours, adaptive clearing, drilling, engraving. It isn’t the quickest to learn, but once the job is set up properly you get clean G-code and you can read and edit the post yourself. Treat it like any CAM package: the program is only good if the origin, tool and stock match what’s actually on the machine.

## Module 1 — What to know before you start

- **Versions**: 1.0 (November 2024) renamed Path to CAM and added a new simulator; 1.1 (March 2026) replaced tool management with a new library (Better Tool Library), added multi-pass profiles and improved Adaptive. Screenshots in older tutorials don’t always match any more.
- **Chain**: part (Part Design or imported STEP) → **Job** → **tool controllers** → **operations** → **dressups** → **simulation** → **post processor** → G-code.
- **What’s not included**: no torch height control for plasma, and 3D CAM isn’t as advanced as commercial packages.

> [!TIP] Work on a **fully constrained** part. When a sketch moves, FreeCAD recomputes the faces; an operation attached to a face that got renamed can lose its reference. 1.0 greatly improved this “topological naming” problem, but a well-constrained sketch is still the best protection.

## Module 2 — Set up the Job like you set up the part

The Job is the equivalent of the setup on the machine. It holds the model, stock, origin, tools and post. Its tabs: **General**, **Output**, **Setup**, **Tools** and **Workplan**.

1. **Model**: select the body to machine.
2. **Stock**: a box or cylinder at the real size, or “from base” with an extension. Measure the real stock with calipers; don’t guess.
3. **Orientation and alignment**: pick a face or edge to orient, then a **vertex** to place the origin.
4. **Output**: G-code file name and folder, and **post processor**.

> [!WARN] The Job origin must be **exactly** the point you’ll probe or touch off on the machine (stock corner, top of part, centre of a bore). If CAM puts zero at the bottom of the part and the machine has zero on top, the first plunge goes into the stock at full feed. See [[work-offsets]].

> [!TIP] Make a habit of putting Z0 **on top of the stock**. All depths become negative and a positive Z means “in the air”. It’s the most common shop convention, and you can check it at a glance in the G-code.

## Module 3 — Tools and tool controllers

FreeCAD separates two things:

| Item | Contents | Why |
|---|---|---|
| **Tool** (ToolBit) | Shape and size: diameter, flute length, number of flutes | Toolpath geometry |
| **Tool controller** | A tool + spindle speed + horizontal and vertical feeds (+ tool number) | The same tool can run at different speeds in one job |

- Enter the **real** tool diameter. For a reground cutter, measure it.
- Vertical feed is for plunges: set it well below horizontal feed, or avoid straight plunges (see module 5).
- Speeds are worked out as in [[feeds-speeds]]; FreeCAD doesn’t invent them for you.

> [!NOTE] G0 (rapid) has no F word in G-code: the machine moves at the rapid rate set in the control. The tool controller’s rapid speeds are for time estimates, not for limiting the machine.

## Module 4 — Operations, in machining order

| Operation | Shop use |
|---|---|
| **Face** | Get the top of the stock flat and to size |
| **Adaptive** | Clear a pocket or rough around a contour with limited tool engagement |
| **Pocket** (Pocket Shape) | Classic zigzag or offset pocket, often for finishing |
| **Profile** | Inside or outside contour; multiple passes possible since 1.1 |
| **Helix** | Large holes interpolated with an end mill |
| **Drilling** | Drilling cycles on automatically detected holes |
| **Engrave** | Follow a line or text |

**Adaptive** varies tool engagement so material removal never exceeds a maximum. You set the **step over as a percentage of diameter**: same principle as trochoidal machining in commercial packages. It lets you use the full flute length in depth with a small side step.

> [!EXAMPLE] **A 100 × 60 × 12.7 mm plate with a pocket and a contour.** Z0 on top, stock measured at 12.9 mm (0.2 mm to face off).
> 1. Face to Z −0.2.
> 2. Adaptive in the pocket, leaving stock on the walls.
> 3. Finishing Pocket or Profile on the walls, full depth.
> 4. Outside Profile to Z −13.1 (slightly past thickness, into the spoilboard), with tags (module 5).
> Step and stock-to-leave values come from your tool data, not from CAM.

## Module 5 — Dressups

A dressup modifies an existing toolpath without redoing the operation.

- **Tags**: leave small bridges of material on a contour so the part doesn’t fly off on the last pass. Break them off by hand or with a chisel, then file flat.
- **Dogbone**: overcuts inside corners. A round cutter can’t make a sharp inside corner; the dogbone removes material in the corner so a square part can fit in.
- **LeadInOut**: adds an arc lead-in to avoid a dwell mark on the wall.
- **Ramp**: replaces a straight plunge with a ramped descent, easier on a cutter that isn’t centre-cutting.

> [!WARN] Without tags or clamping, a part cut out of a plate can be thrown on the last pass and jam against the cutter. Tags, screws into the spoilboard or clamps: decide before running the contour.

## Module 6 — Check before you cut

1. **Simulator**: watch the stock get machined. Look for plunges into the part, missed pockets, rapids too low.
2. **Inspect** (CAM Inspect): shows an operation’s internal G-code. Handy for checking an exact depth.
3. **Sanity** (CAM Sanity): produces an HTML report with images — tools, stock, origin, operations. It’s the equivalent of a setup sheet for the operator.

> [!TIP] Print the Sanity report and keep it with the part. The G-code says “T3” but not which tool T3 is, or how the stock is oriented.

## Module 7 — Choose and test the post processor

Every control speaks its own G-code dialect. The post translates FreeCAD’s internal G-code into that dialect: file extension, header (units, work plane, coordinate system), tool changes, program end.

| Control | Typical post |
|---|---|
| grbl / grblHAL | `grbl` |
| LinuxCNC | `linuxcnc` |
| Mach3 / Mach4 | `mach3_mach4` |
| Masso | Masso post (added in 1.1) |
| Other | `centroid`, `fanuc` or another from the list; adapt it |

First run of a new post:

1. Read the **header**: units (G20/G21), G90, G17 plane, offset (G54).
2. Check **tool changes** (M6 your machine accepts or not) and **spindle start** (M3 Sxxxx).
3. Do a **dry run**, Z offset above the part, hand near the E-stop.

> [!WARN] A generic post doesn’t know your machine’s specifics (tool changer, controlled or manual spindle, plasma). See [[post-processors]] and [[gcode]].

## Module 8 — Sheet metal and plasma

- The community **SheetMetal** add-on (Addon Manager) adds flanges, bends and **unfold**, with DXF export of the flat pattern. That DXF is then handled like any other: see [[dxf-best-practices]] and [[bend-allowance]].
- For **plasma**, FreeCAD doesn’t handle torch height or plasma pierce cycles. Use [[sheetcam]] or a control that handles it, such as QtPlasmaC on [[linuxcnc]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Job origin different from machine zero | Plunge into the part or cutting air | Same point in CAM and on the machine, checked in the simulator |
| Guessed stock | Rapids into material, air passes | Measure stock and enter it |
| Wrong tool diameter | Sizes off by twice the radius error | Measure the tool |
| Straight plunge with a non-centre-cutting end mill | Broken tool | Ramp or helix |
| Contour with no tags or clamping | Part thrown | Tags or screws |
| Post never tested | Unknown command, spindle doesn’t start | Read the header, dry run |

## Checklist before running

- [ ] Part fully constrained, operations recomputed after any change
- [ ] Stock measured and entered
- [ ] Job origin = zero probed on the machine
- [ ] Right diameter and number for every tool
- [ ] Tags, ramps and lead-ins in place
- [ ] Simulation with no suspicious plunge
- [ ] Sanity report printed
- [ ] G-code header read, first run dry

## FAQ

### Can FreeCAD replace Fusion?
For 2.5-axis milling and commercial use without a subscription, yes, with more effort. Advanced 3D CAM and ergonomics lag behind. See [[fusion-cam]].

### My operations went wrong after I edited the part. Why?
A reference face or edge changed. Reopen the operation, reselect the geometry and recompute.

### Why don’t my tutorials match my screen?
Path became CAM in 1.0, and the tool library changed in 1.1. Look for documentation for your version.

## For Michaël to review

- A full FreeCAD → your machine test to confirm the post (header, tool change, spindle).
- The usual break-through depth into the spoilboard for through contours.

## Sources

- [FreeCAD — CAM Workbench](https://wiki.freecad.org/CAM_Workbench), accessed November 28, 2026.
- [FreeCAD — Release notes 1.0](https://wiki.freecad.org/Release_notes_1.0) and [1.1](https://wiki.freecad.org/Release_notes_1.1), consulted November 28, 2026.
- [FreeCAD — CAM Job](https://wiki.freecad.org/CAM_Job) and [CAM ToolController](https://wiki.freecad.org/CAM_ToolController), consulted November 28, 2026.
- [FreeCAD — CAM Adaptive](https://wiki.freecad.org/CAM_Adaptive), consulted November 28, 2026.
- [FreeCAD — CAM DressupTag](https://wiki.freecad.org/CAM_DressupTag) and [CAM DressupDogbone](https://wiki.freecad.org/CAM_DressupDogbone), consulted November 28, 2026.
- [FreeCAD — CAM Sanity](https://wiki.freecad.org/CAM_Sanity) and [CAM Post](https://wiki.freecad.org/CAM_Post), consulted November 28, 2026.
- [FreeCAD — SheetMetal Workbench](https://wiki.freecad.org/SheetMetal_Workbench), consulted November 28, 2026.
- [9to5Linux — FreeCAD 1.1 Released](https://9to5linux.com/freecad-1-1-released-with-improved-wayland-support-new-tools-and-more): released March 25, 2026, new CAM tool library system. Consulted November 28, 2026.
