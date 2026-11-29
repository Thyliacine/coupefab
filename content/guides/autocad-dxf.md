---
id: autocad-dxf
hub: software
group: cad
order: 20
mono: AC
nav: AutoCAD (DXF) | AutoCAD (DXF)
kicker: Logiciel · CAO 2D | Software · 2D CAD
level: debutant
schema: HowTo
tags: autocad, dxf, dwg, overkill, join, pedit, purge, audit, splines, insunits, layers, cleanup
related: dxf-best-practices, bricscad, sheetcam, nesting
fr_slug: autocad-nettoyer-dxf
en_slug: autocad-dxf-cleanup
fr_title: AutoCAD : nettoyer un dessin et exporter un DXF prêt pour la découpe CNC
en_title: AutoCAD: clean up a drawing and export a DXF ready for CNC cutting
fr_desc: Unités, calques, doublons (OVERKILL), contours fermés (JOIN, PEDIT), splines, PURGE et AUDIT, puis enregistrement en DXF : la routine AutoCAD pour un fichier que la FAO accepte du premier coup.
en_desc: Units, layers, duplicates (OVERKILL), closed contours (JOIN, PEDIT), splines, PURGE and AUDIT, then saving as DXF: the AutoCAD routine for a file CAM accepts the first time.
reviewed: 2026-11-28
---
=== fr
Les fichiers AutoCAD qu’on reçoit des clients sont faits pour être imprimés, pas pour être coupés : cotes, cartouche, hachures, blocs imbriqués, lignes en double et contours qui ne se ferment pas. La table plasma, le laser ou le jet d’eau, eux, coupent **chaque** entité du fichier. La routine tient en une dizaine de commandes ; elle prend cinq minutes et évite une tôle perdue. Les mêmes commandes existent presque toutes dans [[bricscad]].

## Module 1 — Travailler sur une copie, jamais sur l’original

Le dessin du client reste la référence. Copiez seulement les pièces à couper dans un nouveau dessin :

1. Sélectionnez la pièce et ses trous, `COPYCLIP` avec un point de base connu (un coin de la pièce).
2. Nouveau dessin à partir d’un gabarit vierge (mm ou po selon l’atelier), `PASTECLIP` au point 0,0.
3. Ou bien `WBLOCK` pour écrire la sélection dans un nouveau fichier en une seule étape.

> [!TIP] Coller la pièce au point 0,0 avec un coin bien choisi rend la suite plus simple : dans la FAO, l’origine du DXF tombe au même endroit que l’origine de la pièce.

## Module 2 — Unités et échelle : la première vérification

Un DXF ne garantit pas que la FAO lira la bonne unité. C’est l’erreur qui coûte le plus cher, parce qu’elle donne une pièce parfaite… 25,4 fois trop grande ou trop petite.

- `UNITS` affiche le format et l’unité d’insertion ; la variable `INSUNITS` vaut **1 pour les pouces** et **4 pour les millimètres** (0 = sans unité).
- Mesurez une cote **connue** du dessin avec `DIST`. C’est la seule preuve qui compte.

> [!EXAMPLE] **Un fichier « sans unité ».** Le dessin du client indique une plaque de 300 mm, mais `DIST` mesure 11,811. Le dessin a été fait en pouces (300 ÷ 25,4 = 11,811). Si la FAO de l’atelier travaille en mm : `SCALE`, point de base 0,0, facteur **25,4**, puis `INSUNITS` à 4. Remesurez : 300,000.

> [!WARN] Les dessins en pieds-pouces architecturaux (format `ARCHITECTURAL`) sont à vérifier deux fois : une cote affichée 1'-0" vaut 12 unités de dessin en pouces. Ne faites confiance qu’à `DIST` sur une cote connue.

## Module 3 — Isoler la géométrie de coupe

La FAO coupe tout ce qu’elle voit. Il ne doit rester que les contours à couper (et, sur un calque à part, la gravure).

- Effacez cotes, textes, hachures, cartouche, lignes d’axe, cadres de mise en page.
- `QSELECT` permet de sélectionner d’un coup tous les objets d’un type (toutes les cotes, toutes les hachures) ou d’un calque.
- `LAYISO` isole le calque des contours pour voir ce qui reste.

