---
id: hypertherm-edge-phoenix
hub: software
group: control
order: 66
mono: Hy
nav: Hypertherm EDGE / Phoenix | Hypertherm EDGE / Phoenix
kicker: Logiciel · commande plasma | Software · plasma control
level: intermediaire
schema: HowTo
tags: hypertherm, edge connect, edge pro, microedge pro, phoenix, cutpro wizard, soft opcon, cut chart, arcglide, sensor thc, prónest, true hole, bevel
related: pronest, cut-charts, plasma-cutting, thc-hunting
fr_slug: hypertherm-edge-connect-phoenix
en_slug: hypertherm-edge-connect-phoenix
fr_title: Commandes Hypertherm EDGE Connect et Phoenix : prise en main pour l’opérateur
en_title: Hypertherm EDGE Connect and Phoenix controls: an operator’s first steps
fr_desc: EDGE Connect, EDGE Pro, MicroEDGE Pro et le logiciel Phoenix : charger une pièce, imbriquer, CutPro Wizard, processus et chartes de coupe, contrôle de hauteur, True Hole, et où trouver la bonne documentation.
en_desc: EDGE Connect, EDGE Pro, MicroEDGE Pro and Phoenix software: loading a part, nesting, CutPro Wizard, cut processes and charts, height control, True Hole, and where to find the right documentation.
codes: edge
reviewed: 2026-11-28
---
=== fr
Sur beaucoup de tables plasma industrielles (et certaines tables oxycoupage et jet d’eau), la commande est une **Hypertherm** : les anciennes **EDGE Pro / MicroEDGE Pro / EDGE Pro Ti** et la plateforme actuelle **EDGE Connect**. Toutes tournent le logiciel **Phoenix**. Selon Hypertherm, EDGE Connect communique en EtherCAT avec le mouvement et la coupe, tourne sous Windows 10 Enterprise et se décline en EDGE Connect (CNC embarquée) et EDGE Connect TC (avec écran tactile et console matérielle). Ce guide décrit ce que l’opérateur fait dans Phoenix, une démarche par tôle, l’effet chiffré d’une tôle de travers et les conditions d’emploi de True Hole.

## Module 1 — Ce que l’opérateur fait dans Phoenix

| Tâche | Où | À retenir |
|---|---|---|
| Charger une pièce | Écran principal : bibliothèque de formes, fichier, téléchargement depuis l’hôte, import DXF | Les programmes de ProNest arrivent prêts à couper ; voir [[pronest]] |
| Disposer les pièces | Répétition (droite, décalée, imbriquée), alignement (*Align Wizard*), imbrication manuelle ou automatique | L’imbrication automatique dépend des options installées |
| Couper | **CutPro Wizard** (assistant pas à pas) ou mode manuel | Selon Hypertherm, un nouvel opérateur peut couper des pièces de production en moins de cinq minutes avec l’assistant |
| Processus et chartes | Écrans Process et Cut Chart | Chartes d’usine ou personnalisées, appelées par le programme ou par l’assistant |
| Pause / reprise | Pause, retour sur le trajet, reprise après perte d’arc | Voir la procédure exacte de votre version |
| Mouvement manuel | *Soft OpCon* (console logicielle) ou console matérielle | Prise d’origine (*Home axes*) au démarrage |

## Module 2 — Démarche type pour une tôle

1. Mise sous tension et **prise d’origine** des axes.
2. Charger la tôle, vérifier son équerrage ; utiliser l’**Align Wizard** si la tôle est de travers.
3. Charger le programme (ou le nid) ; vérifier l’aperçu.
4. Lancer le **CutPro Wizard** : choix du processus, de la matière, de l’épaisseur et du courant selon les chartes ; l’assistant indique les **consommables** à installer.
5. Vérifier les consommables, le gaz et la hauteur ; lancer.
6. Surveiller le premier perçage et la première pièce.

> [!EXAMPLE] **Pourquoi aligner : une tôle de 3 000 mm posée de travers de 0,5°.** Au bout de la tôle, le bord s’écarte de 3 000 × tan 0,5° ≈ **26 mm** de l’axe X. Avec un nid prévu à 10 mm du bord, les dernières pièces sortent de la tôle. Sur une pièce de 120 mm, l’écart n’est que d’environ 1 mm : le défaut se voit surtout sur les grands nids. L’Align Wizard fait pivoter le programme pour suivre le bord réel.

## Module 3 — Contrôle de hauteur et qualité de trou

