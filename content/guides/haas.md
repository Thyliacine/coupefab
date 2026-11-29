---
id: haas
hub: software
group: control
order: 52
mono: Ha
nav: Commande Haas | Haas control
kicker: Commande machine · Haas | Machine control · Haas
level: intermediaire
schema: HowTo
tags: haas, ngc, next generation control, g154, g110, g187, g103, g47, setting 15, work offsets, tool length, vmc, st lathe, haas post
related: fanuc, work-offsets, gcode, cnc-mill
fr_slug: commande-haas-cnc
en_slug: haas-cnc-control
fr_title: Commande Haas : origines G54/G154, longueurs d’outil, G187 et réglages qui piègent
en_title: Haas CNC control: G54/G154 offsets, tool lengths, G187 and the settings that catch people out
fr_desc: Le dialecte Haas (proche de Fanuc) pour fraiseuses : origines G54–G59, G110–G129 et G154 P1–P99, G43 et le réglage 15, précision de contournage G187, gravure G47, démarche de première pièce.
en_desc: The Haas dialect (close to Fanuc) for mills: G54–G59, G110–G129 and G154 P1–P99 offsets, G43 and Setting 15, G187 contouring accuracy, G47 engraving and a first-part routine.
codes: haas
reviewed: 2026-11-28
---
=== fr
Les centres d’usinage et tours **Haas** sont omniprésents dans les ateliers québécois, des écoles aux sous-traitants. Leur commande parle un dialecte **de type Fanuc**, avec des codes et des **réglages (Settings)** propres à Haas. La documentation publique de Haas (manuel de l’opérateur en ligne, cahier de programmation fraiseuse) est l’une des plus complètes du marché : ce guide en résume ce qui distingue Haas, la démarche de première pièce, les calculs du cahier et les erreurs à éviter.

## Module 1 — Ce qui est propre à Haas

