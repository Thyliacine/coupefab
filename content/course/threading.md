voice: machinist
prereq: drilling-reaming, canned-cycles
=== fr
intro: Un taraud cassé au fond d’une pièce presque finie, c’est le pire moment de la semaine. On l’évite en fraisant les filets quand la pièce coûte cher ou que la matière est difficile, en perçant au bon diamètre et assez profond, et en calculant l’avance de taraudage rigide plutôt que de l’estimer.
key:
- Taraudage rigide : avance = pas × tr/min (métrique) ou tr/min ÷ filets par pouce (impérial).
- La fraise à fileter se retire toujours ; un taraud cassé, souvent pas.
- La fraise à fileter fait des filets complets près du fond et s’ajuste par la compensation de rayon.
- Perçage pour taraud à couper ≈ nominal − pas ; pour taraud à refouler, plus grand, selon la fiche.
- Filetage à la fraise intérieur : avance au centre = avance à la périphérie × (D − d) ÷ D.
tips:
- Gardez une jauge entre / n’entre pas pour chaque filet courant ; elle tranche plus vite qu’un débat.
- En taraudage, vérifiez l’unité d’avance (G94 ou G95) attendue par le cycle de votre commande.
quiz:
? M8 × 1,25 à 500 tr/min en taraudage rigide. Quelle avance ?
- 400 mm/min
+ 625 mm/min
- 1 250 mm/min
= 1,25 × 500 = 625 mm/min.
? 1/4-20 à 600 tr/min. Quelle avance ?
+ 30 po/min
- 20 po/min
- 12 po/min
= 600 ÷ 20 = 30 po/min.
? Quel avantage du filetage à la fraise dans une pièce coûteuse ?
- Plus rapide qu’un taraud
+ L’outil se retire toujours de la pièce s’il casse
- Il n’a pas besoin d’interpolation
= C’est plus lent, mais on ne risque pas un taraud cassé dans la pièce.
? M12 × 1,75 intérieur, fraise Ø 9,5, 300 mm/min voulus à la périphérie. Avance au centre ?
- 300 mm/min
+ 62,5 mm/min
- 237,5 mm/min
= 300 × (12 − 9,5) ÷ 12 = 62,5 mm/min.
=== en
intro: A tap broken at the bottom of a nearly finished part is the worst moment of the week. You avoid it by thread milling when the part is expensive or the material difficult, drilling the right size and deep enough, and calculating the rigid-tapping feed rather than guessing it.
key:
- Rigid tapping: feed = pitch × rpm (metric) or rpm ÷ threads per inch (imperial).
- A thread mill always comes out; a broken tap often doesn’t.
- A thread mill makes full threads near the bottom and adjusts through cutter compensation.
- Drill for a cutting tap ≈ nominal − pitch; for a forming tap, larger, per the data sheet.
- Internal thread milling: centre feed = periphery feed × (D − d) ÷ D.
tips:
- Keep a go/no-go gauge for every common thread; it settles things faster than a debate.
- When tapping, check which feed mode (G94 or G95) your control’s cycle expects.
quiz:
? M8 × 1.25 at 500 rpm, rigid tapping. Feed?
- 400 mm/min
+ 625 mm/min
- 1,250 mm/min
= 1.25 × 500 = 625 mm/min.
? 1/4-20 at 600 rpm. Feed?
+ 30 ipm
- 20 ipm
- 12 ipm
= 600 ÷ 20 = 30 ipm.
? What’s the advantage of thread milling in an expensive part?
- Faster than a tap
+ The tool always comes out of the part if it breaks
- It needs no interpolation
= It’s slower, but there’s no risk of a broken tap stuck in the part.
? Internal M12 × 1.75, 9.5 mm cutter, 300 mm/min wanted at the periphery. Centre feed?
- 300 mm/min
+ 62.5 mm/min
- 237.5 mm/min
= 300 × (12 − 9.5) ÷ 12 = 62.5 mm/min.
