---
id: printed-fixtures
hub: shop
order: 45
nav: Gabarits imprimés 3D | 3D-printed jigs and fixtures
kicker: Atelier · impression 3D | Shop · 3D printing
level: intermediaire
schema: HowTo
tags: impression 3D, 3D printing, gabarit, jig, montage, fixture, mors doux, soft jaws, PETG, PLA, ASA, TPU, nylon, inserts filetés, heat-set inserts, bague de perçage, drill bushing, Creality, FDM
related: fixturing, efficient-machinist, drilling-reaming, measuring-inspection
reviewed: 2026-11-28
published: 2026-11-28
fr_slug: gabarits-montages-imprimes-3d
en_slug: 3d-printed-jigs-fixtures
fr_title: Gabarits et montages imprimés en 3D : ce qui tient à l’atelier, et comment les concevoir
en_title: 3D-printed jigs and fixtures: what holds up in the shop, and how to design them
fr_desc: Utiliser une imprimante FDM (Creality ou autre) pour des gabarits de perçage, des mors doux de finition, des nids de contrôle et des supports : choix du plastique, conception 3-2-1, inserts et bagues en métal, précision et sécurité.
en_desc: Using an FDM printer (Creality or other) for drill jigs, finishing soft jaws, inspection nests and holders: choosing the plastic, 3-2-1 design, metal inserts and bushings, accuracy and safety.
---
=== fr
Une imprimante 3D de bureau ne remplace pas un montage en acier. Par contre, elle fabrique en une nuit un gabarit qu’on aurait mis une demi-journée à usiner, et pour beaucoup de travaux d’atelier, c’est largement assez solide. Le secret, c’est de savoir où le plastique suffit, et où il faut du métal : une bague de perçage, un insert fileté, une goupille. Ce guide part d’une imprimante FDM ordinaire, comme une Creality, avec un filament courant.

## Ce que le plastique fait bien, et ce qu’il ne fait pas

Avant de dessiner quoi que ce soit, une question : quel effort ce gabarit va-t-il voir, et à quelle température ?

| Bon usage | Pourquoi ça marche |
|---|---|
| Gabarit de perçage à la main ou à la perceuse à colonne | L’effort est surtout axial ; la précision vient de la bague en acier, pas du plastique |
| Nid de contrôle et gabarit « passe / passe pas » visuel | Aucun effort ; la forme épouse la pièce |
| Mors doux de **finition** et pour pièces déjà finies | Serrage modéré, contact large, ne marque pas la pièce |
| Butées, cales de positionnement, guides de soudage pour **pointer** à froid | Positionnement, pas d’effort de coupe |
| Supports d’outils, plateaux, porte-feuilles de réglage | Organisation : moins de recherche, plus de broche qui tourne |

| À éviter | Pourquoi |
|---|---|
| Mors doux pour l’ébauche lourde | Le plastique fléchit et flue sous le serrage ; la pièce peut bouger |
| Tout ce qui est près d’un arc, d’une flamme ou d’une pièce chaude | Les plastiques courants ramollissent bien avant le métal |
| Surfaces de localisation qui frottent à chaque pièce | Elles s’usent : il faut une pièce en métal à cet endroit |
| Gabarits de presse plieuse ou d’emboutissage | Efforts trop élevés |

> [!WARN] Un montage qui lâche dans une fraiseuse transforme la pièce en projectile. Si une erreur de serrage peut libérer la pièce pendant la coupe, le plastique n’a pas sa place à cet endroit, ou alors seulement pour des passes de finition légères, porte fermée.

## Choisir le plastique

Les fiches matières de la base de connaissances Prusa résument bien les comportements ; les températures exactes dépendent de votre bobine et de votre imprimante.

| Matière | Points forts à l’atelier | Points faibles | Quand la choisir |
|---|---|---|---|
| **PLA** | Facile, rigide, précis | Faible tenue à la chaleur, cassant au choc | Gabarits de contrôle, prototypes de montage, supports au bureau |
| **PETG** | Tenace, meilleure tenue en température que le PLA, facile à imprimer | Un peu moins rigide, fils (*stringing*) | Le choix par défaut pour les gabarits d’atelier |
| **ASA / ABS** | Meilleure tenue en température ; l’ASA résiste aux UV | Gauchit (*warping*), demande une enceinte et de la ventilation | Pièces près de machines chaudes, à l’extérieur |
| **Nylon (PA)** | Très tenace, bon à l’usure | Absorbe l’humidité, réservé aux utilisateurs expérimentés | Pièces qui frottent ou qui encaissent des chocs |
| **TPU (souple)** | Ne marque pas, amortit | Pas de rigidité | Patins de mors, protecteurs, bouchons |

