---
id: canned-cycles
hub: fundamentals
order: 40
nav: Cycles de perçage G81–G89 | Canned cycles G81–G89
kicker: Fondamentaux · G-code | Fundamentals · G-code
level: intermediaire
schema: HowTo
tags: canned cycles, cycles fixes, g81, g82, g83, g73, g84, g85, g86, g80, g98, g99, r plane, plan r, peck drilling, perçage débourrage, spot drill, boring, alésage, l repeat
related: gcode, threading, haas, fanuc
fr_slug: cycles-percage-g81-g83
en_slug: canned-cycles-g81-g83
fr_title: Cycles fixes de perçage (G81, G82, G83, G84…) : plans R, G98/G99 et pièges
en_title: Drilling canned cycles (G81, G82, G83, G84…): R planes, G98/G99 and pitfalls
fr_desc: Comment fonctionnent les cycles fixes de perçage, taraudage et alésage, la différence entre G98 et G99, l’annulation par G80 et les erreurs qui cassent des outils.
en_desc: How drilling, tapping and boring canned cycles work, the difference between G98 and G99, cancelling with G80, and the mistakes that break tools.
reviewed: 2026-11-28
---
=== fr
Les **cycles fixes** regroupent en une ligne les mouvements répétitifs en Z : perçage, taraudage, alésage. Une fois appelé, le cycle est **modal** : il se répète à chaque nouvelle position X/Y jusqu’à `G80`. Deux pièges reviennent dans presque tous les programmes : le mode de retour entre les trous (`G98` ou `G99`) et l’oubli du `G80`. Les exemples suivent le dialecte Haas/Fanuc ; vérifiez les détails dans le manuel de votre commande.

## Module 1 — Les cinq étapes d’un cycle

1. Positionnement en X et Y (en rapide).
2. Rapide jusqu’au **plan R**.
3. Perçage, taraudage ou alésage selon le cycle.
4. Action au fond du trou (pause, arrêt de broche…).
5. Retour au plan R (`G99`) ou au point de départ (`G98`).

| Adresse | Sens |
|---|---|
| `Z` | Fond du trou |
| `R` | Plan de retrait rapide, au-dessus de la pièce |
| `Q` | Profondeur de chaque débourrage (`G83`, `G73`) |
| `P` | Pause au fond (`G82`, `G89`), en millisecondes ou secondes selon la commande |
| `F` | Avance |
| `L` ou `K` | Nombre de répétitions (selon la commande) |

## Module 2 — Les cycles courants

| Code | Mouvement | Usage |
|---|---|---|
| `G81` | Avance, retour rapide | Perçage simple, pointage |
| `G82` | Avance, pause, retour rapide | Lamage, chanfrein au foret à pointer |
| `G83` | Avance par débourrages (`Q`) avec retour au plan R | Perçage profond |
| `G73` | Débourrage court sans sortir du trou (brise-copeaux) | Perçage à grande vitesse, copeaux longs |
| `G84` | Avance, inversion de broche, sortie en avance | Taraudage à droite (voir [[threading]]) |
| `G85` | Avance aller et retour | Alésage à l’alésoir |
| `G86` | Avance, arrêt broche, retour rapide | Alésage |
| `G80` | — | Annule le cycle |

> [!NOTE] `G83` sort entièrement du trou à chaque débourrage (évacue mieux) ; `G73` recule à peine pour casser le copeau (plus rapide). Trou profond, matière collante : `G83`.

## Module 3 — G98 ou G99 ?

- **G99** : retour au plan R entre les trous. Plus rapide, quand rien ne dépasse entre les trous.
- **G98** : retour au Z de départ. Pour passer par-dessus un mors, une bride ou un épaulement.

Le mode de retour s’applique **après** le trou de la ligne. Il faut donc programmer `G98` sur le **dernier trou avant l’obstacle**, pas sur le trou qui est après.

```gcode
T3 M06 (FORET 6.8)
G90 G54 G00 X10. Y10. S1800 M03
G43 H03 Z25. M08
G83 G99 Z-20. R2. Q3. F150.
X30.
G98 X50. (dernier trou avant la bride : remontee a Z25)
G99 X50. Y40. (franchit la bride a Z25, puis reprend G99)
X10. Y40.
G80 G00 Z25. M09
```

> [!WARN] `G99` avec une bride entre deux trous : le déplacement se fait au plan R, à 2 mm de la pièce. La bride, elle, dépasse souvent de 20 mm.

## Module 4 — Calculer la profondeur et le taraudage

La profondeur du dessin est donnée au **plein diamètre**. Le foret a une pointe conique qu’il faut ajouter.

> [!FORMULA] longueur de pointe ≈ D ÷ (2 × tan(angle ÷ 2)) ≈ 0,30 × D à 118°, 0,21 × D à 135°

> [!EXAMPLE] **Trou traversant Ø 6,8 dans une plaque de 20 mm, foret à 118°.**
> - Pointe : 6,8 × 0,30 ≈ **2,04 mm**.
> - Débouchage voulu : 1 mm au plein diamètre.
> - `Z` = −(20 + 2,04 + 1) ≈ **−23,04**.
> - Avec `R2.` et `Q3.`, la course de 25 mm se fait en ⌈25 ÷ 3⌉ = **9 débourrages**.

