voice: mechanic
prereq: dxf-best-practices
=== fr
intro: Les fichiers AutoCAD reçus des clients sont souvent des dessins complets : cotes, cartouche, hachures, blocs. On ne nettoie jamais l’original : on copie la pièce dans un nouveau dessin, on vérifie les unités avec une cote connue, puis on met à plat et on enlève les doublons.
key:
- Copiez les pièces dans un nouveau dessin ; ne nettoyez pas l’original.
- UNITS/INSUNITS, puis DIST sur une cote connue.
- Supprimez cotes et textes, mettez à Z = 0 (FLATTEN), OVERKILL pour les doublons, contours fermés.
tips:
- N’explosez pas les polylignes déjà propres : vous créez des segments à refermer.
- Comparez le nombre d’entités avant et après OVERKILL : un gros écart signale un fichier sale.
quiz:
? Quelle commande supprime les lignes superposées ?
- FLATTEN
+ OVERKILL
- EXPLODE
= OVERKILL supprime les doublons et les chevauchements.
? Comment vérifier que l’échelle est bonne ?
+ Mesurer une cote connue avec DIST
- Regarder l’écran
- Imprimer
= Une cote connue confirme unités et échelle.
? Pourquoi travailler sur une copie ?
- Pour aller plus vite
+ Pour garder l’original intact
- C’est une exigence d’AutoCAD
= Le dessin client reste la référence.
? Un dessin doit mesurer 300 mm, DIST donne 11,811. Que faire si la FAO travaille en mm ?
- Rien, la FAO corrigera
+ SCALE par 25,4 depuis 0,0, puis INSUNITS à 4
- SCALE par 0,0394
= Le dessin a été fait en pouces : 300 ÷ 25,4 = 11,811.
? Comment vérifier qu’un contour est vraiment fermé ?
- Il a l’air fermé à l’écran
+ Propriétés : Fermé = Oui sur la polyligne
- Il est sur le calque COUPE
= Un jour de 0,02 mm est invisible mais empêche la compensation de kerf.
=== en
intro: AutoCAD files from customers are often full drawings: dimensions, title block, hatching, blocks. Never clean the original: copy the part to a new drawing, check units against a known dimension, then flatten and remove duplicates.
key:
- Copy parts to a new drawing; don’t clean the original.
- UNITS/INSUNITS, then DIST on a known dimension.
- Delete dimensions and text, flatten to Z = 0 (FLATTEN), OVERKILL duplicates, closed contours.
tips:
- Don’t explode polylines that are already clean: you create segments to rejoin.
- Compare entity counts before and after OVERKILL: a big drop signals a dirty file.
quiz:
? Which command removes overlapping lines?
- FLATTEN
+ OVERKILL
- EXPLODE
= OVERKILL removes duplicates and overlaps.
? How do you check scale?
+ Measure a known dimension with DIST
- Eyeball the screen
- Print it
= A known dimension confirms units and scale.
? Why work on a copy?
- It’s faster
+ To keep the original intact
- AutoCAD requires it
= The customer drawing stays the reference.
? A part should be 300 mm, DIST reads 11.811. What do you do if CAM works in mm?
- Nothing, CAM will fix it
+ SCALE by 25.4 from 0,0, then set INSUNITS to 4
- SCALE by 0.0394
= It was drawn in inches: 300 ÷ 25.4 = 11.811.
? How do you check a contour is really closed?
- It looks closed on screen
+ Properties: Closed = Yes on the polyline
- It’s on the CUT layer
= A 0.02 mm gap is invisible but blocks kerf compensation.
