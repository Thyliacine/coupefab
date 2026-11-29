---
id: onshape
hub: software
group: cad
order: 40
mono: On
nav: Onshape | Onshape
kicker: Logiciel · CAO en ligne | Software · cloud CAD
level: debutant
schema: HowTo
tags: onshape, sheet metal, flat pattern, dxf, k-factor, bend allowance, bend deduction, bend relief, flange, hem, sheet metal table, cam studio, cloud cad, ptc
related: solidworks-sheet-metal, bend-allowance, dxf-best-practices, fusion-cam
fr_slug: onshape-tolerie-cam
en_slug: onshape-sheet-metal-cam
fr_title: Onshape : tôlerie, export DXF du déplié et CAM Studio
en_title: Onshape: sheet metal, flat pattern DXF export and CAM Studio
fr_desc: Modèle de tôlerie avec facteur K, vue dépliée et tableau de pliage, export DXF/DWG du déplié, puis ce que couvre CAM Studio selon le forfait Onshape.
en_desc: Sheet metal model with K-factor, flat view and bend table, DXF/DWG export of the flat pattern, then what CAM Studio covers depending on the Onshape plan.
reviewed: 2026-11-28
---
=== fr
Onshape est une CAO entièrement dans le navigateur : pas d’installation, historique des versions intégré, partage par lien. Sa tôlerie est simple, et le **déplié est toujours à jour**, affiché à côté du modèle 3D. Pour l’atelier, tout se joue sur trois choses : des réglages de pliage qui correspondent à la plieuse, un déplié vérifié, et un DXF propre pour la table de découpe.

## Module 1 — Ce qu’il faut savoir avant de commencer

| Forfait (vérifié le 28 novembre 2026) | Pour l’atelier |
|---|---|
| **Free** | Usage **non commercial** seulement ; tous les documents sont **publics** |
| **Standard** (1 500 $ US par utilisateur par an) | Usage commercial, stockage privé |
| **Professional** (2 500 $ US par utilisateur par an) | Ajoute la gestion des données, les révisions et **CAM Studio** |
| **Enterprise** | Grandes équipes |

> [!WARN] Ne mettez pas les pièces d’un client dans un compte Free : les documents y sont publics.

## Module 2 — Créer le modèle de tôlerie

La fonction **Modèle de tôlerie** (Sheet metal model) crée la tôle à partir d’une esquisse ou **convertit** un solide existant. En conversion, on choisit les arêtes qui deviennent des plis ; les autres deviennent des **déchirures** (rips), c’est-à-dire des coins ouverts.

Réglages de base :

- **Épaisseur** et sens de l’épaisseur (vers l’intérieur ou l’extérieur de l’esquisse) ;
- **Rayon de pliage** intérieur ;
- **Calcul des plis** : **facteur K** (par défaut), **tolérance de pliage** (bend allowance) ou **déduction de pliage** (bend deduction) ;
- **Facteur K par défaut** : **0,45** ; facteur K des parois roulées : 0,5 ;
- **Dégagement de coin** et **dégagement de pli** (bend relief) : la petite entaille là où un pli rencontre un bord libre.

Ensuite : **Bride** (Flange) avec alignement intérieur, extérieur ou milieu, **Ourlet** (Hem), **Pli** (Bend) sur une ligne, **Onglet** (Tab).

> [!TIP] Le 0,45 d’Onshape est une valeur générique. Entrez le facteur K mesuré sur **votre** plieuse, pour votre matière et votre outillage : voir [[bend-allowance]]. Gardez un document modèle par matière et épaisseur, avec ces réglages déjà entrés.

> [!WARN] Vérifiez l’**alignement de la bride** (intérieur, extérieur, milieu). C’est lui qui décide si la cote de 50 mm est la cote extérieure ou intérieure de la pièce pliée. Confirmez avec le plieur quelles cotes il mesure.

## Module 3 — Le déplié et le tableau de tôlerie

Le panneau **Tableau de tôlerie et vue dépliée** affiche le déplié à côté du modèle, et deux tableaux : les **plis** (angle, rayon, valeur de calcul) et les jonctions. Ce qu’on sélectionne dans le tableau est surligné dans le déplié et dans le modèle. Chaque pli peut être modifié directement dans le tableau, par exemple pour lui donner une autre valeur de K ou de déduction.

