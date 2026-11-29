---
id: thc-hunting
hub: troubleshooting
order: 20
nav: THC qui oscille ou plonge | THC hunting and diving
kicker: Dépannage · plasma | Troubleshooting · plasma
level: intermediaire
schema: HowTo
tags: thc, torch height control, arc voltage, hunting, diving, anti-dive, corner hold, voids, ihs, ohmic, float switch, tip volts, mach4, firecontrol, qtplasmac
related: cut-charts, plasma-troubleshooting, torchmate-avid, linuxcnc
fr_slug: depannage-thc-oscille-plonge
en_slug: thc-hunting-diving-troubleshooting
fr_title: Dépannage du contrôle de hauteur (THC) : torche qui oscille, plonge ou monte
en_title: Torch height control (THC) troubleshooting: hunting, diving or climbing torch
fr_desc: Pourquoi le THC « chasse », plonge dans les coins ou au-dessus des vides, ou fait monter la torche : tension d’arc, anti-plongée, délai d’activation, consommables usés, mise à la masse. Méthode de diagnostic pas à pas.
en_desc: Why the THC hunts, dives in corners or over voids, or lifts the torch: arc voltage, anti-dive, activation delay, worn consumables, grounding. A step-by-step diagnostic method.
reviewed: 2026-11-28
---
=== fr
Le contrôle de hauteur (THC) maintient une **tension d’arc** constante. Comme la tension augmente avec la longueur d’arc, il monte ou descend la torche pour garder la consigne. C’est donc une mesure **indirecte** de la hauteur : tout ce qui change la tension sans changer la hauteur trompe le THC. Avid CNC résume les cas typiques : entrées et sorties, coins serrés, petits trous, passage au-dessus de vides. Ce guide relie chaque symptôme à sa cause, chiffre les réglages d’anti-plongée et propose une méthode d’essai dans l’ordre.

## Module 1 — Symptôme → cause → correctif

| Symptôme | Cause probable | Correctif |
|---|---|---|
| La torche plonge dans les coins | La machine ralentit, la tension monte, le THC descend | Anti-plongée sur la vitesse (*velocity anti-dive / corner hold*) |
| Plongée au-dessus d’une pièce déjà coupée (vide) | Plus de métal sous la torche, la tension grimpe | Anti-plongée sur variation de tension (*void sensing*), ordre de coupe, éviter de recouper au-dessus des vides |
| Oscillation continue (*hunting*) | Gain du THC trop élevé, bruit électrique, consigne instable | Réduire le gain, vérifier masse et câblage, filtrage selon le fabricant |
| Torche qui monte peu à peu en cours de coupe | Consommables usés (la tension augmente avec l’usure), consigne trop haute | Changer électrode et buse ; revenir à la charte |
| Torche qui frotte la tôle | Consigne trop basse, tôle gondolée, THC trop lent | Revenir à la tension de la charte, réglage plus réactif |
| Plongée à l’entrée | THC activé pendant que la vitesse s’établit | Délai d’activation après le perçage (*THC delay*) |
| Comportement erratique partout | Mauvaise mise à la masse, câble endommagé, interférences HF | Masse directe sur la table et la tôle, câbles séparés, procédure du fabricant |

## Module 2 — Les réglages d’anti-plongée, chiffrés

Dans QtPlasmaC (LinuxCNC), la documentation décrit trois réglages clés :

- **Activation** : le THC ne s’active qu’une fois la vitesse à 99,9 % de la vitesse de coupe, puis après le *THC Delay*, pour laisser la tension se stabiliser.
- **VAD Threshold** (anti-plongée sur la vitesse) : pourcentage de la vitesse de coupe sous lequel le THC est bloqué. Il reste bloqué jusqu’au retour à 99,9 % de la vitesse.
- **Void Slope** (anti-plongée sur vide) : variation de tension par seconde qui bloque le THC. Viser la valeur la plus basse possible sans déclenchement intempestif.

