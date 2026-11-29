voice: mechanic
prereq: fusion-cam, post-processors
=== fr
intro: Avec Fusion au plasma, une grande partie des problèmes vient du post : un post de fraiseuse utilisé pour la torche, ou une vieille version qui ne gère pas le THC. Le post se prend à la source, celle du fabricant de la table ou la bibliothèque Autodesk, et se valide sur une chute avec un coupon mesuré.
key:
- Langmuir : post Fusion pour FireControl sur la page Downloads de Langmuir.
- Torchmate et Hypertherm : posts de la bibliothèque Fusion ou du fabricant selon la commande.
- Le post gère torche, perçage et THC ; un post de fraisage ne convient pas.
- Coupon carré 100 mm + trou Ø50, saignée 1,5 mm : 98,5 / Ø51,5 = aucune compensation ; 101,5 / Ø48,5 = compensation en double.
- La compensation se fait à un seul endroit : Fusion ou la commande.
tips:
- Notez la version du post utilisée dans le nom du fichier G-code.
- Testez un nouveau post avec un carré et un trou sur une chute.
quiz:
? Où prendre le post Fusion d’une table Langmuir ?
+ Sur la page Downloads de Langmuir
- Sur un forum
- Dans SheetCam
= Langmuir fournit le post pour FireControl.
? Peut-on utiliser un post de fraiseuse pour une table plasma ?
- Oui
+ Non, il ne gère ni la torche ni le THC
- Seulement en métrique
= Le post plasma sort les codes de torche.
? Comment valider un nouveau post ?
- Couper une vraie pièce tout de suite
+ Couper un carré et un trou sur une chute
- Ne rien tester
= On valide sans risque.
? Coupon carré de 100 mm, saignée 1,5 mm : le carré mesure 101,5 mm et le trou Ø48,5. Diagnostic ?
- Aucune compensation
+ Compensation comptée deux fois
- Post de fraisage
= Fusion et la commande décalent chacune le parcours d’une demi-saignée : chaque arête finit une demi-saignée trop loin, côté chute.
? Même coupon, carré à 98,5 mm et trou à Ø51,5. Diagnostic ?
+ Aucune compensation de saignée
- Compensation en double
- Vitesse trop lente
= La torche suit la ligne : chaque arête perd une demi-saignée.
=== en
intro: With Fusion on plasma, a large share of problems come from the post: a mill post used for the torch, or an old version that doesn’t handle THC. Get the post from the source, the table maker or the Autodesk library, and validate it on scrap with a measured coupon.
key:
- Langmuir: Fusion post for FireControl on Langmuir’s Downloads page.
- Torchmate and Hypertherm: posts from the Fusion library or the maker depending on the controller.
- The post handles torch, pierce and THC; a mill post won’t do.
- 4 in square + Ø2 in hole coupon, 0.06 in kerf: 3.94 / Ø2.06 = no compensation; 4.06 / Ø1.94 = double compensation.
- Compensate in one place only: Fusion or the control.
tips:
- Put the post version in the G-code file name.
- Test a new post with a square and a hole on scrap.
quiz:
? Where do you get the Fusion post for a Langmuir table?
+ Langmuir’s Downloads page
- A forum
- SheetCam
= Langmuir supplies the post for FireControl.
? Can you use a mill post on a plasma table?
- Yes
+ No, it handles neither torch nor THC
- Metric only
= The plasma post outputs torch codes.
? How do you validate a new post?
- Cut a real part right away
+ Cut a square and a hole on scrap
- No testing
= Validate without risk.
? 4 in square coupon, 0.06 in kerf: the square measures 4.06 in and the hole Ø1.94 in. Diagnosis?
- No compensation
+ Compensation applied twice
- Milling post
= Fusion and the control each offset the path by half a kerf: each edge ends up half a kerf too far, toward the scrap.
? Same coupon, square at 3.94 in and hole at Ø2.06 in. Diagnosis?
+ No kerf compensation
- Double compensation
- Speed too slow
= The torch follows the line: each edge loses half a kerf.
