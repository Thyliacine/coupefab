---
id: solidworks-drawings-cam
hub: software
group: cam
order: 40
mono: SW
nav: SOLIDWORKS CAM et mises en plan | SOLIDWORKS CAM and drawings
kicker: Logiciel · FAO | Software · CAM
level: intermediaire
schema: Article
tags: solidworks, solidworks cam, camworks, drawings, mbd, technology database, tolerance based machining, setup sheet
related: solidworks-sheet-metal, tolerances, post-processors, mastercam-2d
fr_slug: solidworks-mises-en-plan-cam
en_slug: solidworks-drawings-and-cam
fr_title: SOLIDWORKS : mises en plan pour l’atelier et SOLIDWORKS CAM (Standard ou Professional)
en_title: SOLIDWORKS: shop-ready drawings and SOLIDWORKS CAM (Standard or Professional)
fr_desc: Ce qu’une mise en plan doit contenir pour l’usinage et le pliage, la différence entre SOLIDWORKS CAM Standard et Professional, l’usinage basé sur les fonctions et la base de données technologique.
en_desc: What a drawing must contain for machining and bending, the difference between SOLIDWORKS CAM Standard and Professional, feature-based machining and the technology database.
reviewed: 2026-11-28
---
=== fr
Dans un atelier, SOLIDWORKS sert à deux choses. D’abord produire des **mises en plan** que le machiniste peut lire sans appeler le dessinateur : matière, tolérances, révision, notes. Ensuite, avec **SOLIDWORKS CAM** (propulsé par CAMWorks), programmer l’usinage directement depuis le modèle, avec des règles qui choisissent les opérations à partir des fonctions et des tolérances. Ce guide couvre les deux : ce que doit contenir un plan prêt pour l’atelier, puis le fonctionnement de SOLIDWORKS CAM et ce qu’il faut régler pour qu’il devienne rapide.

## Module 1 — Le plan prêt pour l’atelier

| Élément | Pourquoi |
|---|---|
| Matière, nuance, état, épaisseur | Achat et paramètres de coupe ; voir [[materials-grades]] |
| Tolérance générale dans le cartouche (ex. ISO 2768-m) | Couvre toutes les cotes sans tolérance propre ; voir [[tolerances]] |
| Tolérances serrées seulement sur les cotes fonctionnelles | Chaque tolérance serrée coûte du temps de machine et de contrôle |
| Références (datums) et tolérances géométriques utiles | Montage et contrôle ; voir [[reading-drawings-gdt]] |
| État de surface (Ra) là où il compte | Sinon l’atelier choisit |
| Annotations de trous (Hole Wizard) | Diamètre, profondeur, taraudage, lamage sans ambiguïté |
| Vue dépliée et tableau de pliage (tôlerie) | Angle, sens, rayon, ordre ; voir [[solidworks-sheet-metal]] |
| Révision, date, auteur | L’atelier doit savoir quelle version il fabrique |
| Notes d’ébavurage et d’arêtes | « Casser les arêtes 0,2–0,5 × 45° » évite les retours |
| Traitement et finition | Anodisation, peinture, zingage : l’ordre des opérations en dépend |

> [!TIP] Une cote sans tolérance n’est pas « exacte » : elle relève de la tolérance générale du cartouche. Sans tolérance générale, l’atelier devine, et le contrôle aussi.

### Ce que veut dire ISO 2768-m

| Plage de cote (mm) | Classe f (fine) | Classe m (moyenne) |
|---|---|---|
| 0,5 à 3 | ± 0,05 | ± 0,1 |
| > 3 à 6 | ± 0,05 | ± 0,1 |
| > 6 à 30 | ± 0,1 | ± 0,2 |
| > 30 à 120 | ± 0,15 | ± 0,3 |
| > 120 à 400 | ± 0,2 | ± 0,5 |
| > 400 à 1 000 | ± 0,3 | ± 0,8 |

> [!EXAMPLE] **Lire la tolérance générale.** Cartouche « ISO 2768-m ». Une cote de 85 mm sans tolérance propre tombe dans la plage 30–120 : **85 ± 0,3 mm**. Une cote de 12 mm : 12 ± 0,2. Si le client veut 85 ± 0,05 sur un alésage d’entraxe, cette cote doit porter sa propre tolérance, sinon l’atelier l’usinera à ± 0,3 et elle sera conforme.

## Module 2 — Les pièges du plan

| Piège | Conséquence | Correction |
|---|---|---|
| Plan en double cotation (mm et po) sans référence | Arrondis contradictoires | Une unité principale, l’autre entre crochets |
| Cotes en chaîne sur une cote critique | Cumul des tolérances | Coter depuis la référence |
| Plan d’une ancienne révision du modèle | Pièce non conforme | Révision liée au modèle, PDF daté |
| Taraudage indiqué par un simple cercle | Diamètre et filet devinés | Annotation de trou complète |
| Tolérance serrée partout « par sécurité » | Prix et délai qui montent | Serrer seulement le fonctionnel |

