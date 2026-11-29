voice: machinist
prereq: gcode, work-offsets
=== fr
intro: FreeCAD CAM est gratuit et étonnamment capable pour du fraisage 2,5 axes. Il demande un peu plus de rigueur qu’une FAO commerciale : la tâche, le brut, l’origine et le post se règlent à la main. Une fois le modèle de tâche prêt, chaque pièce va plus vite.
key:
- Créez une tâche (Job) : modèle, brut et post-processeur.
- L’origine de la tâche doit correspondre au zéro de la machine.
- Contrôleurs d’outil = outil + vitesses + avances ; opérations Surfaçage, Poche, Adaptive, Profil, Perçage.
tips:
- Enregistrez un modèle de tâche avec vos outils et votre post.
- Simulez et relisez le G-code avant le premier essai.
quiz:
? Que contient un contrôleur d’outil ?
+ L’outil, ses vitesses et ses avances
- Seulement le diamètre
- Le post
= C’est l’outil prêt à l’emploi.
? Quelle opération évide en limitant l’engagement de l’outil ?
- Profil
+ Adaptive
- Surfaçage
= Adaptive fait varier l’engagement pour ne jamais dépasser un enlèvement maximal.
? À quoi doit correspondre l’origine de la tâche ?
+ Au zéro réglé sur la machine
- Au centre de l’écran
- À rien
= Sinon le programme tombe à côté.
? À quoi sert l’habillage Attaches (Tag) ?
- À graver un numéro de pièce
+ À laisser des ponts qui retiennent la pièce au dernier tour
- À arrondir les coins intérieurs
= Sans attaches ni bridage, la pièce peut être projetée.
=== en
intro: FreeCAD CAM is free and surprisingly capable for 2.5-axis milling. It needs more rigour than commercial CAM: job, stock, origin and post are set by hand. Once your job template is ready, every part goes faster.
key:
- Create a Job: model, stock and post-processor.
- The job origin must match the machine zero.
- Tool controllers = tool + speeds + feeds; operations Face, Pocket, Adaptive, Profile, Drilling.
tips:
- Save a job template with your tools and post.
- Simulate and read the G-code before the first test.
quiz:
? What does a tool controller hold?
+ The tool, its speeds and feeds
- Only the diameter
- The post
= It’s the tool ready to use.
? Which operation clears while limiting tool engagement?
- Profile
+ Adaptive
- Face
= Adaptive varies engagement so removal never exceeds a maximum.
? What must the job origin match?
+ The zero set on the machine
- Screen centre
- Nothing
= Otherwise the program lands off the part.
? What is the Tag dressup for?
- Engraving a part number
+ Leaving bridges that hold the part on the last pass
- Rounding inside corners
= Without tags or clamping, the part can be thrown.
