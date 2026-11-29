---
id: siemens-sinumerik
hub: software
group: control
order: 54
mono: Si
nav: Commande Siemens Sinumerik | Siemens Sinumerik control
kicker: Commande machine · Siemens | Machine control · Siemens
level: intermediaire
schema: HowTo
tags: siemens, sinumerik, 828d, 840d sl, one, g54, g505, g599, g500, trans, atrans, cycle800, g291, g290, iso dialect, frames, shopmill, shopturn
related: fanuc, work-offsets, five-axis, gcode
fr_slug: commande-siemens-sinumerik
en_slug: siemens-sinumerik-control
fr_title: Siemens Sinumerik (828D, 840D sl, ONE) : frames, origines G54–G599 et mode ISO
en_title: Siemens Sinumerik (828D, 840D sl, ONE): frames, G54–G599 offsets and ISO mode
fr_desc: Ce qui change sur une commande Sinumerik : origines G54–G57 et G505–G599, G500, frames programmables TRANS/ATRANS, cycles comme CYCLE800, et le passage au dialecte ISO avec G291/G290.
en_desc: What changes on a Sinumerik control: G54–G57 and G505–G599 offsets, G500, programmable frames TRANS/ATRANS, cycles such as CYCLE800, and switching to ISO dialect with G291/G290.
codes: siemens
reviewed: 2026-11-28
---
=== fr
Les commandes **Siemens Sinumerik** (828D, 840D sl et la génération ONE) équipent beaucoup de centres d’usinage européens, de tours et de machines 5 axes. Elles peuvent lire du code de type ISO (Fanuc), mais leur langage natif repose sur des **frames** et des **cycles** propres à Siemens. Ce guide explique les deux modes de programmation, les origines (différentes de Fanuc), le calcul des frames avec l’exemple du manuel Siemens, un en-tête type et ce qu’il faut vérifier.

## Module 1 — Les deux modes de programmation

| Mode | Activation | Usage |
|---|---|---|
| **Mode Siemens** (natif) | par défaut, ou `G290` | Frames, cycles Siemens (`CYCLE800`, etc.), syntaxe complète |
| **Dialecte ISO** (option) | `G291` | Programmes de type Fanuc existants |

`G290` et `G291` s’écrivent **seuls dans leur bloc**. Les cycles Siemens comme `CYCLE800` (plan incliné) ne fonctionnent qu’en mode Siemens.

> [!NOTE] Le dialecte ISO est une option installée ou non selon la machine. Vérifiez avant de choisir un post ISO.

## Module 2 — Origines pièce : différent de Fanuc

| Code | Sinumerik (mode Siemens) |
|---|---|
| `G54`–`G57` | 1re à 4e origine réglable |
| `G505`–`G599` | 5e à 99e origine réglable |
| `G500` | Désactive l’origine réglable courante (avec le frame zéro par défaut) |
| `G53` | Supprime l’origine réglable et programmable pour le bloc seulement |
| `G58`, `G59` | **840D sl** : décalages programmables axiaux (G58 absolu, G59 additif ; décalage fin configuré par MD24000). **828D** : 5e et 6e origines réglables (= `G505`/`G506`) |

> [!WARN] Le comportement de `G58`/`G59` dépend de la commande : sur une 840D sl, un programme Fanuc qui les appelle comme 5e ou 6e origine ne fera pas la même chose ; sur une 828D, le manuel Siemens indique qu’ils appellent bien les 5e et 6e origines. Repostez avec un post Sinumerik ou remappez vers `G505`/`G506` après vérification (voir [[work-offsets]]).

## Module 3 — Frames programmables : le calcul

Les **frames** décalent, tournent, mettent à l’échelle ou miroitent le système de coordonnées dans le programme :

- `TRANS X.. Y.. Z..` : décalage absolu (remplace les frames programmables précédents).
- `ATRANS X.. Y.. Z..` : décalage additif (s’ajoute au frame actif).
- `ROT`/`AROT`, `SCALE`/`ASCALE`, `MIRROR`/`AMIRROR` : rotation, échelle, miroir.