> [!EXAMPLE] **Vérifier un déplié à la main.** Cornière en acier de 2 mm, rayon intérieur 2 mm, pli à 90°, facteur K 0,45, ailes de 50 et 30 mm (cotes extérieures).
> - Tolérance de pliage : BA = (π × 90 ÷ 180) × (R + K × T) = 1,5708 × (2 + 0,9) ≈ 4,56 mm.
> - Recul extérieur par pli : R + T = 4 mm.
> - Longueur à plat = (50 − 4) + (30 − 4) + 4,56 ≈ **76,56 mm**.
> Mesurez la longueur du déplié dans Onshape : elle doit tomber sur ce chiffre. Sinon, vérifiez l’alignement des brides et le facteur K du tableau.

## Module 4 — Exporter le DXF du déplié

1. Ouvrez le tableau de tôlerie et la vue dépliée.
2. **Clic droit sur le déplié** → exporter en **DXF** ou **DWG**.
3. Vous pouvez inclure les esquisses faites sur le déplié (gravure, repères).
4. Pour plusieurs pièces, une **mise en plan** de la vue dépliée à l’échelle 1:1 peut aussi être exportée en DXF.

À la réception, dans la FAO ou un visualiseur :

- [ ] Une cote connue mesurée : bonnes unités, échelle 1:1
- [ ] **Lignes de pliage** sur un calque à part (ou absentes) : elles ne doivent pas être coupées
- [ ] Contours fermés, pas de doublons
- [ ] Sens de pliage (haut ou bas) indiqué au plieur

Voir [[dxf-best-practices]].

> [!TIP] Nommez le fichier avec la matière, l’épaisseur et la révision (par exemple « support-A_acier-2mm_rev3.dxf »). Onshape garde l’historique ; votre dossier de découpe, non.

## Module 5 — Dessiner pour la plieuse

- **Longueur minimale d’aile** : la tôle doit porter sur la vé. Une aile trop courte glisse dans la matrice.
- **Trous trop près d’un pli** : ils se déforment. Éloignez-les ou faites-les après le pliage.
- **Dégagements** : sans dégagement, la tôle se déchire ou bombe au coin.
- **Ordre de pliage** : une pièce en U profond peut toucher l’outil. Vérifiez avec le plieur.

Les règles de détail sont dans [[sheet-metal-design]] et [[press-brake]].

## Module 6 — CAM Studio

CAM Studio est la FAO intégrée d’Onshape, incluse dans les forfaits **Professional** et **Enterprise** (pas Standard ni Free). Il fait de l’usinage **2,5 et 3 axes**, avec des stratégies adaptatives. Le multiaxe est annoncé sous le nom **CAM Studio Advanced**, offre séparée (liste d’attente au 28 novembre 2026).

Comme dans [[fusion-cam]], la FAO est associative : le parcours suit les modifications du modèle, et les parcours sont versionnés avec la CAO.

> [!NOTE] Pour la découpe plasma, laser ou jet d’eau, on n’utilise pas CAM Studio : on exporte le DXF du déplié vers la FAO de découpe ([[sheetcam]], [[nesting]]).

## Erreurs fréquentes

| Erreur | Ce qu’on voit au pliage | Correction |
|---|---|---|
| Facteur K par défaut gardé | Pièce pliée trop longue ou trop courte | Facteur K de l’atelier |
| Mauvais alignement de bride | Cotes intérieures et extérieures mélangées | Vérifier l’alignement |
| Lignes de pliage coupées | Pièce découpée en morceaux | Calque à part ou supprimer |
| Pas de dégagement | Coin déchiré | Dégagement de pli |
| Documents clients dans Free | Documents publics | Forfait payant |

## Liste de vérification

- [ ] Facteur K et rayon de l’atelier (ou tableau de pliage)
- [ ] Alignement des brides vérifié
- [ ] Longueur du déplié vérifiée (au moins une fois à la main)
- [ ] DXF : unités, échelle 1:1, lignes de pliage séparées, contours fermés
- [ ] Sens de pliage et révision indiqués

