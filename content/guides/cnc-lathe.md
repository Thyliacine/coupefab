---
id: cnc-lathe
hub: process
order: 6
nav: Tour CNC | CNC lathe
kicker: Procédé · usinage | Process · machining
level: intermediaire
schema: Article
tags: lathe, turning, css, g96, g97, insert, chuck, threading, mastercam lathe, tool nose radius
related: mastercam-posts-lathe, gcode, feeds-speeds, work-offsets
fr_slug: tour-cnc
en_slug: cnc-lathe
fr_title: Tour CNC : vitesse de coupe constante, plaquettes, correcteurs et filetage
en_title: CNC lathe: constant surface speed, inserts, offsets and threading
fr_desc: Les bases du tournage CNC : G96/G97 et limite de régime, mode diamètre, correcteurs d’outil, rayon de bec, choix des plaquettes, mors et filetage, avec les pièges qui coûtent cher.
en_desc: CNC turning basics: G96/G97 and spindle limit, diameter mode, tool offsets, nose radius, insert choice, jaws and threading, with the costly traps.
reviewed: 2026-11-28
---
=== fr
Sur un tour, c’est la pièce qui tourne et l’outil qui se déplace en X (diamètre) et Z (longueur). La programmation suit le plan **G18** (XZ), avec ses propres réflexes : vitesse de coupe constante et limite de régime, mode diamètre, rayon de bec, correcteurs d’usure. Ce guide reprend ces points dans l’ordre où ils comptent au réglage, avec les calculs qui évitent les mauvaises surprises.

## Module 1 — G96, G97 et la limite de régime

- **G96** : vitesse de coupe constante (CSS). La broche accélère quand le diamètre diminue, pour garder la même Vc.
- **G97** : régime constant en tr/min (filetage, perçage au centre).
- **Limite de régime** (souvent `G50 S…` sur les commandes de type Fanuc, `G96 … D…` sur LinuxCNC) : **obligatoire** avec G96, sinon la broche monte au maximum quand l’outil approche du centre.

> [!FORMULA] n (tr/min) = 1 000 × Vc ÷ (π × D)

> [!EXAMPLE] **Dressage d’une face de Ø 80 mm à Vc = 200 m/min.**
> - Ø 80 : 1 000 × 200 ÷ (π × 80) ≈ **796 tr/min**.
> - Ø 10 : ≈ **6 366 tr/min**.
> - Ø 2 : ≈ **31 831 tr/min**, au-delà de toute broche.
> Avec une limite à 3 000 tr/min, la commande plafonne dès Ø ≈ 21 mm ; en dessous, la Vc baisse, ce qui est normal au centre.

> [!WARN] Un G96 sans limite de régime, avec une pièce longue ou des mors mal serrés, est l’une des situations les plus dangereuses d’un atelier de tournage. La limite doit respecter le régime admissible du mandrin **et** des mors (les mors hauts ou rapportés réduisent souvent cette limite), et la force de serrage baisse quand le régime monte.

## Module 2 — Diamètre ou rayon

La plupart des tours programment X **au diamètre** (LinuxCNC : `G7` ; `G8` pour le rayon). Une erreur de mode double ou divise par deux toutes les cotes en X, y compris les corrections d’usure.

## Module 3 — Correcteurs d’outil

| Correcteur | Contenu |
|---|---|
| Géométrie | Position de la pointe de l’outil par rapport à la référence machine (X, Z) |
| Usure | Petites corrections après mesure de la pièce |
| Rayon de bec et orientation | Pour la compensation de rayon (G41/G42) sur les cônes et rayons |

Corrigez une cote avec l’**usure**, pas en modifiant le programme ou la géométrie.

> [!EXAMPLE] **Correction d’usure.** Diamètre visé 25,00 mm, mesuré 25,04 mm en mode diamètre : usure X = **−0,04**. En mode rayon, la même correction s’écrirait −0,02. Notez la correction et sa raison sur la feuille de réglage.

## Module 4 — Rayon de bec et état de surface

Une plaquette a un rayon de bec (0,4 ; 0,8 ; 1,2 mm…). Sans compensation, les cônes et les rayons sortent faux : la pointe théorique n’est pas le point de contact. Activez la compensation dans la FAO ou la commande, avec l’**orientation** du bec correcte (code de 1 à 9 selon la position de la pointe).

Le rayon de bec et l’avance fixent aussi la rugosité théorique :

> [!FORMULA] Ra théorique (µm) ≈ f² ÷ (32 × r) × 1 000 (f en mm/tr, r en mm)

> [!EXAMPLE] **Plaquette r = 0,8 mm.**
> - f = 0,2 mm/tr : 0,04 ÷ 25,6 × 1 000 ≈ **1,56 µm**.
> - f = 0,1 mm/tr : ≈ **0,39 µm**.
> Diviser l’avance par deux divise la rugosité théorique par quatre. La rugosité réelle dépend aussi de l’usure, des vibrations et de la matière ; voir [[surface-finish]] et [[lathe-finish-chatter]].

