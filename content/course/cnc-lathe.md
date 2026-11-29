voice: machinist
prereq: gcode, work-offsets
=== fr
intro: Au tour CNC, une ligne mérite toujours d’être relue deux fois : la limite de régime avec G96. Une pièce longue, des mors mal serrés et une broche qui monte au maximum, c’est l’accident à ne jamais voir. Le reste, correcteurs, rayon de bec et plaquettes, s’apprend avec de la méthode.
key:
- G96 = vitesse de coupe constante ; G97 = régime constant (filetage, perçage au centre).
- Avec G96, une limite de régime est obligatoire et compatible avec le mandrin et les mors.
- On corrige dans l’usure, pas dans la géométrie.
- n = 1 000 × Vc ÷ (π × D) : à Vc 200, Ø 80 → 796 tr/min, Ø 10 → 6 366 tr/min.
- Ra théorique ≈ f² ÷ (32 × r) × 1 000 : diviser l’avance par deux divise Ra par quatre.
tips:
- Notez si la machine programme X au diamètre ou au rayon avant de corriger une cote.
- Filetez toujours en G97 avec le cycle de votre commande, pas celui d’une autre.
quiz:
? Que se passe-t-il avec G96 sans limite de régime en dressant vers le centre ?
+ La broche accélère jusqu’à son maximum
- La broche ralentit
- Rien
= La broche accélère quand le diamètre diminue ; sans limite, elle monte au maximum.
? Où entrer une petite correction après mesure de la pièce ?
- Dans la géométrie
+ Dans l’usure
- Dans le programme
= La géométrie reste la référence ; l’usure absorbe les corrections.
? Quel mode pour le filetage ?
- G96
+ G97
- G95 seulement
= Le filetage se fait à régime constant, G97.
? Vc = 200 m/min en G96. Régime à Ø 10 mm ?
- 796 tr/min
+ Environ 6 366 tr/min
- 20 000 tr/min
= 1 000 × 200 ÷ (π × 10) ≈ 6 366 tr/min : d’où la limite de régime.
? Plaquette r = 0,8, avance 0,2 mm/tr. Ra théorique ?
- 0,39 µm
+ Environ 1,56 µm
- 6,25 µm
= 0,2² ÷ (32 × 0,8) × 1 000 ≈ 1,56 µm.
=== en
intro: On a CNC lathe, one line always deserves a second read: the RPM limit with G96. A long part, poorly clamped jaws and a spindle running to maximum is the accident you never want to see. The rest, offsets, nose radius and inserts, comes with method.
key:
- G96 = constant surface speed; G97 = constant rpm (threading, centre drilling).
- With G96 a spindle limit is mandatory and must suit the chuck and jaws.
- Correct in wear, not in geometry.
- n = 1,000 × Vc ÷ (π × D): at Vc 200, 80 mm → 796 RPM, 10 mm → 6,366 RPM.
- Theoretical Ra ≈ f² ÷ (32 × r) × 1,000: halving the feed quarters Ra.
tips:
- Note whether the machine programs X on diameter or radius before correcting a dimension.
- Always thread in G97 with your own control’s cycle, not another one’s.
quiz:
? What happens with G96 and no spindle limit when facing to centre?
+ The spindle speeds up to its maximum
- The spindle slows down
- Nothing
= The spindle speeds up as diameter shrinks; without a limit it goes to max.
? Where do you enter a small correction after measuring the part?
- Geometry
+ Wear
- The program
= Geometry stays the reference; wear absorbs corrections.
? Which mode for threading?
- G96
+ G97
- G95 only
= Threading is done at constant rpm, G97.
? Vc = 200 m/min in G96. RPM at 10 mm diameter?
- 796 RPM
+ About 6,366 RPM
- 20,000 RPM
= 1,000 × 200 ÷ (π × 10) ≈ 6,366 RPM: hence the RPM limit.
? r = 0.8 insert, 0.2 mm/rev feed. Theoretical Ra?
- 0.39 µm
+ About 1.56 µm
- 6.25 µm
= 0.2² ÷ (32 × 0.8) × 1,000 ≈ 1.56 µm.
