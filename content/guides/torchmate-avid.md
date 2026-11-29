---
id: torchmate-avid
hub: software
group: control
order: 67
mono: TA
nav: Torchmate et Avid CNC | Torchmate and Avid CNC
kicker: Logiciel · tables plasma | Software · plasma tables
level: debutant
schema: HowTo
tags: torchmate, accumove, vmd, visual machine designer, torchmate cnc 4, avid cnc, mach4, sheetcam, thc, anti-dive, m62, m63, plasma table
related: sheetcam, mach, thc-hunting, fusion-plasma-posts
fr_slug: torchmate-avid-cnc-plasma
en_slug: torchmate-avid-cnc-plasma
fr_title: Tables plasma Torchmate et Avid CNC : logiciels, posts et contrôle de hauteur
en_title: Torchmate and Avid CNC plasma tables: software, posts and height control
fr_desc: Torchmate (Accumove, VMD, Torchmate CNC 4) et Avid CNC (Mach4 + SheetCam) : quelle chaîne logicielle, quel post, comment activer ou bloquer le THC par opération et régler l’anti-plongée.
en_desc: Torchmate (Accumove, VMD, Torchmate CNC 4) and Avid CNC (Mach4 + SheetCam): which software chain, which post, how to allow or inhibit THC per operation and tune anti-dive.
reviewed: 2026-11-28
---
=== fr
Torchmate (Lincoln Electric Cutting Systems) et Avid CNC sont deux marques de tables plasma très présentes dans les petits ateliers nord-américains. Leur point commun : une **chaîne en trois logiciels** — CAO (dessin/DXF), FAO (parcours et G-code) et commande (mouvement et contrôle de hauteur). Ce guide présente les deux chaînes, les réglages THC documentés par Avid avec deux exemples chiffrés, et les précautions propres à Torchmate.

## Module 1 — Les chaînes logicielles

| Marque | CAO | FAO | Commande |
|---|---|---|---|
| Avid CNC | Tout logiciel qui exporte un DXF (Avid cite VCarve Pro) | **SheetCam** avec le post et les jeux d’outils Avid | **Mach4** (mouvement et THC) |
| Torchmate (selon génération) | Torchmate CAD ou tout DXF | Torchmate CAD, SheetCam ou Fusion selon le post | **Visual Machine Designer (VMD)** pour Accumove 2 et 3 ; **Torchmate CNC 4.x** pour les générateurs de signaux USB 501A |

> [!WARN] Torchmate avertit sur sa page de téléchargement qu’utiliser Torchmate CNC 4 sans avoir acheté la mise à niveau, puis revenir à une ancienne version, peut **endommager le micrologiciel** du générateur de signaux. Vérifiez votre modèle et contactez le soutien technique avant toute mise à jour.

## Module 2 — Avid CNC : THC par opération dans SheetCam

Avid explique que SheetCam peut écrire, dans le G-code, la vitesse de coupe, la **tension d’arc cible** et des codes pour **autoriser ou bloquer le THC** :

| Besoin | Extrait de code (*code snippet*) de l’opération | Règles de trajet |
|---|---|---|
| THC voulu | `M62P4` (THC autorisé) | Règles par défaut, actives |
| THC non voulu | `M63P4` (THC bloqué) | Aucune |

Les **règles de trajet** (*path rules*) bloquent automatiquement le THC sur certaines géométries (petits trous, coins) où la tension d’arc monte quand la machine ralentit.

## Module 3 — Avid CNC : réglages THC dans Mach4

- **Profil matière** (FLAT, MODERATE, SEVERE) : règle la vitesse du THC et l’anti-plongée ; Avid recommande FLAT sauf tôle très gondolée.
- **Sensibilité haut / bas** : 100 = valeurs précalculées ; à modifier seulement si le profil ne suffit pas.
- **Journal THC** : enregistre la tension pendant la coupe ; on peut **marquer** le journal à un endroit problématique pour le diagnostic.

Avid rappelle que la tension d’arc est une mesure **indirecte** de la hauteur : elle grimpe aux entrées/sorties, dans les coins serrés, les petits trous et au-dessus des vides (pièces déjà coupées). Sans anti-plongée, le THC réagit en **descendant la torche**. Voir [[thc-hunting]].

Le guide Mach4 d’Avid documente aussi : sensibilités réglables de **10 à 200 %** ; délai après Arc OK (en secondes) ; anti-plongée sur la vitesse, en **pourcentage de l’avance XY programmée** ; anti-plongée sur la tension, en **pourcentage au-dessus de la tension moyenne** (ATV), moyenne calculée sur un tampon d’au plus **800 ms**.

> [!EXAMPLE] **Choisir le profil.** Avid indique qu’une pente de **5 %** (0,6 po sur 12 po) passe sans problème en FLAT. Une tôle qui se soulève de 0,4 po sur 12 po fait 0,4 ÷ 12 ≈ **3,3 %** : FLAT suffit. Une tôle mince qui ondule de 1 po sur 12 po (≈ 8,3 %) justifie d’essayer MODERATE.

