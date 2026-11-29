---
id: linuxcnc
hub: software
group: control
order: 20
mono: LX
nav: LinuxCNC / QtPlasmaC | LinuxCNC / QtPlasmaC
kicker: Logiciel libre · commande | Open source · control
level: avance
schema: HowTo
tags: linuxcnc, qtplasmac, plasma, thc, vad, anti-dive, mesa, open source, control, hal
related: plasma-cutting, lead-ins-pierce, mach, plasma-troubleshooting
fr_slug: linuxcnc-qtplasmac
en_slug: linuxcnc-qtplasmac
fr_title: LinuxCNC et QtPlasmaC : commande libre pour table plasma, avec contrôle de hauteur
en_title: LinuxCNC and QtPlasmaC: open-source control for plasma tables, with height control
fr_desc: Ce qu’est LinuxCNC, le matériel habituel (cartes Mesa), l’interface QtPlasmaC pour le plasma, son contrôle de hauteur (THC), le seuil anti-plongée VAD et la démarche de mise en service.
en_desc: What LinuxCNC is, typical hardware (Mesa cards), the QtPlasmaC interface for plasma, its torch height control (THC), the VAD anti-dive threshold and the commissioning steps.
codes: linuxcnc
reviewed: 2026-11-28
---
=== fr
**LinuxCNC** est une commande CNC libre et gratuite : un PC sous Linux avec noyau temps réel génère les mouvements, et une carte d’interface (souvent **Mesa**) fait le lien avec les moteurs, les fins de course et la torche. Elle pilote fraiseuses, tours, routeurs et tables plasma. **QtPlasmaC** est l’interface plasma intégrée : contrôle de hauteur (THC), anti-plongée, fichier de matériaux, détection des petits trous. La version stable est la **2.9.10** (juillet 2026). Ce guide décrit le matériel, la mise en service, puis le réglage de QtPlasmaC pour une table plasma.

## Module 1 — Le matériel

| Élément | Choix courant | Pourquoi |
|---|---|---|
| PC | PC de bureau dédié, image LinuxCNC officielle (Debian + noyau temps réel) | La génération de mouvement doit tenir son cycle |
| Interface | Carte **Mesa** Ethernet ou PCI | Les pas sont générés par la carte ; le PC est moins sollicité |
| Port parallèle | Possible sur un PC à faible latence | Moins cher, plus sensible au PC |
| Mesure de tension d’arc | Carte isolée **Mesa THCAD** (THCAD-5, -10 ou -300) | La tension d’arc doit être isolée ; la THCAD sert aussi au palpage ohmique |
| Source plasma | Avec sortie de tension divisée et sortie Arc OK | Mesure THC et confirmation d’arc |

> [!WARN] La tension d’arc brute d’une source plasma est mortelle. On n’entre jamais une tension d’arc non divisée et non isolée sur une carte d’interface. Utilisez la sortie divisée de la source et une carte isolée.

> [!TIP] Testez la **latence** du PC avant tout le reste (`latency-histogram` ou `latency-test`, voir la documentation LinuxCNC). Si le PC est mauvais, aucun réglage ne le sauvera ; une carte Mesa Ethernet réduit beaucoup cette dépendance.

## Module 2 — Les interfaces

| Interface | Pour |
|---|---|
| AXIS | Fraiseuse, routeur : l’interface classique |
| Gmoccapy, QtDragon | Écran tactile, fraiseuse et tour |
| Touchy | Écran tactile simple |
| **QtPlasmaC** | Plasma : THC, matériaux, coupe conversationnelle |

## Module 3 — Mise en service

1. Installer l’image officielle (page Downloads de LinuxCNC) ; tester la latence.
2. Configurer la carte Mesa avec **PnCconf** (ou l’outil fourni pour la carte). Pour la THCAD, entrez le diviseur de fréquence (F/32 recommandé avec une carte Mesa selon la documentation QtPlasmaC).
3. Lancer la configuration **QtPlasmaC** : axes, entrées (palpage flottant, ohmique, rupture, Arc OK), **mode** de mesure.
4. Régler moteurs, fins de course, prise d’origine ; couper ou tracer un carré de test et le mesurer.
5. Créer le **fichier de matériaux** à partir des tableaux de coupe de la source.
6. Choisir un **post** FAO compatible QtPlasmaC (SheetCam et d’autres en proposent).
7. Coupes d’essai, puis réglage du THC.

### Les trois modes QtPlasmaC

| Mode | Tension d’arc (THC) | Arc OK |
|---|---|---|
| 0 | Entrée de tension externe | Calculé à partir de la tension |
| 1 | Entrée de tension externe | Entrée Arc OK externe |
| 2 | Signaux haut/bas externes (THC externe) | Entrée Arc OK externe |

