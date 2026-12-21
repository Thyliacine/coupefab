---
id: waterjet
hub: process
order: 3
nav: Jet d’eau | Waterjet
kicker: Procédé · découpe à froid | Process · cold cutting
level: debutant
schema: Article
tags: waterjet, abrasive, garnet, taper, cold cutting, haz, stone, glass, composites
related: plasma-cutting, fiber-laser, nesting, tolerances
prices: yes
fr_slug: jet-d-eau
en_slug: waterjet-cutting
fr_title: Découpe au jet d’eau : abrasif, conicité, coûts et quand le choisir
en_title: Waterjet cutting: abrasive, taper, costs and when to choose it
fr_desc: Jet d’eau pur ou abrasif, absence de zone affectée thermiquement, conicité et qualité de bord, coûts d’exploitation et matières possibles : quand le jet d’eau bat le plasma et le laser.
en_desc: Pure or abrasive waterjet, no heat-affected zone, taper and edge quality, running costs and possible materials: when waterjet beats plasma and laser.
reviewed: 2026-11-28
---
=== fr
Le jet d’eau, c’est la machine qu’on appelle quand la chaleur est interdite. Une pompe pousse l’eau à 4 000 bars et plus, un orifice en pierre précieuse la transforme en jet très fin, et pour les matières dures on y ajoute un abrasif (du grenat, presque toujours). Pas de zone affectée thermiquement, pas de bord trempé, et presque toutes les matières passent. En échange : c’est plus lent que le plasma et le laser sur l’acier mince, la coupe est un peu conique, et l’abrasif coûte cher. Ce guide explique comment le procédé fonctionne, ce qui fait la qualité du bord, et comment dessiner et commander une pièce au jet.

## Module 1 — Comment ça coupe

| Élément | Rôle | Ce qui s’use |
|---|---|---|
| Pompe haute pression (intensificateur ou entraînement direct) | Monte l’eau à la pression de coupe | Joints, clapets, cylindres haute pression |
| Orifice (saphir, rubis ou diamant) | Transforme la pression en vitesse | L’orifice lui-même ; un éclat change le jet |
| Chambre de mélange | Aspire l’abrasif dans le jet | Usure lente |
| Tube de focalisation (carbure) | Aligne et concentre le mélange eau + abrasif | Le diamètre de sortie grossit avec les heures |
| Bassin (catcher) | Absorbe l’énergie du jet sous la pièce | Grilles (lattes) et boues à vider |

> [!NOTE] Ordres de grandeur publiés par Flow : la plupart des pompes « standard » travaillent entre 55 000 et 60 000 psi (environ 3 800 à 4 100 bars) ; les pompes « HyperPressure » montent à 94 000 psi (6 500 bars). Dans un intensificateur, l’huile pousse un piston dont la face est environ 20 fois plus grande que celle du plongeur côté eau : 3 000 psi d’huile donnent environ 60 000 psi d’eau.

### Pur ou abrasif

| | Jet d’eau pur | Jet abrasif |
|---|---|---|
| Matières | Mousse, caoutchouc, joints, textiles, alimentaire, plastiques minces | Métaux, pierre, verre, céramique, composites, plastiques épais |
| Consommables | Orifice | Abrasif, tube de focalisation, orifice |
| Largeur de coupe | Très fine | Environ le diamètre du tube de focalisation |
| Vitesse | Rapide sur matières tendres | Dépend fortement de la matière et de l’épaisseur |

## Module 2 — L’abrasif

Le grenat est le plus utilisé : il donne un bon compromis entre vitesse, coût, usure du tube et faible teneur en silice. La granulométrie la plus courante est le **80 mesh**.

| Choix | Effet |
|---|---|
| Plus grossier (ex. 50 mesh) | Coupe plus agressive sur forte épaisseur ; plus d’usure du tube et plus de risque de bouchage |
| 80 mesh | Usage général |
| Plus fin (ex. 120 mesh) | Coupe plus étroite, moins d’éclats sur le verre ; plus de conicité selon OMAX |

> [!TIP] Le logiciel de coupe calcule la vitesse à partir du débit d’abrasif déclaré. Si l’abrasif change (fournisseur, granulométrie) ou si le débit réel n’est pas celui inscrit dans les réglages, la vitesse calculée est fausse. Pesez le débit réel quand la qualité dérive.

