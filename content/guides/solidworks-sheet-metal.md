---
id: solidworks-sheet-metal
hub: software
group: cad
order: 10
mono: SW
nav: SOLIDWORKS tôlerie | SOLIDWORKS sheet metal
kicker: Logiciel · CAO | Software · CAD
level: intermediaire
schema: HowTo
tags: solidworks, sheet metal, flat pattern, dxf, dwg, k-factor, bend table, bend deduction, base flange, bend lines, mapping
related: bend-allowance, dxf-best-practices, press-brake, solidworks-drawings-cam
fr_slug: solidworks-tolerie-dxf
en_slug: solidworks-sheet-metal-flat-pattern-dxf
fr_title: SOLIDWORKS tôlerie : paramètres de pliage, déplié et export DXF propre pour la découpe
en_title: SOLIDWORKS sheet metal: bend parameters, flat pattern and a clean DXF for cutting
fr_desc: Tôle de base, facteur K, tableau de pliage ou déduction, déplié, puis export DXF/DWG du déplié avec lignes de pliage sur leur propre calque : la démarche pour envoyer un fichier qui se coupe du premier coup.
en_desc: Base flange, K-factor, bend table or deduction, flat pattern, then DXF/DWG export of the flat pattern with bend lines on their own layer: the workflow to send a file that cuts right the first time.
reviewed: 2026-11-28
---
=== fr
SOLIDWORKS déplie n’importe quoi, mais il déplie avec les chiffres qu’on lui donne. Un déplié n’est juste que si les paramètres de pliage correspondent à l’atelier qui va plier, et le DXF n’est utile que s’il contient la bonne géométrie, sur les bons calques, à l’échelle 1:1. Ce guide couvre les paramètres de tôlerie, le calcul que fait SOLIDWORKS (avec un exemple chiffré), la modélisation, l’export DXF avec mappage des lignes de pliage et la vérification avant envoi.

## Module 1 — Paramètres de tôlerie

Dans la fonction **Tôle de base / languette** (*Base Flange/Tab*), ou dans les paramètres de la fonction Tôlerie :

| Paramètre | Ce qu’il faut y mettre |
|---|---|
| Épaisseur | L’épaisseur réelle (calibre converti en mm ou po ; voir [[sheet-gauges]]) |
| Rayon de pliage | Le rayon intérieur que **l’outillage de l’atelier** produit |
| Tolérance de pliage | Facteur K, tableau de pliage, valeur de tolérance ou de déduction |
| Dégagement de pliage | Rectangulaire, oblong ou déchirure selon la pièce |

> [!TIP] Demandez à votre plieur son **facteur K ou son tableau de déduction** pour la matière, l’épaisseur et l’ouverture de vé utilisées. Un facteur K générique donne un déplié approximatif. Voir [[bend-allowance]].

Les **gabarits de tôlerie** (*sheet metal gauge tables*) lient épaisseur, rayon et facteur K par matière, pour que tout le bureau utilise les mêmes valeurs. Une **pièce de départ** par matière et épaisseur, avec ces paramètres, évite de les ressaisir.

## Module 2 — Ce que calcule SOLIDWORKS

Avec un facteur K, SOLIDWORKS calcule la **tolérance de pliage** (longueur de la fibre neutre dans le pli) :

> [!FORMULA] BA = π × (R + K × T) × A ÷ 180 (R = rayon intérieur, T = épaisseur, A = angle de pli en degrés)

> [!EXAMPLE] **Équerre en acier de 2 mm, rayon intérieur 2 mm, pli à 90°, cotes extérieures 50 × 30 mm** (facteur K 0,44, valeur illustrative à remplacer par celle de l’atelier).
> - BA = π × (2 + 0,44 × 2) × 90 ÷ 180 = π × 2,88 ÷ 2 ≈ **4,52 mm**.
> - Recul extérieur = (R + T) × tan(A ÷ 2) = 4 × tan 45° = **4 mm**.
> - Parties droites : 50 − 4 = 46 mm et 30 − 4 = 26 mm.
> - Développé = 46 + 26 + 4,52 ≈ **76,52 mm**.
> - Vérification par la déduction : BD = 2 × 4 − 4,52 ≈ 3,48 mm ; 50 + 30 − 3,48 ≈ 76,52 mm.
> Avec K = 0,5, BA ≈ 4,71 mm et le développé ≈ 76,71 mm : 0,19 mm de plus par pli, assez pour sortir une pièce à plusieurs plis de sa tolérance.

## Module 3 — Modéliser pour la fabrication

- Plis de rayon constant, pas de trous trop près d’une ligne de pliage (règles dans [[sheet-metal-design]] et [[press-brake]]).
- Fonctions de tôlerie natives (Bord, Ourlet, Pli esquissé) plutôt que des volumes convertis.
- Vérifier que la pièce se **déplie** sans erreur (État déplié / Mise à plat).

