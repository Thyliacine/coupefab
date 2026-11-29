voice: machinist
prereq: gcode, work-offsets
=== fr
intro: Sur une Sinumerik, il faut d’abord désapprendre quelques habitudes Fanuc. Les origines ne se numérotent pas pareil, G58 et G59 ne sont pas des origines sur une 840D sl (sur une 828D, ils appellent les 5e et 6e), et le mode natif Siemens a ses frames et ses cycles comme CYCLE800. Le dialecte ISO existe, mais c’est une option : vérifiez qu’elle est installée avant de choisir un post ISO.
key:
- Mode Siemens natif par défaut ou G290 ; dialecte ISO (option) avec G291.
- G54–G57 : 1re à 4e origine ; G505–G599 : 5e à 99e ; G500 désactive l’origine réglable.
- CYCLE800 sert aux plans inclinés en mode Siemens.
- TRANS remplace les frames programmables ; ATRANS s’ajoute : TRANS X10 puis ATRANS X5 donne X15.
tips:
- Demandez au fournisseur si l’option ISO est installée avant d’acheter un post.
- Gardez un aide-mémoire des correspondances Fanuc → Siemens près de la machine.
quiz:
? Comment passer au dialecte ISO ?
- G290
+ G291
- G500
= G291 active le dialecte ISO s’il est installé.
? Où se trouve la 5e origine réglable en mode Siemens ?
- G59
+ G505
- G154
= G505 à G599 pour la 5e à la 99e.
? Que fait G500 ?
+ Désactive l’origine réglable
- Active le mode ISO
- Lance un cycle
= On revient au repère de base.
? TRANS X10 Y10 Z10 puis ATRANS X5 Y5. Décalage total ?
- X5 Y5 Z0
+ X15 Y15 Z10
- X10 Y10 Z10
= ATRANS s’ajoute au frame actif.
? Après AROT RPL=30, où se trouve le point programmé X50 Y0 dans le repère de base ?
+ X43,30 Y25,00
- X50 Y30
- X25,00 Y43,30
= X = 50 × cos 30°, Y = 50 × sin 30°.
=== en
intro: On a Sinumerik, you first unlearn a few Fanuc habits. Work offsets aren’t numbered the same way, G58 and G59 aren’t offsets on an 840D sl (on an 828D they call the 5th and 6th), and native Siemens mode has its own frames and cycles like CYCLE800. The ISO dialect exists, but it’s an option: check it’s installed before choosing an ISO post.
key:
- Native Siemens mode by default or G290; ISO dialect (option) with G291.
- G54–G57: 1st to 4th offset; G505–G599: 5th to 99th; G500 deactivates the settable offset.
- CYCLE800 handles tilted planes in Siemens mode.
- TRANS replaces programmable frames; ATRANS adds: TRANS X10 then ATRANS X5 gives X15.
tips:
- Ask the supplier whether the ISO option is installed before buying a post.
- Keep a Fanuc → Siemens cheat sheet by the machine.
quiz:
? How do you switch to ISO dialect?
- G290
+ G291
- G500
= G291 enables ISO dialect if installed.
? Where is the 5th settable offset in Siemens mode?
- G59
+ G505
- G154
= G505 to G599 for the 5th to 99th.
? What does G500 do?
+ Deactivates the settable offset
- Enables ISO mode
- Runs a cycle
= You go back to the base frame.
? TRANS X10 Y10 Z10 then ATRANS X5 Y5. Total offset?
- X5 Y5 Z0
+ X15 Y15 Z10
- X10 Y10 Z10
= ATRANS adds to the active frame.
? After AROT RPL=30, where is the programmed point X50 Y0 in the base frame?
+ X43.30 Y25.00
- X50 Y30
- X25.00 Y43.30
= X = 50 × cos 30°, Y = 50 × sin 30°.
