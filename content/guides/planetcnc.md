---
id: planetcnc
hub: software
group: control
order: 60
mono: Pl
nav: PlanetCNC TNG | PlanetCNC TNG
kicker: Commande PC · PlanetCNC | PC control · PlanetCNC
level: intermediaire
schema: HowTo
tags: planetcnc, tng, mk3, mk3/9, mk3/4, usb, ethernet, step dir, licence, license, breakout board, parallel port, routeur, mill, lathe, plasma
related: centroid-acorn, masso, mach, linuxcnc
fr_slug: planetcnc-tng-mk3
en_slug: planetcnc-tng-mk3
fr_title: PlanetCNC TNG et contrôleurs Mk3 : remplacer le port parallèle et piloter jusqu’à 9 axes
en_title: PlanetCNC TNG and Mk3 controllers: replacing the parallel port and driving up to 9 axes
fr_desc: Le contrôleur PlanetCNC Mk3/9 (USB ou Ethernet, 9 axes pas/direction) et le logiciel TNG : licence obligatoire, limite de 25 mouvements sans licence, démarche de mise en service et pièges.
en_desc: The PlanetCNC Mk3/9 controller (USB or Ethernet, 9 step/direction axes) and TNG software: licence required, 25-move limit without one, commissioning steps and pitfalls.
reviewed: 2026-11-28
---
=== fr
**PlanetCNC** fabrique des contrôleurs de mouvement qui relient un PC aux variateurs pas/direction par **USB ou Ethernet**, et le logiciel **TNG** qui les pilote. Le contrôleur génère lui-même les impulsions : le PC ne fait qu’envoyer le programme et afficher l’état. C’est un remplacement courant pour une vieille carte à port parallèle sur un routeur, une fraiseuse ou une table plasma. Ce guide présente le matériel, la mise en service pas à pas, le calcul des pas par unité et des vitesses maximales, et les pièges classiques.

## Module 1 — Le matériel (contrôleur Mk3, selon PlanetCNC)

| Élément | Contrôleur Mk3 (9 axes) |
|---|---|
| Liaison au PC | USB ou Ethernet |
| Axes | Jusqu’à 9, pas à pas ou servos (pas/direction) |
| Fréquence de pas max | 110 kHz (impulsion 25 µs) |
| Sorties | 8 sorties numériques, dont 3 PWM (10 Hz à 500 kHz) et 3 pour servos RC ; cartes d’extension |
| Entrées | 8 entrées de fins de course, 8 entrées numériques filtrées, 2 analogiques |
| Fonctions | Prise d’origine, changement d’outil, capteur de longueur d’outil, palpeur, limites logicielles, axes esclaves, compensation de jeu, codeur de broche, manivelle (MPG) |
| Licence | **Obligatoire** : sans licence, limité à 25 mouvements |

La gamme compte aussi des versions 4 axes et des variantes avec variateurs intégrés ; vérifiez le modèle exact avant d’acheter.

> [!NOTE] TNG ne fonctionne qu’avec des contrôleurs PlanetCNC, et le contrôleur demande une **licence** pour usiner de vraies pièces. Prévoyez-la dans le budget, et ne cherchez pas une panne quand la machine s’arrête après 25 mouvements.

## Module 2 — Mise en service

1. **Installer TNG** (Windows, Linux 64 bits, Mac Intel, Raspberry Pi 3 et 4 selon PlanetCNC) et brancher le contrôleur en USB ou Ethernet.
2. **Activer la licence** sur le contrôleur.
3. **Câbler l’arrêt d’urgence** en premier, puis les fins de course et les variateurs.
4. **Régler chaque axe** : pas par unité, sens, vitesse et accélération maximales.
5. **Prise d’origine** et **limites logicielles**.
6. **Broche** : sortie PWM vers le variateur (0–10 V via un convertisseur) ou relais marche/arrêt ; Modbus selon la configuration.
7. **Post FAO** : post PlanetCNC s’il existe dans votre FAO, sinon un post de type Fanuc vérifié ligne par ligne.
8. **Essai à vide**, puis première coupe.

> [!TIP] En USB, branchez le contrôleur sur un port racine du PC, ou sur un concentrateur où il est seul : PlanetCNC indique qu’un autre appareil sur le même concentrateur peut perturber la communication. Un PC dédié, sans mises à jour en arrière-plan, évite bien des arrêts.

> [!WARN] Une sortie numérique de contrôleur ne pilote pas directement un contacteur, une électrovanne ou une torche. Passez par un relais ou une carte d’extension adaptée, et protégez les bobines (diode ou varistance).

## Module 3 — Pas par unité et vitesse maximale

> [!FORMULA] pas/mm = (pas moteur par tour × micro-pas) ÷ avance par tour (mm)  ·  vitesse max (mm/s) ≈ fréquence de pas max ÷ pas/mm