- Le contrôle de hauteur (ArcGlide, Sensor THC ou intégré, selon l’installation) suit la **tension d’arc** des chartes ; voir [[thc-hunting]].
- **True Hole** améliore les trous sur l’acier doux en combinant gaz, courant, perçage, entrée et sortie, vitesses et coupure d’arc synchronisée. Selon Hypertherm : acier doux seulement, jusqu’à 25 mm, rapport diamètre ÷ épaisseur de **2:1 à 1:1**, source XPR ou HPRXD, logiciel ProNest, EDGE Connect ou partenaire autorisé, et pas sur table à eau dont le niveau atteint la tôle.

> [!EXAMPLE] **Tôle d’acier doux de 10 mm.** True Hole vise les trous de **10 à 20 mm** de diamètre (1:1 à 2:1). Un trou de 8 mm (0,8:1) sort de la plage nominale : selon Hypertherm, 0,5:1 est parfois possible selon la machine, sinon percer ou aléser. Sur de l’inox de 10 mm, True Hole n’apporte rien (acier doux seulement).
- La documentation Phoenix comprend des sections « problèmes de qualité » et « conseils biseau » : à lire avant d’appeler le service.

## Module 4 — Liste de vérification de quart

- [ ] Axes référencés (*Home*)
- [ ] Consommables conformes à ce que l’assistant demande
- [ ] Pression de gaz et débit (test de gaz)
- [ ] Tôle alignée, programme vérifié en aperçu
- [ ] Sauvegarde des chartes personnalisées à jour

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Modifier une charte d’usine sans la renommer | Référence d’usine perdue | Créer une charte personnalisée et la sauvegarder |
| Consommables différents de ceux du processus choisi | Mauvaise coupe, usure rapide | Suivre l’indication du CutPro Wizard |
| Tôle non alignée | Pièces hors tôle en bout de nid | Align Wizard avant la coupe |
| Attendre True Hole sur de l’inox ou un trou trop petit | Trous coniques | Vérifier matière et rapport diamètre ÷ épaisseur |
| Oublier de sauvegarder les réglages machine | Configuration perdue après une panne | Exporter les fichiers de configuration selon le manuel |

## FAQ

### Où trouver le bon manuel ?
Chez Hypertherm (bibliothèque documentaire), en choisissant votre CNC (EDGE Connect, EDGE Pro…) et la version de Phoenix ; les manuels d’installation contiennent aussi une section d’utilisation de Phoenix et de la Soft OpCon.

### Puis-je envoyer un programme Fusion ou SheetCam à une commande Phoenix ?
Oui si le post produit un format accepté par Phoenix (EIA/ESSI selon la configuration) ; validez toujours sur une chute. Voir [[fusion-plasma-posts]].

## À valider en atelier (Michaël)

- La version de Phoenix et la configuration de vos commandes.
- Les réglages de l’assistant que vos opérateurs utilisent le plus.
- Si vos sources (XPR, HPRXD) et votre logiciel ont l’option True Hole activée.

## Sources

