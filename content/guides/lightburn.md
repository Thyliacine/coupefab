---
id: lightburn
hub: software
group: cam
order: 70
mono: LB
nav: LightBurn | LightBurn
kicker: Logiciel · laser | Software · laser
level: debutant
schema: HowTo
tags: lightburn, laser, diode, co2, fiber, galvo, ruida, grbl, material test, cut settings, layers, kerf offset, tabs, job origin, frame, cut order
related: fiber-laser, kerf, safety, dxf-best-practices
fr_slug: lightburn-laser
en_slug: lightburn-laser
fr_title: LightBurn : configurer sa machine laser, ses calques et ses paramètres de coupe
en_title: LightBurn: set up your laser, layers and cut settings
fr_desc: Core ou Pro selon le contrôleur (GCode, DSP Ruida, galvo), ajout de la machine, calques par couleur, vitesse et puissance, grille de test de matériau et compensation du kerf.
en_desc: Core or Pro depending on the controller (GCode, Ruida DSP, galvo), adding the machine, colour layers, speed and power, material test grid and kerf offset.
reviewed: 2026-11-28
---
=== fr
**LightBurn** est un logiciel commercial pour préparer et piloter les lasers à diode, les CO₂ à contrôleur DSP et les galvos de marquage. Il dessine, range les objets par calques et envoie le travail directement à la machine. Il se règle comme n’importe quelle machine de coupe : bon contrôleur, bonne origine, paramètres testés sur une chute, puis un cadrage avant chaque travail.

## Module 1 — Choisir la licence selon le contrôleur

| Licence | Contrôleurs | Prix (USD, vérifié le 28 novembre 2026) |
|---|---|---|
| **Core** | Contrôleurs à base de G-code (grbl, Smoothieware, Marlin…) | 99 $ |
| **Pro** | G-code **+ DSP** (Ruida, Trocen, TopWisdom…) **+ galvo** | 199 $ |

La licence est perpétuelle avec **un an de mises à jour** ; le renouvellement est optionnel. Un essai gratuit permet de confirmer que LightBurn parle à votre machine **avant** d’acheter.

> [!TIP] Avant de payer, identifiez le contrôleur (plaque, écran, documentation) avec la page « Identifying Your Laser » de LightBurn. Une CO₂ avec écran et clavier a souvent un DSP (Ruida ou autre) : il faut Pro. Beaucoup de lasers à diode sont en G-code : Core suffit. L’essai gratuit tranche.

## Module 2 — Ajouter la machine

1. **Appareils** (Devices) → détection automatique, ou création manuelle en choisissant le type de contrôleur.
2. **Zone de travail** : les dimensions réelles du lit, pas celles de la publicité.
3. **Origine machine** : le coin où la tête va au retour à l’origine (homing).
4. **Unités** : réglez-les dans Paramètres de l’appareil → Dimensions / Unités.

> [!WARN] Vérifiez les **unités de vitesse** avant de copier un réglage trouvé en ligne. 10 mm/s, c’est 600 mm/min : confondre les deux donne soit une coupe trop rapide qui ne traverse pas, soit une coupe beaucoup trop lente qui peut mettre le feu. LightBurn convertit les valeurs existantes quand vous changez d’unité, mais pas les chiffres que vous tapez.

## Module 3 — Les calques, c’est la gamme de travail

Chaque couleur est un **calque**, et chaque calque a un **mode** et ses réglages :

| Mode | Usage |
|---|---|
| **Ligne** (Line) | Découpe et marquage de contour |
| **Remplissage** (Fill) | Gravure de surfaces pleines (texte, logos) ; formes fermées obligatoires |
| **Image** | Gravure de photos et d’images en niveaux de gris |
| **Remplissage décalé** (Offset Fill) | Remplissage qui suit le contour |

Réglages de base d’un calque :

- **Vitesse** : plus vite = marque plus claire, coupe moins profonde.
- **Puissance max** : la puissance atteinte en pleine vitesse.
- **Puissance min** (DSP, et images en niveaux de gris) : la puissance dans les coins et aux ralentissements. Trop haute, les coins brûlent.
- **Passes**, **décalage Z** et **pas Z par passe** (si la machine a un Z motorisé), **air assist**.
- Le commutateur **Sortie** : un calque désactivé ne part pas à la machine. Pratique pour un calque de repères.

