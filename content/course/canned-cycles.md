voice: machinist
prereq: gcode, drilling-reaming
=== fr
intro: Les cycles fixes remplacent des pages de code par une ligne, mais deux pièges reviennent à chaque programme : le retour entre les trous, G98 ou G99, et le G80 qui annule le cycle. Oubliez-le, et le prochain déplacement perce un trou de plus.
key:
- Un cycle : positionnement XY, rapide au plan R, usinage, action au fond, retour.
- G99 revient au plan R ; G98 revient au Z de départ pour passer par-dessus brides et mors.
- G80 annule le cycle avant tout déplacement hors cycle.
- Le mode de retour s’applique après le trou de la ligne : G98 sur le dernier trou avant l’obstacle.
- Pointe de foret ≈ 0,30 × D à 118° ; en taraudage rigide, F = régime × pas.
tips:
- Placez le plan R à 1 ou 2 mm au-dessus de la pièce, mais au-dessus de tout ce qui dépasse si vous utilisez G99.
- La profondeur du dessin est au plein diamètre : ajoutez la longueur de pointe du foret.
quiz:
? Une bride se trouve entre deux trous. Quel retour programmer ?
+ G98
- G99
- G80
= G98 remonte au Z de départ, au-dessus de la bride.
? Quel cycle pour un pointage ou un lamage avec pause au fond ?
- G81
+ G82
- G85
= G82 ajoute une temporisation au fond du trou.
? Que se passe-t-il si on oublie G80 ?
+ Le déplacement X/Y suivant déclenche un trou de plus
- La broche s’arrête
- Rien
= Le cycle reste modal tant qu’il n’est pas annulé.
? Trou traversant Ø 6,8 dans 20 mm, foret à 118°, 1 mm de débouchage. Quel Z ?
- −20,0
- −21,0
+ Environ −23,04
= Pointe 6,8 × 0,30 ≈ 2,04 mm ; 20 + 2,04 + 1 ≈ 23,04.
? Taraud M8 × 1,25 à 600 tr/min en G84. Quelle avance ?
- F125
+ F750
- F480
= F = régime × pas = 600 × 1,25 = 750 mm/min.
=== en
intro: Canned cycles replace pages of code with one line, but two traps show up in every program: the retract between holes, G98 or G99, and the G80 that cancels the cycle. Forget it, and the next move drills an extra hole.
key:
- A cycle: XY position, rapid to R plane, machining, action at the bottom, retract.
- G99 returns to the R plane; G98 returns to the start Z to clear clamps and jaws.
- G80 cancels the cycle before any non-cycle move.
- The return mode applies after that line’s hole: G98 on the last hole before the obstacle.
- Drill point ≈ 0.30 × D at 118°; in rigid tapping, F = RPM × pitch.
tips:
- Put the R plane 1 or 2 mm above the part, but above anything sticking up if you use G99.
- The print depth is full diameter: add the drill’s tip length.
quiz:
? There’s a clamp between two holes. Which retract?
+ G98
- G99
- G80
= G98 goes back up to the start Z, above the clamp.
? Which cycle for a spot or counterbore with a dwell at the bottom?
- G81
+ G82
- G85
= G82 adds a dwell at the bottom of the hole.
? What happens if you forget G80?
+ The next X/Y move triggers an extra hole
- The spindle stops
- Nothing
= The cycle stays modal until it is cancelled.
? 6.8 mm through hole in 20 mm, 118° drill, 1 mm breakthrough. Which Z?
- −20.0
- −21.0
+ About −23.04
= Point 6.8 × 0.30 ≈ 2.04 mm; 20 + 2.04 + 1 ≈ 23.04.
? M8 × 1.25 tap at 600 RPM in G84. Which feed?
- F125
+ F750
- F480
= F = RPM × pitch = 600 × 1.25 = 750 mm/min.