> [!TIP] Les lignes d’axe et les traits mixtes sont souvent sur le même calque que les contours dans les dessins de bureau d’études. Sélectionnez par **type de ligne** avec `QSELECT` pour les attraper.

## Module 4 — Blocs et 3D

- **Blocs** : une pièce insérée comme bloc arrive souvent comme un seul objet dans la FAO, ou pas du tout. `EXPLODE` décompose le bloc ; faites-le une fois, puis vérifiez. Ne décomposez pas les polylignes déjà propres : vous créeriez des segments séparés qu’il faudrait rejoindre.
- **Élévation et 3D** : tout doit être à Z = 0. `FLATTEN` (Express Tools) projette la géométrie en 2D et peut remettre épaisseur et élévation à zéro. Les Express Tools ne sont pas offerts dans AutoCAD LT : vérifiez alors l’élévation dans la palette Propriétés.

## Module 5 — Doublons : OVERKILL

Deux lignes superposées sont invisibles à l’écran, mais la torche passe deux fois : surchauffe, bord brûlé, perçage inutile. Autodesk le dit lui-même : des lignes superposées peuvent faire couper une machine de travers.

1. `OVERKILL`, sélectionnez tout.
2. Dans la boîte de dialogue, cochez au besoin **Ignorer** la couleur et le calque : par défaut, deux objets identiques sur des calques différents ne sont pas considérés comme des doublons.
3. Laissez **Combiner les objets colinéaires alignés bout à bout**.

> [!TIP] Notez le nombre d’objets avant et après (`QSELECT` → tout) : un gros écart veut dire que le fichier était sale, et qu’il faut regarder le reste de près.

## Module 6 — Fermer les contours

Sans contour fermé, la FAO ne sait pas ce qui est l’intérieur et l’extérieur : pas de compensation de kerf, pas d’entrée au bon endroit.

- `JOIN` : sélectionnez tous les segments d’un contour. Les lignes, arcs et polylignes **contigus et coplanaires** deviennent une seule polyligne.
- `PEDIT` → **Multiple** → **Joindre** : pratique pour joindre beaucoup de contours d’un coup, avec une distance de tolérance pour combler de petits jours.
- Vérification : sélectionnez la polyligne, palette Propriétés, **Fermé : Oui**.

> [!EXAMPLE] **Un contour qui refuse de se fermer.** `JOIN` donne deux polylignes au lieu d’une. Zoomez au point de jonction : il reste un jour de 0,02 mm, ou deux segments qui se croisent. `PEDIT` → Multiple → Joindre avec une distance de 0,05 mm règle le jour ; un croisement se corrige avec `TRIM` ou `FILLET` rayon 0.

> [!WARN] N’utilisez pas une grande distance de tolérance pour « forcer » la jonction : AutoCAD prolonge ou ajoute des segments, et la pièce change de forme.

## Module 7 — Splines

Beaucoup de FAO de découpe gèrent mal les splines : parcours saccadé, fichier lourd, ou splines ignorées.

- Une spline : `SPLINEDIT` → **Polyligne**, avec une précision de 0 à 99 (plus haut = plus fidèle, plus de segments).
- Plusieurs splines : `PEDIT` → Multiple → convertir en polylignes, avec la même précision.
- Si la FAO lit les arcs mais pas les splines, c’est souvent la solution la plus propre ; le soutien technique d’Autodesk décrit aussi l’enregistrement en DXF R12, qui change les splines en polylignes 3D, mais touche aussi le reste du dessin.

## Module 8 — Calques, PURGE et AUDIT

- **Calques par fonction** : COUPE, GRAVURE, PLI, avec des couleurs distinctes. Dans la FAO, une opération par calque.
- `PURGE` enlève les calques, blocs et styles inutilisés.
- `AUDIT` vérifie l’intégrité du dessin et corrige certaines erreurs (répondez Oui à « Corriger les erreurs détectées ? »).

## Module 9 — Enregistrer en DXF et contrôler

1. `SAVEAS`, type **DXF**, dans une version que votre FAO lit. En cas de doute, une version plus ancienne (2007, 2000) passe presque partout.
2. **Rouvrez** le DXF dans la FAO, ou au moins dans un autre visualiseur.
3. Mesurez une cote connue, comptez les contours fermés, regardez s’il reste des petits morceaux isolés.

## Erreurs fréquentes

