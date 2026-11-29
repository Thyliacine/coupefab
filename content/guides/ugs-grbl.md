---
id: ugs-grbl
hub: software
group: control
order: 40
mono: gr
nav: UGS / grbl | UGS / grbl
kicker: Logiciel libre · commande | Open source · control
level: debutant
schema: HowTo
tags: ugs, universal gcode sender, grbl, grblhal, router, laser, settings, $$, homing, jogging, probe
related: cnc-router, vectric, freecad-cam, work-offsets
fr_slug: ugs-grbl
en_slug: ugs-grbl
fr_title: UGS et grbl : connecter, régler et lancer un travail sur un petit routeur CNC
en_title: UGS and grbl: connect, set up and run a job on a small CNC router
fr_desc: Universal Gcode Sender avec grbl ou grblHAL : connexion, assistant de configuration, paramètres $$, prise d’origine, déplacement manuel, zéro de travail, sonde et envoi du programme.
en_desc: Universal Gcode Sender with grbl or grblHAL: connecting, setup wizard, $$ settings, homing, jogging, work zero, probing and sending the program.
codes: grbl
reviewed: 2026-11-28
---
=== fr
Sur un petit routeur ou un laser à diodes, la commande, c’est souvent **grbl** : un micrologiciel libre qui tourne sur une carte Arduino (grbl 1.1) ou, dans sa version 32 bits, **grblHAL**. Le PC n’est qu’un expéditeur : il envoie le G-code ligne par ligne, et grbl répond `ok` ou `error`. **Universal Gcode Sender (UGS)** est l’expéditeur libre le plus répandu. Ce guide part de la connexion et va jusqu’au premier travail : réglages `$$`, prise d’origine, zéro pièce, sonde, et ce que veulent dire les alarmes.

## Module 1 — Qui fait quoi

| Élément | Rôle |
|---|---|
| grbl / grblHAL (sur la carte) | Interprète le G-code, génère les pas moteurs, gère les fins de course et la sonde |
| UGS (sur le PC) | Envoie le fichier, affiche la position, déplace en manuel, montre les alarmes |
| Post-processeur de la FAO | Écrit un G-code que grbl comprend |

UGS Platform (version 2.1.30 au moment d’écrire) existe pour Windows, macOS (Intel et Apple Silicon), Linux et Raspberry Pi, avec Java inclus. Le site de UGS cite grbl, FluidNC, TinyG, g2core et Smoothieware parmi les commandes prises en charge.

> [!NOTE] grbl 1.1 ne lit pas tout le G-code. Il gère six repères (`G54` à `G59`) mais pas `G59.1`–`G59.3`, pas de cycles de perçage `G81`, pas de changement d’outil automatique. Le post de la FAO doit être un post **grbl**, sinon on obtient `error:20` (commande non prise en charge).

## Module 2 — Connexion et assistant

1. Installer UGS Platform, brancher la carte en USB.
2. Choisir le micrologiciel (GRBL), le port et la vitesse (souvent 115 200 bauds), puis **Connecter**. grbl répond par son message d’accueil `Grbl 1.1h ['$' for help]`.
3. Lancer l’**assistant de configuration** de UGS : sens des moteurs, pas par millimètre, fins de course, prise d’origine, limites logicielles.
4. Afficher la liste des réglages avec `$$` et l’enregistrer dans un fichier texte.

> [!TIP] Gardez la sortie de `$$` avec la date dans le dossier de la machine. Après une mise à jour de micrologiciel, un `$RST=$` ou un remplacement de carte, vous recollez les valeurs et la machine est de retour.

## Module 3 — Les réglages qui comptent

| Réglage | Rôle | Unité |
|---|---|---|
| `$3` | Inversion du sens par axe | masque |
| `$5` | Inversion des entrées de fin de course | booléen |
| `$20` | Limites logicielles | booléen (exige `$22=1`) |
| `$21` | Limites matérielles (contacteurs) | booléen |
| `$22` | Prise d’origine activée | booléen |
| `$23` | Sens de la prise d’origine par axe | masque |
| `$24` / `$25` | Vitesse de recherche fine / rapide à l’origine | mm/min |
| `$27` | Recul après contact (pull-off) | mm |
| `$30` / `$31` | Vitesse de broche max / min (pour l’échelle de `S`) | tr/min |
| `$32` | Mode laser | booléen |
| `$100`–`$102` | Pas par millimètre X, Y, Z | pas/mm |
| `$110`–`$112` | Vitesse maximale par axe | mm/min |
| `$120`–`$122` | Accélération par axe | mm/s² |
| `$130`–`$132` | Course maximale par axe | mm |

