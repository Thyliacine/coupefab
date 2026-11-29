---
id: firecontrol
hub: software
group: control
order: 30
mono: Fi
nav: FireControl (Langmuir) | FireControl (Langmuir)
kicker: Logiciel · commande plasma | Software · plasma control
level: debutant
schema: HowTo
tags: firecontrol, langmuir, crossfire, crossfire pro, xr, thc, smart voltage, voltage tolerance, torch speed cutoff, z-speed factor, run from here, manual nest, dry run, plasma
related: plasma-cutting, fusion-cam, sheetcam, plasma-troubleshooting
fr_slug: firecontrol-langmuir
en_slug: firecontrol-langmuir
fr_title: FireControl (Langmuir) : charger, ajuster et couper sur CrossFire, PRO et XR
en_title: FireControl (Langmuir): load, adjust and cut on CrossFire, PRO and XR
fr_desc: Le logiciel de commande gratuit des tables Langmuir : chargement du G-code, mise à l’échelle, essai à blanc, reprise de coupe, délai de perçage, et contrôle de hauteur (THC) avec SMART Voltage et coupure par vitesse.
en_desc: The free control software for Langmuir tables: loading G-code, scaling, dry run, run-from-here, pierce delay, and torch height control (THC) with SMART Voltage and speed cutoff.
reviewed: 2026-11-28
---
=== fr
**FireControl** est le logiciel de commande **gratuit** des tables plasma Langmuir Systems (CrossFire, CrossFire PRO, CrossFire XR). Il se branche en USB sur la boîte électronique de la table, lit le G-code produit par la FAO et pilote la table, la torche et le contrôle de hauteur (THC). Il est simple, mais il ne pardonne pas un programme fait avec le mauvais post. Voici comment l’utiliser, du chargement du fichier à la reprise après une perte d’arc.

## Module 1 — Installer et brancher

- **Configuration requise** (selon Langmuir) : Windows 7+ ou macOS 10.13+, processeur 64 bits, 4 Go de mémoire, OpenGL 3.0, un port USB 2.0.
- Installez FireControl **avant** de brancher la table. Au premier branchement, Windows 10 et les versions plus récentes installent le pilote série USB tout seuls ; Windows 7 et 8 demandent une installation manuelle du pilote.
- FireControl se connecte automatiquement : « CrossFire » s’affiche en haut à droite. Si le module THC est installé, il apparaît aussi.
- Mise à jour : menu Aide → Rechercher des mises à jour.

> [!TIP] Utilisez un PC réservé à la table, sans mises à jour automatiques en pleine coupe, et un câble USB court et en bon état, éloigné des câbles de la torche. Les parasites du plasma sont une cause classique de déconnexion.

## Module 2 — Le bon post-processeur, sinon rien

FireControl ne fait tourner que des programmes faits avec un **post-processeur approuvé par Langmuir** pour la FAO (Fusion ou SheetCam, sur la page de téléchargements de Langmuir). Un programme fait avec un autre post n’a pas le bon formatage, ni les boucles de palpage de la tôle (IHS), ni les codes d’activation du THC.

> [!WARN] La page de téléchargements de Langmuir offre aussi des posts **CutControl** : ceux-là sont pour la fraiseuse MR-1, pas pour les tables plasma. Prenez le post **FireControl**.

Voir [[fusion-cam]], [[sheetcam]] et [[post-processors]].

## Module 3 — Charger et vérifier le programme

1. **Charger** le programme : FireControl le **valide** ligne par ligne et indique la ligne fautive s’il y a une erreur.
2. Regarder le **visualiseur** : coupes en orange, déplacements rapides en bleu, position de la torche en croix blanche.
3. Au besoin, **mettre à l’échelle** ou **pivoter** le programme sans repasser par la FAO.
4. **Zéro de travail** : placez la torche sur le coin de la tôle et mettez X et Y à zéro.
5. Déplacez la torche aux limites du programme pour vérifier qu’il tient sur la tôle et dans la course de la machine.

