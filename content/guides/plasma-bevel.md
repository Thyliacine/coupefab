---
id: plasma-bevel
hub: process
order: 22
nav: Plasma biseau (chanfrein) | Plasma bevel cutting
kicker: Procédé · plasma avancé | Process · advanced plasma
level: avance
schema: HowTo
tags: bevel, plasma bevel, v bevel, a bevel, y bevel, k bevel, land, true bevel, bevel head, xpr, compensation, weld prep, rotating head
related: weld-prep, plasma-cutting, cut-charts, hypertherm-edge-phoenix
fr_slug: plasma-biseau-chanfrein
en_slug: plasma-bevel-cutting
fr_title: Découpe plasma en biseau : types de chanfreins, compensation et réglage
en_title: Plasma bevel cutting: bevel types, compensation and setup
fr_desc: V, A, Y et K : vocabulaire des chanfreins plasma, ordre de coupe, compensation d’angle et de talon (True Bevel), et méthode de réglage sur pièce test pour obtenir des chanfreins prêts à souder.
en_desc: V, A, Y and K: plasma bevel vocabulary, cut order, angle and land compensation (True Bevel), and a test-part tuning method for weld-ready bevels.
reviewed: 2026-11-28
---
=== fr
Une tête plasma **biseau** (rotative et inclinable) coupe les chanfreins de préparation de soudure en même temps que la pièce, au lieu de les meuler ou de les usiner après. Le gain est réel sur la plaque, à condition de maîtriser la **compensation** : quand on incline la torche, l’arc ne se comporte plus comme en coupe droite, et l’angle coupé n’est pas l’angle commandé. Ce guide donne le vocabulaire des biseaux, la géométrie à connaître, ce que contiennent les chartes de compensation de Hypertherm (*True Bevel*) et une méthode de réglage sur pièce test.

## Module 1 — Les types de biseaux

| Type | Description | Passes |
|---|---|---|
| **I** | Coupe droite (référence) | 1 |
| **V** | Chanfrein depuis le dessus, sans talon | 1 passe inclinée |
| **A** | Chanfrein vers le dessous | 1 passe inclinée |
| **Y** (*Y Top* : V avec talon) | Talon droit en bas + chanfrein en haut | 2 passes : talon (droit) puis V |
| **K** (double avec talon) | Chanfrein bas + talon + chanfrein haut | 3 passes |

Le livre blanc *True Bevel* de Hypertherm couvre les coupes **V, A et Y Top** ; pour le Y, ses tables supposent qu’on coupe **le talon d’abord, puis le biseau**, et précise que l’ordre change le résultat. Le signe de l’angle dépend de la convention de la commande : les tables Hypertherm notent le V en angle négatif et le A en angle positif. Le K n’est pas dans ces tables : son ordre et ses compensations se règlent avec le fabricant de la tête et le logiciel d’imbrication.

> [!NOTE] Selon Hypertherm, le V donne une arête proche de la coupe droite, avec une arête basse vive ; le A donne une arête plus rugueuse et un coin supérieur arrondi (gaz chauds soufflés sur l’arête), mais peut donner de meilleures arêtes à partir d’environ 38 mm.

## Module 2 — La géométrie à connaître

Pour une plaque d’épaisseur T coupée à un angle α :

> [!FORMULA]
> - **Épaisseur traversée** par l’arc = T ÷ cos α
> - **Décalage horizontal** du chanfrein (haut par rapport au bas) = profondeur du chanfrein × tan α
> - Pour un Y, profondeur du chanfrein = T − talon

> [!EXAMPLE] **Plaque de 20 mm, Y à 30°, talon de 30 % (6 mm)** (valeurs d’illustration).
> - Épaisseur traversée en biseau pleine épaisseur : 20 ÷ cos 30° ≈ **23,1 mm** : la vitesse et l’ampérage se choisissent comme pour une plaque plus épaisse.
> - Profondeur du chanfrein : 20 − 6 = 14 mm ; décalage en haut : 14 × tan 30° ≈ **8,1 mm**.
> - Si le talon mesuré fait 7 mm au lieu de 6, la passe biseau est trop « courte » de 1 mm en hauteur, soit environ 1 × tan 30° ≈ **0,58 mm** de position horizontale à corriger sur cette passe.
> - À 45° sur 12 mm, l’épaisseur traversée passe à 12 ÷ cos 45° ≈ 17 mm.

Ce calcul géométrique sert à comprendre l’ordre de grandeur d’une correction ; les valeurs de départ viennent de la charte.

## Module 3 — Ce que contiennent les chartes True Bevel

D’après le livre blanc de Hypertherm (systèmes HPRXD, acier doux) :

| Élément | Valeur documentée |
|---|---|
| Épaisseurs | 6 à 50 mm (80 A à 400 A) |
| Angles V et A | 15° à 45° |
| Angles Y Top | 22,5° à 45°, talon de 20 % à 50 % de l’épaisseur |
| Dégagement torche–plaque | 2,5 mm par défaut (plage 2 à 4 mm) |
| Sorties de la table | Compensation d’angle, kerf, hauteur de coupe, vitesse, tension d’arc, compensation de position |

