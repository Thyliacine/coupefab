voice: mechanic
=== fr
intro: Beaucoup de problèmes de découpe n’ont rien à voir avec la machine : un DXF à la mauvaise échelle, des traits en double, un contour ouvert. Chaque fichier se nettoie avant la FAO ; cinq minutes au bureau évitent une tôle perdue.
key:
- Échelle 1:1 et unités déclarées ; une pièce par fichier.
- Contours fermés, aucun doublon, arcs natifs, géométrie à Z = 0.
- Rien d’autre que la géométrie de coupe ; un calque par fonction.
- Pouces lus en millimètres : pièce 25,4 fois trop petite (4 po → 4 mm).
- Au routeur, rayon intérieur minimal = rayon de la fraise (6,35 mm → 3,175 mm).
tips:
- Ouvrez le DXF exporté dans un autre logiciel avant de l’envoyer : c’est la seule vraie vérification.
- Une cote de contrôle connue (ex. 100 mm) sur la pièce confirme l’échelle à l’ouverture.
quiz:
? Deux traits superposés dans un DXF donnent :
- Une coupe plus propre
+ Deux passes au même endroit
- Rien
= Chaque entité est coupée ; les doublons doublent la coupe.
? Pourquoi un contour fermé ?
+ Sans lui, pas de compensation de kerf ni de distinction intérieur/extérieur
- Pour réduire la taille du fichier
- Pour l’impression
= La FAO a besoin de contours fermés pour décaler l’outil du bon côté.
? Que faire des cotes et du cartouche ?
- Les laisser
+ Les retirer du fichier de coupe
- Les mettre en rouge
= Ils deviennent des coupes fantômes.
? Une patte de 4 po est exportée sans unité et lue en millimètres. Taille vue par la FAO ?
+ 4 mm
- 101,6 mm
- 10,16 mm
= Le chiffre 4 est lu en mm : la pièce est 25,4 fois trop petite.
? Fraise de 6,35 mm au routeur. Plus petit rayon de coin intérieur possible ?
- 0 mm (coin vif)
+ 3,175 mm
- 6,35 mm
= Le coin garde au minimum le rayon de la fraise.
=== en
intro: Many cutting problems have nothing to do with the machine: a DXF at the wrong scale, duplicate lines, an open contour. Every file gets cleaned before CAM; five minutes at the desk saves a scrapped sheet.
key:
- 1:1 scale and declared units; one part per file.
- Closed contours, no duplicates, native arcs, geometry at Z = 0.
- Nothing but cut geometry; one layer per function.
- Inches read as millimetres: part 25.4 times too small (4 in → 4 mm).
- On a router, minimum inside radius = cutter radius (1/4 in → 0.125 in).
tips:
- Open the exported DXF in another program before sending it: it’s the only real check.
- A known check dimension (e.g. 100 mm) confirms scale when the file opens.
quiz:
? Two overlapping lines in a DXF give:
- A cleaner cut
+ Two passes in the same place
- Nothing
= Each entity gets cut; duplicates cut twice.
? Why a closed contour?
+ Without it there’s no kerf compensation or inside/outside
- To shrink the file
- For printing
= CAM needs closed contours to offset the tool to the right side.
? What about dimensions and the title block?
- Leave them
+ Remove them from the cut file
- Colour them red
= They become phantom cuts.
? A 4 in tab is exported unitless and read as millimetres. Size seen by CAM?
+ 4 mm
- 101.6 mm
- 10.16 mm
= The number 4 is read as mm: the part is 25.4 times too small.
? 1/4 in end mill on a router. Smallest possible inside corner radius?
- 0 (sharp corner)
+ 0.125 in
- 0.25 in
= The corner keeps at least the cutter radius.