> [!EXAMPLE] **Exemple du manuel Siemens (Fundamentals).**
> - `N50 TRANS X10 Y10 Z10` → décalage total X10 Y10 Z10.
> - `N60 ATRANS X5 Y5` → s’ajoute : total **X15 Y15 Z10**.
> - `N70 G58 X20` (840D sl avec décalage fin configuré) → remplace la composante absolue en X (10 → 20) et garde l’additive (5) : total **X25 Y15 Z10**.
> Un deuxième `TRANS` aurait tout remplacé ; un `ATRANS` s’empile.

> [!EXAMPLE] **Rotation additive** (calcul de principe).
> - Après `AROT RPL=30`, un point programmé en X50 Y0 se retrouve, dans le repère de base, en X = 50 × cos 30° ≈ **43,30** et Y = 50 × sin 30° = **25,00**.
> - Utile pour répéter un motif (sous-programme) sur plusieurs angles sans recalculer les coordonnées.

## Module 4 — Exemple d’en-tête (mode Siemens)

```gcode
; SUPPORT OP10
N10 T="FRAISE_D12"
N20 M6
N30 S2000 M3 M8
N40 G90 G64 G54 G17 G0 X-72 Y-72
N50 G0 Z2
N60 G1 Z-10 F3000
...
N900 M30
```

Les commentaires commencent par `;`. Sur une machine avec gestion d’outils, l’outil est appelé par **nom** (`T="..."`) ; sinon par numéro, avec le tranchant `D1`.

## Module 5 — Le 5 axes sur Sinumerik

- `CYCLE800` : plan incliné (3+2).
- `TRAORI` : transformation d’orientation pour le 5 axes continu (RTCP) ; `TRAFOOF` l’annule.
Voir [[five-axis]] pour les équivalents Fanuc, Haas et Heidenhain.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Programme Fanuc avec `G58`/`G59` pris pour des origines | Pièce décalée | `G505`+ ou post Sinumerik |
| Cycles Siemens en dialecte ISO | Cycle non exécuté ou alarme | Repasser en `G290` |
| `TRANS` au lieu d’`ATRANS` | Frames précédents effacés | Choisir absolu ou additif à dessein |
| Outil appelé par numéro sur une machine à noms d’outils | Alarme ou mauvais outil | Respecter la gestion d’outils de la machine |
| Post Fanuc générique | Codes et cycles mal interprétés | Post écrit pour le mode visé |

## Liste de vérification

- [ ] Version (828D, 840D sl, ONE) et options connues : dialecte ISO, gestion d’outils, 5 axes
- [ ] Post écrit pour le mode visé (Siemens ou ISO), pas un post Fanuc générique (voir [[post-processors]])
- [ ] Origines : `G505`+ plutôt que `G58/G59` pour des origines supplémentaires
- [ ] Mode de contournage (`G64`, `G642`) et tolérances validés en finition
- [ ] Simulation à l’écran avant la première pièce

## FAQ

### ShopMill et ShopTurn, c’est quoi ?
Des interfaces de programmation conversationnelle (à l’atelier) proposées sur les commandes Sinumerik. Elles produisent des programmes en séquences de travail plutôt qu’en G-code écrit à la main.

### Puis-je utiliser mes posts Fanuc ?
Seulement si le dialecte ISO est installé et que vous n’avez pas besoin des cycles Siemens. Pour le 5 axes et les plans inclinés, un post Sinumerik natif est préférable (voir [[fanuc]]).

### Combien d’origines réglables ?
Jusqu’à 99 : `G54`–`G57` puis `G505`–`G599`, selon la configuration de la machine.

## À valider en atelier (Michaël)

- Option dialecte ISO présente ou non sur les machines Siemens de vos clients.
- Gestion d’outils par nom ou par numéro.
- Post FAO utilisé et cycles Siemens autorisés.

## Sources

