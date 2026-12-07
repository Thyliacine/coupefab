---
id: cutting-tools
hub: fundamentals
order: 5
nav: Outils de coupe et plaquettes ISO | Cutting tools and ISO inserts
kicker: Fondamentaux · outillage | Fundamentals · tooling
level: intermediaire
schema: HowTo
tags: plaquettes, ISO 1832, CNMG, carbure, HSS, revêtement, fraise, porte-outil, faux-rond, groupes ISO P M K N S H, inserts
related: feeds-speeds, tool-life, cnc-lathe, cnc-mill
reviewed: 2026-12-07
status: brouillon
published: 2026-11-28
fr_slug: outils-coupe-plaquettes-iso
en_slug: cutting-tools-iso-inserts
fr_title: Outils de coupe : matériaux d’outil, groupes ISO, lire un code de plaquette et choisir une fraise
en_title: Cutting tools: tool materials, ISO groups, reading an insert code and choosing an end mill
fr_desc: HSS, carbure, cermet, céramique, CBN et PCD ; les groupes de matières ISO P, M, K, N, S, H ; décoder CNMG 120408 ; nombre de dents, revêtements et porte-outils pour limiter le faux-rond.
en_desc: HSS, carbide, cermet, ceramic, CBN and PCD; ISO material groups P, M, K, N, S, H; decoding CNMG 120408; flute count, coatings and holders that keep runout down.
---
=== fr
Avant de commander un outil, trois questions suffisent : **quelle matière** on coupe, **quelle opération** on fait (ébauche, finition, rainure, profil), et **quelle rigidité** on a (machine, montage, porte-à-faux). Le catalogue fait le reste, à condition de savoir le lire. Ce guide vous apprend à lire un catalogue d’outils comme un machiniste.

## Les matériaux d’outil

| Matériau | Points forts | Limites | Usage typique |
|---|---|---|---|
| Acier rapide (HSS, HSS-Co) | Tenace, pas cher, s’affûte | Vitesse de coupe basse, chauffe vite | Forets, tarauds, petites séries, machines conventionnelles |
| Carbure monobloc et plaquettes carbure | Dur, résiste à la chaleur, vitesses élevées | Plus fragile aux chocs, demande de la rigidité | La majorité de l’usinage CNC |
| Cermet | Bon fini, tient l’arête | Moins tenace que le carbure | Finition des aciers |
| Céramique | Très haute vitesse, chaleur | Fragile, exige une machine rigide | Fonte, superalliages selon le grade |
| CBN | Très dur | Coûteux | Aciers trempés (groupe H), fonte |
| PCD (diamant) | Arête vive, durée de vie énorme | Ne coupe pas les aciers (réaction avec le fer) | Aluminium au silicium, cuivre, composites |

> [!KEY] Le carbure ne remplace pas « mieux » le HSS partout : il le remplace là où la machine est rigide et où l’on peut monter la vitesse de coupe. Sur une vieille fraiseuse qui vibre, un HSS bien affûté donne souvent un meilleur résultat.

## Les groupes de matières ISO

Les fabricants classent les matières en six groupes, selon la norme ISO, avec un code de couleur sur les boîtes et les fiches. C’est la première chose à repérer dans un catalogue.

| Groupe | Couleur | Matières | Ce qui use l’outil |
|---|---|---|---|
| P | Bleu | Aciers, aciers moulés, inox ferritiques et martensitiques | Usure en cratère, chaleur |
| M | Jaune | Inox austénitiques et duplex | Chaleur, entaille, arête rapportée |
| K | Rouge | Fontes | Abrasion (copeaux courts) |
| N | Vert | Aluminium, cuivre, laiton, non-ferreux | Arête rapportée ; silicium abrasif |
| S | Orange (brun dans la norme ISO 513) | Superalliages (nickel, cobalt) et titane | Chaleur, écrouissage, entaille |
| H | Gris | Aciers trempés (environ 45 à 65 HRC), fontes trempées | Abrasion, chaleur |

Les matières sont détaillées dans [[materials-grades]], [[stainless-steel]] et [[inconel]].

