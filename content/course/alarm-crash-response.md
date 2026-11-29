voice: machinist
prereq: safety
=== fr
intro: Après une collision, le réflexe est d’appuyer sur RESET et de repartir. C’est la pire chose à faire. On met d’abord en sécurité, on photographie l’écran et on note le contexte. Ces cinq minutes font la différence entre une réparation rapide et un problème caché qui revient la semaine suivante.
key:
- Mettre en sécurité ; personne ne met les mains dans une machine qui peut bouger.
- Ne pas appuyer sur RESET tout de suite : photo du numéro, du texte et de la ligne de programme.
- Après une collision : vérifier broche, porte-outil, outil, pièce, montage et alignement avant de repartir.
- Un correcteur de longueur trop court de 40 mm fait descendre la pointe réelle 40 mm plus bas que commandé : Z2 devient Z−38.
- L’historique des touches (Key History sur Haas) montre souvent l’erreur de manipulation qui a précédé la collision.
tips:
- Gardez un cahier par machine pour les alarmes : numéro, date, contexte, correctif.
- Utilisez la recherche de codes d’erreur de CoupeFab pour la signification d’un code.
quiz:
? Une alarme s’affiche après une collision. Premier geste ?
- RESET et on repart
+ Mettre en sécurité, puis photographier l’écran
- Éteindre l’atelier
= Le contexte se perd au RESET.
? Que noter en plus du numéro d’alarme ?
+ Le programme, l’outil, l’origine et la ligne en cours
- Rien
- La météo
= Le contexte aide à trouver la cause.
? Après une collision légère, que vérifier avant de repartir ?
- Seulement la pièce
+ Broche, porte-outil, outil, montage et alignement
- La couleur de l’outil
= Une collision peut décaler ou abîmer plus que l’outil.
? Le correcteur H05 contient 85,20 mm, mais l’outil mesure réellement 125,20 mm. Où se trouve la pointe quand le programme commande G00 Z2. ?
- À Z2, la commande compense
- À Z42
+ À Z−38
= La commande croit la pointe 40 mm plus haute qu’elle n’est : 2 − 40 = −38.
? Après la collision, le faux-rond du porte-outil mesure 0,05 mm pour 0,01 mm toléré. Que faire ?
- Relancer en avance normale
+ Écarter le porte-outil et en installer un conforme
- Augmenter le correcteur de rayon
= Un porte-outil faussé hors tolérance ne doit pas retourner en production ; on le remplace avant de relancer.
=== en
intro: After a crash, the reflex is to hit RESET and go again. That’s the worst thing to do. Make it safe first, photograph the screen and note the context. Those five minutes are the difference between a quick fix and a hidden problem that comes back next week.
key:
- Make it safe; nobody puts hands in a machine that can move.
- Don’t press RESET right away: photo of the number, text and program line.
- After a crash: check spindle, holder, tool, part, fixture and alignment before restarting.
- A length offset 40 mm too short sends the real tip 40 mm lower than commanded: Z2 becomes Z−38.
- The keystroke history (Key History on Haas) often shows the handling mistake that came before the crash.
tips:
- Keep an alarm log per machine: number, date, context, fix.
- Use CoupeFab’s error code search for what a code means.
quiz:
? An alarm shows after a crash. First move?
- RESET and go
+ Make it safe, then photograph the screen
- Shut down the shop
= Context is lost on RESET.
? What do you note besides the alarm number?
+ Program, tool, offset and current line
- Nothing
- The weather
= Context helps find the cause.
? After a light crash, what do you check before restarting?
- Only the part
+ Spindle, holder, tool, fixture and alignment
- Tool colour
= A crash can shift or damage more than the tool.
? Offset H05 holds 85.20 mm, but the tool really measures 125.20 mm. Where is the tip when the program commands G00 Z2.?
- At Z2, the control compensates
- At Z42
+ At Z−38
= The control thinks the tip is 40 mm higher than it is: 2 − 40 = −38.
? After the crash, holder runout reads 0.05 mm against 0.01 mm allowed. What should be done?
- Restart at normal feed
+ Set the holder aside and fit one within tolerance
- Increase the radius offset
= A bent holder out of tolerance must not go back into production; replace it before restarting.
