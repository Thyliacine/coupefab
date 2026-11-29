voice: mechanic
prereq: bend-allowance
=== fr
intro: Dans Inventor, la qualité d’un déplié dépend de deux règles : la règle de tôlerie et la règle de dépliage. Une règle par matière, épaisseur et outillage, avec les valeurs mesurées par le plieur, et le déplié comme le DXF sortent justes. À l’export : R12 si la machine l’exige, calques séparés, polyligne pour le contour.
key:
- Règle de tôlerie : matière, épaisseur, rayon, dégagements.
- Règle de dépliage : facteur K linéaire, tableau de pliage ou équation.
- Utilisez le gabarit Tôlerie et les fonctions natives (Face, Contour de face, Bord, Ourlet, Pli).
- Facteur K de 0,44 contre 0,33 sur une cornière de 2 mm : 0,34 mm d’écart par pli.
- DXF : clic droit sur Déplié › Enregistrer une copie sous ; calques par ampoule, géométrie en polyligne.
tips:
- Nommez les règles avec la matière, l’épaisseur et le V : « ACIER-3mm-V24 ».
- Exportez le DXF depuis le dépli, avec seulement les calques voulus.
quiz:
? Où entrer le facteur K mesuré par le plieur ?
+ Dans la règle de dépliage
- Dans le DXF
- Dans le cartouche
= Facteur K, tableau ou équation.
? Combien de règles créer ?
- Une seule pour tout
+ Une par combinaison matière / épaisseur / outillage
- Aucune
= Chaque combinaison donne un pli différent.
? Quel gabarit pour une pièce pliée ?
- Pièce standard
+ Tôlerie
- Assemblage
= Le gabarit Tôlerie donne accès au dépli.
? Une ligne de pliage sort sur le calque de coupe. Risque ?
- Aucun
+ Le laser ou le plasma la coupe
- Le DXF ne s’ouvre plus
= Gardez les lignes de pliage sur leur calque ou éteignez-les à l’export.
=== en
intro: In Inventor, flat pattern quality depends on two rules: the sheet metal rule and the unfold rule. One rule per material, thickness and tooling, with values measured by the brake operator, and the flat pattern and DXF come out right. On export: R12 if the machine needs it, separate layers, polyline for the outer profile.
key:
- Sheet metal rule: material, thickness, radius, reliefs.
- Unfold rule: linear K-factor, bend table or equation.
- Use the Sheet Metal template and native features (Face, Contour Flange, Flange, Hem, Fold).
- K-factor 0.44 versus 0.33 on a 2 mm angle: 0.34 mm difference per bend.
- DXF: right-click Flat Pattern › Save Copy As; layers by light bulb, geometry as polyline.
tips:
- Name rules with material, thickness and die: “STEEL-3mm-V24”.
- Export DXF from the flat pattern with only the layers you need.
quiz:
? Where does the brake operator’s measured K go?
+ In the unfold rule
- In the DXF
- In the title block
= K-factor, table or equation.
? How many rules should you create?
- One for everything
+ One per material / thickness / tooling combination
- None
= Each combination bends differently.
? Which template for a bent part?
- Standard part
+ Sheet Metal
- Assembly
= The Sheet Metal template gives access to the flat.
? A bend line exports on the cut layer. Risk?
- None
+ The laser or plasma cuts it
- The DXF no longer opens
= Keep bend lines on their own layer or switch them off on export.
