---
id: probing
hub: shop
order: 46
nav: Palpage sur machine | On-machine probing
kicker: Atelier · palpage | Shop · probing
level: intermediaire
schema: HowTo
tags: probing, palpage, palpeur, touch probe, tool setter, mesureur d'outil, renishaw, work offset, origine, broken tool detection, bris d'outil, in-process, process control, productive process pyramid
related: work-offsets, fixturing, measuring-inspection, haas
fr_slug: palpage-machine-palpeur-outil
en_slug: on-machine-probing
fr_title: Palpage sur machine : régler pièces et outils automatiquement et détecter les bris
en_title: On-machine probing: setting parts and tools automatically and catching breakage
fr_desc: À quoi servent le palpeur de pièce et le mesureur d’outil, les quatre niveaux de maîtrise du procédé de Renishaw, et une démarche pour mettre le palpage en place dans un atelier.
en_desc: What a part probe and a tool setter do, Renishaw’s four layers of process control, and a routine to bring probing into a shop.
reviewed: 2026-11-28
---
=== fr
Un **palpeur de pièce** (dans la broche) et un **mesureur d’outil** (sur la table) remplacent les mesures manuelles par des cycles programmés : moins d’erreurs de saisie, des réglages plus rapides et des bris d’outil détectés avant qu’ils ne gâchent une série. Mais un palpeur ne vaut que son étalonnage : mal étalonné, il donne des origines fausses avec beaucoup d’assurance. Ce guide couvre ce que mesure chaque appareil, l’étalonnage, les cycles courants et l’intégration au programme.

## Module 1 — Ce que mesure chaque appareil

| Appareil | Mesure | Sert à |
|---|---|---|
| **Mesureur d’outil** (contact ou laser) | Longueur depuis la ligne de jauge de la broche ; diamètre en rotation | Correcteurs de longueur et de rayon ; détection de bris |
| **Palpeur de pièce** | Position d’une référence, orientation, dimensions du brut | Origine pièce (`G54`…), rotation de repère, contrôle de la matière |

Renishaw indique qu’un réglage automatisé par palpage peut être **jusqu’à 10 fois plus rapide** que les méthodes manuelles, et surtout répétable d’un opérateur à l’autre.

### Les quatre niveaux de maîtrise du procédé (Renishaw)

1. **Fondation du procédé** : conditions stables (machine en bon état, vérifiée) avant l’usinage.
2. **Réglage du procédé** : position de la pièce, dimensions des outils, origines, pour que la première pièce soit bonne.
3. **Contrôle en cours d’usinage** : usure d’outil et dérive thermique compensées pendant la coupe.
4. **Surveillance après usinage** : vérifier le procédé et la pièce par rapport aux spécifications (souvent hors machine).

## Module 2 — Étalonnage

Le palpeur ne déclenche pas exactement au contact géométrique de la bille : il y a une **précourse** qui dépend du stylet, de la direction et de la vitesse de palpage. L’étalonnage mesure un **rayon effectif** de bille, et la longueur effective du palpeur.

> [!EXAMPLE] **Rayon effectif sur bague étalon** (valeurs illustratives).
> - Bague étalon : Ø **50,000 mm**. Bille nominale : Ø 4 mm.
> - Le cycle palpe deux côtés opposés ; la distance entre les positions du centre de la bille au déclenchement est **46,020 mm**.
> - Diamètre effectif de bille = 50,000 − 46,020 = **3,980 mm**, soit un rayon effectif de **1,990 mm** (et non 2,000).
> Sans étalonnage, chaque alésage mesuré serait faux de 0,020 mm sur le diamètre.

> [!WARN] Réétalonnez après **chaque changement de stylet**, après un choc, et à la même vitesse de palpage que celle utilisée en production.

Étalonner aussi la **longueur** du palpeur (sur un outil ou une surface de référence connue) et le **centrage** du stylet par rapport à l’axe de broche.

