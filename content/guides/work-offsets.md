---
id: work-offsets
hub: fundamentals
order: 3
nav: Décalages d’origine (G54) | Work offsets (G54)
kicker: Fondamentaux · usinage | Fundamentals · machining
level: debutant
schema: HowTo
tags: g54, work offset, wcs, tool length, probing, mill, router, lathe
related: gcode, cnc-mill, cnc-router, post-processors
fr_slug: decalages-origine-g54
en_slug: work-offsets-g54
fr_title: Décalages d’origine (G54 à G59) et longueurs d’outil, sans se tromper
en_title: Work offsets (G54–G59) and tool lengths, without mistakes
fr_desc: Coordonnées machine, origine pièce, G54–G59, longueur d’outil G43 : comment ils s’additionnent, comment prendre une origine, et les erreurs qui cassent des outils.
en_desc: Machine coordinates, work zero, G54–G59, G43 tool length: how they stack up, how to set a work zero, and the mistakes that break tools.
reviewed: 2026-11-28
---
=== fr
Une machine CNC connaît sa propre position : ce sont les **coordonnées machine**, établies par la prise d’origine (le *homing*). Le programme, lui, est écrit à partir d’un point de la pièce : l’**origine pièce**. Le **décalage d’origine** (work offset) fait le lien entre les deux, et la **longueur d’outil** s’ajoute par-dessus. Un chiffre au mauvais endroit dans cette pile, et l’outil descend là où il ne devrait pas. Ce guide montre comment les couches s’additionnent, comment prendre une origine proprement, et comment la vérifier avant de faire confiance au programme.

## Module 1 — Ce qui s’additionne

| Couche | Code | Qui la règle |
|---|---|---|
| Coordonnées machine | `G53` | Le *homing* (contacteurs ou index) |
| Décalage d’origine pièce | `G54` à `G59` (plus étendus selon la commande) | L’opérateur, au palpeur ou au chant |
| Décalage local | `G52` (selon la commande) | Le programme |
| Longueur d’outil | `G43 H…` | Le présetteur, le palpeur d’outil ou l’opérateur |
| Rayon d’outil (si compensation) | `G41`/`G42 D…` | Table d’outils |
| Décalage temporaire | `G92` | À éviter, ou à annuler explicitement |

> [!FORMULA] Position réelle de la pointe de l’outil = position programmée + décalage d’origine (+ décalage local) + longueur d’outil (+ rayon si compensation).

`G53` est **non modal** : il ne vaut que pour la ligne où il est écrit. `G53 G0 Z0` envoie le Z en haut en coordonnées machine, quel que soit le décalage actif ; c’est la façon sûre de dégager pour un changement d’outil sur beaucoup de machines.

> [!TIP] Quand vous arrivez sur une machine inconnue, affichez la page des décalages et la page des correcteurs d’outil **avant** de toucher quoi que ce soit. Notez ce qui y est. Vous saurez au moins revenir en arrière.

## Module 2 — Prendre une origine pièce (fraiseuse ou routeur)

1. **Homing** à la mise sous tension, avant tout décalage. Sans homing, le décalage n’a pas de référence fiable.
2. **Choisir le point zéro** que le programmeur a choisi dans la FAO (coin, centre, dessus de la pièce). Il doit être sur la feuille de réglage.
3. **X et Y** : palpeur 3D, chercheur d’arête ou outil au papier sur deux faces. **Compensez le rayon** du palpeur ou de l’outil.
4. **Z** : sur le dessus de la pièce (ou sur la table, selon la convention de l’atelier), avec un palpeur, une cale ou une plaque de touche d’épaisseur connue.
5. **Enregistrer** dans le bon registre (`G54` par exemple), pas dans le voisin.
6. **Vérifier** (module 5).

> [!EXAMPLE] **Compenser le rayon du palpeur.** Bille de palpeur de Ø 4,000 mm, on touche la face **gauche** de la pièce en venant de la gauche. Au contact, l’écran affiche X machine = −312,450.
> - Le centre de la bille est à 2,000 mm à gauche de la face.
> - Face de la pièce = −312,450 + 2,000 = **−310,450** en X machine.
> - Si on avait touché la face **droite** en venant de la droite, on aurait **soustrait** 2,000.
> Le même raisonnement vaut pour un chercheur d’arête (rayon de la pointe) ou une fraise au papier (rayon de la fraise + épaisseur du papier).

> [!TIP] Si vous hésitez sur le signe, faites le dessin sur un bout de papier : la pièce, la bille, la flèche du déplacement. Dix secondes de dessin évitent une origine fausse du diamètre complet.

