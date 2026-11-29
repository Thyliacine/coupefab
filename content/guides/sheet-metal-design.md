---
id: sheet-metal-design
hub: fundamentals
order: 43
nav: Concevoir pour la tôle | Sheet metal design rules
kicker: Fondamentaux · conception | Fundamentals · design
level: debutant
schema: HowTo
tags: sheet metal design, conception tôlerie, dfm, flange length, longueur de rebord, hole to bend, trou près du pli, bend relief, dégagement de pli, hole size, laser, plasma, press brake, plieuse
related: press-brake, bend-allowance, dxf-best-practices, fiber-laser
fr_slug: conception-tolerie-regles-dfm
en_slug: sheet-metal-design-rules-dfm
fr_title: Concevoir une pièce de tôlerie fabricable : rebords, trous près des plis et dégagements
en_title: Designing manufacturable sheet metal: flanges, holes near bends and reliefs
fr_desc: Les règles de base pour des pièces découpées puis pliées sans surprise : longueur minimale de rebord, distance trou–pli, taille et position des trous, dégagements de pli, d’après les guides de Protolabs.
en_desc: The basic rules for parts that are cut then bent without surprises: minimum flange length, hole-to-bend distance, hole size and placement, bend reliefs, based on Protolabs’ guides.
reviewed: 2026-11-28
---
=== fr
Beaucoup de problèmes de pliage se règlent **au dessin**. Une pièce bien conçue se découpe, se plie et se monte du premier coup ; une pièce dessinée sans penser à la plieuse (rebord trop court, trou trop près du pli, tolérance impossible à travers deux plis) force l’atelier à des reprises coûteuses. Les règles ci-dessous viennent des guides publics de Protolabs ; les valeurs exactes dépendent de l’outillage de chaque atelier, à confirmer avec celui qui pliera la pièce.

## Module 1 — Pourquoi la plieuse impose des règles

Au pliage, la matière **s’étire** le long et autour de la ligne de pli. Tout élément situé à moins d’environ **4 × l’épaisseur** du pli risque de se déformer. Et pour plier correctement, la pièce doit toucher l’outillage en **trois points** (deux épaulements de la matrice et le poinçon) : un rebord trop court n’en touche que deux et sort déformé.

## Module 2 — Règles de base

| Règle | Valeur indicative (Protolabs) | Pourquoi |
|---|---|---|
| **Longueur minimale de rebord** | 4 × l’épaisseur | Trois points de contact sur la plieuse |
| **Élément → pli** | 4 × l’épaisseur | La matière s’étire : un trou rond devient ovale |
| **Diamètre minimal de trou ou de fente** | ≥ épaisseur | Découpe et poinçonnage propres |
| **Trou → bord** | 1,6 mm (≤ 0,914 mm d’épaisseur), 3,2 mm (plus épais) | Éviter la déformation |
| **Encoche** | Largeur ≥ épaisseur ou 1,016 mm (le plus grand) ; longueur ≤ 5 × largeur | Rigidité de l’outil, découpe propre |
| **Languette** | Largeur ≥ 2 × épaisseur ou 3,2 mm (le plus grand) ; longueur ≤ 5 × largeur | Éviter qu’elle se torde |
| **Ourlet** | Diamètre intérieur ≥ épaisseur ; retour ≥ 6 × épaisseur | Formage sans fissure |
| **Rayons** | Le même rayon intérieur pour tous les plis | Un seul outillage, moins de réglages |

> [!NOTE] Les valeurs détaillées varient selon la matière, l’épaisseur et le rayon. La boîte à outils DFM de Protolabs donne des tableaux par matière et épaisseur. D’autres sous-traitants publient des minimums différents : Xometry demande 2,5 × épaisseur entre un trou et le pli (4 × pour une fente) et un retour d’ourlet de 4 × épaisseur après le rayon ; Fictiv donne une hauteur de rebord ≥ 2 × épaisseur + rayon intérieur. Les valeurs Protolabs du tableau sont parmi les plus prudentes.

## Module 3 — Quand un élément doit être près d’un pli

| Solution | Quand |
|---|---|
| **Accepter la déformation** | Élément non critique, prototype |
| **Déplacer l’élément** hors de la zone de 4 × l’épaisseur | Solution la plus courante quand la cote compte |
| **Réduire le rayon intérieur** | Élément proche du pli mais pas à travers ; moins de matière étirée |
| **Prolonger la découpe à travers le pli** | Découpe en L qui s’arrête sur le pli |
| **Dégagement autour de l’élément** | Trou d’insert (PEM) près d’un pli |
| **Usiner ou percer après pliage** | Position critique, au prix d’une opération de plus |