> [!TIP] Le déplacement manuel a quatre pas fixes (1/16, 1/8, 1/4 et 1 po). La touche **Tab** bascule entre déplacement continu et pas de 1/16 po : rapide pour arriver au coin, précis pour se placer.

## Module 4 — Avant d’appuyer sur Démarrer

Langmuir donne cette liste dans son guide ; suivez-la à chaque tôle :

- [ ] Torche mise à zéro au bon endroit sur la tôle
- [ ] Programme vérifié dans la course de la machine, rien dans le chemin de la torche
- [ ] Assez de mou dans le câble de torche pour tout le parcours
- [ ] **Pince de masse** sur le bouchon de vidange du bac à eau (sur une XR : directement sur la pièce)
- [ ] Rien d’inflammable à portée de l’arc ; mains loin des points de pincement
- [ ] Équipement de protection selon le fabricant de la source plasma

**Essai à blanc** (Dry Run) : la machine suit le programme **sans allumer la torche ni bouger le Z**. Faites-le sur chaque nouvelle tôle ou nouveau programme.

Raccourcis : **Alt + R** démarrer, **barre d’espace** pause, **Alt + S** arrêt. La pause et l’arrêt coupent la torche.

## Module 5 — Pendant la coupe : les corrections en direct

- **Correction d’avance** (Feed Rate Override) : accélérer ou ralentir la coupe en cours.
- **Correction du délai de perçage** (Pierce Delay Override) : allonger ou raccourcir le délai sans reposter.
- **Départ manuel de la torche** : un interrupteur « Enable » à activer avant ; à n’utiliser que si la zone est sûre.
- **Retour au zéro XY** : la torche y va en rapide (300 po/min selon Langmuir). Regardez qu’elle a un chemin libre.

> [!NOTE] Si vous devez corriger la vitesse en permanence, le problème est dans la FAO ou dans le tableau de coupe : corrigez-le à la source. Voir [[cut-charts]].

## Module 6 — Le contrôle de hauteur (THC)

Le module THC Langmuir se branche sur la carte de commande de la table et lit la tension d’arc. Ses réglages se font dans le panneau THC de FireControl.

| Réglage | Ce qu’il fait | Défaut (guide Langmuir) |
|---|---|---|
| **Tension nominale** | La tension que le THC cherche à garder (1 à 300 V) | 0 = SMART Voltage |
| **SMART Voltage** | Lit la tension au début de chaque boucle de coupe, juste après le palpage, et la garde comme consigne pour cette boucle | Actif à 0 V |
| **Tolérance de tension** | Plage dans laquelle le THC ne corrige pas (0,1 à 10 V) | 1,5 V |
| **Coupure par vitesse** (Torch Speed Cutoff) | Fige le THC quand la vitesse réelle tombe sous un pourcentage de la vitesse programmée (1 à 100 %) | 85 % |
| **Facteur de vitesse Z** (Z-Speed Factor) | Vitesse du Z en pourcentage de la vitesse XY | 5 % |

> [!EXAMPLE] **Lire les réglages sur une coupe.** Programme à 100 po/min, consigne 120 V, tolérance ±1,5 V, coupure à 85 %, facteur Z à 5 %.
> - Entre 118,5 et 121,5 V, le THC ne bouge pas la torche.
> - Dans un coin ou un petit trou, dès que la vitesse réelle descend sous 85 po/min, le THC se fige : la torche ne plonge pas.
> - En pleine vitesse, le Z peut corriger à 5 po/min au plus (5 % de 100).
> Si une tôle très gondolée dépasse ce que le Z peut suivre, on augmente le facteur Z ; si la torche oscille, voir [[thc-hunting]].

> [!WARN] Les corrections du THC n’apparaissent **pas** dans l’affichage Z : le système est en boucle ouverte. On les voit sur les voyants du panneau et sur l’accouplement de la vis du Z.

