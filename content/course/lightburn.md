voice: mechanic
prereq: safety
=== fr
intro: LightBurn est devenu le logiciel par défaut pour les lasers de petits ateliers. La première question est la licence : Core pour les contrôleurs à base de G-code, Pro pour les contrôleurs DSP et galvo. Ensuite, tout se règle par calques de couleur.
key:
- Core : contrôleurs à G-code (grbl, Smoothieware, Marlin…) ; Pro : G-code + DSP (Ruida…) + galvo.
- Un calque de couleur = un mode (ligne, remplissage, image, découpe) et ses paramètres.
- Ajoutez la machine avec le bon contrôleur, la zone de travail et l’origine.
tips:
- Faites une grille de test (vitesse × puissance) pour chaque nouveau matériau.
- Ne laissez jamais un laser couper sans surveillance.
quiz:
? Un laser à contrôleur Ruida. Quelle licence ?
- Core
+ Pro
- Aucune
= Les contrôleurs DSP demandent Pro.
? Dans LightBurn, que représente un calque de couleur ?
+ Un mode et ses paramètres
- Une couleur d’affichage seulement
- Un fichier
= Ligne, remplissage, image ou découpe.
? Comment trouver les bons réglages pour un nouveau matériau ?
+ Une grille de test vitesse × puissance
- Au hasard
- Toujours 100 %
= On choisit sur des essais réels.
? Un carré de 50 mm sort à 49,80 mm. Quel décalage de kerf ?
- −0,20 mm
+ +0,10 mm (vers l’extérieur)
- +0,20 mm
= 0,20 mm perdus sur la largeur, donc 0,10 mm par côté.
=== en
intro: LightBurn has become the default software for small-shop lasers. The first question is the licence: Core for G-code controllers, Pro for DSP and galvo controllers. After that, everything is set by colour layers.
key:
- Core: G-code controllers (grbl, Smoothieware, Marlin…); Pro: G-code + DSP (Ruida…) + galvo.
- One colour layer = one mode (line, fill, image, cut) and its settings.
- Add the machine with the right controller, work area and origin.
tips:
- Run a test grid (speed × power) for every new material.
- Never leave a laser cutting unattended.
quiz:
? A laser with a Ruida controller. Which licence?
- Core
+ Pro
- None
= DSP controllers need Pro.
? In LightBurn, what is a colour layer?
+ A mode and its settings
- Just a display colour
- A file
= Line, fill, image or cut.
? How do you find settings for a new material?
+ A speed × power test grid
- Guess
- Always 100%
= Choose from real tests.
? A 50 mm square comes out at 49.80 mm. What kerf offset?
- −0.20 mm
+ +0.10 mm (outward)
- +0.20 mm
= 0.20 mm lost across, so 0.10 mm per side.
