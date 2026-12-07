---
id: drilling-reaming
hub: fundamentals
order: 6
nav: Perçage, alésoir et forets de taraudage | Drilling, reaming and tap drills
kicker: Fondamentaux · trous | Fundamentals · holemaking
level: debutant
schema: HowTo
tags: perçage, foret, pointage, alésoir, foret de taraudage, G81, G83, débourrage, drilling, reaming, tap drill
related: canned-cycles, threading, shop-math, feeds-speeds
reviewed: 2026-12-07
status: brouillon
published: 2026-11-28
fr_slug: percage-alesoir-foret-taraudage
en_slug: drilling-reaming-tap-drills
fr_title: Perçage, alésoir et forets de taraudage : des trous droits, à la cote, du premier coup
en_title: Drilling, reaming and tap drills: straight, on-size holes the first time
fr_desc: Pointer, percer, débourrer, aléser : angles de pointe, longueur de pointe, choix du cycle (G81, G82, G83, G73), tables de forets de taraudage métriques et impériales, et les pièges qui cassent les forets.
en_desc: Spot, drill, peck, ream: point angles, tip length, choosing the cycle (G81, G82, G83, G73), metric and imperial tap drill charts, and the traps that break drills.
---
=== fr
Un trou, ça a l’air simple jusqu’au jour où le foret casse au fond d’une pièce presque finie. La plupart des problèmes de perçage viennent de trois choses : un mauvais pointage, des copeaux qui ne sortent pas, et un trou percé « à la cote » alors qu’il fallait l’aléser. Ce guide suit l’ordre réel des opérations : pointer, percer, débourrer, finir.

## Pointer : le trou commence avant le foret

Le pointage crée un départ qui empêche le foret de « marcher » sur la surface.

- **Foret à pointer (spot drill)** : pour un foret carbure, choisissez un angle de pointage **égal ou légèrement supérieur** à l’angle de pointe du foret (par exemple 140° pour un foret de 140°). Le centre du foret touche en premier ; avec un angle plus petit, ce sont les coins du foret qui attaquent, et le carbure s’écaille.
- **Pointage à 90°** : pratique avec des forets HSS quand on veut en même temps un chanfrein d’entrée.
- **Foret à centrer** : conçu pour les trous de centre de tour (pointe de contre-poupée), pas pour le pointage général : sa petite pointe pilote est fragile.

> [!TIP] Pointez juste assez profond pour laisser un petit chanfrein au bord du trou : l’opération d’ébavurage est alors déjà faite.

## Choisir le foret et calculer la longueur de pointe

| Angle de pointe | Usage courant | Longueur de pointe ≈ |
|---|---|---|
| 118° | Forets HSS d’usage général, acier doux, aluminium | 0,30 × D |
| 135° | HSS ou cobalt à pointe fendue, aciers plus durs, inox | 0,21 × D |
| 140° | Fréquent sur les forets carbure | 0,18 × D |

> [!FORMULA] longueur de pointe = (D / 2) / tan(angle de pointe / 2)

> [!EXAMPLE] Trou débouchant de 20 mm dans une plaque, foret de 10 mm à 118° : la pointe mesure 0,30 × 10 = 3,0 mm. Programmez au moins Z −23 (épaisseur + pointe) plus une petite marge pour sortir proprement, et vérifiez qu’il y a de l’espace sous la pièce.

> [!WARN] Sur un trou borgne, la profondeur du dessin est presque toujours la profondeur **au plein diamètre**. Ajoutez la longueur de pointe au Z, sinon la partie filetable ou cylindrique sera trop courte.

## Choisir le cycle

Les cycles fixes sont détaillés dans [[canned-cycles]]. Le choix, en pratique :

| Situation | Cycle | Pourquoi |
|---|---|---|
| Trou peu profond, copeaux qui sortent bien | G81 | Perçage simple, le plus rapide |
| Lamage, fond plat, chanfrein au fond | G82 | Temporisation au fond pour nettoyer |
| Trou profond, copeaux qui bourrent | G83 | Débourrage complet : l’outil sort du trou à chaque passe |
| Matière qui fait de longs copeaux, profondeur moyenne | G73 | Brise-copeaux : petit recul sans sortir du trou |

