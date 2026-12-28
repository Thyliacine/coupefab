---
id: aluminum
hub: materials
order: 20
nav: Aluminium : 5052, 6061, 6063 | Aluminum: 5052, 6061, 6063
kicker: Matériaux · aluminium | Materials · aluminum
level: debutant
schema: Article
prices: yes
tags: aluminum, aluminium, 5052, 6061, 6063, 3003, 7075, t6, t5, h32, temper, extrusion, bending, welding, machining, plasma, laser
related: materials-grades, sheet-gauges, bend-allowance, feeds-speeds
fr_slug: aluminium-5052-6061-6063
en_slug: aluminum-5052-6061-6063
fr_title: Aluminium en atelier : 5052, 6061 et 6063, états (T6, H32) et comment les couper, plier, souder et usiner
en_title: Aluminum in the shop: 5052, 6061 and 6063, tempers (T6, H32) and how to cut, bend, weld and machine them
fr_desc: Quel alliage pour quelle pièce : 5052-H32 pour la tôle pliée, 6061-T6 pour l’usinage et la structure, 6063 pour les profilés. Désignation des états, pliage, soudage, coupe plasma/laser et usinage, avec lien vers les prix publiés.
en_desc: Which grade for which part: 5052-H32 for bent sheet, 6061-T6 for machining and structure, 6063 for extrusions. Temper designations, bending, welding, plasma/laser cutting and machining, linked to published prices.
reviewed: 2026-11-28
---
=== fr
En atelier, l’aluminium se résume souvent à trois alliages : **5052** (tôle à plier), **6061** (plaque, barres, usinage, structure) et **6063** (profilés extrudés, architecture). Le bon choix évite les fissures au pliage, les pièces trop molles et les surcoûts. Ce guide se lit comme on prépare une commande : d’abord lire la désignation, ensuite choisir l’alliage pour l’opération, puis couper, plier, souder ou usiner sans les pièges habituels.

## Module 1 — Lire une désignation : alliage + état

Une désignation a deux parties : le **numéro à quatre chiffres** (l’alliage, donc la chimie) et, après le tiret, l’**état** (comment le métal a été travaillé ou traité). Les deux changent la façon dont la pièce se plie, se soude et s’usine. Les deux doivent être sur chaque commande.

| Partie | Exemple | Signification |
|---|---|---|
| Série | 5xxx | Alliage au magnésium, **non traitable thermiquement** (durci par écrouissage) |
| Série | 6xxx | Alliage magnésium-silicium, **traitable thermiquement** |
| État H | H32 | Écroui puis stabilisé, « quart dur » : l’état de tôle 5052 le plus courant |
| État T | T6 | Mis en solution et vieilli au four : pleine résistance |
| État T | T651 | T6 détendu par étirage : la plaque reste plane quand on usine une face |
| État T | T6511 | Même détente pour les barres et profilés extrudés |
| État T | T5, T52 | Profilés vieillis après la presse ; T52 est courant en 6063 architectural |
| État O | O | Recuit, le plus mou et le plus formable |

> [!TIP] Pour une plaque qu’on va usiner sur une face, demandez du **6061-T651**, pas du « 6061 ». Une plaque non détendue peut se voiler dès qu’on enlève la peau d’un côté.

## Module 2 — Les trois alliages côte à côte

| Critère | 5052-H32 | 6061-T6 / T651 | 6063-T5 / T52 / T6 |
|---|---|---|---|
| Usage typique | Tôle pliée, boîtiers, réservoirs, marine | Plaque et barre usinées, cadres, supports, gabarits | Profilés, garde-corps, moulures, pièces anodisées décoratives |
| Pliage | **Excellent**, plis serrés possibles en H32 | Médiocre en T6 : fissure sur un pli serré ; rayon généreux ou état plus doux | Moyen, selon l’état et la forme |
| Soudage | Très bon | Bon, mais **perte de résistance** près de la soudure | Bon, même remarque |
| Usinage | « Gommeux » | **Bon** (copeaux nets) | Correct |
| Anodisation | Bonne | Bonne et uniforme | **Excellente** (aspect décoratif) |
| Résistance | Moyenne | La plus élevée des trois | Plus faible que le 6061 : mauvais choix pour une structure porteuse |

Pour les deux autres alliages qu’on croise souvent : le **3003** est plus mou et plus facile à former que les alliages ci-dessus (conduits, moulures, tôle à damier), mais il s’usine mal ; le **7075** est très résistant et s’usine très bien, mais il ne se soude pas à l’arc de façon standard et se plie mal à l’état T6.

Pour les propriétés exactes (limite élastique, allongement), utilisez les fiches techniques des producteurs et les certificats d’usine.

## Module 3 — Couper l’aluminium

