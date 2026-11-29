---
id: mastercam-posts-lathe
hub: software
group: cam
order: 31
mono: Mc
nav: Mastercam post et tour | Mastercam posts and lathe
kicker: Logiciel · FAO | Software · CAM
level: avance
schema: Article
tags: mastercam, post processor, machine definition, control definition, pst, lathe, turning, groove, thread, nci
related: mastercam-2d, post-processors, cnc-lathe, gcode
fr_slug: mastercam-post-tour
en_slug: mastercam-posts-and-lathe
fr_title: Mastercam : définition machine, post-processeur et premiers pas en tournage
en_title: Mastercam: machine definition, post processor and first steps in turning
fr_desc: Comment Mastercam relie définition machine, définition de commande et post-processeur, quoi demander à votre revendeur, et la démarche de base en tournage : brut, mandrin, ébauche, finition, gorge, filetage.
en_desc: How Mastercam links machine definition, control definition and post processor, what to ask your reseller, and the basic turning workflow: stock, chuck, roughing, finishing, grooving, threading.
reviewed: 2026-11-28
---
=== fr
Dans Mastercam, le G-code ne sort pas directement du parcours d’outil. Il passe par une chaîne : **définition machine**, **définition de commande**, **post-processeur**. Quand un premier programme de tour sort avec des diamètres doublés, une broche qui s’emballe ou un rayon de bec compensé deux fois, la cause est presque toujours dans cette chaîne ou dans un réglage de l’opération. Ce guide explique la chaîne, ce qu’il faut exiger du revendeur, puis la démarche de tournage dans Mastercam Lathe (version 2027 au moment d’écrire) avec les points qui font tomber les cotes.

## Module 1 — La chaîne de post-traitement

| Élément | Rôle | Qui le fournit |
|---|---|---|
| **Définition machine** (.mcam-lmd pour un tour) | Axes, courses, composants : tourelle, broche, contre-broche, contre-pointe | Revendeur, à partir de la machine réelle |
| **Définition de commande** (.mcam-control) | Comportement de la commande : arcs, compensation, cycles, formats numériques | Revendeur |
| **Post-processeur** (.pst) | Traduit le fichier intermédiaire en G-code pour votre commande | Revendeur |

Chaque parcours produit des données intermédiaires neutres (**NCI**) ; le post les transforme en programme. Changer de machine dans un fichier, c’est changer la définition machine du groupe de machine, et donc le post.

> [!WARN] Les posts Mastercam sont fournis et maintenus par le **revendeur**. Un post « générique Fanuc » sur un tour réel peut sortir un format de cycle ou de limite de régime qui ne correspond pas à votre commande. Demandez un post fait pour votre modèle et votre commande, et validez-le sur une pièce simple. Voir [[post-processors]].

## Module 2 — Quoi demander au revendeur

- [ ] Modèle de machine, commande et options exactes (axe C, axe Y, outils motorisés, contre-broche, ravitailleur de barres)
- [ ] Format d’entête attendu : numéro de programme, commentaires, liste d’outils
- [ ] Cycles fixes pris en charge (`G71`, `G70`, `G72`, `G74`, `G75`, `G76` selon la commande) et sortie souhaitée : cycle ou parcours développé
- [ ] Vitesse de coupe constante (`G96`) et limite de régime (`G50 S…` en système A Fanuc et sur Haas, `G92 S…` en systèmes B et C)
- [ ] Programmation en **diamètre** ou en rayon pour X
- [ ] Sortie de la compensation de rayon de bec (`G41`/`G42`)
- [ ] Un programme de test fourni avec le post, et le nom de la personne qui le corrige au besoin

> [!TIP] Gardez la version d’origine du post dans un dossier en lecture seule, et numérotez chaque modification (« post-haas-st20_v3 »). Quand un programme sort mal, vous saurez quel post l’a produit.

## Module 3 — Démarche de tournage

1. Créer un groupe de machine **Lathe** avec la bonne définition machine.
2. **Propriétés du brut** : diamètre, longueur, position de la face ; **mandrin** et mors ; contre-pointe si besoin. Sans eux, la simulation ne voit pas ce que la tourelle peut frapper.
3. **Géométrie** : demi-profil dans le plan de tournage (Z le long de l’axe, X au diamètre).
4. **Opérations**, dans l’ordre habituel :

