voice: mechanic
prereq: cut-charts
=== fr
intro: Le kerf, c’est la largeur de matière que l’arc enlève. Si la FAO ne le compense pas, ou le compense du mauvais côté, toutes les pièces sont fausses de la même erreur. On part de la valeur de la charte, puis on coupe un carré d’essai sans compensation et on mesure.
key:
- Le kerf de référence vient de la charte de votre source, pour votre consommable et votre épaisseur.
- Ne mélangez pas les manuels : deux documents pour la même source peuvent différer.
- Validez avec une coupe d’essai et corrigez le kerf dans l’outil de la FAO.
- Coupon sans compensation : kerf ≈ cote dessinée − carré mesuré ≈ trou mesuré − trou dessiné.
- Le FAO décale le parcours d’un demi-kerf de chaque côté.
tips:
- Coupez un carré et un trou d’essai : l’un dit le kerf, l’autre le côté de compensation.
- Un kerf qui grandit peu à peu signale des consommables usés.
quiz:
? Le carré extérieur sort trop petit de 0,5 mm par côté, le trou trop grand. Cause probable ?
- Kerf trop grand dans la FAO
+ Kerf trop petit dans la FAO, ou pas de compensation
- Mauvaise tôle
= Le parcours ne se décale pas assez vers la chute : augmenter le kerf de l’outil ou activer la compensation.
? D’où vient le kerf de départ ?
- De l’épaisseur seule
+ De la charte de votre source et de vos consommables
- D’une autre machine
= Chaque charte, consommable et épaisseur a sa valeur.
? Le kerf augmente au fil de la semaine. Pourquoi ?
- La tôle change de couleur
+ Les consommables s’usent
- Le DXF vieillit
= Une buse usée élargit l’arc.
? Coupon de 50 mm coupé sans compensation : le carré mesure 48,5 mm. Kerf réel ?
- 0,75 mm
+ 1,5 mm
- 3,0 mm
= 50 − 48,5 = 1,5 mm ; le trou doit confirmer (Ø25 → Ø26,5).
? Kerf de 1,5 mm saisi dans le FAO. Décalage du parcours de chaque côté ?
+ 0,75 mm
- 1,5 mm
- 3,0 mm
= Le parcours se décale d’un demi-kerf.
=== en
intro: Kerf is the width of material the arc removes. If CAM doesn’t compensate it, or compensates the wrong side, every part is off by the same error. Start from the chart value, then cut a test square without compensation and measure.
key:
- The reference kerf comes from your supply’s chart for your consumable and thickness.
- Don’t mix manuals: two documents for the same supply can differ.
- Validate with a test cut and correct the kerf in the CAM tool.
- Uncompensated coupon: kerf ≈ drawn size − measured square ≈ measured hole − drawn hole.
- CAM shifts the path by half a kerf on each side.
tips:
- Cut a test square and a hole: one gives the kerf, the other the compensation side.
- A kerf that slowly grows signals worn consumables.
quiz:
? The outside square is 0.5 mm small per side, the hole too big. Likely cause?
- Kerf set too large in CAM
+ Kerf set too small in CAM, or no compensation
- Wrong sheet
= The path doesn’t shift far enough into the scrap: increase the tool’s kerf or enable compensation.
? Where does the starting kerf come from?
- Thickness alone
+ Your supply’s chart for your consumables
- Another machine
= Each chart, consumable and thickness has its value.
? Kerf grows through the week. Why?
- The sheet changes colour
+ Consumables wear
- The DXF ages
= A worn nozzle widens the arc.
? 2 in coupon cut without compensation: the square measures 1.940 in. Real kerf?
- 0.030 in
+ 0.060 in
- 0.120 in
= 2 − 1.940 = 0.060 in; the hole should confirm (Ø1 → Ø1.060).
? 0.060 in kerf entered in CAM. Path offset on each side?
+ 0.030 in
- 0.060 in
- 0.120 in
= The path shifts by half a kerf.
