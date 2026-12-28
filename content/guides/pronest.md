---
id: pronest
hub: software
group: cam
order: 80
mono: PN
nav: ProNest | ProNest
kicker: Logiciel · imbrication | Software · nesting
level: avance
schema: Article
tags: pronest, pronest lt, hypertherm, nesting, true hole, surecut, rapid part, plate saver, common line, bridge cutting, skeleton cut-up, remnants, plate inventory, cut charts, plasma, laser, oxyfuel, waterjet, production
related: nesting, sheetcam, plasma-cutting, consumables
fr_slug: pronest-imbrication
en_slug: pronest-nesting
fr_title: ProNest : logiciel d’imbrication plasma et laser
en_title: ProNest nesting software for plasma and laser
fr_desc: ProNest et ProNest LT d’Hypertherm : imbrication de production, chutes, True Hole, et quand SheetCam suffit encore. Guide d’atelier sourcé.
en_desc: Hypertherm ProNest and ProNest LT: production nesting, remnants, True Hole, and when SheetCam is still enough. Sourced shop guide.
reviewed: 2026-12-28
---
=== fr
**ProNest** est le logiciel de FAO et d’imbrication d’Hypertherm pour la découpe de tôle en production : plasma, laser, oxycoupage, jet d’eau. Là où [[sheetcam]] prépare surtout des parcours, ProNest gère aussi l’**utilisation des tôles**, les **chutes**, les **commandes** et les **coûts**. Il s’évalue comme une machine : il se justifie par ce qu’il fait gagner en tôle et en heures de programmation, pas par la liste de ses fonctions.

## Module 1 — Ce qu’un logiciel d’imbrication de production change à l’atelier

| Poste | Sans | Avec ProNest |
|---|---|---|
| **Programmation** | Pièce par pièce, imbrication à la main | Imbrication automatique, correction automatique des fichiers CAO, calques CAO associés aux procédés (coupe, marquage) |
| **Paramètres de coupe** | Recopiés du tableau de coupe | Paramètres du fabricant selon matière, nuance et épaisseur : espacements, kerf, vitesse, style d’entrée et de sortie |
| **Tôle** | Chutes oubliées dans le coin | Chutes de forme irrégulière définies et réutilisées, inventaire de tôles (module) |
| **Soumission** | Temps de coupe estimé à l’œil | Rapports, calcul des coûts et soumissions |

Voir [[nesting]] pour les principes de l’imbrication et [[quoting]] pour les soumissions.

## Module 2 — ProNest ou ProNest LT

| | ProNest | ProNest LT |
|---|---|---|
| Public | Production industrielle lourde, grandes entreprises | Industriel léger, découpe mécanisée en production |
| Plasma | Conventionnel **et** haute définition (XPR, HPR, HyPerformance) | Conventionnel air/oxygène (Powermax, MAXPRO) |
| Jet d’eau | Dont **biseau** (OMAX) | Coupe droite seulement |
| Laser | Oui | Certaines machines seulement (selon la commande) |
| Oxycoupage | Oui | Oui |
| Technologies SureCut (True Hole, Rapid Part, PlateSaver, True Bevel) | **Oui** | Non |
| Licence | Perpétuelle, abonnement ou réseau, selon l’offre | **Abonnement**, essai gratuit de 7 jours |

Les modules et les prix varient : demandez une démonstration à un distributeur et testez **sur vos propres pièces**.

> [!TIP] Avant la démonstration, préparez trois vrais travaux de l’atelier (un simple, un mélangé, un difficile) avec leur taux d’utilisation actuel et leur temps de programmation. C’est la seule comparaison qui compte.

## Module 3 — Les technologies Hypertherm (SureCut)

Elles ne fonctionnent qu’avec le bon couple source plasma + commande + ProNest, et sont appliquées automatiquement, sans intervention de l’opérateur :

- **True Hole** : procédé breveté pour l’**acier doux** qui réduit presque complètement la conicité des trous et améliore leur rondeur. Il combine gaz, débit, ampérage, méthode de perçage, entrée et sortie, vitesses variables sur le trou et fin d’arc. Les trous sont alors souvent prêts pour un boulon sans perçage.
- **Rapid Part** : réduit le temps entre deux coupes (parcours plus courts, moins de remontées complètes du Z pour éviter les pièces basculées).
- **PlateSaver** (sources XPR) : entrées plus courtes et perçage en mouvement pour rapprocher les pièces. L’exemple d’Hypertherm sur des pièces carrées passe de 40 pièces (56 % d’utilisation) à 50 pièces (70 %).
- **True Bevel** : réduit le temps de réglage de la coupe en biseau. Voir [[plasma-bevel]].

