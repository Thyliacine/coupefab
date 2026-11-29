voice: mechanic
prereq: gcode
=== fr
intro: Le contrôleur PlanetCNC est compact et capable : jusqu’à 9 axes, en USB ou Ethernet. Deux choses à savoir avant d’acheter : le logiciel TNG ne fonctionne qu’avec ses propres contrôleurs, et sans licence la machine est limitée à 25 mouvements.
key:
- Contrôleur Mk3/9 : USB ou Ethernet, jusqu’à 9 axes en pas et direction.
- PlanetCNC TNG ne fonctionne qu’avec les contrôleurs PlanetCNC.
- Licence obligatoire : sans elle, limité à 25 mouvements.
- Pas/mm = pas par tour × micro-pas ÷ avance par tour ; vitesse max ≈ 110 kHz ÷ pas/mm.
tips:
- Prévoyez le coût de la licence dans le budget du contrôleur.
- Testez chaque entrée de fin de course dans TNG avant le premier homing.
quiz:
? TNG fonctionne-t-il avec un autre contrôleur ?
- Oui
+ Non, seulement avec les contrôleurs PlanetCNC
- Seulement grbl
= Le logiciel est lié au matériel.
? Que se passe-t-il sans licence ?
+ La machine est limitée à 25 mouvements
- Rien
- Elle ne s’allume pas
= La licence est nécessaire pour usiner de vraies pièces.
? Combien d’axes au maximum sur le Mk3/9 ?
- 4
- 6
+ 9
= Jusqu’à 9 axes.
? Vis au pas de 5 mm, 2 000 pas par tour. Vitesse maximale permise par 110 kHz ?
- 2 200 mm/min
+ 16 500 mm/min
- 110 000 mm/min
= 400 pas/mm ; 110 000 ÷ 400 = 275 mm/s = 16 500 mm/min.
=== en
intro: The PlanetCNC controller is compact and capable: up to 9 axes, over USB or Ethernet. Two things to know before buying: TNG software only works with its own controllers, and without a licence the machine is limited to 25 moves.
key:
- Mk3/9 controller: USB or Ethernet, up to 9 axes with step and direction.
- PlanetCNC TNG only works with PlanetCNC controllers.
- Licence required: without it, limited to 25 moves.
- Steps/mm = steps per rev × microsteps ÷ travel per rev; top speed ≈ 110 kHz ÷ steps/mm.
tips:
- Budget the licence along with the controller.
- Test every limit input in TNG before the first homing.
quiz:
? Does TNG work with another controller?
- Yes
+ No, only PlanetCNC controllers
- grbl only
= The software is tied to the hardware.
? What happens without a licence?
+ The machine is limited to 25 moves
- Nothing
- It won’t power on
= A licence is needed to cut real parts.
? Maximum axes on the Mk3/9?
- 4
- 6
+ 9
= Up to 9 axes.
? 5 mm pitch screw, 2,000 steps per rev. Top speed allowed by 110 kHz?
- 2,200 mm/min
+ 16,500 mm/min
- 110,000 mm/min
= 400 steps/mm; 110,000 ÷ 400 = 275 mm/s = 16,500 mm/min.
