voice: mechanic
prereq: dxf-best-practices
=== fr
intro: SheetCam est très répandu pour le plasma. Le piège numéro un est classique : deux réglages d’unités indépendants, un pour l’écran et un pour le G-code. Une fois les unités, le post et les outils bien réglés, le logiciel devient très rapide.
key:
- Unités d’affichage (Application options) et unités du G-code (Post Processor) sont deux réglages distincts.
- La version d’essai est complète mais limite le G-code à environ 180 lignes.
- Les tutoriels intégrés modifient vos options : remettez-les ensuite.
- Un DXF en mm importé en pouces sort 25,4 fois trop grand ; l’inverse, 25,4 fois trop petit.
- L’outil plasma reprend la charte : exemple 10 mm, saignée 1,1 mm, 2 750 mm/min, perçage 9 mm et 0,4 s, coupe 4,6 mm.
tips:
- Créez un outil par épaisseur et par procédé à partir de la charte de coupe.
- Gardez un job modèle avec vos options : chaque nouvelle pièce part de là.
quiz:
? Le G-code sort en pouces alors que l’écran est en mm. Où regarder ?
- Application options
+ Options → Machine → Post Processor
- Le DXF
= L’unité du G-code se règle dans le post, indépendamment de l’affichage.
? Quelle est la limite de la version d’essai ?
+ Environ 180 lignes de G-code
- 30 jours
- Pas de DXF
= C’est le même exécutable, limité en sortie G-code.
? Après un tutoriel intégré, que faire ?
- Rien
+ Remettre vos Options et Job options
- Réinstaller le logiciel
= Les tutoriels changent matière, zone de travail et taille de table.
? Une bride de 200 mm dessinée en mm est importée en pouces. Taille affichée ?
- 200 mm
- 7,87 mm
+ 5 080 mm
= 200 po × 25,4 = 5 080 mm : on réimporte avec les bonnes unités.
? Saignée de 1,1 mm dans l’outil. Décalage du parcours de chaque côté ?
+ 0,55 mm
- 1,1 mm
- 2,2 mm
= Le parcours se décale d’une demi-saignée vers la chute.
=== en
intro: SheetCam is widely used for plasma. Trap number one is a classic: two independent unit settings, one for the screen and one for the G-code. Once units, the post and the tools are set, the software gets very fast.
key:
- Display units (Application options) and G-code units (Post Processor) are separate settings.
- The trial is complete but limits G-code to about 180 lines.
- Built-in tutorials change your options: reset them afterwards.
- A DXF in inches imported as mm comes out 25.4 times too small; the reverse, 25.4 times too big.
- The plasma tool copies the chart: 3/8 in example, kerf 0.042 in, 114 in/min, pierce 0.36 in and 0.4 s, cut 0.18 in.
tips:
- Make one tool per thickness and process from the cut chart.
- Keep a template job with your options: every new part starts from it.
quiz:
? G-code comes out in inches while the screen is in mm. Where do you look?
- Application options
+ Options → Machine → Post Processor
- The DXF
= G-code units are set in the post, separately from display.
? What is the trial limit?
+ About 180 lines of G-code
- 30 days
- No DXF
= Same executable, limited G-code output.
? After a built-in tutorial, what do you do?
- Nothing
+ Reset your Options and Job options
- Reinstall
= Tutorials change material, work area and table size.
? An 8 in flange drawn in inches is imported as mm. Displayed size?
- 8 in
+ 8 mm
- 203 in
= 8 mm is 25.4 times too small: re-import with the right units.
? A 0.042 in kerf in the tool. Path offset on each side?
+ 0.021 in
- 0.042 in
- 0.084 in
= The path shifts half a kerf toward the scrap.
