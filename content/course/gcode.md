voice: machinist
=== fr
intro: Même quand la FAO écrit presque tout le code, chaque programme se relit avant d’être lancé. Savoir ce que font G0, G1, G43 ou G92, c’est ce qui permet de repérer une erreur de post ou un mauvais plan avant qu’elle devienne un bruit dans la machine.
key:
- Les codes modaux restent actifs jusqu’à ce qu’un autre code de leur groupe les remplace.
- G20/G21, G90/G91 et G17/G18/G19 se déclarent au début du programme, sans rien supposer.
- G92 est puissant et piégeux ; si vous ne maîtrisez pas son annulation, évitez-le.
- Temps d’un mouvement = longueur ÷ avance × 60 : 330 mm à F800 ≈ 24,8 s.
- Avec `G41 D1` et D1 = 5 mm, le centre de la fraise passe à 5 mm de la ligne programmée.
tips:
- Mettez une ligne de sécurité au début de chaque programme (unités, plan, absolu, annulation des compensations).
- Vérifiez l’unité de P dans G4 sur votre commande : secondes ou millisecondes.
quiz:
? Que veut dire « modal » ?
+ Le code reste actif jusqu’à ce qu’un autre de son groupe le remplace
- Le code ne marche qu’une ligne
- Le code est optionnel
= Un G1 reste actif sur les lignes suivantes jusqu’à un G0, G2 ou G3.
? Quel code passe en coordonnées incrémentales ?
- G90
+ G91
- G53
= G90 = absolu, G91 = incrémental.
? Quel plan est habituel au tour ?
- G17
+ G18
- G19
= Le tour travaille dans le plan XZ, G18.
? Contour programmé de 330 mm à F800 (mm/min). Durée ?
- ≈ 2,4 s
+ ≈ 24,8 s
- ≈ 41 s
= 330 ÷ 800 × 60 ≈ 24,8 s.
? `G28 G91 Z0.` sans `G90` ensuite, puis `G0 X-8. Y-8.`. Que se passe-t-il ?
- La machine va au point (−8, −8)
+ Elle se déplace de 8 mm en X et en Y depuis la position actuelle
- Une alarme arrête tout
= G91 est modal : le mouvement suivant est incrémental.
=== en
intro: Even when CAM writes almost all the code, every program gets read before it runs. Knowing what G0, G1, G43 or G92 do is what lets you catch a post error or a wrong plane before it becomes a noise inside the machine.
key:
- Modal codes stay active until another code from their group replaces them.
- G20/G21, G90/G91 and G17/G18/G19 are declared at the top of the program; assume nothing.
- G92 is powerful and tricky; if you don’t master how to cancel it, avoid it.
- Move time = length ÷ feed × 60: 330 mm at F800 ≈ 24.8 s.
- With `G41 D1` and D1 = 5 mm, the cutter centre runs 5 mm off the programmed line.
tips:
- Put a safety line at the start of every program (units, plane, absolute, cancel compensations).
- Check the unit of P in G4 on your control: seconds or milliseconds.
quiz:
? What does “modal” mean?
+ The code stays active until another from its group replaces it
- The code works for one line only
- The code is optional
= A G1 stays active on following lines until a G0, G2 or G3.
? Which code switches to incremental coordinates?
- G90
+ G91
- G53
= G90 = absolute, G91 = incremental.
? Which plane is usual on a lathe?
- G17
+ G18
- G19
= The lathe works in the XZ plane, G18.
? A 330 mm programmed profile at F800 (mm/min). Duration?
- ≈ 2.4 s
+ ≈ 24.8 s
- ≈ 41 s
= 330 ÷ 800 × 60 ≈ 24.8 s.
? `G28 G91 Z0.` with no `G90` afterwards, then `G0 X-8. Y-8.`. What happens?
- The machine goes to the point (−8, −8)
+ It moves 8 mm in X and Y from the current position
- An alarm stops everything
= G91 is modal: the next move is incremental.
