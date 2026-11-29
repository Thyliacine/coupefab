voice: machinist
prereq: cnc-router
=== fr
intro: Sur un petit routeur grbl, UGS fait le lien entre le fichier et la machine. Avant de couper quoi que ce soit : assistant de configuration, réglages vérifiés avec $$, prise d’origine. Une machine mal configurée coupe proprement… à la mauvaise taille. Et quand une alarme sort, le code dit exactement quoi regarder.
key:
- grbl répond ok ou error à chaque ligne ; le post de la FAO doit être un post grbl.
- $$ affiche les réglages, $H fait l’origine, $X lève l’alarme sans rien réparer.
- Pas par mm : nouvelle valeur = ancienne × commandé ÷ mesuré.
- ALARM:1 et ALARM:3 : position perdue, refaire l’origine.
tips:
- Calibrez les pas sur la plus grande distance possible.
- Testez la sonde à la main (Pn:P) avant de lancer le cycle.
- Sauvegardez la liste $$ dans un fichier daté après chaque réglage.
quiz:
? Quelle commande liste les réglages grbl ?
+ $$
- $H
- G28
= $$ affiche tous les paramètres.
? Quelle commande lance la prise d’origine ?
- $$
+ $H
- M30
= $H fait le homing si la machine a des fins de course.
? $100=80, on commande 100 mm et on mesure 98 mm. Nouvelle valeur ?
- 78,4
+ 81,633
- 80,2
= 80 × 100 ÷ 98 = 81,633.
? Le programme s’arrête sur error:20. Cause probable ?
- Fin de course touchée
+ Commande non prise en charge : post non grbl
- Sonde déjà en contact
= error:20 = commande G-code non prise en charge ou invalide.
=== en
intro: On a small grbl router, UGS links the file and the machine. Before cutting anything: setup wizard, settings checked with $$, homing. A badly configured machine cuts cleanly… at the wrong size. And when an alarm comes up, the code tells you exactly what to look at.
key:
- grbl answers ok or error to each line; the CAM post must be a grbl post.
- $$ shows settings, $H homes, $X clears the alarm without fixing anything.
- Steps per mm: new value = old × commanded ÷ measured.
- ALARM:1 and ALARM:3: position lost, re-home.
tips:
- Calibrate steps over the longest distance you can.
- Test the probe by hand (Pn:P) before running the cycle.
- Save the $$ list to a dated file after each change.
quiz:
? Which command lists grbl settings?
+ $$
- $H
- G28
= $$ prints every setting.
? Which command homes the machine?
- $$
+ $H
- M30
= $H runs homing if the machine has limit switches.
? $100=80, you command 100 mm and measure 98 mm. New value?
- 78.4
+ 81.633
- 80.2
= 80 × 100 ÷ 98 = 81.633.
? The program stops on error:20. Likely cause?
- Hard limit hit
+ Unsupported command: non-grbl post
- Probe already triggered
= error:20 = unsupported or invalid G-code command.