> [!EXAMPLE] **Taraudage M8 × 1,25 en `G84`.** En taraudage rigide, l’avance doit égaler régime × pas : à 600 tr/min, `F` = 600 × 1,25 = **750 mm/min**. Une avance fausse arrache ou casse le taraud.

## Module 5 — Répéter et annuler

- **Répétition à pas constant** : en `G91` avec un compteur `L` (Haas), chaque répétition déplace d’un pas et refait le cycle. Revenez en `G90` ensuite.
- **`G80`** avant tout mouvement hors cycle. Sans lui, le prochain X/Y perce un trou de plus.
- Sur Fanuc, le taraudage rigide demande souvent un `M29 S…` avant `G84`, selon la configuration du constructeur. Sur Haas, `G84` gère le démarrage de broche.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Oublier `G80` | Un trou de plus au déplacement suivant | `G80` systématique |
| `G98` sur le trou après la bride | Le déplacement vers ce trou se fait au plan R | `G98` sur le dernier trou avant l’obstacle |
| Oublier la pointe du foret | Trou non débouchant | 0,30 × D à 118° |
| Plan R en incrémental par erreur | Rapide dans la pièce | Vérifier `G90`/`G91` |
| `F` de taraudage ≠ régime × pas | Taraud cassé | `F` = S × pas |

## Liste de vérification

- [ ] Plan R au-dessus de la pièce, pas dans la matière
- [ ] `G98` sur le dernier trou avant les brides et mors
- [ ] `Q` de débourrage adapté au diamètre et à la matière
- [ ] `G80` avant tout mouvement hors cycle
- [ ] Profondeur `Z` incluant la pointe du foret si le trou doit être traversant
- [ ] `F` de taraudage égale à régime × pas

## FAQ

### Dois-je démarrer la broche avant G84 ?
Sur Haas, le cycle `G84` démarre la broche lui-même. Sur d’autres commandes, vérifiez le manuel.

### Comment répéter un trou à pas constant ?
En `G91` avec un compteur `L` (Haas) : chaque répétition déplace d’un pas et refait le cycle.

### G73 ou G83 ?
`G73` pour casser le copeau rapidement dans un trou peu profond ; `G83` quand les copeaux doivent sortir du trou.

## À valider en atelier (Michaël)

- Valeurs `Q` habituelles par diamètre et matière.
- Comportement des cycles sur nos commandes non Haas (dont `M29` sur Fanuc).

## Sources

- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf) : cinq étapes d’un cycle, G98/G99, tableau G81–G89, répétition `L`, G84. Consulté le 28 novembre 2026.
- [LinuxCNC — G-codes (cycles G81–G89)](https://linuxcnc.org/docs/stable/html/gcode/g-code.html) : G73, G82–G86, G98/G99, répétition `L`, F = régime × pas. Consulté le 28 novembre 2026.
- [Haas — G84 Tapping Canned Cycle](https://www.haascnc.com/service/codes-settings.type=gcode.machine=mill.value=G84.html) : pas besoin de M03 avant G84 ; F = régime ÷ filets/po. Consulté le 28 novembre 2026.
- [FANUC Series 0i-MD — User’s Manual, Machining Center (B-64304EN-2/01, PDF)](https://cncedu.hu/wp-content/uploads/2020/10/Fanuc-0i-Mate-MDUsers-Manual.pdf) : G84, répétitions `K`, mode rigide par code M (M29 par défaut, paramètres 5200/5210). Consulté le 28 novembre 2026.

=== en
**Canned cycles** pack repetitive Z moves into one line: drilling, tapping, boring. Once called, the cycle is **modal**: it repeats at every new X/Y position until `G80`. Two traps show up in nearly every program: the return mode between holes (`G98` or `G99`) and forgetting `G80`. Examples follow the Haas/Fanuc dialect; check details in your control’s manual.

## Module 1 — The five steps of a cycle

1. Position in X and Y (rapid).
2. Rapid to the **R plane**.
3. Drill, tap or bore depending on the cycle.
4. Action at the bottom (dwell, spindle stop…).
5. Return to the R plane (`G99`) or starting point (`G98`).

| Address | Meaning |
|---|---|
| `Z` | Hole bottom |
| `R` | Rapid retract plane, above the part |
| `Q` | Depth of each peck (`G83`, `G73`) |
| `P` | Dwell at the bottom (`G82`, `G89`), in ms or seconds depending on control |
| `F` | Feed |
| `L` or `K` | Repeat count (depending on control) |

## Module 2 — Common cycles

| Code | Motion | Use |
|---|---|---|
| `G81` | Feed, rapid out | Simple drilling, spotting |
| `G82` | Feed, dwell, rapid out | Counterbore, spot-drill chamfer |
| `G83` | Feed in pecks (`Q`) with return to R plane | Deep drilling |
| `G73` | Short peck without leaving the hole (chip break) | High-speed drilling, stringy chips |
| `G84` | Feed, spindle reverse, feed out | Right-hand tapping (see [[threading]]) |
| `G85` | Feed in and out | Reaming |
| `G86` | Feed, spindle stop, rapid out | Boring |
| `G80` | — | Cancels the cycle |

> [!NOTE] `G83` leaves the hole fully at each peck (better evacuation); `G73` backs off slightly to break the chip (faster). Deep hole, gummy material: `G83`.

## Module 3 — G98 or G99?

- **G99**: return to the R plane between holes. Faster, when nothing sticks up between holes.
- **G98**: return to starting Z. To clear a vise jaw, clamp or shoulder.

The return mode applies **after** the hole on that line. So program `G98` on the **last hole before the obstacle**, not on the hole after it.

```gcode
T3 M06 (DRILL 6.8)
G90 G54 G00 X10. Y10. S1800 M03
G43 H03 Z25. M08
G83 G99 Z-20. R2. Q3. F150.
X30.
G98 X50. (last hole before the clamp: retract to Z25)
G99 X50. Y40. (crosses the clamp at Z25, then back to G99)
X10. Y40.
G80 G00 Z25. M09
```

> [!WARN] `G99` with a clamp between two holes: the move happens at the R plane, 2 mm above the part. The clamp often sticks up 20 mm.

## Module 4 — Depth and tapping math

Drawing depth is given at **full diameter**. The drill has a conical point you must add.

> [!FORMULA] point length ≈ D ÷ (2 × tan(angle ÷ 2)) ≈ 0.30 × D at 118°, 0.21 × D at 135°

> [!EXAMPLE] **6.8 mm through hole in a 20 mm plate, 118° drill.**
> - Point: 6.8 × 0.30 ≈ **2.04 mm**.
> - Breakthrough wanted: 1 mm at full diameter.
> - `Z` = −(20 + 2.04 + 1) ≈ **−23.04**.
> - With `R2.` and `Q3.`, the 25 mm stroke takes ⌈25 ÷ 3⌉ = **9 pecks**.

> [!EXAMPLE] **M8 × 1.25 tapping with `G84`.** In rigid tapping, feed must equal RPM × pitch: at 600 RPM, `F` = 600 × 1.25 = **750 mm/min**. A wrong feed strips or snaps the tap.

## Module 5 — Repeat and cancel

- **Repeat at constant pitch**: in `G91` with an `L` count (Haas), each repeat moves one pitch and redoes the cycle. Go back to `G90` afterwards.
- **`G80`** before any non-cycle move. Without it, the next X/Y drills another hole.
- On Fanuc, rigid tapping often needs an `M29 S…` before `G84`, depending on the builder’s setup. On Haas, `G84` handles spindle start.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Forgetting `G80` | Extra hole on the next move | Always `G80` |
| `G98` on the hole after the clamp | The move to that hole happens at the R plane | `G98` on the last hole before the obstacle |
| Forgetting the drill point | Hole doesn’t break through | 0.30 × D at 118° |
| R plane in incremental by mistake | Rapid into the part | Check `G90`/`G91` |
| Tapping `F` ≠ RPM × pitch | Broken tap | `F` = S × pitch |

## Checklist

- [ ] R plane above the part, not in the material
- [ ] `G98` on the last hole before clamps and jaws
- [ ] Peck `Q` suited to diameter and material
- [ ] `G80` before any non-cycle move
- [ ] `Z` depth includes the drill point for through holes
- [ ] Tapping `F` equals RPM × pitch

## FAQ

### Do I need to start the spindle before G84?
On Haas, `G84` starts the spindle itself. On other controls, check the manual.

### How do I repeat a hole at a constant pitch?
In `G91` with an `L` count (Haas): each repeat moves one pitch and redoes the cycle.

### G73 or G83?
`G73` to break chips quickly in a shallow hole; `G83` when chips must leave the hole.

## For Michaël to review

- Usual `Q` values by diameter and material.
- Cycle behaviour on our non-Haas controls (including `M29` on Fanuc).

## Sources

- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf): five steps of a cycle, G98/G99, G81–G89 table, `L` repeat, G84. Consulted November 28, 2026.
- [LinuxCNC — G-codes (G81–G89 cycles)](https://linuxcnc.org/docs/stable/html/gcode/g-code.html): G73, G82–G86, G98/G99, `L` repeat, F = RPM × pitch. Consulted November 28, 2026.
- [Haas — G84 Tapping Canned Cycle](https://www.haascnc.com/service/codes-settings.type=gcode.machine=mill.value=G84.html): no M03 needed before G84; F = RPM ÷ TPI. Consulted November 28, 2026.
- [FANUC Series 0i-MD — User’s Manual, Machining Center (B-64304EN-2/01, PDF)](https://cncedu.hu/wp-content/uploads/2020/10/Fanuc-0i-Mate-MDUsers-Manual.pdf): G84, `K` repeats, rigid mode by M code (M29 by default, parameters 5200/5210). Consulted November 28, 2026.