> [!TIP] Pour un insert PEM, la distance minimale du centre du trou au bord est donnée dans la fiche du produit (« min. distance hole C/L to edge »). Vérifiez-la avant de placer l’insert.

### Dégagements de pli aux coins

Deux plis qui se rencontrent à un coin sans **dégagement** déchirent la matière. Une entaille de dégagement au bout de chaque pli laisse la tôle se déformer sans fissurer. Une pratique courante : largeur au moins égale à l’épaisseur, profondeur au-delà du rayon de pli. À confirmer avec l’atelier.

## Module 4 — Tolérances réalistes

Chaque pli ajoute de la variation. Protolabs publie ces tolérances pour une épaisseur inférieure à 0,13 po (3,3 mm) :

| Cote | Tolérance |
|---|---|
| Bord à bord, bord à trou, trou à trou (même face) | ± 0,13 mm |
| Pli à trou, pli à pli | ± 0,38 mm |
| Pli à bord | ± 0,25 mm |
| À travers 2 plis | ± 0,38 mm |
| À travers 3 plis ou plus | ± 0,76 mm |
| Angle de pli | ± 1° |

> [!EXAMPLE] **Équerre en acier de 2 mm, rayon intérieur 2 mm** (application des règles ci-dessus).
> - Rebord minimal : 4 × 2 = **8 mm** selon Protolabs. Un rebord de 6 mm est sous ce minimum (il atteint tout juste celui de Fictiv, 2 × 2 + 2 = 6 mm) : à confirmer avec le plieur selon l’ouverture de son V.
> - Trou de fixation : à au moins 4 × 2 = **8 mm** du pli, Ø ≥ **2 mm**, à au moins **3,2 mm** du bord (2 mm > 0,914 mm).
> - Ourlet de renfort : retour de 6 × 2 = **12 mm**, diamètre intérieur ≥ 2 mm.
> - Une cote entre deux trous situés sur des faces séparées par deux plis ne peut pas être tenue à ± 0,1 mm : la tolérance réaliste est **± 0,38 mm**. Si la cote est fonctionnelle, mettez les deux trous sur la même face ou prévoyez un perçage après pliage.

## Module 5 — Préparer le dossier

