voice: machinist
prereq: cnc-mill, post-processors
=== fr
intro: La plupart des pièces dites « 5 axes » se font en 3+2 : on incline, on bloque, on usine comme en 3 axes avec des outils courts. Le continu, c’est pour les aubes, les moules et les surfaces sculptées, et là, le post, la simulation machine et la calibration des centres de rotation ne sont pas négociables.
key:
- 3+2 : les axes rotatifs s’orientent puis se bloquent ; continu : les cinq axes bougent ensemble.
- RTCP/TCPC (Fanuc G43.4) compense les pivots ; les plans inclinés (G68.2, CYCLE800, PLANE) définissent un repère incliné.
- Il faut une FAO avec la machine définie, un post certifié pour la cinématique et une simulation machine complète.
- Sans RTCP, une rotation de 1° avec 300 mm entre pivot et pointe déplace la pointe d’environ 5,2 mm.
- Haas : G268 (plan incliné) et G234 (TCPC) ; Siemens : CYCLE800 et TRAORI ; Heidenhain : PLANE et M128/TCPM.
tips:
- Commencez en 3+2 : plus rigide, plus simple à programmer et souvent suffisant.
- Vérifiez les courses des axes rotatifs dans la simulation : une pièce faisable sur le modèle peut être hors course sur la vraie machine.
quiz:
? Des faces et trous inclinés sur plusieurs côtés d’un bloc. Quelle stratégie en premier ?
+ 3+2 positionnel
- 5 axes continu
- Plusieurs prises en 3 axes obligatoires
= Le 3+2 couvre ces pièces avec rigidité et outils courts.
? À quoi sert le RTCP ?
- Accélérer les rapides
+ Garder la pointe d’outil sur la trajectoire en compensant les pivots
- Mesurer la pièce
= La commande compense les centres de rotation et la longueur d’outil.
? Quelle cinématique pour de grandes pièces lourdes ?
- Table-table
+ Tête-tête
- Ça ne change rien
= La pièce reste fixe ; c’est l’outil qui bascule et tourne.
? Tête-tête, 300 mm entre pivot et pointe d’outil, rotation de 1° sans RTCP. Déplacement de la pointe ?
- 0,3 mm
+ Environ 5,2 mm
- 30 mm
= 300 × 0,01745 rad ≈ 5,2 mm.
? Sortie d’outil ramenée de 100 à 50 mm grâce au 3+2. Flèche divisée par…
- 2
- 4
+ 8
= La flèche varie avec le cube de la sortie : 2³ = 8.
=== en
intro: Most so-called 5-axis parts are done in 3+2: tilt, lock, then machine like 3-axis with short tools. Continuous is for blades, molds and sculptured surfaces, and there the post, machine simulation and rotation-centre calibration are not negotiable.
key:
- 3+2: rotary axes orient then lock; continuous: all five axes move together.
- RTCP/TCPC (Fanuc G43.4) compensates pivots; tilted planes (G68.2, CYCLE800, PLANE) define an inclined frame.
- You need CAM with the machine defined, a post certified for the kinematics and full machine simulation.
- Without RTCP, a 1° rotation with 300 mm between pivot and tip moves the tip about 5.2 mm.
- Haas: G268 (tilted plane) and G234 (TCPC); Siemens: CYCLE800 and TRAORI; Heidenhain: PLANE and M128/TCPM.
tips:
- Start with 3+2: stiffer, simpler to program and often enough.
- Check rotary travel limits in simulation: a part that works on the model can be out of travel on the real machine.
quiz:
? Angled faces and holes on several sides of a block. Which strategy first?
+ 3+2 positional
- Continuous 5-axis
- Multiple 3-axis setups required
= 3+2 handles these parts with rigidity and short tools.
? What does RTCP do?
- Speeds up rapids
+ Keeps the tool tip on path by compensating pivots
- Measures the part
= The control compensates rotation centres and tool length.
? Which kinematics for large heavy parts?
- Table-table
+ Head-head
- Makes no difference
= The part stays put; the tool tilts and rotates.
? Head-head, 300 mm from pivot to tool tip, 1° rotation without RTCP. Tip movement?
- 0.3 mm
+ About 5.2 mm
- 30 mm
= 300 × 0.01745 rad ≈ 5.2 mm.
? Tool stick-out cut from 100 to 50 mm thanks to 3+2. Deflection divided by…
- 2
- 4
+ 8
= Deflection varies with the cube of stick-out: 2³ = 8.