| Erreur | Ce qu’on voit à la table |
|---|---|
| Lignes en double | Double passage, bord brûlé, perçage de trop |
| Petits jours entre segments | Contour ouvert, pas de compensation, pièce fausse |
| Dessin en pouces lu en mm (ou l’inverse) | Pièce 25,4 fois trop petite ou trop grande |
| Cotes ou cartouche laissés dans le fichier | Coupes fantômes sur la tôle |
| Splines très fines | Parcours saccadé, machine qui ralentit |
| Bloc non décomposé | Pièce absente ou impossible à sélectionner dans la FAO |

## Liste de vérification avant envoi

- [ ] Copie de travail, original intact
- [ ] Unités confirmées avec `DIST` sur une cote connue
- [ ] Rien d’autre que la géométrie de coupe (et la gravure sur son calque)
- [ ] `OVERKILL` lancé
- [ ] Contours fermés (Propriétés : Fermé = Oui)
- [ ] Splines converties si la FAO les gère mal
- [ ] Tout à Z = 0
- [ ] `PURGE` et `AUDIT`, puis DXF rouvert et vérifié

Voir aussi [[dxf-best-practices]].

## FAQ

### AutoCAD LT suffit-il ?
Pour nettoyer et exporter un DXF 2D, oui. `FLATTEN` fait partie des Express Tools, qui ne sont pas offerts dans LT : vérifiez alors l’élévation dans les propriétés.

### Pourquoi la FAO voit-elle ma pièce en plusieurs morceaux ?
Les segments ne sont pas joints. Lancez `JOIN`, puis vérifiez que chaque contour est une polyligne fermée.

### Quelle version de DXF choisir ?
Celle que votre FAO lit sans perte. Commencez par une version récente ; si la FAO refuse le fichier ou perd des arcs, essayez une version plus ancienne.

## À valider en atelier (Michaël)

- La version de DXF que la FAO de l’atelier préfère.
- L’unité attendue par la FAO (mm ou po) pour les fichiers venant des clients.

## Sources