## Lire un code de plaquette de tournage (ISO 1832)

Prenons **CNMG 120408**, la plaquette la plus courante en tournage général :

| Position | Code | Signification |
|---|---|---|
| 1 | C | Forme : losange 80° |
| 2 | N | Angle de dépouille 0° : plaquette **négative**, double face |
| 3 | M | Classe de tolérance (plaquette frittée, la plus courante) |
| 4 | G | Trou de fixation et brise-copeaux des deux côtés |
| 5 | 12 | Longueur d’arête : environ 12 mm (cercle inscrit 12,7 mm) |
| 6 | 04 | Épaisseur : 4,76 mm |
| 7 | 08 | Rayon de bec : 0,8 mm |

En impérial, la même plaquette s’écrit **CNMG 432** : 4 = cercle inscrit de 4/8 po, 3 = épaisseur de 3/16 po, 2 = rayon de 2/64 po. Après le code ISO, chaque fabricant ajoute sa géométrie de brise-copeaux et son grade (par exemple « -PM 4325 »). C’est là qu’on choisit selon le groupe ISO et l’opération.

> [!TIP] Une plaquette négative (N) a deux fois plus d’arêtes et une arête plus solide : c’est le choix par défaut en ébauche et en tournage extérieur. Une plaquette positive (C, P…) coupe avec moins d’effort : meilleure pour les pièces minces, les petits tours et l’alésage.

Le rayon de bec influence aussi le fini : voir [[surface-finish]] et [[lathe-finish-chatter]].

## Choisir une fraise en bout

| Critère | Règle de départ | Pourquoi |
|---|---|---|
| Nombre de dents | 2 ou 3 pour l’aluminium, 4 et plus pour l’acier et l’inox | Plus de dents = moins de place pour les copeaux, mais plus d’avance |
| Hélice | Hélice élevée pour l’aluminium ; hélice variable contre les vibrations | Évacuation et stabilité |
| Rayon de coin | Un petit rayon plutôt qu’un coin vif quand le dessin le permet | Un coin vif s’écaille en premier |
| Longueur de coupe | La plus courte possible | La flèche augmente très vite avec le porte-à-faux |
| Revêtement | Selon la fiche : revêtements à base d’aluminium (AlTiN, TiAlN) pour les aciers ; non revêtu poli, ZrN ou DLC pour l’aluminium | L’aluminium colle sur certains revêtements |

> [!WARN] La flèche d’un outil en porte-à-faux augmente avec le **cube** de la longueur sortie. Doubler la sortie, c’est environ huit fois plus de flèche à effort égal. Sortez l’outil juste assez pour passer.

## Porte-outils et faux-rond

Le meilleur outil du monde travaille mal dans un mauvais porte-outil.

| Porte-outil | Faux-rond et prise | Usage |
|---|---|---|
| Pince ER | Bon si pince et écrou sont propres et bien serrés | Polyvalent, forets, petites fraises |
| Porte-fraise à vis latérale (Weldon) | Prise très solide, faux-rond moins bon | Ébauche lourde |
| Frettage (shrink-fit) | Faux-rond faible, très rigide | Finition, grande vitesse, moules |
| Hydraulique | Faux-rond faible, amortit | Finition, alésoirs |

> [!TIP] Nettoyez le cône de la broche, le cône du porte-outil et la pince à chaque montage. Un seul copeau sous la pince, et une dent fait tout le travail.

## Erreurs fréquentes

- Choisir le grade de plaquette sans regarder le groupe ISO de la matière.
- Une fraise trop longue « au cas où » : vibrations et flèche.
- Une fraise 4 dents en pleine rainure dans l’aluminium : copeaux bourrés.
- Remettre une plaquette dans un logement sale ou abîmé.
- Mélanger plaquettes positives et porte-outils négatifs (ils ne sont pas compatibles).

## Liste de vérification

