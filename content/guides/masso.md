---
id: masso
hub: software
group: control
order: 58
mono: Ms
nav: Masso G3 | Masso G3
kicker: Commande autonome · Masso | Standalone control · Masso
level: debutant
schema: HowTo
tags: masso, g3, g3 touch, pc-less, sans pc, standalone, routeur, plasma, dthc, laser, lightburn, lathe, mill, lua, wifi, usb
related: centroid-acorn, planetcnc, cnc-router, plasma-cutting
fr_slug: masso-g3-commande-sans-pc
en_slug: masso-g3-pc-less-controller
fr_title: Masso G3 : la commande CNC sans PC pour routeur, plasma, laser et petits tours
en_title: Masso G3: the PC-less CNC controller for routers, plasma, laser and small lathes
fr_desc: Ce que fait la commande autonome Masso G3 et G3 Touch : écran tactile 15 po, chargement par clé USB, 24 V c.c., fraiseuse et routeur jusqu’à 5 axes, tour X/Z, plasma avec DTHC et laser ; démarche de mise en service.
en_desc: What the standalone Masso G3 and G3 Touch controllers do: 15-inch touchscreen, USB loading, 24 VDC, mill/router up to 5 axes, X/Z lathe, plasma with DTHC and laser; commissioning steps.
reviewed: 2026-11-28
---
=== fr
La **Masso G3** est une commande CNC **autonome** : matériel et logiciel intégrés, sans PC à maintenir, sans pilotes ni carte de mouvement. Le modèle actuel, la **G3 Touch**, ajoute un écran tactile industriel de 15 pouces, un arrêt d’urgence et deux boutons. Elle vise les routeurs, tables plasma, lasers de gravure, fraiseuses et petits tours d’atelier, souvent en rétrofit. Ce guide couvre le matériel, les niveaux logiciels, la mise en service dans l’ordre recommandé par Masso et le calibrage des axes.

## Module 1 — Le matériel (selon Masso)

| Élément | Masso G3 Touch (modèle actuel) | Masso G3 VGA (obsolète, toujours supporté) |
|---|---|---|
| Écran | 15 po tactile capacitif, 1024 × 768 | Sortie VGA vers un écran externe |
| Commandes | Tactile, arrêt d’urgence intégré, boutons marche et arrêt de cycle | Clavier et souris USB |
| Alimentation | 24 V c.c. (23 à 25 V), au moins 1,5 A | 12 à 25 V c.c., au moins 1,5 A |
| Montage | Trous VESA à l’arrière | Rail DIN 35 mm |

Communs à tous les modèles :

| Élément | Valeur |
|---|---|
| Axes | Fraiseuse/routeur : 5 axes ; tour : X et Z |
| Entrées | 24, isolées optiquement, 5 à 24 V |
| Sorties | 18 sorties TTL, 5 V à 5 mA (source seulement) |
| Signaux moteurs | Pas et direction, vers variateurs pas à pas ou servo externes |
| USB | 4 ports USB-A |
| Connectivité | Wi-Fi de série (MASSO Link, myWorkshop, application mobile) |
| Refroidissement | Sans ventilateur ni filtre |

> [!WARN] Les sorties TTL fournissent 5 mA : assez pour un relais statique ou le module relais Masso, jamais pour une charge directe (bobine de contacteur, solénoïde, torche).

## Module 2 — Les niveaux logiciels

Les trois niveaux tournent sur le même matériel ; on monte de niveau par simple mise à niveau dans myWorkshop.

| Fonction | Core | Advanced | Professional |
|---|---|---|---|
| 3 et 5 axes, origines, palpage, conversationnel | ✓ | ✓ | ✓ |
| Contrôle de broche (VFD, PWM, STEP), laser de gravure | ✓ | ✓ | ✓ |
| Plasma avec DTHC (multi-tête plasma seulement) | ✓ | ✓ | ✓ |
| **Compensation de rayon d’outil** | – | ✓ | ✓ |
| Changeur d’outils automatique, arrosage, lubrification | – | ✓ | ✓ |
| Marche à vide, saut à la ligne, multi-tête complet | – | ✓ | ✓ |
| Scripts Lua | – | – | ✓ |

> [!NOTE] La compensation de rayon (`G41`/`G42`) n’est pas dans le niveau Core. Si votre FAO sort des parcours compensés à la commande, il faut le niveau Advanced, ou sortir les parcours compensés dans la FAO. Voir [[post-processors]].

## Module 3 — Mise en service, dans l’ordre

Le guide de démarrage Masso insiste sur l’ordre : certains réglages dépendent des précédents.

