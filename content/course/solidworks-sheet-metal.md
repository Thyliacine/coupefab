voice: mechanic
prereq: bend-allowance
=== fr
intro: SOLIDWORKS déplie n’importe quoi, mais il déplie avec les chiffres qu’on lui donne. Si le rayon et le facteur K ne sont pas ceux de la plieuse de l’atelier, la mise à plat est fausse, même si le modèle est parfait. On règle les paramètres de tôlerie avant de dessiner la première aile, et on mappe les lignes de pliage avant d’exporter.
key:
- Épaisseur réelle, rayon que l’outillage produit et tolérance de pliage (K, tableau ou déduction).
- Demandez au plieur son K-factor ou son tableau pour la matière, l’épaisseur et le V.
- Vérifiez que la pièce se déplie sans erreur avant d’exporter le DXF.
- BA = π × (R + K × T) × A ÷ 180 ; développé = parties droites + BA.
- Depuis 2022, les lignes de pliage ne vont plus seules dans un calque BEND : mappez-les.
tips:
- Faites un modèle de pièce de départ par matière et épaisseur avec les bons paramètres.
- Exportez la mise à plat en DXF avec seulement les contours et les lignes de pli voulues.
quiz:
? D’où doit venir le rayon de pliage du modèle ?
- De la valeur par défaut
+ De l’outillage réel de l’atelier
- Du client seulement
= Le rayon dépend du V et du poinçon utilisés.
? La mise à plat est fausse alors que le modèle est bon. Suspect ?
+ Le K-factor ou le tableau de pliage
- La couleur du modèle
- Le nombre de vues
= Le déplié dépend de la tolérance de pliage.
? Que vérifier avant d’exporter ?
- Le rendu photo
+ Que la pièce se déplie sans erreur
- La taille du fichier
= Un dépliage en erreur donne un DXF inutilisable.
? 2 mm d’épaisseur, R 2 mm, K 0,44, pli à 90°. Tolérance de pliage BA ?
- 3,48 mm
+ Environ 4,52 mm
- 6,28 mm
= π × (2 + 0,44 × 2) × 90 ÷ 180 ≈ 4,52 mm.
=== en
intro: SOLIDWORKS will flatten anything, but it flattens with the numbers you give it. If the radius and K-factor aren’t the shop brake’s, the flat pattern is wrong, even with a perfect model. Set the sheet-metal parameters before drawing the first flange, and map bend lines before exporting.
key:
- Real thickness, the radius the tooling produces, and bend allowance (K, table or deduction).
- Ask the brake operator for their K-factor or table for the material, thickness and die.
- Check the part flattens without errors before exporting the DXF.
- BA = π × (R + K × T) × A ÷ 180; flat length = straight portions + BA.
- Since 2022, bend lines no longer land on a BEND layer by themselves: map them.
tips:
- Make a start part per material and thickness with the right parameters.
- Export the flat pattern as DXF with only outlines and the bend lines you want.
quiz:
? Where should the model’s bend radius come from?
- The default value
+ The shop’s real tooling
- The customer only
= Radius depends on the die and punch used.
? The flat is wrong but the model is right. Suspect?
+ K-factor or bend table
- Model colour
- Number of views
= The flat depends on bend allowance.
? What do you check before export?
- The photo render
+ That the part flattens without errors
- File size
= A failed flatten gives an unusable DXF.
? 2 mm thick, R 2 mm, K 0.44, 90° bend. Bend allowance BA?
- 3.48 mm
+ About 4.52 mm
- 6.28 mm
= π × (2 + 0.44 × 2) × 90 ÷ 180 ≈ 4.52 mm.