`G10 L2 P1` écrit directement les valeurs du décalage `G54` (LinuxCNC, grbl, Haas et commandes de style Fanuc). Sur LinuxCNC et grbl, `G10 L20 P1 X0` enregistre dans `G54` la valeur qui fait de la position actuelle le X0 ; sur Haas et les commandes de style Fanuc, `L20` vise plutôt les décalages auxiliaires (`G110`–`G129`, `G154 P…` ou `G54.1 P…`). Vérifiez la syntaxe dans le manuel de **votre** commande avant de l’utiliser dans un programme.

## Module 3 — Longueurs d’outil : deux méthodes, pas trois

| Méthode | Comment | Avantage | Piège |
|---|---|---|---|
| **Longueur réelle** | Mesurée depuis la face de broche (présetteur ou palpeur d’outil sur la table) | Le Z de `G54` se mesure une fois ; les outils deviennent interchangeables | Il faut un instrument fiable |
| **Longueur relative** | Différence par rapport à un outil maître | Simple sans présetteur | Tout dépend de l’outil maître : s’il casse, tout est à refaire |

Ne mélangez pas les deux méthodes sur une même machine sans l’écrire bien en vue.

> [!WARN] Un `G43` oublié, ou un `H` qui ne correspond pas au `T`, fait descendre l’outil de la différence de longueur. Exemple : `T3 M6` puis `G43 H1`, alors que T3 est 40 mm plus long que T1. La commande croit que l’outil est 40 mm plus court : la pointe arrive **40 mm plus bas** que prévu. Faites afficher les correcteurs actifs avant la première passe.

## Module 4 — Plusieurs montages : G54, G55, G56…

- Un étau, un décalage : le même programme tourne sur plusieurs postes, et la FAO assigne un décalage par montage.
- Sur un routeur, `G54` sert souvent au dessus de la tôle et `G55` au dessus de la table martyre (pour les coupes traversantes). C’est une convention : écrivez-la.
- Les décalages étendus existent sur beaucoup de commandes : `G59.1` à `G59.3` sur LinuxCNC, `G54.1 P…` sur les commandes de type Fanuc.

> [!TIP] Étiquetez chaque étau ou chaque montage avec son décalage (« G55 »). L’opérateur de nuit n’a pas à deviner.

## Module 5 — Vérifier une origine avant de lancer

1. En MDI : `G54 G0 X0 Y0` à une hauteur sûre. Regardez où l’outil s’arrête.
2. Réduction d’avance rapide à 25 % ou moins.
3. Descendez en Z par petits pas jusqu’à quelques millimètres au-dessus du zéro attendu. Vérifiez avec une cale.
4. Lancez le programme avec la réduction d’avance basse et la main près de l’arrêt d’avance (feed hold), au moins jusqu’au premier contact.

> [!NOTE] Sur une commande qui le permet, l’affichage « distance restante » pendant le premier rapide est le meilleur ami de l’opérateur : si la distance restante en Z ne correspond pas à ce que vous voyez, arrêtez.

## Module 6 — Tour et plasma