- [ ] Groupe ISO de la matière identifié avant le grade de plaquette
- [ ] Code de plaquette lu au complet (forme, dépouille, tolérance, rayon de bec), pas seulement la forme
- [ ] Fraise : 2 ou 3 dents dans l’aluminium, 4 et plus dans l’acier et l’inox ; hélice qui va avec
- [ ] Longueur sortie la plus courte qui passe encore (la flèche suit le cube de la sortie)
- [ ] Revêtement selon la fiche : AlTiN ou TiAlN pour l’acier ; poli, ZrN ou DLC pour l’aluminium
- [ ] Cône de broche, cône du porte-outil et pince propres avant le serrage
- [ ] Logement de plaquette propre ; géométrie positive ou négative compatible avec le porte-outil

## FAQ

### Faut-il acheter les plaquettes de marque ou génériques ?
Les deux existent. Pour une production, la constance d’un fabricant connu et ses données de coupe valent souvent plus que l’économie à l’achat. Pour des travaux occasionnels, testez et notez la durée de vie réelle (voir [[tool-life]]).

### Comment savoir quand changer une plaquette ?
Par la durée de vie notée et en regardant l’usure en dépouille. Voir [[tool-life]].

## À valider en atelier (Michaël)

- Les grades et marques de plaquettes réellement utilisés à SMF Mécanique, par groupe ISO.
- Confirmer les règles de nombre de dents pour les matières courantes de l’atelier.

## Sources