1. **Alimentation** avec un fusible de 1 A sur l’alimentation de la Masso (un court-circuit sur les bornes auxiliaires peut détruire la carte).
2. **Logiciel** téléchargé depuis myWorkshop, chargé au démarrage. **Changez le mot de passe par défaut.**
3. **Arrêt d’urgence** : obligatoire, la Masso ne fonctionne pas sans. Le circuit d’arrêt doit couper lui-même les variateurs et la source plasma ; l’entrée Masso ne fait que signaler l’arrêt.
4. **Câblage et réglage des axes** (distance par tour, impulsions par tour, vitesse maximale, accélération, limites, jeu jusqu’à 10 mm).
5. **Limites logicielles** : la Masso ne bouge pas un axe dont les limites mini et maxi sont à zéro ; c’est l’erreur la plus fréquente.
6. **Référencement** : un capteur par axe, y compris les axes asservis d’un portique.
7. **Palpage** (plaque, palpeur ou mesureur d’outil) et origines pièce.
8. **Post Masso** dans la FAO, essai à vide.

> [!WARN] À l’arrêt d’urgence, les axes décélèrent au lieu de s’arrêter net. Pour un arrêt immédiat, faites passer l’activation des variateurs par un relais d’arrêt d’urgence.

## Module 4 — Calibrer un axe

Deux valeurs par axe : **distance par tour** de moteur et **impulsions par tour** (réglées sur le variateur).

> [!EXAMPLE] **Calcul et correction** (valeurs illustratives).
> - **Vis à billes au pas de 5 mm**, en direct, variateur à 1 600 impulsions par tour : distance par tour = 5 mm, soit 320 impulsions par mm.
> - **Crémaillère module 1,5, pignon de 20 dents**, réduction 3:1 par courroie : diamètre primitif 30 mm, π × 30 ≈ 94,25 mm par tour de pignon, ÷ 3 ≈ **31,42 mm** par tour de moteur.
> - **Correction après mesure** : on commande 500 mm, on mesure 497,5 mm au ruban étalonné ou à la règle. Nouvelle distance par tour = 5 × 497,5 ÷ 500 = **4,975 mm**.
> Mesurez sur la plus grande distance possible : l’erreur de lecture pèse moins.

## Module 5 — Plasma et laser

- Masso **n’a pas de contrôle de hauteur intégré** : le module **DTHC** (option) lit la tension d’arc et maintient la hauteur ; la tension de coupe se règle dans le G-code et dans l’onglet Plasma.
- Avec le logiciel version 5 et `G200`, chaque `M3` fait automatiquement le palpage, la montée à la hauteur de perçage, le perçage et la descente à la hauteur de coupe.
- Le **saut à la ligne** en plasma revient au dernier `M5` pour toujours repartir avec un perçage complet.
- Plasma On/Off sur une sortie TTL, **par le module relais**. Masso publie un exemple de câblage pour les Hypertherm Powermax 45, 65 et 85.

