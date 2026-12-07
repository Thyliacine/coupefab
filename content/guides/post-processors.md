---
id: post-processors
hub: fundamentals
order: 2
nav: Post-processeurs | Post processors
kicker: Fondamentaux · FAO | Fundamentals · CAM
level: intermediaire
schema: HowTo
tags: post processor, cam, fusion, mastercam, sheetcam, g-code
related: gcode, fusion-cam, mastercam-posts-lathe, sheetcam
fr_slug: post-processeurs
en_slug: post-processors
fr_title: Post-processeurs : choisir, tester et modifier sans casser la machine
en_title: Post processors: choose, test and edit without crashing the machine
fr_desc: Ce que fait un post-processeur, où trouver le bon pour votre commande (Fusion, Mastercam, SheetCam…), comment le valider à blanc et quelles modifications sont sûres.
en_desc: What a post processor does, where to find the right one for your control (Fusion, Mastercam, SheetCam…), how to dry-run it and which edits are safe.
reviewed: 2026-12-07
status: brouillon
---
=== fr
La FAO calcule des trajectoires dans un format neutre. Le **post-processeur** (ou « post ») les traduit dans le dialecte exact de **votre** commande : en-tête, unités, format des arcs, changements d’outil, codes de torche ou de broche, fin de programme. Un bon parcours avec un mauvais post donne un mauvais programme. Ce guide explique ce que décide le post, où trouver le bon, comment lire un arc pour diagnostiquer un post, et comment valider et modifier un post sans risque.

## Module 1 — Ce que le post décide

| Élément | Exemple de différence entre commandes |
|---|---|
| Arcs | `I J` incrémentaux ou absolus, `R`, ou arcs découpés en segments |
| Changement d’outil | `T1 M6`, `M6 T1`, ou pause manuelle |
| Compensation | Sortie de `G41/G42` ou trajectoire déjà décalée |
| Plasma | Codes torche, palpage (IHS), contrôle de hauteur (THC) : `M3/M5`, `M62/M63`, `H0/H1`… |
| Format | Nombre de décimales, numéros de ligne, `%`, commentaires `( )` ou `;` |
| Sécurité | Ligne d’initialisation, retours `G28`/`G53` |

## Module 2 — Lire un arc pour diagnostiquer un post

> [!EXAMPLE] **Quart de cercle de rayon 10 mm, centre en (0, 0), de (10, 0) à (0, 10), sens antihoraire.**
> - Centre **incrémental** (par rapport au point de départ) : `G03 X0 Y10 I-10 J0`
> - Centre **absolu** : `G03 X0 Y10 I0 J0`
> - Par le **rayon** : `G03 X0 Y10 R10`
> Si le post sort `I0 J0` (absolu) et que la commande lit de l’incrémental, elle place le centre sur le point de départ : rayon nul, alarme d’arc ou trajectoire fausse. La correction se fait **dans le post** (ou un réglage de la commande), pas à la main dans le programme.

> [!NOTE] Le nombre de décimales compte aussi : en pouces, 3 décimales donnent une résolution de 0,001 po (0,0254 mm) ; en métrique, 3 décimales donnent 0,001 mm. Trop peu de décimales peut faire différer les rayons de début et de fin d’arc au point de déclencher une alarme.

## Module 3 — Où trouver le bon post

- **Fusion** : bibliothèque officielle de posts d’Autodesk, consultable en ligne et depuis le dialogue *Post Process* ; les posts sont des fichiers `.cps` (JavaScript). Voir [[fusion-cam]] et [[fusion-plasma-posts]].
- **Mastercam** : le post est livré avec une *machine definition* et une *control definition* ; on l’obtient d’ordinaire auprès du revendeur Mastercam (fichiers `.pst`/`.psb`). Voir [[mastercam-2d]] et [[mastercam-posts-lathe]].
- **SheetCam** : posts en Lua dans la bibliothèque du logiciel ; les fabricants de tables fournissent souvent le leur (voir [[sheetcam]]).
- **Fabricant de la machine** : toujours la première source. Langmuir, par exemple, publie ses posts Fusion et SheetCam pour FireControl et précise qu’un programme généré sans eux n’active pas le THC (voir [[thc-hunting]]).

