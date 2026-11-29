voice: machinist
prereq: gcode
=== fr
intro: La FAO ne parle pas à la machine ; c’est le post qui traduit. Quand un programme fait quelque chose de bizarre, que ce soit le format des arcs, un changement d’outil ou une compensation, on regarde le post avant le parcours. Un bon post, testé et versionné, vaut de l’or.
key:
- Le post décide des arcs, des changements d’outil, de la compensation, des codes plasma, du format et des lignes de sécurité.
- Prenez le post officiel ou celui du revendeur pour votre modèle exact et votre commande.
- Testez un nouveau post en essai à blanc et gardez-en une copie versionnée.
- Arc de (10, 0) à (0, 10), centre (0, 0) : I-10 J0 en incrémental, I0 J0 en absolu, R10 par le rayon.
- Fusion pour usage personnel retire les rapides et les changements d’outil automatiques : ce n’est pas le post.
tips:
- Notez dans l’en-tête du post la date et la raison de chaque modification.
- Un programme de test court (arcs, cycles, changement d’outil) valide un post en dix minutes.
quiz:
? Les arcs sortent avec des I J absolus mais la commande attend de l’incrémental. Où corriger ?
- Dans le parcours FAO
+ Dans le post
- À la commande, ligne par ligne
= Le format des arcs est une décision du post.
? Où trouver un post Mastercam fiable ?
+ Auprès du revendeur, pour votre machine et votre commande
- Sur un forum, n’importe lequel
- Dans Fusion
= Les posts Mastercam sont en général fournis et maintenus par le revendeur.
? Que faire avant d’usiner avec un post modifié ?
- Rien
+ Un essai à blanc avec un programme de test
- Augmenter les rapides
= On valide le comportement réel avant d’usiner une vraie pièce.
? Arc de (10, 0) à (0, 10), centre (0, 0). Centre en incrémental ?
+ I-10 J0
- I0 J0
- I10 J10
= Le centre est à −10 en X par rapport au point de départ.
? 2 000 mm de liaisons à 500 mm/min (pas de rapides). Durée ?
- 12 s
- 40 s
+ 4 min
= 2 000 ÷ 500 = 4 min ; à 10 000 mm/min, ce serait 12 s.
=== en
intro: CAM doesn’t talk to the machine; the post translates. When a program does something odd, whether arc format, a tool change or compensation, check the post before the toolpath. A good post, tested and versioned, is worth its weight in gold.
key:
- The post decides arcs, tool changes, compensation, plasma codes, format and safety lines.
- Use the official or reseller post for your exact model and control.
- Dry-run a new post and keep a versioned copy.
- Arc from (10, 0) to (0, 10), centre (0, 0): I-10 J0 incremental, I0 J0 absolute, R10 by radius.
- Fusion for personal use removes rapids and automatic tool changes: it’s not the post.
tips:
- Note the date and reason for every change in the post header.
- A short test program (arcs, cycles, tool change) validates a post in ten minutes.
quiz:
? Arcs come out with absolute I J but the control expects incremental. Where do you fix it?
- In the CAM toolpath
+ In the post
- At the control, line by line
= Arc format is the post’s decision.
? Where do you get a reliable Mastercam post?
+ From the reseller, for your machine and control
- Any forum
- From Fusion
= Mastercam posts are usually supplied and maintained by the reseller.
? What do you do before cutting with a modified post?
- Nothing
+ Dry-run a test program
- Raise the rapids
= Check real behaviour before cutting a real part.
? Arc from (10, 0) to (0, 10), centre (0, 0). Incremental centre?
+ I-10 J0
- I0 J0
- I10 J10
= The centre is −10 in X from the start point.
? 2,000 mm of linking moves at 500 mm/min (no rapids). Time?
- 12 s
- 40 s
+ 4 min
= 2,000 ÷ 500 = 4 min; at 10,000 mm/min it would be 12 s.