## FAQ

### La version gratuite d’Onshape convient-elle à un atelier ?
Non pour des pièces de clients : le forfait Free est réservé à l’usage non commercial et rend les documents publics.

### Facteur K, tolérance ou déduction : lequel choisir ?
Celui que votre plieur peut vous donner. Si l’atelier a un tableau de déductions par épaisseur et vé, utilisez la déduction ; sinon, un facteur K mesuré.

### Onshape gère-t-il les plis à petit rayon dans l’acier épais ?
Le logiciel calcule ce que vous lui donnez. C’est la plieuse et l’outillage qui décident du rayon réel : demandez-le avant de dessiner.

## À valider en atelier (Michaël)

- Retour sur l’export DXF d’Onshape dans votre FAO (calques, unités).
- Les facteurs K de l’atelier par matière et épaisseur.

## Sources

- [Onshape — Sheet Metal Model (aide)](https://cad.onshape.com/help/Content/PartStudio/sheet_metal_model.htm), consulté le 28 novembre 2026.
- [Onshape — Sheet Metal Table and Flat View](https://cad.onshape.com/help/Content/PartStudio/sheet_metal_table.htm).
- [Onshape — Sheet Metal Flange](https://cad.onshape.com/help/Content/PartStudio/sheet_metal_flange.htm) et [Bend Relief](https://cad.onshape.com/help/Content/PartStudio/sheet_metal_bend_relief.htm).
- [Onshape — CAM Studio](https://www.onshape.com/en/features/cam-studio).
- [Onshape — Forfaits et tarifs](https://www.onshape.com/en/pricing).

=== en
Onshape is CAD that runs entirely in the browser: no install, built-in version history, link sharing. Its sheet metal is simple, and the **flat pattern is always up to date**, shown next to the 3D model. For the shop it comes down to three things: bend settings that match the press brake, a checked flat pattern, and a clean DXF for the cutting table.

## Module 1 — What to know before you start

| Plan (checked November 28, 2026) | For the shop |
|---|---|
| **Free** | **Non-commercial** use only; all documents are **public** |
| **Standard** (US$1,500 per user per year) | Commercial use, private storage |
| **Professional** (US$2,500 per user per year) | Adds data management, releases and **CAM Studio** |
| **Enterprise** | Large teams |

> [!WARN] Don’t put customer parts in a Free account: documents there are public.

## Module 2 — Create the sheet metal model

The **Sheet metal model** feature creates sheet from a sketch or **converts** an existing solid. When converting, you choose the edges that become bends; the others become **rips**, i.e. open corners.

Basic settings:

- **Thickness** and its direction (inside or outside the sketch);
- Inside **bend radius**;
- **Bend calculation**: **K factor** (default), **bend allowance** or **bend deduction**;
- **Default K factor**: **0.45**; rolled-wall K factor: 0.5;
- **Corner relief** and **bend relief**: the small cut where a bend meets a free edge.

Then: **Flange** with inner, outer or middle alignment, **Hem**, **Bend** on a line, **Tab**.

> [!TIP] Onshape’s 0.45 is a generic value. Enter the K factor measured on **your** press brake, for your material and tooling: see [[bend-allowance]]. Keep a template document per material and thickness with these settings already in.

> [!WARN] Check **flange alignment** (inner, outer, middle). It decides whether the 50 mm dimension is the outside or inside size of the bent part. Confirm with the brake operator which dimensions they measure.

## Module 3 — The flat pattern and the sheet metal table

The **Sheet metal table and flat view** panel shows the flat pattern next to the model, plus two tables: **bends** (angle, radius, calculation value) and joints. What you select in the table is highlighted in the flat and in the model. Each bend can be edited right in the table, for example to give it a different K or deduction.

> [!EXAMPLE] **Check a flat pattern by hand.** 2 mm steel angle, 2 mm inside radius, 90° bend, K factor 0.45, legs 50 and 30 mm (outside dimensions).
> - Bend allowance: BA = (π × 90 ÷ 180) × (R + K × T) = 1.5708 × (2 + 0.9) ≈ 4.56 mm.
> - Outside setback per bend: R + T = 4 mm.
> - Flat length = (50 − 4) + (30 − 4) + 4.56 ≈ **76.56 mm**.
> Measure the flat length in Onshape: it should land on that number. If not, check flange alignment and the K factor in the table.

## Module 4 — Export the flat pattern DXF

1. Open the sheet metal table and flat view.
2. **Right-click the flat pattern** → export as **DXF** or **DWG**.
3. You can include sketches made on the flat (engraving, reference marks).
4. For several parts, a 1:1 **drawing** of the flat view can also be exported to DXF.

On arrival, in CAM or a viewer:

- [ ] One known dimension measured: right units, 1:1 scale
- [ ] **Bend lines** on their own layer (or absent): they must not be cut
- [ ] Closed contours, no duplicates
- [ ] Bend direction (up or down) given to the brake operator

See [[dxf-best-practices]].

> [!TIP] Name the file with material, thickness and revision (e.g. “bracket-A_steel-2mm_rev3.dxf”). Onshape keeps history; your cutting folder doesn’t.

## Module 5 — Design for the press brake

- **Minimum flange length**: the sheet has to bear on the V. A flange that’s too short slips into the die.
- **Holes too close to a bend**: they distort. Move them away or make them after bending.
- **Reliefs**: without relief, the sheet tears or bulges at the corner.
- **Bend order**: a deep U part can hit the tooling. Check with the brake operator.

Detailed rules are in [[sheet-metal-design]] and [[press-brake]].

## Module 6 — CAM Studio

CAM Studio is Onshape’s built-in CAM, included with **Professional** and **Enterprise** plans (not Standard or Free). It does **2.5- and 3-axis** machining with adaptive strategies. Multi-axis is announced as **CAM Studio Advanced**, a separate offer (waitlist as of November 28, 2026).

As in [[fusion-cam]], CAM is associative: toolpaths follow model changes and are versioned with the CAD.

> [!NOTE] For plasma, laser or waterjet cutting you don’t use CAM Studio: export the flat pattern DXF to cutting CAM ([[sheetcam]], [[nesting]]).

## Common mistakes

| Mistake | What you see at the brake | Fix |
|---|---|---|
| Default K factor kept | Bent part too long or short | Shop K factor |
| Wrong flange alignment | Inside and outside sizes mixed up | Check alignment |
| Bend lines cut | Part cut into pieces | Separate layer or delete |
| No relief | Torn corner | Bend relief |
| Customer documents in Free | Public documents | Paid plan |

## Checklist

- [ ] Shop K factor and radius (or bend table)
- [ ] Flange alignment checked
- [ ] Flat length checked (at least once by hand)
- [ ] DXF: units, 1:1 scale, bend lines separate, closed contours
- [ ] Bend direction and revision noted

## FAQ

### Is the free version of Onshape OK for a shop?
Not for customer parts: the Free plan is for non-commercial use only and makes documents public.

### K factor, allowance or deduction: which one?
Whichever your brake operator can give you. If the shop has a deduction table by thickness and V, use deduction; otherwise a measured K factor.

### Does Onshape handle tight bends in thick steel?
The software calculates what you give it. The press brake and tooling decide the real radius: ask before you design.

## For Michaël to review

- Feedback on Onshape DXF export in your CAM (layers, units).
- The shop’s K factors by material and thickness.

## Sources

- [Onshape — Sheet Metal Model (help)](https://cad.onshape.com/help/Content/PartStudio/sheet_metal_model.htm), accessed November 28, 2026.
- [Onshape — Sheet Metal Table and Flat View](https://cad.onshape.com/help/Content/PartStudio/sheet_metal_table.htm).
- [Onshape — Sheet Metal Flange](https://cad.onshape.com/help/Content/PartStudio/sheet_metal_flange.htm) and [Bend Relief](https://cad.onshape.com/help/Content/PartStudio/sheet_metal_bend_relief.htm).
- [Onshape — CAM Studio](https://www.onshape.com/en/features/cam-studio).
- [Onshape — Plans and pricing](https://www.onshape.com/en/pricing).
