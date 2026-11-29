---
id: inventor
hub: software
group: cad
order: 30
mono: Iv
nav: Inventor | Inventor
kicker: Logiciel · CAO | Software · CAD
level: intermediaire
schema: HowTo
tags: inventor, sheet metal, unfold rule, k-factor, flat pattern, dxf, inventor cam, autodesk
related: solidworks-sheet-metal, bend-allowance, dxf-best-practices, fusion-cam
fr_slug: inventor-tolerie-cam
en_slug: inventor-sheet-metal-and-cam
fr_title: Autodesk Inventor : règles de tôlerie, déplié, DXF et Inventor CAM
en_title: Autodesk Inventor: sheet metal rules, flat pattern, DXF and Inventor CAM
fr_desc: Styles et règles de dépliage (facteur K, tableau de pliage), création du déplié, export de la face dépliée en DXF avec calques, et où se situe Inventor CAM par rapport à Fusion.
en_desc: Sheet metal styles and unfold rules (K-factor, bend table), creating the flat pattern, exporting the flat face to DXF with layers, and where Inventor CAM sits compared to Fusion.
reviewed: 2026-11-28
---
=== fr
Dans Inventor, une pièce de tôle tombe à la cote si deux choses sont justes : la **règle de tôlerie** (matière, épaisseur, rayon, dégagements) et la **règle de dépliage** (facteur K, tableau de pliage ou équation). Une fois ces règles réglées sur les valeurs de **votre** plieuse, chaque déplié et chaque DXF en profitent. Ce guide suit le chemin complet dans Inventor 2027 : règles, modélisation, déplié, export DXF avec les bons calques, puis la place d’Inventor CAM et d’Inventor Nesting.

## Module 1 — Les deux règles

| Règle | Où | Contenu |
|---|---|---|
| **Règle de tôlerie** | Gérer › Éditeur de styles et normes | Matière, épaisseur, règle de dépliage associée, jeu des refentes et onglets, rayon de pliage, dégagements de pli et de coin |
| **Règle de dépliage** | Même éditeur | Méthode : **linéaire** (facteur K), **tableau de pliage**, ou **équation** (compensation, déduction, allongement, facteur K) |

Pour la pièce active, **Tôlerie › Valeurs par défaut de la tôlerie** choisit la règle, la matière et la règle de dépliage, et permet de les modifier.

> [!NOTE] La règle Default livrée avec Inventor utilise la méthode linéaire ; vérifiez la valeur de facteur K dans votre gabarit (elle est souvent à 0,44). Le **facteur de spline** (0,5 par défaut) agit sur les contours elliptiques ou en spline et sur les plis non cylindriques.

> [!TIP] Créez une règle par combinaison matière / épaisseur / outillage et nommez-la clairement : « ACIER-2mm-R2-V16 ». Partez de la règle Default, cliquez **Nouveau**, puis entrez les valeurs mesurées par votre plieur. Voir [[bend-allowance]].

### Linéaire ou tableau de pliage ?

| Méthode | Quand | Limite |
|---|---|---|
| Linéaire (facteur K) | Un facteur K mesuré pour la matière et l’outillage | Même facteur pour tous les angles |
| Tableau de pliage | Valeurs mesurées par angle, par épaisseur et par rayon | Il faut les mesurer ; un **facteur K de secours** sert pour les angles absents du tableau |
| Équation | Vous avez une formule d’atelier | À documenter et à tester |

## Module 2 — Ce que change le facteur K

> [!EXAMPLE] **Cornière 50 × 50 mm (cotes extérieures), acier de 2 mm, rayon intérieur 2 mm, pli à 90°.**
> - Allongement de pli (BA) = (π ÷ 2) × (R + K × T).
> - Avec K = 0,44 : BA = 1,5708 × (2 + 0,88) = **4,524 mm**.
> - Recul extérieur (OSSB) = R + T = 4 mm. Déduction de pli = 2 × 4 − 4,524 = 3,476 mm.
> - Longueur à plat = 50 + 50 − 3,476 = **96,52 mm**.
> - Avec K = 0,33 : BA = 4,178 mm, longueur à plat = **96,18 mm**.
> Une différence de 0,34 mm par pli : sur une pièce à quatre plis, plus de 1 mm. C’est pourquoi la règle doit venir d’un pli d’essai mesuré, pas d’une valeur par défaut.

## Module 3 — Modéliser et déplier

1. Créer la pièce avec le gabarit **Tôlerie** (ou convertir une pièce en tôlerie).
2. Choisir la règle dans **Valeurs par défaut de la tôlerie**.
3. Construire avec les fonctions natives : **Face**, **Contour de face**, **Bord**, **Ourlet**, **Pli**, **Coin**, **Poinçon**.
4. Définir le **côté A** (A-Side) : la face « dessus », celle qui fixe le sens de poinçonnage.
5. **Créer le déplié** ; corriger les erreurs signalées.
6. Vérifier l’orientation, les dimensions extérieures et la position des lignes de pliage.