1. Épaisseur et matière définies dans le modèle (voir [[sheet-gauges]]).
2. Rayon intérieur et facteur K **de l’atelier** pour le développé (voir [[bend-allowance]]).
3. Dégagements aux coins.
4. Tolérances réalistes selon le tableau du module 4.
5. DXF du développé propre pour la découpe (voir [[dxf-best-practices]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Rebord trop court | Pli déformé | ≥ 4 × l’épaisseur |
| Trou de vis juste au bord du pli | Trou ovale | Déplacer, réduire le rayon ou percer après |
| Pas de dégagement aux coins | Déchirure | Entaille de dégagement |
| Facteur K générique | Développé faux | K de l’atelier |
| Tolérance d’usinage à travers des plis | Pièces refusées | Tolérances de tôlerie |
| Rayons différents à chaque pli | Changements d’outillage | Un rayon pour toute la pièce |

## Liste de vérification

- [ ] Épaisseur et matière définies dans le modèle
- [ ] Rebords d’au moins 4 × l’épaisseur (ou selon l’atelier)
- [ ] Trous et découpes hors de la zone de 4 × l’épaisseur autour des plis
- [ ] Dégagements de pli aux coins
- [ ] Même rayon intérieur partout
- [ ] Tolérances compatibles avec le nombre de plis
- [ ] Développé calculé avec le facteur K de l’atelier
- [ ] DXF propre pour la découpe

## FAQ

### Ces règles valent-elles pour le laser et le plasma ?
Oui pour le pliage. La découpe a ses propres limites (taille minimale des trous, qualité de bord) qui dépendent du procédé : voir [[plasma-cutting]] et [[fiber-laser]].

### Et si mon rebord doit être plus court ?
Parlez-en à l’atelier : usinage après pliage, outillage spécial ou autre méthode.

### Pourquoi mes marques de pli sont-elles visibles ?
Les marques de plieuse sont normales. Pour une pièce d’apparence : feuille de protection sur la matrice, ponçage ou peinture en poudre après formage (un placage est souvent trop mince pour les cacher).

## À valider en atelier (Michaël)

- Longueurs minimales de rebord selon nos matrices.
- Facteur K et rayons utilisés par matière.
- Dimensions de dégagement de pli pratiquées.

## Sources

- [Protolabs — Sheet Metal Fabrication Design Guidelines](https://www.protolabs.com/services/sheet-metal-fabrication/design-guidelines/) : éléments près des plis (4 × l’épaisseur), solutions, rebords et trois points de contact, tolérances, ourlets, encoches et languettes. Consulté le 28 novembre 2026.
- [Protolabs — Design for Sheet Metal Fabrication Toolkit](https://www.protolabs.com/resources/design-for-sheet-metal-fabrication-toolkit/) : tableaux par matière et épaisseur. Consulté le 28 novembre 2026.
- [Protolabs — Sheet metal tolerances (PDF)](https://www.protolabs.com/media/roognect/sheet-metal-tolerances-one-pager-2.pdf) : diamètre minimal de trou, distances trou–bord. Consulté le 28 novembre 2026.
- [Xometry — Sheet Metal Design Guide (PDF)](https://f.hubspotusercontent00.net/hubfs/340051/Xometry%20Sheet%20Metal%20Design%20Guide%202020.pdf) : trous à 2,5 × épaisseur du pli, encoches et pattes, dégagements, ourlets. Consulté le 28 novembre 2026.
- [Fictiv — Sheet Metal Design and Manufacturing Guide (PDF)](https://www.fictiv.com/wp-content/uploads/2024/06/Sheet-Metal-Guide-2024.pdf) : hauteur de rebord ≥ 2 × épaisseur + rayon, dégagements de pli. Consulté le 28 novembre 2026.

=== en
Many bending problems are solved **at the drawing stage**. A well-designed part cuts, bends and assembles first time; a part drawn without thinking about the brake (short flange, hole too close to the bend, impossible tolerance across two bends) forces the shop into costly rework. The rules below come from Protolabs’ public guides; exact values depend on each shop’s tooling, so confirm them with whoever will bend the part.

## Module 1 — Why the press brake sets the rules

During bending, the material **stretches** along and around the bend line. Any feature within about **4 × thickness** of the bend is at risk of distortion. And to bend properly, the part must touch the tooling at **three points** (the two die shoulders and the punch): a flange that is too short touches only two and comes out distorted.

## Module 2 — Basic rules

| Rule | Typical value (Protolabs) | Why |
|---|---|---|
| **Minimum flange length** | 4 × thickness | Three points of contact on the brake |
| **Feature → bend** | 4 × thickness | Material stretches: a round hole goes oval |
| **Minimum hole or slot diameter** | ≥ thickness | Clean cutting and punching |
| **Hole → edge** | 1.6 mm (≤ 0.914 mm thick), 3.2 mm (thicker) | Avoid distortion |
| **Notch** | Width ≥ thickness or 1.016 mm (whichever is greater); length ≤ 5 × width | Clean cut |
| **Tab** | Width ≥ 2 × thickness or 3.2 mm (whichever is greater); length ≤ 5 × width | Avoid twisting |
| **Hem** | Inside diameter ≥ thickness; return ≥ 6 × thickness | Forming without cracking |
| **Radii** | Same inside radius for every bend | One tool set, fewer setups |

> [!NOTE] Detailed values vary with material, thickness and radius. Protolabs’ DFM toolkit gives tables by material and thickness. Other job shops publish different minimums: Xometry asks for 2.5 × thickness from a hole to the bend (4 × for a slot) and a hem return of 4 × thickness after the radius; Fictiv gives a flange height ≥ 2 × thickness + inside radius. The Protolabs values in the table are among the most conservative.

## Module 3 — When a feature must sit near a bend

| Solution | When |
|---|---|
| **Accept the distortion** | Non-critical feature, prototype |
| **Move the feature** out of the 4 × thickness zone | Most common fix when the dimension matters |
| **Reduce the inside radius** | Feature close to the bend but not through it; less stretched material |
| **Extend the cutout through the bend** | L-shaped cutout ending on the bend |
| **Relief around the feature** | Insert (PEM) hole near a bend |
| **Machine or drill after bending** | Critical location, at the cost of an extra operation |

> [!TIP] For a PEM insert, the minimum distance from hole centre to edge is given on the product sheet (“min. distance hole C/L to edge”). Check it before placing the insert.

### Bend reliefs at corners

Two bends meeting at a corner without **relief** tear the material. A relief notch at the end of each bend lets the sheet deform without cracking. A common practice: width at least equal to thickness, depth beyond the bend radius. Confirm with the shop.

## Module 4 — Realistic tolerances

Each bend adds variation. Protolabs publishes these tolerances for material under 0.13 in (3.3 mm):

| Dimension | Tolerance |
|---|---|
| Edge to edge, edge to hole, hole to hole (same face) | ± 0.13 mm |
| Bend to hole, bend to bend | ± 0.38 mm |
| Bend to edge | ± 0.25 mm |
| Across 2 bends | ± 0.38 mm |
| Across 3+ bends | ± 0.76 mm |
| Bend angle | ± 1° |

> [!EXAMPLE] **2 mm steel bracket, 2 mm inside radius** (applying the rules above).
> - Minimum flange: 4 × 2 = **8 mm** per Protolabs. A 6 mm flange is below that minimum (it only just meets Fictiv’s, 2 × 2 + 2 = 6 mm): confirm with the brake operator for their V opening.
> - Mounting hole: at least 4 × 2 = **8 mm** from the bend, dia ≥ **2 mm**, at least **3.2 mm** from the edge (2 mm > 0.914 mm).
> - Stiffening hem: 6 × 2 = **12 mm** return, inside diameter ≥ 2 mm.
> - A dimension between two holes on faces separated by two bends cannot hold ± 0.1 mm: the realistic tolerance is **± 0.38 mm**. If the dimension is functional, put both holes on the same face or drill after bending.

## Module 5 — Preparing the package

1. Thickness and material defined in the model (see [[sheet-gauges]]).
2. The **shop’s** inside radius and K factor for the flat pattern (see [[bend-allowance]]).
3. Corner reliefs.
4. Realistic tolerances per the Module 4 table.
5. Clean flat-pattern DXF for cutting (see [[dxf-best-practices]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Flange too short | Distorted bend | ≥ 4 × thickness |
| Screw hole right at the bend | Oval hole | Move, reduce radius or drill after |
| No corner relief | Tearing | Relief notch |
| Generic K factor | Wrong flat pattern | The shop’s K |
| Machining tolerance across bends | Rejected parts | Sheet-metal tolerances |
| Different radius on every bend | Tool changes | One radius for the part |

## Checklist

- [ ] Thickness and material defined in the model
- [ ] Flanges at least 4 × thickness (or per the shop)
- [ ] Holes and cutouts outside the 4 × thickness zone around bends
- [ ] Bend reliefs at corners
- [ ] Same inside radius everywhere
- [ ] Tolerances consistent with the number of bends
- [ ] Flat pattern calculated with the shop’s K factor
- [ ] Clean DXF for cutting

## FAQ

### Do these rules apply to laser and plasma?
Yes for bending. Cutting has its own limits (minimum hole size, edge quality) depending on the process: see [[plasma-cutting]] and [[fiber-laser]].

### What if my flange must be shorter?
Talk to the shop: machining after bending, special tooling or another method.

### Why are brake marks visible?
Brake marks are normal. For a cosmetic part: a protective sheet on the die, sanding, or powder coat after forming (plating is often too thin to hide them).

## For Michaël to review

- Minimum flange lengths for our dies.
- K factor and radii used by material.
- Bend relief sizes used in practice.

## Sources

- [Protolabs — Sheet Metal Fabrication Design Guidelines](https://www.protolabs.com/services/sheet-metal-fabrication/design-guidelines/): features near bends (4 × thickness), solutions, flanges and three points of contact, tolerances, hems, notches and tabs. Consulted November 28, 2026.
- [Protolabs — Design for Sheet Metal Fabrication Toolkit](https://www.protolabs.com/resources/design-for-sheet-metal-fabrication-toolkit/): tables by material and thickness. Consulted November 28, 2026.
- [Protolabs — Sheet metal tolerances (PDF)](https://www.protolabs.com/media/roognect/sheet-metal-tolerances-one-pager-2.pdf): minimum hole diameter, hole-to-edge distances. Consulted November 28, 2026.
- [Xometry — Sheet Metal Design Guide (PDF)](https://f.hubspotusercontent00.net/hubfs/340051/Xometry%20Sheet%20Metal%20Design%20Guide%202020.pdf): holes 2.5 × thickness from the bend, notches and tabs, reliefs, hems. Consulted November 28, 2026.
- [Fictiv — Sheet Metal Design and Manufacturing Guide (PDF)](https://www.fictiv.com/wp-content/uploads/2024/06/Sheet-Metal-Guide-2024.pdf): flange height ≥ 2 × thickness + radius, bend reliefs. Consulted November 28, 2026.