> [!WARN] Ces technologies ont des exigences matérielles et logicielles (source, torche, commande, version). Vérifiez votre configuration exacte avec le distributeur avant de compter dessus dans une soumission.

## Module 4 — Les techniques de coupe qui économisent perçages et temps

Dans ProNest, elles sont regroupées dans un module optionnel (Advanced Productivity Pack) :

- **Coupe en ligne commune** : deux pièces voisines partagent une coupe. Moins de perçages, moins de longueur coupée, mais il faut des pièces à bords droits et un réglage de kerf précis.
- **Coupe en chaîne et pontage** : on enchaîne plusieurs pièces avec un seul perçage. Le perçage est l’endroit où les consommables s’usent le plus : moins de perçages, plus de vie de buse et d’électrode.
- **Découpe du squelette** (Skeleton Cut-up) : la tôle restante est coupée en morceaux manipulables à la fin.
- **Micro-attaches** et **coupe au vol** (laser).

> [!NOTE] Une imbrication très serrée n’est utile que si la machine la coupe sans déformation ni collision avec des pièces basculées. Validez d’abord sur une tôle de production, en regardant l’opérateur travailler.

## Module 5 — Faire le calcul : est-ce que ça paie ?

> [!EXAMPLE] **Ce que vaut un point d’utilisation.** Une tôle d’acier doux de 4 × 8 pi en 1/4 po (1 220 × 2 440 × 6,35 mm) pèse environ 0,0189 m³ × 7 850 kg/m³ ≈ **148 kg**.
> - Chaque point d’utilisation gagné sur cette tôle = environ **1,5 kg** d’acier qui devient pièce au lieu de chute.
> - À 56 % d’utilisation, il reste environ 65 kg de chute ; à 70 %, environ 45 kg.
> Multipliez par le nombre de tôles par semaine et par votre prix au kilo réel : c’est le gain matière. Ajoutez les heures de programmation économisées. Comparez au coût annuel du logiciel.

Liste pour décider de passer de SheetCam à ProNest :

- [ ] Plusieurs heures par jour de programmation ou d’imbrication
- [ ] Matière chère (inox, aluminium épais) : chaque point d’utilisation compte
- [ ] Besoin de suivre les chutes et l’inventaire de tôles
- [ ] Source haute définition dont vous voulez exploiter True Hole et les autres technologies
- [ ] Soumissions fréquentes qui demandent des temps de coupe fiables

Voir aussi [[hypertherm-edge-phoenix]] pour la commande, et [[sheetcam]] pour l’option plus simple.

## Module 6 — Bien démarrer

1. **Configuration machine** : ProNest prend en charge la plupart des marques et des modèles. Le post et la configuration doivent correspondre exactement à votre commande ; c’est le travail du distributeur au départ, vérifiez-le sur un programme simple.
2. **Base de matières** : matière, nuance, épaisseur. Les paramètres de procédé en dépendent ; une erreur de nuance donne de mauvais paramètres.
3. **Chutes** : définissez-les dès le premier jour, sinon elles ne seront jamais utilisées.
4. **Premiers travaux** : comparez la coupe aux tableaux de coupe ([[cut-charts]]) et mesurez les pièces.

## Liste de vérification

- [ ] Post et configuration machine identiques à la commande
- [ ] Base de matières : matière, nuance et épaisseur justes
- [ ] Chutes définies dès le premier travail
- [ ] Première coupe comparée à la charte et mesurée
- [ ] True Hole seulement si source, torche et commande le permettent

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Acheter sur une démonstration faite avec les pièces du vendeur | Gain réel plus faible que prévu | Tester sur vos travaux |
| Mauvaise nuance ou épaisseur dans la base | Paramètres faux, mauvais fini | Base de matières à jour |
| Imbrication trop serrée | Pièces basculées, collisions, déformation | Espacements du fabricant, essai réel |
| Compter sur True Hole sans la bonne configuration | Trous coniques, perçage à refaire | Vérifier source, torche, commande |
| Chutes non enregistrées | Tôle gaspillée | Saisir les chutes à chaque travail |

## FAQ

### ProNest fonctionne-t-il avec des tables non Hypertherm ?
Oui : ProNest prend en charge la plupart des grandes marques de machines par des configurations machine. Les technologies SureCut demandent toutefois une source et une commande compatibles.

### ProNest LT suffit-il pour une table avec Powermax ?
Pour du plasma conventionnel avec une source Powermax ou MAXPRO, c’est le public visé par ProNest LT. True Hole et les autres technologies SureCut demandent ProNest.

