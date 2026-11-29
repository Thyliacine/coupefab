voice: mechanic
prereq: dxf-best-practices
=== fr
intro: BricsCAD sert bien à dessiner des pièces de découpe qui passent ensuite dans SheetCam. La routine ne change pas : confirmer les unités, fermer les contours, enlever les doublons, puis DXFOUT en ASCII avec la sélection seulement. Deux minutes qui évitent les mauvaises surprises au FAO.
key:
- Confirmez les unités avec UNITS ou INSUNITS avant d’exporter.
- Fermez les contours avec JOIN ou PEDIT ; supprimez les doublons (OVERKILL si disponible).
- DXFOUT : ASCII, option Entities, 4 décimales si la machine l’exige.
- INSUNITS (1 = pouces, 4 = mm) ne convertit pas la géométrie : une pièce à la mauvaise taille se met à l’échelle (25,4).
- En pouces, 2 décimales arrondissent jusqu’à 0,005 po et peuvent ouvrir un contour ; 4 décimales suffisent.
tips:
- Gardez un calque « COUPE » et un calque « NOTES » : seul le premier s’exporte.
- Rouvrez le DXF dans le FAO et vérifiez une cote connue avant de lancer.
quiz:
? Quelle commande exporte le DXF dans BricsCAD ?
+ DXFOUT
- PLOT
- SAVEAS PDF
= DXFOUT, avec ses options de décimales, d’entités, de format et de version.
? Pourquoi exporter en ASCII plutôt qu’en binaire ?
- C’est plus petit
+ C’est le défaut, et certains logiciels ne lisent pas le binaire
- C’est obligatoire
= C’est le format par défaut de DXFOUT, et certains logiciels n’importent pas le DXF binaire.
? Un contour ouvert dans le DXF. Conséquence au plasma ?
+ Pas de compensation de kerf
- Une coupe plus rapide
- Rien
= La FAO ne peut pas décaler un contour ouvert du bon côté.
? Une pièce dessinée en pouces arrive 25,4 fois trop petite. Changer INSUNITS de 1 à 4 suffit-il ?
- Oui, la géométrie est convertie
+ Non, INSUNITS ne convertit pas la géométrie existante
- Oui, mais seulement en ASCII
= L’aide BricsCAD le précise : il faut mettre la pièce à l’échelle.
? Export en pouces avec 2 décimales. Arrondi maximal ?
- 0,00005 po
+ 0,005 po
- 0,05 po
= Une demi-unité de la deuxième décimale : 0,005 po (0,127 mm).
=== en
intro: BricsCAD works well for drawing cut parts that then go through SheetCam. The routine doesn’t change: confirm units, close contours, remove duplicates, then DXFOUT in ASCII with the selection only. Two minutes that avoid surprises in CAM.
key:
- Confirm units with UNITS or INSUNITS before export.
- Close contours with JOIN or PEDIT; remove duplicates (OVERKILL if available).
- DXFOUT: ASCII, Entities option, 4 decimals if the machine needs it.
- INSUNITS (1 = inches, 4 = mm) doesn’t convert geometry: a part at the wrong size gets scaled (25.4).
- In inches, 2 decimals round up to 0.005 in and can open a contour; 4 decimals are enough.
tips:
- Keep a “CUT” layer and a “NOTES” layer: only the first gets exported.
- Reopen the DXF in CAM and check a known dimension before running.
quiz:
? Which command exports DXF in BricsCAD?
+ DXFOUT
- PLOT
- SAVEAS PDF
= DXFOUT, with options for decimals, entities, format and version.
? Why ASCII rather than binary?
- It’s smaller
+ It’s the default, and some programs can’t read binary
- It’s mandatory
= It’s DXFOUT’s default format, and some programs don’t import binary DXF.
? An open contour in the DXF. Effect on plasma?
+ No kerf compensation
- Faster cut
- Nothing
= CAM can’t offset an open contour to the right side.
? A part drawn in inches arrives 25.4 times too small. Is changing INSUNITS from 1 to 4 enough?
- Yes, the geometry is converted
+ No, INSUNITS doesn’t convert existing geometry
- Yes, but only in ASCII
= BricsCAD Help says so: the part must be scaled.
? Export in inches with 2 decimals. Maximum rounding?
- 0.00005 in
+ 0.005 in
- 0.05 in
= Half a unit of the second decimal: 0.005 in (0.127 mm).