> [!EXAMPLE] **Vis à billes au pas de 5 mm, moteur 200 pas/tour, variateur à 10 micro-pas.**
> - Pas par tour = 200 × 10 = 2 000. Pas/mm = 2 000 ÷ 5 = **400**.
> - Limite du contrôleur : 110 000 ÷ 400 = 275 mm/s, soit **16 500 mm/min**.
> - Avec une crémaillère qui avance de 40 mm par tour : 2 000 ÷ 40 = 50 pas/mm ; la limite du contrôleur devient 2 200 mm/s, bien au-delà de ce que le moteur peut suivre.
> Sur une vis fine, c’est la fréquence de pas qui limite la vitesse ; sur une crémaillère, c’est le couple du moteur à haute vitesse. Réduisez les micro-pas si la fréquence limite la vitesse voulue.

> [!TIP] Vérifiez les pas par unité sur la plus longue distance possible, au comparateur ou à la règle : commander 300 mm et mesurer. Nouvelle valeur = ancienne × commandé ÷ mesuré.

## Module 4 — Plasma, routeur, fraiseuse

| Machine | Ce qui compte |
|---|---|
| Routeur | Broche PWM, capteur de longueur d’outil, palpeur de surface |
| Fraiseuse | Changement d’outil, compensation de jeu, codeur de broche pour le taraudage synchronisé |
| Plasma | Contrôle de hauteur : prévoir un THC externe compatible ou une autre commande dédiée ; voir [[firecontrol]] et [[linuxcnc]] |

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Licence non activée | Arrêt après 25 mouvements | Activer la licence |
| Charge branchée sur une sortie numérique | Sortie grillée | Relais ou carte d’extension |
| Micro-pas trop élevés | Vitesse plafonnée par la fréquence de pas | Calculer, réduire les micro-pas |
| Unités différentes entre FAO et TNG | Pièce à l’échelle 25,4 | Unités vérifiées, essai à vide |
| Arrêt d’urgence câblé en dernier | Premiers essais sans protection | Câbler l’arrêt d’urgence d’abord |
| Post non vérifié | Codes non reconnus | Programme court de test |

## Liste de vérification

- [ ] Licence active
- [ ] Arrêt d’urgence testé avant tout mouvement
- [ ] Pas par unité calculés puis vérifiés sur une distance mesurée
- [ ] Vitesse max compatible avec la fréquence de pas
- [ ] Prise d’origine et limites logicielles actives
- [ ] Sorties de puissance passées par relais
- [ ] Post vérifié sur un programme court

## FAQ

### Pourquoi remplacer un port parallèle ?
Les PC récents n’en ont plus, et avec un port parallèle la régularité des impulsions dépend du PC. Un contrôleur externe génère les impulsions lui-même.

### PlanetCNC, Acorn ou Masso ?
PlanetCNC et [[centroid-acorn]] utilisent un PC ; [[masso]] est autonome. PlanetCNC se distingue par le nombre d’axes (jusqu’à 9) et la liaison USB ou Ethernet.

### Puis-je garder Mach3 ?
Non : TNG est le logiciel de ces contrôleurs. Voir [[mach]] pour l’écosystème Mach.

## À valider en atelier (Michaël)

- Expérience avec un contrôleur PlanetCNC et post FAO utilisé.
- Câblage de la broche recommandé (PWM ou VFD Modbus).

## Sources

