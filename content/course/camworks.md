voice: machinist
prereq: post-processors, solidworks-drawings-cam
=== fr
intro: CAMWorks reconnaît les entités du modèle et propose les opérations à partir de sa base technologique. C’est rapide, mais ça ne se prend pas les yeux fermés : on vérifie ce que la reconnaissance a trouvé, et surtout ce qu’elle a manqué, avant de générer les parcours.
key:
- AFR reconnaît automatiquement les entités 2,5 axes courantes ; ce qu’elle ne trouve pas s’ajoute à la main.
- La TechDB applique des règles « entité + matière → opérations et outils » : c’est votre savoir-faire enregistré.
- Choisissez d’abord la définition de machine (et son post) et le bon magasin d’outils.
- Règle trou taraudé M8 × 1,25 : pointage, foret 6,8 mm, taraudage à pas × tr/min (625 mm/min à 500 tr/min).
- Un trou sans attribut de filetage reçoit la règle « trou simple » : le taraudage disparaît du programme.
tips:
- Bâtissez la TechDB à partir de jobs réussies, pas des valeurs par défaut.
- Comparez la liste d’entités reconnues au dessin avant de générer les parcours.
quiz:
? Que fait AFR ?
+ Elle reconnaît automatiquement les entités usinables du modèle
- Elle poste le G-code
- Elle mesure la pièce
= Automatic Feature Recognition crée les entités 2,5 axes courantes.
? À quoi sert la TechDB ?
- Stocker les DXF
+ Appliquer des règles d’usinage selon l’entité et la matière
- Gérer les licences
= C’est l’usinage basé sur la connaissance.
? Première étape d’une job CAMWorks ?
+ Choisir la définition de machine et son post
- Simuler
- Exporter le DXF
= La machine détermine le post et le magasin d’outils.
? Taraudage rigide M8 × 1,25 à 500 tr/min. Avance ?
- 500 mm/min
+ 625 mm/min
- 400 mm/min
= Avance = pas × tr/min = 1,25 × 500 = 625 mm/min.
? AFR crée un trou taraudé comme un simple trou de 6,8 mm. Conséquence probable ?
+ La TechDB applique la règle « trou simple » et le taraudage manque
- CAMWorks ajoute le taraudage tout seul
- Le post refuse de sortir le programme
= Sans attribut de filetage, la règle de trou taraudé ne s’applique pas : il faut corriger l’entité.
=== en
intro: CAMWorks recognises features in the model and proposes operations from its technology database. It’s fast, but it isn’t to be trusted blindly: check what recognition found, and above all what it missed, before generating toolpaths.
key:
- AFR automatically recognises common 2.5-axis features; anything it misses is added by hand.
- The TechDB applies “feature + material → operations and tools” rules: it’s your know-how on record.
- Pick the machine definition (and its post) and the right tool crib first.
- Tapped-hole rule M8 × 1.25: spot drill, 6.8 mm drill, tap at pitch × RPM (625 mm/min at 500 RPM).
- A hole with no thread attribute gets the “plain hole” rule: tapping disappears from the program.
tips:
- Build the TechDB from successful jobs, not default values.
- Compare the recognised feature list with the drawing before generating toolpaths.
quiz:
? What does AFR do?
+ It automatically recognises machinable features in the model
- It posts G-code
- It measures the part
= Automatic Feature Recognition creates common 2.5-axis features.
? What is the TechDB for?
- Storing DXFs
+ Applying machining rules by feature and material
- Managing licences
= It’s knowledge-based machining.
? First step of a CAMWorks job?
+ Pick the machine definition and its post
- Simulate
- Export the DXF
= The machine decides the post and tool crib.
? Rigid tapping M8 × 1.25 at 500 RPM. Feed?
- 500 mm/min
+ 625 mm/min
- 400 mm/min
= Feed = pitch × RPM = 1.25 × 500 = 625 mm/min.
? AFR creates a tapped hole as a plain 6.8 mm hole. Likely consequence?
+ The TechDB applies the “plain hole” rule and tapping is missing
- CAMWorks adds tapping on its own
- The post refuses to output the program
= With no thread attribute, the tapped-hole rule doesn’t apply: fix the feature.