| Opération | Rôle | Point clé |
|---|---|---|
| Dressage (Face) | Fixe le Z0 de la pièce finie | Surépaisseur de face connue |
| Ébauche (Rough, Dynamic Rough) | Enlève la matière | Surépaisseurs X et Z pour la finition |
| Finition (Finish) | Profil final | Compensation de bec |
| Gorge (Groove) | Gorges, dégagements | Largeur de plaquette, dégagement en sortie |
| Filetage (Thread) | Filets | Pas, nombre de passes, entrée et sortie |
| Perçage, alésage | Trous axiaux | Débourrage |
| Tronçonnage (Cutoff) | Sépare la pièce | Réduction de vitesse près du centre, récupérateur |

5. **Simuler** (Verify et Simulation), puis **post-traiter** et relire le programme.

Mastercam Lathe propose aussi le tournage **Dynamic Motion**, **PrimeTurning** (pour les outils CoroTurn Prime de Sandvik Coromant), la finition **Accelerated Finishing** et le fraisage en axe C et Y avec outils motorisés quand Mastercam Mill est présent.

## Module 4 — Vitesse de coupe constante et limite de régime

Avec `G96`, la commande garde la vitesse de coupe constante : le régime monte quand le diamètre baisse.

> [!FORMULA] tr/min = (1 000 × Vc) ÷ (π × D), avec Vc en m/min et D en mm

> [!EXAMPLE] **Vc = 200 m/min.**
> - Ø 100 mm : **637 tr/min**. Ø 50 : 1 273. Ø 10 : 6 366.
> - Ø 2 mm (on approche du centre au dressage ou au tronçonnage) : **31 831 tr/min**, bien au-delà de ce que le mandrin et la pièce supportent.
> - D’où la limite : `G50 S3000` (sur beaucoup de commandes de type Fanuc) plafonne la broche à 3 000 tr/min, quel que soit le diamètre.
> La valeur de limite dépend du mandrin, des mors, de la pièce et du serrage : c’est une décision d’atelier, pas une valeur par défaut du post.

> [!WARN] Vérifiez dans le programme posté que la limite de régime sort **avant** le `G96` et avec la bonne valeur. Un post qui l’oublie, ou qui sort `G92 S…` sur une commande où `G92` veut dire autre chose (cycle de filetage sur Haas et en système A Fanuc, où la limite est `G50 S…`), est dangereux.

## Module 5 — Rayon de bec et diamètre

**Rayon de bec.** Une plaquette a un rayon à la pointe (0,4 ou 0,8 mm sont courants). Sans compensation, les cônes et les rayons sortent faux. Mastercam propose plusieurs types de compensation dans l’opération :

| Type | Ce qui sort | Quand |
|---|---|---|
| Ordinateur | Parcours déjà décalé, sans `G41`/`G42` | Simple, mais l’opérateur ne peut corriger que l’usure |
| Commande | Profil programmé + `G41`/`G42` | La commande compense avec le rayon et l’orientation de la plaquette entrés dans la table |
| Usure | Parcours décalé **et** `G41`/`G42` | Le correcteur de la commande ne porte que l’usure |
| Désactivée | Profil brut | Faces et diamètres droits seulement |

> [!KEY] Une seule compensation à la fois. Si Mastercam décale déjà le parcours (« Ordinateur ») et que l’opérateur entre aussi le rayon complet dans la commande avec `G41`/`G42` actif, le rayon est compensé deux fois.

**Diamètre ou rayon.** Sur un tour, X est presque toujours programmé en **diamètre** : `X50.` veut dire Ø 50. Si la définition de commande et la machine ne sont pas d’accord, toutes les cotes radiales sortent doublées ou divisées par deux.