Pour les réglages de coupe, voir [[plasma-cutting]] et [[thc-hunting]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Limites logicielles laissées à zéro | L’axe ne bouge pas | Grandes valeurs temporaires, puis vraies limites |
| Arrêt d’urgence seulement sur l’entrée Masso | Variateurs et torche toujours alimentés | Circuit d’arrêt qui coupe les variateurs et la source |
| Post générique | Codes de torche ou d’outil faux | Post Masso |
| Compensation de rayon en niveau Core | Fonction refusée | Niveau Advanced ou parcours compensé en FAO |
| Sortie TTL sur une charge directe | Sortie détruite | Module relais |
| Pas de sauvegarde avant mise à jour | Réglages perdus | Save & Load Settings |
| Pendentif tiers | Comportement erratique | Pendentif MPG Masso seulement (pas d’USB) |

## Liste de vérification

- [ ] Fusible de 1 A sur l’alimentation
- [ ] Niveau logiciel adapté (compensation, changeur, Lua)
- [ ] Mot de passe par défaut changé
- [ ] Arrêt d’urgence câblé pour couper variateurs et source plasma, testé
- [ ] Limites logicielles et référencement réglés
- [ ] Axes calibrés sur une distance mesurée
- [ ] Post Masso sélectionné ; codes M de torche ou de laser vérifiés
- [ ] Sauvegarde des réglages faite

## FAQ

### Pourquoi une commande sans PC ?
Moins de pannes liées au PC (mises à jour, pilotes, virus) et une mise en service plus simple. En contrepartie, l’écosystème (pendentif, modules, post) est propre à Masso.

### Masso ou Acorn ?
Masso est autonome ; [[centroid-acorn]] utilise un PC avec CNC12. Pour une carte PC très flexible, voir aussi [[planetcnc]].

### Masso convient-elle à une table plasma ?
Oui, avec le module DTHC ; le plasma avec DTHC est inclus dès le niveau Core.

## À valider en atelier (Michaël)

- Retour d’expérience sur une Masso en plasma ou routeur.
- Niveau logiciel conseillé par procédé.

## Sources

- [MASSO — G3 et G3 Touch](https://www.masso.com.au/masso-controllers/) : écran 15 po, clé USB, 24 V c.c., sans ventilateur, autonome. Consulté le 28 novembre 2026.
- [MASSO Documentation — G3 Series, modèles](https://docs.masso.com.au/MASSO_FAQ/masso_g3_series) : G3 Touch et G3 VGA (obsolète), alimentation, 5 axes, entrées et sorties, Wi-Fi, consulté le 28 novembre 2026.
- [MASSO Documentation — Controller Portfolio, Specifications](https://docs.masso.com.au/controller-portfolio-specifications) : niveaux Core, Advanced et Professional, consulté le 28 novembre 2026.
- [MASSO Documentation — Plasma Quick Start](https://docs.masso.com.au/quick-start-guides/setup-masso-plasma) : ordre de mise en service, fusible, arrêt d’urgence, limites logicielles, `G200`, DTHC, saut à la ligne, consulté le 28 novembre 2026.
- [BuildYourCNC (revendeur) — Masso G3 Touch](https://buildyourcnc.com/products/masso-g3-touch) : autonome sans PC, écran 15 po, 24 entrées isolées, 18 sorties. Consulté le 28 novembre 2026.

=== en
The **Masso G3** is a **standalone** CNC control: integrated hardware and software, no PC to maintain, no drivers or motion card. The current model, the **G3 Touch**, adds a 15-inch industrial touchscreen, an E-stop and two buttons. It targets routers, plasma tables, engraving lasers, mills and small shop lathes, often as a retrofit. This guide covers the hardware, software levels, commissioning in the order Masso recommends, and axis calibration.

## Module 1 — Hardware (per Masso)

| Item | Masso G3 Touch (current model) | Masso G3 VGA (obsolete, still supported) |
|---|---|---|
| Screen | 15 in capacitive touch, 1024 × 768 | VGA output to an external monitor |
| Controls | Touch, built-in E-stop, cycle start and stop buttons | USB keyboard and mouse |
| Power | 24 VDC (23 to 25 V), at least 1.5 A | 12 to 25 VDC, at least 1.5 A |
| Mounting | Rear VESA holes | 35 mm DIN rail |

Shared by all models:

| Item | Value |
|---|---|
| Axes | Mill/router: 5 axes; lathe: X and Z |
| Inputs | 24, optically isolated, 5 to 24 V |
| Outputs | 18 TTL outputs, 5 V at 5 mA (source only) |
| Motor signals | Step and direction, to external stepper or servo drives |
| USB | 4 USB-A ports |
| Connectivity | Wi-Fi as standard (MASSO Link, myWorkshop, phone app) |
| Cooling | No fans or filters |

> [!WARN] TTL outputs supply 5 mA: enough for a solid-state relay or the Masso relay module, never for a direct load (contactor coil, solenoid, torch).

## Module 2 — Software levels

All three levels run on the same hardware; you move up with a software upgrade in myWorkshop.

| Feature | Core | Advanced | Professional |
|---|---|---|---|
| 3- and 5-axis, offsets, probing, conversational | ✓ | ✓ | ✓ |
| Spindle control (VFD, PWM, STEP), engraving laser | ✓ | ✓ | ✓ |
| Plasma with DTHC (plasma-only multi-head) | ✓ | ✓ | ✓ |
| **Cutter compensation** | – | ✓ | ✓ |
| Automatic tool changer, coolant, lubrication | – | ✓ | ✓ |
| Dry run, jump to line, full multi-head | – | ✓ | ✓ |
| Lua scripting | – | – | ✓ |

> [!NOTE] Cutter compensation (`G41`/`G42`) is not in Core. If your CAM outputs control-compensated toolpaths, you need Advanced, or output compensated toolpaths from CAM. See [[post-processors]].

## Module 3 — Commissioning, in order

Masso’s quick-start guide stresses the order: some settings depend on earlier ones.

1. **Power** with a 1 A fuse on the Masso supply (a short on the auxiliary terminals can destroy the board).
2. **Software** downloaded from myWorkshop, loaded at power-up. **Change the default password.**
3. **E-stop**: mandatory, Masso won’t run without it. The E-stop circuit itself must cut the drives and the plasma source; the Masso input only signals the stop.
4. **Axis wiring and settings** (distance per rev, pulses per rev, max feed, acceleration, limits, backlash up to 10 mm).
5. **Soft limits**: Masso won’t move an axis whose min and max limits are zero; it is the most common mistake.
6. **Homing**: one sensor per axis, including slaved gantry axes.
7. **Probing** (plate, probe or tool setter) and work offsets.
8. **Masso post** in CAM, dry run.

> [!WARN] On E-stop, axes decelerate rather than stopping dead. For an immediate stop, route drive enable through an E-stop relay.

## Module 4 — Calibrating an axis

Two values per axis: motor **distance per revolution** and **pulses per revolution** (set on the drive).

> [!EXAMPLE] **Calculation and correction** (illustrative values).
> - **5 mm pitch ball screw**, direct drive, drive at 1,600 pulses per rev: distance per rev = 5 mm, i.e. 320 pulses per mm.
> - **Module 1.5 rack, 20-tooth pinion**, 3:1 belt reduction: 30 mm pitch diameter, π × 30 ≈ 94.25 mm per pinion rev, ÷ 3 ≈ **31.42 mm** per motor rev.
> - **Correction after measuring**: command 500 mm, measure 497.5 mm with a calibrated tape or rule. New distance per rev = 5 × 497.5 ÷ 500 = **4.975 mm**.
> Measure over the longest distance you can: reading error weighs less.

## Module 5 — Plasma and laser

- Masso **has no built-in height control**: the optional **DTHC** module reads arc voltage and holds height; cut voltage is set in G-code and in the Plasma tab.
- With version 5 software and `G200`, each `M3` automatically touches off, moves to pierce height, pierces and drops to cut height.
- **Jump to line** on plasma goes back to the last `M5` so the torch always restarts with a full pierce.
- Plasma On/Off on a TTL output, **through the relay module**. Masso publishes a wiring example for Hypertherm Powermax 45, 65 and 85.

For cut settings, see [[plasma-cutting]] and [[thc-hunting]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Soft limits left at zero | Axis won’t move | Large temporary values, then real limits |
| E-stop only on the Masso input | Drives and torch still powered | E-stop circuit that cuts drives and source |
| Generic post | Wrong torch or tool codes | Masso post |
| Cutter comp on Core | Feature refused | Advanced level or CAM-compensated path |
| TTL output on a direct load | Output destroyed | Relay module |
| No backup before an update | Settings lost | Save & Load Settings |
| Third-party pendant | Erratic behaviour | Masso MPG pendant only (no USB) |

## Checklist

- [ ] 1 A fuse on the supply
- [ ] Software level suits the job (cutter comp, tool changer, Lua)
- [ ] Default password changed
- [ ] E-stop wired to cut drives and plasma source, tested
- [ ] Soft limits and homing set
- [ ] Axes calibrated over a measured distance
- [ ] Masso post selected; torch or laser M-codes checked
- [ ] Settings backed up

## FAQ

### Why a PC-less control?
Fewer PC-related failures (updates, drivers, viruses) and simpler commissioning. The trade-off: the ecosystem (pendant, modules, post) is Masso-specific.

### Masso or Acorn?
Masso is standalone; [[centroid-acorn]] uses a PC running CNC12. For a very flexible PC-based board, see also [[planetcnc]].

### Is Masso suitable for a plasma table?
Yes, with the DTHC module; plasma with DTHC is included from the Core level.

## For Michaël to review

- Hands-on feedback on a Masso for plasma or router.
- Recommended software level per process.

## Sources

- [MASSO — G3 and G3 Touch](https://www.masso.com.au/masso-controllers/): 15 in screen, USB stick, 24 VDC, fanless, standalone. Consulted November 28, 2026.
- [MASSO Documentation — G3 Series, models](https://docs.masso.com.au/MASSO_FAQ/masso_g3_series): G3 Touch and G3 VGA (obsolete), power, 5 axes, inputs and outputs, Wi-Fi, consulted November 28, 2026.
- [MASSO Documentation — Controller Portfolio, Specifications](https://docs.masso.com.au/controller-portfolio-specifications): Core, Advanced and Professional levels, consulted November 28, 2026.
- [MASSO Documentation — Plasma Quick Start](https://docs.masso.com.au/quick-start-guides/setup-masso-plasma): commissioning order, fuse, E-stop, soft limits, `G200`, DTHC, jump to line, consulted November 28, 2026.
- [BuildYourCNC (reseller) — Masso G3 Touch](https://buildyourcnc.com/products/masso-g3-touch): standalone with no PC, 15 in screen, 24 isolated inputs, 18 outputs. Consulted November 28, 2026.