À partir de quelle profondeur débourrer ? Ça dépend du foret : un foret hélicoïdal standard commence souvent à avoir du mal à évacuer au-delà de quelques diamètres, alors qu’un foret carbure à arrosage central est conçu pour percer profond sans débourrage. **Suivez la fiche du fabricant**.

> [!TIP] Un foret qui « crie » ou qui laisse des copeaux bleuis dans les goujures, c’est un trou qui bourre. Passez de G81 à G73, puis à G83 si ça ne suffit pas, avant de toucher à l’avance.

## Avances et vitesses en perçage

Les formules sont les mêmes qu’en fraisage, sauf que l’avance se pense **par tour** (fn) :

> [!FORMULA] n = Vc × 1000 / (π × D) · vf = fn × n

> [!EXAMPLE] Foret carbure de 8 mm, fiche du fabricant : Vc = 80 m/min et fn = 0,15 mm/tr (valeurs d’exemple). n = 80 000 / (π × 8) ≈ 3 183 tr/min ; vf = 0,15 × 3 183 ≈ 477 mm/min.

Voir [[feeds-speeds]] pour l’origine des chiffres.

## Forets de taraudage

Pour les filets métriques à pas gros, la règle d’atelier donne très près des tables des fabricants :

> [!FORMULA] foret de taraudage métrique ≈ diamètre nominal − pas

| Métrique (pas gros) | Foret | Impérial (UNC / UNF) | Foret |
|---|---|---|---|
| M3 × 0,5 | 2,5 mm | #10-24 UNC | #25 (0,1495 po) |
| M4 × 0,7 | 3,3 mm | #10-32 UNF | #21 (0,159 po) |
| M5 × 0,8 | 4,2 mm | 1/4-20 UNC | #7 (0,201 po) |
| M6 × 1 | 5,0 mm | 1/4-28 UNF | #3 (0,213 po) |
| M8 × 1,25 | 6,8 mm | 5/16-18 UNC | F (0,257 po) |
| M10 × 1,5 | 8,5 mm | 3/8-16 UNC | 5/16 po (0,3125) |
| M12 × 1,75 | 10,2 mm | 1/2-13 UNC | 27/64 po (0,4219) |

Ces valeurs correspondent aux tables d’environ 75 % de filet pour tarauds à coupe. **Les tarauds à refouler (formage) demandent un foret plus gros** : prenez la table du fabricant du taraud. Le taraudage lui-même est traité dans [[threading]].

## Aléser à la cote

Un foret ne fait pas un trou précis : il coupe généralement un peu plus grand que son diamètre et peut dévier. Pour une tolérance serrée (par exemple un H7 pour une goupille), on perce plus petit, puis on finit à l’**alésoir** ou à l’outil d’alésage.

1. **Percer sous-cote** en laissant la surépaisseur recommandée par le fabricant de l’alésoir (généralement quelques dixièmes de millimètre au diamètre, selon la taille).
2. **Aléser** avec la vitesse et l’avance de la fiche. Règle d’atelier courante : un alésoir tourne plus lentement qu’un foret du même diamètre, avec une avance par tour plus forte. Trop peu de matière à enlever fait frotter l’alésoir et donne un trou trop petit ou glacé.
3. **Ressortir à l’avance**, pas en rapide, pour ne pas marquer la paroi.
4. **Contrôler** au tampon lisse (entre / n’entre pas) ou à l’alésomètre. Voir [[measuring-inspection]].

> [!WARN] Ne jamais tourner un alésoir à l’envers dans le trou : les arêtes s’émoussent immédiatement.

## Erreurs fréquentes

- Pointer à 90° avant un foret carbure à 140° : coins écaillés.
- Oublier la longueur de pointe sur un trou borgne ou débouchant.
- Percer profond en G81 avec un foret standard : copeaux bourrés, foret cassé.
- Percer « à la cote » un trou tolérancé au lieu de l’aléser.
- Prendre la table de forets de taraudage d’un taraud à coupe pour un taraud à refouler.
- Laisser trop peu de matière à l’alésoir.

