voice: mechanic
prereq: gcode
=== fr
intro: Beaucoup de tables et de routeurs tournent encore sous Mach3, et ils marchent. La règle : une machine stable sous Mach3, on la garde et on sauvegarde tout. Pour une nouvelle installation, on regarde où en est l’éditeur et on vérifie que le plugin du contrôleur suit la version exacte.
key:
- Mach3 et Mach4 sont classés « Legacy » ; MachPro est le produit recommandé par MachLabs et demande une nouvelle licence.
- Le plugin du contrôleur de mouvement doit être compatible avec la version exacte de Mach.
- Machine stable : garder et sauvegarder ; nouvelle installation : évaluer la migration.
tips:
- Faites une image disque du PC de commande avant toute mise à jour.
- Gardez une copie du profil Mach et du plugin sur une clé USB près de la machine.
quiz:
? Mach3 reçoit-il encore des mises à jour ?
- Oui
+ Non
- Seulement Mach3 Industrial
= Mach3 est classé « Legacy » et n’est plus développé.
? Qu’est-ce qui doit correspondre à la version exacte de Mach ?
+ Le plugin du contrôleur de mouvement
- Le DXF
- La source plasma
= Un plugin incompatible empêche la machine de fonctionner.
? Une machine Mach3 stable avec un PC stable. Conseil ?
+ Garder et sauvegarder
- Tout changer tout de suite
- Mettre à jour Windows
= On ne casse pas ce qui marche.
? Vis de 5 mm de pas, moteur 200 pas/tour, 10 micropas. Combien de pas par mm ?
- 200
+ 400
- 1 000
= 200 × 10 ÷ 5 = 400 pas/mm ; on vérifie ensuite sur un déplacement de 100 mm.
=== en
intro: Lots of tables and routers still run Mach3, and they work. The rule: a machine that’s stable on Mach3 stays that way, with everything backed up. For a new install, look at where the publisher stands and check the controller plugin matches the exact version.
key:
- Mach3 and Mach4 are listed as “Legacy”; MachPro is MachLabs’ recommended product and needs a new licence.
- The motion controller plugin must match the exact Mach version.
- Stable machine: keep it and back up; new install: weigh migration.
tips:
- Image the control PC’s disk before any update.
- Keep a copy of the Mach profile and plugin on a USB stick by the machine.
quiz:
? Does Mach3 still get updates?
- Yes
+ No
- Only Mach3 Industrial
= Mach3 is listed as “Legacy” and no longer developed.
? What must match the exact Mach version?
+ The motion controller plugin
- The DXF
- The plasma supply
= An incompatible plugin stops the machine working.
? A stable Mach3 machine on a stable PC. Advice?
+ Keep it and back up
- Change everything now
- Update Windows
= Don’t break what works.
? 5 mm lead screw, 200 step/rev motor, 10 microsteps. How many steps per mm?
- 200
+ 400
- 1,000
= 200 × 10 ÷ 5 = 400 steps/mm; then check over a 100 mm move.