> [!WARN] L’abrasif humide bouche la trémie et la buse. Gardez les sacs au sec et ne remettez pas dans la trémie un abrasif qui a pris l’humidité.

## Module 3 — Conicité et retard du jet

Le jet perd de l’énergie en descendant dans la matière. Deux défauts en découlent :

- **La conicité** : la saignée n’a pas la même largeur en haut et en bas.
- **Le retard du jet** (*stream lag*) : la sortie du jet traîne derrière l’entrée. Dans les coins et les petits rayons, le bas de la pièce est « arrondi » ou délavé.

| Forme | Quand | Cause habituelle |
|---|---|---|
| En V (plus large en haut) | La plus courante | Vitesse élevée |
| Inversée (plus large en bas) | Matière mince, coupe lente | Le jet a trop d’énergie pour l’épaisseur |
| En tonneau (plus large au milieu) | Forte épaisseur | Jet qui s’attarde dans la coupe |

Ralentir réduit les deux défauts, sans les supprimer. Flow indique qu’une tête conventionnelle doit descendre à environ 15 % de la vitesse maximale pour tenir ± 0,13 mm (± 0,005 po) sur une épaisseur jusqu’à environ 75 mm. Les têtes inclinables (par exemple Dynamic Waterjet chez Flow) penchent le jet jusqu’à une dizaine de degrés pour envoyer la conicité du côté de la chute et compenser le retard ; elles coupent plus vite à précision égale.

> [!EXAMPLE] **Lire une conicité.** Plaque de 25 mm. On mesure la saignée : 1,20 mm en haut, 0,90 mm en bas (valeurs d’illustration).
> - Écart total : 1,20 − 0,90 = 0,30 mm, soit **0,15 mm par côté**.
> - Angle par côté : arctan(0,15 ÷ 25) ≈ **0,34°**.
> - Sur la pièce, la face du dessus est donc environ 0,15 mm plus petite que celle du dessous, de chaque côté, si la conicité va dans la pièce.
> Si cette différence dépasse la tolérance, il faut une qualité plus lente, une tête à compensation, ou une reprise d’usinage.

> [!KEY] Sur le dessin, indiquez la **face de référence** (celle qui doit être à la cote) quand la conicité compte. L’atelier placera la pièce face cotée vers le haut ou vers le bas selon sa machine.

## Module 4 — Percer et couper les matières difficiles

| Matière | Risque | Méthode courante |
|---|---|---|
| Verre, céramique | Fissure au perçage | Perçage à basse pression, ou départ de l’extérieur, ou avant-trou |
| Pierre | Éclats en sortie | Basse pression au perçage, support continu sous la pièce |
| Composites stratifiés | Délaminage au perçage | Basse pression, perçage en mouvement, avant-trou percé |
| Tôle mince | Vibration, pièces qui tombent | Lattes en bon état, petites attaches (micro-joints), tôle bridée |
| Métaux épais | Perçage long, retour d’eau | Perçage dynamique (en mouvement) selon la machine |

> [!WARN] Le jet coupe la chair aussi bien que l’acier. Une injection d’eau sous la peau est une urgence médicale, même si la plaie paraît petite. Personne ne met la main sous la tête quand la pompe est en pression.

## Module 5 — Quand choisir le jet d’eau

| Situation | Jet d’eau | Plasma | Laser fibre |
|---|---|---|---|
| Pièce trempée, titane, alliage sensible à la chaleur | Oui, aucune zone affectée | Zone affectée | Zone affectée mince |
| Verre, pierre, caoutchouc, mousse, composite | Oui | Non | Selon la matière, souvent non |
| Cuivre et laiton | Oui | Possible | Possible avec la bonne source, réfléchissant |
| Acier doux mince, volume élevé | Lent et cher | Rapide | Le plus rapide |
| Pièce qui sera usinée ou taraudée ensuite | Bon : pas de bord dur | Bord dur à reprendre | Bord légèrement durci |
| Empilage de feuilles minces | Possible, bien bridé | Non | Non |

Voir aussi [[plasma-cutting]] et [[fiber-laser]]. Sur une plaque anti-abrasion (Hardox, AR400), le jet évite la zone affectée et l’adoucissement du bord : voir [[wear-plate]].

## Module 6 — Dessiner et commander une pièce au jet

