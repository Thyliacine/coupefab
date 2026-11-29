voice: machinist
prereq: post-processors, work-offsets
=== fr
intro: Dans Mastercam, la première décision est aussi la plus importante : la définition de machine. Elle choisit le post, et un mauvais choix ici donne du code faux même avec des parcours parfaits. Ensuite, on fait correspondre le brut et l’origine au G54, puis on ébauche en Dynamic avec une avance corrigée pour l’amincissement du copeau.
key:
- La définition de machine détermine le post.
- L’origine du plan de travail doit correspondre au G54 de la machine.
- Les parcours Dynamic Motion 2D sont inclus dans le niveau Mill, pas dans Mill Entry.
- Pas latéral faible : avance par dent corrigée = visée × D ÷ (2√(D·ae − ae²)) ; à 10 % du diamètre, facteur ≈ 1,67.
tips:
- Vérifiez les plans (WCS, Tplane, Cplane) avant chaque nouveau parcours.
- Gardez une bibliothèque d’outils par machine avec les vraies longueurs de sortie.
quiz:
? Le code sort au mauvais format alors que les parcours sont bons. Suspect ?
+ La définition de machine (et donc le post)
- La couleur des parcours
- Le brut
= La définition de machine choisit le post.
? Quel niveau de licence inclut Dynamic Motion 2D ?
- Mill Entry
+ Mill
- Aucun
= Mill Entry couvre les parcours 2D de base.
? À quoi doit correspondre l’origine du plan de travail ?
+ Au G54 de la machine
- Au coin de l’écran
- Au centre de la table
= Sinon le programme tombe à côté de la pièce.
? Fraise de 12 mm, pas latéral 1,2 mm, copeau visé 0,05 mm/dent. Avance par dent à programmer ?
- 0,05 mm
+ Environ 0,083 mm
- 0,5 mm
= Facteur 12 ÷ (2 × 3,6) ≈ 1,67 ; 0,05 × 1,67 ≈ 0,083 mm.
? Pas latéral 1,2 mm, profondeur 24 mm, avance 2 000 mm/min. Débit de copeaux ?
- 5,8 cm³/min
+ 57,6 cm³/min
- 576 cm³/min
= 1,2 × 24 × 2 000 = 57 600 mm³/min.
=== en
intro: In Mastercam, the first decision is also the most important: the machine definition. It picks the post, and a wrong choice here gives wrong code even with perfect toolpaths. Then match stock and origin to G54, and rough with Dynamic toolpaths using a chip-thinning-corrected feed.
key:
- The machine definition decides the post.
- The work plane origin must match the machine’s G54.
- Dynamic Motion 2D toolpaths come with Mill, not Mill Entry.
- Small stepover: corrected feed per tooth = target × D ÷ (2√(D·ae − ae²)); at 10% of diameter, factor ≈ 1.67.
tips:
- Check the planes (WCS, Tplane, Cplane) before each new toolpath.
- Keep a tool library per machine with real stick-outs.
quiz:
? Code comes out in the wrong format but toolpaths are fine. Suspect?
+ The machine definition (and so the post)
- Toolpath colour
- Stock
= The machine definition selects the post.
? Which licence level includes Dynamic Motion 2D?
- Mill Entry
+ Mill
- None
= Mill Entry covers basic 2D toolpaths.
? What must the work plane origin match?
+ The machine’s G54
- The screen corner
- Table centre
= Otherwise the program lands beside the part.
? 12 mm end mill, 1.2 mm stepover, target chip 0.05 mm/tooth. Feed per tooth to program?
- 0.05 mm
+ About 0.083 mm
- 0.5 mm
= Factor 12 ÷ (2 × 3.6) ≈ 1.67; 0.05 × 1.67 ≈ 0.083 mm.
? 1.2 mm stepover, 24 mm depth, 2,000 mm/min feed. Removal rate?
- 5.8 cm³/min
+ 57.6 cm³/min
- 576 cm³/min
= 1.2 × 24 × 2,000 = 57,600 mm³/min.
