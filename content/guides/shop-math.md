---
id: shop-math
hub: fundamentals
order: 1
nav: Maths d’atelier | Shop math
kicker: Fondamentaux · calculs | Fundamentals · calculations
level: debutant
schema: Article
tags: maths d’atelier, conversions, trigonométrie, cercle de perçage, chanfrein, barre sinus, conicité, shop math
related: feeds-speeds, reading-drawings-gdt, drilling-reaming, efficient-machinist
reviewed: 2026-12-07
status: brouillon
published: 2026-11-28
fr_slug: maths-atelier-trigonometrie
en_slug: shop-math-trigonometry
fr_title: Maths d’atelier : conversions, trigonométrie, cercles de perçage, chanfreins et conicités
en_title: Shop math: conversions, trigonometry, bolt circles, chamfers and tapers
fr_desc: Les calculs que le machiniste fait tous les jours, avec des exemples résolus : pouces et millimètres, triangle rectangle, coordonnées d’un cercle de perçage, profondeur de chanfrein et de fraisure, barre sinus et conicité.
en_desc: The calculations a machinist does every day, with worked examples: inches and millimetres, right triangles, bolt-circle coordinates, chamfer and countersink depth, sine bar and taper.
---
=== fr
Pas besoin d’avoir été fort en maths à l’école. En atelier, on n’en a pas besoin de beaucoup, mais qu’il faut **bien** connaître une poignée de formules : conversion d’unités, triangle rectangle, cercle de perçage, chanfrein, conicité. Avec ça et une calculatrice scientifique, on règle la grande majorité des cotes qui ne sont pas écrites directement sur le dessin.

## Pouces, millimètres et fractions

Le pouce vaut **exactement 25,4 mm** par définition (NIST). On multiplie pour passer en millimètres, on divise pour revenir en pouces.

| Pouces (fraction) | Pouces (décimal) | Millimètres |
|---|---|---|
| 1/64 | 0,015625 | 0,397 |
| 1/32 | 0,03125 | 0,794 |
| 1/16 | 0,0625 | 1,588 |
| 1/8 | 0,125 | 3,175 |
| 1/4 | 0,250 | 6,350 |
| 3/8 | 0,375 | 9,525 |
| 1/2 | 0,500 | 12,700 |
| 3/4 | 0,750 | 19,050 |
| 1 | 1,000 | 25,400 |

> [!TIP] En atelier impérial, on parle en millièmes (« thou ») : 0,001 po ≈ 0,025 mm. Un centième de millimètre, c’est donc environ quatre dixièmes de millième (0,0004 po). Garder cet ordre de grandeur en tête évite les erreurs d’un facteur dix.

> [!WARN] Ne mélangez pas les unités dans un programme. Vérifiez G20 (pouces) ou G21 (mm) en tête de programme et dans la commande avant le premier cycle. Voir [[gcode]].

## Le triangle rectangle : la base de tout

La plupart des cotes « cachées » se ramènent à un triangle rectangle. Avec l’hypoténuse h, le côté opposé o et le côté adjacent a à l’angle θ :

> [!FORMULA] sin θ = o / h · cos θ = a / h · tan θ = o / a · et h² = a² + o² (Pythagore)

Moyen mnémotechnique : **SOH CAH TOA**. Réglez la calculatrice en **degrés** (DEG), pas en radians.

> [!EXAMPLE] Un chanfrein de 30° doit enlever 5 mm sur la face. Quelle longueur le long de l’axe ? tan 30° = 5 / a, donc a = 5 / tan 30° = 5 / 0,5774 ≈ 8,66 mm.

## Cercle de perçage (bolt circle)

Pour n trous également espacés sur un cercle de rayon R, centré à l’origine, l’angle du trou k (en partant de 0°) est θ = k × 360° / n, et :

> [!FORMULA] X = R × cos θ · Y = R × sin θ

> [!EXAMPLE] 6 trous sur un cercle de Ø100 mm (R = 50), premier trou à 0° :
> - Trou 1 (0°) : X 50,000, Y 0,000
> - Trou 2 (60°) : X 25,000, Y 43,301
> - Trou 3 (120°) : X −25,000, Y 43,301
> - Trou 4 (180°) : X −50,000, Y 0,000
> - Trou 5 (240°) : X −25,000, Y −43,301
> - Trou 6 (300°) : X 25,000, Y −43,301

> [!TIP] Si le dessin donne le premier trou décalé (par exemple à 30°), ajoutez simplement ce décalage à chaque angle. Et vérifiez toujours que la distance entre deux trous voisins vaut 2 × R × sin(180° / n) : ici 2 × 50 × sin 30° = 50 mm. Si ça ne fonctionne pas, une coordonnée est fausse.

