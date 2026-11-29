---
id: swiss-turn-mill
hub: process
order: 50
nav: Tour-fraiseur et décolleteuse suisse | Turn-mill and Swiss-type
kicker: Procédé · tournage multitâche | Process · multitasking turning
level: avance
schema: Article
tags: swiss, swiss-type, sliding headstock, guide bushing, turn-mill, multitasking, b-axis, sub-spindle, live tooling, c-axis, y-axis, bar feeder, done-in-one
related: cnc-lathe, five-axis, free-machining-12l14, mastercam-posts-lathe
fr_slug: tour-fraiseur-decolleteuse-suisse
en_slug: turn-mill-swiss-type-lathes
fr_title: Tours-fraiseurs et décolleteuses de type suisse : principes, différences et choix
en_title: Turn-mill machines and Swiss-type lathes: principles, differences and choosing
fr_desc: Poupée mobile et canon de guidage (suisse), axe B et contre-broche (tour-fraiseur), outils motorisés, axes C et Y : comment fonctionnent ces machines, pour quelles pièces, et ce que ça change en programmation FAO.
en_desc: Sliding headstock and guide bushing (Swiss), B-axis and sub-spindle (turn-mill), live tooling, C and Y axes: how these machines work, which parts they suit, and what changes in CAM programming.
reviewed: 2026-11-28
---
=== fr
Un tour CNC classique tourne et fait des opérations simples. Dès qu’on ajoute des **outils motorisés**, un **axe C** (indexation de la broche), un **axe Y**, une **contre-broche** ou une **tête B**, on parle de machine **multitâche** : la pièce sort finie en une seule prise (*done-in-one*). Les décolleteuses **de type suisse** sont une famille particulière, faite pour les pièces longues et fines : la barre avance à travers un canon de guidage et l’outil coupe à quelques millimètres du support. Ce guide compare les deux familles, chiffre l’avantage du canon, décrit les axes et options, et liste ce qu’il faut vérifier avant d’investir.

## Module 1 — Les deux familles

| Critère | Décolleteuse de type suisse | Tour-fraiseur (*turn-mill*) |
|---|---|---|
| Principe | **Poupée mobile** : la barre avance à travers un **canon de guidage** ; l’outil coupe près du support | Poupée fixe, la pièce est en porte-à-faux depuis le mandrin |
| Pièces idéales | Longues et fines, petits diamètres, grandes séries (médical, connectique, horlogerie, vis) | Pièces prismatiques et tournées complexes, plus gros diamètres, petites et moyennes séries |
| Points forts | Pas de flexion de la pièce, cadence, précision | Tête B (fraisage incliné), grande polyvalence, contre-broche |
| Contraintes | Barre rectifiée souvent nécessaire (tolérance du canon), réglage pointu | Coût, programmation et simulation exigeantes |

Selon Modern Machine Shop, la poupée mobile et son canon soutiennent la coupe, d’où l’aptitude aux pièces longues de petit diamètre (**stabilité**) ; une broche de fraisage à axe B attaque la pièce sous divers angles (**flexibilité angulaire**). Certaines suisses ont les deux.

## Module 2 — Pourquoi le canon change tout

Une pièce en porte-à-faux fléchit comme une poutre encastrée : la flèche sous un même effort croît avec le **cube** de la longueur libre (δ = F × L³ ÷ (3 × E × I)).

> [!EXAMPLE] **Goupille Ø 3 mm × 40 mm de long** (calcul de principe, même effort de coupe).
> - Tour classique, pièce sortie de 40 mm : rapport longueur/diamètre ≈ 13, bien au-delà du seuil de 3:1 au-delà duquel Haas recommande déjà une contre-pointe.
> - Suisse, coupe à 3 mm du canon : la longueur libre passe de 40 à 3 mm.
> - Flèche relative : (40 ÷ 3)³ ≈ **2 370 fois plus faible**.
> C’est pour cela qu’une suisse tient des tolérances serrées sur des pièces qu’un tour classique ne peut pas usiner sans lunette ni reprises.

## Module 3 — Axes et options à connaître

| Élément | Rôle |
|---|---|
| Outils motorisés (*live tooling*) | Percer, fraiser, tarauder hors de l’axe |
| Axe C | Indexer ou interpoler la rotation de la broche (méplats, trous radiaux) |
| Axe Y | Décaler l’outil hors du centre (rainures, poches excentrées) |
| Contre-broche | Reprendre la pièce pour usiner l’arrière |
| Tête B | Incliner la broche de fraisage (trous et surfaces inclinés) |
| Ravitailleur de barres | Alimentation continue, production sans surveillance |

## Module 4 — Programmation