> [!WARN] Une pièce modélisée en volume puis « bricolée » en tôle (sans fonctions natives) peut donner un déplié faux, ou pas de déplié du tout. Modélisez la tôle comme de la tôle dès le départ.

## Module 4 — Exporter le DXF

1. Dans le navigateur, clic droit sur **Déplié** › **Enregistrer une copie sous**, type **DXF**.
2. Choisir la **version de DXF**. L’aide d’Autodesk note que la plupart des machines demandent du **R12**.
3. Onglet **Calques** : l’ampoule jaune exporte le calque, éteinte ne l’exporte pas. Calques distincts pour contour extérieur, contours intérieurs, lignes de pliage haut et bas, poinçons, gravures.
4. Onglet **Géométrie** : type (polyligne pour le contour extérieur, souvent demandé), tolérance, quadrant (beaucoup de machines veulent des X et Y positifs). Option **Couper les axes de pliage au contour** si une ligne de pliage traverse un trou.
5. **Enregistrer la configuration** sous un nom clair pour la réutiliser.
6. Ouvrir le DXF dans un visualiseur : échelle 1:1, contours fermés, calques comme prévu. Voir [[dxf-best-practices]].

> [!WARN] Les lignes de pliage sur le même calque que la coupe risquent d’être coupées au laser ou au plasma. Gardez-les sur leur calque, ou éteignez-les à l’export.

> [!TIP] Les **contours intérieurs** viennent des enlèvements de matière (découpe laser, plasma, jet d’eau), les **contours de fonctions** viennent des poinçons. Selon la machine (laser ou poinçonneuse), exportez-les sur des calques séparés.

## Module 5 — Inventor CAM et Inventor Nesting