## Module 7 — Perte d’arc et reprise : « Reprendre d’ici »

1. La torche s’arrête au milieu d’une coupe. Notez la **ligne** de G-code en surbrillance.
2. Trouvez et corrigez la cause : consommables usés, masse mal serrée, pression d’air, tôle qui a bougé. Voir [[plasma-troubleshooting]] et [[consumables]].
3. Dans la liste du G-code, sélectionnez la ligne et cliquez **Reprendre d’ici** (Run From Here).
4. FireControl remonte au **début de la boucle de coupe** (on ne peut pas repartir au milieu d’une boucle) et demande confirmation.
5. La position de travail a été gardée à la pause : pas besoin de refaire le zéro, tant que la tôle n’a pas bougé.

> [!TIP] Avant de reprendre, faites un essai à blanc de la première boucle si la tôle a pu bouger. Une pièce recoupée à 2 mm à côté est perdue de toute façon.

## Module 8 — Les outils pratiques : coupe droite et imbrication manuelle

- **Coupe droite** (Straight Cut) : génère un programme de coupe en ligne droite (direction, longueur, vitesse, palpage, délai de perçage) sans FAO. Idéal pour recouper une tôle. Il faut d’abord mettre tous les axes à zéro.
- **Imbrication manuelle** (Manual Nest) : après une pièce, choisissez une direction sur le pavé X/Y ; FireControl décale le zéro pour couper la même pièce à côté. On répète jusqu’à la quantité voulue.
- **Répétition** (Patterning) : plusieurs copies du programme à la volée.

Pour de vraies séries, imbriquez plutôt dans la FAO : voir [[nesting]].

## Erreurs fréquentes

| Erreur | Ce qu’on voit | Correction |
|---|---|---|
| Programme fait avec un autre post | Refusé ou sans THC ni palpage | Post Langmuir pour FireControl |
| Masse mal placée | Arc instable, perte d’arc | Bouchon du bac (CrossFire) ou pièce (XR) |
| Coupure par vitesse trop basse | Torche qui plonge dans les coins | Revenir vers 85 % |
| Facteur Z trop haut | Torche qui oscille | Revenir vers 5 % |
| Pas d’essai à blanc | Programme hors tôle | Essai à blanc à chaque nouvelle tôle |
| Reprise sans vérifier la tôle | Pièce décalée | Vérifier, essai à blanc de la boucle |

## FAQ

### FireControl fonctionne-t-il avec d’autres tables ?
Il est conçu pour les tables CrossFire de Langmuir et leur carte de commande, et se verrouille tant qu’il n’est pas connecté à cette électronique.

### Faut-il le module THC ?
Pour de la tôle mince qui gondole à la chaleur, il aide beaucoup. Sans THC, la torche reste à la hauteur fixée par le palpage pendant toute la boucle.

### SMART Voltage ou tension fixe ?
SMART Voltage est le réglage par défaut et s’adapte à chaque boucle. Une tension fixe se justifie quand vous avez une valeur fiable tirée du tableau de coupe pour une épaisseur donnée.

## À valider en atelier (Michaël)

- Retour d’utilisateurs CrossFire sur les réglages THC (tolérance, coupure, facteur Z) par épaisseur.
- Quelle version du post Langmuir correspond aux tables vues en atelier.

## Sources