- **Tour** : l’origine Z est généralement la face finie de la pièce ; X est le centre de la broche et se programme souvent en **diamètre**. Les correcteurs d’outil portent X et Z. Voir [[cnc-lathe]].
- **Plasma** : le Z est géré par le palpage de la tôle (IHS) à chaque perçage ; l’origine X/Y est souvent un coin de la tôle, pris en déplacement manuel ou avec un pointeur laser. Voir [[plasma-cutting]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Origine prise avant le homing | Décalage sans référence | Homing d’abord |
| Origine enregistrée dans `G55`, programme en `G54` | Programme décalé ou collision | Lire le décalage appelé dans l’entête |
| Rayon du palpeur oublié ou dans le mauvais sens | Pièce décalée du rayon ou du diamètre | Dessin, puis contrôle à la cale |
| `H` différent du `T` | Outil trop bas | Afficher les correcteurs actifs |
| `G92` resté actif | Tout le programme décalé | Annuler, éviter `G92` |

## Liste de vérification avant le cycle

- [ ] Machine référencée (homing fait)
- [ ] Décalage appelé par le programme = décalage réglé
- [ ] Rayon du palpeur compensé dans le bon sens
- [ ] Longueurs d’outil à jour, `H` = `T`
- [ ] Aucun `G92` actif
- [ ] Premier mouvement vérifié lentement, à hauteur sûre

## FAQ

### Quelle différence entre G53 et G28 ?
`G53` déplace en coordonnées machine absolues, le temps d’une ligne. `G28` passe par un point intermédiaire puis va à une position de référence enregistrée ; l’ordre et le mode `G90`/`G91` comptent. Lisez le manuel de votre commande avant d’utiliser `G28`.

### Combien de décalages existent ?
`G54` à `G59` partout ; beaucoup de commandes ajoutent des décalages étendus.

### Pourquoi éviter G92 ?
Il crée un décalage temporaire qui reste actif tant qu’on ne l’annule pas, et qui se voit mal à l’écran. Les décalages `G54`… sont plus clairs et se vérifient sur une page.

## À valider en atelier (Michaël)

- Votre convention de zéro sur les tables plasma (coin de tôle, butées, pointeur laser).
- La méthode de longueur d’outil utilisée dans vos ateliers.

## Sources

- [LinuxCNC — Coordinate systems](https://linuxcnc.org/docs/stable/html/gcode/coordinates.html), consulté le 28 novembre 2026.
- [LinuxCNC — Tool compensation](https://linuxcnc.org/docs/stable/html/gcode/tool-compensation.html), consulté le 28 novembre 2026.
- [LinuxCNC — G-codes (G10, G43, G53, G54–G59, G92)](https://linuxcnc.org/docs/stable/html/gcode/g-code.html), consulté le 28 novembre 2026.
- [Haas — G10 Set Offsets](https://www.haascnc.com/service/codes-settings.type=gcode.machine=mill.value=G10.html) : L2 = G54–G59, L20 = décalages auxiliaires G110–G129 et G154 P1–P99. Consulté le 28 novembre 2026.
- [grbl — README, supported G-codes (G10 L2, G10 L20, G53, G54–G59, G92)](https://github.com/gnea/grbl). Consulté le 28 novembre 2026.
- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf) : G53 non modal, G43, G54–G59. Consulté le 28 novembre 2026.

=== en
A CNC machine knows its own position: the **machine coordinates**, set by homing. The program is written from a point on the part: the **work zero**. The **work offset** links the two, and the **tool length** stacks on top. One number in the wrong place in that stack and the tool goes where it shouldn’t. This guide shows how the layers add up, how to set a work zero properly, and how to check it before trusting the program.

## Module 1 — What adds up

| Layer | Code | Who sets it |
|---|---|---|
| Machine coordinates | `G53` | Homing (switches or index) |
| Work offset | `G54` to `G59` (extended on some controls) | The operator, with a probe or edge finder |
| Local offset | `G52` (control-dependent) | The program |
| Tool length | `G43 H…` | Presetter, tool setter or operator |
| Tool radius (if compensating) | `G41`/`G42 D…` | Tool table |
| Temporary offset | `G92` | Avoid, or cancel explicitly |

> [!FORMULA] Actual tool tip position = programmed position + work offset (+ local offset) + tool length (+ radius if compensating).

`G53` is **non-modal**: it only applies to the line it’s on. `G53 G0 Z0` sends Z to the top in machine coordinates whatever offset is active; on many machines that’s the safe way to clear for a tool change.

> [!TIP] When you walk up to an unfamiliar machine, open the offsets page and the tool offsets page **before** touching anything. Write down what’s there. At least you’ll be able to get back.

## Module 2 — Set a work zero (mill or router)

1. **Home** at power-up, before any offset. Without homing, the offset has no reliable reference.
2. **Pick the zero point** the programmer chose in CAM (corner, centre, top of part). It should be on the setup sheet.
3. **X and Y**: 3D probe, edge finder or tool on paper on two faces. **Compensate the radius** of the probe or tool.
4. **Z**: on top of the part (or on the table, per shop convention), with a probe, gauge block or touch plate of known thickness.
5. **Store** it in the right register (`G54` for example), not the one next to it.
6. **Check** it (module 5).

> [!EXAMPLE] **Compensating the probe radius.** Ø 4.000 mm probe ball, touching the **left** face of the part coming from the left. At contact, the screen shows machine X = −312.450.
> - The ball centre is 2.000 mm to the left of the face.
> - Part face = −312.450 + 2.000 = **−310.450** machine X.
> - Touching the **right** face coming from the right, you’d **subtract** 2.000.
> Same reasoning for an edge finder (tip radius) or an end mill on paper (cutter radius + paper thickness).

> [!TIP] If you’re unsure of the sign, draw it on scrap paper: the part, the ball, the direction of travel. Ten seconds of sketching saves a zero that’s off by a full diameter.

`G10 L2 P1` writes the `G54` offset values directly (LinuxCNC, grbl, Haas and Fanuc-style controls). On LinuxCNC and grbl, `G10 L20 P1 X0` stores in `G54` the value that makes the current position X0; on Haas and Fanuc-style controls, `L20` addresses the auxiliary offsets instead (`G110`–`G129`, `G154 P…` or `G54.1 P…`). Check the syntax in **your** control’s manual before using it in a program.

## Module 3 — Tool lengths: two methods, not three

| Method | How | Advantage | Trap |
|---|---|---|---|
| **True length** | Measured from the spindle face (presetter or table tool setter) | `G54` Z is measured once; tools become interchangeable | Needs a reliable instrument |
| **Relative length** | Difference from a master tool | Simple without a presetter | Everything hangs on the master tool: if it breaks, redo it all |

Don’t mix the two methods on one machine without writing it up where everyone can see it.

> [!WARN] A missing `G43`, or an `H` that doesn’t match the `T`, drops the tool by the length difference. Example: `T3 M6` then `G43 H1`, with T3 40 mm longer than T1. The control thinks the tool is 40 mm shorter: the tip arrives **40 mm lower** than planned. Display the active offsets before the first pass.

## Module 4 — Several setups: G54, G55, G56…

- One vise, one offset: the same program runs on several stations, and CAM assigns one offset per setup.
- On a router, `G54` is often the top of the sheet and `G55` the top of the spoilboard (for through cuts). It’s a convention: write it down.
- Extended offsets exist on many controls: `G59.1` to `G59.3` on LinuxCNC, `G54.1 P…` on Fanuc-style controls.

> [!TIP] Label each vise or fixture with its offset (“G55”). The night-shift operator shouldn’t have to guess.

## Module 5 — Check a zero before running

1. In MDI: `G54 G0 X0 Y0` at a safe height. Watch where the tool stops.
2. Rapid override at 25% or less.
3. Step Z down until a few millimetres above the expected zero. Check with a gauge block.
4. Run the program with low override and a hand near feed hold, at least until first contact.

> [!NOTE] On controls that show it, “distance to go” during the first rapid is the operator’s best friend: if the remaining Z distance doesn’t match what you see, stop.

## Module 6 — Lathe and plasma

- **Lathe**: Z zero is usually the finished face of the part; X is the spindle centreline and is often programmed in **diameter**. Tool offsets carry X and Z. See [[cnc-lathe]].
- **Plasma**: Z is handled by plate sensing (IHS) at every pierce; X/Y zero is often a sheet corner, set by jogging or with a laser pointer. See [[plasma-cutting]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Zero set before homing | Offset with no reference | Home first |
| Zero stored in `G55`, program in `G54` | Program offset or crash | Read the offset called in the header |
| Probe radius forgotten or wrong sign | Part off by the radius or diameter | Sketch, then check with a gauge |
| `H` different from `T` | Tool too low | Display active offsets |
| `G92` left active | Whole program shifted | Cancel it, avoid `G92` |

## Checklist before cycle start

- [ ] Machine homed
- [ ] Offset called by the program = offset set
- [ ] Probe radius compensated in the right direction
- [ ] Tool lengths current, `H` = `T`
- [ ] No `G92` active
- [ ] First move checked slowly, at a safe height

## FAQ

### What’s the difference between G53 and G28?
`G53` moves in absolute machine coordinates for one line. `G28` goes through an intermediate point and then to a stored reference position; order and `G90`/`G91` mode matter. Read your control’s manual before using `G28`.

### How many offsets are there?
`G54` to `G59` everywhere; many controls add extended offsets.

### Why avoid G92?
It creates a temporary offset that stays active until cancelled and is hard to see on screen. `G54`… offsets are clearer and can be checked on one page.

## For Michaël to review

- Your zero convention on plasma tables (sheet corner, stops, laser pointer).
- The tool length method used in your shops.

## Sources

- [LinuxCNC — Coordinate systems](https://linuxcnc.org/docs/stable/html/gcode/coordinates.html), accessed November 28, 2026.
- [LinuxCNC — Tool compensation](https://linuxcnc.org/docs/stable/html/gcode/tool-compensation.html), accessed November 28, 2026.
- [LinuxCNC — G-codes (G10, G43, G53, G54–G59, G92)](https://linuxcnc.org/docs/stable/html/gcode/g-code.html), accessed November 28, 2026.
- [Haas — G10 Set Offsets](https://www.haascnc.com/service/codes-settings.type=gcode.machine=mill.value=G10.html): L2 = G54–G59, L20 = auxiliary offsets G110–G129 and G154 P1–P99. Accessed November 28, 2026.
- [grbl — README, supported G-codes (G10 L2, G10 L20, G53, G54–G59, G92)](https://github.com/gnea/grbl). Accessed November 28, 2026.
- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf): G53 non-modal, G43, G54–G59. Accessed November 28, 2026.
