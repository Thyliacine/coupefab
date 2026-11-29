voice: mechanic
prereq: plasma-cutting, cut-charts
=== fr
intro: Sur une commande Hypertherm avec Phoenix, la plupart des jobs passent par le CutPro Wizard : charger la pièce, la disposer sur la tôle, aligner et couper. Le logiciel connaît les chartes de coupe du procédé, à condition de choisir la bonne matière, le bon courant et le bon gaz.
key:
- Charger une pièce : bibliothèque de formes, fichier, hôte ou import DXF.
- Disposer : répétition, alignement (Align Wizard), imbrication manuelle ou automatique.
- Le CutPro Wizard guide pas à pas ; les écrans de procédé tirent les valeurs des chartes.
- Tôle de 3 000 mm de travers de 0,5° : environ 26 mm d’écart au bout ; d’où l’Align Wizard.
- True Hole : acier doux, rapport diamètre ÷ épaisseur de 2:1 à 1:1 (10 à 20 mm dans 10 mm), source XPR ou HPRXD.
tips:
- Utilisez l’Align Wizard sur chaque tôle : elle est rarement d’équerre sur la table.
- Vérifiez le procédé sélectionné avant chaque nouvelle épaisseur.
quiz:
? Quel assistant Hypertherm présente-t-il comme le plus rapide pour couper ?
+ CutPro Wizard
- Align Wizard seulement
- Aucun
= Il guide pas à pas.
? La tôle est posée de travers. Quelle fonction ?
+ Align Wizard
- Changer le DXF
- Couper quand même
= L’alignement compense la position.
? D’où viennent les paramètres de coupe dans Phoenix ?
- D’un forum
+ Des chartes de procédé intégrées
- Du DXF
= Selon la matière, le courant et le gaz choisis.
? Tôle de 3 000 mm posée de travers de 0,5°. Écart du bord au bout de la tôle ?
- Environ 1 mm
+ Environ 26 mm
- Environ 150 mm
= 3 000 × tan 0,5° ≈ 26 mm.
? Tôle d’acier doux de 10 mm. Quel trou est dans la plage nominale de True Hole ?
- 6 mm
+ 15 mm
- 30 mm
= La plage va de 1:1 à 2:1, soit 10 à 20 mm.
=== en
intro: On a Hypertherm control with Phoenix, most jobs go through the CutPro Wizard: load the part, lay it on the sheet, align and cut. The software knows the process cut charts, provided you pick the right material, current and gas.
key:
- Load a part: shape library, file, host download or DXF import.
- Lay out: repeat, align (Align Wizard), manual or automatic nesting.
- CutPro Wizard guides step by step; process screens pull values from the charts.
- A 3,000 mm sheet 0.5° out of square: about 26 mm (1 in) off at the far end; hence the Align Wizard.
- True Hole: mild steel, diameter ÷ thickness ratio from 2:1 to 1:1 (3/8 to 3/4 in in 3/8 in plate), XPR or HPRXD source.
tips:
- Use Align Wizard on every sheet: it’s rarely square on the table.
- Check the selected process before every new thickness.
quiz:
? Which wizard does Hypertherm present as the fastest way to cut?
+ CutPro Wizard
- Align Wizard only
- None
= It guides step by step.
? The sheet is crooked. Which feature?
+ Align Wizard
- Change the DXF
- Cut anyway
= Alignment compensates the position.
? Where do Phoenix cut parameters come from?
- A forum
+ Built-in process charts
- The DXF
= Based on the chosen material, current and gas.
? A 3,000 mm sheet laid 0.5° out of square. Edge offset at the far end?
- About 1 mm
+ About 26 mm (1 in)
- About 150 mm
= 3,000 × tan 0.5° ≈ 26 mm.
? 3/8 in mild steel plate. Which hole is in True Hole’s nominal range?
- 1/4 in
+ 1/2 in
- 1 in
= The range is 1:1 to 2:1, i.e. 3/8 to 3/4 in.
