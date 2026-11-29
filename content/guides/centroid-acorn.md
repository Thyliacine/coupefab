---
id: centroid-acorn
hub: software
group: control
order: 56
mono: Ac
nav: Centroid Acorn | Centroid Acorn
kicker: Commande PC · Centroid | PC control · Centroid
level: debutant
schema: HowTo
tags: centroid, acorn, acornsix, cnc12, intercon, free, pro, ultimate, licence, license, ethernet, step dir, retrofit, routeur, mill, lathe, plasma
related: masso, planetcnc, linuxcnc, mach
fr_slug: centroid-acorn-cnc12
en_slug: centroid-acorn-cnc12
fr_title: Centroid Acorn et CNC12 : choisir la licence, câbler et démarrer sans se tromper
en_title: Centroid Acorn and CNC12: picking the licence, wiring and starting up right
fr_desc: La carte Acorn de Centroid avec le logiciel CNC12 : niveaux Free, Pro et Ultimate, licence liée au numéro de série, Intercon, démarche de mise en service et pièges d’une rétrofit.
en_desc: Centroid’s Acorn board with CNC12 software: Free, Pro and Ultimate levels, licence tied to the board serial number, Intercon, commissioning steps and retrofit pitfalls.
reviewed: 2026-11-28
---
=== fr
La **Centroid Acorn** est une carte de commande à signaux pas/direction reliée par **Ethernet** à un PC Windows qui fait tourner le logiciel **CNC12**. Le PC ne sert que d’interface : le mouvement et l’automate (PLC) tournent sur le processeur de la carte, si bien qu’un ralentissement de Windows n’affecte pas la coupe. Centroid la propose en ensemble pour fraiseuses, routeurs, tours, plasma et laser. C’est une option courante pour rétrofiter une vieille machine ou motoriser une machine maison avec une interface de type industriel. Ce guide couvre le matériel, les licences, la mise en service et le calibrage.

## Module 1 — Le matériel (selon Centroid)

| Élément | Acorn |
|---|---|
| Axes | 4, signaux pas et direction |
| Processeur de mouvement | ARM Cortex A8 à 1 GHz, intégré à la carte |
| Lien avec le PC | Ethernet (câble blindé fourni) |
| PC | Windows 10 ou 11 ; écran 1920 × 1080 requis, tactile recommandé |
| Entrées / sorties | 8 entrées isolées optiquement, 8 sorties relais (module Relay8 fourni), extensibles |
| Broche | Sortie analogique 12 bits 0–10 V ou 0–5 V pour variateur ; sortie PWM (broche ou laser) |
| Extension | Carte Ether1616 : 16 entrées et 16 sorties de plus, jusqu’à trois cartes |
| Variateurs compatibles | Tout variateur pas/direction : Yaskawa, Delta, Teknic Clearpath, Gecko, Leadshine… |

Centroid publie des schémas de câblage par marque de variateur : partez de celui qui correspond au vôtre.

## Module 2 — Les licences CNC12

Sans licence, **CNC12 fonctionne au niveau Free**. Les licences Pro et Ultimate sont **propres à une version** (Mill, Lathe, Router, Plasma, Laser) : une licence Mill Pro ne vaut pas pour le logiciel Lathe.

| Fonction | Free | Pro | Ultimate |
|---|---|---|---|
| 3 axes simultanés | Oui | Oui | Oui |
| 4 axes simultanés | Non (3 + 1) | Oui | Oui |
| Conversationnel Intercon | 20 blocs | Illimité | Illimité |
| Taille de programme | 50 Ko (fraiseuse), 5 Ko (tour) | Illimitée | Illimitée |
| Systèmes de coordonnées | `G54` seulement | 18 | 18 |
| Bibliothèque d’outils | 10 outils | 200 (99 au tour) | 200 (99 au tour) |
| Sous-programmes et macros (`M98`, `G65`) | Non | Oui | Oui |
| Taraudage rigide, filetage au tour, vitesse de coupe constante | Non | Oui | Oui |
| Axe C au tour | Non | Non | Oui |
| Compensation de rayon, de jeu et de vis | Oui | Oui | Oui |