> [!TIP] Nommez vos calques par fonction : « COUPE 3 mm », « GRAVURE », « REPÈRE – pas de sortie ». Quand vous rouvrez le fichier dans six mois, vous savez quoi faire.

## Module 4 — Trouver les réglages : les essais

- **Test de matériau** (Laser Tools → Material Test) : par défaut, une grille 10 × 10 qui fait varier puissance et vitesse. On peut aussi faire varier l’intervalle ou le nombre de passes.
- **Test de mise au point** (Focus Test) : une série de lignes à différentes hauteurs Z ; il faut un Z motorisé.
- **Test d’intervalle** (Interval Test) : pour choisir l’écart entre lignes en gravure.
- **Bibliothèque de matériaux** : enregistrez le bon réglage (matériau, épaisseur, opération) pour l’appliquer d’un clic la prochaine fois.

> [!NOTE] Les réglages dépendent de votre tube ou de votre diode, de la lentille, de la mise au point et du lot de matériau. Un réglage copié d’une autre machine est un point de départ, jamais une valeur finale.

## Module 5 — Kerf, attaches et ordre de coupe

**Décalage de kerf** (calques en mode Ligne, formes fermées seulement) : le faisceau enlève de la matière des deux côtés de la ligne ; les pièces sortent trop petites et les trous trop grands. Une valeur positive agrandit le contour, une négative le réduit ; les formes à l’intérieur d’autres formes du même calque sont décalées dans l’autre sens, pour que les trous restent à la bonne taille. Le décalage s’applique au code envoyé, pas au dessin.

> [!EXAMPLE] **Un carré de 50 mm qui sort à 49,80 mm.** La pièce a perdu 0,20 mm en largeur, donc 0,10 mm de chaque côté. Décalage de kerf : **+0,10 mm** (vers l’extérieur). Recoupez et remesurez. Sur des écarts aussi petits, la mesure au pied à coulisse est délicate : LightBurn propose un fichier d’essai de kerf qui donne une valeur plus fiable.

- **Attaches** (Tabs / Bridges) : de courts tronçons que le laser saute, pour que les pièces restent dans la plaque jusqu’à la fin. Bien dimensionnées, elles se cassent à la main.
- **Couper les formes intérieures d’abord** (Optimization Settings) : trous et gravures avant le contour extérieur, pour que la pièce ne tombe pas ou ne bouge pas avant la fin. Le contour extérieur doit être fermé.
- **Entrée/sortie** (Lead-In / Lead-Out) : déplace la marque de départ hors du bord de la pièce, utile en matériau épais.

## Module 6 — Placer le travail : l’origine et le cadrage

Le menu **Démarrer depuis** (Start From) a trois choix :

| Mode | Le travail se place… | Quand l’utiliser |
|---|---|---|
| **Coordonnées absolues** | Là où il est dans la grille de LightBurn | Machine avec retour à l’origine fiable, gabarit fixe sur le lit |
| **Position actuelle** | Par rapport à la tête au moment du départ | Pièces posées n’importe où, petites diodes sans fins de course |
| **Origine utilisateur** | Par rapport à un point que vous avez défini | Série de pièces au même endroit |

Le sélecteur à 9 points choisit quel coin ou quel centre du travail tombe sur ce point. Les galvos travaillent toujours en coordonnées absolues.

Puis **Cadrer** (Frame) : la tête trace le contour du travail sans couper. C’est la dernière vérification de position.

> [!TIP] Pour une série, fixez une butée ou un gabarit sur le lit et travaillez en coordonnées absolues ou en origine utilisateur. Chaque pièce tombe au même endroit sans recadrer. Voir [[printed-fixtures]].

## Module 7 — Préparer le fichier

- **Importer** : SVG, DXF, AI, PDF, images. Vérifiez la taille après l’import (une cote connue avec l’outil Mesure).
- **Supprimer les doublons** (Edit → Delete Duplicates) : des lignes en double font couper deux fois.
- **Fermer les chemins avec tolérance** : le remplissage et le kerf ont besoin de formes fermées.
- **Aperçu** (Preview) : ordre de coupe, déplacements, temps estimé, effet du kerf. Regardez-le à chaque fois.

## Module 8 — Sécurité

> [!WARN] Un laser de classe 4 exige des lunettes adaptées à **sa** longueur d’onde (une lunette pour diode ne protège pas d’un CO₂ ou d’une fibre), une extraction des fumées et une surveillance constante : la coupe peut s’enflammer. Le PVC, le vinyle et les plastiques chlorés dégagent du chlorure d’hydrogène, qui forme de l’acide chlorhydrique, corrosif et toxique (Epilog, Trotec, LightBurn) : ne les coupez pas. Gardez un extincteur près de la machine. Voir [[safety]].