Beaucoup de commandes ont un cycle de cercle de perçage (ou la FAO le calcule), mais savoir le faire à la main permet de vérifier le programme.

## Chanfreins et fraisures

Pour un chanfrein ou une fraisure faite avec un outil à pointe, la relation entre le diamètre au bord et la profondeur dépend du demi-angle de l’outil.

> [!FORMULA] profondeur = (diamètre voulu − diamètre de départ) / 2 / tan(angle de l’outil / 2)

| Angle de l’outil | Profondeur pour 1 mm de plus au diamètre |
|---|---|
| 90° | 0,500 mm |
| 82° (vis impériales à tête plate) | ≈ 0,575 mm |
| 100° | ≈ 0,420 mm |
| 120° | ≈ 0,289 mm |

> [!EXAMPLE] Fraisure à 90° de Ø12 mm sur un trou de Ø6,6 mm : profondeur = (12 − 6,6) / 2 / tan 45° = 2,7 mm sous la surface. Avec une fraise à chanfreiner, comptez aussi la pointe de l’outil si elle n’est pas vive.

> [!WARN] Les vis à tête plate impériales sont à **82°**, les métriques ISO à **90°**. Une fraisure au mauvais angle laisse la tête porter sur un seul anneau.

## Barre sinus et angles précis

Une barre sinus de longueur L (entre les centres des rouleaux), posée sur une pile de cales de hauteur H, donne un angle θ :

> [!FORMULA] H = L × sin θ

> [!EXAMPLE] Barre sinus de 5 po pour 15° : H = 5 × sin 15° = 5 × 0,2588 = 1,2941 po de cales.

## Conicités

Une conicité se décrit par la différence de diamètres sur une longueur. En impérial on parle souvent de **conicité par pied** (TPF) ou par pouce (TPI de conicité, à ne pas confondre avec les filets par pouce).

> [!FORMULA] demi-angle = arctan( (D − d) / (2 × L) ) · conicité par pied = (D − d) × 12 / L (en pouces)

> [!EXAMPLE] Une pièce passe de Ø30 mm à Ø26 mm sur 40 mm : demi-angle = arctan(4 / 80) = arctan 0,05 ≈ 2,86°. C’est l’angle à régler sur le chariot supérieur d’un tour conventionnel.

## Les formules de coupe, en raccourci

Les détails sont dans [[feeds-speeds]], mais deux raccourcis valent la peine d’être mémorisés :

| Besoin | Formule | Raccourci |
|---|---|---|
| Régime métrique | n = Vc × 1000 / (π × D) | n ≈ 318 × Vc / D |
| Régime impérial | n = SFM × 12 / (π × D) | n ≈ 3,82 × SFM / D |
| Avance de fraisage | vf = n × z × fz | — |
| Taraudage rigide | F = pas × n | — |

## Erreurs fréquentes

- Calculatrice en radians au lieu de degrés.
- Utiliser le diamètre au lieu du rayon dans les coordonnées d’un cercle de perçage.
- Oublier que l’angle d’une fraisure est l’angle **inclus** : on divise par deux pour la tangente.
- Arrondir trop tôt : gardez quatre décimales jusqu’au résultat final, puis arrondissez à la résolution de la machine.
- Confondre la conicité sur le diamètre et sur le rayon.

## Liste de vérification

- [ ] Calculatrice en degrés (DEG), pas en radians
- [ ] Une seule unité dans le calcul, et `G20` ou `G21` vérifié avant le cycle
- [ ] Cercle de perçage : le **rayon** dans X = R cos θ et Y = R sin θ, pas le diamètre
- [ ] Distance entre deux trous voisins revérifiée : 2 × R × sin(180° / n)
- [ ] Barre sinus : H = L × sin θ, L mesuré entre les centres des rouleaux
- [ ] Conicité : demi-angle = arctan( (D − d) / (2 × L) ), pas l’angle plein

## FAQ

### Quelle calculatrice utiliser ?
N’importe quelle calculatrice scientifique avec sin, cos, tan et leurs inverses. Plusieurs commandes CNC ont aussi une calculatrice intégrée avec triangles et cercles de perçage.

### Faut-il apprendre les tables de foret et de taraud par cœur ?
Non : gardez une table plastifiée près de la machine. Mais retenez la règle métrique « foret = diamètre − pas » pour les filets à pas gros, voir [[drilling-reaming]].

## À valider en atelier (Michaël)

