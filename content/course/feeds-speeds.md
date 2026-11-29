voice: machinist
prereq: gcode, materials-grades
=== fr
intro: Les avances et vitesses, c’est la première chose qu’on regarde quand un outil casse, et la dernière qu’on calcule quand tout va bien. Le calcul se fait à chaque nouvel outil, même pressé : deux minutes de calculatrice coûtent moins cher qu’une fraise carbure.
learn:
- Distinguer Vc (chaleur, usure) et fz (charge, casse), et savoir lequel corriger
- Calculer le S et le F en métrique et en impérial, pour le fraisage et le tournage
- Corriger l’avance pour l’amincissement des copeaux en parcours adaptatif
- Lire les copeaux et le son de la coupe pour ajuster sans deviner
key:
- Le régime vient de la **vitesse de coupe** et du diamètre ; l’avance vient du régime, du nombre de dents et de la **charge de copeau**.
- Si la broche plafonne, on garde le fz et on accepte une Vc plus basse.
- En dessous de 50 % d’engagement radial, le copeau s’amincit : on **monte** le fz pour compenser.
- Sur une machine légère, on réduit l’engagement avant de réduire l’avance.
tips:
- Gardez une fiche par outil avec la machine, le montage et les valeurs qui ont marché. La prochaine job identique part en dix minutes.
- Au premier passage d’un nouveau programme, la correction d’avance à 50 % et la main près du feed hold. On monte quand on a entendu la coupe.
quiz:
? Votre fraise chauffe et s’use vite, mais les copeaux sont fins comme de la poussière. Quel réglage regardez-vous d’abord ?
- Baisser le régime de broche
+ Augmenter la charge de copeau (fz)
- Baisser l’avance de table
= Un copeau trop mince frotte au lieu de couper. Baisser l’avance empire le problème ; il faut un copeau plus épais.
? Une fraise de ½ po doit tourner à 800 SFM. Quel régime environ ?
- 1 600 tr/min
- 3 056 tr/min
+ 6 112 tr/min
= 3,82 × 800 ÷ 0,5 ≈ 6 112 tr/min.
? Votre broche plafonne en dessous du régime calculé. Que faites-vous avec l’avance ?
- On garde l’avance de table calculée
+ On recalcule l’avance avec le régime réel et le même fz
- On double le fz pour compenser
= vf = n × z × fz : si n baisse, vf baisse dans la même proportion pour garder la même charge par dent.
=== en
intro: Feeds and speeds are the first thing we look at when a tool breaks, and the last thing we calculate when everything is fine. Do the maths for every new tool, even in a hurry: two minutes on a calculator costs less than a carbide end mill.
learn:
- Tell Vc (heat, wear) from fz (load, breakage), and know which one to fix
- Work out S and F in metric and imperial, for milling and turning
- Correct the feed for chip thinning in adaptive toolpaths
- Read the chips and the sound of the cut to adjust without guessing
key:
- Rpm comes from **cutting speed** and diameter; feed comes from rpm, flutes and **chip load**.
- If the spindle tops out, keep the fz and accept a lower Vc.
- Below 50% radial engagement the chip thins out: **raise** fz to compensate.
- On a light machine, cut engagement before you cut feed.
tips:
- Keep a note per tool with the machine, the setup and the values that worked. The next identical job is running in ten minutes.
- On the first run of a new program: feed override at 50% and a hand near feed hold. Turn it up once you’ve heard the cut.
quiz:
? Your end mill runs hot and wears fast, but the chips are fine as dust. What do you look at first?
- Lower the spindle speed
+ Raise the chip load (fz)
- Lower the table feed
= A chip that is too thin rubs instead of cutting. Lowering feed makes it worse; you need a thicker chip.
? A ½ in end mill should run at 800 SFM. Roughly what rpm?
- 1,600 rpm
- 3,056 rpm
+ 6,112 rpm
= 3.82 × 800 ÷ 0.5 ≈ 6,112 rpm.
? Your spindle tops out below the calculated rpm. What happens to the feed?
- Keep the calculated table feed
+ Recalculate feed with the real rpm and the same fz
- Double the fz to compensate
= vf = n × z × fz: if n drops, vf drops in proportion to keep the same load per tooth.
