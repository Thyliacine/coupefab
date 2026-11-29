voice: machinist
prereq: feeds-speeds, fixturing
=== fr
intro: Quand une fraise broute ou casse, évitez de toucher à l’avance au hasard. Partez de ce qui est le plus souvent coupable : la longueur de sortie, le serrage de la pièce et l’engagement radial. Neuf fois sur dix, la réponse est là.
key:
- Broutage : réduisez d’abord la sortie d’outil, améliorez le serrage, réduisez l’engagement radial.
- Changer le régime de quelques pour cent, à charge de copeau constante, sort souvent d’une zone instable.
- Bris dès la plongée : rampe ou hélice si la fraise ne coupe pas au centre.
- Amincissement : épaisseur réelle ≈ fz × √(1 − (1 − 2ae/D)²) ; à 10 % d’engagement, facteur 0,6.
- L’acier s’allonge d’environ 11,5 µm par mètre et par degré : réchauffez avant les cotes serrées.
tips:
- Un bris au premier contact pointe vers un correcteur ou un décalage, pas vers l’outil.
- Arrondissez les coins intérieurs du parcours : l’engagement y explose.
quiz:
? Première chose à vérifier quand une fraise broute ?
+ La longueur de sortie de l’outil
- La couleur du liquide de coupe
- La marque de la machine
= La flèche monte avec le cube de la sortie ; c’est la cause la plus fréquente.
? La fraise casse dès la plongée. Cause probable ?
- Avance trop basse
+ Plongée droite avec une fraise qui ne coupe pas au centre
- Liquide trop froid
= Il faut une rampe ou une hélice.
? Surface qui frotte, copeaux en poussière. Que faire ?
- Baisser l’avance
+ Augmenter la charge de copeau
- Baisser la vitesse
= Un copeau trop mince frotte au lieu de couper ; voir l’amincissement des copeaux.
? Fraise Ø 12, ae 1,2 mm, on veut 0,05 mm de copeau réel. Quelle fz ?
- 0,03 mm
- 0,05 mm
+ Environ 0,083 mm
= Facteur 0,6 : 0,05 ÷ 0,6 ≈ 0,083 mm.
=== en
intro: When an end mill chatters or breaks, avoid touching the feed at random. Start with the usual suspects: stick-out, workholding and radial engagement. Nine times out of ten, the answer is there.
key:
- Chatter: shorten stick-out first, improve clamping, reduce radial engagement.
- Shifting rpm a few percent at constant chip load often leaves an unstable zone.
- Breakage on plunge: ramp or helix if the cutter isn’t centre-cutting.
- Chip thinning: real thickness ≈ fz × √(1 − (1 − 2ae/D)²); at 10% engagement, factor 0.6.
- Steel grows about 11.5 µm per metre per degree: warm up before tight dimensions.
tips:
- A break at first contact points to a length offset or work offset, not the tool.
- Round inside corners in the toolpath: engagement spikes there.
quiz:
? First thing to check when an end mill chatters?
+ Tool stick-out
- Coolant colour
- Machine brand
= Deflection rises with the cube of stick-out; it’s the most common cause.
? The end mill breaks right on plunge. Likely cause?
- Feed too low
+ Straight plunge with a non-centre-cutting end mill
- Coolant too cold
= You need a ramp or helix.
? Rubbing finish, dusty chips. What do you do?
- Lower the feed
+ Raise the chip load
- Lower the speed
= A chip that’s too thin rubs instead of cutting; see chip thinning.
? Ø 12 end mill, ae 1.2 mm, you want a 0.05 mm real chip. Which fz?
- 0.03 mm
- 0.05 mm
+ About 0.083 mm
= Factor 0.6: 0.05 ÷ 0.6 ≈ 0.083 mm.
