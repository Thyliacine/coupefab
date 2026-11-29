voice: machinist
prereq: gcode
=== fr
intro: Beaucoup de collisions viennent d’un chiffre au mauvais endroit : un Z entré dans G55 au lieu de G54, une longueur d’outil oubliée. Vérifiez toujours une nouvelle origine en MDI, lentement, avant de faire confiance au programme.
key:
- Position = coordonnées machine + décalage pièce + longueur d’outil (+ rayon si compensation).
- Le homing se fait avant toute prise d’origine.
- Vérification : G54 G0 X0 Y0, puis descente en Z lente, avec réduction d’avance, jusqu’à une hauteur sûre.
tips:
- Écrivez le décalage utilisé (G54, G55…) sur la feuille de réglage et sur le montage.
- Compensez le rayon du palpeur ou de l’outil dans le bon sens : faites le dessin sur un bout de papier si vous hésitez.
quiz:
? Que faire avant de prendre une origine pièce ?
- Lancer le programme
+ Faire le homing de la machine
- Mesurer la pièce
= Les décalages se rapportent aux coordonnées machine, établies par le homing.
? Pourquoi éviter G92 ?
+ Il crée un décalage temporaire facile à oublier d’annuler
- Il est trop lent
- Il n’existe que sur les tours
= Un G92 actif décale tout le programme suivant si on ne l’annule pas.
? Avec des longueurs d’outil réelles mesurées au présetteur, combien de fois mesure-t-on le Z de G54 ?
+ Une fois, les outils deviennent interchangeables
- Une fois par outil
- À chaque pièce
= C’est l’avantage des longueurs réelles mesurées depuis la face de broche.
? Bille de Ø 4 mm, contact sur la face gauche en venant de la gauche, X machine = −312,450. Où est la face ?
- −312,450
+ −310,450
- −314,450
= Le centre de la bille est 2 mm à gauche de la face : on ajoute le rayon.
=== en
intro: Many crashes come from a number in the wrong place: a Z entered in G55 instead of G54, a forgotten tool length. Always check a new offset in MDI, slowly, before trusting the program.
key:
- Position = machine coordinates + work offset + tool length (+ radius when compensating).
- Home the machine before setting any offset.
- Check: G54 G0 X0 Y0, then a slow Z move with feed override down to a safe height.
tips:
- Write the offset used (G54, G55…) on the setup sheet and on the fixture.
- Compensate the probe or tool radius in the right direction: sketch it on scrap paper if in doubt.
quiz:
? What do you do before setting a work offset?
- Run the program
+ Home the machine
- Measure the part
= Offsets refer to machine coordinates, which homing establishes.
? Why avoid G92?
+ It creates a temporary offset that’s easy to forget to cancel
- It’s too slow
- It only exists on lathes
= An active G92 shifts the whole following program if not cancelled.
? With true tool lengths from a presetter, how many times do you set G54 Z?
+ Once, the tools become interchangeable
- Once per tool
- Every part
= That’s the benefit of true lengths measured from the spindle face.
? Ø 4 mm ball, touching the left face from the left, machine X = −312.450. Where is the face?
- −312.450
+ −310.450
- −314.450
= The ball centre is 2 mm left of the face: add the radius.