## Module 4 — Exporter le déplié en DXF/DWG

1. Dans l’arbre de création, clic droit sur **État déplié** (*Flat Pattern*) → **Exporter en DXF/DWG**, ou Fichier → Enregistrer sous → DXF.
2. Dans le gestionnaire *Sortie DXF/DWG*, choisir **Tôlerie**.
3. Entités à exporter : **Géométrie**, et **Lignes de pliage** si le plieur les veut. Décocher Lignes de pliage pour un fichier de découpe seule.
4. Pour séparer les plis vers le haut et vers le bas : Options → *Mappage personnalisé SOLIDWORKS vers DXF/DWG* → Activer, puis assigner les entités « lignes de pliage – haut » et « – bas » à des calques distincts.
5. Vérifier l’aperçu, enregistrer.

> [!WARN] Depuis SOLIDWORKS 2022, les lignes de pliage ne vont plus automatiquement dans un calque BEND : sans mappage, elles peuvent arriver mélangées à la géométrie. Un logiciel de découpe risque alors de les couper. Créez un fichier de mappage et réutilisez-le.

## Module 5 — Vérifier le DXF avant de l’envoyer

- [ ] Unités et échelle 1:1 (mesurer une cote connue, par exemple le développé de 76,52 mm)
- [ ] Contours fermés, sans doublons
- [ ] Lignes de pliage sur leur propre calque (ou absentes)
- [ ] Pas de cotes, cartouche ni texte dans le fichier de découpe
- [ ] Gravures sur un calque séparé