1. **DXF propre**, à l’échelle 1:1, contours fermés, sans doublons. Voir [[dxf-best-practices]].
2. **Matière et épaisseur exactes** : c’est ce qui fixe la vitesse et donc le prix.
3. **Tolérances réalistes** : demandez la capacité publiée de l’atelier ; les tolérances serrées se paient en temps de coupe.
4. **Face de référence** si la conicité compte.
5. **Petits trous** : un trou plus petit que l’épaisseur se perce mal sur certaines matières ; prévoyez de le percer ou de l’aléser ensuite si la cote compte.
6. **Coins vifs intérieurs** : impossibles ; le rayon minimal est environ celui du jet.

> [!SHOP] Le prix au jet dépend surtout du **temps de coupe** (longueur × vitesse pour la matière et la qualité demandées) et du **nombre de perçages**. Une pièce dessinée avec moins de perçages et une qualité adaptée à son usage coûte moins cher.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Demander la qualité la plus fine partout | Coupe beaucoup plus longue (Flow cite environ 15 % de la vitesse maximale pour les tolérances serrées), prix élevé | Qualité fine seulement sur les faces fonctionnelles |
| Oublier la face de référence | Conicité du mauvais côté | Indiquer la face cotée |
| Abrasif humide ou débit mal déclaré | Bouchage, vitesse calculée fausse | Abrasif sec, débit pesé |
| Tube de focalisation usé | Saignée plus large, bord rugueux | Mesurer le diamètre de sortie, remplacer |
| Verre percé à pleine pression | Fissure | Basse pression ou avant-trou |
| Lattes usées sous la tôle mince | Pièces qui basculent, collisions | Lattes en bon état, micro-joints |

## Liste de vérification

- [ ] Matière et épaisseur confirmées
- [ ] DXF fermé, 1:1, sans doublons
- [ ] Qualité de coupe choisie par face
- [ ] Face de référence indiquée
- [ ] Méthode de perçage pour les matières fragiles
- [ ] Abrasif sec, débit vérifié
- [ ] Personne près de la tête en pression

## FAQ

### Le jet d’eau est-il plus précis que le plasma ?
En général oui, surtout avec une qualité lente ou une tête à compensation. Flow publie environ ± 0,13 à 0,4 mm pour une tête conventionnelle et ± 0,03 à 0,08 mm pour sa tête à compensation. Demandez la capacité de l’atelier qui coupe.

### Pourquoi le bas de ma pièce est-il strié ?
Ce sont les marques du retard du jet. Plus on coupe vite, plus elles montent haut sur le bord. Une qualité plus lente les réduit.

### Peut-on réutiliser l’abrasif ?
Des systèmes de recyclage existent. Leur rentabilité dépend du volume consommé ; voyez avec le fabricant.

### Le jet d’eau rouille-t-il l’acier ?
L’acier doux reste mouillé après la coupe et peut marquer en surface. Séchez et protégez les pièces si elles attendent.

## À valider en atelier (Michaël)

- Ateliers de jet d’eau au Québec qui prennent de la sous-traitance (avec leur accord).
- La règle de l’atelier pour le plus petit trou coupé au jet selon l’épaisseur.

## Sources