## À valider en atelier (Michaël)

- Votre expérience ProNest (ou celle de clients) et le volume à partir duquel il se justifie.
- Le prix au kilo de la tôle à utiliser dans le calcul du module 5.

## Sources

- [Hypertherm — Logiciel d’imbrication ProNest (ProNest et ProNest LT)](https://www.hypertherm.com/solutions/about-our-products/pronest-nesting-software/), consulté le 28 novembre 2026.
- [Hypertherm — ProNest (fonctions et modules)](https://www.hypertherm.com/hypertherm/pronest/pronest-cadcam-nesting-software/), consulté le 28 novembre 2026.
- [Hypertherm — ProNest LT](https://www.hypertherm.com/hypertherm/pronest/pronest-lt-cadcam-nesting-software/), consulté le 28 novembre 2026.
- [Hypertherm — Comparaison ProNest et ProNest LT](https://www.hypertherm.com/solutions/about-our-products/pronest-nesting-software/nesting-software-comparison/), consulté le 28 novembre 2026.
- [Hypertherm — True Hole](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/true-hole/), [PlateSaver](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/platesaver/) et [Rapid Part](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/rapid-part-technology/), consulté le 28 novembre 2026.
- [The Fabricator — What is high-precision plasma cutting, exactly?](https://www.thefabricator.com/thefabricator/article/plasmacutting/what-is-high-precision-plasma-cutting-exactly-) : trous « prêts à boulonner », conicité minimale sur acier doux de calibre 10 à 1 po. Consulté le 28 novembre 2026.

=== en
**ProNest** is Hypertherm’s CAM and nesting software for production sheet and plate cutting: plasma, laser, oxyfuel, waterjet. Where [[sheetcam]] mostly prepares toolpaths, ProNest also manages **plate utilization**, **remnants**, **work orders** and **costs**. Judge it the way you’d judge a machine: it pays for itself in plate and programming hours saved, not in its feature list.

## Module 1 — What production nesting software changes in the shop

| Area | Without | With ProNest |
|---|---|---|
| **Programming** | Part by part, manual nesting | Automatic nesting, automatic CAD file correction, CAD layers mapped to processes (cut, mark) |
| **Cut parameters** | Copied from the cut chart | Maker’s parameters by material, grade and thickness: spacing, kerf, feed rate, lead-in and lead-out style |
| **Plate** | Remnants forgotten in the corner | Irregular remnants defined and reused, plate inventory (module) |
| **Quoting** | Cut time guessed | Reports, costing and quotes |

See [[nesting]] for nesting principles and [[quoting]] for quotes.

## Module 2 — ProNest or ProNest LT

| | ProNest | ProNest LT |
|---|---|---|
| Audience | Heavy industrial production, enterprise | Light industrial, mechanized production cutting |
| Plasma | Conventional **and** high definition (XPR, HPR, HyPerformance) | Conventional air/oxygen (Powermax, MAXPRO) |
| Waterjet | Including **bevel** (OMAX) | Straight cutting only |
| Laser | Yes | Select machines only (depends on the control) |
| Oxyfuel | Yes | Yes |
| SureCut technologies (True Hole, Rapid Part, PlateSaver, True Bevel) | **Yes** | No |
| Licence | Perpetual, subscription or network, depending on the offer | **Subscription**, 7-day free trial |

Modules and prices vary: ask a distributor for a demo and test **on your own parts**.

> [!TIP] Before the demo, prepare three real shop jobs (a simple one, a mixed one, a hard one) with their current utilization and programming time. That’s the only comparison that matters.

## Module 3 — Hypertherm technologies (SureCut)

They only work with the right plasma source + control + ProNest combination, and are applied automatically, without operator intervention:

- **True Hole**: a patented process for **mild steel** that virtually eliminates hole taper and improves roundness. It combines gas, flow, amperage, pierce method, lead-in and lead-out, varying speeds around the hole and arc termination. Holes are then often bolt-ready without drilling.
- **Rapid Part**: cuts time between cuts (shorter paths, fewer full Z raises to clear tipped parts).
- **PlateSaver** (XPR sources): shorter leads and a moving pierce to place parts closer. Hypertherm’s example on square parts goes from 40 parts (56% utilization) to 50 parts (70%).
- **True Bevel**: reduces bevel setup time. See [[plasma-bevel]].

> [!WARN] These technologies have hardware and software requirements (source, torch, control, version). Check your exact setup with the distributor before counting on them in a quote.

## Module 4 — Cutting techniques that save pierces and time

In ProNest they’re grouped in an optional module (Advanced Productivity Pack):

- **Common line cutting**: two neighbouring parts share one cut. Fewer pierces and less cut length, but it needs straight-edged parts and an accurate kerf setting.
- **Chain and bridge cutting**: several parts linked with a single pierce. Piercing is where consumables wear most: fewer pierces, longer nozzle and electrode life.
- **Skeleton cut-up**: the leftover sheet is cut into manageable pieces at the end.
- **Micro-joints** and **fly cutting** (laser).

> [!NOTE] A very tight nest is only useful if the machine cuts it without distortion or collisions with tipped parts. Validate on a production sheet first, watching the operator work.

## Module 5 — Run the numbers: does it pay?

> [!EXAMPLE] **What one utilization point is worth.** A 4 × 8 ft sheet of 1/4 in mild steel (1,220 × 2,440 × 6.35 mm) weighs about 0.0189 m³ × 7,850 kg/m³ ≈ **148 kg**.
> - Each utilization point gained on that sheet = about **1.5 kg** of steel that becomes parts instead of scrap.
> - At 56% utilization, about 65 kg of scrap is left; at 70%, about 45 kg.
> Multiply by sheets per week and your real price per kilo: that’s the material gain. Add programming hours saved. Compare with the software’s yearly cost.

Checklist for moving from SheetCam to ProNest:

- [ ] Several hours a day of programming or nesting
- [ ] Expensive material (stainless, thick aluminium): every utilization point counts
- [ ] Need to track remnants and plate inventory
- [ ] High-definition source whose True Hole and other technologies you want to use
- [ ] Frequent quotes that need reliable cut times

See also [[hypertherm-edge-phoenix]] for the control, and [[sheetcam]] for the simpler option.

## Module 6 — Getting started right

1. **Machine configuration**: ProNest supports most makes and models. The post and configuration must match your control exactly; that’s the distributor’s job at the start, so check it on a simple program.
2. **Material database**: material, grade, thickness. Process parameters depend on it; a wrong grade gives wrong parameters.
3. **Remnants**: define them from day one, or they’ll never be used.
4. **First jobs**: compare the cut to the cut charts ([[cut-charts]]) and measure the parts.

## Checklist

- [ ] Post and machine configuration match the control
- [ ] Material database: material, grade and thickness are right
- [ ] Remnants defined from the first job
- [ ] First cut compared with the cut chart and measured
- [ ] True Hole only if source, torch and control allow it

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Buying on a demo run with the vendor’s parts | Real gain lower than expected | Test on your jobs |
| Wrong grade or thickness in the database | Wrong parameters, poor finish | Keep the material database current |
| Nest too tight | Tipped parts, collisions, distortion | Maker’s spacing, real test |
| Counting on True Hole without the right setup | Tapered holes, drilling needed | Check source, torch, control |
| Remnants not recorded | Plate wasted | Enter remnants every job |

## FAQ

### Does ProNest work with non-Hypertherm tables?
Yes: ProNest supports most major machine brands through machine configurations. SureCut technologies still need a compatible source and control.

### Is ProNest LT enough for a table with a Powermax?
Conventional plasma with a Powermax or MAXPRO source is exactly ProNest LT’s target. True Hole and the other SureCut technologies need ProNest.

## For Michaël to review

- Your ProNest experience (or customers’) and the volume at which it pays off.
- The price per kilo of plate to use in the module 5 calculation.

## Sources

- [Hypertherm — ProNest nesting software (ProNest and ProNest LT)](https://www.hypertherm.com/solutions/about-our-products/pronest-nesting-software/), accessed November 28, 2026.
- [Hypertherm — ProNest (features and modules)](https://www.hypertherm.com/hypertherm/pronest/pronest-cadcam-nesting-software/), consulted November 28, 2026.
- [Hypertherm — ProNest LT](https://www.hypertherm.com/hypertherm/pronest/pronest-lt-cadcam-nesting-software/), consulted November 28, 2026.
- [Hypertherm — ProNest and ProNest LT comparison](https://www.hypertherm.com/solutions/about-our-products/pronest-nesting-software/nesting-software-comparison/), consulted November 28, 2026.
- [Hypertherm — True Hole](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/true-hole/), [PlateSaver](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/platesaver/) and [Rapid Part](https://www.hypertherm.com/solutions/about-our-products/surecut-technology/rapid-part-technology/), consulted November 28, 2026.
- [The Fabricator — What is high-precision plasma cutting, exactly?](https://www.thefabricator.com/thefabricator/article/plasmacutting/what-is-high-precision-plasma-cutting-exactly-): “bolt-ready” holes, minimal taper on mild steel from 10 ga. to 1 in. Consulted November 28, 2026.