- Ajouter les calculs les plus fréquents à SMF Mécanique (par exemple un cas réel de cercle de perçage ou de barre sinus).

## Sources

- [NIST — Special Publication 811, Guide for the Use of the International System of Units](https://www.nist.gov/pml/special-publication-811) (définition du pouce : 25,4 mm exactement), consulté le 28 novembre 2026.
- [Sandvik Coromant — Milling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions), consulté le 28 novembre 2026.
- [Sandvik Coromant — Turning formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/turning-formulas-definitions), consulté le 28 novembre 2026.
- [Gouvernement du Canada — Loi sur les poids et mesures, annexe II](https://laws-lois.justice.gc.ca/fra/lois/w-6/page-7.html) : verge = 0,9144 m, pouce = 1/36 verge (25,4 mm exactement). Consulté le 28 novembre 2026.
- [NORAMARK — Countersink dimensions for flat head screws](https://www.noramark.com/resources/charts/countersink-dimensions/) : fraisures à 82° (vis en pouces) et 90° (vis métriques). Consulté le 28 novembre 2026.
- [Eugene Fastener — Flat head socket screw countersink guide (82° vs 90°)](https://www.eugenefast.com/home/page/resources/flat-head-socket-screw-countersink-guide) : ASME B18.3 à 82°, ISO 10642 à 90°. Consulté le 28 novembre 2026.
=== en
You don’t need to have been good at math in school. In the shop you don’t need much, but you need to know a handful of formulas **well**: unit conversion, right triangles, bolt circles, chamfers, tapers. With those and a scientific calculator you can work out most dimensions that aren’t written directly on the print.

## Inches, millimetres and fractions

The inch is **exactly 25.4 mm** by definition (NIST). Multiply to go to millimetres, divide to go back to inches.

| Inches (fraction) | Inches (decimal) | Millimetres |
|---|---|---|
| 1/64 | 0.015625 | 0.397 |
| 1/32 | 0.03125 | 0.794 |
| 1/16 | 0.0625 | 1.588 |
| 1/8 | 0.125 | 3.175 |
| 1/4 | 0.250 | 6.350 |
| 3/8 | 0.375 | 9.525 |
| 1/2 | 0.500 | 12.700 |
| 3/4 | 0.750 | 19.050 |
| 1 | 1.000 | 25.400 |

> [!TIP] In an imperial shop we talk in thousandths (“thou”): 0.001 in ≈ 0.025 mm. So a hundredth of a millimetre is about four tenths of a thou (0.0004 in). Keeping that order of magnitude in your head stops factor-of-ten mistakes.

> [!WARN] Don’t mix units in a program. Check G20 (inch) or G21 (mm) at the top of the program and on the control before the first cycle. See [[gcode]].

## The right triangle: the base of everything

Most “hidden” dimensions come down to a right triangle. With hypotenuse h, opposite side o and adjacent side a at angle θ:

> [!FORMULA] sin θ = o / h · cos θ = a / h · tan θ = o / a · and h² = a² + o² (Pythagoras)

Memory aid: **SOH CAH TOA**. Set the calculator to **degrees** (DEG), not radians.

> [!EXAMPLE] A 30° chamfer must take 5 mm off the face. What length along the axis? tan 30° = 5 / a, so a = 5 / tan 30° = 5 / 0.5774 ≈ 8.66 mm.

## Bolt circles

For n equally spaced holes on a circle of radius R centred at the origin, hole k (starting at 0°) sits at θ = k × 360° / n, and:

> [!FORMULA] X = R × cos θ · Y = R × sin θ

> [!EXAMPLE] 6 holes on a Ø100 mm circle (R = 50), first hole at 0°:
> - Hole 1 (0°): X 50.000, Y 0.000
> - Hole 2 (60°): X 25.000, Y 43.301
> - Hole 3 (120°): X −25.000, Y 43.301
> - Hole 4 (180°): X −50.000, Y 0.000
> - Hole 5 (240°): X −25.000, Y −43.301
> - Hole 6 (300°): X 25.000, Y −43.301

> [!TIP] If the print offsets the first hole (say to 30°), just add that offset to every angle. And always check that the distance between two neighbouring holes equals 2 × R × sin(180° / n): here 2 × 50 × sin 30° = 50 mm. If it doesn’t, one coordinate is wrong.

Many controls have a bolt-circle cycle (or CAM works it out), but doing it by hand lets you check the program.

## Chamfers and countersinks

For a chamfer or countersink made with a pointed tool, the relationship between the edge diameter and the depth depends on the tool’s half angle.

> [!FORMULA] depth = (target diameter − starting diameter) / 2 / tan(tool angle / 2)

| Tool angle | Depth per 1 mm of extra diameter |
|---|---|
| 90° | 0.500 mm |
| 82° (imperial flat-head screws) | ≈ 0.575 mm |
| 100° | ≈ 0.420 mm |
| 120° | ≈ 0.289 mm |

> [!EXAMPLE] 90° countersink to Ø12 mm on a Ø6.6 mm hole: depth = (12 − 6.6) / 2 / tan 45° = 2.7 mm below the surface. With a chamfer mill, also account for the tool tip if it isn’t sharp.

> [!WARN] Imperial flat-head screws are **82°**, ISO metric ones **90°**. A countersink at the wrong angle leaves the head bearing on a single ring.

## Sine bar and precise angles

A sine bar of length L (between roller centres) set on a gauge-block stack of height H gives an angle θ:

> [!FORMULA] H = L × sin θ

> [!EXAMPLE] 5 in sine bar for 15°: H = 5 × sin 15° = 5 × 0.2588 = 1.2941 in of blocks.

## Tapers

A taper is described by the difference in diameters over a length. Imperial shops often talk about **taper per foot** (TPF) or per inch.

> [!FORMULA] half angle = arctan( (D − d) / (2 × L) ) · taper per foot = (D − d) × 12 / L (in inches)

> [!EXAMPLE] A part goes from Ø30 mm to Ø26 mm over 40 mm: half angle = arctan(4 / 80) = arctan 0.05 ≈ 2.86°. That’s the angle to set on the compound of a manual lathe.

## Cutting formulas, the short version

Details are in [[feeds-speeds]], but two shortcuts are worth memorising:

| Need | Formula | Shortcut |
|---|---|---|
| Metric rpm | n = Vc × 1000 / (π × D) | n ≈ 318 × Vc / D |
| Imperial rpm | n = SFM × 12 / (π × D) | n ≈ 3.82 × SFM / D |
| Milling feed | vf = n × z × fz | — |
| Rigid tapping | F = pitch × n | — |

## Common mistakes

- Calculator in radians instead of degrees.
- Using the diameter instead of the radius in bolt-circle coordinates.
- Forgetting that a countersink angle is the **included** angle: halve it for the tangent.
- Rounding too early: keep four decimals to the final result, then round to the machine’s resolution.
- Mixing up taper on the diameter and taper on the radius.

## Checklist

- [ ] Calculator in degrees (DEG), not radians
- [ ] One unit system in the calculation, and `G20` or `G21` checked before the cycle
- [ ] Bolt circle: the **radius** in X = R cos θ and Y = R sin θ, not the diameter
- [ ] Distance between neighbouring holes rechecked: 2 × R × sin(180° / n)
- [ ] Sine bar: H = L × sin θ, L measured between roller centres
- [ ] Taper: half-angle = arctan( (D − d) / (2 × L) ), not the full angle

## FAQ

### Which calculator should I use?
Any scientific calculator with sin, cos, tan and their inverses. Many CNC controls also have a built-in calculator with triangles and bolt circles.

### Should I memorise drill and tap charts?
No: keep a laminated chart by the machine. But remember the metric rule “drill = diameter − pitch” for coarse threads; see [[drilling-reaming]].

## For Michaël to review

- Add the calculations used most often at SMF Mécanique (for example a real bolt-circle or sine-bar case).

## Sources

- [NIST — Special Publication 811, Guide for the Use of the International System of Units](https://www.nist.gov/pml/special-publication-811) (inch defined as exactly 25.4 mm), consulted November 28, 2026.
- [Sandvik Coromant — Milling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions), consulted November 28, 2026.
- [Sandvik Coromant — Turning formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/turning-formulas-definitions), consulted November 28, 2026.
- [Government of Canada — Weights and Measures Act, Schedule II](https://laws-lois.justice.gc.ca/eng/acts/w-6/page-7.html): yard = 0.9144 m, inch = 1/36 yard (exactly 25.4 mm). Consulted November 28, 2026.
- [NORAMARK — Countersink dimensions for flat head screws](https://www.noramark.com/resources/charts/countersink-dimensions/): 82° (inch screws) and 90° (metric screws) countersinks. Consulted November 28, 2026.
- [Eugene Fastener — Flat head socket screw countersink guide (82° vs 90°)](https://www.eugenefast.com/home/page/resources/flat-head-socket-screw-countersink-guide): ASME B18.3 at 82°, ISO 10642 at 90°. Consulted November 28, 2026.