## Liste de vérification

- [ ] Trou pointé (angle adapté au foret) avant de percer, surtout sur une face inclinée ou brute
- [ ] Profondeur au plein diamètre + longueur de pointe, et une marge de sortie sur un trou débouchant
- [ ] Cycle selon les copeaux et la fiche du foret : G81 peu profond, G82 fond à nettoyer, G73 longs copeaux, G83 trou profond
- [ ] Vc et avance **par tour** prises sur la fiche du foret, pas copiées d’une fraise
- [ ] Foret de taraudage : nominal − pas pour un métrique à coupe, ou la table du fabricant ; taraud à refouler = foret plus gros
- [ ] Alésage : surépaisseur demandée par l’alésoir, sortie à l’avance (pas en rapide), jamais en marche arrière dans le trou

## FAQ

### Puis-je pointer avec une fraise à chanfreiner ?
Oui, si son angle convient au foret et que sa pointe n’est pas tronquée au point de laisser un téton. C’est courant pour combiner pointage et chanfrein.

### Comment percer un trou débouchant sans éclat à la sortie ?
Réduisez l’avance pour les derniers millimètres (la FAO peut le faire), et appuyez la pièce sur un martyr ou une cale.

## À valider en atelier (Michaël)

- Les surépaisseurs d’alésage et les marques d’alésoirs utilisées à l’atelier.
- Confirmer les cycles de débourrage préférés selon les matières courantes.

## Sources

