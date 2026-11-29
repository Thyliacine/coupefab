---
id: five-axis
hub: process
order: 48
nav: Usinage 5 axes | 5-axis machining
kicker: Procédé · fraisage avancé | Process · advanced milling
level: avance
schema: Article
tags: 5-axis, five axis, 3+2, positional, simultaneous, trunnion, table-table, head-head, head-table, rtcp, tcpc, g43.4, tilted work plane, g68.2, cycle 800, collision, fixturing
related: cnc-mill, esprit, work-offsets, fixturing
fr_slug: usinage-5-axes
en_slug: five-axis-machining
fr_title: Usinage 5 axes : 3+2 ou continu, cinématiques, RTCP et plans inclinés
en_title: 5-axis machining: 3+2 or simultaneous, kinematics, RTCP and tilted planes
fr_desc: La différence entre 5 axes positionnel (3+2) et continu, les cinématiques table-table, tête-tête et tête-table, le RTCP (G43.4) et les plans inclinés (G68.2, CYCLE800), et ce qu’il faut pour réussir : FAO, post, simulation, montage.
en_desc: The difference between positional (3+2) and simultaneous 5-axis, table-table, head-head and head-table kinematics, RTCP (G43.4) and tilted planes (G68.2, CYCLE800), and what it takes to succeed: CAM, post, simulation, fixturing.
reviewed: 2026-11-28
---
=== fr
Une machine 5 axes ajoute deux axes **rotatifs** aux trois axes linéaires. Mais « faire du 5 axes » recouvre deux pratiques très différentes : le **positionnel (3+2)**, qui couvre la grande majorité des pièces, et le **continu** (5 axes simultanés), indispensable pour les surfaces gauches. Ce guide distingue les deux, décrit les cinématiques, montre par le calcul pourquoi le RTCP et les outils courts comptent, donne le vocabulaire de chaque commande et la démarche avant la première pièce.

## Module 1 — 3+2 ou continu ?

| Critère | 3+2 (positionnel) | 5 axes continu |
|---|---|---|
| Principe | Les axes rotatifs s’orientent puis se **bloquent** ; on usine en X/Y/Z dans un plan incliné | Les cinq axes bougent **ensemble** pendant la coupe |
| Problème résolu | Coordonnées : où est le repère de la face inclinée ? | Mouvement : garder la pointe d’outil sur la trajectoire pendant que l’axe bascule |
| Pièces | Faces et trous inclinés, plusieurs faces en une prise | Aubes, turbines, moules, surfaces sculptées, usinage en roulant (*swarf*) |
| Avantages | Rigidité, outils courts, programmation plus simple | Accès complet, outils courts même en cavité profonde, meilleur fini |
| Exigences | FAO 3+2, plan incliné à la commande | FAO multi-axes, simulation machine, post certifié |

## Module 2 — Les cinématiques

| Type | Ce qui bouge | Pour |
|---|---|---|
| Table-table (berceau / *trunnion*) | La pièce bascule et tourne | Pièces petites et moyennes, très répandu en petit atelier |
| Tête-tête | L’outil bascule et tourne, la pièce reste fixe | Grandes pièces lourdes, portiques |
| Tête-table | Un axe dans la tête, un dans la table | Horizontales 5 axes, tours-fraiseurs |

Chaque axe rotatif a un **centre de rotation** ; tout ce qui y est attaché pivote autour. Sur une tête, la pointe d’outil orbite autour du pivot de la tête ; sur un berceau, c’est la pièce qui orbite autour des axes de la table. C’est pourquoi un même programme posté pour une cinématique est faux sur une autre.

## Module 3 — Pourquoi le RTCP et les outils courts

> [!EXAMPLE] **Sans compensation, la pointe se déplace** (calcul de principe, tête-tête).
> - Distance pivot–pointe d’outil : 300 mm.
> - Rotation de 1° (0,01745 rad) : la pointe se déplace d’environ 300 × 0,01745 ≈ **5,2 mm**.
> - Le **RTCP / TCPC** calcule ces mouvements linéaires compensateurs à partir de la longueur d’outil et de la géométrie de la machine : le programme reste valable si l’outil change de longueur.

> [!EXAMPLE] **Outil court grâce au 3+2** (calcul de principe).
> - La flèche d’un outil en porte-à-faux croît avec le cube de sa sortie.
> - Incliner la pièce pour passer d’une sortie de 100 mm à 50 mm : (100 ÷ 50)³ = **8 fois moins** de flèche.

## Module 4 — Le vocabulaire de chaque commande

D’après le tableau de Zappettini Consulting :

