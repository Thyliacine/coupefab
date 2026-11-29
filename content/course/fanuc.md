voice: machinist
prereq: gcode, work-offsets
=== fr
intro: « C’est une Fanuc », ça ne dit pas tout. Deux machines Fanuc peuvent se comporter différemment selon les options achetées et les paramètres du constructeur. Avant d’envoyer un programme d’une machine à l’autre, on vérifie les options, le format attendu et chaque `G10`.
key:
- 0i-F Plus : usage général ; 30i/31i/32i-B Plus : grande vitesse, multi-axes et 5 axes.
- Les options achetées (origines additionnelles, cycles, macro) changent ce que la machine accepte.
- Le constructeur de la machine règle des paramètres qui modifient le comportement.
- `G10` en `G90` remplace la valeur de l’origine ; en `G91`, elle s’ajoute à chaque exécution.
- Exemple : G54 X à −400,000 et `G91 G10 L2 P1 X0.5` → −398,500 après trois cycles.
tips:
- Gardez la liste des options de chaque machine avec son manuel.
- Testez un programme venu d’une autre Fanuc en essai à blanc.
quiz:
? Deux machines Fanuc acceptent-elles toujours le même programme ?
- Oui
+ Pas forcément : options et paramètres diffèrent
- Seulement en pouces
= Les options et réglages du constructeur varient.
? Quelle série vise le 5 axes et la grande vitesse ?
- 0i-F Plus
+ 30i/31i/32i-B Plus
- Aucune
= Selon Fanuc America.
? Avant de transférer un programme entre deux Fanuc, que faire ?
- Rien
+ Vérifier les options et faire un essai à blanc
- Changer le post au hasard
= On valide le comportement réel.
? G54 X = −400,000. Le programme contient `G91 G10 L2 P1 X0.5` et tourne 3 fois. Valeur de G54 X ?
- −400,000
- −399,500
+ −398,500
= En G91, chaque exécution ajoute 0,5 : −400 + 3 × 0,5 = −398,5.
? Comment écrire G54 X à −399,5 de façon répétable ?
+ `G90 G10 L2 P1 X-399.5`
- `G91 G10 L2 P1 X-399.5`
- `G10 L20 P1 X-399.5`
= En G90, la valeur remplace ; L20 vise les origines additionnelles, pas G54.
=== en
intro: “It’s a Fanuc” doesn’t tell the whole story. Two Fanuc machines can behave differently depending on purchased options and the builder’s parameters. Before moving a program from one machine to another, check the options, the expected format and every `G10`.
key:
- 0i-F Plus: general purpose; 30i/31i/32i-B Plus: high speed, multi-axis and 5-axis.
- Purchased options (extra offsets, cycles, macro) change what the machine accepts.
- The machine builder sets parameters that change behaviour.
- `G10` in `G90` replaces the offset value; in `G91`, it adds on every run.
- Example: G54 X at −400.000 and `G91 G10 L2 P1 X0.5` → −398.500 after three cycles.
tips:
- Keep each machine’s option list with its manual.
- Dry-run any program that came from another Fanuc.
quiz:
? Do two Fanuc machines always accept the same program?
- Yes
+ Not necessarily: options and parameters differ
- Only in inches
= Options and builder settings vary.
? Which series targets 5-axis and high speed?
- 0i-F Plus
+ 30i/31i/32i-B Plus
- None
= Per Fanuc America.
? Before moving a program between two Fanucs?
- Nothing
+ Check options and dry-run
- Swap posts at random
= Validate real behaviour.
? G54 X = −400.000. The program contains `G91 G10 L2 P1 X0.5` and runs 3 times. G54 X value?
- −400.000
- −399.500
+ −398.500
= In G91 each run adds 0.5: −400 + 3 × 0.5 = −398.5.
? How do you set G54 X to −399.5 repeatably?
+ `G90 G10 L2 P1 X-399.5`
- `G91 G10 L2 P1 X-399.5`
- `G10 L20 P1 X-399.5`
= In G90 the value replaces; L20 targets additional offsets, not G54.
