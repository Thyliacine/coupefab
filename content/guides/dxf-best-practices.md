---
id: dxf-best-practices
hub: fundamentals
order: 10
nav: DXF : bonnes pratiques | DXF best practices
kicker: Fondamentaux · DAO/FAO | Fundamentals · CAD/CAM
level: debutant
schema: HowTo
tags: dxf, cad, cam, plasma, laser, waterjet, router, splines, layers, units
related: bricscad, autocad-dxf, solidworks-sheet-metal, sheetcam
fr_slug: dxf-bonnes-pratiques
en_slug: dxf-best-practices
fr_title: DXF pour la découpe : les règles qui évitent 90 % des problèmes
en_title: DXF for cutting: the rules that prevent 90% of problems
fr_desc: Unités, échelle 1:1, contours fermés, doublons, splines, calques, textes et petits détails : la liste de règles à suivre avant d’envoyer un DXF à un FAO ou à un sous-traitant de découpe.
en_desc: Units, 1:1 scale, closed contours, duplicates, splines, layers, text and tiny features: the rules to follow before sending a DXF to CAM or to a cutting job shop.
reviewed: 2026-11-28
---
=== fr
Le DXF (Drawing Exchange Format, défini par Autodesk) reste le format d’échange universel pour la découpe 2D. Il est simple… et donc facile à mal remplir. Que vous l’envoyiez à votre propre FAO ou à un atelier de découpe, ces règles évitent l’essentiel des allers-retours. Ce guide donne les dix règles, une démarche de contrôle, ce que coûtent les erreurs les plus courantes (exemples chiffrés) et la liste d’envoi à un atelier.

## Module 1 — Les 10 règles

| # | Règle | Pourquoi |
|---|---|---|
| 1 | Échelle **1:1**, unités déclarées (mm ou po) | Le DXF ne garantit pas que l’unité sera bien lue |
| 2 | Une pièce par fichier (ou une par calque, si convenu) | Évite les confusions de quantités |
| 3 | **Contours fermés** | Sans contour fermé, pas de compensation de kerf ni d’intérieur/extérieur |
| 4 | **Aucun doublon** | Deux traits superposés = deux passes |
| 5 | Arcs et cercles natifs plutôt que splines ou polylignes segmentées | Mouvements fluides, fichiers légers |
| 6 | Géométrie à **Z = 0**, pas de 3D | Les FAO 2D ignorent ou rejettent le reste |
| 7 | Rien d’autre que la géométrie de coupe | Cotes, cartouche, hachures = coupes fantômes |
| 8 | Calques par fonction (coupe, marquage, pli) | Une opération FAO par calque |
| 9 | Textes convertis en géométrie si on doit les couper | Une police absente chez le découpeur change tout |
| 10 | Détails réalisables par le procédé | Un trou plus petit que l’épaisseur ne sort pas propre au plasma |

## Module 2 — Liste de vérification du DXF

- [ ] **Rouvrir le DXF exporté** (pas le fichier source) dans un visualiseur ou le FAO.
- [ ] **Mesurer** une cote connue : la pièce est-elle à la bonne taille ?
- [ ] **Sélectionner tout** et compter les entités : un nombre anormal trahit des segments ou des doublons.
- [ ] **Vérifier la fermeture** : la plupart des FAO signalent les contours ouverts à l’import (SheetCam les affiche différemment).
- [ ] **Vérifier les calques** et leur nom.
- [ ] **Contrôler les petits détails** par rapport au procédé et à l’épaisseur.

## Module 3 — Ce que coûtent les erreurs

> [!EXAMPLE] **Trois erreurs, chiffrées** (vitesse de coupe d’illustration).
> - **Unités** : une patte de 4 po (101,6 mm) exportée sans unité est lue en millimètres : la FAO voit une pièce de **4 mm**, 25,4 fois trop petite.
> - **Doublon** : un contour de 600 mm dessiné deux fois, coupé à 2 500 mm/min, ajoute 600 ÷ 2 500 × 60 ≈ **14 s** et un second perçage par pièce ; la deuxième passe élargit aussi la saignée.
> - **Coin intérieur au routeur** : avec une fraise de 6,35 mm (1/4 po), le plus petit rayon intérieur possible est **3,175 mm**. Dessinez-le, ou ajoutez un dégagement « os de chien » pour qu’une pièce à angle vif s’emboîte.

## Module 4 — Petits détails et procédé

Chaque procédé a ses limites : plasma (saignée plus large, biseau, petits trous coniques), laser fibre (saignée fine, détails fins possibles), jet d’eau (conicité selon la vitesse), routeur (rayon d’outil dans les coins intérieurs). Les fabricants publient des recommandations ; en l’absence de données, testez sur un coupon. Voir [[plasma-cutting]], [[fiber-laser]], [[waterjet]] et [[cnc-router]].

> [!TIP] Au routeur, un coin intérieur vif est impossible : il aura au minimum le rayon de la fraise. Dessinez les coins intérieurs avec ce rayon, ou prévoyez un dégagement en « os de chien » (dogbone) pour les assemblages.