- [Flow — Waterjet Dictionary (pression, intensificateur, conicité, retard du jet)](https://www.flowwaterjet.com/explore/waterjet-basics/waterjet-dictionary), consulté le 28 novembre 2026.
- [Flow — Selecting the Right Waterjet for Your Operation (PDF, précision par type de tête)](https://www.flowwaterjet.com/getmedia/459c7f09-0440-40c6-8a22-821f2eb9e74b/selecting-the-right-waterjet.pdf).
- [Flow — Dynamic Waterjet](https://www.flowwaterjet.com/waterjet-products/dynamic-waterjet).
- [OMAX — Not All Abrasive Is the Same](https://www.omax.com/en/media-center/tips/not-all-abrasive/).
- [GMA Garnet — Managing taper in abrasive waterjet cutting](https://gmagarnet.com/news-and-events/managing-taper-in-abrasive-waterjet-cutting).

=== en
Waterjet is the machine you call when heat is off-limits. A pump pushes water to 4,000 bar and beyond, a jewel orifice turns it into a very fine jet, and for hard materials abrasive is added (almost always garnet). No heat-affected zone, no hardened edge, and nearly any material goes through. In exchange: it is slower than plasma and laser on thin steel, the cut is slightly tapered, and abrasive is expensive. This guide explains how the process works, what drives edge quality, and how to draw and order a waterjet part.

## Module 1 — How it cuts

| Part | Job | What wears |
|---|---|---|
| High-pressure pump (intensifier or direct drive) | Brings water to cutting pressure | Seals, check valves, high-pressure cylinders |
| Orifice (sapphire, ruby or diamond) | Turns pressure into velocity | The orifice itself; a chip changes the jet |
| Mixing chamber | Draws abrasive into the jet | Slow wear |
| Focusing tube (carbide) | Aligns and focuses the water + abrasive | Exit diameter grows with hours |
| Catcher tank | Absorbs the jet’s energy under the part | Slats and sludge to clean out |

> [!NOTE] Figures published by Flow: most “standard” pumps run at 55,000–60,000 psi (about 3,800–4,100 bar); “HyperPressure” pumps reach 94,000 psi (6,500 bar). In an intensifier, oil pushes a piston whose face is about 20 times larger than the water-side plunger: 3,000 psi of oil gives about 60,000 psi of water.

### Pure or abrasive

| | Pure waterjet | Abrasive waterjet |
|---|---|---|
| Materials | Foam, rubber, gaskets, textiles, food, thin plastics | Metals, stone, glass, ceramics, composites, thick plastics |
| Consumables | Orifice | Abrasive, focusing tube, orifice |
| Kerf | Very fine | About the focusing tube bore |
| Speed | Fast on soft materials | Depends heavily on material and thickness |

## Module 2 — Abrasive

Garnet is the most used: it balances speed, cost, tube wear and low silica content. The most common size is **80 mesh**.

| Choice | Effect |
|---|---|
| Coarser (e.g. 50 mesh) | More aggressive on thick stock; more tube wear and more risk of plugging |
| 80 mesh | General purpose |
| Finer (e.g. 120 mesh) | Narrower kerf, less chipping on glass; more taper according to OMAX |

> [!TIP] The cutting software computes speed from the declared abrasive flow. If the abrasive changes (supplier, mesh) or the real flow is not what the settings say, the computed speed is wrong. Weigh the actual flow when quality drifts.

> [!WARN] Damp abrasive plugs the hopper and the nozzle. Keep bags dry and never put abrasive that took on moisture back in the hopper.

## Module 3 — Taper and stream lag

The jet loses energy as it goes down through the material. Two defects follow:

- **Taper**: the kerf is not the same width at the top and bottom.
- **Stream lag**: the jet exits behind where it enters. In corners and small radii, the bottom of the part is rounded or washed out.

| Shape | When | Usual cause |
|---|---|---|
| V (wider at top) | Most common | High speed |
| Reverse (wider at bottom) | Thin material, slow cut | Too much jet energy for the thickness |
| Barrel (wider in the middle) | Thick material | Jet lingering in the cut |

Slowing down reduces both defects without eliminating them. Flow states that a conventional head must drop to about 15% of maximum speed to hold ±0.005 in (±0.13 mm) on stock up to about 3 in thick. Tilting heads (for example Flow’s Dynamic Waterjet) lean the jet up to about ten degrees to push the taper to the scrap side and compensate for lag; they cut faster at the same accuracy.

> [!EXAMPLE] **Reading taper.** 25 mm plate. Measured kerf: 1.20 mm at the top, 0.90 mm at the bottom (illustrative values).
> - Total difference: 1.20 − 0.90 = 0.30 mm, so **0.15 mm per side**.
> - Angle per side: arctan(0.15 ÷ 25) ≈ **0.34°**.
> - On the part, the top face is about 0.15 mm smaller than the bottom face on each side, if the taper runs into the part.
> If that difference exceeds the tolerance, you need a slower quality, a compensating head, or a machining pass.

> [!KEY] On the drawing, mark the **datum face** (the one that must be on size) when taper matters. The shop will place the part datum face up or down depending on its machine.

## Module 4 — Piercing and cutting difficult materials

| Material | Risk | Common method |
|---|---|---|
| Glass, ceramic | Cracking on pierce | Low-pressure pierce, start from outside, or pre-drilled hole |
| Stone | Chipping on exit | Low pressure on pierce, continuous support under the part |
| Laminated composites | Delamination on pierce | Low pressure, moving pierce, pre-drilled hole |
| Thin sheet | Vibration, parts dropping | Good slats, small tabs (micro-joints), sheet clamped |
| Thick metal | Long pierce, splash-back | Dynamic (moving) pierce depending on the machine |

> [!WARN] The jet cuts flesh as easily as steel. Water injected under the skin is a medical emergency, even if the wound looks small. Nobody puts a hand under the head while the pump is pressurised.

## Module 5 — When to choose waterjet

| Situation | Waterjet | Plasma | Fiber laser |
|---|---|---|---|
| Hardened part, titanium, heat-sensitive alloy | Yes, no affected zone | Heat-affected zone | Thin heat-affected zone |
| Glass, stone, rubber, foam, composite | Yes | No | Depends on material, often no |
| Copper and brass | Yes | Possible | Possible with the right source, reflective |
| Thin mild steel, high volume | Slow and expensive | Fast | Fastest |
| Part to be machined or tapped afterward | Good: no hard edge | Hard edge to clean up | Slightly hardened edge |
| Stacking thin sheets | Possible, well clamped | No | No |

See also [[plasma-cutting]] and [[fiber-laser]]. On wear plate (Hardox, AR400), the jet avoids a heat-affected zone and a softened edge: see [[wear-plate]].

## Module 6 — Drawing and ordering a waterjet part

1. **Clean DXF**, 1:1 scale, closed contours, no duplicates. See [[dxf-best-practices]].
2. **Exact material and thickness**: they set the speed and therefore the price.
3. **Realistic tolerances**: ask for the shop’s published capability; tight tolerances cost cutting time.
4. **Datum face** if taper matters.
5. **Small holes**: a hole smaller than the thickness pierces poorly in some materials; plan to drill or ream it afterward if the size matters.
6. **Sharp inside corners**: impossible; the minimum radius is about the jet’s.

> [!SHOP] Waterjet price depends mostly on **cutting time** (length × speed for the material and quality requested) and the **number of pierces**. A part drawn with fewer pierces and a quality matched to its use costs less.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Asking for the finest quality everywhere | Much longer cut (Flow cites about 15% of maximum speed for tight tolerances), high price | Fine quality only on functional faces |
| Forgetting the datum face | Taper on the wrong side | Mark the dimensioned face |
| Damp abrasive or wrong declared flow | Plugging, wrong computed speed | Dry abrasive, weighed flow |
| Worn focusing tube | Wider kerf, rough edge | Measure the exit bore, replace |
| Glass pierced at full pressure | Cracking | Low pressure or pre-drilled hole |
| Worn slats under thin sheet | Parts tipping, collisions | Good slats, micro-joints |

## Checklist

- [ ] Material and thickness confirmed
- [ ] DXF closed, 1:1, no duplicates
- [ ] Cut quality chosen per face
- [ ] Datum face marked
- [ ] Pierce method for brittle materials
- [ ] Abrasive dry, flow checked
- [ ] Nobody near the head under pressure

## FAQ

### Is waterjet more accurate than plasma?
Generally yes, especially with a slow quality or a compensating head. Flow publishes about ±0.13–0.4 mm for a conventional head and ±0.03–0.08 mm for its compensating head. Ask the cutting shop for its capability.

### Why is the bottom of my part striated?
Those are stream-lag marks. The faster the cut, the higher they climb up the edge. A slower quality reduces them.

### Can abrasive be reused?
Recycling systems exist. Whether they pay depends on how much you use; check with the maker.

### Does waterjet rust steel?
Mild steel stays wet after cutting and can mark on the surface. Dry and protect parts if they will sit.

## For Michaël to review

- Quebec waterjet shops that take subcontract work (with their agreement).
- The shop rule for the smallest hole cut on the waterjet for a given thickness.

## Sources

- [Flow — Waterjet Dictionary (pressure, intensifier, taper, stream lag)](https://www.flowwaterjet.com/explore/waterjet-basics/waterjet-dictionary), consulted November 28, 2026.
- [Flow — Selecting the Right Waterjet for Your Operation (PDF, accuracy by head type)](https://www.flowwaterjet.com/getmedia/459c7f09-0440-40c6-8a22-821f2eb9e74b/selecting-the-right-waterjet.pdf).
- [Flow — Dynamic Waterjet](https://www.flowwaterjet.com/waterjet-products/dynamic-waterjet).
- [OMAX — Not All Abrasive Is the Same](https://www.omax.com/en/media-center/tips/not-all-abrasive/).
- [GMA Garnet — Managing taper in abrasive waterjet cutting](https://gmagarnet.com/news-and-events/managing-taper-in-abrasive-waterjet-cutting).