> [!EXAMPLE] **Calibrer les pas par millimètre.** `$100=80`. On commande un déplacement de 100,00 mm en X et on mesure 98,00 mm au pied à coulisse ou au ruban sur une règle fixe.
> - Nouvelle valeur = ancienne × distance commandée ÷ distance mesurée.
> - 80 × 100 ÷ 98 = **81,633**. On entre `$100=81.633`.
> - Refaites la mesure sur la plus grande distance possible (300 mm et plus) : une erreur de lecture de 0,2 mm pèse moins sur 300 mm que sur 100 mm.
> Avant de toucher aux pas, vérifiez la mécanique : une courroie lâche ou une poulie qui glisse donne aussi une pièce trop petite, mais pas toujours de la même valeur.

> [!WARN] `$30` doit correspondre à la vitesse réelle de la broche (ou au maximum du PWM laser). Si `$30=1000` alors que la broche tourne à 24 000 tr/min, un `S12000` du programme sera écrêté au maximum : la broche part à plein régime.

## Module 4 — Origine, déplacement, zéro pièce

1. **Prise d’origine** : `$H` (ou le bouton Home). Avec `$22=1`, grbl démarre en alarme tant que l’origine n’est pas faite ; c’est voulu.
2. **Déplacement manuel** : les boutons de UGS envoient des commandes `$J=` ; grbl refuse un déplacement qui sortirait de la course (`error:15`) si les limites logicielles sont actives.
3. **Zéro pièce** : amener l’outil au point zéro du programme, puis « Reset Zero » sur X, Y, Z. UGS écrit le repère actif (souvent `G54`).
4. **Sonde Z** : avec une plaque de touche, UGS lance un `G38.2` vers le bas, puis retranche l’épaisseur de la plaque. Renseignez cette épaisseur exactement.

> [!TIP] Avant de sonder, touchez la plaque avec l’outil à la main (ou la pince crocodile) et regardez si l’état « Pn:P » apparaît dans UGS. Si rien ne s’allume, la sonde ne fonctionnera pas et l’outil plongera dans la plaque.

## Module 5 — Envoyer un programme

1. Ouvrir le fichier (post grbl de [[vectric]], [[fusion-cam]] ou [[freecad-cam]]).
2. Vérifier la **visualisation** : dimensions, position par rapport à l’origine, aucune trajectoire sous la table.
3. Option : mode vérification `$C` pour que grbl lise le programme sans bouger et signale les erreurs.
4. Broche en marche, aspiration en marche, la main près de l’arrêt.
5. **Envoyer**. Pendant la coupe : `!` met en pause (feed hold), `~` reprend, Ctrl-X fait une réinitialisation logicielle.

> [!WARN] Une réinitialisation (Ctrl-X ou bouton Reset) **pendant un mouvement** donne `ALARM:3` : grbl ne garantit plus la position. Refaites l’origine avant de reprendre. Le feed hold, lui, garde la position.

## Module 6 — Alarmes et erreurs courantes

| Message | Signification (wiki grbl) | Que faire |
|---|---|---|
| `ALARM:1` | Fin de course matérielle touchée | Position perdue : dégager, `$X`, refaire `$H` |
| `ALARM:2` | La cible du programme dépasse la course | Zéro pièce mal placé ou pièce trop grande ; `$X`, corriger |
| `ALARM:3` | Reset pendant un mouvement | Refaire l’origine |
| `ALARM:4` / `ALARM:5` | Sonde déjà en contact / aucun contact dans la course | Vérifier le fil, la plaque, la distance de sonde |
| `ALARM:8` | Le contacteur ne se dégage pas au recul | Augmenter `$27`, vérifier le câblage |
| `ALARM:9` | Contacteur non trouvé pendant l’origine | Câblage, `$5`, `$23`, course `$130`–`$132` |
| `error:9` | G-code bloqué en alarme | `$X` ou `$H` d’abord |
| `error:20` | Commande non prise en charge | Post non grbl |
| `error:22` | Avance non définie | Le post n’a pas écrit de `F` avant le premier `G1` |