## Module 5 — Exporter depuis votre logiciel

- **BricsCAD** : [[bricscad]]
- **AutoCAD** : [[autocad-dxf]]
- **SolidWorks** : [[solidworks-sheet-metal]]
- **Inventor** : [[inventor]]
- **Onshape** : [[onshape]]
- **Fusion** : export DXF depuis une esquisse ou un déplié — voir [[fusion-cam]]

## Module 6 — Envoyer à un atelier de découpe

- [ ] DXF 1:1 + PDF coté de la pièce (le PDF fait foi pour les cotes critiques)
- [ ] Matière, grade, épaisseur et quantité dans le nom du fichier ou le courriel
- [ ] Côté visible ou sens de brossage indiqué
- [ ] Tolérances réellement nécessaires (pas « ±0 » partout)
- [ ] Pliage éventuel : déplié **et** pièce pliée, rayon et K-factor utilisés

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Fichier en pouces lu en millimètres | Pièce 25,4 fois trop petite | Déclarer les unités ; mesurer une cote connue à l’import |
| Cadre ou cote d’ensemble laissés | Un rectangle de plus coupé | Exporter seulement la géométrie de coupe |
| Splines en centaines de segments | Mouvement saccadé, coupe plus longue | Arcs natifs ; convertir les splines en arcs |
| Texte TrueType non converti | Police substituée ou texte absent | Convertir le texte en géométrie |
| Traits en double | Double passe, saignée élargie | Commande de suppression des doublons (OVERKILL ou équivalent) |

## FAQ

### Quelle version de DXF ?
La plus récente que le destinataire lit sans erreur. Une version ancienne (R12, par exemple) reste parfois demandée par de vieux logiciels, mais peut convertir ou perdre certaines entités.

### DXF ou DWG ?
Pour la découpe, DXF. Le DWG est natif à AutoCAD et moins universel en FAO.

## À valider en atelier (Michaël)

- Les limites de petits trous et de détails sur vos tables (diamètre minimal par épaisseur).
- La version de DXF demandée par vos clients et sous-traitants.

## Sources