> [!TIP] Pour les mors doux et gabarits de perçage, commencez en **PETG**. Si la pièce chauffe ou travaille dans un environnement chaud, passez à l’ASA. Le PLA reste excellent pour tout ce qui ne voit ni chaleur ni choc.

> [!SHOP] La compatibilité avec le liquide de coupe de l’atelier n’est pas garantie pour tous les plastiques. Laissez un coupon dans le bac quelques jours avant de mettre un montage en service.

## Concevoir un gabarit qui positionne vraiment

Un gabarit imprimé obéit aux mêmes règles qu’un montage usiné (voir [[fixturing]]).

1. **Partez des références du dessin** (voir [[reading-drawings-gdt]]) : la pièce s’appuie sur la référence primaire, puis la secondaire, puis la tertiaire.
2. **Contraignez juste ce qu’il faut** : trois appuis pour un plan, deux pour une ligne, un pour un point. Un appui de trop crée du basculement et des pièces qui « rentrent mal » (Formlabs l’explique avec le tabouret à trois pattes).
3. **Dégagez les coins** : une poche ou un rayon de dégagement dans chaque coin intérieur, sinon une bavure ou un copeau empêche la pièce de s’appuyer.
4. **Renforcez avec des nervures et des congés**, pas en remplissant tout. Pour la solidité autour des trous et des surfaces d’appui, augmentez le nombre de **parois** (*perimeters*) plutôt que le remplissage.
5. **Orientez l’impression selon l’effort** : une pièce FDM est plus faible entre les couches. Si un effort tend à séparer les couches, tournez la pièce sur le plateau.
6. **Rendez-le évident** : numéro de pièce et révision en relief, flèche « ce côté vers la butée », poignée. Un gabarit qu’on peut poser à l’envers sera posé à l’envers.

> [!TIP] Ajoutez une face plane et un angle droit quelque part sur le gabarit : ça permet de le contrôler au pied à coulisse et de le poser d’équerre sur la table.

## Mettre du métal là où ça s’use

Le plastique positionne, le métal encaisse.

- **Inserts filetés à chaud** (*heat-set inserts*) : un insert en laiton enfoncé au fer à souder tient beaucoup mieux qu’une vis directement dans le plastique, et se démonte sans s’abîmer. La page des inserts vendus par Prusa recommande un fer réglé à la **température d’impression du filament + 10 à 20 °C**, et un trou dimensionné pour que l’insert entre sans laisser de bourrelet.
- **Bagues de perçage** : une bague en acier trempé emmanchée ou collée dans le gabarit guide le foret ; c’est elle qui fait la précision et qui résiste à l’usure.
- **Goupilles** : pour localiser sur des trous existants, une goupille acier dans un trou alésé est plus précise et plus durable qu’un téton imprimé.
- **Plaques d’appui** : une plaque d’acier ou d’aluminium vissée sur la zone d’appui principale règle la question de l’usure.

> [!EXAMPLE] **Gabarit de perçage pour 4 trous sur un cercle de Ø80 mm, premier trou à 45°.** Coordonnées des trous depuis le centre (voir [[shop-math]]) : X = ±40 × cos 45° ≈ ±28,284 mm, Y = ±28,284 mm. Dessinez les logements des bagues à ces positions, avec un trou ajusté à la bague selon le coupon d’essai, et deux butées pour la référence primaire et secondaire de la pièce. Le plastique ne touche jamais le foret : seule la bague le guide.

## La précision d’une imprimante FDM

Une imprimante FDM ne sort pas les cotes de la CAO au centième. Les trous ressortent en général un peu plus petits, et les dimensions varient avec le matériau, la température et le réglage. Au lieu de deviner, mesurez.

1. Imprimez un **coupon d’essai** avec trois ou quatre trous et un plot de dimensions connues, dans le filament et le profil que vous utiliserez.
2. Mesurez au pied à coulisse ou au tampon (voir [[measuring-inspection]]).
3. Corrigez **dans la CAO** les cotes fonctionnelles (logements de bague, de goupille, d’insert), et gardez la note avec le profil de l’imprimante.
4. Pour un ajustement serré, imprimez sous-cote et **alésez** ou percez à la machine.

