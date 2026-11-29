voice: machinist
=== fr
intro: Les maths d’atelier, ce n’est pas de l’algèbre : c’est une demi-douzaine de formules qu’on finit par connaître par cœur. Elles servent à vérifier ce que donne la FAO, pour trouver une cote qui n’est pas sur le dessin, et pour régler une conventionnelle sans programme.
learn:
- Convertir pouces, millièmes et millimètres sans erreur de facteur dix
- Résoudre un triangle rectangle avec SOH CAH TOA
- Calculer les coordonnées d’un cercle de perçage et les vérifier
- Trouver la profondeur d’une fraisure, la hauteur de cales d’une barre sinus et l’angle d’une conicité
key:
- 1 po = 25,4 mm exactement ; 0,001 po ≈ 0,025 mm.
- Cercle de perçage : X = R cos θ, Y = R sin θ, avec le **rayon**, calculatrice en degrés.
- Profondeur de fraisure = demi-différence de diamètre ÷ tan(demi-angle).
- Barre sinus : H = L × sin θ.
tips:
- Vérifiez un cercle de perçage avec la distance entre deux trous voisins : 2 × R × sin(180° / n).
- Gardez quatre décimales jusqu’au résultat final, puis arrondissez à la résolution de la machine.
quiz:
? Combien de millimètres font 0,375 po ?
- 9,375 mm
+ 9,525 mm
- 3,75 mm
= 0,375 × 25,4 = 9,525 mm.
? 4 trous sur un cercle de Ø80 mm, premier trou à 45°. Quelle est la coordonnée X du premier trou ?
- 56,569
+ 28,284
- 40,000
= R = 40 ; X = 40 × cos 45° ≈ 28,284.
? Quelle hauteur de cales pour une barre sinus de 100 mm à 30° ?
- 86,60 mm
+ 50,00 mm
- 57,74 mm
= H = 100 × sin 30° = 50 mm.
=== en
intro: Shop math isn’t algebra: it’s half a dozen formulas you end up knowing by heart. They’re used to check what CAM gives you, to find a dimension that isn’t on the print, and to set up a manual machine without a program.
learn:
- Convert inches, thousandths and millimetres without factor-of-ten errors
- Solve a right triangle with SOH CAH TOA
- Work out and check bolt-circle coordinates
- Find countersink depth, sine-bar block height and taper angle
key:
- 1 in = 25.4 mm exactly; 0.001 in ≈ 0.025 mm.
- Bolt circle: X = R cos θ, Y = R sin θ, using the **radius**, calculator in degrees.
- Countersink depth = half the diameter difference ÷ tan(half angle).
- Sine bar: H = L × sin θ.
tips:
- Check a bolt circle with the distance between neighbouring holes: 2 × R × sin(180° / n).
- Keep four decimals to the final result, then round to the machine’s resolution.
quiz:
? How many millimetres is 0.375 in?
- 9.375 mm
+ 9.525 mm
- 3.75 mm
= 0.375 × 25.4 = 9.525 mm.
? 4 holes on a Ø80 mm circle, first hole at 45°. What is the first hole’s X?
- 56.569
+ 28.284
- 40.000
= R = 40; X = 40 × cos 45° ≈ 28.284.
? What block height for a 100 mm sine bar at 30°?
- 86.60 mm
+ 50.00 mm
- 57.74 mm
= H = 100 × sin 30° = 50 mm.