- [Autodesk — DXF Reference](https://help.autodesk.com/view/OARX/2025/ENU/?guid=GUID-235B22E0-A567-4CF6-92D3-38A2306D73F3), consulté le 28 novembre 2026.
- [Aide BricsCAD — DXFOUT](https://help.bricsys.com/en-us/document/command-reference/d/dxfout-command?version=V26), consulté le 28 novembre 2026.
- [SheetCam LLC — Support Manuals](https://sheetcamshop.myshopify.com/pages/support), consulté le 28 novembre 2026.
- [Xometry — Preparing DXF files for laser or waterjet](https://www.xometry.com/resources/sheet/preparing-dxf-files/) : échelle 1:1, contours fermés, pas de doublons, ni cartouche ni cotes, règles de devinette des unités. Consulté le 28 novembre 2026.
- [OSH Cut — Preparing your drawing for laser cutting](https://www.oshcut.com/design-guide/dxf-for-laser-cutting) : seulement les contours de la pièce, sans cotes ni texte. Consulté le 28 novembre 2026.
- [McNeel (Rhino) — Preparing files for laser and waterjet cutting](https://wiki.mcneel.com/rhino/exporttolaser) : splines converties en arcs et lignes, doublons, rouvrir le fichier exporté. Consulté le 28 novembre 2026.
- [Autodesk — About saving drawings to previous drawing file formats](https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C36C0AF2-6925-4E7F-BDAD-F57897D837B2.htm) : objets convertis ou perdus en R12. Consulté le 28 novembre 2026.
- [Forum SheetCam — Open paths (réponse de Les Newell, SheetCam)](https://forum.sheetcam.com/t/open-paths/4827) : contours ouverts à l’import, tolérance de liaison. Consulté le 28 novembre 2026.
=== en
DXF (Drawing Exchange Format, defined by Autodesk) is still the universal exchange format for 2D cutting. It is simple… and therefore easy to fill badly. Whether it goes to your own CAM or to a cutting job shop, these rules prevent most back-and-forth. This guide gives the ten rules, a check procedure, what the most common mistakes cost (worked examples) and the checklist for sending to a shop.

## Module 1 — The 10 rules

| # | Rule | Why |
|---|---|---|
| 1 | **1:1** scale, units declared (mm or in) | DXF does not guarantee units are read correctly |
| 2 | One part per file (or one per layer, if agreed) | Avoids quantity mix-ups |
| 3 | **Closed contours** | No closed contour, no kerf compensation or inside/outside |
| 4 | **No duplicates** | Two overlapping lines = two passes |
| 5 | Native arcs and circles rather than splines or segmented polylines | Smooth motion, light files |
| 6 | Geometry at **Z = 0**, no 3D | 2D CAM ignores or rejects the rest |
| 7 | Nothing but cut geometry | Dimensions, title block, hatches = ghost cuts |
| 8 | Layers by function (cut, mark, bend) | One CAM operation per layer |
| 9 | Text exploded to geometry if it must be cut | A missing font at the job shop changes everything |
| 10 | Features the process can make | A hole smaller than the thickness will not come out clean on plasma |

## Module 2 — DXF checklist

- [ ] **Reopen the exported DXF** (not the source file) in a viewer or CAM.
- [ ] **Measure** a known dimension: is the part the right size?
- [ ] **Select all** and count entities: an odd count reveals segments or duplicates.
- [ ] **Check closure**: most CAM flags open contours on import (SheetCam displays them differently).
- [ ] **Check layers** and their names.
- [ ] **Check small features** against the process and thickness.

## Module 3 — What mistakes cost

> [!EXAMPLE] **Three mistakes, with numbers** (illustrative cut speed).
> - **Units**: a 4 in (101.6 mm) tab exported unitless is read as millimetres: CAM sees a **4 mm** part, 25.4 times too small.
> - **Duplicate**: a 600 mm contour drawn twice, cut at 2,500 mm/min (about 98 in/min), adds 600 ÷ 2,500 × 60 ≈ **14 s** and a second pierce per part; the second pass also widens the kerf.
> - **Router inside corner**: with a 1/4 in (6.35 mm) end mill, the smallest possible inside radius is **0.125 in (3.175 mm)**. Draw it, or add a “dogbone” relief so a square-cornered part fits.

## Module 4 — Small features and process

Every process has limits: plasma (wider kerf, bevel, tapered small holes), fiber laser (narrow kerf, fine detail possible), waterjet (taper depending on speed), router (tool radius in inside corners). Manufacturers publish guidance; without data, test on a coupon. See [[plasma-cutting]], [[fiber-laser]], [[waterjet]] and [[cnc-router]].

> [!TIP] On a router a sharp inside corner is impossible: it will have at least the cutter radius. Draw inside corners with that radius, or add “dogbone” reliefs for joinery.

## Module 5 — Exporting from your software

- **BricsCAD**: [[bricscad]]
- **AutoCAD**: [[autocad-dxf]]
- **SolidWorks**: [[solidworks-sheet-metal]]
- **Inventor**: [[inventor]]
- **Onshape**: [[onshape]]
- **Fusion**: DXF export from a sketch or flat pattern — see [[fusion-cam]]

## Module 6 — Sending to a cutting job shop

- [ ] 1:1 DXF + dimensioned PDF (the PDF governs critical dimensions)
- [ ] Material, grade, thickness and quantity in the file name or email
- [ ] Visible side or brushing direction stated
- [ ] Tolerances you really need (not “±0” everywhere)
- [ ] If bent: flat pattern **and** formed part, radius and K-factor used

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Inch file read as millimetres | Part 25.4 times too small | Declare units; measure a known dimension on import |
| Border or overall dimension left in | One extra rectangle cut | Export only cutting geometry |
| Splines as hundreds of segments | Jerky motion, longer cut | Native arcs; convert splines to arcs |
| TrueType text not converted | Substituted font or missing text | Convert text to geometry |
| Duplicate lines | Double pass, wider kerf | Delete-duplicates command (OVERKILL or equivalent) |

## FAQ

### Which DXF version?
The newest one the recipient reads without errors. An old version (R12, for example) is sometimes still requested by legacy software, but may convert or drop some entities.

### DXF or DWG?
For cutting, DXF. DWG is native to AutoCAD and less universal in CAM.

## For Michaël to review

- Small-hole and detail limits on your tables (minimum diameter per thickness).
- The DXF version your customers and subcontractors ask for.

## Sources

- [Autodesk — DXF Reference](https://help.autodesk.com/view/OARX/2025/ENU/?guid=GUID-235B22E0-A567-4CF6-92D3-38A2306D73F3), consulted November 28, 2026.
- [BricsCAD Help — DXFOUT](https://help.bricsys.com/en-us/document/command-reference/d/dxfout-command?version=V26), consulted November 28, 2026.
- [SheetCam LLC — Support Manuals](https://sheetcamshop.myshopify.com/pages/support), consulted November 28, 2026.
- [Xometry — Preparing DXF files for laser or waterjet](https://www.xometry.com/resources/sheet/preparing-dxf-files/): 1:1 scale, closed curves, no duplicates, no title block or dimensions, unit-guessing rules. Consulted November 28, 2026.
- [OSH Cut — Preparing your drawing for laser cutting](https://www.oshcut.com/design-guide/dxf-for-laser-cutting): part outlines only, no dimensions or text. Consulted November 28, 2026.
- [McNeel (Rhino) — Preparing files for laser and waterjet cutting](https://wiki.mcneel.com/rhino/exporttolaser): splines converted to arcs and lines, duplicates, reopen the exported file. Consulted November 28, 2026.
- [Autodesk — About saving drawings to previous drawing file formats](https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C36C0AF2-6925-4E7F-BDAD-F57897D837B2.htm): objects converted or lost in R12. Consulted November 28, 2026.
- [SheetCam forum — Open paths (answer by Les Newell, SheetCam)](https://forum.sheetcam.com/t/open-paths/4827): open contours on import, link tolerance. Consulted November 28, 2026.