- Plus de dégagement réduit les risques de collision, mais augmente la hauteur de coupe effective : arête moins belle et compensation d’angle plus forte.
- Sur les coupes A en tôle mince, la compensation peut monter jusqu’à **+10,3°** ; beaucoup de têtes ne s’inclinent pas au-delà de 45° à 48°. La table signale alors un angle « écrêté » : l’angle voulu peut être inatteignable.
- Prérequis : tête AC (inclinaison-rotation) ou ABXYZ (pivot virtuel), mécanique et équations de transformation **validées** avant d’utiliser les tables, longueur de pivot de torche (TPL) mesurée.

> [!WARN] Une compensation ne corrige pas une tête mal calibrée. Si le pivot ou la TPL sont faux, les erreurs changent avec l’angle et le réglage tourne en rond.

## Module 4 — Méthode de réglage

1. Valider la mécanique de la tête et la TPL (procédure du fabricant).
2. Choisir la charte biseau pour la matière, l’épaisseur, l’angle et le talon.
3. Couper une **pièce test** (carré) avec le chanfrein voulu sur chaque côté.
4. **Mesurer** l’angle (rapporteur d’angle ou gabarit) et le talon (pied à coulisse) sur plusieurs côtés.
5. Corriger d’abord l’**angle**, puis la **position** (talon), une variable à la fois.
6. Enregistrer la compensation dans la charte personnalisée de la commande ou du logiciel (voir [[pronest]] et [[hypertherm-edge-phoenix]]).
7. Valider sur une deuxième pièce test et documenter.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Programmer l’angle du dessin sans compensation | Angle et talon hors tolérance de la procédure de soudage | Partir de la charte, mesurer, compenser |
| Garder la vitesse de la coupe droite | Coupe incomplète ou scories | Choisir selon l’épaisseur traversée (T ÷ cos α) |
| Corriger angle et position en même temps | Réglage qui tourne en rond | Une variable à la fois |
| Monter le dégagement « pour être tranquille » | Arête dégradée, compensation plus forte | Revenir au dégagement de la charte |
| Oublier les règles de soudure | Chanfrein « beau » mais non conforme à la WPS | Voir [[weld-prep]] |

## Liste de vérification

- [ ] Tête biseau calibrée, TPL mesurée, sans jeu
- [ ] Consommables biseau conformes
- [ ] Dégagement et palpage adaptés à la torche inclinée
- [ ] Ordre des passes correct pour Y (talon puis biseau) et K
- [ ] Mesures et compensations notées dans la fiche de procédé

## FAQ

### Une table d’entrée de gamme peut-elle faire du biseau ?
Le biseau automatique demande une tête motorisée, une commande et un logiciel qui la gèrent ; c’est un équipement industriel. Le biseau manuel au guide reste possible pour de petites quantités.

### Quel logiciel pour programmer des biseaux ?
Les logiciels d’imbrication industriels (ProNest et équivalents) gèrent les attributs de biseau par arête et appliquent la compensation de position ; voir [[pronest]].

### Pourquoi mon A n’atteint-il pas 45° en tôle mince ?
La compensation demandée peut dépasser l’inclinaison maximale de la tête (souvent 45° à 48°). Il faut accepter un angle plus faible ou passer en V.

## À valider en atelier (Michaël)

- Les équipements biseau rencontrés chez les clients et les tolérances d’angle et de talon obtenues.
- Les valeurs de la charte sont celles du livre blanc Hypertherm (HPRXD) ; les compensations pour XPR et autres systèmes restent à confirmer.

## Sources