> [!EXAMPLE] **Anti-plongée sur la tension** (valeurs d’illustration). Tension moyenne (ATV) de 120 V, seuil à 10 % : le THC se bloque dès que la tension instantanée dépasse 120 × 1,10 = **132 V**, par exemple en passant au-dessus d’une pièce déjà tombée. Plus le tampon ATV est long (jusqu’à 800 ms), plus la moyenne réagit lentement.

## Module 4 — Torchmate : à retenir

- Identifier la génération de commande (Accumove 2, 3 ou plus récent ; générateur USB 501A) avant de choisir logiciel et post.
- VMD propose une bibliothèque de formes simples et la répétition de pièces sans CAO.
- Dans Fusion, la bibliothèque contient un post *Torchmate 3.0 Mill/Plasma* ; d’autres commandes demandent des codes M d’allumage particuliers : validez avec Torchmate (voir [[fusion-plasma-posts]]).

## Module 5 — Liste de vérification de mise en service

- [ ] Version exacte de la commande et du logiciel notée
- [ ] Post fourni par le fabricant installé dans la FAO
- [ ] Outils plasma créés à partir de la charte de la source plasma (voir [[cut-charts]])
- [ ] THC autorisé/bloqué selon l’opération ; anti-plongée active
- [ ] Coupe test, journal THC conservé si problème

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Post générique au lieu du post de la marque | Codes d’allumage ou THC absents | Installer le post officiel |
| THC actif sur les petits trous | Plongée, trous ratés | Règles de trajet ou M63P4 sur l’opération |
| Mise à jour de logiciel sans vérifier la compatibilité | Micrologiciel endommagé (selon Torchmate) | Contacter le soutien Torchmate d’abord |
| Profil SEVERE par défaut | Torche nerveuse, plongées | FLAT jusqu’à environ 5 % de pente, puis ajuster |

## FAQ

### Puis-je utiliser Fusion avec une Avid ?
Avid documente surtout SheetCam ; un post Fusion compatible Mach4 plasma peut fonctionner, mais les codes THC d’Avid doivent être reproduits. SheetCam reste la voie documentée.

### Ma tension d’arc affichée ne correspond pas à la charte : est-ce grave ?
L’affichage varie avec les consommables et la machine ; partez de la charte, puis ajustez la cible selon la qualité observée.

## À valider en atelier (Michaël)

- Vos réglages Mach4 (profil, sensibilités, seuils d’anti-plongée) sur une Avid réelle ; le seuil de 10 % de l’exemple est une illustration.
- Les générations Torchmate rencontrées chez vos clients.

## Sources