- **Inventor CAM** (anciennement Inventor HSM) est intégré à Inventor : fraisage 2,5 à 5 axes, tournage, tour-fraiseur, et découpe 2D (jet d’eau, plasma, laser). La logique est proche de [[fusion-cam]] : configuration, opérations, simulation, post Autodesk. Il est offert seulement dans la **Product Design & Manufacturing Collection** (sous le nom Inventor CAM Ultimate).
- **Inventor Nesting** (aussi dans la collection) fait l’imbrication en forme réelle pour les pièces en tôle et en panneau. Voir [[nesting]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Règle Default laissée en place | Dépliés faux de quelques dixièmes par pli | Règle par matière, épaisseur, outillage |
| Côté A non défini | Poinçons et gravures du mauvais côté | Définir le côté A avant le déplié |
| Lignes de pliage sur le calque de coupe | Pièce coupée en morceaux | Calques séparés ou éteints |
| DXF dans une version trop récente | Fichier refusé par la machine | R12 si la machine l’exige |
| Pièce modélisée en volume | Déplié impossible | Fonctions de tôlerie natives |
| Contour extérieur en segments | FAO qui ne ferme pas le contour | Option polyligne |

## Liste de vérification

- [ ] Règle de tôlerie et règle de dépliage de l’atelier appliquées
- [ ] Facteur K ou tableau issu d’un pli d’essai mesuré
- [ ] Côté A défini
- [ ] Déplié sans erreur, dimensions vérifiées
- [ ] DXF : version, calques, polyligne, quadrant
- [ ] Configuration d’export enregistrée
- [ ] Contrôle 1:1 dans un visualiseur

## FAQ

### Inventor ou Fusion pour un petit atelier ?
Inventor est fort en grandes assemblées et en tôlerie de production ; Fusion est plus abordable et intègre la FAO dans le même environnement. Le choix dépend surtout de vos clients et des formats qu’ils envoient. Voir [[onshape]] et [[solidworks-sheet-metal]] pour d’autres options.

### Pourquoi mon déplié Inventor ne correspond-il pas à celui de mon fournisseur ?
Facteur K ou rayon différent. Demandez au plieur ses valeurs pour la matière, l’épaisseur et l’outillage, et mettez-les dans une règle.

## À valider en atelier (Michaël)

- Votre règle de dépliage et les calques DXF attendus par votre FAO.
- La valeur de facteur K de votre gabarit Inventor actuel.

## Sources

- [Autodesk — Aide Inventor 2027 : ajouter ou modifier une règle de dépliage](https://help.autodesk.com/cloudhelp/2027/ENU/Inventor-Help/files/GUID-4141CA32-0DCE-4806-AE73-EF9CD97B0206.htm), consulté le 28 novembre 2026.
- [Autodesk — Aide Inventor 2027 : modifier les règles par défaut de la tôlerie](https://help.autodesk.com/cloudhelp/2027/ENU/Inventor-Help/files/GUID-D1EBE010-86D3-49CC-88B3-522F9A0CCA3B.htm), consulté le 28 novembre 2026.
- [Autodesk — Aide Inventor 2027 : travailler avec le déplié (export DXF)](https://help.autodesk.com/cloudhelp/2027/ENU/Inventor-Help/files/GUID-772414ED-A283-4A02-878E-AD0A114F5BA3.htm), consulté le 28 novembre 2026.
- [Autodesk — Inventor CAM](https://www.autodesk.com/products/inventor-cam/overview), consulté le 28 novembre 2026.
- [Autodesk — Logiciels inclus dans la Product Design & Manufacturing Collection](https://www.autodesk.com/collections/product-design-manufacturing/included-software), consulté le 28 novembre 2026.
- [ARKANCE (revendeur Autodesk) — Inventor Sheet Metal k-Factor](https://ukcommunity.arkance.world/hc/en-us/articles/21548723428882-Inventor-Sheet-Metal-k-Factor-Sample-Bend-Tables-Instructions) : facteur K par défaut 0,44. Consulté le 28 novembre 2026.
- [The Fabricator — Sheet metal bending calculation basics](https://www.thefabricator.com/thefabricator/article/bending/sheet-metal-bending-calculation-basics) : tolérance de pliage, retrait extérieur, déduction. Consulté le 28 novembre 2026.

=== en
In Inventor, a sheet metal part comes out on size when two things are right: the **sheet metal rule** (material, thickness, radius, reliefs) and the **unfold rule** (K-factor, bend table or equation). Once those rules hold the values from **your** press brake, every flat pattern and every DXF benefits. This guide follows the full path in Inventor 2027: rules, modelling, flat pattern, DXF export with the right layers, then where Inventor CAM and Inventor Nesting fit.

## Module 1 — The two rules

| Rule | Where | Content |
|---|---|---|
| **Sheet metal rule** | Manage › Style and Standard Editor | Material, thickness, linked unfold rule, miter/rip/seam gap, bend radius, bend and corner reliefs |
| **Unfold rule** | Same editor | Method: **linear** (K-factor), **bend table**, or **equation** (compensation, deduction, allowance, K-factor) |

For the active part, **Sheet Metal › Sheet Metal Defaults** picks the rule, material and unfold rule, and lets you edit them.

> [!NOTE] The Default rule shipped with Inventor uses the linear method; check the K-factor in your template (it is often 0.44). The **spline factor** (0.5 by default) affects elliptical or spline profiles and non-cylindrical bends.

> [!TIP] Create one rule per material / thickness / tooling combination and name it clearly: “STEEL-2mm-R2-V16”. Start from the Default rule, click **New**, then enter the values your brake operator measured. See [[bend-allowance]].

### Linear or bend table?

| Method | When | Limit |
|---|---|---|
| Linear (K-factor) | A K-factor measured for the material and tooling | Same factor for every angle |
| Bend table | Values measured by angle, thickness and radius | You have to measure them; a **backup K-factor** covers angles not in the table |
| Equation | You have a shop formula | Document and test it |

## Module 2 — What the K-factor changes

> [!EXAMPLE] **50 × 50 mm angle (outside dimensions), 2 mm steel, 2 mm inside radius, 90° bend.**
> - Bend allowance (BA) = (π ÷ 2) × (R + K × T).
> - With K = 0.44: BA = 1.5708 × (2 + 0.88) = **4.524 mm**.
> - Outside setback (OSSB) = R + T = 4 mm. Bend deduction = 2 × 4 − 4.524 = 3.476 mm.
> - Flat length = 50 + 50 − 3.476 = **96.52 mm**.
> - With K = 0.33: BA = 4.178 mm, flat length = **96.18 mm**.
> A 0.34 mm difference per bend: on a four-bend part, over 1 mm. That is why the rule must come from a measured test bend, not a default value.

## Module 3 — Modelling and flattening

1. Create the part with the **Sheet Metal** template (or convert a part to sheet metal).
2. Pick the rule in **Sheet Metal Defaults**.
3. Build with native features: **Face**, **Contour Flange**, **Flange**, **Hem**, **Fold**, **Corner**, **Punch**.
4. Define the **A-Side**: the “up” face, which sets the punch direction.
5. **Create Flat Pattern**; fix any reported errors.
6. Check orientation, outside dimensions and bend line positions.

> [!WARN] A part modelled as a solid and then “hacked” into sheet metal (without native features) can give a wrong flat pattern, or none at all. Model sheet metal as sheet metal from the start.

## Module 4 — Exporting the DXF

1. In the browser, right-click **Flat Pattern** › **Save Copy As**, type **DXF**.
2. Pick the **DXF version**. Autodesk’s help notes most machine tools require **R12**.
3. **Layer** tab: the yellow bulb exports the layer, off means not exported. Separate layers for outer profile, inner profiles, bend up and down lines, punches, etching.
4. **Geometry** tab: type (polyline for the outer profile, often required), tolerance, quadrant (many machines want positive X and Y). **Trim Centerlines at Contour** if a bend line crosses a hole.
5. **Save Configuration** under a clear name to reuse it.
6. Open the DXF in a viewer: 1:1 scale, closed contours, layers as planned. See [[dxf-best-practices]].

> [!WARN] Bend lines on the same layer as the cut may be cut by the laser or plasma. Keep them on their own layer, or switch them off on export.

> [!TIP] **Inner profiles** come from cut features (laser, plasma, waterjet paths); **feature profiles** come from punches. Depending on the machine (laser or punch press), export them on separate layers.

## Module 5 — Inventor CAM and Inventor Nesting

- **Inventor CAM** (formerly Inventor HSM) runs inside Inventor: 2.5- to 5-axis milling, turning, mill-turn, and 2D cutting (waterjet, plasma, laser). The logic is close to [[fusion-cam]]: setup, operations, simulation, Autodesk posts. It is only available in the **Product Design & Manufacturing Collection** (as Inventor CAM Ultimate).
- **Inventor Nesting** (also in the collection) does true-shape nesting for sheet and panel parts. See [[nesting]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Default rule left in place | Flat patterns off by tenths per bend | Rule per material, thickness, tooling |
| A-Side not defined | Punches and etching on the wrong side | Define the A-Side before flattening |
| Bend lines on the cut layer | Part cut into pieces | Separate or switched-off layers |
| DXF in too recent a version | Machine rejects the file | R12 if the machine requires it |
| Part modelled as a solid | No flat pattern | Native sheet metal features |
| Outer profile in segments | CAM does not close the contour | Polyline option |

## Checklist

- [ ] Shop sheet metal rule and unfold rule applied
- [ ] K-factor or table from a measured test bend
- [ ] A-Side defined
- [ ] Flat pattern error-free, dimensions checked
- [ ] DXF: version, layers, polyline, quadrant
- [ ] Export configuration saved
- [ ] 1:1 check in a viewer

## FAQ

### Inventor or Fusion for a small shop?
Inventor is strong on large assemblies and production sheet metal; Fusion is more affordable and puts CAM in the same environment. The choice depends mostly on your customers and the formats they send. See [[onshape]] and [[solidworks-sheet-metal]] for other options.

### Why does my Inventor flat pattern differ from my supplier’s?
Different K-factor or radius. Ask the brake shop for its values for the material, thickness and tooling, and put them in a rule.

## For Michaël to review

- Your unfold rule and the DXF layers your CAM expects.
- The K-factor in your current Inventor template.

## Sources

- [Autodesk — Inventor 2027 Help: add or edit a sheet metal unfold rule](https://help.autodesk.com/cloudhelp/2027/ENU/Inventor-Help/files/GUID-4141CA32-0DCE-4806-AE73-EF9CD97B0206.htm), consulted November 28, 2026.
- [Autodesk — Inventor 2027 Help: change default rules for sheet metal parts](https://help.autodesk.com/cloudhelp/2027/ENU/Inventor-Help/files/GUID-D1EBE010-86D3-49CC-88B3-522F9A0CCA3B.htm), consulted November 28, 2026.
- [Autodesk — Inventor 2027 Help: work with flat patterns (DXF export)](https://help.autodesk.com/cloudhelp/2027/ENU/Inventor-Help/files/GUID-772414ED-A283-4A02-878E-AD0A114F5BA3.htm), consulted November 28, 2026.
- [Autodesk — Inventor CAM](https://www.autodesk.com/products/inventor-cam/overview), consulted November 28, 2026.
- [Autodesk — Software included in the Product Design & Manufacturing Collection](https://www.autodesk.com/collections/product-design-manufacturing/included-software), consulted November 28, 2026.
- [ARKANCE (Autodesk reseller) — Inventor Sheet Metal k-Factor](https://ukcommunity.arkance.world/hc/en-us/articles/21548723428882-Inventor-Sheet-Metal-k-Factor-Sample-Bend-Tables-Instructions): default K-factor 0.44. Consulted November 28, 2026.
- [The Fabricator — Sheet metal bending calculation basics](https://www.thefabricator.com/thefabricator/article/bending/sheet-metal-bending-calculation-basics): bend allowance, outside setback, bend deduction. Consulted November 28, 2026.