- **Plasma** : fonctionne, avec les chartes aluminium de votre source (air ou gaz selon la source). Le bord est moins net que sur l’acier. Voir [[cut-charts]].
- **Laser fibre** : coupe propre à l’**azote** ; la matière est réfléchissante, suivez les recettes du fabricant. Voir [[laser-troubleshooting]].
- **Jet d’eau** : aucune zone affectée thermiquement ; idéal pour la plaque épaisse ou les pièces sensibles. Voir [[waterjet]].
- **Routeur** : très efficace en tôle et en plaque avec des fraises à une ou deux dents pour l’aluminium. Voir [[cnc-router]].

> [!WARN] Au plasma sur **table à eau**, l’aluminium peut produire de l’hydrogène qui s’accumule sous la tôle. Suivez les consignes du fabricant de la table (agitation de l’eau, évacuation). Sur une **table aspirante**, la poussière d’aluminium est combustible : ne la mélangez pas aux étincelles d’acier dans le même dépoussiéreur sans l’avis du fabricant.

## Module 4 — Plier l’aluminium

- Le sens du laminage compte : pliez **perpendiculairement** au laminage quand c’est possible. Le pli parallèle au laminage fissure plus facilement.
- Le 6061-T6 se plie mal à rayon serré. Pour de la tôle pliée, demandez du **5052-H32** ; si le 6061 est obligatoire, prenez un rayon généreux ou un état plus doux, à confirmer avec le fournisseur.
- Le facteur K et le retour élastique ne sont pas ceux de l’acier : faites une pièce d’essai. Voir [[bend-allowance]] et [[press-brake]].
- Matrices propres : une matrice qui a servi à l’acier peut marquer et contaminer l’aluminium.

> [!EXAMPLE] **Le même support, deux alliages.** Un support en U en tôle de 3 mm, plis à 90° avec un rayon intérieur serré.
> - En **6061-T6**, on risque de voir des fissures sur l’extérieur des plis, surtout si le pli est parallèle au laminage.
> - En **5052-H32**, le pli se fait sans fissure.
> Si le dessin impose du 6061 pour la résistance, demandez au dessinateur un rayon plus grand, ou faites la pièce usinée dans la masse.

## Module 5 — Souder l’aluminium

- Le 5052 et le 6061 se soudent bien ; le 6061-T6 perd une partie de sa résistance près de la soudure. Si la pièce est structurale, le calcul doit en tenir compte.
- Propreté : brosse inox **réservée** à l’aluminium, dégraissage, et on soude rapidement après le brossage (la couche d’oxyde revient vite).
- Le 7075 ne se soude pas à l’arc de façon standard.

Voir [[weld-prep]].

## Module 6 — Usiner l’aluminium

- Fraises à 2 ou 3 dents, goujures polies, grandes vitesses : suivez les fiches des fabricants d’outils. Voir [[feeds-speeds]].
- L’ennemi est l’**arête rapportée** (copeau collé sur l’arête) : lubrification ou air comprimé, et une bonne évacuation des copeaux.
- Le 6061-T6 et le 7075 s’usinent mieux que le 5052 ou les états mous.

> [!TIP] Si les copeaux soudent sur l’outil (arête rapportée), Sandvik Coromant indique une zone de coupe trop froide : vitesse ou avance trop faibles, géométrie négative ou arête émoussée. On augmente la vitesse et l’avance, avec une arête vive et positive, et on évacue bien les copeaux.

## Liste de vérification de commande

- [ ] Alliage **et** état (ex. 5052-H32, 6061-T651 pour la plaque, 6061-T6511 pour la barre)
- [ ] Épaisseur en décimale (les calibres d’aluminium ne suivent pas la table de l’acier ; voir [[sheet-gauges]])
- [ ] Film protecteur si la face est visible
- [ ] Certificat d’usine si la pièce est structurale
- [ ] Prix publiés comparés dans le [[prix]]

> [!EXAMPLE] **Estimer la masse avant de commander.** Plaque de 6061 de 300 × 200 × 12,7 mm.
> - Volume = 30 × 20 × 1,27 = 762 cm³.
> - Masse volumique du 6061 ≈ 2,70 g/cm³, donc masse ≈ 2,06 kg.
> C’est environ le tiers de la masse de la même plaque en acier (≈ 7,85 g/cm³). Utile pour le prix au kilo et pour la manutention.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Plier du 6061-T6 à rayon serré | Fissures à l’extérieur du pli | 5052-H32, ou rayon plus grand |
| Table de calibres de l’acier | Épaisseur fausse | Épaisseur en décimale |
| Plaque non détendue usinée d’un côté | Plaque voilée | 6061-T651 |
| Souder une pièce 6061-T6 structurale sans en tenir compte | Zone soudée moins résistante | Prévu au calcul |
| Mêmes brosses que pour l’acier | Contamination, porosités | Brosse réservée à l’aluminium |
| 6063 pour une structure porteuse | Pièce trop faible | 6061 |