Voir [[dxf-best-practices]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Facteur K par défaut | Pièce pliée hors cote | K ou tableau de l’atelier |
| Rayon modélisé ≠ rayon d’atelier | Longueurs de bord fausses | Rayon de l’outillage réel |
| Lignes de pliage non mappées | Coupées par erreur | Fichier de mappage |
| Export d’une vue de mise en plan à l’échelle | DXF pas à 1:1 | Export depuis la pièce |
| Volume converti au lieu de fonctions natives | Dépliage en erreur | Fonctions de tôlerie |

## FAQ

### Faut-il une mise en plan pour exporter le déplié ?
Non. L’export direct depuis la pièce suffit pour la découpe. La mise en plan reste utile pour le pliage (angles, sens, cotes) ; voir [[solidworks-drawings-cam]].

### Tableau de pliage ou facteur K ?
Un tableau mesuré par l’atelier, par matière, épaisseur et vé, est le plus juste. Le facteur K est un bon compromis s’il vient d’une pièce d’essai pliée et mesurée.

## À valider en atelier (Michaël)

- Votre facteur K ou tableau de pliage réel par matière et épaisseur.
- Le fichier de mappage DXF utilisé chez nous.

## Sources

- [SOLIDWORKS Help — Exporting sheet metal parts to DXF or DWG files](https://help.solidworks.com/2024/english/SolidWorks/sldworks/c_exporting_to_dxf_or_dwg_files.htm), consulté le 28 novembre 2026.
- [SOLIDWORKS Help — Bend allowance](https://help.solidworks.com/2024/english/SolidWorks/sldworks/c_Bend_Allowance.htm) : formule de tolérance de pliage et facteur K, consulté le 28 novembre 2026.
- [SendCutSend — Mapping bend lines in SOLIDWORKS (changement 2022)](https://sendcutsend.com/blog/how-to-map-bend-lines-into-layers-and-linetypes-in-solidworks/), consulté le 28 novembre 2026.
- [The Fabricator — Sheet metal bending calculation basics](https://www.thefabricator.com/thefabricator/article/bending/sheet-metal-bending-calculation-basics) : tolérance de pliage, retrait extérieur, déduction (source indépendante). Consulté le 28 novembre 2026.

=== en
SOLIDWORKS will flatten anything, but it flattens with the numbers you give it. A flat pattern is only right if the bend parameters match the shop that will bend it, and the DXF is only useful if it holds the right geometry, on the right layers, at 1:1. This guide covers sheet-metal parameters, the calculation SOLIDWORKS does (with a worked example), modelling, DXF export with bend-line mapping, and the check before sending.

## Module 1 — Sheet-metal parameters

In the **Base Flange/Tab** feature, or the Sheet-Metal feature parameters:

| Parameter | What to enter |
|---|---|
| Thickness | Actual thickness (gauge converted to mm or in; see [[sheet-gauges]]) |
| Bend radius | The inside radius **the shop’s tooling** produces |
| Bend allowance | K-factor, bend table, allowance or deduction value |
| Bend relief | Rectangular, obround or tear, depending on the part |

> [!TIP] Ask your brake operator for their **K-factor or deduction table** for the material, thickness and die opening used. A generic K-factor gives an approximate flat. See [[bend-allowance]].

**Sheet metal gauge tables** tie thickness, radius and K-factor together by material, so the whole office uses the same values. A **start part** per material and thickness, with those parameters, saves re-entering them.

## Module 2 — What SOLIDWORKS calculates

With a K-factor, SOLIDWORKS calculates the **bend allowance** (neutral-fibre length through the bend):

> [!FORMULA] BA = π × (R + K × T) × A ÷ 180 (R = inside radius, T = thickness, A = bend angle in degrees)

> [!EXAMPLE] **2 mm steel bracket, 2 mm inside radius, 90° bend, 50 × 30 mm outside dimensions** (K-factor 0.44, an illustrative value to replace with the shop’s).
> - BA = π × (2 + 0.44 × 2) × 90 ÷ 180 = π × 2.88 ÷ 2 ≈ **4.52 mm**.
> - Outside setback = (R + T) × tan(A ÷ 2) = 4 × tan 45° = **4 mm**.
> - Straight portions: 50 − 4 = 46 mm and 30 − 4 = 26 mm.
> - Flat length = 46 + 26 + 4.52 ≈ **76.52 mm**.
> - Check by deduction: BD = 2 × 4 − 4.52 ≈ 3.48 mm; 50 + 30 − 3.48 ≈ 76.52 mm.
> With K = 0.5, BA ≈ 4.71 mm and the flat ≈ 76.71 mm: 0.19 mm more per bend, enough to push a multi-bend part out of tolerance.

## Module 3 — Modelling for manufacture

- Constant bend radii, no holes too close to a bend line (rules in [[sheet-metal-design]] and [[press-brake]]).
- Native sheet-metal features (Edge Flange, Hem, Sketched Bend) rather than converted solids.
- Check the part **flattens** without errors (Flat Pattern).

## Module 4 — Exporting the flat pattern to DXF/DWG

1. In the FeatureManager tree, right-click **Flat Pattern** → **Export to DXF/DWG**, or File → Save As → DXF.
2. In the *DXF/DWG Output* PropertyManager, choose **Sheet metal**.
3. Entities to export: **Geometry**, plus **Bend lines** if the brake operator wants them. Untick Bend lines for a cut-only file.
4. To separate up and down bends: Options → *Custom Map SOLIDWORKS to DXF/DWG* → Enable, then assign “bend lines – up” and “– down” entities to separate layers.
5. Check the preview, save.

> [!WARN] Since SOLIDWORKS 2022, bend lines no longer go to a BEND layer automatically: without mapping, they can arrive mixed in with the geometry. Cutting software may then cut them. Build a map file and reuse it.

## Module 5 — Checking the DXF before sending

- [ ] Units and 1:1 scale (measure a known dimension, for example the 76.52 mm flat)
- [ ] Closed contours, no duplicates
- [ ] Bend lines on their own layer (or absent)
- [ ] No dimensions, title block or text in the cut file
- [ ] Engraving on a separate layer

See [[dxf-best-practices]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Default K-factor | Bent part out of size | The shop’s K or table |
| Modelled radius ≠ shop radius | Wrong flange lengths | Real tooling radius |
| Unmapped bend lines | Cut by mistake | Map file |
| Exporting a scaled drawing view | DXF not 1:1 | Export from the part |
| Converted solid instead of native features | Flattening errors | Sheet-metal features |

## FAQ

### Do I need a drawing to export the flat pattern?
No. Exporting straight from the part is enough for cutting. A drawing is still useful for bending (angles, direction, dimensions); see [[solidworks-drawings-cam]].

### Bend table or K-factor?
A table measured by the shop, by material, thickness and die, is the most accurate. A K-factor is a good compromise if it comes from a test piece bent and measured.

## For Michaël to review

- Your actual K-factor or bend table by material and thickness.
- The DXF map file we use.

## Sources

- [SOLIDWORKS Help — Exporting sheet metal parts to DXF or DWG files](https://help.solidworks.com/2024/english/SolidWorks/sldworks/c_exporting_to_dxf_or_dwg_files.htm), consulted November 28, 2026.
- [SOLIDWORKS Help — Bend allowance](https://help.solidworks.com/2024/english/SolidWorks/sldworks/c_Bend_Allowance.htm): bend allowance formula and K-factor, consulted November 28, 2026.
- [SendCutSend — Mapping bend lines in SOLIDWORKS (2022 change)](https://sendcutsend.com/blog/how-to-map-bend-lines-into-layers-and-linetypes-in-solidworks/), consulted November 28, 2026.
- [The Fabricator — Sheet metal bending calculation basics](https://www.thefabricator.com/thefabricator/article/bending/sheet-metal-bending-calculation-basics): bend allowance, outside setback, bend deduction (independent source). Consulted November 28, 2026.