> [!NOTE] La documentation recommande d’utiliser la sortie Arc OK (transfert) de la source quand elle existe, plutôt que l’Arc OK calculé du mode 0.

## Module 4 — Le fichier de matériaux

Chaque matériau est un bloc `[MATERIAL_NUMBER_n]` avec, entre autres :

| Champ | Contenu |
|---|---|
| `KERF_WIDTH` | Largeur de saignée (compensation) |
| `THC` | 0 = arrêt, 1 = marche |
| `PIERCE_HEIGHT`, `PIERCE_DELAY` | Hauteur et délai de perçage |
| `PUDDLE_JUMP_HEIGHT`, `PUDDLE_JUMP_DELAY` | Saut de flaque après le perçage |
| `CUT_HEIGHT`, `CUT_SPEED` | Hauteur et vitesse de coupe |
| `CUT_AMPS` | Ampérage (informatif sauf communication PowerMax) |
| `CUT_VOLTS` | Tension cible (modes 0 et 1, si pas d’échantillonnage auto) |
| `PAUSE_AT_END` | Temporisation en fin de coupe |

On choisit le matériau à la main dans l’onglet PARAMETERS, en MDI avec `M190 Pn`, ou depuis le G-code.

> [!TIP] Remplissez le fichier directement à partir du tableau de coupe du fabricant (hauteurs, vitesse, tension, ampérage). Ne « tunez » qu’un paramètre à la fois et notez la valeur d’origine.

## Module 5 — THC, anti-plongée et petits trous

- **Activation** : le THC ne s’active qu’une fois la vitesse à 99,9 % de la vitesse de coupe, puis après le **délai THC**. Avec **Auto Volts**, la tension réelle est échantillonnée à la fin du délai et devient la cible.
- **VAD** (*Velocity Anti-Dive*) : si la vitesse tombe sous un pourcentage de la vitesse de coupe (coins, petits arcs), le THC est verrouillé jusqu’au retour à 99,9 %.
- **Void Anti-Dive** : verrouille le THC quand la tension monte trop vite (passage au-dessus d’un trou ou d’une coupe déjà faite).
- **Détection de trous** (désactivée par défaut) : `#<holes> = 1` ralentit les trous de moins de 32 mm à 60 % de la vitesse ; `= 2` ajoute une sur-coupe (4 mm par défaut) ; `= 3` et `= 4` traitent aussi les arcs de moins de 16 mm.

> [!EXAMPLE] **Seuil VAD.** Vitesse de coupe 2 500 mm/min, seuil VAD 90 %.
> - Le THC se verrouille dès que la vitesse réelle descend sous 2 500 × 0,90 = **2 250 mm/min**.
> - Dans un coin vif, la machine ralentit à, disons, 1 200 mm/min : la tension monte (torche plus « loin » en apparence), mais le THC ne descend pas la torche, car il est verrouillé.
> - Il se déverrouille quand la vitesse revient à 99,9 % de 2 500, soit **2 497,5 mm/min**.
> Sans ce verrou, la torche plongerait dans chaque coin.