- [Sandvik Coromant — Drilling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/drilling-formulas-definitions), consulté le 28 novembre 2026.
- [Harvey Performance — Spot Drilling: The First Step to Precision Drilling](https://www.harveyperformance.com/in-the-loupe/choosing-spot-drill/), consulté le 28 novembre 2026.
- [Guhring — Tap drill sizes, metric (PDF)](https://guhring.com/media/support/Tapping-Tap-Drill-Sizes-Metric.pdf), consulté le 28 novembre 2026.
- [Guhring — Tap drill sizes, UNC/UNF (PDF)](https://guhring.com/media/support/Tapping-Tap-Drill-Sizes-UNC-UNF.pdf), consulté le 28 novembre 2026.
- [OSG — Tap drill sizes and pitch diameter limits (PDF)](https://res.cloudinary.com/osg-usa-inc/image/upload/v1717093846/Literature/03%20-%20Charts%20and%20Guides/OSG_-_Chart_-_Tap_Drill_Size_and_Pitch_Diameter_Limit_-_Vol_3_-_2024_-_IA.pdf) : diamètres de perçage pour 60–80 % de filet (UNC/UNF). Consulté le 28 novembre 2026.
- [Cutwel — Spot drills vs centre drills](https://www.cutwel.co.uk/blog/spot-drills-vs-centre-drills) : angle de pointage, foret à centrer réservé aux pointes de tour. Consulté le 28 novembre 2026.
- [Gammons Hoaglund — Reaming guide](https://gammons.com/reaming-guide) : surépaisseur (~3 % du diamètre), ne jamais tourner à l’envers, sortie en avance. Consulté le 28 novembre 2026.
- [Travers Tool — How to use a reamer](https://solutions.travers.com/metalworking-machining/holemaking/how-to-use-a-reamer-tips-for-reaming-a-hole-with-a-hand-reamer) : 1/2 à 2/3 de la vitesse du foret, avance doublée, surépaisseur 2–4 %. Consulté le 28 novembre 2026.
=== en
A hole looks simple until the day the drill snaps at the bottom of an almost-finished part. Most drilling problems come from three things: a bad spot, chips that don’t get out, and a hole drilled “to size” when it should have been reamed. This guide follows the real order of operations: spot, drill, peck, finish.

## Spotting: the hole starts before the drill

The spot gives the drill a start so it doesn’t “walk” across the surface.

- **Spot drill**: for a carbide drill, pick a spot angle **equal to or slightly larger** than the drill’s point angle (for example 140° for a 140° drill). The centre of the drill touches first; with a smaller angle the drill’s corners hit first and the carbide chips.
- **90° spot**: handy with HSS drills when you also want an entry chamfer.
- **Centre drill**: made for lathe centre holes (tailstock centre), not for general spotting: its small pilot tip is fragile.

> [!TIP] Spot just deep enough to leave a small chamfer at the edge of the hole: the deburring operation is then already done.

## Choosing the drill and working out tip length

| Point angle | Common use | Tip length ≈ |
|---|---|---|
| 118° | General-purpose HSS, mild steel, aluminum | 0.30 × D |
| 135° | Split-point HSS or cobalt, harder steels, stainless | 0.21 × D |
| 140° | Common on carbide drills | 0.18 × D |

> [!FORMULA] tip length = (D / 2) / tan(point angle / 2)

> [!EXAMPLE] 20 mm through hole in plate, 10 mm 118° drill: the tip is 0.30 × 10 = 3.0 mm. Program at least Z −23 (thickness + tip) plus a small margin to break through cleanly, and make sure there’s clearance under the part.

> [!WARN] On a blind hole, the print depth is almost always the **full-diameter** depth. Add the tip length to Z, or the threadable or cylindrical length will be too short.

## Choosing the cycle

Canned cycles are covered in [[canned-cycles]]. In practice:

| Situation | Cycle | Why |
|---|---|---|
| Shallow hole, chips clear easily | G81 | Plain drilling, fastest |
| Counterbore, flat bottom, chamfer at the bottom | G82 | Dwell at the bottom to clean up |
| Deep hole, chips packing | G83 | Full peck: the tool leaves the hole every peck |
| Stringy material, medium depth | G73 | Chip break: small retract without leaving the hole |

When should you peck? It depends on the drill: a standard twist drill often starts struggling to clear chips beyond a few diameters, while a through-coolant carbide drill is designed to drill deep without pecking. **Follow the maker’s data sheet**.

> [!TIP] A drill that squeals or leaves blued chips in the flutes is a hole that’s packing. Go from G81 to G73, then G83 if that’s not enough, before touching the feed.

## Feeds and speeds for drilling

Same formulas as milling, except feed is thought of **per revolution** (fn):

> [!FORMULA] n = Vc × 1000 / (π × D) · vf = fn × n

> [!EXAMPLE] 8 mm carbide drill, maker’s sheet: Vc = 80 m/min and fn = 0.15 mm/rev (example values). n = 80,000 / (π × 8) ≈ 3,183 rpm; vf = 0.15 × 3,183 ≈ 477 mm/min.

See [[feeds-speeds]] for where the numbers come from.

## Tap drills

For coarse metric threads, the shop rule lands very close to the tool makers’ charts:

> [!FORMULA] metric tap drill ≈ nominal diameter − pitch

| Metric (coarse) | Drill | Imperial (UNC / UNF) | Drill |
|---|---|---|---|
| M3 × 0.5 | 2.5 mm | #10-24 UNC | #25 (0.1495 in) |
| M4 × 0.7 | 3.3 mm | #10-32 UNF | #21 (0.159 in) |
| M5 × 0.8 | 4.2 mm | 1/4-20 UNC | #7 (0.201 in) |
| M6 × 1 | 5.0 mm | 1/4-28 UNF | #3 (0.213 in) |
| M8 × 1.25 | 6.8 mm | 5/16-18 UNC | F (0.257 in) |
| M10 × 1.5 | 8.5 mm | 3/8-16 UNC | 5/16 in (0.3125) |
| M12 × 1.75 | 10.2 mm | 1/2-13 UNC | 27/64 in (0.4219) |

These values match the roughly 75%-thread charts for cutting taps. **Form (roll) taps need a bigger drill**: use the tap maker’s chart. Tapping itself is covered in [[threading]].

## Reaming to size

A drill doesn’t make a precise hole: it usually cuts slightly oversize and can wander. For a tight tolerance (an H7 for a dowel pin, say), drill undersize, then finish with a **reamer** or a boring tool.

1. **Drill undersize**, leaving the stock recommended by the reamer maker (usually a few tenths of a millimetre on diameter, depending on size).
2. **Ream** at the speed and feed on the data sheet. A common shop rule: a reamer runs slower than a drill of the same size, with a higher feed per rev. Too little stock makes the reamer rub and leaves an undersize or glazed hole.
3. **Retract at feed**, not rapid, so you don’t mark the wall.
4. **Check** with a plain plug gauge (go / no-go) or a bore gauge. See [[measuring-inspection]].

> [!WARN] Never turn a reamer backwards in the hole: the edges dull instantly.

## Common mistakes

- Spotting at 90° before a 140° carbide drill: chipped corners.
- Forgetting tip length on a blind or through hole.
- Drilling deep with G81 and a standard drill: packed chips, broken drill.
- Drilling a toleranced hole “to size” instead of reaming it.
- Using a cutting-tap drill chart for a form tap.
- Leaving too little stock for the reamer.

## Checklist

- [ ] Hole spotted (angle suited to the drill) before drilling, especially on an angled or rough face
- [ ] Full-diameter depth plus point length, and a breakthrough allowance on a through hole
- [ ] Cycle matched to the chips and the drill’s data sheet: G81 shallow, G82 to clean a bottom, G73 stringy chips, G83 deep
- [ ] Vc and feed **per revolution** from the drill’s data sheet, not copied from an end mill
- [ ] Tap drill: nominal minus pitch for a metric cutting tap, or the maker’s chart; a forming tap needs a larger drill
- [ ] Reaming: stock allowance the reamer asks for, retract at feed (not rapid), never run the reamer backwards in the hole

## FAQ

### Can I spot with a chamfer mill?
Yes, if its angle suits the drill and its tip isn’t truncated so much that it leaves a pip. It’s a common way to combine spotting and chamfering.

### How do I drill a through hole without blowout at the exit?
Reduce the feed for the last few millimetres (CAM can do it) and back the part with a sacrificial plate or parallel.

## For Michaël to review

- Reaming allowances and reamer brands used in the shop.
- Confirm the preferred peck cycles for the usual materials.

## Sources

- [Sandvik Coromant — Drilling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/drilling-formulas-definitions), consulted November 28, 2026.
- [Harvey Performance — Spot Drilling: The First Step to Precision Drilling](https://www.harveyperformance.com/in-the-loupe/choosing-spot-drill/), consulted November 28, 2026.
- [Guhring — Tap drill sizes, metric (PDF)](https://guhring.com/media/support/Tapping-Tap-Drill-Sizes-Metric.pdf), consulted November 28, 2026.
- [Guhring — Tap drill sizes, UNC/UNF (PDF)](https://guhring.com/media/support/Tapping-Tap-Drill-Sizes-UNC-UNF.pdf), consulted November 28, 2026.
- [OSG — Tap drill sizes and pitch diameter limits (PDF)](https://res.cloudinary.com/osg-usa-inc/image/upload/v1717093846/Literature/03%20-%20Charts%20and%20Guides/OSG_-_Chart_-_Tap_Drill_Size_and_Pitch_Diameter_Limit_-_Vol_3_-_2024_-_IA.pdf): tap drill diameters for 60–80% thread (UNC/UNF). Consulted November 28, 2026.
- [Cutwel — Spot drills vs centre drills](https://www.cutwel.co.uk/blog/spot-drills-vs-centre-drills): spot angle; centre drills are for lathe centres. Consulted November 28, 2026.
- [Gammons Hoaglund — Reaming guide](https://gammons.com/reaming-guide): stock (~3% of diameter), never reverse, feed-out retract. Consulted November 28, 2026.
- [Travers Tool — How to use a reamer](https://solutions.travers.com/metalworking-machining/holemaking/how-to-use-a-reamer-tips-for-reaming-a-hole-with-a-hand-reamer): 1/2 to 2/3 drill speed, double feed, 2–4% stock. Consulted November 28, 2026.