> [!EXAMPLE] **Coupe à 2 540 mm/min, VAD Threshold à 90 %** (valeurs d’illustration).
> - Le THC se bloque dès que la vitesse descend sous 2 540 × 0,90 = **2 286 mm/min**, donc dans chaque coin qui ralentit plus de 10 %.
> - Avec un seuil de 70 %, il ne se bloque que sous 1 778 mm/min : les coins moyens restent sous THC et la torche peut plonger.
> - Le THC reprend seulement quand la machine revient à 2 537 mm/min (99,9 %).

> [!EXAMPLE] **Dérive avec l’usure** (valeurs d’illustration). Les ordres de grandeur publiés vont d’environ 0,1 mm par volt (documentation LinuxCNC) à environ 0,25 mm par volt (manuel du THC-2 de Hypertherm : 5 V ≈ 1,3 mm) ; la valeur réelle dépend du procédé. Si la tension réelle monte de 5 V avec l’usure de l’électrode, une consigne fixe ne compense pas : la torche finit **environ 0,5 à 1,3 mm plus haute** que prévu, ce qui élargit le kerf et augmente le biseau. QtPlasmaC propose *Auto Volts* : la tension réelle est échantillonnée à la fin du délai et sert de consigne.

## Module 3 — Méthode de diagnostic

1. **Revenir à la base** : consommables neufs, charte de la source plasma (courant, hauteur, tension, vitesse) ; voir [[cut-charts]].
2. **Vérifier le palpage initial (IHS)** : la hauteur de perçage dépend d’un bon palpage (ohmique ou flottant).
3. **Couper une ligne droite** sur une tôle plate avec THC actif : si ça oscille déjà, le problème est le réglage ou l’électrique.
4. **Ajouter des coins et des petits trous** : si ça plonge seulement là, c’est l’anti-plongée.
5. **Couper au-dessus d’une rainure déjà coupée** : teste la détection de vide.
6. **Lire le journal** si la commande en a un (Mach4 chez Avid, QtPlasmaC) et marquer les endroits problématiques.

