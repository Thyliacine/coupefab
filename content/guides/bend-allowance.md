---
id: bend-allowance
hub: fundamentals
order: 30
nav: Pliage : K-factor et déduction | Bending: K-factor and deduction
kicker: Fondamentaux · tôlerie | Fundamentals · sheet metal
level: intermediaire
schema: HowTo
tags: bend allowance, bend deduction, k-factor, sheet metal, press brake, solidworks, inventor, flat pattern
related: press-brake, solidworks-sheet-metal, inventor, tolerances
prices: yes
fr_slug: pliage-k-factor
en_slug: bend-allowance-k-factor
fr_title: Pliage : longueur développée, K-factor et déduction de pli, avec les formules
en_title: Bending: bend allowance, K-factor and bend deduction, with the formulas
fr_desc: Calculer un déplié juste : formules de la longueur de pli (BA), du retrait extérieur (OSSB) et de la déduction (BD), retrouver le K-factor réel à partir d’un pli d’essai, et le saisir dans la CAO.
en_desc: Get the flat pattern right: formulas for bend allowance (BA), outside setback (OSSB) and bend deduction (BD), back-calculate the real K-factor from a test bend, and enter it in CAD.
reviewed: 2026-11-28
---
=== fr
Quand on plie une tôle, l’extérieur s’allonge et l’intérieur se comprime. Entre les deux, la **fibre neutre** garde sa longueur. Toute la question du déplié est de savoir où elle se trouve : c’est le **K-factor**. Avec lui, la CAO (SolidWorks, Inventor, Onshape, Fusion) calcule une longueur développée qui sort juste après pliage. Ce guide donne les formules, deux exemples chiffrés (déplié et rayon intérieur), la méthode du pli d’essai et les tableaux de pliage.

## Module 1 — Les définitions

| Symbole | Grandeur |
|---|---|
| T | Épaisseur de la tôle |
| R | Rayon intérieur de pli |
| A | Angle de pli (angle **plié**, en degrés : 90° pour une équerre) |
| K | K-factor = position de la fibre neutre ÷ T (entre 0 et 1) |
| BA | Longueur de pli (*bend allowance*) : longueur de la fibre neutre dans le pli |
| OSSB | Retrait extérieur (*outside setback*) |
| BD | Déduction de pli (*bend deduction*) |

## Module 2 — Les formules

> [!FORMULA] **BA** = A × (π ÷ 180) × (R + K × T) · **OSSB** = tan(A ÷ 2) × (R + T) · **BD** = 2 × OSSB − BA

**Longueur développée** = somme des ailes mesurées à l’extérieur (jusqu’aux lignes de moule) − BD pour chaque pli ; ou somme des parties droites + BA pour chaque pli. L’aide SolidWorks décrit ces mêmes relations et laisse choisir la méthode par pièce ou par tableau.

> [!EXAMPLE] **Équerre 50 × 50 mm (cotes extérieures), T = 2 mm, R = 2,56 mm, A = 90°, K = 0,44** (K d’illustration ; prenez le vôtre).
> - BA = 1,5708 × (2,56 + 0,44 × 2) ≈ **5,40 mm**.
> - OSSB = tan 45° × (2,56 + 2) = **4,56 mm**.
> - BD = 2 × 4,56 − 5,40 ≈ **3,72 mm**.
> - Déplié = 50 + 50 − 3,72 ≈ **96,28 mm**.

## Module 3 — D’où vient le rayon intérieur ?

En pliage **en l’air** sur presse plieuse, le rayon intérieur n’est pas celui du poinçon : il se forme selon l’ouverture du V. Steve Benson (The Fabricator) donne la « règle des 20 % » : le rayon intérieur vaut environ **15 à 17 %** de l’ouverture du V pour l’acier laminé à froid, **20 à 22 %** pour l’inox 304 et **9 à 11 %** pour l’aluminium 5052-H32 (commencer à la valeur médiane, puis ajuster). Voir [[press-brake]].