Voir [[cnc-lathe]] pour les bases du tour.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Post générique sur machine réelle | Formats et cycles faux | Post du revendeur pour le modèle et la commande |
| X en rayon d’un côté, en diamètre de l’autre | Cotes doublées ou divisées par deux | Aligner définition de commande et machine |
| Pas de limite de régime avec `G96` | Broche qui s’emballe près du centre | `G50 S…` avant `G96`, valeur d’atelier |
| Compensation de bec en double | Profil décalé du rayon | Un seul type de compensation |
| Mandrin et mors absents de la simulation | Collision non vue | Définir mandrin, mors, contre-pointe |
| Post modifié sans essai à vide | Erreur au premier copeau | Version d’origine gardée, essai à vide |

## Liste de vérification avant la première pièce

- [ ] Définition machine et post du revendeur pour ce tour
- [ ] Brut, mandrin, mors et contre-pointe définis
- [ ] X en diamètre confirmé
- [ ] Limite de régime avant `G96`, valeur décidée par l’atelier
- [ ] Un seul type de compensation de bec
- [ ] Simulation complète, programme relu
- [ ] Essai à vide ou première pièce en bloc par bloc

## FAQ

### Puis-je modifier un post moi-même ?
Techniquement oui (langage MP des fichiers .pst), mais un post modifié sans contrôle peut produire un programme dangereux. Gardez l’original, versionnez vos changements, faites valider par le revendeur si possible, et testez à vide.

### Cycle `G71` ou parcours développé ?
Le cycle donne un programme court, que l’opérateur peut ajuster à la machine. Le parcours développé donne un contrôle total à la FAO (Dynamic Motion, par exemple). Beaucoup d’ateliers utilisent les cycles pour les pièces simples et le développé pour les pièces difficiles.

### Qui possède Mastercam ?
CNC Software, l’éditeur de Mastercam, a été acquis par Sandvik en 2021.

## À valider en atelier (Michaël)

- Le post et la commande de vos tours, avec un exemple de programme validé.
- La limite de régime utilisée par défaut selon le mandrin.

## Sources