## FAQ

### 6061 ou 6063 pour un cadre ?
6063 pour les profilés d’apparence (anodisation, formes complexes) ; 6061 si la résistance prime. Les deux existent en tubes et en profilés.

### Peut-on tremper le 5052 ?
Non : il ne durcit pas par traitement thermique, seulement par écrouissage (états H).

### Pourquoi mon 6061 « T6 » s’est-il voilé à l’usinage ?
C’était probablement du T6 non détendu. Pour la plaque usinée, demandez T651.

## À valider en atelier (Michaël)

- Les alliages et états que vous tenez en stock, et leurs rayons de pliage minimaux pratiques.

## Sources

- [The Aluminum Association — Aluminum Alloys 101](https://www.aluminum.org/aluminum-alloys-101), consulté le 28 novembre 2026.
- [Winston Materials — Aluminum alloy & temper guide](https://www.winstonmaterials.com/resources/aluminum-alloy-temper-guide/), consulté le 28 novembre 2026.
- [Hydro — Fiche technique de l’alliage 6063 (PDF)](https://www.hydro.com/globalassets/01-products--services/extruded-profiles/americas/ena-resources/alloy-data-sheets/hydro_2026_data_sheet_6063-rev-062026.pdf).
- [AES — Aluminum grades for extrusions](https://alum-ext.com/learn/aluminum-grades-for-extrusions/).
- [Sandvik Coromant — Milling troubleshooting (arête rapportée)](https://www.sandvik.coromant.com/en-us/knowledge/milling/troubleshooting-milling), consulté le 28 novembre 2026.

=== en
In the shop, aluminum usually comes down to three alloys: **5052** (sheet to bend), **6061** (plate, bar, machining, structure) and **6063** (extrusions, architectural). The right choice avoids cracked bends, parts that are too soft and extra cost. Read this guide the way you’d prepare an order: first read the designation, then pick the alloy for the operation, then cut, bend, weld or machine without the usual traps.

## Module 1 — Reading a designation: alloy + temper

A designation has two parts: the **four-digit number** (the alloy, i.e. the chemistry) and, after the dash, the **temper** (how the metal was worked or heat treated). Both change how the part bends, welds and machines. Both belong on every order.

| Part | Example | Meaning |
|---|---|---|
| Series | 5xxx | Magnesium alloy, **not heat treatable** (strain hardened) |
| Series | 6xxx | Magnesium-silicon alloy, **heat treatable** |
| H temper | H32 | Strain hardened and stabilized, “quarter hard”: the most common 5052 sheet temper |
| T temper | T6 | Solution heat treated and oven aged: full strength |
| T temper | T651 | T6 stress relieved by stretching: plate stays flat when you machine one face |
| T temper | T6511 | Same stress relief for extruded bar and shapes |
| T temper | T5, T52 | Extrusions aged after the press; T52 is common on architectural 6063 |
| O temper | O | Annealed, softest and most formable |

> [!TIP] For plate you’ll machine on one face, order **6061-T651**, not just “6061”. Plate that isn’t stress relieved can warp as soon as you take the skin off one side.

## Module 2 — The three alloys side by side

| Criterion | 5052-H32 | 6061-T6 / T651 | 6063-T5 / T52 / T6 |
|---|---|---|---|
| Typical use | Bent sheet, enclosures, tanks, marine | Machined plate and bar, frames, brackets, fixtures | Extrusions, railings, trim, decorative anodized parts |
| Bending | **Excellent**, tight bends possible in H32 | Poor in T6: cracks on a tight bend; generous radius or softer temper | Moderate, depending on temper and shape |
| Welding | Very good | Good, but **strength loss** near the weld | Good, same caveat |
| Machining | Gummy | **Good** (clean chips) | Fair |
| Anodizing | Good | Good and even | **Excellent** (decorative finish) |
| Strength | Medium | Highest of the three | Lower than 6061: poor choice for load-bearing structure |

Two more alloys you’ll often see: **3003** is softer and easier to form than the alloys above (ductwork, trim, tread plate) but machines poorly; **7075** is very strong and machines very well, but doesn’t weld by standard arc welding and bends poorly in the T6 temper.

For exact properties (yield strength, elongation), use producer data sheets and mill certificates.

## Module 3 — Cutting aluminum

- **Plasma**: works, with your source’s aluminum charts (air or gas depending on the source). The edge is less clean than on steel. See [[cut-charts]].
- **Fiber laser**: clean cut with **nitrogen**; the material is reflective, follow the maker’s recipes. See [[laser-troubleshooting]].
- **Waterjet**: no heat-affected zone; ideal for thick plate or sensitive parts. See [[waterjet]].
- **Router**: very effective on sheet and plate with single- or two-flute aluminum cutters. See [[cnc-router]].

> [!WARN] Plasma over a **water table**: aluminum can produce hydrogen that collects under the plate. Follow the table maker’s instructions (water agitation, venting). On a **downdraft table**, aluminum dust is combustible: don’t mix it with steel sparks in the same dust collector without the maker’s advice.

## Module 4 — Bending aluminum

- Grain direction matters: bend **across** the rolling direction when you can. A bend parallel to the grain cracks more easily.
- 6061-T6 bends poorly at a tight radius. For bent sheet, ask for **5052-H32**; if 6061 is required, use a generous radius or a softer temper, confirmed with the supplier.
- K factor and springback aren’t those of steel: make a test part. See [[bend-allowance]] and [[press-brake]].
- Clean dies: a die that has been used on steel can mark and contaminate aluminum.

> [!EXAMPLE] **Same bracket, two alloys.** A U bracket in 3 mm sheet, 90° bends with a tight inside radius.
> - In **6061-T6**, you risk cracks on the outside of the bends, especially if the bend runs with the grain.
> - In **5052-H32**, the bend forms without cracking.
> If the drawing calls for 6061 for strength, ask the designer for a larger radius, or machine the part from solid.

## Module 5 — Welding aluminum

- 5052 and 6061 weld well; 6061-T6 loses some strength near the weld. If the part is structural, the design has to account for it.
- Cleanliness: a stainless brush **reserved** for aluminum, degreasing, and weld soon after brushing (the oxide layer comes back fast).
- 7075 doesn’t weld by standard arc welding.

See [[weld-prep]].

## Module 6 — Machining aluminum

- 2- or 3-flute end mills, polished flutes, high speeds: follow the tool makers’ data sheets. See [[feeds-speeds]].
- The enemy is **built-up edge** (chip welded to the cutting edge): lubrication or air blast, and good chip evacuation.
- 6061-T6 and 7075 machine better than 5052 or soft tempers.

> [!TIP] If chips weld to the tool (built-up edge), Sandvik Coromant points to a cutting zone that is too cold: speed or feed too low, negative geometry or a dull edge. Raise speed and feed, use a sharp positive edge, and clear chips well.

## Ordering checklist

- [ ] Alloy **and** temper (e.g. 5052-H32, 6061-T651 for plate, 6061-T6511 for bar)
- [ ] Thickness in decimals (aluminum gauges don’t follow the steel table; see [[sheet-gauges]])
- [ ] Protective film if the face shows
- [ ] Mill certificate if the part is structural
- [ ] Published prices compared in the [[prix]]

> [!EXAMPLE] **Estimate weight before ordering.** A 300 × 200 × 12.7 mm 6061 plate.
> - Volume = 30 × 20 × 1.27 = 762 cm³.
> - 6061 density ≈ 2.70 g/cm³, so weight ≈ 2.06 kg.
> That’s about a third of the same plate in steel (≈ 7.85 g/cm³). Useful for price per kilo and for handling.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Bending 6061-T6 at a tight radius | Cracks on the outside of the bend | 5052-H32, or a larger radius |
| Steel gauge table | Wrong thickness | Decimal thickness |
| Non-stress-relieved plate machined on one side | Warped plate | 6061-T651 |
| Welding a structural 6061-T6 part without accounting for it | Weaker weld zone | Accounted for in design |
| Same brushes as for steel | Contamination, porosity | Brush reserved for aluminum |
| 6063 for load-bearing structure | Part too weak | 6061 |

## FAQ

### 6061 or 6063 for a frame?
6063 for appearance extrusions (anodizing, complex shapes); 6061 if strength comes first. Both come as tube and shapes.

### Can 5052 be heat treated?
No: it doesn’t harden by heat treatment, only by strain hardening (H tempers).

### Why did my 6061 “T6” warp when machined?
It was probably T6 that wasn’t stress relieved. For machined plate, order T651.

## For Michaël to review

- The alloys and tempers you keep in stock, and their practical minimum bend radii.

## Sources

- [The Aluminum Association — Aluminum Alloys 101](https://www.aluminum.org/aluminum-alloys-101), accessed November 28, 2026.
- [Winston Materials — Aluminum alloy & temper guide](https://www.winstonmaterials.com/resources/aluminum-alloy-temper-guide/), accessed November 28, 2026.
- [Hydro — Alloy 6063 data sheet (PDF)](https://www.hydro.com/globalassets/01-products--services/extruded-profiles/americas/ena-resources/alloy-data-sheets/hydro_2026_data_sheet_6063-rev-062026.pdf).
- [AES — Aluminum grades for extrusions](https://alum-ext.com/learn/aluminum-grades-for-extrusions/).
- [Sandvik Coromant — Milling troubleshooting (built-up edge)](https://www.sandvik.coromant.com/en-us/knowledge/milling/troubleshooting-milling), accessed November 28, 2026.