> [!WARN] Les licences Pro et Ultimate sont **liées au numéro de série de la carte Acorn**. Centroid ne les transfère que dans des cas précis (carte retournée sous RMA, par exemple). Achetez la licence pour la carte qui restera sur la machine.

> [!EXAMPLE] **La limite de 50 Ko** (valeurs illustratives). Une pièce 2D typique de loisir fait environ 5 Ko selon Centroid : elle passe en Free. Un parcours de finition 3D au routeur de 40 000 lignes à environ 25 octets par ligne fait 40 000 × 25 = **1 000 000 octets, soit environ 1 Mo** : vingt fois la limite. Pour du 3D, il faut Pro ou Ultimate.

## Module 3 — Mise en service

1. **Lire la documentation Acorn** et le schéma de votre variateur.
2. **Câbler** l’arrêt d’urgence et les fins de course en premier, puis les variateurs pas/direction.
3. **Installer CNC12** sur le PC, relier la carte par Ethernet et lancer l’assistant de configuration (*Wizard*).
4. **Calibrer** chaque axe (module 4), puis vérifier un déplacement connu au comparateur ou à la règle.
5. **Régler le référencement** et les limites logicielles ; sur un portique à deux moteurs, l’appariement logiciel avec équerrage automatique demande Pro.
6. **Choisir le post** Centroid dans la FAO et faire un essai à vide.
7. **Sauvegarder la configuration** (fonction Backup and Restore) une fois la machine au point.

## Module 4 — Calibrer les pas

> [!FORMULA] pas par mm = (pas par tour du moteur × micropas) ÷ (mm par tour de moteur)

> [!EXAMPLE] **Calcul et correction** (valeurs illustratives).
> - Moteur de 200 pas, variateur en 1/8 : 1 600 pas par tour. Vis au pas de 5 mm, en direct : 1 600 ÷ 5 = **320 pas par mm**.
> - On commande 300 mm, on mesure 301,2 mm : nouvelle valeur = 320 × 300 ÷ 301,2 ≈ **318,73 pas par mm**.
> L’axe est allé trop loin, donc il faut **moins** de pas par mm.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Licence achetée avant le choix de la carte définitive | Licence bloquée sur la mauvaise carte | Carte d’abord, licence ensuite |
| Licence Mill pour un tour | Le logiciel Lathe reste en Free | Licence de la bonne version |
| Moteurs câblés avant l’arrêt d’urgence | Premier mouvement sans sécurité | Arrêt d’urgence et fins de course d’abord |
| Croire que Free pilote un 4e axe en simultané | Programme refusé | Pro ou Ultimate |
| Programme 3D en Free | Dépasse 50 Ko | Pro ou Ultimate |
| Post générique « Fanuc » | Codes d’outil et de broche faux | Post Centroid |

## Liste de vérification

- [ ] Arrêt d’urgence câblé et testé avant toute mise sous tension des moteurs
- [ ] Licence de la bonne version (Mill, Lathe, Router, Plasma, Laser) et du bon niveau
- [ ] Pas par unité vérifiés sur une distance mesurée
- [ ] Référencement et limites logicielles actifs
- [ ] Post Centroid sélectionné dans la FAO
- [ ] Configuration sauvegardée

## FAQ

### Acorn ou AcornSix ?
L’AcornSix est la carte à six axes de Centroid ; l’Acorn (4 axes) convient à la plupart des routeurs et fraiseuses à trois ou quatre axes. Comparez sur la page de comparaison des cartes de Centroid.

### Puis-je essayer avant d’acheter une licence ?
Oui : CNC12 tourne au niveau Free sans licence, ce qui suffit pour tester un 3 axes avec des programmes courts.

### Acorn ou Masso ?
L’Acorn demande un PC (pour l’interface seulement) ; la Masso est autonome. Voir [[masso]] et [[planetcnc]].

## À valider en atelier (Michaël)

- Expérience réelle de rétrofit Acorn (variateurs, temps de mise en service).
- Niveau de licence recommandé selon le type de machine.

## Sources