> [!KEY] `$X` lève le verrou d’alarme, mais ne répare rien. Après `ALARM:1` ou `ALARM:3`, la position est douteuse : refaites l’origine.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Pas par mm faux | Pièce à la mauvaise taille | Calibrer sur une grande distance |
| `$30` ne correspond pas à la broche | Vitesse de broche fausse | Mettre la vraie vitesse max |
| Post non grbl | `error:20`, programme arrêté | Choisir le post grbl |
| Épaisseur de plaque de sonde fausse | Coupe trop profonde ou dans le vide | Mesurer la plaque au pied à coulisse |
| Zéro pièce fait avant l’origine | Limites logicielles fausses | `$H` d’abord, zéro ensuite |
| `$X` après une limite matérielle sans refaire l’origine | Position fausse | Toujours refaire `$H` |

## Liste de vérification avant le premier copeau

- [ ] `$$` enregistré dans un fichier daté
- [ ] Sens des axes correct au déplacement manuel
- [ ] Pas par mm calibrés
- [ ] Origine `$H` faite
- [ ] Zéro pièce pris, épaisseur de sonde juste
- [ ] Post grbl, visualisation vérifiée
- [ ] Aspiration, lunettes, main près de l’arrêt

## FAQ

### grbl ou grblHAL ?
grbl 1.1 tourne sur les cartes 8 bits (Arduino Uno) et ne recevra plus de grandes nouveautés. grblHAL tourne sur des cartes 32 bits, garde la compatibilité grbl et ajoute des fonctions (plus d’axes, réseau, changement d’outil selon la carte).

### grbl peut-il piloter une table plasma ?
Pour des montages simples, oui, mais sans contrôle de hauteur natif. Pour le plasma, une commande avec THC est préférable : [[linuxcnc]] ou [[firecontrol]].

### Pourquoi UGS dit « ok » mais rien ne bouge au début ?
grbl remplit d’abord son tampon de planification ; il répond à plusieurs lignes avant de démarrer. C’est normal.

## À valider en atelier (Michaël)

- Le post grbl recommandé pour les routeurs que vous voyez le plus souvent.
- L’épaisseur standard de la plaque de sonde utilisée en atelier.

## Sources