- [Sandvik Coromant — Workpiece materials (ISO P, M, K, N, S, H)](https://www.sandvik.coromant.com/en-us/knowledge/materials/workpiece-materials), consulté le 28 novembre 2026.
- [Machining Doctor — ISO inserts: nomenclature, dimensions and tolerances (ISO 1832)](https://www.machiningdoctor.com/isoturn/), consulté le 28 novembre 2026.
- [Heiler — ISO designation system for indexable inserts according to ISO 1832 (PDF)](https://www.saratools.com/supplyImagesHeiler/DOCUS/ENG/SW-1062.pdf), consulté le 28 novembre 2026.
- [ISO 513:2012 — Classification and application of hard cutting materials (extrait, PDF)](https://cdn.standards.iteh.ai/samples/59932/d271ad516f744c8ca6782f6b4772bf87/ISO-513-2012.pdf) : groupes P, M, K, N, S, H et couleurs (S = brun). Consulté le 28 novembre 2026.
- [Dormer Pramet — Workpiece material groups](https://www.dormerpramet.com/us/en/WMG/) : groupes ISO et couleurs (S en orange). Consulté le 28 novembre 2026.
- [Mitsubishi Materials — Length of cut](https://www.mmc-carbide.com/permanent/courses/70/length-of-cut.html) : flexion proportionnelle au cube du porte-à-faux. Consulté le 28 novembre 2026.
- [Harvey Performance — Why flute count matters](https://www.harveyperformance.com/in-the-loupe/flute-count-matters/) : nombre de dents selon la matière. Consulté le 28 novembre 2026.
- [Harvey Tool — Tool coatings for ferrous and non-ferrous materials](https://www.harveytool.com/resources/tool-coatings) : AlTiN pour l’acier, à éviter dans l’aluminium. Consulté le 28 novembre 2026.
- [Harvey Performance — Key tool holding considerations](https://www.harveyperformance.com/in-the-loupe/key-tool-holding-considerations/) : hydraulique, frettage, Weldon. Consulté le 28 novembre 2026.
- [BIG DAISHOWA — Six factors in selecting hydraulic or shrink-fit holders](https://www.bigdaishowa.com/en/news/tool-holders/six-factors-selecting-hydraulic-or-shrink-fit-holders) : rigidité du frettage, amortissement de l’hydraulique. Consulté le 28 novembre 2026.
=== en
Before ordering a tool, three questions are enough: **what material** is being cut, **what operation** it is (roughing, finishing, slotting, profiling), and **how rigid** the setup is (machine, workholding, stick-out). The catalogue does the rest, as long as you can read it. This guide teaches you to read a tooling catalogue like a machinist.

## Tool materials

| Material | Strengths | Limits | Typical use |
|---|---|---|---|
| High-speed steel (HSS, HSS-Co) | Tough, cheap, regrindable | Low cutting speed, heats quickly | Drills, taps, short runs, manual machines |
| Solid carbide and carbide inserts | Hard, heat-resistant, high speeds | More sensitive to shock, needs rigidity | Most CNC machining |
| Cermet | Good finish, holds its edge | Less tough than carbide | Finishing steels |
| Ceramic | Very high speed, heat | Brittle, needs a rigid machine | Cast iron, superalloys depending on grade |
| CBN | Very hard | Expensive | Hardened steels (group H), cast iron |
| PCD (diamond) | Sharp edge, huge tool life | Can’t cut steel (reacts with iron) | Silicon aluminum, copper, composites |

> [!KEY] Carbide isn’t a “better” HSS everywhere: it replaces HSS where the machine is rigid and you can raise cutting speed. On an old mill that vibrates, a well-ground HSS tool often does better.

## ISO material groups

Tool makers sort materials into six groups, following the ISO standard, with a colour code on boxes and data sheets. It’s the first thing to look for in a catalogue.

| Group | Colour | Materials | What wears the tool |
|---|---|---|---|
| P | Blue | Steels, cast steels, ferritic and martensitic stainless | Crater wear, heat |
| M | Yellow | Austenitic and duplex stainless | Heat, notching, built-up edge |
| K | Red | Cast irons | Abrasion (short chips) |
| N | Green | Aluminum, copper, brass, non-ferrous | Built-up edge; abrasive silicon |
| S | Orange (brown in the ISO 513 standard) | Superalloys (nickel, cobalt) and titanium | Heat, work hardening, notching |
| H | Grey | Hardened steels (about 45 to 65 HRC), chilled cast iron | Abrasion, heat |

Materials are covered in detail in [[materials-grades]], [[stainless-steel]] and [[inconel]].

## Reading a turning insert code (ISO 1832)

Take **CNMG 120408**, the most common general-turning insert:

| Position | Code | Meaning |
|---|---|---|
| 1 | C | Shape: 80° rhombic |
| 2 | N | 0° clearance: **negative**, double-sided insert |
| 3 | M | Tolerance class (pressed insert, the most common) |
| 4 | G | Fixing hole and chipbreaker on both sides |
| 5 | 12 | Edge length: about 12 mm (12.7 mm inscribed circle) |
| 6 | 04 | Thickness: 4.76 mm |
| 7 | 08 | Nose radius: 0.8 mm |

In imperial, the same insert is **CNMG 432**: 4 = 4/8 in inscribed circle, 3 = 3/16 in thick, 2 = 2/64 in radius. After the ISO code, each maker adds its chipbreaker geometry and grade (for example “-PM 4325”). That’s where you choose by ISO group and operation.

> [!TIP] A negative insert (N) has twice the edges and a stronger edge: it’s the default for roughing and OD turning. A positive insert (C, P…) cuts with less force: better for thin parts, small lathes and boring.

Nose radius also drives finish: see [[surface-finish]] and [[lathe-finish-chatter]].

## Choosing an end mill

| Criterion | Starting rule | Why |
|---|---|---|
| Flute count | 2 or 3 for aluminum, 4 or more for steel and stainless | More flutes = less chip room, but more feed |
| Helix | High helix for aluminum; variable helix against chatter | Evacuation and stability |
| Corner radius | A small radius rather than a sharp corner when the print allows | A sharp corner chips first |
| Length of cut | As short as possible | Deflection rises very fast with stick-out |
| Coating | Per the data sheet: aluminum-based coatings (AlTiN, TiAlN) for steels; polished uncoated, ZrN or DLC for aluminum | Aluminum sticks to some coatings |

> [!WARN] Tool deflection rises with the **cube** of stick-out. Double the stick-out and you get roughly eight times the deflection for the same force. Stick the tool out just far enough to clear.

## Holders and runout

The best tool in the world works badly in a bad holder.

| Holder | Runout and grip | Use |
|---|---|---|
| ER collet | Good if collet and nut are clean and properly torqued | Versatile, drills, small end mills |
| Side-lock (Weldon) end mill holder | Very strong grip, worse runout | Heavy roughing |
| Shrink-fit | Low runout, very rigid | Finishing, high speed, mould work |
| Hydraulic | Low runout, damps vibration | Finishing, reamers |

> [!TIP] Clean the spindle taper, the holder taper and the collet at every setup. One chip under the collet and a single flute does all the work.

## Common mistakes

- Choosing the insert grade without checking the material’s ISO group.
- An end mill that’s too long “just in case”: chatter and deflection.
- A 4-flute end mill full-slotting aluminum: packed chips.
- Putting an insert back in a dirty or damaged pocket.
- Mixing positive inserts with negative holders (they don’t fit).

## Checklist

- [ ] ISO material group identified before the insert grade
- [ ] Insert code read in full (shape, clearance, tolerance, nose radius), not just the shape
- [ ] End mill: 2 or 3 flutes in aluminum, 4 or more in steel and stainless; helix to match
- [ ] Stick-out as short as will still clear (deflection follows the cube of stick-out)
- [ ] Coating from the data sheet: AlTiN or TiAlN for steel; polished, ZrN or DLC for aluminum
- [ ] Spindle taper, holder taper and collet clean before clamping
- [ ] Insert pocket clean; positive or negative geometry compatible with the holder

## FAQ

### Brand-name or generic inserts?
Both exist. For production, a known maker’s consistency and cutting data are often worth more than the purchase savings. For occasional work, test and record the real tool life (see [[tool-life]]).

### How do I know when to change an insert?
From the recorded tool life and by looking at flank wear. See [[tool-life]].

## For Michaël to review

- Insert grades and brands actually used at SMF Mécanique, by ISO group.
- Confirm the flute-count rules for the shop’s usual materials.

## Sources

- [Sandvik Coromant — Workpiece materials (ISO P, M, K, N, S, H)](https://www.sandvik.coromant.com/en-us/knowledge/materials/workpiece-materials), consulted November 28, 2026.
- [Machining Doctor — ISO inserts: nomenclature, dimensions and tolerances (ISO 1832)](https://www.machiningdoctor.com/isoturn/), consulted November 28, 2026.
- [Heiler — ISO designation system for indexable inserts according to ISO 1832 (PDF)](https://www.saratools.com/supplyImagesHeiler/DOCUS/ENG/SW-1062.pdf), consulted November 28, 2026.
- [ISO 513:2012 — Classification and application of hard cutting materials (sample, PDF)](https://cdn.standards.iteh.ai/samples/59932/d271ad516f744c8ca6782f6b4772bf87/ISO-513-2012.pdf): P, M, K, N, S, H groups and colours (S = brown). Consulted November 28, 2026.
- [Dormer Pramet — Workpiece material groups](https://www.dormerpramet.com/us/en/WMG/): ISO groups and colours (S in orange). Consulted November 28, 2026.
- [Mitsubishi Materials — Length of cut](https://www.mmc-carbide.com/permanent/courses/70/length-of-cut.html): deflection proportional to overhang cubed. Consulted November 28, 2026.
- [Harvey Performance — Why flute count matters](https://www.harveyperformance.com/in-the-loupe/flute-count-matters/): flute count by material. Consulted November 28, 2026.
- [Harvey Tool — Tool coatings for ferrous and non-ferrous materials](https://www.harveytool.com/resources/tool-coatings): AlTiN for steel, avoid in aluminum. Consulted November 28, 2026.
- [Harvey Performance — Key tool holding considerations](https://www.harveyperformance.com/in-the-loupe/key-tool-holding-considerations/): hydraulic, shrink-fit, Weldon. Consulted November 28, 2026.
- [BIG DAISHOWA — Six factors in selecting hydraulic or shrink-fit holders](https://www.bigdaishowa.com/en/news/tool-holders/six-factors-selecting-hydraulic-or-shrink-fit-holders): shrink-fit rigidity, hydraulic damping. Consulted November 28, 2026.
