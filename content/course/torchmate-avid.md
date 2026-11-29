voice: mechanic
prereq: sheetcam, thc-hunting
=== fr
intro: Avid et Torchmate font de bonnes tables, mais chacune a sa chaîne logicielle, et une mauvaise version du logiciel de commande peut causer de vrais problèmes. La règle : télécharger le post, les jeux d’outils et le logiciel sur la page du fabricant, pour le modèle exact.
key:
- Avid CNC : tout DXF, SheetCam avec le post et les jeux d’outils Avid, Mach4 pour la commande.
- Torchmate : la chaîne dépend de la génération (Torchmate CAD, SheetCam ou Fusion).
- Torchmate avertit qu’installer la mauvaise version du logiciel de commande peut causer des problèmes.
- Avid : FLAT gère une pente de 5 % (0,6 po sur 12 po) ; sensibilités réglables de 10 à 200 %.
- Anti-plongée sur la tension : seuil en % au-dessus de la tension moyenne (ATV, tampon d’au plus 800 ms).
tips:
- Notez la génération et le numéro de série de la table avant de télécharger quoi que ce soit.
- Avec Avid, réglez le THC par opération dans SheetCam.
quiz:
? Quelle FAO Avid CNC recommande-t-il pour le plasma ?
+ SheetCam avec le post Avid
- Mastercam Swiss
- Aucune
= Avec les jeux d’outils Avid.
? Pourquoi vérifier la génération de la table Torchmate ?
+ La bonne version du logiciel de commande en dépend
- Pour la couleur
- Ce n’est pas utile
= Une mauvaise version peut causer des problèmes.
? Où prendre les posts et logiciels ?
- Sur un forum
+ Sur la page du fabricant, pour le modèle exact
- Chez un concurrent
= La source officielle évite les incompatibilités.
? Tôle qui se soulève de 0,4 po sur 12 po sur une Avid. Quel profil essayer d’abord ?
+ FLAT (pente d’environ 3,3 %, sous les 5 % indiqués par Avid)
- SEVERE
- Aucun, désactiver le THC
= 0,4 ÷ 12 ≈ 3,3 % ; Avid indique que FLAT gère 5 %.
? ATV de 120 V et seuil d’anti-plongée sur la tension à 10 %. Au-dessus de quelle tension le THC se bloque-t-il ?
- 120 V
+ 132 V
- 110 V
= 120 × 1,10 = 132 V.
=== en
intro: Avid and Torchmate make good tables, but each has its own software chain, and the wrong control software version can cause real problems. The rule: download the post, tool sets and software from the maker’s page, for the exact model.
key:
- Avid CNC: any DXF, SheetCam with Avid’s post and tool sets, Mach4 for control.
- Torchmate: the chain depends on the generation (Torchmate CAD, SheetCam or Fusion).
- Torchmate warns that installing the wrong control software version can cause problems.
- Avid: FLAT handles a 5% slope (0.6 in over 12 in); sensitivities adjustable from 10 to 200%.
- Voltage anti-dive: threshold as % above average tip volts (ATV, buffer of at most 800 ms).
tips:
- Note the table’s generation and serial number before downloading anything.
- With Avid, set THC per operation in SheetCam.
quiz:
? Which CAM does Avid CNC recommend for plasma?
+ SheetCam with the Avid post
- Mastercam Swiss
- None
= With Avid’s tool sets.
? Why check the Torchmate table generation?
+ The right control software version depends on it
- Colour
- No reason
= The wrong version can cause problems.
? Where do you get posts and software?
- A forum
+ The maker’s page, for the exact model
- A competitor
= The official source avoids mismatches.
? A sheet lifting 0.4 in over 12 in on an Avid. Which profile first?
+ FLAT (about a 3.3% slope, under the 5% Avid states)
- SEVERE
- None, turn THC off
= 0.4 ÷ 12 ≈ 3.3%; Avid says FLAT handles 5%.
? ATV of 120 V and a 10% voltage anti-dive threshold. Above what voltage does the THC lock?
- 120 V
+ 132 V
- 110 V
= 120 × 1.10 = 132 V.