> [!EXAMPLE] Si le coupon donne 9,80 mm pour un trou dessiné à 10,00 mm avec votre PETG et votre profil, dessinez le logement de la bague de 10 mm à 10,20 mm, imprimez, puis vérifiez l’ajustement avec la vraie bague avant de lancer d’autres gabarits.

> [!WARN] Ne validez jamais une cote de pièce avec un gabarit imprimé seul. Le gabarit positionne et accélère ; le contrôle de la pièce se fait avec un instrument.

## Mors doux imprimés

Pour tenir une pièce déjà finie, fragile ou de forme bizarre, un mors doux imprimé qui épouse la forme est très pratique.

- Gardez une **grande surface de contact** avec les mors de l’étau : c’est l’étau qui soutient le plastique.
- Serrez **moins fort** qu’en métal, et vérifiez que la pièce ne bouge pas après une première passe.
- Réservez-les aux **passes légères et à la finition** ; l’ébauche se fait en mors acier ou aluminium.
- Desserrez l’étau après l’usinage : sous un serrage continu, le plastique flue (Formlabs recommande de relâcher le serrage après l’opération).

> [!NOTE] Certains fabricants impriment des mors doux renforcés de fibres continues, conçus pour l’usinage. Une imprimante FDM standard avec un filament ordinaire n’a pas cette résistance : traitez vos mors imprimés comme des mors de finition.

## Du dessin à la pièce imprimée

1. Dessinez dans votre CAO habituelle (BricsCAD, Fusion, SolidWorks, Onshape…), en partant du modèle de la pièce : on soustrait la pièce du bloc de gabarit.
2. Exportez en **STL** ou **3MF**.
3. Tranchez dans le logiciel de votre imprimante (pour Creality, Creality Print, téléchargeable sur le site de Creality) avec le profil validé par votre coupon.
4. Imprimez, ébavurez, posez inserts et bagues.
5. Contrôlez : posez une pièce bonne, vérifiez qu’elle s’appuie partout et ne bouge pas.
6. Rangez le fichier source, le STL ou 3MF et le profil dans le dossier de la job, avec la révision gravée sur le gabarit. Voir [[efficient-machinist]] pour la documentation.

## Sécurité

- Ventilez quand vous imprimez de l’ABS ou de l’ASA ; les fiches Prusa recommandent une enceinte pour ces matières.
- Ne laissez pas une imprimante sans surveillance pendant de longues heures sans détecteur de fumée à proximité, et gardez-la loin des chiffons huileux et des solvants.
- Gardez les gabarits plastiques loin de l’arc de soudage et de la table plasma.

## Erreurs fréquentes

- Imprimer en PLA un gabarit qui finit dans une voiture en plein soleil ou près d’une machine chaude.
- Visser directement dans le plastique un gabarit qu’on démonte souvent, au lieu d’un insert.
- Guider le foret dans le plastique, sans bague : le trou s’agrandit à chaque pièce.
- Remplir à 100 % au lieu d’ajouter des parois et des nervures.
- Oublier les dégagements de coin : la pièce ne s’appuie pas sur ses références.
- Supposer que l’imprimante sort la cote exacte.

## Liste de vérification avant de mettre un gabarit en service

- [ ] Matière adaptée à la température et au liquide de coupe
- [ ] Références de la pièce respectées, dégagements de coin présents
- [ ] Bagues, goupilles et inserts en métal aux endroits qui travaillent
- [ ] Cotes fonctionnelles corrigées d’après le coupon d’essai
- [ ] Numéro de pièce, révision et sens de pose gravés
- [ ] Essai avec une pièce bonne : appui complet, aucun mouvement
- [ ] Fichiers et profil d’impression rangés avec la job

## FAQ

### Un gabarit imprimé peut-il tenir une pièce en fraisage ?
Pour de la finition légère, d’une pièce bien appuyée dans l’étau, oui. Pour l’ébauche, non : prenez des mors métalliques et gardez le plastique pour positionner ou protéger.

### Quel remplissage utiliser ?
Il n’y a pas de chiffre magique : la rigidité vient surtout des parois, des nervures et de l’orientation. Commencez avec plus de parois autour des trous et des appuis, et testez.