## Module 3 — Cycles courants

| Cycle | Ce qu’il trouve | Usage |
|---|---|---|
| Surface simple (Z ou X/Y) | Une face | Dessus de pièce, un côté |
| Coin intérieur ou extérieur | X et Y d’un coin | Origine sur un brut d’équerre |
| Alésage ou bossage | Centre et diamètre | Origine sur un trou de référence |
| Poche ou tenon | Centre et largeur | Origine au centre d’un brut |
| Angle sur une face | Rotation | Correction de rotation (`G68` ou rotation de repère selon la commande) |

> [!EXAMPLE] **Centre d’alésage.** Contacts en X à 45,012 et 95,004 → centre X = (45,012 + 95,004) ÷ 2 = **70,008 mm**. La même méthode en Y donne le centre ; le cycle écrit le résultat dans le décalage choisi. Voir [[work-offsets]].

## Module 4 — Mesureur d’outil et détection de bris

- **Longueur automatique** à chaque nouvel outil : fini les erreurs de saisie.
- **Diamètre en rotation** pour les fraises qui doivent tenir une cote en contournage.
- **Contrôle de bris** après les outils fragiles (petits forets, tarauds, petites fraises) : quelques secondes de cycle contre une série perdue.

Le livre blanc TE500 de Renishaw explique les limites du **préréglage hors machine** : il libère la broche, mais ne voit ni le faux-rond une fois l’outil serré, ni la dilatation thermique de la broche. Les deux approches se complètent souvent : préréglage hors machine pour le temps, contrôle sur machine pour la vérification.

## Module 5 — Intégrer au programme

1. **Mesureur d’outil d’abord** : longueurs automatiques, contrôle de bris sur les petits outils.
2. **Palpeur de pièce** : cycle de coin, d’alésage ou de dessus de pièce en début de programme pour régler l’origine.
3. **Mesure en cours de cycle** sur les cotes critiques, avec correction automatique de l’usure si la commande le permet.
4. **Limites de tolérance** dans le cycle : arrêt si l’écart dépasse une valeur, plutôt qu’une correction aveugle.

> [!TIP] Une correction d’usure automatique devrait toujours avoir un plafond. Un écart énorme signale un problème (outil cassé, mauvaise pièce), pas une usure.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Ne jamais étalonner le palpeur | Chaque mesure porte l’erreur | Étalonnage après chaque changement de stylet |
| Palper une surface sale | Copeau = erreur de position | Souffler, essuyer |
| Étalonner à une vitesse, palper à une autre | Précourse différente | Même vitesse |
| Correction d’usure sans plafond | Une pièce ratée se propage | Limite de tolérance et arrêt |
| Mesurer les outils hors machine seulement | Faux-rond et dilatation ignorés | Vérification sur machine des outils critiques |

## Liste de vérification

- [ ] Palpeur étalonné après chaque changement de stylet
- [ ] Cycles de palpage de la commande activés (option)
- [ ] Contrôle de bris sur les outils fragiles et les forets de petit diamètre
- [ ] Origine palpée vérifiée sur la première pièce
- [ ] Limites de tolérance fixées dans les cycles de mesure

## FAQ

### Mesureur d’outil ou préréglage hors machine ?
Le préréglage hors machine libère la broche, mais ne voit pas le faux-rond, le serrage ni l’effet thermique de la broche ; le mesureur sur machine, si.

### À quelle fréquence vérifier les bris ?
Selon l’historique de l’atelier : plus souvent pour les petits outils et ceux qui cassent le plus. Le livre blanc TE500 traite de ce compromis entre temps de cycle et risque.

### Le palpeur remplace-t-il la métrologie ?
Non. Il mesure avec la machine, donc avec ses propres erreurs. La pièce finie se contrôle aussi hors machine ; voir [[measuring-inspection]].

## À valider en atelier (Michaël)