- La FAO doit connaître **la machine réelle** (cinématique, canaux, synchronisation des tourelles) : Mastercam Swiss Expert, ESPRIT, GibbsCAM ou les modules multitâches d’autres FAO (voir [[esprit]] et [[gibbscam]]).
- **Simulation machine complète** indispensable (collisions entre tourelles, broche et contre-broche).
- Post-processeur certifié pour le modèle exact (voir [[post-processors]]).
- Sur suisse, beaucoup de programmes sont encore écrits ou retouchés à la main par canal ; les codes d’attente (synchronisation entre canaux) sont propres à chaque constructeur.

> [!WARN] Une synchronisation de canaux fausse se voit rarement à l’écran sans simulation de la machine réelle : elle se voit à la collision.

## Module 5 — Avant d’investir

1. **Famille de pièces** : longueur/diamètre, quantités, tolérances. Une pièce courte et grosse n’a pas besoin d’une suisse.
2. **Matières** : en décolletage, 12L14, 303, laiton C360 (voir [[free-machining-12l14]]).
3. **Barre** : rectifiée nécessaire ? Coût matière, longueur de chute en fin de barre.
4. **FAO et post** disponibles pour le modèle exact.
5. **Compétences** de réglage dans l’équipe (voir [[careers-quebec]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Acheter une suisse pour des pièces courtes et grosses | Machine sous-utilisée, réglage lourd | Tour-fraiseur ou tour classique |
| Barre hors tolérance dans le canon | Vibrations, mauvaise précision ou grippage | Barre rectifiée, canon réglé |
| Programmer sans simulation de la machine | Collision entre tourelles | Simulation complète |
| Post générique | Synchronisation des canaux fausse | Post certifié pour le modèle |

## Liste de vérification

- [ ] Famille de pièces et rapport longueur/diamètre connus
- [ ] Matière et état de la barre (rectifiée ou non)
- [ ] FAO, post et simulation pour le modèle exact
- [ ] Ravitailleur de barres si production sans surveillance
- [ ] Régleur formé ou formation prévue

## FAQ

### Peut-on faire de la suisse sans canon de guidage ?
Oui, sur les modèles dits « convertibles » (Modern Machine Shop, Cutting Tool Engineering) : sans canon, la machine travaille comme un tour à mandrin, accepte de la barre étirée non rectifiée et laisse une chute plus courte (environ 38 mm au lieu d’environ 150 mm, selon Marubeni Citizen-Cincom cité par Cutting Tool Engineering). En contrepartie, on perd le soutien près de la coupe : ce mode convient surtout aux pièces courtes, autour de 3:1 au plus.

### Un tour avec outils motorisés est-il un tour-fraiseur ?
Au sens large, oui (machine multitâche) ; on réserve souvent « tour-fraiseur » aux machines avec tête B et capacités de fraisage importantes.

## À valider en atelier (Michaël)

- Les machines multitâches présentes chez vos clients et leurs familles de pièces.

## Sources

- [Modern Machine Shop — Swiss-types offer advantages beyond watchmaking](https://www.mmsonline.com/articles/swiss-types-offer-advantages-beyond-watchmaking), consulté le 28 novembre 2026.
- [Modern Machine Shop — Turn-mills 101](https://www.mmsonline.com/articles/turn-mills-101), consulté le 28 novembre 2026.
- [Modern Machine Shop — Turn-mills: being about the B-axis](https://www.mmsonline.com/articles/turn-mills-being-about-the-b-axis), consulté le 28 novembre 2026.
- [Cutting Tool Engineering — Convertible headstocks becoming the norm on Swiss-style machines](https://ctemag.com/articles/convertible-headstocks-becoming-norm-swiss-style-machines/), consulté le 28 novembre 2026.

=== en
A conventional CNC lathe turns and does simple operations. Add **live tooling**, a **C axis** (spindle indexing), a **Y axis**, a **sub-spindle** or a **B head**, and you have a **multitasking** machine: the part comes off finished in one setup (done-in-one). **Swiss-type** lathes are a separate family built for long, slender parts: the bar feeds through a guide bushing and the tool cuts a few millimetres from the support. This guide compares the two families, puts a number on the bushing’s advantage, covers axes and options, and lists what to check before investing.

## Module 1 — The two families

| Criterion | Swiss-type lathe | Turn-mill |
|---|---|---|
| Principle | **Sliding headstock**: the bar feeds through a **guide bushing**; the tool cuts close to the support | Fixed headstock, part overhangs from the chuck |
| Ideal parts | Long and slender, small diameters, high volume (medical, connectors, watchmaking, screws) | Complex prismatic and turned parts, larger diameters, low to medium volume |
| Strengths | No part deflection, throughput, accuracy | B head (angled milling), versatility, sub-spindle |
| Constraints | Ground bar often required (bushing tolerance), demanding setup | Cost, demanding programming and simulation |

Per Modern Machine Shop, the sliding headstock and its guide bushing support the cut, which suits long, small-diameter parts (**stability**); a B-axis milling spindle approaches the part at various angles (**angular flexibility**). Some Swiss machines have both.

## Module 2 — Why the bushing changes everything

An overhanging part deflects like a cantilever beam: deflection under the same force grows with the **cube** of free length (δ = F × L³ ÷ (3 × E × I)).

> [!EXAMPLE] **3 mm × 40 mm pin** (principle calculation, same cutting force).
> - Conventional lathe, 40 mm stick-out: length/diameter ≈ 13, far beyond the 3:1 ratio above which Haas already recommends a tailstock.
> - Swiss, cutting 3 mm from the bushing: free length drops from 40 to 3 mm.
> - Relative deflection: (40 ÷ 3)³ ≈ **2,370 times smaller**.
> That is why a Swiss holds tight tolerances on parts a conventional lathe can’t cut without a steady rest or extra operations.

## Module 3 — Axes and options

| Item | Role |
|---|---|
| Live tooling | Drill, mill, tap off-centre |
| C axis | Index or interpolate spindle rotation (flats, cross holes) |
| Y axis | Offset the tool off-centre (slots, eccentric pockets) |
| Sub-spindle | Pick off the part to machine the back |
| B head | Tilt the milling spindle (angled holes and faces) |
| Bar feeder | Continuous feed, unattended production |

## Module 4 — Programming

- CAM must know **the real machine** (kinematics, channels, turret sync): Mastercam Swiss Expert, ESPRIT, GibbsCAM or other CAM systems’ multitasking modules (see [[esprit]] and [[gibbscam]]).
- **Full machine simulation** is essential (collisions between turrets, spindle and sub-spindle).
- Post-processor certified for the exact model (see [[post-processors]]).
- On Swiss machines, many programs are still written or edited by hand per channel; wait codes (channel sync) are builder-specific.

> [!WARN] Wrong channel sync rarely shows on screen without real-machine simulation: it shows as a crash.

## Module 5 — Before investing

1. **Part family**: length/diameter, quantities, tolerances. A short, fat part doesn’t need a Swiss.
2. **Materials**: in screw-machine work, 12L14, 303, C360 brass (see [[free-machining-12l14]]).
3. **Bar**: ground bar required? Material cost, remnant length at bar end.
4. **CAM and post** available for the exact model.
5. **Setup skills** on the team (see [[careers-quebec]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Buying a Swiss for short, fat parts | Under-used machine, heavy setup | Turn-mill or conventional lathe |
| Bar out of tolerance in the bushing | Chatter, poor accuracy or seizing | Ground bar, bushing adjusted |
| Programming without machine simulation | Turret collision | Full simulation |
| Generic post | Wrong channel sync | Post certified for the model |

## Checklist

- [ ] Part family and length/diameter ratio known
- [ ] Material and bar condition (ground or not)
- [ ] CAM, post and simulation for the exact model
- [ ] Bar feeder if running unattended
- [ ] Trained setter or training planned

## FAQ

### Can you run a Swiss without a guide bushing?
Yes, on “convertible” models (Modern Machine Shop, Cutting Tool Engineering): without the bushing the machine works like a chucker, takes unground drawn bar and leaves a shorter remnant (about 1.5 in / 38 mm instead of about 6 in / 150 mm, per Marubeni Citizen-Cincom quoted by Cutting Tool Engineering). The trade-off is losing support near the cut: the mode suits short parts, around 3:1 or less.

### Is a lathe with live tooling a turn-mill?
Broadly yes (a multitasking machine); “turn-mill” is often reserved for machines with a B head and serious milling capability.

## For Michaël to review

- Multitasking machines at your customers and their part families.

## Sources

- [Modern Machine Shop — Swiss-types offer advantages beyond watchmaking](https://www.mmsonline.com/articles/swiss-types-offer-advantages-beyond-watchmaking), consulted November 28, 2026.
- [Modern Machine Shop — Turn-mills 101](https://www.mmsonline.com/articles/turn-mills-101), consulted November 28, 2026.
- [Modern Machine Shop — Turn-mills: being about the B-axis](https://www.mmsonline.com/articles/turn-mills-being-about-the-b-axis), consulted November 28, 2026.
- [Cutting Tool Engineering — Convertible headstocks becoming the norm on Swiss-style machines](https://ctemag.com/articles/convertible-headstocks-becoming-norm-swiss-style-machines/), consulted November 28, 2026.
