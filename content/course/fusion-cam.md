voice: machinist
prereq: gcode, post-processors
=== fr
intro: Fusion offre une licence gratuite limitée, pratique pour apprendre. Mais la licence Usage personnel a des limites qui ressemblent à des bogues : liaisons à la vitesse d’avance, un seul outil par fichier, pas de palpage ni de 3+2. Et elle n’est pas faite pour un atelier qui facture.
key:
- Usage personnel : non commercial, revenus sous 1 000 $ US par an.
- Rapides sortis à la vitesse de coupe et pas de changement d’outil automatique en Usage personnel.
- Prenez le post officiel de la bibliothèque Autodesk pour votre commande.
- Kerf de 1,5 mm sur un carré de 100 mm : sans compensation, 98,5 mm ; compensé deux fois, environ 101,5 mm.
tips:
- Faites correspondre l’origine du setup à votre G54 dès le début.
- Simulez avec le porte-outil réel de la bibliothèque, pas un générique.
quiz:
? En Usage personnel, les G0 sortent comment ?
+ À la vitesse d’avance de coupe
- Plus vite que la normale
- Ils sont supprimés
= C’est une limite de licence, pas un bogue.
? Un atelier qui facture des pièces peut-il utiliser l’Usage personnel ?
- Oui
+ Non, c’est réservé au non commercial
- Seulement le week-end
= Autodesk réserve cette licence à l’usage non commercial.
? Où trouver le post de votre machine ?
+ Dans la bibliothèque officielle de posts d’Autodesk
- Dans le DXF
- Nulle part
= La bibliothèque est consultable en ligne et depuis Post Process.
? Carré de 100 mm, kerf 1,5 mm, aucune compensation. Taille de la pièce ?
+ 98,5 mm
- 100 mm
- 101,5 mm
= La saignée enlève 0,75 mm de chaque côté.
? Travail à trois outils en Usage personnel. Combien de fichiers postés ?
- 1
+ 3
- Impossible à usiner
= Un post par outil, sans changement d’outil automatique.
=== en
intro: Fusion offers a limited free licence, handy for learning. But the personal-use licence has limits that look like bugs: linking moves at cutting feed, one tool per file, no probing or 3+2. And it isn’t meant for a shop that bills for work.
key:
- Personal Use: non-commercial, revenue under US$1,000 a year.
- Rapids output at cutting feed and no automatic tool change in Personal Use.
- Use the official post from Autodesk’s library for your control.
- 1.5 mm kerf on a 100 mm square: no compensation gives 98.5 mm; compensated twice, about 101.5 mm.
tips:
- Match the setup origin to your G54 from the start.
- Simulate with the real holder from the library, not a generic one.
quiz:
? In Personal Use, how are G0 moves output?
+ At cutting feed rate
- Faster than normal
- They’re removed
= It’s a licence limit, not a bug.
? Can a shop that bills for parts use Personal Use?
- Yes
+ No, it’s non-commercial only
- Weekends only
= Autodesk reserves it for non-commercial use.
? Where do you find your machine’s post?
+ Autodesk’s official post library
- The DXF
- Nowhere
= The library is online and inside Post Process.
? 100 mm square, 1.5 mm kerf, no compensation. Part size?
+ 98.5 mm
- 100 mm
- 101.5 mm
= The kerf removes 0.75 mm per side.
? Three-tool job under personal use. How many posted files?
- 1
+ 3
- Can’t be machined
= One post per tool, no automatic tool change.