- [Hypertherm — EDGE Connect CNC system](https://www.hypertherm.com/hypertherm/edge/edge-connect/), consulté le 28 novembre 2026.
- [Hypertherm — True Hole](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/true-hole/) : conditions d’emploi (acier doux, 2:1 à 1:1, XPR ou HPRXD). Consulté le 28 novembre 2026.
- [Hypertherm — EDGE Connect Installation and Setup Manual 809340 (copie de distributeur, PDF)](https://veracitytechs.com/docs/EDGE%20Connect%20Installation%20and%20Setup%20Manual%20%28IM_809340_R4%29%2009%20Nov%202020.pdf), consulté le 28 novembre 2026.
- [Hypertherm — Phoenix Software V9.76 Operator Manual 806400 (copie de distributeur, PDF)](https://veracitytechs.com/docs/Phoenix%20Software%20Version%209.76.0%20Operator%20Manual%20%28OM_806400_R10%29%2022%20Dec%202014.pdf), consulté le 28 novembre 2026.
=== en
Many industrial plasma tables (and some oxyfuel and waterjet tables) run a **Hypertherm** control: the older **EDGE Pro / MicroEDGE Pro / EDGE Pro Ti** and the current **EDGE Connect** platform. All run **Phoenix** software. Per Hypertherm, EDGE Connect uses EtherCAT for motion and cutting control, runs Windows 10 Enterprise and comes as EDGE Connect (embedded CNC) and EDGE Connect TC (with touchscreen and hardware operator console). This guide covers what the operator does in Phoenix, a per-sheet workflow, what a skewed sheet costs in numbers, and when True Hole applies.

## Module 1 — What the operator does in Phoenix

| Task | Where | Remember |
|---|---|---|
| Load a part | Main screen: shape library, file, download from host, DXF import | ProNest programs arrive ready to cut; see [[pronest]] |
| Arrange parts | Repeat (straight, staggered, nested), alignment (*Align Wizard*), manual or automatic nesting | Automatic nesting depends on installed options |
| Cut | **CutPro Wizard** (step-by-step) or manual mode | Hypertherm says a new operator can cut production parts in under five minutes with the wizard |
| Processes and charts | Process and Cut Chart screens | Factory or custom charts, called from the program or the wizard |
| Pause / resume | Pause, back up along the path, recover after arc loss | Check the exact procedure for your version |
| Manual motion | *Soft OpCon* (software console) or hardware console | Home axes at startup |

## Module 2 — Typical workflow for a sheet

1. Power up and **home** the axes.
2. Load the plate, check squareness; use the **Align Wizard** if it sits crooked.
3. Load the program (or nest); check the preview.
4. Run the **CutPro Wizard**: process, material, thickness and current per the charts; the wizard shows the **consumables** to install.
5. Check consumables, gas and height; start.
6. Watch the first pierce and the first part.

> [!EXAMPLE] **Why align: a 3,000 mm (about 118 in) sheet laid 0.5° out of square.** At the far end, the edge drifts 3,000 × tan 0.5° ≈ **26 mm (about 1 in)** from the X axis. With a nest planned 10 mm (3/8 in) from the edge, the last parts run off the sheet. Over a 120 mm part the error is only about 1 mm: the problem shows mostly on large nests. The Align Wizard rotates the program to follow the real edge.

## Module 3 — Height control and hole quality

- Height control (ArcGlide, Sensor THC or integrated, depending on the install) follows the charts’ **arc voltage**; see [[thc-hunting]].
- **True Hole** improves holes in mild steel by combining gas, current, pierce, lead-in and lead-out, speeds and synchronized arc shut-off. Per Hypertherm: mild steel only, up to 25 mm (1 in), diameter ÷ thickness ratio from **2:1 to 1:1**, XPR or HPRXD source, ProNest, EDGE Connect or authorized partner software, and not on water tables where the water reaches the plate.

> [!EXAMPLE] **3/8 in (10 mm) mild steel plate.** True Hole targets holes from **3/8 to 3/4 in** diameter (1:1 to 2:1). A 5/16 in hole (about 0.8:1) is outside the nominal range: per Hypertherm, 0.5:1 is sometimes possible depending on the machine, otherwise drill or ream. On 3/8 in stainless, True Hole brings nothing (mild steel only).
- The Phoenix documentation has “cut quality issues” and “bevel cutting tips” sections: read them before calling service.

## Module 4 — Shift checklist

- [ ] Axes homed
- [ ] Consumables match what the wizard asks for
- [ ] Gas pressure and flow (gas test)
- [ ] Plate aligned, program checked in preview
- [ ] Custom chart backup up to date

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Editing a factory chart without renaming it | Factory reference lost | Create a custom chart and save it |
| Consumables different from the selected process | Poor cut, fast wear | Follow the CutPro Wizard prompt |
| Plate not aligned | Parts off the sheet at the end of the nest | Align Wizard before cutting |
| Expecting True Hole on stainless or a too-small hole | Tapered holes | Check material and diameter ÷ thickness ratio |
| Not backing up machine settings | Configuration lost after a failure | Export configuration files per the manual |

## FAQ

### Where do I find the right manual?
From Hypertherm’s documentation library, choosing your CNC (EDGE Connect, EDGE Pro…) and Phoenix version; installation manuals also include a section on operating Phoenix and the Soft OpCon.

### Can I send a Fusion or SheetCam program to a Phoenix control?
Yes if the post outputs a format Phoenix accepts (EIA/ESSI depending on configuration); always validate on a drop. See [[fusion-plasma-posts]].

## For Michaël to review

- The Phoenix version and configuration of your controls.
- The wizard settings your operators use most.
- Whether your sources (XPR, HPRXD) and software have True Hole enabled.

## Sources

- [Hypertherm — EDGE Connect CNC system](https://www.hypertherm.com/hypertherm/edge/edge-connect/), consulted November 28, 2026.
- [Hypertherm — True Hole](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/true-hole/): requirements (mild steel, 2:1 to 1:1, XPR or HPRXD). Consulted November 28, 2026.
- [Hypertherm — EDGE Connect Installation and Setup Manual 809340 (distributor copy, PDF)](https://veracitytechs.com/docs/EDGE%20Connect%20Installation%20and%20Setup%20Manual%20%28IM_809340_R4%29%2009%20Nov%202020.pdf), consulted November 28, 2026.
- [Hypertherm — Phoenix Software V9.76 Operator Manual 806400 (distributor copy, PDF)](https://veracitytechs.com/docs/Phoenix%20Software%20Version%209.76.0%20Operator%20Manual%20%28OM_806400_R10%29%2022%20Dec%202014.pdf), consulted November 28, 2026.