## Module 4 — Valider un post neuf, pas à pas

1. **Programme de test court** : un carré, un cercle, un trou, deux outils si la machine a un changeur.
2. **Lire le code** : en-tête, unités (`G20/G21`), mode `G90`, format des arcs (module 2), appel du bon décalage, codes broche ou torche.
3. **Simuler** dans un visualiseur (CAMotics, NC Viewer, ou l’aperçu de la commande).
4. **Essai à blanc** : outil relevé bien au-dessus de la pièce (décalage Z temporairement remonté) ou, en plasma, mode *dry run* sans arc.
5. **Réduction d’avance et main sur l’arrêt d’urgence** pour la première vraie coupe.
6. **Archiver** le post validé avec sa date et la version du FAO.

## Module 5 — Modifications sûres… et moins sûres

| Généralement sûr | À confier au fournisseur ou au revendeur |
|---|---|
| Texte d’en-tête et commentaires | Logique de changement d’outil |
| Nombre de décimales | Gestion des axes rotatifs |
| Ligne d’initialisation | Cycles fixes, macros, palpage |
| Propriétés exposées par le post (Fusion) | Codes THC / IHS plasma |

> [!TIP] Dans Fusion, beaucoup de réglages sont des **propriétés** du post modifiables dans le dialogue de post-traitement : changez-les là avant de toucher au fichier `.cps`.

## Module 6 — Fusion pour usage personnel : ce n’est pas le post

Autodesk documente que Fusion pour usage personnel retire les **rapides** (les mouvements de liaison passent à l’avance de coupe au maximum) et les **changements d’outil automatiques** (un post par outil).

> [!EXAMPLE] **Effet des rapides retirés** (valeurs d’illustration).
> - 2 000 mm de liaisons dans un programme, avance de coupe 500 mm/min : 2 000 ÷ 500 = **4 min**.
> - Les mêmes liaisons en rapide à 10 000 mm/min : 2 000 ÷ 10 000 = 0,2 min = **12 s**.
> Changer de post n’y changera rien : c’est une limite de la licence.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Post « générique Fanuc » sur une commande d’un autre type | Codes mal interprétés | Post de la commande exacte |
| Post plasma sans les codes THC du fabricant | La torche ne suit pas la tôle | Post du fabricant |
| Modifier un post sans garder l’original | Impossible de revenir en arrière | Copie versionnée, modification notée |
| Corriger les arcs à la main dans chaque programme | Erreur répétée à chaque post | Corriger le post |
| FAO mis à jour sans revalider le post | Incompatibilité | Programme de test après chaque mise à jour |

## Liste de vérification

- [ ] Post de la commande exacte, pas un « Fanuc générique » sur une autre commande
- [ ] Programme de test court : carré, cercle, trou, et un changement d’outil si la machine en a un
- [ ] En-tête relu : unités, G90, format des arcs, bon décalage, codes broche ou torche
- [ ] Simulation, puis essai à blanc (Z remonté, ou dry run sans arc en plasma)
- [ ] Première vraie coupe à avance réduite, main sur l’arrêt d’urgence
- [ ] Post validé archivé avec sa date et la version du FAO

## FAQ

### Mon programme vient de Fusion pour usage personnel et les rapides sont lents. Le post est-il en cause ?
Non : c’est une limite de la licence personnelle (module 6). Voir [[fusion-cam]].

### Puis-je écrire mon propre post ?
Oui pour Fusion (JavaScript documenté) et SheetCam (Lua documenté). Commencez à partir d’un post proche de votre commande, jamais d’une page blanche.

## À valider en atelier (Michaël)

- Les posts SheetCam et Fusion réellement utilisés sur vos tables.
- Un programme de test type à recommander.
- Les codes THC/IHS FireControl cités restent à confirmer sur une table réelle.

## Sources