- [Siemens — SINUMERIK 840D sl / 828D, Programming Manual Fundamentals (PDF)](https://cache.industry.siemens.com/dl/files/800/109760800/att_962405/v1/840Dsl_828D_fundamentals_progr_man_0818_en-US.pdf) : origines G54–G57 et G505–G599, G500, G53, G58/G59, TRANS/ATRANS (exemple N50–N70), ROT/AROT, exemple de programme. Consulté le 28 novembre 2026.
- [Siemens — SINUMERIK ONE / 840D sl / 828D, ISO dialects (PDF)](https://cache.industry.siemens.com/dl/files/254/109801254/att_1077768/v1/ONE_840Dsl_828D_iso_dialects_fct_man_0721_en-US.pdf) : G290/G291, CYCLE800 en mode Siemens seulement. Consulté le 28 novembre 2026.
- [Mentor CNC — Setting the Work Offset on Siemens SINUMERIK](https://www.mentorcnc.com/en/sinumerik-work-offset-g54-zero-offsets/) : G54–G57 puis G505–G599, G500, G58/G59 non réglables (840D sl). Consulté le 28 novembre 2026.
- [Siemens — SINUMERIK Handbook : Programmable Frames TRANS, ROT, MIRROR (PDF)](https://assets.new.siemens.com/siemens/assets/api/uuid:045090a2-3aa7-4b9d-a37f-4ab3ada31750/1-M101-Programmable-Frame.pdf) : TRANS absolu, ATRANS additif. Consulté le 28 novembre 2026.

=== en
**Siemens Sinumerik** controls (828D, 840D sl and the ONE generation) run many European machining centres, lathes and 5-axis machines. They can read ISO (Fanuc-style) code, but their native language is built on Siemens-specific **frames** and **cycles**. This guide explains the two programming modes, work offsets (different from Fanuc), frame math using Siemens’s manual example, a typical header and what to check.

## Module 1 — The two programming modes

| Mode | Activation | Use |
|---|---|---|
| **Siemens mode** (native) | default, or `G290` | Frames, Siemens cycles (`CYCLE800`, etc.), full syntax |
| **ISO dialect** (option) | `G291` | Existing Fanuc-style programs |

`G290` and `G291` go **alone in their block**. Siemens cycles like `CYCLE800` (tilted plane) only work in Siemens mode.

> [!NOTE] The ISO dialect is an option that may or may not be installed. Check before choosing an ISO post.

## Module 2 — Work offsets: not like Fanuc

| Code | Sinumerik (Siemens mode) |
|---|---|
| `G54`–`G57` | 1st to 4th settable offset |
| `G505`–`G599` | 5th to 99th settable offset |
| `G500` | Deactivates the current settable offset (with default zero frame) |
| `G53` | Suppresses settable and programmable offsets for that block only |
| `G58`, `G59` | **840D sl**: axial programmable offsets (G58 absolute, G59 additive; needs fine offset configured in MD24000). **828D**: 5th and 6th settable offsets (= `G505`/`G506`) |

> [!WARN] What `G58`/`G59` do depends on the control: on an 840D sl, a Fanuc program that calls them as a 5th or 6th offset won’t do the same thing; on an 828D, Siemens’s manual says they do call the 5th and 6th settable offsets. Repost with a Sinumerik post or remap to `G505`/`G506` after checking (see [[work-offsets]]).

## Module 3 — Programmable frames: the math

**Frames** shift, rotate, scale or mirror the coordinate system within the program:

- `TRANS X.. Y.. Z..`: absolute offset (replaces previous programmable frames).
- `ATRANS X.. Y.. Z..`: additive offset (added to the active frame).
- `ROT`/`AROT`, `SCALE`/`ASCALE`, `MIRROR`/`AMIRROR`: rotation, scale, mirror.

> [!EXAMPLE] **Example from Siemens’s Fundamentals manual.**
> - `N50 TRANS X10 Y10 Z10` → total offset X10 Y10 Z10.
> - `N60 ATRANS X5 Y5` → added: total **X15 Y15 Z10**.
> - `N70 G58 X20` (840D sl with fine offset configured) → replaces the absolute X component (10 → 20) and keeps the additive one (5): total **X25 Y15 Z10**.
> A second `TRANS` would have replaced everything; an `ATRANS` stacks.

> [!EXAMPLE] **Additive rotation** (principle calculation).
> - After `AROT RPL=30`, a point programmed at X50 Y0 lands, in the base frame, at X = 50 × cos 30° ≈ **43.30** and Y = 50 × sin 30° = **25.00**.
> - Handy for repeating a pattern (subprogram) at several angles without recalculating coordinates.

## Module 4 — Sample header (Siemens mode)

```gcode
; SUPPORT OP10
N10 T="ENDMILL_D12"
N20 M6
N30 S2000 M3 M8
N40 G90 G64 G54 G17 G0 X-72 Y-72
N50 G0 Z2
N60 G1 Z-10 F3000
...
N900 M30
```

Comments start with `;`. On a machine with tool management, the tool is called by **name** (`T="..."`); otherwise by number, with cutting edge `D1`.

## Module 5 — 5-axis on Sinumerik

- `CYCLE800`: tilted plane (3+2).
- `TRAORI`: orientation transformation for continuous 5-axis (RTCP); `TRAFOOF` cancels it.
See [[five-axis]] for the Fanuc, Haas and Heidenhain equivalents.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Fanuc program with `G58`/`G59` taken as offsets | Shifted part | `G505`+ or a Sinumerik post |
| Siemens cycles in ISO dialect | Cycle not run or alarm | Switch back with `G290` |
| `TRANS` instead of `ATRANS` | Previous frames wiped | Choose absolute or additive on purpose |
| Tool called by number on a named-tool machine | Alarm or wrong tool | Follow the machine’s tool management |
| Generic Fanuc post | Codes and cycles misread | Post written for the target mode |

## Checklist

- [ ] Version (828D, 840D sl, ONE) and options known: ISO dialect, tool management, 5-axis
- [ ] Post written for the target mode (Siemens or ISO), not a generic Fanuc post (see [[post-processors]])
- [ ] Offsets: `G505`+ rather than `G58/G59` for extra offsets
- [ ] Contouring mode (`G64`, `G642`) and tolerances validated for finishing
- [ ] On-screen simulation before the first part

## FAQ

### What are ShopMill and ShopTurn?
Shop-floor conversational programming interfaces offered on Sinumerik controls. They produce programs as work steps rather than hand-written G-code.

### Can I use my Fanuc posts?
Only if the ISO dialect is installed and you don’t need Siemens cycles. For 5-axis and tilted planes, a native Sinumerik post is better (see [[fanuc]]).

### How many settable offsets?
Up to 99: `G54`–`G57` then `G505`–`G599`, depending on machine configuration.

## For Michaël to review

- Whether the ISO dialect option is on your customers’ Siemens machines.
- Tool management by name or number.
- CAM post used and Siemens cycles allowed.

## Sources

- [Siemens — SINUMERIK 840D sl / 828D, Programming Manual Fundamentals (PDF)](https://cache.industry.siemens.com/dl/files/800/109760800/att_962405/v1/840Dsl_828D_fundamentals_progr_man_0818_en-US.pdf): offsets G54–G57 and G505–G599, G500, G53, G58/G59, TRANS/ATRANS (example N50–N70), ROT/AROT, sample program. Consulted November 28, 2026.
- [Siemens — SINUMERIK ONE / 840D sl / 828D, ISO dialects (PDF)](https://cache.industry.siemens.com/dl/files/254/109801254/att_1077768/v1/ONE_840Dsl_828D_iso_dialects_fct_man_0721_en-US.pdf): G290/G291, CYCLE800 in Siemens mode only. Consulted November 28, 2026.
- [Mentor CNC — Setting the Work Offset on Siemens SINUMERIK](https://www.mentorcnc.com/en/sinumerik-work-offset-g54-zero-offsets/): G54–G57 then G505–G599, G500, G58/G59 not settable (840D sl). Consulted November 28, 2026.
- [Siemens — SINUMERIK Handbook: Programmable Frames TRANS, ROT, MIRROR (PDF)](https://assets.new.siemens.com/siemens/assets/api/uuid:045090a2-3aa7-4b9d-a37f-4ab3ada31750/1-M101-Programmable-Frame.pdf): TRANS absolute, ATRANS additive. Consulted November 28, 2026.