## Module 5 — Choisir la plaquette

Le code ISO des plaquettes (par exemple CNMG 120408) décrit forme, angle de dépouille, tolérance, type, taille, épaisseur et rayon de bec (les deux derniers chiffres : 08 = 0,8 mm). Le **brise-copeaux** et le **grade de carbure** se choisissent dans le catalogue du fabricant selon la matière (groupes ISO P, M, K, N, S, H) et l’opération (ébauche, finition).

## Module 6 — Filetage

Le cycle de filetage (`G76` sur beaucoup de commandes) synchronise l’avance avec la broche. Les paramètres diffèrent d’une commande à l’autre : utilisez le cycle généré par la FAO pour **votre** post, ou la page du manuel. Régime constant (**G97**) obligatoire : en G96, le régime changerait d’une passe à l’autre. Voir [[threading]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Oublier la limite de régime en G96 | Broche au maximum près du centre | `G50 S…` (ou équivalent) avant G96 |
| Corriger la géométrie au lieu de l’usure | Référence perdue | Usure |
| Confondre diamètre et rayon | Correction doublée ou divisée | Vérifier le mode |
| Pas de compensation de rayon de bec sur un cône | Cône faux | G41/G42 et orientation |
| Pièce trop sortie des mors sans contre-pointe | Vibrations, pièce arrachée | Contre-pointe ou lunette |
| Filetage en G96 | Filet abîmé | G97 |

## Liste de vérification

- [ ] Limite de régime programmée avec G96 et compatible avec le mandrin et les mors
- [ ] Mode diamètre ou rayon confirmé pour X
- [ ] Correcteurs de géométrie mesurés ; corrections faites dans l’**usure**
- [ ] Rayon de bec et orientation saisis ; compensation active sur cônes et rayons
- [ ] Plaquette, brise-copeaux et grade de carbure adaptés à la matière
- [ ] Filetage en régime constant (G97), cycle du post de **votre** commande
- [ ] Porte-à-faux de la pièce raisonnable, contre-pointe si nécessaire

## FAQ

### Faut-il une FAO pour le tour ?
Les cycles de la commande (ébauche, finition, filetage) suffisent pour beaucoup de pièces simples. Pour les profils complexes et le tour-fraiseur, une FAO (Mastercam Lathe, Fusion, SolidWorks CAM Professional) fait gagner du temps. Voir [[mastercam-posts-lathe]].

### Quel porte-à-faux sans contre-pointe ?
Haas recommande la contre-pointe dès que la partie qui dépasse du mandrin dépasse 3 fois son diamètre, et une lunette ou une autre stratégie au-delà de 10:1. À adapter selon la matière, les efforts et la rigidité.

## À valider en atelier (Michaël)

- Limites de régime des mandrins et mors de nos tours.
- Règle de porte-à-faux appliquée chez nous.

## Sources

- [LinuxCNC — Lathe user information](https://linuxcnc.org/docs/stable/html/lathe/lathe-user.html) : mode diamètre, orientation de l’outil, correcteurs. Consulté le 28 novembre 2026.
- [LinuxCNC — G-codes (G7, G8, G96, G97, G76)](https://linuxcnc.org/docs/stable/html/gcode/g-code.html).
- [Sandvik Coromant — Turning formulas](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/turning-formulas-definitions) : régime, vitesse de coupe.
- [Haas — Lathe chatter troubleshooting (TG0092)](https://haascnc.com/service/troubleshooting-and-how-to/troubleshooting/lathe-chatter---troubleshooting.html) : contre-pointe au-delà de 3:1, lunette au-delà de 10:1. Consulté le 28 novembre 2026.

=== en
On a lathe, the part spins and the tool moves in X (diameter) and Z (length). Programming uses the **G18** (XZ) plane, with its own habits: constant surface speed and RPM limit, diameter mode, nose radius, wear offsets. This guide covers those points in the order they matter at setup, with the calculations that prevent bad surprises.

## Module 1 — G96, G97 and the RPM limit

- **G96**: constant surface speed (CSS). The spindle speeds up as the diameter shrinks, to keep the same Vc.
- **G97**: constant RPM (threading, centre drilling).
- **RPM limit** (often `G50 S…` on Fanuc-style controls, `G96 … D…` on LinuxCNC): **mandatory** with G96, or the spindle runs to maximum as the tool nears the centre.

> [!FORMULA] n (RPM) = 1,000 × Vc ÷ (π × D)

> [!EXAMPLE] **Facing an 80 mm diameter at Vc = 200 m/min.**
> - 80 mm: 1,000 × 200 ÷ (π × 80) ≈ **796 RPM**.
> - 10 mm: ≈ **6,366 RPM**.
> - 2 mm: ≈ **31,831 RPM**, beyond any spindle.
> With a 3,000 RPM limit, the control caps from about 21 mm diameter; below that, Vc drops, which is normal at the centre.

> [!WARN] A G96 with no RPM limit, with a long part or poorly clamped jaws, is one of the most dangerous situations in a turning shop. The limit must respect the rated speed of the chuck **and** jaws (tall or special jaws often reduce it), and grip force drops as RPM rises.

## Module 2 — Diameter or radius

Most lathes program X **on diameter** (LinuxCNC: `G7`; `G8` for radius). A mode mistake doubles or halves every X dimension, wear offsets included.

## Module 3 — Tool offsets

| Offset | Contents |
|---|---|
| Geometry | Tool tip position relative to the machine reference (X, Z) |
| Wear | Small corrections after measuring the part |
| Nose radius and orientation | For radius compensation (G41/G42) on tapers and radii |

Correct a dimension with **wear**, not by editing the program or geometry.

> [!EXAMPLE] **Wear correction.** Target diameter 25.00 mm, measured 25.04 mm in diameter mode: X wear = **−0.04**. In radius mode, the same correction would be −0.02. Record the correction and its reason on the setup sheet.

## Module 4 — Nose radius and surface finish

An insert has a nose radius (0.4, 0.8, 1.2 mm…). Without compensation, tapers and radii come out wrong: the theoretical tip is not the contact point. Turn compensation on in CAM or at the control, with the correct nose **orientation** (code 1 to 9 depending on tip position).

Nose radius and feed also set theoretical roughness:

> [!FORMULA] theoretical Ra (µm) ≈ f² ÷ (32 × r) × 1,000 (f in mm/rev, r in mm)

> [!EXAMPLE] **r = 0.8 mm insert.**
> - f = 0.2 mm/rev: 0.04 ÷ 25.6 × 1,000 ≈ **1.56 µm**.
> - f = 0.1 mm/rev: ≈ **0.39 µm**.
> Halving the feed quarters the theoretical roughness. Real roughness also depends on wear, vibration and material; see [[surface-finish]] and [[lathe-finish-chatter]].

## Module 5 — Choosing the insert

The ISO insert code (for example CNMG 120408) describes shape, clearance angle, tolerance, type, size, thickness and nose radius (last two digits: 08 = 0.8 mm). **Chipbreaker** and **carbide grade** are chosen from the maker’s catalogue by material (ISO groups P, M, K, N, S, H) and operation (roughing, finishing).

## Module 6 — Threading

The threading cycle (`G76` on many controls) syncs feed to the spindle. Parameters differ between controls: use the cycle CAM generates for **your** post, or the manual page. Constant RPM (**G97**) is mandatory: in G96 the RPM would change from pass to pass. See [[threading]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Forgetting the RPM limit in G96 | Spindle at max near the centre | `G50 S…` (or equivalent) before G96 |
| Correcting geometry instead of wear | Reference lost | Wear |
| Mixing up diameter and radius | Correction doubled or halved | Check the mode |
| No nose-radius comp on a taper | Wrong taper | G41/G42 and orientation |
| Part sticking out too far without a tailstock | Chatter, part pulled out | Tailstock or steady rest |
| Threading in G96 | Damaged thread | G97 |

## Checklist

- [ ] RPM limit programmed with G96 and compatible with chuck and jaws
- [ ] Diameter or radius mode confirmed for X
- [ ] Geometry offsets measured; corrections made in **wear**
- [ ] Nose radius and orientation entered; compensation active on tapers and radii
- [ ] Insert, chipbreaker and carbide grade suited to the material
- [ ] Threading at constant RPM (G97), cycle from **your** control’s post
- [ ] Reasonable part stick-out, tailstock if needed

## FAQ

### Do I need CAM for the lathe?
Control cycles (roughing, finishing, threading) cover many simple parts. For complex profiles and mill-turn, CAM (Mastercam Lathe, Fusion, SolidWorks CAM Professional) saves time. See [[mastercam-posts-lathe]].

### How much stick-out without a tailstock?
Haas recommends a tailstock once the part sticking out of the chuck exceeds 3 times its diameter, and a steady rest or another strategy beyond 10:1. Adjust for material, forces and rigidity.

## For Michaël to review

- RPM limits of the chucks and jaws on our lathes.
- Stick-out rule we apply.

## Sources

- [LinuxCNC — Lathe user information](https://linuxcnc.org/docs/stable/html/lathe/lathe-user.html): diameter mode, tool orientation, offsets. Consulted November 28, 2026.
- [LinuxCNC — G-codes (G7, G8, G96, G97, G76)](https://linuxcnc.org/docs/stable/html/gcode/g-code.html).
- [Sandvik Coromant — Turning formulas](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/turning-formulas-definitions): RPM, cutting speed.
- [Haas — Lathe chatter troubleshooting (TG0092)](https://haascnc.com/service/troubleshooting-and-how-to/troubleshooting/lathe-chatter---troubleshooting.html): tailstock above 3:1, steady rest above 10:1. Consulted November 28, 2026.
