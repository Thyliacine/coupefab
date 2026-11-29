voice: mechanic
prereq: gcode
=== fr
intro: La carte Acorn est une façon éprouvée de rééquiper une vieille machine : le PC sert d’interface, la carte fait le mouvement. Avant d’acheter une licence, décidez ce dont la machine a vraiment besoin (3 ou 4 axes, programmes 3D, taraudage rigide) et rappelez-vous que la licence est liée au numéro de série de la carte.
key:
- CNC12 Free : 3 axes et conversationnel limité à 20 blocs ; Pro et Ultimate ajoutent le 4 axes simultané et le conversationnel illimité.
- Les licences Pro et Ultimate sont liées au numéro de série de la carte Acorn.
- Lisez les schémas de câblage Acorn avant de brancher quoi que ce soit.
- CNC12 Free : programmes de 50 Ko (fraiseuse) ou 5 Ko (tour), G54 seulement, 10 outils.
- Les licences sont propres à une version : Mill, Lathe, Router, Plasma ou Laser.
tips:
- Photographiez votre câblage et sauvegardez la configuration après chaque étape.
- Testez chaque fin de course et l’arrêt d’urgence avant le premier mouvement motorisé.
quiz:
? Une licence Pro peut-elle passer d’une carte Acorn à une autre ?
- Oui, librement
+ Non, elle est liée au numéro de série de la carte
- Seulement en Ultimate
= La licence suit la carte.
? Quel niveau pour du 4 axes simultané ?
- Free
+ Pro ou Ultimate
- Aucun
= Free se limite au 3 axes simultané.
? Limite du conversationnel Intercon en Free ?
+ 20 blocs
- Illimité
- Aucun conversationnel
= Pro et Ultimate sont illimités.
? 320 pas/mm ; on commande 300 mm et l’axe fait 301,2 mm. Nouvelle valeur ?
+ Environ 318,73 pas/mm
- Environ 321,28 pas/mm
- 320 pas/mm
= 320 × 300 ÷ 301,2 ≈ 318,73 : l’axe est allé trop loin, il faut moins de pas.
=== en
intro: The Acorn board is a proven way to retrofit an old machine: the PC is the interface, the board does the motion. Before buying a licence, decide what the machine really needs (3 or 4 axes, 3D programs, rigid tapping), and remember the licence is tied to the board’s serial number.
key:
- CNC12 Free: 3-axis and conversational limited to 20 blocks; Pro and Ultimate add simultaneous 4-axis and unlimited conversational.
- Pro and Ultimate licences are tied to the Acorn board’s serial number.
- Read the Acorn wiring schematics before connecting anything.
- CNC12 Free: 50 KB programs (mill) or 5 KB (lathe), G54 only, 10 tools.
- Licences are version-specific: Mill, Lathe, Router, Plasma or Laser.
tips:
- Photograph your wiring and back up the configuration after each step.
- Test every limit switch and the e-stop before the first powered move.
quiz:
? Can a Pro licence move from one Acorn board to another?
- Yes, freely
+ No, it’s tied to the board serial number
- Only Ultimate
= The licence follows the board.
? Which level for simultaneous 4-axis?
- Free
+ Pro or Ultimate
- None
= Free is limited to 3-axis simultaneous.
? Intercon conversational limit in Free?
+ 20 blocks
- Unlimited
- No conversational
= Pro and Ultimate are unlimited.
? 320 steps/mm; you command 300 mm and the axis moves 301.2 mm. New value?
+ About 318.73 steps/mm
- About 321.28 steps/mm
- 320 steps/mm
= 320 × 300 ÷ 301.2 ≈ 318.73: the axis overshot, so it needs fewer steps.