- [Hypertherm — True Bevel technology: bevel compensation cut charts (livre blanc, PDF)](https://www.hypertherm.com/globalassets/learn-about-cutting/articles/wp_807830r1.pdf), consulté le 28 novembre 2026.

=== en
A plasma **bevel** head (rotating and tilting) cuts weld-prep bevels at the same time as the part, instead of grinding or machining them afterwards. The gain on plate is real, as long as you handle **compensation**: once you tilt the torch, the arc no longer behaves like a straight cut, and the cut angle is not the commanded angle. This guide covers bevel vocabulary, the geometry to know, what Hypertherm’s *True Bevel* compensation charts contain, and a test-part tuning method.

## Module 1 — Bevel types

| Type | Description | Passes |
|---|---|---|
| **I** | Straight cut (reference) | 1 |
| **V** | Bevel from the top, no land | 1 tilted pass |
| **A** | Bevel toward the bottom | 1 tilted pass |
| **Y** (*Y Top*: V with land) | Straight land at the bottom + bevel on top | 2 passes: land (straight) then V |
| **K** (double with land) | Bottom bevel + land + top bevel | 3 passes |

Hypertherm’s *True Bevel* white paper covers **V, A and Y Top** cuts; for the Y, its tables assume **land first, then bevel**, and it notes that sequence changes the result. The angle sign depends on the controller’s convention: Hypertherm’s tables write V as a negative angle and A as a positive one. K is not in those tables: its order and compensations are set with the head builder and the nesting software.

> [!NOTE] Per Hypertherm, a V gives an edge close to a straight cut with a sharp bottom edge; an A gives a rougher edge and a rounded top corner (hot gas blown onto the edge), but may give better edges from about 38 mm up.

## Module 2 — The geometry to know

For plate thickness T cut at angle α:

> [!FORMULA]
> - **Thickness the arc crosses** = T ÷ cos α
> - **Horizontal offset** of the bevel (top versus bottom) = bevel depth × tan α
> - For a Y, bevel depth = T − land

> [!EXAMPLE] **20 mm plate, 30° Y, 30% land (6 mm)** (illustrative values).
> - Thickness crossed by a full-thickness bevel: 20 ÷ cos 30° ≈ **23.1 mm**: pick speed and amperage as for a thicker plate.
> - Bevel depth: 20 − 6 = 14 mm; top offset: 14 × tan 30° ≈ **8.1 mm**.
> - If the measured land is 7 mm instead of 6, the bevel pass is 1 mm “short” in height, roughly 1 × tan 30° ≈ **0.58 mm** of horizontal position to correct on that pass.
> - At 45° on 12 mm, the crossed thickness becomes 12 ÷ cos 45° ≈ 17 mm.

This geometry shows the size of a correction; starting values come from the chart.

## Module 3 — What True Bevel charts contain

From Hypertherm’s white paper (HPRXD systems, mild steel):

| Item | Documented value |
|---|---|
| Thicknesses | 6 to 50 mm (80 A to 400 A) |
| V and A angles | 15° to 45° |
| Y Top angles | 22.5° to 45°, land 20% to 50% of thickness |
| Torch-to-plate clearance | 2.5 mm default (2 to 4 mm range) |
| Table outputs | Angle compensation, kerf, cut height, speed, arc voltage, position compensation |

- More clearance lowers collision risk but raises effective cut height: worse edge and more angle compensation.
- On A cuts in thin plate, compensation can reach **+10.3°**; many heads can’t tilt past 45° to 48°. The table then flags the angle as “clipped”: the desired angle may be unreachable.
- Prerequisites: AC (tilt-rotate) or ABXYZ (virtual pivot) head, mechanics and transformation equations **validated** before using the tables, torch pivot length (TPL) measured.

> [!WARN] Compensation does not fix a badly calibrated head. If the pivot or TPL is wrong, errors change with angle and tuning goes in circles.

## Module 4 — Tuning method

1. Validate head mechanics and TPL (builder’s procedure).
2. Pick the bevel chart for material, thickness, angle and land.
3. Cut a **test part** (square) with the target bevel on each side.
4. **Measure** angle (protractor or gauge) and land (calipers) on several sides.
5. Correct **angle** first, then **position** (land), one variable at a time.
6. Save the compensation in the control’s or software’s custom chart (see [[pronest]] and [[hypertherm-edge-phoenix]]).
7. Validate on a second test part and document.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Programming the print angle without compensation | Angle and land outside the weld procedure | Start from the chart, measure, compensate |
| Keeping straight-cut speed | Incomplete cut or dross | Choose by crossed thickness (T ÷ cos α) |
| Correcting angle and position together | Tuning goes in circles | One variable at a time |
| Raising clearance “to be safe” | Worse edge, more compensation | Return to chart clearance |
| Forgetting weld rules | “Nice” bevel that fails the WPS | See [[weld-prep]] |

## Checklist

- [ ] Bevel head calibrated, TPL measured, no play
- [ ] Correct bevel consumables
- [ ] Clearance and sensing suited to the tilted torch
- [ ] Correct pass order for Y (land then bevel) and K
- [ ] Measurements and compensations recorded on the process sheet

## FAQ

### Can an entry-level table bevel?
Automatic bevelling needs a motorized head plus a control and software that drive it; that’s industrial equipment. Manual bevelling with a guide is still possible for small runs.

### What software programs bevels?
Industrial nesting software (ProNest and similar) handles per-edge bevel attributes and applies position compensation; see [[pronest]].

### Why won’t my A reach 45° in thin plate?
The required compensation can exceed the head’s maximum tilt (often 45° to 48°). Accept a smaller angle or switch to a V.

## For Michaël to review

- Bevel equipment at customers and the angle and land tolerances they get.
- Chart values are from Hypertherm’s white paper (HPRXD); compensations for XPR and other systems still need confirming.

## Sources

- [Hypertherm — True Bevel technology: bevel compensation cut charts (white paper, PDF)](https://www.hypertherm.com/globalassets/learn-about-cutting/articles/wp_807830r1.pdf), consulted November 28, 2026.