| Commande | Plan incliné (3+2) | RTCP (continu) | Annulation |
|---|---|---|---|
| Fanuc | `G68.2` + `G53.1` | `G43.4` / `G43.5` | `G69` / `G49` |
| Haas (NGC) | `G268` ; `G254` (DWO) | `G234` (TCPC) | `G269` / `G255` / `G49` |
| Siemens SINUMERIK | `CYCLE800` | `TRAORI` | `CYCLE800` à zéro / `TRAFOOF` |
| Heidenhain | `PLANE SPATIAL` (cycle 19 ancien) | `M128` / `FUNCTION TCPM` | `PLANE RESET` / `M129` |

Ces fonctions sont souvent des **options** : vérifiez qu’elles sont actives sur votre machine (voir [[fanuc]], [[haas]] et [[siemens-sinumerik]]). Les deux reposent sur le même modèle cinématique calibré : c’est la calibration, plus que les codes, qui fait la précision en 5 axes.

## Module 5 — Ce qu’il faut pour réussir

1. **FAO** multi-axes avec la machine définie (voir [[esprit]], [[mastercam-2d]] et les autres modules 5 axes).
2. **Post** certifié pour la cinématique exacte (voir [[post-processors]]).
3. **Simulation machine** complète : collisions tête/table/montage, limites d’axes.
4. **Montage** dégagé : étaux 5 axes, queues d’aronde, montages surélevés (voir [[fixturing]]).
5. **Calibration** des centres de rotation (cycles de palpage du fabricant, voir [[probing]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Simuler sans le montage ni le porte-outil | Collision réelle | Modèles réels dans la simulation |
| Post « 5 axes générique » | Mouvements rotatifs inattendus, pièce rebutée | Post certifié pour la cinématique |
| Faire du continu là où le 3+2 suffit | Programmation plus longue, rigidité moindre | 3+2 d’abord |
| Centres de rotation non calibrés | Erreurs de position sur les faces inclinées | Cycle de calibration périodique |
| Option RTCP absente, programme qui la suppose | Pointe d’outil hors trajectoire | Vérifier les options avant de poster |

## Liste de vérification avant la première pièce

- [ ] Options RTCP / plan incliné actives
- [ ] Centres de rotation calibrés
- [ ] Simulation sans collision, avec le vrai montage et le vrai porte-outil
- [ ] Courses des axes rotatifs vérifiées
- [ ] Premier passage à vitesse réduite et au-dessus de la pièce
- [ ] Origines (G54…) cohérentes avec la FAO (voir [[work-offsets]])

## FAQ

### Un 4e axe suffit-il ?
Pour les pièces cylindriques ou à faces autour d’un axe, souvent oui ; le 5 axes devient utile pour les faces composées et les surfaces gauches.

### Faut-il commencer par le continu ?
Non : la plupart des ateliers rentabilisent d’abord le 3+2 (moins de prises, moins de montages).

## À valider en atelier (Michaël)

- Les machines 5 axes de votre réseau et la part de 3+2 contre continu.

## Sources

- [Zappettini Consulting — 4th/5th axis, tilted work planes and TCP](https://zappettiniconsulting.com/wiki/five-axis-twp-tcpm) : 3+2 contre continu, cinématiques, tableau des codes par commande. Consulté le 28 novembre 2026.
- [Okuma — 5-axis machining guide](https://www.okuma.com/guides/5-axis-machining-guide), consulté le 28 novembre 2026.
- [Siemens — SINUMERIK live: programming dynamic 5-axis machining (PDF)](https://static.dc.siemens.com/cnc4you/tips-n-tricks/SINUMERIK-live/Sinumerik-live_Programming-dynamic-5-axis-machining-directly-in-SINUMERIK-Operate.pdf), consulté le 28 novembre 2026.

=== en
A 5-axis machine adds two **rotary** axes to the three linear ones. But “doing 5-axis” covers two very different practices: **positional (3+2)**, which covers the vast majority of parts, and **continuous** (simultaneous 5-axis), essential for sculptured surfaces. This guide separates the two, describes kinematics, shows with numbers why RTCP and short tools matter, gives each control’s vocabulary and the routine before the first part.

## Module 1 — 3+2 or continuous?

| Criterion | 3+2 (positional) | Continuous 5-axis |
|---|---|---|
| Principle | Rotaries orient then **lock**; you machine in X/Y/Z on a tilted plane | All five axes move **together** during the cut |
| Problem solved | Coordinates: where is the tilted face’s frame? | Motion: keep the tool tip on path while the axis tilts |
| Parts | Angled faces and holes, several faces in one setup | Blades, impellers, molds, sculptured surfaces, swarf cutting |
| Advantages | Rigidity, short tools, simpler programming | Full access, short tools even in deep cavities, better finish |
| Requirements | 3+2 CAM, tilted plane on the control | Multi-axis CAM, machine simulation, certified post |

## Module 2 — Kinematics

| Type | What moves | For |
|---|---|---|
| Table-table (trunnion) | The part tilts and rotates | Small and medium parts, very common in small shops |
| Head-head | The tool tilts and rotates, part stays put | Large heavy parts, gantries |
| Head-table | One axis in the head, one in the table | Horizontal 5-axis, mill-turns |

Every rotary axis has a **centre of rotation**; everything attached to it swings around it. On a head, the tool tip orbits the head pivot; on a trunnion, the part orbits the table axes. That’s why a program posted for one kinematic layout is wrong on another.

## Module 3 — Why RTCP and short tools

> [!EXAMPLE] **Without compensation, the tip moves** (principle calculation, head-head).
> - Pivot-to-tool-tip distance: 300 mm.
> - 1° rotation (0.01745 rad): the tip moves about 300 × 0.01745 ≈ **5.2 mm**.
> - **RTCP / TCPC** computes those compensating linear moves from tool length and machine geometry: the program stays valid if tool length changes.

> [!EXAMPLE] **Short tool thanks to 3+2** (principle calculation).
> - Overhanging tool deflection grows with the cube of stick-out.
> - Tilting the part to go from 100 mm to 50 mm stick-out: (100 ÷ 50)³ = **8 times less** deflection.

## Module 4 — Each control’s vocabulary

From Zappettini Consulting’s table:

| Control | Tilted plane (3+2) | RTCP (continuous) | Cancel |
|---|---|---|---|
| Fanuc | `G68.2` + `G53.1` | `G43.4` / `G43.5` | `G69` / `G49` |
| Haas (NGC) | `G268`; `G254` (DWO) | `G234` (TCPC) | `G269` / `G255` / `G49` |
| Siemens SINUMERIK | `CYCLE800` | `TRAORI` | `CYCLE800` to zero / `TRAFOOF` |
| Heidenhain | `PLANE SPATIAL` (legacy cycle 19) | `M128` / `FUNCTION TCPM` | `PLANE RESET` / `M129` |

These functions are often **options**: check they’re active on your machine (see [[fanuc]], [[haas]] and [[siemens-sinumerik]]). Both rely on the same calibrated kinematic model: calibration, more than codes, is what makes 5-axis accurate.

## Module 5 — What success takes

1. **Multi-axis CAM** with the machine defined (see [[esprit]], [[mastercam-2d]] and other 5-axis modules).
2. **Post** certified for the exact kinematics (see [[post-processors]]).
3. **Full machine simulation**: head/table/fixture collisions, axis limits.
4. **Clear fixturing**: 5-axis vises, dovetails, raised fixtures (see [[fixturing]]).
5. **Calibration** of rotation centres (builder’s probing cycles, see [[probing]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Simulating without fixture or holder | Real crash | Real models in simulation |
| “Generic 5-axis” post | Unexpected rotary moves, scrapped part | Post certified for the kinematics |
| Continuous where 3+2 would do | Longer programming, less rigidity | 3+2 first |
| Rotation centres not calibrated | Position errors on tilted faces | Periodic calibration cycle |
| RTCP option missing, program assumes it | Tool tip off path | Check options before posting |

## Pre-first-part checklist

- [ ] RTCP / tilted plane options active
- [ ] Rotation centres calibrated
- [ ] Collision-free simulation with the real fixture and holder
- [ ] Rotary travel limits checked
- [ ] First run at reduced speed and above the part
- [ ] Work offsets (G54…) consistent with CAM (see [[work-offsets]])

## FAQ

### Is a 4th axis enough?
For cylindrical parts or faces around one axis, often yes; 5-axis pays off for compound faces and sculptured surfaces.

### Should you start with continuous?
No: most shops first get their return from 3+2 (fewer setups, fewer fixtures).

## For Michaël to review

- 5-axis machines in your network and the share of 3+2 versus continuous.

## Sources

- [Zappettini Consulting — 4th/5th axis, tilted work planes and TCP](https://zappettiniconsulting.com/wiki/five-axis-twp-tcpm): 3+2 versus continuous, kinematics, code table by control. Consulted November 28, 2026.
- [Okuma — 5-axis machining guide](https://www.okuma.com/guides/5-axis-machining-guide), consulted November 28, 2026.
- [Siemens — SINUMERIK live: programming dynamic 5-axis machining (PDF)](https://static.dc.siemens.com/cnc4you/tips-n-tricks/SINUMERIK-live/Sinumerik-live_Programming-dynamic-5-axis-machining-directly-in-SINUMERIK-Operate.pdf), consulted November 28, 2026.