> [!TIP] Bloquez le THC sur les **petits trous** et les petits détails : la vitesse n’y est jamais stable. SheetCam peut le faire par règles de trajet (voir [[torchmate-avid]]), QtPlasmaC par paramètres de trou ou par code G (voir [[linuxcnc]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Monter le gain pour « suivre » la tôle | Oscillation | Baisser le gain ; corriger la planéité ou la masse |
| Garder la même consigne de l’électrode neuve à usée | Hauteur qui dérive | Changer les consommables ou utiliser une tension échantillonnée |
| THC actif sur tout le programme | Plongées aux trous et aux coins | Anti-plongée + THC bloqué sur petits trous |
| Seuil d’anti-plongée trop bas | Plongée dans les coins moyens | Remonter le seuil (ex. 90 %) et tester |
| Diviseur de tension mal configuré | Lecture fausse, THC incohérent | Vérifier le diviseur et l’étalonnage |

## Liste de vérification

- [ ] Consommables neufs et conformes à la charte
- [ ] Tension cible = charte (ajustée seulement après essai)
- [ ] Délai d’activation du THC après perçage réglé
- [ ] Anti-plongée active (vitesse et/ou vide)
- [ ] THC bloqué sur petits trous
- [ ] Masse vérifiée (table, tôle, source)

## FAQ

### Faut-il toujours utiliser le THC ?
Pas sur des pièces très petites ou des tôles minces et bien planes, où la hauteur fixe après palpage peut suffire. Sur de grandes tôles gondolées, oui.

### Ma tension affichée n’est pas celle de la charte : erreur ?
Pas forcément : diviseur, câblage et usure modifient la lecture. Ce qui compte, c’est la qualité de coupe et la hauteur réelle (vérifiez à la jauge).

## À valider en atelier (Michaël)

- Vos réglages d’anti-plongée par commande (FireControl, Mach4, QtPlasmaC) ; les seuils ci-dessus sont des illustrations.
- La hauteur réelle par volt sur vos torches (les 0,1 à 0,25 mm/V publiés sont des ordres de grandeur).
- Les cas de masse ou de HF déjà rencontrés.

## Sources

- [Avid CNC — Mach4 Plasma Users Guide (théorie et réglage du THC)](https://www.avidcnc.com/support/instructions/software/plasmaUsersGuide/), consulté le 28 novembre 2026.
- [Hypertherm — Torch height control for plasma cutting](https://www.hypertherm.com/resources/more-resources/articles/torch-height-control-for-plasma-cutting/), consulté le 28 novembre 2026.
- [LinuxCNC — QtPlasmaC documentation](https://linuxcnc.org/docs/stable/html/plasma/qtplasmac.html) : activation à 99,9 %, THC Delay, VAD Threshold, Void Slope, Auto Volts. Consulté le 28 novembre 2026.
- [LinuxCNC — Plasma Cutting Primer](https://linuxcnc.org/docs/stable/html/plasma/plasma-cnc-primer.html) : ≈ 1 V par 0,1 mm. Consulté le 28 novembre 2026.
- [Hypertherm — THC-2 Torch Height Control, manuel d’utilisation, p. 2-3 (reproduction ManualsDir)](https://www.manualsdir.com/manuals/772312/hypertherm-thc2-torch-height-control.html?page=31) : 5 V ≈ 0,050 po. Consulté le 28 novembre 2026.

=== en
Torch height control (THC) holds a constant **arc voltage**. Since voltage rises with arc length, it moves the torch up or down to keep the setpoint. It is therefore an **indirect** height measurement: anything that changes voltage without changing height fools the THC. Avid CNC sums up the typical cases: lead-ins and lead-outs, tight corners, small holes, crossing voids. This guide ties each symptom to its cause, puts numbers on anti-dive settings and gives a test method in order.

## Module 1 — Symptom → cause → fix

| Symptom | Likely cause | Fix |
|---|---|---|
| Torch dives in corners | Machine slows, voltage rises, THC goes down | Velocity anti-dive (corner hold) |
| Dives over an already-cut part (void) | No metal under the torch, voltage climbs | Voltage-change anti-dive (void sensing), cut order, avoid crossing voids |
| Constant oscillation (hunting) | THC gain too high, electrical noise, unstable setpoint | Lower gain, check ground and wiring, filtering per the manufacturer |
| Torch slowly climbs during the cut | Worn consumables (voltage rises with wear), setpoint too high | Replace electrode and nozzle; back to the chart |
| Torch drags on the plate | Setpoint too low, warped sheet, THC too slow | Back to chart voltage, more responsive tuning |
| Dive at the lead-in | THC active while speed builds | Activation delay after pierce (THC delay) |
| Erratic behaviour everywhere | Poor grounding, damaged cable, HF interference | Direct ground on table and plate, separated cables, manufacturer’s procedure |

## Module 2 — Anti-dive settings, with numbers

In QtPlasmaC (LinuxCNC), the documentation describes three key settings:

- **Activation**: the THC only activates once velocity reaches 99.9% of cut feed rate, then after the *THC Delay*, to let the voltage settle.
- **VAD Threshold** (velocity anti-dive): percentage of cut feed rate below which the THC is locked. It stays locked until velocity returns to 99.9%.
- **Void Slope** (void anti-dive): voltage change per second that locks the THC. Aim for the lowest value that does not false-trigger.

> [!EXAMPLE] **Cutting at 100 in/min, VAD Threshold at 90%** (illustrative values).
> - The THC locks as soon as velocity drops below 100 × 0.90 = **90 in/min**, so in every corner that slows more than 10%.
> - With a 70% threshold, it only locks below 70 in/min: medium corners stay under THC and the torch can dive.
> - The THC resumes only when the machine is back at 99.9 in/min (99.9%).

> [!EXAMPLE] **Drift with wear** (illustrative values). Published rules of thumb range from about 0.004 in per volt (LinuxCNC documentation) to about 0.010 in per volt (Hypertherm THC-2 manual: 5 V ≈ 0.050 in); the real value depends on the process. If actual voltage rises 5 V as the electrode wears, a fixed setpoint doesn’t compensate: the torch ends up **about 0.020 to 0.050 in higher** than intended, widening kerf and increasing bevel. QtPlasmaC offers *Auto Volts*: actual voltage is sampled at the end of the delay and used as the setpoint.

## Module 3 — Diagnostic method

1. **Back to basics**: new consumables, plasma source chart (current, height, voltage, speed); see [[cut-charts]].
2. **Check initial height sensing (IHS)**: pierce height depends on good sensing (ohmic or float).
3. **Cut a straight line** on a flat sheet with THC on: if it already oscillates, it’s tuning or electrical.
4. **Add corners and small holes**: if it only dives there, it’s anti-dive.
5. **Cut across an already-cut slot**: tests void detection.
6. **Read the log** if the control has one (Mach4 at Avid, QtPlasmaC) and mark problem spots.

> [!TIP] Inhibit THC on **small holes** and small details: speed is never stable there. SheetCam can do it with path rules (see [[torchmate-avid]]), QtPlasmaC with hole settings or G-code (see [[linuxcnc]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Raising gain to “follow” the sheet | Oscillation | Lower gain; fix flatness or ground |
| Same setpoint from new to worn electrode | Height drifts | Replace consumables or use sampled voltage |
| THC active for the whole program | Dives at holes and corners | Anti-dive + THC inhibited on small holes |
| Anti-dive threshold too low | Dives in medium corners | Raise threshold (e.g. 90%) and test |
| Voltage divider misconfigured | Wrong reading, inconsistent THC | Check divider and calibration |

## Checklist

- [ ] New consumables matching the chart
- [ ] Target voltage = chart (adjusted only after testing)
- [ ] THC activation delay after pierce set
- [ ] Anti-dive enabled (velocity and/or void)
- [ ] THC inhibited on small holes
- [ ] Ground checked (table, plate, power source)

## FAQ

### Should THC always be used?
Not on very small parts or thin, flat sheets, where fixed height after sensing can be enough. On large warped sheets, yes.

### My displayed voltage isn’t the chart’s: is that wrong?
Not necessarily: divider, wiring and wear change the reading. What matters is cut quality and actual height (check with a gauge).

## For Michaël to review

- Your anti-dive settings per control (FireControl, Mach4, QtPlasmaC); the thresholds above are illustrations.
- Actual height per volt on your torches (the published 0.004 to 0.010 in/V are rules of thumb).
- Ground or HF cases you’ve run into.

## Sources

- [Avid CNC — Mach4 Plasma Users Guide (THC theory and tuning)](https://www.avidcnc.com/support/instructions/software/plasmaUsersGuide/), consulted November 28, 2026.
- [Hypertherm — Torch height control for plasma cutting](https://www.hypertherm.com/resources/more-resources/articles/torch-height-control-for-plasma-cutting/), consulted November 28, 2026.
- [LinuxCNC — QtPlasmaC documentation](https://linuxcnc.org/docs/stable/html/plasma/qtplasmac.html): activation at 99.9%, THC Delay, VAD Threshold, Void Slope, Auto Volts. Consulted November 28, 2026.
- [LinuxCNC — Plasma Cutting Primer](https://linuxcnc.org/docs/stable/html/plasma/plasma-cnc-primer.html): ≈ 1 V per 0.1 mm (0.004 in). Accessed November 28, 2026.
- [Hypertherm — THC-2 Torch Height Control user manual, p. 2-3 (ManualsDir copy)](https://www.manualsdir.com/manuals/772312/hypertherm-thc2-torch-height-control.html?page=31): 5 V ≈ 0.050 in. Accessed November 28, 2026.
