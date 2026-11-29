voice: machinist
prereq: gcode, work-offsets
=== fr
intro: Sur une fraiseuse CNC, la pièce se fait surtout avant d’appuyer sur Départ cycle : lire le dessin, choisir le montage, simuler, préparer la feuille de réglage. Quand ces étapes sont faites, la première pièce est une vérification, pas un pari.
key:
- Dix étapes : dessin, montage, FAO, simulation, post, feuille de réglage, outils, origine, essai à blanc, première pièce.
- Simulez avec le vrai brut, le vrai montage et le vrai porte-outil.
- Première pièce : main sur l’arrêt d’urgence, rapides réduits, contrôle des cotes avant la série.
- n = Vc × 1 000 ÷ (π × D) ; Vf = fz × z × n.
- La flèche d’une fraise croît avec le cube de la sortie.
tips:
- Indiquez la longueur de sortie minimale de chaque outil sur la feuille de réglage : elle évite les collisions et le broutage.
- Pour le premier passage, montez le Z de 25 mm dans le décalage et regardez le parcours « dans le vide ».
quiz:
? Quand faire l’essai à blanc ?
- Après la série
+ Après la prise d’origine, avant la première pièce
- Jamais, la simulation suffit
= L’essai à blanc vérifie la machine réelle : origine, longueurs, montage.
? Combien de goujures pour une fraise carbure en aluminium ?
+ 2 à 3
- 6 et plus
- Ça n’a pas d’importance
= Moins de goujures laissent plus de place à l’évacuation des copeaux d’aluminium.
? Que doit contenir la feuille de réglage ?
- Seulement le nom du programme
+ L’origine, le montage, la liste d’outils avec la longueur de sortie et le temps de cycle
- Le prix de la pièce
= C’est le document qui permet à n’importe qui de refaire le même réglage.
? Fraise Ø 10 mm, 3 dents, Vc 300 m/min, fz 0,05 mm. Avance approximative ?
- 477 mm/min
+ 1 432 mm/min
- 9 549 mm/min
= n ≈ 9 549 tr/min ; Vf = 0,05 × 3 × 9 549 ≈ 1 432 mm/min.
? On double la sortie d’outil. La flèche, à effort égal ?
- Double
+ Est multipliée par environ 8
- Ne change pas
= Poutre en console : flèche proportionnelle au cube de la longueur.
=== en
intro: On a CNC mill, the part is mostly made before you press Cycle Start: reading the print, choosing the fixturing, simulating, preparing the setup sheet. When those steps are done, the first part is a check, not a gamble.
key:
- Ten steps: print, fixturing, CAM, simulation, post, setup sheet, tools, offset, dry run, first part.
- Simulate with the real stock, real fixture and real holder.
- First part: hand on the e-stop, rapids reduced, check dimensions before the run.
- n = Vc × 1,000 ÷ (π × D); Vf = fz × z × n.
- End mill deflection grows with the cube of stick-out.
tips:
- Put each tool’s minimum stick-out on the setup sheet: it prevents crashes and chatter.
- For the first pass, raise Z by 25 mm in the offset and watch the toolpath cut air.
quiz:
? When do you do the dry run?
- After the run
+ After setting the offset, before the first part
- Never, simulation is enough
= The dry run checks the real machine: offset, lengths, fixture.
? How many flutes for a carbide end mill in aluminum?
+ 2 to 3
- 6 or more
- It doesn’t matter
= Fewer flutes leave more room to clear aluminum chips.
? What goes on the setup sheet?
- Just the program name
+ Origin, fixturing, tool list with stick-out, and cycle time
- The part price
= It’s the document that lets anyone repeat the same setup.
? Ø 10 mm end mill, 3 flutes, Vc 300 m/min, fz 0.05 mm. Approximate feed?
- 477 mm/min
+ 1,432 mm/min
- 9,549 mm/min
= n ≈ 9,549 RPM; Vf = 0.05 × 3 × 9,549 ≈ 1,432 mm/min.
? You double tool stick-out. Deflection at the same load?
- Doubles
+ Is multiplied by about 8
- Does not change
= Cantilever beam: deflection proportional to the cube of length.
