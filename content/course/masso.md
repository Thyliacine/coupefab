voice: mechanic
prereq: gcode
=== fr
intro: La Masso est une commande autonome, sans PC : alimentée en 24 V, programmes par clé USB ou Wi-Fi. Pour un routeur ou une table plasma de petit atelier, ça enlève les soucis de Windows et de pilotes. Le reste, c’est l’ordre de mise en service : arrêt d’urgence, axes, limites, référencement.
key:
- Commande autonome, sans ordinateur ; G3 Touch avec écran tactile de 15 po (le modèle VGA est obsolète mais supporté).
- Alimentation 24 V c.c. avec fusible de 1 A ; signaux moteurs pas et direction ; sorties TTL de 5 mA à passer par un relais.
- Niveaux Core, Advanced, Professional : la compensation de rayon demande Advanced, les scripts Lua Professional.
- Limites logicielles à zéro = axe immobile ; l’arrêt d’urgence doit couper les variateurs lui-même.
tips:
- Suivez le guide de démarrage propre à votre type de machine.
- Gardez une clé USB dédiée aux programmes et une autre pour la sauvegarde des réglages.
quiz:
? La Masso a-t-elle besoin d’un PC ?
- Oui
+ Non, elle est autonome
- Seulement pour le plasma
= Les programmes arrivent par clé USB ou par le Wi-Fi intégré.
? Quels signaux envoie-t-elle aux moteurs ?
+ Pas et direction
- Analogique ±10 V seulement
- EtherCAT
= Selon la fiche Masso.
? Comment personnaliser son comportement ?
+ Par scripts Lua
- En modifiant Windows
- Impossible
= Les scripts Lua sont inclus au niveau Professional.
? On commande 500 mm, l’axe fait 497,5 mm avec une distance par tour de 5 mm. Nouvelle valeur ?
+ 4,975 mm
- 5,025 mm
- 5,000 mm
= 5 × 497,5 ÷ 500 = 4,975 mm : l’axe parcourt réellement moins par tour.
? Quel niveau logiciel faut-il pour la compensation de rayon G41/G42 ?
- Core
+ Advanced (ou Professional)
- Aucun, impossible sur Masso
= La compensation de rayon n’est pas dans Core.
=== en
intro: The Masso is a standalone, PC-less control: 24 V powered, programs by USB stick or Wi-Fi. For a small-shop router or plasma table, it removes Windows and driver headaches. The rest is commissioning order: E-stop, axes, limits, homing.
key:
- Standalone control, no computer; G3 Touch with a 15 in touchscreen (the VGA model is obsolete but supported).
- 24 VDC supply with a 1 A fuse; step and direction motor signals; 5 mA TTL outputs go through a relay.
- Core, Advanced, Professional levels: cutter comp needs Advanced, Lua scripting Professional.
- Soft limits at zero = axis won’t move; the E-stop must cut the drives itself.
tips:
- Follow the start-up guide for your machine type.
- Keep one USB stick for programs and another for settings backups.
quiz:
? Does the Masso need a PC?
- Yes
+ No, it’s standalone
- Plasma only
= Programs come in by USB stick or the built-in Wi-Fi.
? What signals does it send to the motors?
+ Step and direction
- ±10 V analogue only
- EtherCAT
= Per the Masso spec.
? How do you customise its behaviour?
+ Lua scripts
- Editing Windows
- You can’t
= Lua scripting is included in the Professional level.
? You command 500 mm, the axis moves 497.5 mm with a 5 mm distance per rev. New value?
+ 4.975 mm
- 5.025 mm
- 5.000 mm
= 5 × 497.5 ÷ 500 = 4.975 mm: the axis really travels less per rev.
? Which software level is needed for G41/G42 cutter compensation?
- Core
+ Advanced (or Professional)
- None, impossible on Masso
= Cutter compensation is not in Core.