- Palpeurs et mesureurs installés sur nos machines.
- Cycles de palpage utilisés au quotidien.
- Fréquence de réétalonnage pratiquée.

## Sources

- [Renishaw — Process setting](https://www.renishaw.com/en/process-setting--14158) : mesure d’outil et de pièce, jusqu’à 10 fois plus rapide. Consulté le 28 novembre 2026.
- [Renishaw — When do I probe?](https://www.renishaw.com/en/when-do-i-probe--12477) : niveaux de maîtrise du procédé. Consulté le 28 novembre 2026.
- [Renishaw — Machine tool probes for workpiece set-up and inspection](https://www.renishaw.com/en/machine-tool-probes-for-workpiece-set-up-and-inspection--6075) : avantages du palpage. Consulté le 28 novembre 2026.
- [Renishaw — Livre blanc TE500 : réglage d’outil et détection de bris (PDF)](https://www.renishaw.com/resourcecentre/download/white-paper-te500-tool-setting-and-broken-tool-detection--140170?userLanguage=en) : limites du préréglage hors machine, fréquence des contrôles de bris. Consulté le 28 novembre 2026.
- [HEIDENHAIN — iTNC 530, cycles de palpage (manuel, PDF)](https://content.heidenhain.de/doku/tnc_guide/pdf_files/iTNC530/34049x-neu/en/tchprobe.pdf) : étalonner à la mise en service, après bris ou échange du stylet, après un changement d’avance de palpage ; longueur et rayon « effectifs » sur bague étalon. Consulté le 28 novembre 2026.

=== en
A **workpiece probe** (in the spindle) and a **tool setter** (on the table) replace manual measurements with programmed cycles: fewer typing errors, faster setups, and broken tools caught before they ruin a batch. But a probe is only as good as its calibration: badly calibrated, it gives wrong offsets with great confidence. This guide covers what each device measures, calibration, common cycles and program integration.

## Module 1 — What each device measures

| Device | Measures | Used for |
|---|---|---|
| **Tool setter** (contact or laser) | Length from the spindle gauge line; diameter while spinning | Length and radius offsets; breakage detection |
| **Workpiece probe** | Position of a datum, orientation, stock size | Work offset (`G54`…), rotation, stock check |

Renishaw states that automated probing setup can be **up to 10 times faster** than manual methods, and above all repeatable from one operator to the next.

### The four levels of process control (Renishaw)

1. **Process foundation**: stable conditions (machine in good shape, checked) before machining.
2. **Process setting**: part position, tool sizes, offsets, so the first part is good.
3. **In-process control**: tool wear and thermal drift compensated during cutting.
4. **Post-process monitoring**: checking the process and part against specs (often off the machine).

## Module 2 — Calibration

The probe does not trigger at the exact geometric contact of the ball: there is **pre-travel** that depends on the stylus, direction and probing speed. Calibration measures an **effective ball radius**, and the probe’s effective length.

> [!EXAMPLE] **Effective radius on a ring gauge** (illustrative values).
> - Ring gauge: **50.000 mm** dia. Nominal ball: 4 mm dia.
> - The cycle probes two opposite sides; the distance between ball-centre positions at trigger is **46.020 mm**.
> - Effective ball diameter = 50.000 − 46.020 = **3.980 mm**, i.e. an effective radius of **1.990 mm** (not 2.000).
> Without calibration, every bore measured would be 0.020 mm off on diameter.

> [!WARN] Recalibrate after **every stylus change**, after a crash, and at the same probing speed used in production.

Also calibrate probe **length** (on a known tool or reference surface) and stylus **centring** relative to the spindle axis.

## Module 3 — Common cycles

| Cycle | Finds | Use |
|---|---|---|
| Single surface (Z or X/Y) | One face | Top of part, one side |
| Inside or outside corner | X and Y of a corner | Datum on a square blank |
| Bore or boss | Centre and diameter | Datum on a reference hole |
| Pocket or web | Centre and width | Datum at the centre of a blank |
| Angle on a face | Rotation | Rotation correction (`G68` or coordinate rotation, depending on control) |

> [!EXAMPLE] **Bore centre.** X contacts at 45.012 and 95.004 → X centre = (45.012 + 95.004) ÷ 2 = **70.008 mm**. The same in Y gives the centre; the cycle writes the result into the chosen offset. See [[work-offsets]].

## Module 4 — Tool setter and breakage detection

- **Automatic length** for every new tool: no more typing errors.
- **Diameter while spinning** for end mills that must hold a contour size.
- **Breakage check** after fragile tools (small drills, taps, small end mills): a few seconds of cycle against a lost batch.

Renishaw’s TE500 white paper explains the limits of **off-machine presetting**: it frees the spindle, but cannot see runout once the tool is clamped, nor spindle thermal growth. The two approaches often complement each other: off-machine presetting for time, on-machine checks for verification.

## Module 5 — Building it into the program

1. **Tool setter first**: automatic lengths, breakage check on small tools.
2. **Workpiece probe**: corner, bore or top-of-part cycle at program start to set the datum.
3. **In-cycle measurement** on critical sizes, with automatic wear correction if the control supports it.
4. **Tolerance limits** in the cycle: stop if the error exceeds a value, rather than correcting blindly.

> [!TIP] Automatic wear correction should always have a cap. A huge error signals a problem (broken tool, wrong part), not wear.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Never calibrating the probe | Every measurement carries the error | Calibrate after every stylus change |
| Probing a dirty surface | Chip = position error | Blow off, wipe |
| Calibrating at one speed, probing at another | Different pre-travel | Same speed |
| Wear correction with no cap | One bad part propagates | Tolerance limit and stop |
| Measuring tools off-machine only | Runout and growth ignored | On-machine check of critical tools |

## Checklist

- [ ] Probe calibrated after every stylus change
- [ ] Control probing cycles enabled (option)
- [ ] Breakage check on fragile tools and small drills
- [ ] Probed datum verified on the first part
- [ ] Tolerance limits set in measuring cycles

## FAQ

### Tool setter or off-machine presetter?
Off-machine presetting frees the spindle but cannot see runout, clamping, or spindle thermal effects; an on-machine setter can.

### How often to check for breakage?
Based on the shop’s history: more often for small tools and those that break most. The TE500 white paper discusses this trade-off between cycle time and risk.

### Does the probe replace metrology?
No. It measures with the machine, so with the machine’s own errors. The finished part is also checked off the machine; see [[measuring-inspection]].

## For Michaël to review

- Probes and tool setters installed on our machines.
- Probing cycles used day to day.
- Recalibration frequency in practice.

## Sources

- [Renishaw — Process setting](https://www.renishaw.com/en/process-setting--14158): tool and workpiece measurement, up to 10 times faster. Consulted November 28, 2026.
- [Renishaw — When do I probe?](https://www.renishaw.com/en/when-do-i-probe--12477): levels of process control. Consulted November 28, 2026.
- [Renishaw — Machine tool probes for workpiece set-up and inspection](https://www.renishaw.com/en/machine-tool-probes-for-workpiece-set-up-and-inspection--6075): probing benefits. Consulted November 28, 2026.
- [Renishaw — TE500 white paper: tool setting and broken tool detection (PDF)](https://www.renishaw.com/resourcecentre/download/white-paper-te500-tool-setting-and-broken-tool-detection--140170?userLanguage=en): limits of off-machine presetting, breakage check frequency. Consulted November 28, 2026.
- [HEIDENHAIN — iTNC 530 touch probe cycles (manual, PDF)](https://content.heidenhain.de/doku/tnc_guide/pdf_files/iTNC530/34049x-neu/en/tchprobe.pdf): calibrate at commissioning, after stylus breakage or exchange, after a probing feed-rate change; “effective” length and radius on a ring gauge. Consulted November 28, 2026.