- [Langmuir Systems — FireControl](https://www.langmuirsystems.com/pages/firecontrol), consulté le 28 novembre 2026.
- [Langmuir Systems — Guide d’utilisation de FireControl (CUT with FireControl)](https://www.langmuirsystems.com/pages/firecontrol-guide).
- [Langmuir Systems — Guide du THC](https://www.langmuirsystems.com/pages/thc-guide).
- [Langmuir Systems — Téléchargements (logiciels et posts)](https://www.langmuirsystems.com/pages/downloads).

=== en
**FireControl** is the **free** control software for Langmuir Systems plasma tables (CrossFire, CrossFire PRO, CrossFire XR). It plugs into the table’s electronics box over USB, reads the G-code your CAM produced and runs the table, torch and torch height control (THC). It’s simple, but it doesn’t forgive a program made with the wrong post. Here’s how to use it, from loading the file to restarting after a lost arc.

## Module 1 — Install and connect

- **System requirements** (per Langmuir): Windows 7+ or macOS 10.13+, 64-bit processor, 4 GB RAM, OpenGL 3.0, one USB 2.0 port.
- Install FireControl **before** plugging in the table. On first connection, Windows 10 and later install the USB serial driver automatically; Windows 7 and 8 need a manual driver install.
- FireControl connects automatically: “CrossFire” shows in the top right. If the THC module is installed, it appears too.
- Updates: Help menu → Check for Updates.

> [!TIP] Use a PC dedicated to the table, with no automatic updates mid-cut, and a short USB cable in good shape, kept away from the torch leads. Plasma noise is a classic cause of disconnects.

## Module 2 — The right post processor, or nothing

FireControl only runs programs made with a **Langmuir-approved post processor** for your CAM (Fusion or SheetCam, on Langmuir’s downloads page). A program from another post lacks the right formatting, the plate-sensing (IHS) loops and the THC activation codes.

> [!WARN] Langmuir’s downloads page also offers **CutControl** posts: those are for the MR-1 mill, not the plasma tables. Take the **FireControl** post.

See [[fusion-cam]], [[sheetcam]] and [[post-processors]].

## Module 3 — Load and check the program

1. **Load** the program: FireControl **validates** it line by line and shows the faulty line if there’s an error.
2. Look at the **visualizer**: cuts in orange, rapids in blue, torch position as a white crosshair.
3. If needed, **scale** or **rotate** the program without going back to CAM.
4. **Work zero**: put the torch on the plate corner and zero X and Y.
5. Jog to the program extents to check it fits on the plate and inside machine travel.

> [!TIP] Step jogging has four fixed steps (1/16, 1/8, 1/4 and 1 in). The **Tab** key toggles between continuous jog and 1/16 in steps: fast to reach the corner, precise to position.

## Module 4 — Before you hit Start

Langmuir gives this list in its guide; follow it on every sheet:

- [ ] Torch zeroed in the right spot on the plate
- [ ] Program checked inside machine travel, nothing in the torch path
- [ ] Enough slack in the torch lead for the whole path
- [ ] **Work clamp** on the water table drain plug (on an XR: directly on the work piece)
- [ ] Nothing flammable within reach of the arc; hands clear of pinch points
- [ ] Protective equipment per the plasma cutter maker

**Dry Run**: the machine follows the program **without firing the torch or moving Z**. Do it on every new sheet or program.

Shortcuts: **Alt + R** start, **space bar** pause, **Alt + S** stop. Pause and stop shut the torch off.

## Module 5 — During the cut: live overrides

- **Feed Rate Override**: speed up or slow down the running cut.
- **Pierce Delay Override**: lengthen or shorten the delay without reposting.
- **Manual torch fire**: an “Enable” toggle must be switched on first; only use it when the area is safe.
- **Go to XY zero**: the torch rapids there (300 IPM per Langmuir). Make sure it has a clear path.

> [!NOTE] If you have to override speed all the time, the problem is in CAM or the cut chart: fix it at the source. See [[cut-charts]].

## Module 6 — Torch height control (THC)

The Langmuir THC module plugs into the table’s control board and reads arc voltage. Its settings live in FireControl’s THC panel.

| Setting | What it does | Default (Langmuir guide) |
|---|---|---|
| **Nominal voltage** | The voltage THC tries to hold (1 to 300 V) | 0 = SMART Voltage |
| **SMART Voltage** | Reads the voltage at the start of each cut loop, right after plate sensing, and holds it as the target for that loop | On at 0 V |
| **Voltage tolerance** | Band in which THC makes no correction (0.1 to 10 V) | 1.5 V |
| **Torch Speed Cutoff** | Freezes THC when real speed drops below a percentage of programmed speed (1 to 100%) | 85% |
| **Z-Speed Factor** | Z speed as a percentage of XY speed | 5% |

> [!EXAMPLE] **Reading the settings on a cut.** Program at 100 IPM, target 120 V, tolerance ±1.5 V, cutoff at 85%, Z factor 5%.
> - Between 118.5 and 121.5 V, THC doesn’t move the torch.
> - In a corner or small hole, as soon as real speed drops below 85 IPM, THC freezes: the torch doesn’t dive.
> - At full speed, Z can correct at no more than 5 IPM (5% of 100).
> If very warped plate outruns what Z can follow, raise the Z factor; if the torch hunts, see [[thc-hunting]].

> [!WARN] THC corrections do **not** show on the Z readout: the system is open-loop. You see them on the panel LEDs and on the Z screw coupler.

## Module 7 — Lost arc and restart: Run From Here

1. The torch stops mid-cut. Note the highlighted G-code **line**.
2. Find and fix the cause: worn consumables, loose ground, air pressure, plate that moved. See [[plasma-troubleshooting]] and [[consumables]].
3. In the G-code list, select the line and click **Run From Here**.
4. FireControl goes back to the **start of the cut loop** (you can’t restart mid-loop) and asks you to confirm.
5. The work position was kept at the pause: no need to re-zero, as long as the plate hasn’t moved.

> [!TIP] Before restarting, dry-run the first loop if the plate may have moved. A part recut 2 mm off is scrap anyway.

## Module 8 — Handy tools: straight cut and manual nest

- **Straight Cut**: generates a straight-line cutting program (direction, length, speed, plate sensing, pierce delay) without CAM. Ideal for trimming a sheet. Zero all axes first.
- **Manual Nest**: after a part, pick a direction on the X/Y pad; FireControl shifts zero to cut the same part alongside. Repeat until you have the quantity.
- **Patterning**: multiple copies of the program on the fly.

For real production runs, nest in CAM instead: see [[nesting]].

## Common mistakes

| Mistake | What you see | Fix |
|---|---|---|
| Program from another post | Rejected, or no THC or plate sensing | Langmuir post for FireControl |
| Ground clamp in the wrong place | Unstable arc, lost arc | Drain plug (CrossFire) or work piece (XR) |
| Speed cutoff too low | Torch dives in corners | Go back toward 85% |
| Z factor too high | Torch hunts | Go back toward 5% |
| No dry run | Program off the plate | Dry run every new sheet |
| Restart without checking the plate | Part offset | Check, dry-run the loop |

## FAQ

### Does FireControl work with other tables?
It’s designed for Langmuir’s CrossFire tables and their control board, and stays locked until it connects to that electronics.

### Do I need the THC module?
For thin sheet that warps from heat, it helps a lot. Without THC, the torch stays at the height set by plate sensing for the whole loop.

### SMART Voltage or fixed voltage?
SMART Voltage is the default and adapts to each loop. A fixed voltage makes sense when you have a reliable value from the cut chart for a given thickness.

## For Michaël to review

- Feedback from CrossFire users on THC settings (tolerance, cutoff, Z factor) by thickness.
- Which Langmuir post version matches the tables seen in the shop.

## Sources

- [Langmuir Systems — FireControl](https://www.langmuirsystems.com/pages/firecontrol), accessed November 28, 2026.
- [Langmuir Systems — FireControl user guide (CUT with FireControl)](https://www.langmuirsystems.com/pages/firecontrol-guide).
- [Langmuir Systems — THC guide](https://www.langmuirsystems.com/pages/thc-guide).
- [Langmuir Systems — Downloads (software and posts)](https://www.langmuirsystems.com/pages/downloads).