> [!EXAMPLE] **V de 16 mm** : acier laminé à froid 16 × 0,16 ≈ **2,56 mm** (le R de l’exemple du module 2) ; inox 304 16 × 0,21 ≈ **3,36 mm** ; aluminium 5052-H32 16 × 0,10 ≈ **1,6 mm**. Même V, trois rayons, donc trois déplis différents.

> [!WARN] Saisir dans la CAO un rayon de pli qui n’est pas celui que la presse produira donne un déplié faux, même avec le bon K-factor.

## Module 4 — Retrouver votre K-factor réel (pli d’essai)

1. **Couper une bande** de longueur développée connue L (mesurez-la précisément), dans le grade et l’épaisseur visés.
2. **Plier à 90°** avec l’outillage de production.
3. **Mesurer** les deux ailes à l’extérieur (jusqu’à l’intersection des faces extérieures prolongées) : a et b. Mesurez aussi le rayon intérieur réel R (jauge de rayon).
4. **Calculer** BD = a + b − L.
5. **Calculer** BA = 2 × OSSB − BD, avec OSSB = tan 45° × (R + T) = R + T.
6. **Calculer** K = (BA ÷ (A × π ÷ 180) − R) ÷ T.
7. **Saisir** K (ou directement BD) dans la CAO pour cette combinaison matière + épaisseur + outillage, et noter la source.

> [!EXAMPLE] **Pli d’essai (chiffres fictifs)** : T = 3,0 mm, L = 100,0 mm, ailes mesurées a = 52,3 mm et b = 53,3 mm, R mesuré = 3,8 mm, A = 90°.
> - BD = 52,3 + 53,3 − 100,0 = **5,6 mm** ; OSSB = 3,8 + 3,0 = 6,8 mm ; BA = 2 × 6,8 − 5,6 = **8,0 mm**.
> - K = (8,0 ÷ 1,5708 − 3,8) ÷ 3,0 ≈ (5,09 − 3,8) ÷ 3,0 ≈ **0,43**. Avec de vraies mesures, le chiffre sera celui de votre presse.

## Module 5 — Tableaux de pliage