### Peut-on tarauder directement le plastique ?
Ça marche pour une vis qu’on serre une fois. Pour un gabarit qu’on démonte, mettez un insert fileté.

## À valider en atelier (Michaël)

- Le modèle d’imprimante Creality et le profil de tranchage utilisés à l’atelier.
- Les matières réellement utilisées (PLA, PETG, ASA) et leur tenue au liquide de coupe de l’atelier.
- La correction mesurée sur le coupon d’essai pour les logements de bague et d’insert.
- Des exemples de gabarits déjà faits chez SMF Mécanique, avec photos, si possible.

## Sources

- [Formlabs — Jigs, fixtures, and manufacturing aids](https://formlabs.com/support/Jigs-fixtures-and-manufacturing-aids/), consulté le 28 novembre 2026.
- [Formlabs — How to 3D print in-house jigs, fixtures, and other manufacturing aids](https://formlabs.com/white-papers/how-to-3d-print-in-house-jigs-fixtures-and-other-manufacturing-aids/), consulté le 28 novembre 2026.
- [Prusa Knowledge Base — PETG](https://help.prusa3d.com/article/petg_2059), [PLA](https://help.prusa3d.com/article/pla_2062), [ASA](https://help.prusa3d.com/article/asa_1809), [Polyamide (Nylon)](https://help.prusa3d.com/article/polyamide-nylon_167188), [Matières souples](https://help.prusa3d.com/article/flexible-materials_2057), consulté le 28 novembre 2026.
- [Prusa Research — Heat Set Inserts (installation et dimensions de trou)](https://www.prusa3d.com/product/heat-set-inserts/), consulté le 28 novembre 2026.
- [Creality — Creality Print et logiciels](https://www.creality.com/download), consulté le 28 novembre 2026.
- [CNC Kitchen — Tips & tricks for heat-set inserts](https://www.cnckitchen.com/blog/tips-and-tricks-for-heat-set-inserts) : fer 10 à 20 °C au-dessus de la température d’impression. Consulté le 28 novembre 2026.
- [DigiKey — Tips and tricks: heat-set inserts](https://www.digikey.com/en/maker/projects/tips-and-tricks-heat-set-inserts/20d08299316c4ed6b66c730de4923ced) : plus de périmètres, meilleure tenue. Consulté le 28 novembre 2026.

=== en
A desktop 3D printer doesn’t replace a steel fixture. What it does is make, overnight, a jig that would have taken half a day to machine, and for a lot of shop work that’s plenty strong. The trick is knowing where plastic is enough and where you need metal: a drill bushing, a threaded insert, a dowel pin. This guide assumes an ordinary FDM printer, like a Creality, running common filament.

## What plastic does well, and what it doesn’t

Before drawing anything, ask one question: what load will this jig see, and at what temperature?

| Good use | Why it works |
|---|---|
| Drill jig for hand drilling or the drill press | The load is mostly axial; accuracy comes from the steel bushing, not the plastic |
| Inspection nest and visual go/no-go gauge | No load; the shape matches the part |
| **Finishing** soft jaws and jaws for finished parts | Moderate clamping, large contact, no marks on the part |
| Stops, locating blocks, cold **tack-up** welding guides | Positioning, no cutting load |
| Tool holders, trays, setup-sheet holders | Organisation: less searching, more spindle time |

| Avoid | Why |
|---|---|
| Soft jaws for heavy roughing | Plastic deflects and creeps under clamping; the part can move |
| Anything near an arc, a flame or a hot part | Common plastics soften long before metal does |
| Locating surfaces that rub on every part | They wear: put metal there |
| Press brake or forming tooling | Loads are far too high |

> [!WARN] A fixture that lets go inside a mill turns the part into a projectile. If a clamping failure could free the part during the cut, plastic doesn’t belong there, or only for light finishing passes with the door shut.

## Choosing the plastic

The material pages in the Prusa Knowledge Base summarise behaviour well; exact temperatures depend on your spool and your printer.

| Material | Shop strengths | Weaknesses | When to choose it |
|---|---|---|---|
| **PLA** | Easy, stiff, accurate | Low heat resistance, brittle on impact | Inspection gauges, fixture prototypes, desk holders |
| **PETG** | Tough, better heat resistance than PLA, easy to print | A little less stiff, stringing | The default for shop jigs |
| **ASA / ABS** | Better heat resistance; ASA resists UV | Warps, needs an enclosure and ventilation | Parts near warm machines, outdoors |
| **Nylon (PA)** | Very tough, good wear | Absorbs moisture, for experienced users | Parts that rub or take impacts |
| **TPU (flexible)** | Doesn’t mark, cushions | No stiffness | Jaw pads, protectors, plugs |

> [!TIP] For soft jaws and drill jigs, start in **PETG**. If the part runs warm or sits in a warm spot, go to ASA. PLA is still excellent for anything that sees neither heat nor impact.

> [!SHOP] Compatibility with the shop’s coolant isn’t guaranteed for every plastic. Leave a coupon in the sump for a few days before putting a fixture into service.

## Designing a jig that really locates

A printed jig follows the same rules as a machined fixture (see [[fixturing]]).

1. **Start from the print’s datums** (see [[reading-drawings-gdt]]): the part sits on the primary datum, then the secondary, then the tertiary.
2. **Constrain just enough**: three supports for a plane, two for a line, one for a point. An extra support causes rocking and parts that “don’t sit right” (Formlabs explains it with the three-legged stool).
3. **Relieve the corners**: a pocket or relief radius in every inside corner, or a burr or chip will stop the part from seating.
4. **Stiffen with ribs and fillets**, not by filling everything. For strength around holes and seating faces, add more **walls** (perimeters) rather than more infill.
5. **Orient the print for the load**: an FDM part is weakest between layers. If a load tends to split the layers, rotate the part on the bed.
6. **Make it obvious**: part number and revision embossed, an arrow “this side to the stop”, a handle. A jig that can go on backwards will go on backwards.

> [!TIP] Put a flat face and a right angle somewhere on the jig: you can check it with calipers and set it square on the table.

## Put metal where it wears

Plastic locates, metal takes the beating.

- **Heat-set threaded inserts**: a brass insert pushed in with a soldering iron holds far better than a screw straight into plastic, and comes apart without damage. Prusa’s insert product page recommends setting the iron to the **filament’s print temperature + 10 to 20 °C**, with a hole sized so the insert goes in without leaving a burr.
- **Drill bushings**: a hardened steel bushing pressed or glued into the jig guides the drill; it provides the accuracy and resists wear.
- **Dowel pins**: to locate on existing holes, a steel pin in a reamed hole is more accurate and durable than a printed boss.
- **Wear plates**: a steel or aluminum plate screwed onto the main seating area settles the wear question.

> [!EXAMPLE] **Drill jig for 4 holes on an 80 mm bolt circle, first hole at 45°.** Hole coordinates from centre (see [[shop-math]]): X = ±40 × cos 45° ≈ ±28.284 mm, Y = ±28.284 mm. Draw the bushing bores at those positions, sized to the bushing from the test coupon, plus two stops for the part’s primary and secondary datums. The plastic never touches the drill: only the bushing guides it.

## How accurate is an FDM printer?

An FDM printer doesn’t hold CAD dimensions to a hundredth. Holes usually come out a little small, and sizes vary with material, temperature and settings. Instead of guessing, measure.

1. Print a **test coupon** with three or four holes and a boss of known size, in the filament and profile you’ll use.
2. Measure with calipers or pin gauges (see [[measuring-inspection]]).
3. Correct functional dimensions **in CAD** (bushing, pin and insert bores), and keep the note with the printer profile.
4. For a tight fit, print undersize and **ream** or drill at the machine.

> [!EXAMPLE] If the coupon gives 9.80 mm for a hole drawn at 10.00 mm with your PETG and profile, draw the 10 mm bushing bore at 10.20 mm, print it, then check the fit with the real bushing before running more jigs.

> [!WARN] Never sign off a part dimension with a printed jig alone. The jig locates and speeds things up; the part is checked with an instrument.

## Printed soft jaws

To hold a finished, fragile or oddly shaped part, a printed soft jaw that follows the shape is very handy.

- Keep a **large contact area** with the vise jaws: the vise is what backs up the plastic.
- Clamp **lighter** than in metal, and check the part hasn’t moved after a first pass.
- Keep them for **light passes and finishing**; roughing is done in steel or aluminum jaws.
- Loosen the vise after machining: under constant clamping, plastic creeps (Formlabs recommends relieving clamping force after the operation).

> [!NOTE] Some makers print soft jaws reinforced with continuous fibre, designed for machining. A standard FDM printer with ordinary filament doesn’t have that strength: treat your printed jaws as finishing jaws.

## From drawing to printed part

1. Draw in your usual CAD (BricsCAD, Fusion, SolidWorks, Onshape…), starting from the part model: subtract the part from the jig block.
2. Export as **STL** or **3MF**.
3. Slice in your printer’s software (for Creality, Creality Print, downloadable from Creality’s site) with the profile your coupon validated.
4. Print, deburr, install inserts and bushings.
5. Check: load a good part, make sure it seats everywhere and doesn’t move.
6. File the source, the STL or 3MF and the profile in the job folder, with the revision embossed on the jig. See [[efficient-machinist]] for documentation.

## Safety

- Ventilate when printing ABS or ASA; the Prusa material pages recommend an enclosure for them.
- Don’t leave a printer unattended for long hours without a smoke detector nearby, and keep it away from oily rags and solvents.
- Keep plastic jigs away from the welding arc and the plasma table.

## Common mistakes

- Printing a jig in PLA that ends up in a car in the sun or next to a hot machine.
- Screwing straight into plastic on a jig that comes apart often, instead of using an insert.
- Guiding the drill in plastic with no bushing: the hole grows with every part.
- Printing 100% infill instead of adding walls and ribs.
- Forgetting corner reliefs: the part doesn’t sit on its datums.
- Assuming the printer hits the exact size.

## Checklist before putting a jig into service

- [ ] Material suits the temperature and the coolant
- [ ] Part datums respected, corner reliefs present
- [ ] Metal bushings, pins and inserts where the work happens
- [ ] Functional dimensions corrected from the test coupon
- [ ] Part number, revision and orientation embossed
- [ ] Trial with a good part: full seating, no movement
- [ ] Files and print profile filed with the job

## FAQ

### Can a printed jig hold a part for milling?
For light finishing of a part well backed up in the vise, yes. For roughing, no: use metal jaws and keep plastic for locating or protecting.

### What infill should I use?
There’s no magic number: stiffness comes mostly from walls, ribs and orientation. Start with more walls around holes and seating faces, and test.

### Can I tap the plastic directly?
It works for a screw you tighten once. For a jig that comes apart, use a threaded insert.

## For Michaël to review

- The Creality printer model and slicing profile used in the shop.
- The materials actually used (PLA, PETG, ASA) and how they hold up in the shop’s coolant.
- The correction measured on the test coupon for bushing and insert bores.
- Examples of jigs already made at SMF Mécanique, with photos, if possible.

## Sources

- [Formlabs — Jigs, fixtures, and manufacturing aids](https://formlabs.com/support/Jigs-fixtures-and-manufacturing-aids/), accessed November 28, 2026.
- [Formlabs — How to 3D print in-house jigs, fixtures, and other manufacturing aids](https://formlabs.com/white-papers/how-to-3d-print-in-house-jigs-fixtures-and-other-manufacturing-aids/), accessed November 28, 2026.
- [Prusa Knowledge Base — PETG](https://help.prusa3d.com/article/petg_2059), [PLA](https://help.prusa3d.com/article/pla_2062), [ASA](https://help.prusa3d.com/article/asa_1809), [Polyamide (Nylon)](https://help.prusa3d.com/article/polyamide-nylon_167188), [Flexible materials](https://help.prusa3d.com/article/flexible-materials_2057), accessed November 28, 2026.
- [Prusa Research — Heat Set Inserts (installation and hole sizes)](https://www.prusa3d.com/product/heat-set-inserts/), accessed November 28, 2026.
- [Creality — Creality Print and software](https://www.creality.com/download), accessed November 28, 2026.
- [CNC Kitchen — Tips & tricks for heat-set inserts](https://www.cnckitchen.com/blog/tips-and-tricks-for-heat-set-inserts): iron 10 to 20 °C above print temperature. Accessed November 28, 2026.
- [DigiKey — Tips and tricks: heat-set inserts](https://www.digikey.com/en/maker/projects/tips-and-tricks-heat-set-inserts/20d08299316c4ed6b66c730de4923ced): more perimeters, better hold. Accessed November 28, 2026.
