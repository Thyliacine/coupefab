voice: mechanic
prereq: plasma-cutting
=== fr
intro: FireControl, c’est le logiciel de commande des tables Langmuir. Deux fonctions servent beaucoup : l’essai à blanc, pour vérifier le parcours sans arc, et « reprendre d’ici », pour repartir après une perte d’arc sans recouper toute la tôle.
key:
- Chargement, mise à l’échelle et rotation du G-code sans repasser par la FAO.
- Essai à blanc sans arc ; reprise à une ligne après une perte d’arc.
- Le THC utilise SMART Voltage et une coupure par vitesse.
tips:
- Faites un essai à blanc sur chaque nouvelle tôle pour vérifier qu’elle est bien dans la zone.
- Prenez le post Fusion ou SheetCam fourni par Langmuir pour FireControl.
quiz:
? À quoi sert l’essai à blanc ?
+ Vérifier le parcours sans allumer l’arc
- Couper plus vite
- Changer de consommable
= La machine suit le parcours sans couper.
? Perte d’arc au milieu d’une tôle. Quelle fonction ?
- Recommencer le fichier
+ Reprendre d’ici (run from here)
- Éteindre la table
= On repart à la bonne ligne.
? Quel réglage du THC FireControl gère la consigne de tension ?
+ SMART Voltage
- G92
- Le kerf
= Avec la coupure par vitesse dans les coins.
? Programme à 100 po/min, coupure par vitesse à 85 %. Quand le THC se fige-t-il ?
- Jamais
+ Quand la vitesse réelle descend sous 85 po/min
- Au-dessus de 85 po/min
= Dans les coins et les petits trous, pour que la torche ne plonge pas.
=== en
intro: FireControl is the control software for Langmuir tables. Two features get used a lot: dry run, to check the path without an arc, and run-from-here, to restart after an arc loss without recutting the whole sheet.
key:
- Load, scale and rotate G-code without going back to CAM.
- Dry run without an arc; restart at a line after an arc loss.
- THC uses SMART Voltage and a speed cutoff.
tips:
- Dry-run every new sheet to check it’s inside the area.
- Use the Fusion or SheetCam post Langmuir supplies for FireControl.
quiz:
? What is a dry run for?
+ Checking the path without lighting the arc
- Cutting faster
- Changing consumables
= The machine follows the path without cutting.
? Arc loss mid-sheet. Which feature?
- Restart the file
+ Run from here
- Turn the table off
= Restart at the right line.
? Which FireControl THC feature handles the voltage setpoint?
+ SMART Voltage
- G92
- Kerf
= Along with the corner speed cutoff.
? Program at 100 IPM, Torch Speed Cutoff at 85%. When does THC freeze?
- Never
+ When real speed drops below 85 IPM
- Above 85 IPM
= In corners and small holes, so the torch doesn’t dive.