Voir [[thc-hunting]] et [[lead-ins-pierce]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| PC à latence élevée | Pas perdus, mouvements saccadés | Changer de PC ou carte Mesa Ethernet |
| Tension d’arc bruitée | THC qui « chasse » | Câble blindé, masse propre, THCAD près de la source |
| VAD désactivé ou trop bas | Plongée dans les coins | Activer le VAD, seuil proche de 90 % comme point de départ à valider |
| Arc OK calculé alors que la source a une sortie | Arc OK instable | Passer en mode 1 |
| Post non QtPlasmaC | Matériau, trous et THC ignorés | Post QtPlasmaC de la FAO |
| Changer trois paramètres à la fois | On ne sait plus ce qui a aidé | Un paramètre, une coupe, une note |

## Liste de vérification de mise en service

- [ ] Latence testée et acceptable
- [ ] Tension d’arc divisée et isolée (THCAD), diviseur entré dans PnCconf
- [ ] Mode QtPlasmaC choisi (0, 1 ou 2)
- [ ] Carré de test mesuré
- [ ] Fichier de matériaux rempli depuis le tableau de coupe
- [ ] VAD et Void Anti-Dive activés
- [ ] Post QtPlasmaC dans la FAO

## FAQ

### LinuxCNC est-il plus difficile que Mach ?
La configuration demande plus de lecture au départ, mais la documentation QtPlasmaC est détaillée, le logiciel est gratuit et il est activement maintenu. Voir [[mach]].

### Faut-il une carte Mesa ?
Non, un port parallèle fonctionne sur un PC à faible latence. Pour le plasma, la documentation propose des réglages THCAD pour les deux cas ; la carte Mesa donne plus de marge.

### QtPlasmaC peut-il communiquer avec une Powermax ?
Oui, en RS485 sur les sources Hypertherm compatibles : ampérage, pression et mode de coupe sont alors pilotés depuis le fichier de matériaux.

## À valider en atelier (Michaël)

- Votre fichier de matériaux de départ si vous utilisez QtPlasmaC.
- Le seuil VAD et le délai THC que vous utilisez sur l’acier doux.

## Sources

- [LinuxCNC — QtPlasmaC (documentation stable)](https://linuxcnc.org/docs/stable/html/plasma/qtplasmac.html), consulté le 28 novembre 2026.
- [LinuxCNC — Latency Testing](https://linuxcnc.org/docs/stable/html/install/latency-test.html), consulté le 28 novembre 2026.
- [LinuxCNC — Downloads](https://linuxcnc.org/downloads/), consulté le 28 novembre 2026.
- [LinuxCNC — Site officiel (annonces de version, 2.9.10)](https://linuxcnc.org/), consulté le 28 novembre 2026.
- [Mesa Electronics — Manuel THCAD (PDF)](https://www.mesanet.com/pdf/analog/thcadman.pdf) : entrées isolées (2 500 V), modèles THCAD-5, -10 et -300. Consulté le 28 novembre 2026.

=== en
**LinuxCNC** is a free, open-source CNC control: a Linux PC with a real-time kernel generates motion, and an interface card (often **Mesa**) connects to the motors, limit switches and torch. It runs mills, lathes, routers and plasma tables. **QtPlasmaC** is the built-in plasma interface: torch height control (THC), anti-dive, materials file, small-hole handling. The stable release is **2.9.10** (July 2026). This guide covers the hardware, commissioning, then setting up QtPlasmaC on a plasma table.

## Module 1 — Hardware

| Part | Common choice | Why |
|---|---|---|
| PC | Dedicated desktop, official LinuxCNC image (Debian + real-time kernel) | Motion generation must keep its cycle |
| Interface | **Mesa** Ethernet or PCI card | Steps are generated on the card; less load on the PC |
| Parallel port | Possible on a low-latency PC | Cheaper, more sensitive to the PC |
| Arc voltage measurement | Isolated **Mesa THCAD** card (THCAD-5, -10 or -300) | Arc voltage must be isolated; the THCAD also does ohmic sensing |
| Plasma source | With divided-voltage output and Arc OK output | THC measurement and arc confirmation |

> [!WARN] Raw arc voltage from a plasma source is lethal. Never feed undivided, non-isolated arc voltage into an interface card. Use the source’s divided output and an isolated card.

> [!TIP] Test the PC’s **latency** before anything else (`latency-histogram` or `latency-test`, see the LinuxCNC docs). If the PC is bad, no tuning will save it; a Mesa Ethernet card greatly reduces that dependence.

## Module 2 — Interfaces

| Interface | For |
|---|---|
| AXIS | Mill, router: the classic interface |
| Gmoccapy, QtDragon | Touch screen, mill and lathe |
| Touchy | Simple touch screen |
| **QtPlasmaC** | Plasma: THC, materials, conversational cutting |

## Module 3 — Commissioning

1. Install the official image (LinuxCNC Downloads page); test latency.
2. Configure the Mesa card with **PnCconf** (or the card’s tool). For the THCAD, enter the frequency divider (F/32 recommended with a Mesa card per the QtPlasmaC docs).
3. Run the **QtPlasmaC** configuration: axes, inputs (float switch, ohmic, breakaway, Arc OK), measurement **mode**.
4. Set motors, limits, homing; cut or trace a test square and measure it.
5. Build the **materials file** from the source’s cut charts.
6. Pick a QtPlasmaC-compatible CAM **post** (SheetCam and others provide one).
7. Test cuts, then THC tuning.

### The three QtPlasmaC modes

| Mode | Arc voltage (THC) | Arc OK |
|---|---|---|
| 0 | External voltage input | Calculated from voltage |
| 1 | External voltage input | External Arc OK input |
| 2 | External up/down signals (external THC) | External Arc OK input |

> [!NOTE] The docs recommend using the source’s Arc OK (transfer) output when it has one, rather than mode 0’s calculated Arc OK.

## Module 4 — The materials file

Each material is a `[MATERIAL_NUMBER_n]` block with, among others:

| Field | Content |
|---|---|
| `KERF_WIDTH` | Kerf width (compensation) |
| `THC` | 0 = off, 1 = on |
| `PIERCE_HEIGHT`, `PIERCE_DELAY` | Pierce height and delay |
| `PUDDLE_JUMP_HEIGHT`, `PUDDLE_JUMP_DELAY` | Puddle jump after the pierce |
| `CUT_HEIGHT`, `CUT_SPEED` | Cut height and speed |
| `CUT_AMPS` | Amperage (informational unless PowerMax comms are on) |
| `CUT_VOLTS` | Target voltage (modes 0 and 1, if not auto-sampling) |
| `PAUSE_AT_END` | Dwell at the end of the cut |

Select the material by hand in the PARAMETERS tab, in MDI with `M190 Pn`, or from the G-code.

> [!TIP] Fill the file straight from the maker’s cut chart (heights, speed, voltage, amperage). Tune one parameter at a time and write down the original value.

## Module 5 — THC, anti-dive and small holes

- **Activation**: the THC only becomes active once speed reaches 99.9% of cut speed, then after the **THC delay**. With **Auto Volts**, the actual voltage is sampled at the end of the delay and becomes the target.
- **VAD** (Velocity Anti-Dive): if speed drops below a percentage of cut speed (corners, small arcs), the THC is locked until speed returns to 99.9%.
- **Void Anti-Dive**: locks the THC when voltage rises too fast (crossing a hole or an existing cut).
- **Hole sensing** (off by default): `#<holes> = 1` slows holes under 32 mm to 60% of speed; `= 2` adds an over-cut (4 mm by default); `= 3` and `= 4` also handle arcs under 16 mm.

> [!EXAMPLE] **VAD threshold.** Cut speed 2,500 mm/min, VAD threshold 90%.
> - The THC locks as soon as actual speed drops below 2,500 × 0.90 = **2,250 mm/min**.
> - In a sharp corner the machine slows to, say, 1,200 mm/min: voltage rises (the torch seems “further” away), but the THC does not drive the torch down, because it is locked.
> - It unlocks when speed returns to 99.9% of 2,500, i.e. **2,497.5 mm/min**.
> Without that lock, the torch would dive in every corner.

See [[thc-hunting]] and [[lead-ins-pierce]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| High-latency PC | Lost steps, jerky motion | Change PC or use a Mesa Ethernet card |
| Noisy arc voltage | THC hunting | Shielded cable, clean ground, THCAD near the source |
| VAD off or too low | Diving in corners | Enable VAD, threshold near 90% as a starting point to validate |
| Calculated Arc OK when the source has an output | Unstable Arc OK | Switch to mode 1 |
| Non-QtPlasmaC post | Material, holes and THC ignored | CAM’s QtPlasmaC post |
| Changing three parameters at once | You no longer know what helped | One parameter, one cut, one note |

## Commissioning checklist

- [ ] Latency tested and acceptable
- [ ] Arc voltage divided and isolated (THCAD), divider entered in PnCconf
- [ ] QtPlasmaC mode chosen (0, 1 or 2)
- [ ] Test square measured
- [ ] Materials file filled from the cut chart
- [ ] VAD and Void Anti-Dive enabled
- [ ] QtPlasmaC post in the CAM

## FAQ

### Is LinuxCNC harder than Mach?
Setup takes more reading at first, but the QtPlasmaC documentation is detailed, the software is free and it is actively maintained. See [[mach]].

### Do I need a Mesa card?
No, a parallel port works on a low-latency PC. For plasma, the docs give THCAD settings for both cases; a Mesa card gives more margin.

### Can QtPlasmaC talk to a Powermax?
Yes, over RS485 on compatible Hypertherm sources: amperage, pressure and cut mode are then driven from the materials file.

## For Michaël to review

- Your starting materials file if you use QtPlasmaC.
- The VAD threshold and THC delay you use on mild steel.

## Sources

- [LinuxCNC — QtPlasmaC (stable documentation)](https://linuxcnc.org/docs/stable/html/plasma/qtplasmac.html), consulted November 28, 2026.
- [LinuxCNC — Latency Testing](https://linuxcnc.org/docs/stable/html/install/latency-test.html), consulted November 28, 2026.
- [LinuxCNC — Downloads](https://linuxcnc.org/downloads/), consulted November 28, 2026.
- [LinuxCNC — Official site (release announcements, 2.9.10)](https://linuxcnc.org/), consulted November 28, 2026.
- [Mesa Electronics — THCAD manual (PDF)](https://www.mesanet.com/pdf/analog/thcadman.pdf): isolated inputs (2,500 V), THCAD-5, -10 and -300 models. Consulted November 28, 2026.