- [Avid CNC — Plasma introduction (CAD, SheetCam, Mach4)](https://www.avidcnc.com/support/instructions/software/plasma/), consulté le 28 novembre 2026.
- [Avid CNC — Mach4 Plasma Users Guide (THC, anti-plongée)](https://www.avidcnc.com/support/instructions/software/plasmaUsersGuide/), consulté le 28 novembre 2026.
- [Avid CNC — SheetCam Software Setup (M62P4/M63P4)](https://www.avidcnc.com/support/instructions/software/sheetcamSoftwareSetup/), consulté le 28 novembre 2026.
- [Torchmate — Driver Software Downloads (VMD, Torchmate CNC 4)](https://torchmate.com/training-header/driver-software/driver-software-downloads), consulté le 28 novembre 2026.
- [LinuxCNC — Plasma Cutting Primer](https://linuxcnc.org/docs/stable/html/plasma/plasma-cnc-primer.html) : la tension d’arc mesure la hauteur indirectement ; anti-plongée en coin et sur les vides (source indépendante). Consulté le 28 novembre 2026.
=== en
Torchmate (Lincoln Electric Cutting Systems) and Avid CNC are two plasma table brands common in small North American shops. What they share: a **three-program chain** — CAD (drawing/DXF), CAM (toolpaths and G-code) and control (motion and height control). This guide covers both chains, the THC settings Avid documents with two worked examples, and the precautions specific to Torchmate.

## Module 1 — The software chains

| Brand | CAD | CAM | Control |
|---|---|---|---|
| Avid CNC | Any software that exports DXF (Avid mentions VCarve Pro) | **SheetCam** with Avid’s post and toolsets | **Mach4** (motion and THC) |
| Torchmate (by generation) | Torchmate CAD or any DXF | Torchmate CAD, SheetCam or Fusion depending on the post | **Visual Machine Designer (VMD)** for Accumove 2 and 3; **Torchmate CNC 4.x** for USB 501A signal generators |

> [!WARN] Torchmate warns on its download page that using Torchmate CNC 4 without buying the upgrade, then reverting to an older version, can **damage the signal generator’s firmware**. Check your model and contact tech support before any upgrade.

## Module 2 — Avid CNC: THC per operation in SheetCam

Avid explains that SheetCam can write cut speed, **target arc voltage** and codes to **allow or inhibit THC** into the G-code:

| Need | Operation code snippet | Path rules |
|---|---|---|
| THC wanted | `M62P4` (THC allowed) | Default rules, enabled |
| THC not wanted | `M63P4` (THC inhibited) | None |

**Path rules** automatically inhibit THC on some geometry (small holes, corners) where arc voltage rises as the machine slows.

## Module 3 — Avid CNC: THC settings in Mach4

- **Material profile** (FLAT, MODERATE, SEVERE): sets THC speed and anti-dive; Avid recommends FLAT unless the sheet is badly warped.
- **Up / down sensitivity**: 100 = precalculated values; change only if the profile isn’t enough.
- **THC log**: records voltage while cutting; you can **mark** the log at a problem spot for diagnosis.

Avid points out that arc voltage is an **indirect** height measurement: it climbs at lead-ins/outs, tight corners, small holes and over voids (already-cut parts). Without anti-dive, the THC responds by **driving the torch down**. See [[thc-hunting]].

Avid’s Mach4 guide also documents: sensitivities adjustable from **10 to 200%**; delay after Arc OK (in seconds); velocity anti-dive as a **percentage of programmed XY feed rate**; voltage anti-dive as a **percentage above average tip volts** (ATV), averaged over a buffer of at most **800 ms**.

> [!EXAMPLE] **Choosing the profile.** Avid says a **5%** slope (0.6 in over 12 in) is handled easily by FLAT. A sheet lifting 0.4 in over 12 in is 0.4 ÷ 12 ≈ **3.3%**: FLAT is enough. Thin sheet waving 1 in over 12 in (≈ 8.3%) justifies trying MODERATE.

> [!EXAMPLE] **Voltage anti-dive** (illustrative values). Average tip volts (ATV) of 120 V, 10% threshold: the THC locks as soon as instantaneous voltage exceeds 120 × 1.10 = **132 V**, for example when crossing a part that has already dropped. The longer the ATV buffer (up to 800 ms), the slower the average responds.

## Module 4 — Torchmate: what to remember

- Identify the control generation (Accumove 2, 3 or newer; USB 501A signal generator) before choosing software and post.
- VMD offers a basic shape library and part arrays without CAD.
- In Fusion, the library includes a *Torchmate 3.0 Mill/Plasma* post; other controls need specific torch M-codes: validate with Torchmate (see [[fusion-plasma-posts]]).

## Module 5 — Commissioning checklist

- [ ] Exact control and software version written down
- [ ] Manufacturer’s post installed in CAM
- [ ] Plasma tools built from the plasma source’s chart (see [[cut-charts]])
- [ ] THC allowed/inhibited per operation; anti-dive on
- [ ] Test cut, THC log kept if there’s a problem

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Generic post instead of the brand’s post | Missing torch-on or THC codes | Install the official post |
| THC active on small holes | Dives, bad holes | Path rules or M63P4 on the operation |
| Software upgrade without checking compatibility | Damaged firmware (per Torchmate) | Contact Torchmate support first |
| SEVERE profile by default | Twitchy torch, dives | FLAT up to about a 5% slope, then adjust |

## FAQ

### Can I use Fusion with an Avid?
Avid mainly documents SheetCam; a Fusion post compatible with Mach4 plasma can work, but Avid’s THC codes must be reproduced. SheetCam is the documented path.

### My displayed arc voltage doesn’t match the chart: is that bad?
The reading varies with consumables and machine; start from the chart, then adjust the target to the quality you see.

## For Michaël to review

- Your Mach4 settings (profile, sensitivities, anti-dive thresholds) on a real Avid; the 10% threshold in the example is an illustration.
- The Torchmate generations you meet at customers.

## Sources

- [Avid CNC — Plasma introduction (CAD, SheetCam, Mach4)](https://www.avidcnc.com/support/instructions/software/plasma/), consulted November 28, 2026.
- [Avid CNC — Mach4 Plasma Users Guide (THC, anti-dive)](https://www.avidcnc.com/support/instructions/software/plasmaUsersGuide/), consulted November 28, 2026.
- [Avid CNC — SheetCam Software Setup (M62P4/M63P4)](https://www.avidcnc.com/support/instructions/software/sheetcamSoftwareSetup/), consulted November 28, 2026.
- [Torchmate — Driver Software Downloads (VMD, Torchmate CNC 4)](https://torchmate.com/training-header/driver-software/driver-software-downloads), consulted November 28, 2026.
- [LinuxCNC — Plasma Cutting Primer](https://linuxcnc.org/docs/stable/html/plasma/plasma-cnc-primer.html): arc voltage is an indirect height measure; anti-dive in corners and over voids (independent source). Consulted November 28, 2026.