| Élément | Haas | Remarque |
|---|---|---|
| Origines standard | `G54`–`G59` | Comme Fanuc |
| Origines supplémentaires | `G110`–`G129`, puis `G154 P1`–`P99` | `G154 P1`–`P20` = les mêmes origines que `G110`–`G129` ; `G154` est apparu avec le logiciel fraiseuse 12.02 |
| Longueur d’outil | `G43 H..` | **Réglage 15** : `H` doit correspondre au numéro d’outil, sinon alarme |
| Précision en grande vitesse | `G187` avec `E` | `E` de 0,0001 à 0,25 ; le **réglage 85** fixe la valeur par défaut |
| Anticipation de blocs | `G103 P..` | Limite le nombre de blocs lus d’avance |
| Gravure de texte | `G47` | Texte et numéros de série (variable macro #599) |
| Unités | Réglage 9 | Pouces ou métrique ; `G20`/`G21` vérifient la cohérence |

> [!NOTE] Les réglages (Settings) modifient le comportement de la machine : unités, sécurité des portes, avance rapide pendant la vérification, etc. Notez ceux qui diffèrent de l’état d’usine avant d’accuser le programme.

## Module 2 — Démarche de première pièce (fraiseuse)

1. **Choisir le post Haas** dans la FAO (Fusion, Mastercam et les autres FAO courantes proposent des posts Haas ; prenez celui de la machine et de sa version, voir [[post-processors]]).
2. **Mesurer les outils** (sonde ou palpeur, voir [[probing]]) et vérifier que chaque `T` a sa longueur `H`.
3. **Régler l’origine** en mode manivelle (*Handle Jog*) à l’écran des décalages, ou avec le palpeur (voir [[work-offsets]]).
4. **Charger et vérifier** : graphique, puis marche bloc à bloc avec avance et rapide réduits.
5. **Ajuster** l’usure d’outil (pas la géométrie) pour corriger une cote.

```gcode
%
O00010 (SUPPORT OP10)
G00 G17 G20 G40 G49 G80 G90
T1 M06
G00 G90 G54 X-1.5 Y2.5
S2500 M03
G43 Z1. H01 M08
G187 E0.001 (precision de contournage)
...
G187 (retour a la valeur par defaut)
G28 G91 Z0.
M30
%
```

## Module 3 — Les calculs du cahier de programmation

Le cahier Haas donne les formules d’atelier en pouces ; les voici avec un exemple tiré de ses exercices de cycles fixes.

> [!FORMULA]
> - RPM = (SFM × 3,82) ÷ D (D en pouces)
> - Avance (po/min) = charge par dent × nombre de dents × RPM
> - Taraudage rigide : avance (po/min) = RPM ÷ filets par pouce
> - En métrique : tr/min = (Vc × 1000) ÷ (π × D) ; taraudage : avance (mm/min) = tr/min × pas

> [!EXAMPLE] **Exercice de cycles fixes** (valeurs du cahier, foret à 2 dents supposé pour l’avance).
> - Foret à pointer de 1/2 po à 220 SFM : 220 × 3,82 ÷ 0,5 ≈ **1 681 tr/min**.
> - Charge de 0,0025 po par dent, 2 dents : 0,0025 × 2 × 1 681 ≈ **8,4 po/min**.
> - Taraud 7/16-14 en `G84` à 525 tr/min : 525 ÷ 14 = **37,5 po/min**.
> - Équivalent métrique : M10 × 1,5 à 500 tr/min → 500 × 1,5 = **750 mm/min**.

Pour le détail des cycles (`G81`, `G83`, `G84`, `G98`/`G99`), voir [[canned-cycles]].

## Module 4 — Choisir son origine supplémentaire

| Besoin | Code |
|---|---|
| 1 à 6 montages | `G54`–`G59` |
| Jusqu’à 26 montages | `G110`–`G129` en plus |
| Davantage (plaques multi-étaux, palettes) | `G154 P21`–`P99` (P1–P20 recoupent G110–G129) |

> [!WARN] Programmer `G154 P5` et régler l’origine dans `G54` coupe la pièce « dans le vide » ou dans l’étau. Vérifiez à l’écran des décalages la ligne réellement appelée.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| `G43 H05` après `T3 M06` avec réglage 15 actif | Alarme | `H` = numéro d’outil |
| Origine appelée ≠ origine réglée | Coupe au mauvais endroit | Vérifier l’écran des décalages |
| `G187 E` très serré pendant l’ébauche | Temps de cycle inutilement long | Serré en finition seulement, puis `G187` seul |
| Programme Fanuc avec `G54.1 P..` | Code non reconnu ou mal interprété | Reposter avec le post Haas (`G154 P..`) |
| M-codes d’options copiés d’une autre machine | Option absente, alarme | Vérifier la liste des M-codes de la machine |

## Liste de vérification

- [ ] Version logicielle connue (certaines fonctions comme `G154` en dépendent)
- [ ] Réglage 15 activé si l’atelier impose `H` = `T`
- [ ] Unités du programme = réglage 9
- [ ] Origine appelée par le programme = origine réglée
- [ ] `G187` remis par défaut après une finition fine

## FAQ

### Haas et Fanuc, c’est la même chose ?
Non. La base G-code est très proche, mais les origines étendues, plusieurs cycles et tous les réglages sont propres à Haas. Utilisez un post Haas (voir [[fanuc]]).

### Où trouver la liste officielle des codes ?
Dans le manuel de l’opérateur en ligne de Haas (sections G-codes, M-codes et réglages) et dans le cahier de programmation fraiseuse (PDF).

### Combien d’origines puis-je utiliser ?
Six standard plus 99 avec `G154 P1`–`P99`, soit 105 au total. Attention : `G110`–`G129` ne s’ajoutent pas, ce sont les mêmes registres que `G154 P1`–`P20` (manuel et cahier Haas).

## À valider en atelier (Michaël)

- Versions logicielles et réglages non standard des Haas de l’atelier.
- Valeurs `G187 E` utilisées en finition selon la matière.
- Post Haas retenu pour chaque FAO.

## Sources

- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf) : origines G54–G59, G110–G129, G154 P1–99 ; réglages 9, 15 et 85 ; `E` avec G187 ; G103 ; G47 ; formules et exercice de cycles fixes. Consulté le 28 novembre 2026.
- [Haas — Manuel de l’opérateur fraiseuse : G-codes](https://www.haascnc.com/service/online-operator-s-manuals/mill-operator-s-manual/mill---g-codes.html), consulté le 28 novembre 2026.
- [CNC Machinist Calculator Ultra — G154 (Haas NGC)](https://cncmachinistcalculatorultra.com/g-code/haas/g154) : G154 P1–P20 = G110–G129. Consulté le 28 novembre 2026.
- [Introduction to Machining (Open Washington, manuel ouvert) — Speed and Feed](https://openwa.pressbooks.pub/intromachining1/chapter/wa8-9/) : tr/min = (SFM × 3,82) ÷ D. Consulté le 28 novembre 2026.

=== en
Haas machining centres and lathes are everywhere in Quebec shops, from schools to job shops. Their control speaks a **Fanuc-style** dialect, with codes and **Settings** specific to Haas. Haas’s public documentation (online operator’s manual, mill programming workbook) is among the most complete on the market: this guide sums up what sets Haas apart, the first-part routine, the workbook’s calculations and the mistakes to avoid.

## Module 1 — What is specific to Haas

| Item | Haas | Note |
|---|---|---|
| Standard offsets | `G54`–`G59` | Same as Fanuc |
| Extra offsets | `G110`–`G129`, then `G154 P1`–`P99` | `G154 P1`–`P20` are the same offsets as `G110`–`G129`; `G154` arrived with mill software 12.02 |
| Tool length | `G43 H..` | **Setting 15**: `H` must match the tool number, or alarm |
| High-speed accuracy | `G187` with `E` | `E` from 0.0001 to 0.25; **Setting 85** sets the default |
| Block look-ahead | `G103 P..` | Limits how many blocks are read ahead |
| Text engraving | `G47` | Text and serial numbers (macro variable #599) |
| Units | Setting 9 | Inch or metric; `G20`/`G21` check consistency |

> [!NOTE] Settings change machine behaviour: units, door safety, rapid during verification, and so on. Write down the ones that differ from factory before blaming the program.

## Module 2 — First-part routine (mill)

1. **Pick the Haas post** in CAM (Fusion, Mastercam and other common CAM systems ship Haas posts; take the one for the machine and its version, see [[post-processors]]).
2. **Measure tools** (setter or probe, see [[probing]]) and check every `T` has its `H` length.
3. **Set the work offset** in *Handle Jog* on the offsets screen, or with the probe (see [[work-offsets]]).
4. **Load and verify**: graphics, then single block with reduced feed and rapid.
5. **Adjust** tool wear (not geometry) to correct a dimension.

```gcode
%
O00010 (SUPPORT OP10)
G00 G17 G20 G40 G49 G80 G90
T1 M06
G00 G90 G54 X-1.5 Y2.5
S2500 M03
G43 Z1. H01 M08
G187 E0.001 (contouring accuracy)
...
G187 (back to default)
G28 G91 Z0.
M30
%
```

## Module 3 — The workbook’s calculations

The Haas workbook gives shop formulas in inches; here they are with an example from its canned-cycle exercises.

> [!FORMULA]
> - RPM = (SFM × 3.82) ÷ D (D in inches)
> - Feed (in/min) = chip load per tooth × number of teeth × RPM
> - Rigid tapping: feed (in/min) = RPM ÷ threads per inch
> - Metric: rpm = (Vc × 1000) ÷ (π × D); tapping: feed (mm/min) = rpm × pitch

> [!EXAMPLE] **Canned-cycle exercise** (workbook values, 2-flute tool assumed for feed).
> - 1/2 in spot drill at 220 SFM: 220 × 3.82 ÷ 0.5 ≈ **1,681 rpm**.
> - 0.0025 in per tooth, 2 teeth: 0.0025 × 2 × 1,681 ≈ **8.4 in/min**.
> - 7/16-14 tap in `G84` at 525 rpm: 525 ÷ 14 = **37.5 in/min**.
> - Metric equivalent: M10 × 1.5 at 500 rpm → 500 × 1.5 = **750 mm/min**.

For cycle details (`G81`, `G83`, `G84`, `G98`/`G99`), see [[canned-cycles]].

## Module 4 — Choosing an extra offset

| Need | Code |
|---|---|
| 1 to 6 setups | `G54`–`G59` |
| Up to 26 setups | `G110`–`G129` as well |
| More (multi-vise plates, pallets) | `G154 P21`–`P99` (P1–P20 overlap G110–G129) |

> [!WARN] Programming `G154 P5` while setting zero in `G54` cuts air or the vise. Check on the offsets screen which line is actually called.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| `G43 H05` after `T3 M06` with Setting 15 on | Alarm | `H` = tool number |
| Called offset ≠ set offset | Cut in the wrong place | Check the offsets screen |
| Very tight `G187 E` during roughing | Needlessly long cycle | Tight for finishing only, then plain `G187` |
| Fanuc program with `G54.1 P..` | Code not recognized or misread | Repost with the Haas post (`G154 P..`) |
| Option M-codes copied from another machine | Missing option, alarm | Check the machine’s M-code list |

## Checklist

- [ ] Software version known (features like `G154` depend on it)
- [ ] Setting 15 on if the shop requires `H` = `T`
- [ ] Program units = Setting 9
- [ ] Offset called by the program = offset set
- [ ] `G187` back to default after fine finishing

## FAQ

### Are Haas and Fanuc the same?
No. The G-code base is very close, but extended offsets, several cycles and all Settings are Haas-specific. Use a Haas post (see [[fanuc]]).

### Where is the official code list?
In Haas’s online operator’s manual (G-codes, M-codes and Settings sections) and the mill programming workbook (PDF).

### How many work offsets can I use?
Six standard plus 99 with `G154 P1`–`P99`, 105 in all. Note: `G110`–`G129` don’t add to that; they are the same registers as `G154 P1`–`P20` (Haas manual and workbook).

## For Michaël to review

- Software versions and non-standard Settings on the shop’s Haas machines.
- `G187 E` values used for finishing by material.
- Haas post chosen for each CAM system.

## Sources

- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf): offsets G54–G59, G110–G129, G154 P1–99; Settings 9, 15 and 85; `E` with G187; G103; G47; formulas and canned-cycle exercise. Consulted November 28, 2026.
- [Haas — Mill Operator’s Manual: G-codes](https://www.haascnc.com/service/online-operator-s-manuals/mill-operator-s-manual/mill---g-codes.html), consulted November 28, 2026.
- [CNC Machinist Calculator Ultra — G154 (Haas NGC)](https://cncmachinistcalculatorultra.com/g-code/haas/g154): G154 P1–P20 = G110–G129. Consulted November 28, 2026.
- [Introduction to Machining (Open Washington textbook) — Speed and Feed](https://openwa.pressbooks.pub/intromachining1/chapter/wa8-9/): RPM = (SFM × 3.82) ÷ D. Consulted November 28, 2026.