- [Centroid — Acorn CNC Controller (boutique)](https://shopcentroidcnc.com/acorn-cnc-controller/) : 4 axes, processeur intégré, Ethernet, Windows 10/11, entrées et sorties, Ether1616. Consulté le 28 novembre 2026.
- [Centroid — CNC12 Software Options](https://www.centroidcnc.com/centroid_diy/software_options.html) : tableau Free, Pro, Ultimate, consulté le 28 novembre 2026.
- [Centroid — Acorn FAQ](https://centroidcnc.com/centroid_diy/acorn_faq.html) : licence liée au numéro de série, licences par version, 50 Ko en Free, fonctionnement Free sans licence, consulté le 28 novembre 2026.
- [Centroid — Documentation Acorn (PDF)](https://www.centroidcnc.com/centroid_diy/downloads/acorn_documentation/centroid_acorn_cnc_controller.pdf), consulté le 28 novembre 2026.
- [Centroid — Ether1616 I/O expansion kit](https://www.centroidcnc.com/centroid_diy/ether1616.html) : 16 entrées et 16 sorties par carte, jusqu’à trois cartes. Consulté le 28 novembre 2026.
- [The Mighty Shiz — Centroid ETHER1616 expansion board (retour d’utilisateur)](https://www.murraye.com/2019/12/centroid-ether1616-expansion-board.html). Consulté le 28 novembre 2026.

=== en
The **Centroid Acorn** is a step/direction control board connected over **Ethernet** to a Windows PC running **CNC12** software. The PC is only the interface: motion and the PLC run on the board’s processor, so a Windows hiccup does not affect the cut. Centroid sells it as a kit for mills, routers, lathes, plasma and laser. It is a common choice to retrofit an old machine or motorise a home-built one with an industrial-style interface. This guide covers hardware, licences, commissioning and calibration.

## Module 1 — Hardware (per Centroid)

| Item | Acorn |
|---|---|
| Axes | 4, step and direction signals |
| Motion processor | 1 GHz ARM Cortex A8, on the board |
| PC link | Ethernet (shielded cable included) |
| PC | Windows 10 or 11; 1920 × 1080 display required, touchscreen recommended |
| Inputs / outputs | 8 optically isolated inputs, 8 relay outputs (Relay8 module included), expandable |
| Spindle | 12-bit 0–10 V or 0–5 V analog output for a VFD; PWM output (spindle or laser) |
| Expansion | Ether1616 board: 16 more inputs and 16 outputs, up to three boards |
| Compatible drives | Any step/direction drive: Yaskawa, Delta, Teknic Clearpath, Gecko, Leadshine… |

Centroid publishes wiring schematics by drive brand: start from the one that matches yours.

## Module 2 — CNC12 licences

With no licence, **CNC12 runs at the Free level**. Pro and Ultimate licences are **version-specific** (Mill, Lathe, Router, Plasma, Laser): a Mill Pro licence does not work with the Lathe software.

| Feature | Free | Pro | Ultimate |
|---|---|---|---|
| 3-axis simultaneous | Yes | Yes | Yes |
| 4-axis simultaneous | No (3 + 1) | Yes | Yes |
| Intercon conversational | 20 blocks | Unlimited | Unlimited |
| Program size | 50 KB (mill), 5 KB (lathe) | Unlimited | Unlimited |
| Work coordinate systems | `G54` only | 18 | 18 |
| Tool library | 10 tools | 200 (99 lathe) | 200 (99 lathe) |
| Subprograms and macros (`M98`, `G65`) | No | Yes | Yes |
| Rigid tapping, lathe threading, constant surface speed | No | Yes | Yes |
| Lathe C axis | No | No | Yes |
| Cutter, backlash and screw compensation | Yes | Yes | Yes |

> [!WARN] Pro and Ultimate licences are **tied to the Acorn board’s serial number**. Centroid only transfers them in specific cases (board returned under RMA, for example). Buy the licence for the board that will stay on the machine.

> [!EXAMPLE] **The 50 KB limit** (illustrative values). A typical hobby 2D part is about 5 KB according to Centroid: it runs on Free. A 3D router finishing toolpath of 40,000 lines at about 25 bytes per line is 40,000 × 25 = **1,000,000 bytes, about 1 MB**: twenty times the limit. For 3D work you need Pro or Ultimate.

## Module 3 — Commissioning

1. **Read the Acorn documentation** and your drive’s schematic.
2. **Wire** the E-stop and limit switches first, then the step/direction drives.
3. **Install CNC12** on the PC, connect the board over Ethernet and run the setup **Wizard**.
4. **Calibrate** each axis (Module 4), then check a known move with an indicator or rule.
5. **Set homing** and soft limits; on a dual-motor gantry, software pairing with auto-squaring needs Pro.
6. **Pick the Centroid post** in CAM and do a dry run.
7. **Back up the configuration** (Backup and Restore) once the machine is dialled in.

## Module 4 — Calibrating steps

> [!FORMULA] steps per mm = (motor steps per rev × microstepping) ÷ (mm per motor rev)

> [!EXAMPLE] **Calculation and correction** (illustrative values).
> - 200-step motor, drive at 1/8: 1,600 steps per rev. 5 mm pitch screw, direct drive: 1,600 ÷ 5 = **320 steps per mm**.
> - Command 300 mm, measure 301.2 mm: new value = 320 × 300 ÷ 301.2 ≈ **318.73 steps per mm**.
> The axis went too far, so it needs **fewer** steps per mm.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Licence bought before choosing the final board | Licence locked to the wrong board | Board first, licence second |
| Mill licence for a lathe | Lathe software stays on Free | Licence for the right version |
| Motors wired before the E-stop | First move with no safety | E-stop and limits first |
| Assuming Free runs a simultaneous 4th axis | Program refused | Pro or Ultimate |
| 3D program on Free | Over 50 KB | Pro or Ultimate |
| Generic “Fanuc” post | Wrong tool and spindle codes | Centroid post |

## Checklist

- [ ] E-stop wired and tested before powering the motors
- [ ] Licence for the right version (Mill, Lathe, Router, Plasma, Laser) and level
- [ ] Steps per unit checked over a measured distance
- [ ] Homing and soft limits active
- [ ] Centroid post selected in CAM
- [ ] Configuration backed up

## FAQ

### Acorn or AcornSix?
AcornSix is Centroid’s six-axis board; the Acorn (4 axes) suits most three- or four-axis routers and mills. Compare on Centroid’s board comparison page.

### Can I try before buying a licence?
Yes: CNC12 runs at the Free level with no licence, which is enough to test a 3-axis machine with short programs.

### Acorn or Masso?
The Acorn needs a PC (for the interface only); the Masso is standalone. See [[masso]] and [[planetcnc]].

## For Michaël to review

- Real Acorn retrofit experience (drives, commissioning time).
- Recommended licence level by machine type.

## Sources

- [Centroid — Acorn CNC Controller (shop)](https://shopcentroidcnc.com/acorn-cnc-controller/): 4 axes, onboard processor, Ethernet, Windows 10/11, inputs and outputs, Ether1616. Consulted November 28, 2026.
- [Centroid — CNC12 Software Options](https://www.centroidcnc.com/centroid_diy/software_options.html): Free, Pro, Ultimate table, consulted November 28, 2026.
- [Centroid — Acorn FAQ](https://centroidcnc.com/centroid_diy/acorn_faq.html): licence tied to serial number, version-specific licences, 50 KB on Free, Free mode with no licence, consulted November 28, 2026.
- [Centroid — Acorn documentation (PDF)](https://www.centroidcnc.com/centroid_diy/downloads/acorn_documentation/centroid_acorn_cnc_controller.pdf), consulted November 28, 2026.
- [Centroid — Ether1616 I/O expansion kit](https://www.centroidcnc.com/centroid_diy/ether1616.html): 16 inputs and 16 outputs per board, up to three boards. Consulted November 28, 2026.
- [The Mighty Shiz — Centroid ETHER1616 expansion board (user write-up)](https://www.murraye.com/2019/12/centroid-ether1616-expansion-board.html). Consulted November 28, 2026.