- [Universal Gcode Sender — site officiel](https://winder.github.io/ugs_website/), consulté le 28 novembre 2026.
- [UGS — Téléchargement (version 2.1.30)](https://winder.github.io/ugs_website/download/), consulté le 28 novembre 2026.
- [grbl — Wiki, Configuration v1.1](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Configuration), consulté le 28 novembre 2026.
- [grbl — Wiki, Commandes v1.1 ($H, $X, $C, $J=, temps réel)](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Commands), consulté le 28 novembre 2026.
- [grbl — Wiki, Interface v1.1 (codes d’erreur et d’alarme)](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Interface), consulté le 28 novembre 2026.
- [grblHAL](https://github.com/grblHAL), consulté le 28 novembre 2026.
- [Carbide 3D — GRBL Alarm Codes](https://guides.carbide3d.com/faq/error-codes/) : codes d’alarme et reprise d’origine (source indépendante). Consulté le 28 novembre 2026.
- [CNCCookbook — GRBL Alarm and Error Codes](https://www.cnccookbook.com/grbl-alarm-error-codes/) : déverrouillage $X, retour d’origine $H après ALARM:1. Consulté le 28 novembre 2026.

=== en
On a small router or diode laser, the control is often **grbl**: open-source firmware running on an Arduino board (grbl 1.1) or, in its 32-bit form, **grblHAL**. The PC is only a sender: it streams G-code line by line and grbl answers `ok` or `error`. **Universal Gcode Sender (UGS)** is the most common free sender. This guide goes from connecting to the first job: `$$` settings, homing, work zero, probing, and what the alarms mean.

## Module 1 — Who does what

| Part | Job |
|---|---|
| grbl / grblHAL (on the board) | Interprets G-code, generates motor steps, handles limit switches and the probe |
| UGS (on the PC) | Streams the file, shows position, jogs, shows alarms |
| CAM post-processor | Writes G-code grbl understands |

UGS Platform (version 2.1.30 at the time of writing) is available for Windows, macOS (Intel and Apple Silicon), Linux and Raspberry Pi, with Java bundled. The UGS site lists grbl, FluidNC, TinyG, g2core and Smoothieware among supported controllers.

> [!NOTE] grbl 1.1 does not read all G-code. It supports six work offsets (`G54`–`G59`) but not `G59.1`–`G59.3`, no `G81` drilling cycles, no automatic tool change. The CAM post must be a **grbl** post, otherwise you get `error:20` (unsupported command).

## Module 2 — Connecting and the wizard

1. Install UGS Platform, plug the board in by USB.
2. Pick the firmware (GRBL), port and baud rate (often 115,200), then **Connect**. grbl answers with its welcome message `Grbl 1.1h ['$' for help]`.
3. Run the UGS **setup wizard**: motor direction, steps per millimetre, limit switches, homing, soft limits.
4. List the settings with `$$` and save them to a text file.

> [!TIP] Keep the `$$` output, dated, in the machine’s folder. After a firmware update, a `$RST=$` or a board swap, you paste the values back and the machine is back.

## Module 3 — Settings that matter

| Setting | Job | Unit |
|---|---|---|
| `$3` | Direction invert per axis | mask |
| `$5` | Invert limit inputs | boolean |
| `$20` | Soft limits | boolean (needs `$22=1`) |
| `$21` | Hard limits (switches) | boolean |
| `$22` | Homing enabled | boolean |
| `$23` | Homing direction per axis | mask |
| `$24` / `$25` | Homing locate / search rate | mm/min |
| `$27` | Pull-off after contact | mm |
| `$30` / `$31` | Max / min spindle speed (scales `S`) | RPM |
| `$32` | Laser mode | boolean |
| `$100`–`$102` | Steps per millimetre X, Y, Z | steps/mm |
| `$110`–`$112` | Max rate per axis | mm/min |
| `$120`–`$122` | Acceleration per axis | mm/s² |
| `$130`–`$132` | Max travel per axis | mm |

> [!EXAMPLE] **Calibrating steps per millimetre.** `$100=80`. Command a 100.00 mm move in X and measure 98.00 mm with calipers or a tape on a fixed rule.
> - New value = old × commanded distance ÷ measured distance.
> - 80 × 100 ÷ 98 = **81.633**. Enter `$100=81.633`.
> - Repeat over the longest distance you can (300 mm or more): a 0.2 mm reading error matters less over 300 mm than over 100 mm.
> Before changing steps, check the mechanics: a loose belt or slipping pulley also gives an undersize part, but not always by the same amount.

> [!WARN] `$30` must match the spindle’s real top speed (or the laser PWM maximum). If `$30=1000` while the spindle runs to 24,000 RPM, an `S12000` in the program is clipped to maximum: the spindle goes full speed.

## Module 4 — Homing, jogging, work zero

1. **Homing**: `$H` (or the Home button). With `$22=1`, grbl starts in alarm until homing is done; that is on purpose.
2. **Jogging**: UGS buttons send `$J=` commands; grbl rejects a jog that would leave the travel (`error:15`) when soft limits are on.
3. **Work zero**: bring the tool to the program’s zero, then “Reset Zero” on X, Y, Z. UGS writes the active offset (often `G54`).
4. **Z probe**: with a touch plate, UGS runs a `G38.2` downward, then subtracts the plate thickness. Enter that thickness exactly.

> [!TIP] Before probing, touch the plate to the tool by hand (or the alligator clip) and watch for the “Pn:P” state in UGS. If nothing lights up, the probe will not trigger and the tool will plunge into the plate.

## Module 5 — Sending a program

1. Open the file (grbl post from [[vectric]], [[fusion-cam]] or [[freecad-cam]]).
2. Check the **visualiser**: size, position relative to zero, no toolpath below the table.
3. Optional: check mode `$C` so grbl reads the program without moving and reports errors.
4. Spindle on, dust collection on, hand near the stop.
5. **Send**. While cutting: `!` pauses (feed hold), `~` resumes, Ctrl-X does a soft reset.

> [!WARN] A reset (Ctrl-X or the Reset button) **during motion** gives `ALARM:3`: grbl no longer guarantees position. Re-home before resuming. Feed hold keeps position.

## Module 6 — Common alarms and errors

| Message | Meaning (grbl wiki) | What to do |
|---|---|---|
| `ALARM:1` | Hard limit triggered | Position lost: back off, `$X`, re-home `$H` |
| `ALARM:2` | Program target exceeds travel | Work zero misplaced or part too big; `$X`, fix |
| `ALARM:3` | Reset during motion | Re-home |
| `ALARM:4` / `ALARM:5` | Probe already triggered / no contact within travel | Check wire, plate, probe distance |
| `ALARM:8` | Switch does not clear on pull-off | Increase `$27`, check wiring |
| `ALARM:9` | Switch not found during homing | Wiring, `$5`, `$23`, travel `$130`–`$132` |
| `error:9` | G-code locked out in alarm | `$X` or `$H` first |
| `error:20` | Unsupported command | Non-grbl post |
| `error:22` | Feed rate not set | Post wrote no `F` before the first `G1` |

> [!KEY] `$X` clears the alarm lock but fixes nothing. After `ALARM:1` or `ALARM:3`, position is doubtful: re-home.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Wrong steps per mm | Part the wrong size | Calibrate over a long distance |
| `$30` does not match the spindle | Wrong spindle speed | Enter the real max speed |
| Non-grbl post | `error:20`, program stops | Pick the grbl post |
| Wrong probe plate thickness | Cut too deep or in the air | Measure the plate with calipers |
| Work zero set before homing | Soft limits wrong | `$H` first, zero after |
| `$X` after a hard limit without re-homing | Wrong position | Always re-home with `$H` |

## Checklist before the first chip

- [ ] `$$` saved to a dated file
- [ ] Axis directions correct when jogging
- [ ] Steps per mm calibrated
- [ ] Homed with `$H`
- [ ] Work zero set, probe thickness correct
- [ ] grbl post, visualiser checked
- [ ] Dust collection, safety glasses, hand near the stop

## FAQ

### grbl or grblHAL?
grbl 1.1 runs on 8-bit boards (Arduino Uno) and will not get major new features. grblHAL runs on 32-bit boards, keeps grbl compatibility and adds features (more axes, networking, tool change depending on the board).

### Can grbl run a plasma table?
For simple setups, yes, but with no native height control. For plasma, a control with THC is better: [[linuxcnc]] or [[firecontrol]].

### Why does UGS show “ok” but nothing moves at first?
grbl first fills its planner buffer; it answers several lines before starting. That is normal.

## For Michaël to review

- The recommended grbl post for the routers you see most often.
- The standard probe plate thickness used in the shop.

## Sources

- [Universal Gcode Sender — official site](https://winder.github.io/ugs_website/), consulted November 28, 2026.
- [UGS — Download (version 2.1.30)](https://winder.github.io/ugs_website/download/), consulted November 28, 2026.
- [grbl — Wiki, v1.1 Configuration](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Configuration), consulted November 28, 2026.
- [grbl — Wiki, v1.1 Commands ($H, $X, $C, $J=, real-time)](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Commands), consulted November 28, 2026.
- [grbl — Wiki, v1.1 Interface (error and alarm codes)](https://github.com/gnea/grbl/wiki/Grbl-v1.1-Interface), consulted November 28, 2026.
- [grblHAL](https://github.com/grblHAL), consulted November 28, 2026.
- [Carbide 3D — GRBL Alarm Codes](https://guides.carbide3d.com/faq/error-codes/): alarm codes and re-homing (independent source). Consulted November 28, 2026.
- [CNCCookbook — GRBL Alarm and Error Codes](https://www.cnccookbook.com/grbl-alarm-error-codes/): $X unlock, $H re-home after ALARM:1. Consulted November 28, 2026.