- [Autodesk — OVERKILL (commande)](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-44B9ECFC-752C-4CC5-9DA3-84DBF3B17CA6.htm), consulté le 28 novembre 2026.
- [Autodesk — Purge and Overkill](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-DidYouKnow/files/GUID-5150F6AD-3FEC-4BA0-8905-5154ABBB6E9A.htm), consulté le 28 novembre 2026.
- [Autodesk — JOIN (commande)](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-4D2A28C3-3E7F-4830-BE6A-7C9907C95488.htm) et [PEDIT (commande)](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-LT/files/GUID-0C422AA9-23DD-4650-AD66-68E9D7989E3F.htm), consulté le 28 novembre 2026.
- [Autodesk — AUDIT (commande)](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-62DDB935-61B1-49DA-8238-3EF1CC45259B.htm), consulté le 28 novembre 2026.
- [Autodesk — INSUNITS (variable système)](https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-Core/files/GUID-A58A87BB-482B-4042-A00A-EEF55A2B4FD8.htm) et [FLATTEN (Express Tool)](https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-Core/files/GUID-84039380-7A83-4969-9465-73C6C8784C1E.htm), consulté le 28 novembre 2026.
- [Autodesk Support — How to convert splines to polylines in AutoCAD](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/How-to-convert-splines-to-polylines-in-AutoCAD.html), consulté le 28 novembre 2026.
- [Xometry — Preparing DXF files for laser or waterjet](https://www.xometry.com/resources/sheet/preparing-dxf-files/) : échelle 1:1, contours fermés, aucun doublon ni chevauchement, ni cartouche ni cotes. Consulté le 28 novembre 2026.
- [McNeel (Rhino) — Preparing files for laser and waterjet cutting](https://wiki.mcneel.com/rhino/exporttolaser) : convertir les splines en arcs et lignes ; chevauchements, interstices et doublons posent problème à la coupe. Consulté le 28 novembre 2026.

=== en
AutoCAD files from customers are made to be printed, not cut: dimensions, title block, hatching, nested blocks, duplicate lines and contours that don’t close. A plasma table, laser or waterjet cuts **every** entity in the file. The routine is about ten commands; it takes five minutes and saves a scrapped sheet. Almost all the same commands exist in [[bricscad]].

## Module 1 — Work on a copy, never the original

The customer drawing stays the reference. Copy only the parts to cut into a new drawing:

1. Select the part and its holes, `COPYCLIP` with a known base point (a corner of the part).
2. New drawing from a blank template (mm or in to suit the shop), `PASTECLIP` at 0,0.
3. Or use `WBLOCK` to write the selection to a new file in one step.

> [!TIP] Pasting the part at 0,0 on a well-chosen corner makes everything after easier: in CAM, the DXF origin lands where the part origin is.

## Module 2 — Units and scale: the first check

A DXF doesn’t guarantee CAM will read the right unit. It’s the most expensive mistake, because it gives a perfect part… 25.4 times too big or too small.

- `UNITS` shows the format and insertion unit; the `INSUNITS` variable is **1 for inches** and **4 for millimetres** (0 = unitless).
- Measure a **known** dimension on the drawing with `DIST`. That’s the only proof that counts.

> [!EXAMPLE] **A “unitless” file.** The customer drawing calls for a 300 mm plate, but `DIST` measures 11.811. It was drawn in inches (300 ÷ 25.4 = 11.811). If the shop’s CAM works in mm: `SCALE`, base point 0,0, factor **25.4**, then set `INSUNITS` to 4. Measure again: 300.000.

> [!WARN] Architectural feet-and-inches drawings (`ARCHITECTURAL` format) deserve a double check: a dimension shown as 1'-0" is 12 drawing units in inches. Trust only `DIST` on a known dimension.

## Module 3 — Isolate the cut geometry

CAM cuts everything it sees. Only the cut contours should remain (and engraving on its own layer).

- Delete dimensions, text, hatching, title block, centre lines, layout frames.
- `QSELECT` selects every object of a type (all dimensions, all hatches) or on a layer in one go.
- `LAYISO` isolates the contour layer so you can see what’s left.

> [!TIP] In engineering drawings, centre lines and dash-dot lines are often on the same layer as the contours. Select by **linetype** with `QSELECT` to catch them.

## Module 4 — Blocks and 3D

- **Blocks**: a part inserted as a block often arrives in CAM as a single object, or not at all. `EXPLODE` breaks the block apart; do it once, then check. Don’t explode polylines that are already clean: you’d create separate segments to rejoin.
- **Elevation and 3D**: everything must be at Z = 0. `FLATTEN` (Express Tools) projects geometry to 2D and can zero thickness and elevation. Express Tools aren’t available in AutoCAD LT: check elevation in the Properties palette instead.

## Module 5 — Duplicates: OVERKILL

Two overlapping lines are invisible on screen, but the torch passes twice: overheating, burnt edge, wasted pierce. Autodesk says so itself: overlapping lines can make machines cut improperly.

1. `OVERKILL`, select all.
2. In the dialog, tick **Ignore** colour and layer if needed: by default, two identical objects on different layers aren’t treated as duplicates.
3. Keep **Combine co-linear objects when aligned end to end**.

> [!TIP] Note the object count before and after (`QSELECT` → all): a big drop means the file was dirty and the rest deserves a close look.

## Module 6 — Close the contours

Without a closed contour, CAM can’t tell inside from outside: no kerf compensation, no lead-in in the right place.

- `JOIN`: select all the segments of a contour. **Contiguous, coplanar** lines, arcs and polylines become one polyline.
- `PEDIT` → **Multiple** → **Join**: handy for joining many contours at once, with a fuzz distance to bridge small gaps.
- Check: select the polyline, Properties palette, **Closed: Yes**.

> [!EXAMPLE] **A contour that won’t close.** `JOIN` gives two polylines instead of one. Zoom into the joint: there’s a 0.02 mm gap, or two segments that cross. `PEDIT` → Multiple → Join with a 0.05 mm fuzz distance fixes the gap; a crossing is fixed with `TRIM` or `FILLET` radius 0.

> [!WARN] Don’t use a large fuzz distance to “force” the join: AutoCAD extends or adds segments, and the part changes shape.

## Module 7 — Splines

Many cutting CAM packages handle splines poorly: jerky toolpaths, heavy files, or splines ignored.

- One spline: `SPLINEDIT` → **Polyline**, with a precision from 0 to 99 (higher = more faithful, more segments).
- Several splines: `PEDIT` → Multiple → convert to polylines, with the same precision.
- If CAM reads arcs but not splines, this is usually the cleanest fix; Autodesk support also describes saving as DXF R12, which turns splines into 3D polylines but affects the rest of the drawing too.

## Module 8 — Layers, PURGE and AUDIT

- **Layers by function**: CUT, ENGRAVE, BEND, with distinct colours. In CAM, one operation per layer.
- `PURGE` removes unused layers, blocks and styles.
- `AUDIT` checks drawing integrity and fixes some errors (answer Yes to “Fix any errors detected?”).

## Module 9 — Save as DXF and check

1. `SAVEAS`, type **DXF**, in a version your CAM reads. When in doubt, an older version (2007, 2000) works almost everywhere.
2. **Reopen** the DXF in CAM, or at least in another viewer.
3. Measure a known dimension, count the closed contours, look for small stray bits.

## Common mistakes

| Mistake | What you see at the table |
|---|---|
| Duplicate lines | Double pass, burnt edge, extra pierce |
| Small gaps between segments | Open contour, no compensation, wrong part |
| Inch drawing read as mm (or the reverse) | Part 25.4 times too small or too big |
| Dimensions or title block left in | Phantom cuts on the sheet |
| Very fine splines | Jerky path, machine slowing down |
| Block not exploded | Part missing or impossible to select in CAM |

## Checklist before sending

- [ ] Working copy, original untouched
- [ ] Units confirmed with `DIST` on a known dimension
- [ ] Nothing but cut geometry (and engraving on its layer)
- [ ] `OVERKILL` run
- [ ] Closed contours (Properties: Closed = Yes)
- [ ] Splines converted if CAM handles them poorly
- [ ] Everything at Z = 0
- [ ] `PURGE` and `AUDIT`, then DXF reopened and checked

See also [[dxf-best-practices]].

## FAQ

### Is AutoCAD LT enough?
For cleaning up and exporting a 2D DXF, yes. `FLATTEN` is part of the Express Tools, which LT doesn’t include: check elevation in Properties instead.

### Why does CAM see my part in several pieces?
The segments aren’t joined. Run `JOIN`, then check each contour is a closed polyline.

### Which DXF version should I choose?
The one your CAM reads without loss. Start with a recent version; if CAM rejects the file or loses arcs, try an older one.

## For Michaël to review

- The DXF version the shop’s CAM prefers.
- The unit the CAM expects (mm or in) for customer files.

## Sources

- [Autodesk — OVERKILL (command)](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-44B9ECFC-752C-4CC5-9DA3-84DBF3B17CA6.htm), accessed November 28, 2026.
- [Autodesk — Purge and Overkill](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-DidYouKnow/files/GUID-5150F6AD-3FEC-4BA0-8905-5154ABBB6E9A.htm), consulted November 28, 2026.
- [Autodesk — JOIN (command)](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-4D2A28C3-3E7F-4830-BE6A-7C9907C95488.htm) and [PEDIT (command)](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-LT/files/GUID-0C422AA9-23DD-4650-AD66-68E9D7989E3F.htm), consulted November 28, 2026.
- [Autodesk — AUDIT (command)](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-62DDB935-61B1-49DA-8238-3EF1CC45259B.htm), consulted November 28, 2026.
- [Autodesk — INSUNITS (system variable)](https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-Core/files/GUID-A58A87BB-482B-4042-A00A-EEF55A2B4FD8.htm) and [FLATTEN (Express Tool)](https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-Core/files/GUID-84039380-7A83-4969-9465-73C6C8784C1E.htm), consulted November 28, 2026.
- [Autodesk Support — How to convert splines to polylines in AutoCAD](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/How-to-convert-splines-to-polylines-in-AutoCAD.html), consulted November 28, 2026.
- [Xometry — Preparing DXF files for laser or waterjet](https://www.xometry.com/resources/sheet/preparing-dxf-files/): 1:1 scale, closed curves, no duplicate or overlapping entities, no title block or dimensions. Consulted November 28, 2026.
- [McNeel (Rhino) — Preparing files for laser and waterjet cutting](https://wiki.mcneel.com/rhino/exporttolaser): convert splines to arcs and lines; overlaps, gaps and duplicates cause cutting problems. Consulted November 28, 2026.