- [PlanetCNC — Contrôleur Mk3 (9 axes)](https://shop.planet-cnc.com/product/cnc-controller-mk39/) : USB/Ethernet, 9 axes, 110 kHz, sorties et entrées, licence requise, limite de 25 mouvements. Consulté le 28 novembre 2026.
- [PlanetCNC TNG — Introduction](https://cnc.zone/tng/introduction), consulté le 28 novembre 2026.
- [PlanetCNC — Licence du contrôleur](https://shop.planet-cnc.com/product/planetcnc-controller-license/), consulté le 28 novembre 2026.
- [LinuxCNC — StepConf et test de latence](https://linuxcnc.org/docs/stable/html/config/stepconf.html) : calcul des pas par unité ; avec un port parallèle, la cadence des pas dépend de la latence du PC. Consulté le 28 novembre 2026.

=== en
**PlanetCNC** makes motion controllers that connect a PC to step/direction drives over **USB or Ethernet**, and the **TNG** software that runs them. The controller generates the pulses itself: the PC only streams the program and shows status. It is a common replacement for an old parallel-port board on a router, mill or plasma table. This guide covers the hardware, step-by-step commissioning, steps-per-unit and top-speed arithmetic, and the classic traps.

## Module 1 — Hardware (Mk3 controller, per PlanetCNC)

| Item | Mk3 controller (9 axis) |
|---|---|
| PC link | USB or Ethernet |
| Axes | Up to 9, steppers or servos (step/direction) |
| Max step frequency | 110 kHz (25 µs pulse) |
| Outputs | 8 digital outputs, including 3 PWM (10 Hz to 500 kHz) and 3 for RC servos; add-on boards |
| Inputs | 8 limit inputs, 8 filtered digital inputs, 2 analog |
| Features | Homing, tool change, tool length sensor, probe, soft limits, slave axes, backlash compensation, spindle encoder, MPG pendant |
| Licence | **Required**: without it, limited to 25 moves |

The range also includes 4-axis versions and variants with built-in drives; check the exact model before buying.

> [!NOTE] TNG only works with PlanetCNC controllers, and the controller needs a **licence** to cut real parts. Budget for it, and do not hunt for a fault when the machine stops after 25 moves.

## Module 2 — Commissioning

1. **Install TNG** (Windows, 64-bit Linux, Intel Mac, Raspberry Pi 3 and 4 per PlanetCNC) and connect the controller by USB or Ethernet.
2. **Activate the licence** on the controller.
3. **Wire the E-stop** first, then limits and drives.
4. **Set each axis**: steps per unit, direction, max speed and acceleration.
5. **Homing** and **soft limits**.
6. **Spindle**: PWM output to the VFD (0–10 V through a converter) or on/off relay; Modbus depending on setup.
7. **CAM post**: PlanetCNC post if your CAM has one, otherwise a Fanuc-type post checked line by line.
8. **Dry run**, then first cut.

> [!TIP] On USB, plug the controller into a root port on the PC, or into a hub where it is alone: PlanetCNC notes that another device on the same hub can disturb communication. A dedicated PC with no background updates avoids many stops.

> [!WARN] A controller digital output does not drive a contactor, solenoid valve or torch directly. Go through a suitable relay or add-on board, and protect coils (diode or varistor).

## Module 3 — Steps per unit and top speed

> [!FORMULA] steps/mm = (motor steps per rev × microsteps) ÷ travel per rev (mm)  ·  top speed (mm/s) ≈ max step frequency ÷ steps/mm

> [!EXAMPLE] **5 mm pitch ballscrew, 200 step/rev motor, drive at 10 microsteps.**
> - Steps per rev = 200 × 10 = 2,000. Steps/mm = 2,000 ÷ 5 = **400**.
> - Controller limit: 110,000 ÷ 400 = 275 mm/s, i.e. **16,500 mm/min**.
> - With a rack that moves 40 mm per rev: 2,000 ÷ 40 = 50 steps/mm; the controller limit becomes 2,200 mm/s, far beyond what the motor can follow.
> On a fine screw, step frequency limits speed; on a rack, motor torque at high speed does. Lower the microstepping if frequency caps the speed you need.

> [!TIP] Check steps per unit over the longest distance you can, with an indicator or a rule: command 300 mm and measure. New value = old × commanded ÷ measured.

## Module 4 — Plasma, router, mill

| Machine | What matters |
|---|---|
| Router | PWM spindle, tool length sensor, surface probe |
| Mill | Tool change, backlash compensation, spindle encoder for synchronised tapping |
| Plasma | Height control: plan a compatible external THC or another dedicated control; see [[firecontrol]] and [[linuxcnc]] |

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Licence not activated | Stops after 25 moves | Activate the licence |
| Load wired to a digital output | Output burned | Relay or add-on board |
| Microstepping too high | Speed capped by step frequency | Calculate, reduce microsteps |
| Units differ between CAM and TNG | Part scaled by 25.4 | Check units, dry run |
| E-stop wired last | First tests unprotected | Wire the E-stop first |
| Post not checked | Unrecognised codes | Short test program |

## Checklist

- [ ] Licence active
- [ ] E-stop tested before any motion
- [ ] Steps per unit calculated then checked over a measured distance
- [ ] Top speed compatible with step frequency
- [ ] Homing and soft limits active
- [ ] Power outputs through relays
- [ ] Post checked on a short program

## FAQ

### Why replace a parallel port?
Recent PCs no longer have one, and with a parallel port pulse timing depends on the PC. An external controller generates the pulses itself.

### PlanetCNC, Acorn or Masso?
PlanetCNC and [[centroid-acorn]] use a PC; [[masso]] is standalone. PlanetCNC stands out for axis count (up to 9) and USB or Ethernet.

### Can I keep Mach3?
No: TNG is the software for these controllers. See [[mach]] for the Mach ecosystem.

## For Michaël to review

- Experience with a PlanetCNC controller and the CAM post used.
- Recommended spindle wiring (PWM or VFD Modbus).

## Sources

- [PlanetCNC — Mk3 controller (9 axis)](https://shop.planet-cnc.com/product/cnc-controller-mk39/): USB/Ethernet, 9 axes, 110 kHz, outputs and inputs, licence required, 25-move limit. Consulted November 28, 2026.
- [PlanetCNC TNG — Introduction](https://cnc.zone/tng/introduction), consulted November 28, 2026.
- [PlanetCNC — Controller licence](https://shop.planet-cnc.com/product/planetcnc-controller-license/), consulted November 28, 2026.
- [LinuxCNC — StepConf and latency test](https://linuxcnc.org/docs/stable/html/config/stepconf.html): steps-per-unit calculation; with a parallel port, step timing depends on PC latency. Consulted November 28, 2026.
