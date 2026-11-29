voice: machinist
prereq: post-processors
=== fr
intro: GibbsCAM se prend en main vite : on choisit la géométrie, l’outil et l’opération, et on voit tout de suite le résultat. Les modules se choisissent selon les machines de l’atelier. En multitâche, ce qui compte, c’est la définition de la machine, la synchronisation des flux et un post multi-flux testé à vide.
key:
- Gamme GO : Milling, Turning, MTM, Swiss, 5-Axis, Wire EDM ; version courante 2027.
- Démarche : géométrie et brut, outils réels, opération, paramètres, simulation, post.
- En multitâche, le cycle est limité par le flux le plus long : équilibrez les flux.
- Évaluez sur une pièce réelle, avec un post testé pour chaque machine.
tips:
- Achetez les modules qui correspondent à vos machines, pas plus.
- Gardez une bibliothèque d’outils commune à tous les postes.
quiz:
? Quel module pour un tour-fraiseur ?
- GO Milling
+ GO MTM
- Aucun
= GO MTM couvre le multitâche (GO Swiss pour les suisses).
? En multitâche, que simuler ?
- Seulement la matière
+ La machine complète
- Rien
= Les tourelles et broches peuvent entrer en collision.
? Dernière étape avant la machine ?
+ Post-traiter avec le bon post
- Choisir le brut
- Créer les outils
= Le post traduit pour votre commande.
? Broche principale 3:00, contre-broche 2:00, flux en parallèle. Cycle approximatif ?
- 5:00
+ Environ 3:00, plus transfert et attentes
- 2:00
= Le flux le plus long fixe le cycle quand les deux travaillent en même temps.
=== en
intro: GibbsCAM is quick to pick up: choose geometry, tool and operation, and you see the result right away. Modules are chosen to match the shop’s machines. On multi-task work, what counts is the machine definition, flow synchronisation and a multi-stream post proven with a dry run.
key:
- GO line-up: Milling, Turning, MTM, Swiss, 5-Axis, Wire EDM; current release 2027.
- Workflow: geometry and stock, real tools, operation, parameters, simulation, post.
- On multi-task, cycle time is limited by the longest flow: balance the flows.
- Evaluate on a real part, with a tested post for each machine.
tips:
- Buy the modules that match your machines, no more.
- Keep one tool library shared across seats.
quiz:
? Which module for a mill-turn?
- GO Milling
+ GO MTM
- None
= GO MTM covers multi-task (GO Swiss for Swiss-types).
? On multitasking, what do you simulate?
- Material only
+ The full machine
- Nothing
= Turrets and spindles can collide.
? Last step before the machine?
+ Post with the right post
- Pick the stock
- Create tools
= The post translates for your control.
? Main spindle 3:00, sub-spindle 2:00, flows in parallel. Approximate cycle?
- 5:00
+ About 3:00, plus transfer and waits
- 2:00
= The longest flow sets the cycle when both work at the same time.