> [!NOTE] Le **MBD** (Model Based Definition) met les cotes et tolérances directement dans le modèle 3D (DimXpert). C’est utile si votre atelier et votre FAO les lisent ; sinon, un PDF de plan reste la référence contractuelle la plus simple.

## Module 3 — SOLIDWORKS CAM : les éditions

| Édition | Ce qu’elle fait |
|---|---|
| **Standard** | Fraisage de pièces seules et de configurations, règles d’usinage, usinage basé sur les tolérances (TBM) |
| **Professional** | Standard + usinage haute vitesse (VoluMill), assemblages, **tournage**, programmation 3+2 |
| **Machinist Standard / Professional** | Mêmes capacités, avec un environnement SOLIDWORKS limité pour les ateliers qui importent des modèles clients (et assemblages pour Professional) |

SOLIDWORKS CAM Standard a été offert aux abonnés SOLIDWORKS sous maintenance ; confirmez l’offre actuelle auprès de votre revendeur. HCL commercialise aussi **CAMWorks** comme produit distinct, avec plus d’options (voir [[camworks]]).

## Module 4 — Comment SOLIDWORKS CAM raisonne

1. **Reconnaissance automatique des fonctions** (AFR) : poches, trous, bossages, et en Professional les fonctions de tournage.
2. **Usinage basé sur la connaissance** (KBM) : la base de données technologique (**TechDB**) associe chaque type de fonction à une suite d’opérations, d’outils et de paramètres.
3. **Usinage basé sur les tolérances** (TBM) : les tolérances et états de surface du modèle orientent le choix (par exemple, alésage plutôt que perçage pour un trou serré).
4. Génération des parcours, simulation, post-traitement.

> [!KEY] La qualité du résultat dépend surtout de la **TechDB**. Tant qu’elle contient les outils et les stratégies par défaut, SOLIDWORKS CAM propose des opérations « moyennes ». Quand elle contient **vos** outils, vos matières et vos séquences, il propose ce que vous auriez fait.

### Préparer la TechDB

- [ ] Vos outils réels (diamètres, longueurs, nombre de dents, porte-outils)
- [ ] Vos matières avec avances et vitesses de départ
- [ ] Vos séquences types : trou taraudé, trou alésé, poche, contour
- [ ] Les règles TBM : à quelle tolérance passer de perçage à alésage
- [ ] Votre machine et votre post

## Module 5 — Démarche de programmation

1. Choisir la **machine** et le post avant tout.
2. Définir le **brut** et le **montage** (assemblage en Professional : étau et brides réels).
3. Lancer la **reconnaissance des fonctions** ; corriger ou ajouter ce qui manque.
4. **Générer le plan d’opérations** ; vérifier l’ordre et les outils.
5. **Générer les parcours**, simuler avec le montage.
6. **Post-traiter**, relire, essai à vide. Voir [[post-processors]].

> [!WARN] Une modification du modèle met à jour les fonctions reconnues, mais vérifiez toujours les opérations après un changement de révision : une fonction déplacée peut garder un ancien outil ou une ancienne profondeur.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| TechDB par défaut jamais adaptée | Opérations génériques, à refaire à la main | Entrer vos outils, matières, séquences |
| Mauvaise machine ou post | Code inutilisable | Machine choisie avant de générer |
| Plan sans tolérance générale | Atelier qui devine | Norme dans le cartouche |
| Tolérances absentes du modèle | TBM inopérant | Tolérances dans le modèle (DimXpert) |
| Montage non modélisé | Collision avec l’étau | Assemblage avec montage (Professional) |

## Liste de vérification

- [ ] Plan : matière, tolérance générale, révision, notes d’arêtes et de finition
- [ ] Cotes critiques tolérancées depuis les références
- [ ] Annotations de trous complètes
- [ ] TechDB à jour pour vos outils et matières
- [ ] Machine et post choisis
- [ ] Simulation avec montage, programme relu

## FAQ

### SOLIDWORKS CAM remplace-t-il Mastercam ?
Pour des pièces prismatiques en 2,5 axes et du tournage simple, il peut suffire, surtout si la conception est dans SOLIDWORKS. Pour du 3 axes avancé, du multitâche ou du 5 axes continu, comparez avec [[mastercam-2d]] et [[camworks]].

### ISO 2768 ou ASME Y14.5 ?
ISO 2768 donne des tolérances générales par plage de cote. ASME Y14.5 est la norme nord-américaine de cotation et de tolérancement géométrique ; elle ne fixe pas de tolérance générale, qui doit alors être donnée dans le cartouche (par exemple ± 0,1 mm ou par nombre de décimales).

## À valider en atelier (Michaël)