- [Mastercam — Post Processors](https://www.mastercam.com/solutions/post-processors/), consulté le 28 novembre 2026.
- [Mastercam — Lathe (Dynamic Motion, PrimeTurning, axe C et Y)](https://www.mastercam.com/solutions/products/lathe-programming-software/), consulté le 28 novembre 2026.
- [Mastercam — Dynamic Motion](https://www.mastercam.com/solutions/products/dynamic-motion/), consulté le 28 novembre 2026.
- [Sandvik — Rapport annuel 2021, regroupements d’entreprises (CNC Software Inc.)](https://www.annualreport.sandvik/en/2021/financial-information/group-notes/g31-business-combinations.html), consulté le 28 novembre 2026.
- [Sandvik — Finalisation de l’acquisition de CNC Software (Mastercam), 2021](https://www.home.sandvik/en/news-and-media/news/2021/09/sandvik-completes-the-acquisition-of-leading-cam-software-company-cnc-software-inc.-creators-of-mastercam). Consulté le 28 novembre 2026.
- [Business News Today — Sandvik completes acquisition of Mastercam developer CNC Software](https://business-news-today.com/sandvik-wraps-up-acquisition-of-mastercam-developer-cnc-software/) : presse, octobre 2021. Consulté le 28 novembre 2026.
- [Haas — Lathe Operator’s Manual : G-codes](https://www.haascnc.com/service/online-operator-s-manuals/lathe-operator-s-manual/lathe---g-codes.html) : G50 limite de régime, G92 cycle de filetage. Consulté le 28 novembre 2026.
- [Zappettini Consulting — Fanuc Turning Programming](https://zappettiniconsulting.com/wiki/fanuc-turning-programming) : G50 S en système A, G92 S en systèmes B/C, avant G96. Consulté le 28 novembre 2026.

=== en
In Mastercam, G-code does not come straight out of the toolpath. It goes through a chain: **machine definition**, **control definition**, **post processor**. When a first lathe program comes out with doubled diameters, a spindle that runs away or a nose radius compensated twice, the cause is almost always in that chain or in an operation setting. This guide explains the chain, what to demand from the reseller, then the turning workflow in Mastercam Lathe (2027 at the time of writing) with the points that make dimensions come out right.

## Module 1 — The post-processing chain

| Item | Job | Who supplies it |
|---|---|---|
| **Machine definition** (.mcam-lmd for a lathe) | Axes, travels, components: turret, spindle, sub-spindle, tailstock | Reseller, from the real machine |
| **Control definition** (.mcam-control) | Control behaviour: arcs, compensation, cycles, number formats | Reseller |
| **Post processor** (.pst) | Translates the intermediate file into G-code for your control | Reseller |

Each toolpath produces neutral intermediate data (**NCI**); the post turns it into a program. Changing machines in a file means changing the machine group’s machine definition, and therefore the post.

> [!WARN] Mastercam posts are supplied and maintained by the **reseller**. A “generic Fanuc” post on a real lathe can output a cycle or speed-limit format that does not match your control. Ask for a post built for your model and control, and prove it on a simple part. See [[post-processors]].

## Module 2 — What to ask the reseller

- [ ] Exact machine model, control and options (C axis, Y axis, live tools, sub-spindle, bar feeder)
- [ ] Expected header format: program number, comments, tool list
- [ ] Supported canned cycles (`G71`, `G70`, `G72`, `G74`, `G75`, `G76` depending on the control) and preferred output: cycle or long-hand
- [ ] Constant surface speed (`G96`) and speed limit (`G50 S…` in Fanuc system A and on Haas, `G92 S…` in systems B and C)
- [ ] **Diameter** or radius programming for X
- [ ] Nose radius compensation output (`G41`/`G42`)
- [ ] A test program supplied with the post, and the name of the person who fixes it when needed

> [!TIP] Keep the original post in a read-only folder and number every change (“post-haas-st20_v3”). When a program comes out wrong, you will know which post produced it.

## Module 3 — Turning workflow

1. Create a **Lathe** machine group with the right machine definition.
2. **Stock properties**: diameter, length, face position; **chuck** and jaws; tailstock if needed. Without them, simulation cannot see what the turret might hit.
3. **Geometry**: half profile in the turning plane (Z along the axis, X as diameter).
4. **Operations**, in the usual order:

| Operation | Job | Key point |
|---|---|---|
| Face | Sets Z0 of the finished part | Known face stock |
| Rough (Rough, Dynamic Rough) | Removes material | X and Z stock for finishing |
| Finish | Final profile | Nose compensation |
| Groove | Grooves, reliefs | Insert width, clearance on exit |
| Thread | Threads | Pitch, number of passes, lead-in and lead-out |
| Drill, bore | Axial holes | Peck |
| Cutoff | Parts off | Speed reduction near centre, part catcher |

5. **Simulate** (Verify and Simulation), then **post** and read the program.

Mastercam Lathe also offers **Dynamic Motion** turning, **PrimeTurning** (for Sandvik Coromant CoroTurn Prime tools), **Accelerated Finishing**, and C- and Y-axis live-tool milling when Mastercam Mill is present.

## Module 4 — Constant surface speed and the speed limit

With `G96`, the control holds surface speed constant: RPM rises as diameter drops.

> [!FORMULA] RPM = (1,000 × Vc) ÷ (π × D), with Vc in m/min and D in mm

> [!EXAMPLE] **Vc = 200 m/min.**
> - Ø 100 mm: **637 RPM**. Ø 50: 1,273. Ø 10: 6,366.
> - Ø 2 mm (approaching centre when facing or parting): **31,831 RPM**, far beyond what the chuck and part can take.
> - Hence the limit: `G50 S3000` (on many Fanuc-type controls) caps the spindle at 3,000 RPM whatever the diameter.
> The limit value depends on chuck, jaws, part and gripping: it is a shop decision, not a post default.

> [!WARN] Check in the posted program that the speed limit comes **before** `G96` and with the right value. A post that leaves it out, or outputs `G92 S…` on a control where `G92` means something else (a threading cycle on Haas and in Fanuc system A, where the limit is `G50 S…`), is dangerous.

## Module 5 — Nose radius and diameter

**Nose radius.** An insert has a tip radius (0.4 or 0.8 mm are common). Without compensation, tapers and radii come out wrong. Mastercam offers several compensation types in the operation:

| Type | What comes out | When |
|---|---|---|
| Computer | Path already offset, no `G41`/`G42` | Simple, but the operator can only adjust wear |
| Control | Programmed profile + `G41`/`G42` | The control compensates with the radius and tip orientation in its table |
| Wear | Offset path **and** `G41`/`G42` | The control offset only holds wear |
| Off | Raw profile | Straight faces and diameters only |

> [!KEY] One compensation at a time. If Mastercam already offsets the path (“Computer”) and the operator also enters the full radius in the control with `G41`/`G42` active, the radius is compensated twice.

**Diameter or radius.** On a lathe, X is almost always programmed as **diameter**: `X50.` means Ø 50. If the control definition and the machine disagree, every radial dimension comes out doubled or halved.

See [[cnc-lathe]] for lathe basics.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Generic post on a real machine | Wrong formats and cycles | Reseller post for the model and control |
| X as radius on one side, diameter on the other | Dimensions doubled or halved | Align control definition and machine |
| No speed limit with `G96` | Spindle runs away near centre | `G50 S…` before `G96`, shop value |
| Nose compensation doubled | Profile offset by the radius | One compensation type |
| Chuck and jaws missing in simulation | Collision not seen | Define chuck, jaws, tailstock |
| Post edited without a dry run | Error on the first chip | Keep the original, dry run |

## Checklist before the first part

- [ ] Reseller machine definition and post for this lathe
- [ ] Stock, chuck, jaws and tailstock defined
- [ ] X as diameter confirmed
- [ ] Speed limit before `G96`, value set by the shop
- [ ] One nose compensation type
- [ ] Full simulation, program read
- [ ] Dry run or first part in single block

## FAQ

### Can I edit a post myself?
Technically yes (MP language in the .pst files), but an unchecked post edit can produce a dangerous program. Keep the original, version your changes, have the reseller validate if possible, and dry run.

### `G71` cycle or long-hand toolpath?
The cycle gives a short program the operator can adjust at the machine. Long-hand gives the CAM full control (Dynamic Motion, for example). Many shops use cycles for simple parts and long-hand for difficult ones.

### Who owns Mastercam?
CNC Software, the Mastercam publisher, was acquired by Sandvik in 2021.

## For Michaël to review

- The post and control on your lathes, with a proven sample program.
- The default speed limit you use by chuck.

## Sources

- [Mastercam — Post Processors](https://www.mastercam.com/solutions/post-processors/), consulted November 28, 2026.
- [Mastercam — Lathe (Dynamic Motion, PrimeTurning, C and Y axis)](https://www.mastercam.com/solutions/products/lathe-programming-software/), consulted November 28, 2026.
- [Mastercam — Dynamic Motion](https://www.mastercam.com/solutions/products/dynamic-motion/), consulted November 28, 2026.
- [Sandvik — 2021 Annual Report, business combinations (CNC Software Inc.)](https://www.annualreport.sandvik/en/2021/financial-information/group-notes/g31-business-combinations.html), consulted November 28, 2026.
- [Sandvik — Acquisition of CNC Software (Mastercam) completed, 2021](https://www.home.sandvik/en/news-and-media/news/2021/09/sandvik-completes-the-acquisition-of-leading-cam-software-company-cnc-software-inc.-creators-of-mastercam). Consulted November 28, 2026.
- [Business News Today — Sandvik completes acquisition of Mastercam developer CNC Software](https://business-news-today.com/sandvik-wraps-up-acquisition-of-mastercam-developer-cnc-software/): press, October 2021. Consulted November 28, 2026.
- [Haas — Lathe Operator’s Manual: G-codes](https://www.haascnc.com/service/online-operator-s-manuals/lathe-operator-s-manual/lathe---g-codes.html): G50 spindle speed limit, G92 threading cycle. Consulted November 28, 2026.
- [Zappettini Consulting — Fanuc Turning Programming](https://zappettiniconsulting.com/wiki/fanuc-turning-programming): G50 S in system A, G92 S in systems B/C, before G96. Consulted November 28, 2026.