## Erreurs fréquentes

| Erreur | Ce qu’on voit | Correction |
|---|---|---|
| Unités de vitesse confondues (mm/s et mm/min) | Pas de coupe, ou flamme | Vérifier l’unité avant de saisir |
| Mauvaise licence | LightBurn ne voit pas le contrôleur | Core = G-code ; DSP et galvo = Pro |
| Pas de décalage de kerf | Pièces trop petites, assemblages lâches | Mesurer et appliquer le kerf |
| Contour extérieur coupé avant les trous | Pièce qui tombe ou bouge, trous décalés | Couper les formes intérieures d’abord |
| Lignes en double | Bord brûlé | Supprimer les doublons |
| Puissance min trop haute | Coins brûlés | Baisser la puissance min |
| Pas de cadrage | Travail à côté de la pièce | Cadrer à chaque fois |

## Liste de vérification avant de lancer

- [ ] Bon appareil sélectionné, bonnes unités
- [ ] Mise au point faite
- [ ] Calques nommés, modes et réglages vérifiés (ou pris dans la bibliothèque)
- [ ] Doublons supprimés, formes fermées
- [ ] Kerf appliqué, attaches au besoin, formes intérieures d’abord
- [ ] Aperçu regardé
- [ ] Mode Démarrer depuis choisi, cadrage fait
- [ ] Extraction et air assist en marche, lunettes, extincteur à portée

## FAQ

### LightBurn pilote-t-il une découpeuse laser fibre industrielle ?
En général, non : les machines de découpe de tôle ont leur propre commande et leur logiciel d’imbrication. LightBurn vise les machines de bureau, les CO₂ à DSP et les galvos de marquage. Voir [[fiber-laser]].

### Pourquoi le remplissage ne fonctionne-t-il pas sur mon texte ?
Les formes ne sont pas fermées, ou il y a des doublons. Fermez les chemins et supprimez les doublons.

### Je peux reprendre les réglages d’un autre utilisateur ?
Comme point de départ, oui, en vérifiant les unités. Confirmez toujours avec un test de matériau sur votre machine.

## À valider en atelier (Michaël)

- Vos réglages testés (matériau, épaisseur, vitesse, puissance, kerf) si vous avez un laser.
- La valeur de kerf mesurée sur vos matériaux les plus courants.

## Sources