- Modèle de cartouche et notes générales que vous recommandez.
- La tolérance générale la plus courante chez vos clients (ISO 2768-m ou tolérances par décimales).

## Sources

- [SOLIDWORKS — SOLIDWORKS CAM (éditions et fonctions)](https://www.solidworks.com/product/solidworks-cam), consulté le 28 novembre 2026.
- [HCL CAMWorks](https://camworks.com/), consulté le 28 novembre 2026.
- [ISO 2768-1 — Tolérances générales](https://www.iso.org/standard/7748.html), consulté le 28 novembre 2026.
- [NORAMARK — ISO 2768 General Tolerances Chart](https://www.noramark.com/resources/charts/iso-2768-general-tolerances/) : tableau des écarts f/m/c/v. Consulté le 28 novembre 2026.
- [Modulus Metal — ISO 2768-1 and ISO 2768-2 tolerances](https://www.modulusmetal.com/iso-2768-1-and-iso-2768-2-tolerances/) : tableau 1 de l’ISO 2768-1. Consulté le 28 novembre 2026.
- [SOLIDWORKS — Subscription Services](https://www.solidworks.com/sw/support/SubscriptionServices.html) : CAM Standard inclus avec chaque licence sous abonnement. Consulté le 28 novembre 2026.
- [Hawk Ridge Systems (revendeur) — SOLIDWORKS CAM](https://hawkridgesys.com/solidworks-cam) : CAM Standard gratuit avec licence active sous abonnement. Consulté le 28 novembre 2026.

=== en
In a shop, SOLIDWORKS does two jobs. First, it produces **drawings** a machinist can read without calling the designer: material, tolerances, revision, notes. Second, with **SOLIDWORKS CAM** (powered by CAMWorks), it programs machining straight from the model, with rules that pick operations from features and tolerances. This guide covers both: what a shop-ready drawing must contain, then how SOLIDWORKS CAM works and what to set up so it becomes fast.

## Module 1 — The shop-ready drawing

| Item | Why |
|---|---|
| Material, grade, condition, thickness | Purchasing and cutting parameters; see [[materials-grades]] |
| General tolerance in the title block (e.g. ISO 2768-m) | Covers every dimension without its own tolerance; see [[tolerances]] |
| Tight tolerances only on functional dimensions | Every tight tolerance costs machine and inspection time |
| Datums and useful geometric tolerances | Fixturing and inspection; see [[reading-drawings-gdt]] |
| Surface finish (Ra) where it matters | Otherwise the shop chooses |
| Hole callouts (Hole Wizard) | Diameter, depth, thread, counterbore with no ambiguity |
| Flat pattern and bend table (sheet metal) | Angle, direction, radius, order; see [[solidworks-sheet-metal]] |
| Revision, date, author | The shop must know which version it is making |
| Deburr and edge notes | “Break edges 0.2–0.5 × 45°” prevents rejects |
| Treatment and finish | Anodising, paint, zinc: the order of operations depends on it |

> [!TIP] A dimension with no tolerance is not “exact”: it falls under the title block’s general tolerance. With no general tolerance, the shop guesses, and so does inspection.

### What ISO 2768-m means

| Size range (mm) | Class f (fine) | Class m (medium) |
|---|---|---|
| 0.5 to 3 | ±0.05 | ±0.1 |
| > 3 to 6 | ±0.05 | ±0.1 |
| > 6 to 30 | ±0.1 | ±0.2 |
| > 30 to 120 | ±0.15 | ±0.3 |
| > 120 to 400 | ±0.2 | ±0.5 |
| > 400 to 1,000 | ±0.3 | ±0.8 |

> [!EXAMPLE] **Reading the general tolerance.** Title block “ISO 2768-m”. An 85 mm dimension with no tolerance of its own falls in the 30–120 range: **85 ± 0.3 mm**. A 12 mm dimension: 12 ± 0.2. If the customer wants 85 ± 0.05 on a bore centre distance, that dimension must carry its own tolerance; otherwise the shop machines it to ±0.3 and it is in spec.

## Module 2 — Drawing traps

| Trap | Consequence | Fix |
|---|---|---|
| Dual dimensioning (mm and in) with no primary | Conflicting rounding | One primary unit, the other in brackets |
| Chain dimensions on a critical feature | Tolerance stack-up | Dimension from the datum |
| Drawing of an old model revision | Non-conforming part | Revision tied to the model, dated PDF |
| Tapped hole shown as a plain circle | Diameter and thread guessed | Full hole callout |
| Tight tolerance everywhere “to be safe” | Price and lead time go up | Tighten only what is functional |

> [!NOTE] **MBD** (Model Based Definition) puts dimensions and tolerances directly in the 3D model (DimXpert). It helps if your shop and CAM read them; otherwise a PDF drawing remains the simplest contractual reference.

## Module 3 — SOLIDWORKS CAM editions

| Edition | What it does |
|---|---|
| **Standard** | Milling of single parts and configurations, rules-based machining, tolerance-based machining (TBM) |
| **Professional** | Standard + high-speed machining (VoluMill), assemblies, **turning**, 3+2 programming |
| **Machinist Standard / Professional** | Same capabilities, with a limited SOLIDWORKS environment for shops that import customer models (and assemblies for Professional) |

SOLIDWORKS CAM Standard has been offered to SOLIDWORKS subscribers on maintenance; confirm the current offer with your reseller. HCL also sells **CAMWorks** as a separate product with more options (see [[camworks]]).

## Module 4 — How SOLIDWORKS CAM thinks

1. **Automatic feature recognition** (AFR): pockets, holes, bosses, and turning features in Professional.
2. **Knowledge-based machining** (KBM): the technology database (**TechDB**) maps each feature type to a sequence of operations, tools and parameters.
3. **Tolerance-based machining** (TBM): the model’s tolerances and finishes steer the choice (for example, ream rather than drill for a tight hole).
4. Toolpath generation, simulation, post-processing.

> [!KEY] Result quality depends mostly on the **TechDB**. While it holds default tools and strategies, SOLIDWORKS CAM proposes “average” operations. Once it holds **your** tools, materials and sequences, it proposes what you would have done.

### Preparing the TechDB

- [ ] Your real tools (diameters, lengths, flute count, holders)
- [ ] Your materials with starting feeds and speeds
- [ ] Your standard sequences: tapped hole, reamed hole, pocket, contour
- [ ] TBM rules: at what tolerance drilling becomes reaming
- [ ] Your machine and post

## Module 5 — Programming workflow

1. Pick the **machine** and post first.
2. Define **stock** and **fixturing** (assembly in Professional: real vise and clamps).
3. Run **feature recognition**; fix or add what is missing.
4. **Generate the operation plan**; check order and tools.
5. **Generate toolpaths**, simulate with the fixture.
6. **Post**, read the code, dry run. See [[post-processors]].

> [!WARN] A model change updates recognised features, but always check operations after a revision: a moved feature can keep an old tool or an old depth.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Default TechDB never adapted | Generic operations, redone by hand | Enter your tools, materials, sequences |
| Wrong machine or post | Unusable code | Machine chosen before generating |
| Drawing with no general tolerance | Shop guesses | Standard in the title block |
| No tolerances in the model | TBM does nothing | Tolerances in the model (DimXpert) |
| Fixture not modelled | Crash into the vise | Assembly with fixture (Professional) |

## Checklist

- [ ] Drawing: material, general tolerance, revision, edge and finish notes
- [ ] Critical dimensions toleranced from datums
- [ ] Full hole callouts
- [ ] TechDB up to date for your tools and materials
- [ ] Machine and post chosen
- [ ] Simulation with fixture, program read

## FAQ

### Does SOLIDWORKS CAM replace Mastercam?
For 2.5-axis prismatic parts and simple turning it can be enough, especially when design lives in SOLIDWORKS. For advanced 3-axis, multi-task or continuous 5-axis, compare with [[mastercam-2d]] and [[camworks]].

### ISO 2768 or ASME Y14.5?
ISO 2768 gives general tolerances by size range. ASME Y14.5 is the North American dimensioning and geometric tolerancing standard; it does not set a general tolerance, which must then be given in the title block (for example ±0.1 mm, or by number of decimals).

## For Michaël to review

- The title block template and general notes you recommend.
- The most common general tolerance among your customers (ISO 2768-m or decimal-based).

## Sources

- [SOLIDWORKS — SOLIDWORKS CAM (editions and features)](https://www.solidworks.com/product/solidworks-cam), consulted November 28, 2026.
- [HCL CAMWorks](https://camworks.com/), consulted November 28, 2026.
- [ISO 2768-1 — General tolerances](https://www.iso.org/standard/7748.html), consulted November 28, 2026.
- [NORAMARK — ISO 2768 General Tolerances Chart](https://www.noramark.com/resources/charts/iso-2768-general-tolerances/): f/m/c/v deviation table. Consulted November 28, 2026.
- [Modulus Metal — ISO 2768-1 and ISO 2768-2 tolerances](https://www.modulusmetal.com/iso-2768-1-and-iso-2768-2-tolerances/): ISO 2768-1 table 1. Consulted November 28, 2026.
- [SOLIDWORKS — Subscription Services](https://www.solidworks.com/sw/support/SubscriptionServices.html): CAM Standard included with every licence on subscription. Consulted November 28, 2026.
- [Hawk Ridge Systems (reseller) — SOLIDWORKS CAM](https://hawkridgesys.com/solidworks-cam): CAM Standard free with an active licence on subscription. Consulted November 28, 2026.