- [Autodesk — Fusion post library](https://cam.autodesk.com/hsmposts), consulté le 28 novembre 2026.
- [Autodesk — Changes to Fusion for personal use (rapides, changements d’outil)](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Fusion-360-Free-License-Changes.html), consulté le 28 novembre 2026.
- [Langmuir Systems — THC guide (posts FireControl requis)](https://www.langmuirsystems.com/pages/thc-guide), consulté le 28 novembre 2026.
- [SheetCam LLC — Support Manuals](https://sheetcamshop.myshopify.com/pages/support), consulté le 28 novembre 2026.
- [Autodesk — Post Processor Training Guide (PDF)](https://cam.autodesk.com/posts/posts/guides/Post%20Processor%20Training%20Guide.pdf) : posts `.cps` en JavaScript, propriétés. Consulté le 28 novembre 2026.
- [Mastercam Canada — Post delivery](https://www.mastercam.ca/resource/post-delivery/) : définitions de machine et de contrôle, fichiers `.pst`/`.psb` livrés par le revendeur. Consulté le 28 novembre 2026.
- [MLC CAD Systems — Requesting post processor modifications](https://www.mlc-cad.com/mastercam-help-center/requesting-post-processor-modifications/) : modifications de post par le revendeur Mastercam. Consulté le 28 novembre 2026.
- [Forum SheetCam — Postprocessor documentation](https://forum.sheetcam.com/t/postprocessor-documentation/8521) : posts en Lua, documentation intégrée. Consulté le 28 novembre 2026.

=== en
CAM computes toolpaths in a neutral format. The **post-processor** (or “post”) translates them into the exact dialect of **your** control: header, units, arc format, tool changes, torch or spindle codes, end of program. A good toolpath with a bad post makes a bad program. This guide explains what the post decides, where to find the right one, how to read an arc to diagnose a post, and how to validate and modify a post safely.

## Module 1 — What the post decides

| Item | Example difference between controls |
|---|---|
| Arcs | Incremental or absolute `I J`, `R`, or arcs broken into segments |
| Tool change | `T1 M6`, `M6 T1`, or manual pause |
| Compensation | Output `G41/G42` or an already-offset path |
| Plasma | Torch, initial height sensing (IHS) and torch height control (THC) codes: `M3/M5`, `M62/M63`, `H0/H1`… |
| Format | Decimal places, line numbers, `%`, comments `( )` or `;` |
| Safety | Safe-start line, `G28`/`G53` returns |

## Module 2 — Reading an arc to diagnose a post

> [!EXAMPLE] **Quarter circle, radius 10 mm, centre at (0, 0), from (10, 0) to (0, 10), counter-clockwise.**
> - **Incremental** centre (relative to the start point): `G03 X0 Y10 I-10 J0`
> - **Absolute** centre: `G03 X0 Y10 I0 J0`
> - By **radius**: `G03 X0 Y10 R10`
> If the post outputs `I0 J0` (absolute) and the control reads incremental, it puts the centre on the start point: zero radius, arc alarm or wrong path. The fix belongs **in the post** (or a control setting), not hand-edited into the program.

> [!NOTE] Decimal places matter too: in inches, 3 decimals give 0.001 in (0.0254 mm) resolution; in metric, 3 decimals give 0.001 mm. Too few decimals can make start and end arc radii differ enough to trigger an alarm.

## Module 3 — Where to find the right post

- **Fusion**: Autodesk’s official post library, online and from the *Post Process* dialog; posts are `.cps` files (JavaScript). See [[fusion-cam]] and [[fusion-plasma-posts]].
- **Mastercam**: the post ships with a *machine definition* and a *control definition*; you usually get it from your Mastercam reseller (`.pst`/`.psb` files). See [[mastercam-2d]] and [[mastercam-posts-lathe]].
- **SheetCam**: Lua posts in the software’s library; table builders often supply their own (see [[sheetcam]]).
- **Machine builder**: always the first source. Langmuir, for example, publishes its Fusion and SheetCam posts for FireControl and states that a program generated without them won’t activate THC (see [[thc-hunting]]).

## Module 4 — Validating a new post, step by step

1. **Short test program**: a square, a circle, a hole, two tools if the machine has a changer.
2. **Read the code**: header, units (`G20/G21`), `G90` mode, arc format (Module 2), the right offset called, spindle or torch codes.
3. **Simulate** in a viewer (CAMotics, NC Viewer, or the control’s preview).
4. **Dry run**: tool raised well above the part (Z offset temporarily raised) or, for plasma, *dry run* mode with no arc.
5. **Feed override down and hand on the E-stop** for the first real cut.
6. **Archive** the validated post with its date and the CAM version.

## Module 5 — Safe changes… and less safe ones

| Usually safe | Leave to the supplier or reseller |
|---|---|
| Header text and comments | Tool-change logic |
| Decimal places | Rotary-axis handling |
| Safe-start line | Canned cycles, macros, probing |
| Properties exposed by the post (Fusion) | Plasma THC / IHS codes |

> [!TIP] In Fusion, many settings are post **properties** you can change in the post-process dialog: change them there before touching the `.cps` file.

## Module 6 — Fusion for personal use: it’s not the post

Autodesk documents that Fusion for personal use removes **rapids** (linking moves run at most at cutting feed) and **automatic tool changes** (one post per tool).

> [!EXAMPLE] **Effect of removed rapids** (illustrative values).
> - 2,000 mm of linking moves in a program, cutting feed 500 mm/min: 2,000 ÷ 500 = **4 min**.
> - The same moves at a 10,000 mm/min rapid: 2,000 ÷ 10,000 = 0.2 min = **12 s**.
> Changing posts won’t help: it’s a licence limit.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| “Generic Fanuc” post on a different kind of control | Codes misread | Post for the exact control |
| Plasma post without the builder’s THC codes | Torch doesn’t follow the plate | Builder’s post |
| Editing a post without keeping the original | No way back | Versioned copy, change noted |
| Hand-fixing arcs in every program | Same error at every post | Fix the post |
| CAM updated without revalidating the post | Incompatibility | Test program after every update |

## Checklist

- [ ] Post for the exact control, not a “generic Fanuc” on a different control
- [ ] Short test program: square, circle, hole, and a tool change if the machine has one
- [ ] Header reread: units, G90, arc format, correct offset, spindle or torch codes
- [ ] Simulation, then a dry run (Z raised, or plasma dry run with no arc)
- [ ] First real cut at reduced feed, hand on the e-stop
- [ ] Validated post archived with its date and the CAM version

## FAQ

### My program comes from Fusion for personal use and rapids are slow. Is it the post?
No: it’s a personal-licence limit (Module 6). See [[fusion-cam]].

### Can I write my own post?
Yes for Fusion (documented JavaScript) and SheetCam (documented Lua). Start from a post close to your control, never from a blank page.

## For Michaël to review

- The SheetCam and Fusion posts actually used on your tables.
- A standard test program to recommend.
- The FireControl THC/IHS codes cited still need confirming on a real table.

## Sources

- [Autodesk — Fusion post library](https://cam.autodesk.com/hsmposts), consulted November 28, 2026.
- [Autodesk — Changes to Fusion for personal use (rapids, tool changes)](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Fusion-360-Free-License-Changes.html), consulted November 28, 2026.
- [Langmuir Systems — THC guide (FireControl posts required)](https://www.langmuirsystems.com/pages/thc-guide), consulted November 28, 2026.
- [SheetCam LLC — Support Manuals](https://sheetcamshop.myshopify.com/pages/support), consulted November 28, 2026.
- [Autodesk — Post Processor Training Guide (PDF)](https://cam.autodesk.com/posts/posts/guides/Post%20Processor%20Training%20Guide.pdf): `.cps` posts in JavaScript, properties. Consulted November 28, 2026.
- [Mastercam Canada — Post delivery](https://www.mastercam.ca/resource/post-delivery/): machine and control definitions, `.pst`/`.psb` files delivered by the reseller. Consulted November 28, 2026.
- [MLC CAD Systems — Requesting post processor modifications](https://www.mlc-cad.com/mastercam-help-center/requesting-post-processor-modifications/): post changes by the Mastercam reseller. Consulted November 28, 2026.
- [SheetCam forum — Postprocessor documentation](https://forum.sheetcam.com/t/postprocessor-documentation/8521): Lua posts, built-in documentation. Consulted November 28, 2026.