- [LightBurn — Boutique et licences](https://lightburnsoftware.com/collections/frontpage), consulté le 28 novembre 2026.
- [LightBurn — Identifying Your Laser](https://docs.lightburnsoftware.com/2.2/GetStarted/LaserID/), consulté le 28 novembre 2026.
- [Epilog — Matériaux dangereux à graver ou couper (en anglais)](https://www.epiloglaser.com/how-it-works/faq/laser-machine-unsafe-materials/), consulté le 28 novembre 2026.
- [Trotec — Materials not suited for laser processing](https://www.troteclaser.com/en-us/resources/faqs/unsuitable-materials-laser-processing), consulté le 28 novembre 2026.
- [LightBurn — Coordonnées et origine du travail](https://docs.lightburnsoftware.com/latest/Reference/CoordinatesOrigin/).
- [LightBurn — Réglages communs des calques (vitesse, puissance)](https://docs.lightburnsoftware.com/latest/Reference/CutSettingsEditor/SharedSettings/) et [mode Ligne](https://docs.lightburnsoftware.com/latest/Reference/CutSettingsEditor/LineMode/).
- [LightBurn — Kerf : ce que c’est et comment le compenser](https://docs.lightburnsoftware.com/latest/Guides/Test-KerfOffset/).
- [LightBurn — Material Test](https://docs.lightburnsoftware.com/latest/Reference/MaterialTest/) et [Material Library](https://docs.lightburnsoftware.com/latest/Reference/MaterialLibrary/).
- [LightBurn — Optimization Settings](https://docs.lightburnsoftware.com/latest/Reference/OptimizationSettings/) et [Add Tabs](https://docs.lightburnsoftware.com/latest/Reference/AddTabs/).

=== en
**LightBurn** is commercial software for preparing and running diode lasers, DSP-controlled CO₂ lasers and marking galvos. It draws, sorts objects into layers and sends the job straight to the machine. Set it up like any cutting machine: right controller, right origin, settings tested on scrap, then a frame before every job.

## Module 1 — Pick the licence for your controller

| Licence | Controllers | Price (USD, checked November 28, 2026) |
|---|---|---|
| **Core** | G-code-based controllers (grbl, Smoothieware, Marlin…) | $99 |
| **Pro** | G-code **+ DSP** (Ruida, Trocen, TopWisdom…) **+ galvo** | $199 |

The licence is perpetual with **one year of updates**; renewal is optional. A free trial lets you confirm LightBurn talks to your machine **before** you buy.

> [!TIP] Before paying, identify the controller (plate, screen, documentation) with LightBurn’s “Identifying Your Laser” page. A CO₂ with a display and keypad often has a DSP (Ruida or other): you need Pro. Many diode lasers are G-code: Core is enough. The free trial settles it.

## Module 2 — Add the machine

1. **Devices** → auto-detect, or create manually by choosing the controller type.
2. **Work area**: the real bed size, not the advertised one.
3. **Machine origin**: the corner the head goes to when homing.
4. **Units**: set them in Device Settings → Dimensions / Units.

> [!WARN] Check **speed units** before copying a setting found online. 10 mm/s is 600 mm/min: mixing them up gives either a cut too fast to go through or one far too slow that can start a fire. LightBurn converts existing values when you switch units, but not the numbers you type.

## Module 3 — Layers are your process sheet

Each colour is a **layer**, and each layer has a **mode** and its settings:

| Mode | Use |
|---|---|
| **Line** | Cutting and outline marking |
| **Fill** | Engraving solid areas (text, logos); closed shapes required |
| **Image** | Engraving photos and greyscale images |
| **Offset Fill** | Fill that follows the outline |

Basic layer settings:

- **Speed**: faster = lighter mark, shallower cut.
- **Max power**: the power reached at full speed.
- **Min power** (DSP, and greyscale images): the power in corners and when slowing down. Too high and corners burn.
- **Passes**, **Z offset** and **Z step per pass** (with a motorised Z), **air assist**.
- The **Output** switch: a layer switched off isn’t sent to the machine. Handy for a reference layer.

> [!TIP] Name layers by function: “CUT 3 mm”, “ENGRAVE”, “REFERENCE – no output”. When you reopen the file six months later, you know what to do.

## Module 4 — Finding settings: the tests

- **Material Test** (Laser Tools → Material Test): by default a 10 × 10 grid varying power and speed. You can also vary interval or number of passes.
- **Focus Test**: a series of lines at different Z heights; needs a motorised Z.
- **Interval Test**: to choose line spacing for engraving.
- **Material Library**: save the good setting (material, thickness, operation) and apply it with one click next time.

> [!NOTE] Settings depend on your tube or diode, the lens, the focus and the batch of material. A setting copied from another machine is a starting point, never a final value.

## Module 5 — Kerf, tabs and cut order

**Kerf offset** (Line-mode layers, closed shapes only): the beam removes material on both sides of the line; parts come out undersized and holes oversized. A positive value grows the outline, a negative one shrinks it; shapes inside other shapes on the same layer are offset the other way so holes stay the right size. The offset applies to the output, not the drawing.

> [!EXAMPLE] **A 50 mm square that comes out at 49.80 mm.** The part lost 0.20 mm across, so 0.10 mm per side. Kerf offset: **+0.10 mm** (outward). Recut and remeasure. With differences this small, caliper measuring is tricky: LightBurn offers a kerf test file that gives a more reliable value.

- **Tabs / Bridges**: short sections the laser skips so parts stay in the sheet until the end. Sized right, they break by hand.
- **Cut inner shapes first** (Optimization Settings): holes and engraving before the outside contour, so the part doesn’t drop or shift before the end. The outer shape must be closed.
- **Lead-In / Lead-Out**: moves the start mark off the part edge, useful in thick material.

## Module 6 — Place the job: origin and framing

The **Start From** menu has three choices:

| Mode | The job is placed… | When to use it |
|---|---|---|
| **Absolute Coords** | Where it sits in the LightBurn grid | Machine with reliable homing, fixed jig on the bed |
| **Current Position** | Relative to the head when you press Start | Parts placed anywhere, small diodes without limit switches |
| **User Origin** | Relative to a point you defined | A run of parts in the same spot |

The 9-dot selector chooses which corner or centre of the job lands on that point. Galvos always use absolute coordinates.

Then **Frame**: the head traces the job outline without cutting. It’s the last position check.

> [!TIP] For a run of parts, fix a stop or jig on the bed and work in absolute coordinates or user origin. Every part lands in the same spot without reframing. See [[printed-fixtures]].

## Module 7 — Prepare the file

- **Import**: SVG, DXF, AI, PDF, images. Check size after import (a known dimension with the Measure tool).
- **Delete Duplicates** (Edit → Delete Duplicates): duplicate lines cut twice.
- **Close paths with tolerance**: Fill and kerf need closed shapes.
- **Preview**: cut order, travel moves, time estimate, kerf effect. Look at it every time.

## Module 8 — Safety

> [!WARN] A Class 4 laser needs eyewear rated for **its** wavelength (diode glasses don’t protect from a CO₂ or fibre), fume extraction and constant supervision: the cut can catch fire. PVC, vinyl and chlorinated plastics give off hydrogen chloride, which forms corrosive, toxic hydrochloric acid (Epilog, Trotec, LightBurn): don’t cut them. Keep an extinguisher near the machine. See [[safety]].

## Common mistakes

| Mistake | What you see | Fix |
|---|---|---|
| Speed units mixed up (mm/s and mm/min) | No cut, or flames | Check the unit before typing |
| Wrong licence | LightBurn doesn’t see the controller | Core = G-code; DSP and galvo = Pro |
| No kerf offset | Undersized parts, loose joints | Measure and apply kerf |
| Outside contour cut before holes | Part drops or shifts, holes off | Cut inner shapes first |
| Duplicate lines | Burnt edge | Delete duplicates |
| Min power too high | Burnt corners | Lower min power |
| No framing | Job beside the part | Frame every time |

## Checklist before running

- [ ] Right device selected, right units
- [ ] Focus set
- [ ] Layers named, modes and settings checked (or taken from the library)
- [ ] Duplicates deleted, shapes closed
- [ ] Kerf applied, tabs if needed, inner shapes first
- [ ] Preview checked
- [ ] Start From mode chosen, frame done
- [ ] Extraction and air assist on, eyewear, extinguisher within reach

## FAQ

### Does LightBurn run an industrial fibre laser cutter?
Generally not: sheet-cutting machines have their own control and nesting software. LightBurn targets desktop machines, DSP CO₂ lasers and marking galvos. See [[fiber-laser]].

### Why won’t Fill work on my text?
The shapes aren’t closed, or there are duplicates. Close paths and delete duplicates.

### Can I use another user’s settings?
As a starting point, yes, after checking units. Always confirm with a material test on your machine.

## For Michaël to review

- Your tested settings (material, thickness, speed, power, kerf) if you have a laser.
- The kerf value measured on your most common materials.

## Sources

- [LightBurn — Store and licences](https://lightburnsoftware.com/collections/frontpage), accessed November 28, 2026.
- [LightBurn — Identifying Your Laser](https://docs.lightburnsoftware.com/2.2/GetStarted/LaserID/), accessed November 28, 2026.
- [Epilog — What materials are unsafe to engrave or cut?](https://www.epiloglaser.com/how-it-works/faq/laser-machine-unsafe-materials/), accessed November 28, 2026.
- [Trotec — Materials not suited for laser processing](https://www.troteclaser.com/en-us/resources/faqs/unsuitable-materials-laser-processing), accessed November 28, 2026.
- [LightBurn — Coordinates and Job Origin](https://docs.lightburnsoftware.com/latest/Reference/CoordinatesOrigin/).
- [LightBurn — Main / Shared layer settings (speed, power)](https://docs.lightburnsoftware.com/latest/Reference/CutSettingsEditor/SharedSettings/) and [Line Mode](https://docs.lightburnsoftware.com/latest/Reference/CutSettingsEditor/LineMode/).
- [LightBurn — Kerf: what it is and how to compensate](https://docs.lightburnsoftware.com/latest/Guides/Test-KerfOffset/).
- [LightBurn — Material Test](https://docs.lightburnsoftware.com/latest/Reference/MaterialTest/) and [Material Library](https://docs.lightburnsoftware.com/latest/Reference/MaterialLibrary/).
- [LightBurn — Optimization Settings](https://docs.lightburnsoftware.com/latest/Reference/OptimizationSettings/) and [Add Tabs](https://docs.lightburnsoftware.com/latest/Reference/AddTabs/).