Plutôt qu’un K-factor unique, la plupart des CAO acceptent un **tableau** (épaisseur × rayon × angle → BD ou BA). C’est la méthode la plus fiable en production : chaque ligne vient d’un pli d’essai réel. Voir [[solidworks-sheet-metal]] et [[inventor]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Confondre angle plié et angle inclus (180° − angle plié) | BA et BD faux | Utiliser l’angle **plié** dans les formules |
| Mesurer les ailes à l’intérieur | BD faux | Mesurer à l’extérieur, jusqu’aux lignes de moule |
| K-factor « générique » pour toutes les épaisseurs | Dépliés qui dérivent | Un pli d’essai par matière + épaisseur + V |
| Rayon du poinçon saisi au lieu du rayon formé | Déplié faux | Rayon ≈ % du V (module 3) ou mesuré |
| Ignorer le sens de laminage | Fissures, rayon minimal non tenu | Plier perpendiculairement au laminage quand c’est critique |

## Liste de vérification

- [ ] Angle plié (et non inclus) dans la CAO
- [ ] Rayon intérieur = rayon formé par le V choisi
- [ ] K ou BD issu d’un pli d’essai pour cette matière, cette épaisseur et ce V
- [ ] Épaisseur réelle mesurée (voir [[sheet-gauges]])
- [ ] Première pièce mesurée avant la série

## FAQ

### Quelle valeur de K par défaut ?
Le K-factor par défaut de SolidWorks est 0,5 ; c’est un point de départ logiciel, pas une mesure. Faites un pli d’essai.

### K-factor ou déduction de pli ?
Les deux décrivent la même réalité. La déduction est plus intuitive à l’atelier ; le K-factor se transpose mieux à d’autres angles.

## À valider en atelier (Michaël)

- Vos tableaux de pliage réels (matière, épaisseur, V, BD).
- Un exemple issu d’un vrai pli d’essai pour remplacer l’exemple fictif, et votre K réel (K = 0,44 est une illustration).

## Sources

- [SolidWorks Help — Bend Allowance and Bend Deduction](https://help.solidworks.com/2025/english/SolidWorks/sldworks/c_Bend_Allowance_and_Bend_Deduction.htm), consulté le 28 novembre 2026.
- [SolidWorks Help — K-Factor](https://help.solidworks.com/2025/english/SolidWorks/sldworks/c_K_Factor.htm), consulté le 28 novembre 2026.
- [SolidWorks Blog — Understanding Bend Allowance Options in SOLIDWORKS (Innova Systems)](https://blogs.solidworks.com/products/solidworks/understanding-bend-allowance-options-in-solidworks/) : définitions K, BA, BD. Consulté le 28 novembre 2026.
- [Bricsys — BricsCAD Mechanical Help, K-factor](https://help.bricsys.com/en-us/document/bricscad-mechanical/sheet-metal/k-factor?version=V25) : formules BA et BD, K typique 0,3–0,5. Consulté le 28 novembre 2026.
- [The Fabricator — Six steps for selecting the right die for press brakes (S. Benson)](https://www.thefabricator.com/thefabricator/article/bending/six-steps-for-selecting-the-right-die-for-press-brakes) : règle des 20 %. Consulté le 28 novembre 2026.

=== en
When you bend sheet, the outside stretches and the inside compresses. Between the two, the **neutral axis** keeps its length. The whole flat-pattern question is where it sits: that’s the **K-factor**. With it, CAD (SolidWorks, Inventor, Onshape, Fusion) computes a flat length that comes out right after bending. This guide gives the formulas, two worked examples (flat length and inside radius), the test-bend method and bend tables.

## Module 1 — Definitions

| Symbol | Quantity |
|---|---|
| T | Sheet thickness |
| R | Inside bend radius |
| A | Bend angle (**bent** angle, in degrees: 90° for a square bend) |
| K | K-factor = neutral axis position ÷ T (between 0 and 1) |
| BA | Bend allowance: length of the neutral axis in the bend |
| OSSB | Outside setback |
| BD | Bend deduction |

## Module 2 — The formulas

> [!FORMULA] **BA** = A × (π ÷ 180) × (R + K × T) · **OSSB** = tan(A ÷ 2) × (R + T) · **BD** = 2 × OSSB − BA

**Flat length** = sum of flanges measured outside (to the mold lines) − BD for each bend; or sum of straight sections + BA for each bend. SolidWorks Help describes these same relations and lets you choose the method per part or by table.

> [!EXAMPLE] **50 × 50 mm angle (outside dimensions), T = 2 mm, R = 2.56 mm, A = 90°, K = 0.44** (illustrative K; use yours).
> - BA = 1.5708 × (2.56 + 0.44 × 2) ≈ **5.40 mm**.
> - OSSB = tan 45° × (2.56 + 2) = **4.56 mm**.
> - BD = 2 × 4.56 − 5.40 ≈ **3.72 mm**.
> - Flat = 50 + 50 − 3.72 ≈ **96.28 mm**.

## Module 3 — Where does the inside radius come from?

In **air bending** on a press brake, the inside radius isn’t the punch radius: it forms according to the V opening. Steve Benson (The Fabricator) gives the “20 percent rule”: the inside radius is about **15 to 17%** of the V opening for cold-rolled steel, **20 to 22%** for 304 stainless and **9 to 11%** for 5052-H32 aluminum (start at the median, then adjust). See [[press-brake]].

> [!EXAMPLE] **16 mm V**: cold-rolled steel 16 × 0.16 ≈ **2.56 mm** (the R in the Module 2 example); 304 stainless 16 × 0.21 ≈ **3.36 mm**; 5052-H32 aluminum 16 × 0.10 ≈ **1.6 mm**. Same V, three radii, so three different flats.

> [!WARN] Entering a bend radius in CAD that isn’t the one the brake will produce gives a wrong flat, even with the right K-factor.

## Module 4 — Finding your real K-factor (test bend)

1. **Cut a strip** of known flat length L (measure it precisely), in the target grade and thickness.
2. **Bend to 90°** with production tooling.
3. **Measure** both flanges outside (to the intersection of the extended outer faces): a and b. Also measure the real inside radius R (radius gauge).
4. **Compute** BD = a + b − L.
5. **Compute** BA = 2 × OSSB − BD, with OSSB = tan 45° × (R + T) = R + T.
6. **Compute** K = (BA ÷ (A × π ÷ 180) − R) ÷ T.
7. **Enter** K (or BD directly) in CAD for that material + thickness + tooling combination, and note the source.

> [!EXAMPLE] **Test bend (made-up numbers)**: T = 3.0 mm, L = 100.0 mm, measured flanges a = 52.3 mm and b = 53.3 mm, measured R = 3.8 mm, A = 90°.
> - BD = 52.3 + 53.3 − 100.0 = **5.6 mm**; OSSB = 3.8 + 3.0 = 6.8 mm; BA = 2 × 6.8 − 5.6 = **8.0 mm**.
> - K = (8.0 ÷ 1.5708 − 3.8) ÷ 3.0 ≈ (5.09 − 3.8) ÷ 3.0 ≈ **0.43**. With real measurements, the number will be your brake’s.

## Module 5 — Bend tables

Rather than a single K-factor, most CAD accepts a **table** (thickness × radius × angle → BD or BA). It’s the most reliable method in production: each row comes from a real test bend. See [[solidworks-sheet-metal]] and [[inventor]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Confusing bent angle and included angle (180° − bent angle) | Wrong BA and BD | Use the **bent** angle in the formulas |
| Measuring flanges on the inside | Wrong BD | Measure outside, to the mold lines |
| One “generic” K-factor for every thickness | Flats drift | One test bend per material + thickness + V |
| Punch radius entered instead of formed radius | Wrong flat | Radius ≈ % of V (Module 3) or measured |
| Ignoring grain direction | Cracking, minimum radius not held | Bend across the grain when it matters |

## Checklist

- [ ] Bent angle (not included) in CAD
- [ ] Inside radius = radius formed by the chosen V
- [ ] K or BD from a test bend for that material, thickness and V
- [ ] Actual thickness measured (see [[sheet-gauges]])
- [ ] First part measured before the run

## FAQ

### What default K?
SolidWorks’ default K-factor is 0.5; it’s a software starting point, not a measurement. Do a test bend.

### K-factor or bend deduction?
Both describe the same reality. Deduction is more intuitive on the shop floor; K-factor carries over better to other angles.

## For Michaël to review

- Your real bend tables (material, thickness, V, BD).
- An example from a real test bend to replace the made-up one, and your real K (K = 0.44 is an illustration).

## Sources

- [SolidWorks Help — Bend Allowance and Bend Deduction](https://help.solidworks.com/2025/english/SolidWorks/sldworks/c_Bend_Allowance_and_Bend_Deduction.htm), consulted November 28, 2026.
- [SolidWorks Help — K-Factor](https://help.solidworks.com/2025/english/SolidWorks/sldworks/c_K_Factor.htm), consulted November 28, 2026.
- [SolidWorks Blog — Understanding Bend Allowance Options in SOLIDWORKS (Innova Systems)](https://blogs.solidworks.com/products/solidworks/understanding-bend-allowance-options-in-solidworks/): K, BA, BD definitions. Consulted November 28, 2026.
- [Bricsys — BricsCAD Mechanical Help, K-factor](https://help.bricsys.com/en-us/document/bricscad-mechanical/sheet-metal/k-factor?version=V25): BA and BD formulas, typical K 0.3–0.5. Consulted November 28, 2026.
- [The Fabricator — Six steps for selecting the right die for press brakes (S. Benson)](https://www.thefabricator.com/thefabricator/article/bending/six-steps-for-selecting-the-right-die-for-press-brakes): 20 percent rule. Consulted November 28, 2026.
