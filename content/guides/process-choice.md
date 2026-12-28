---
id: process-choice
hub: process
order: 0
nav: Choisir le procédé de coupe | Choosing a cutting process
kicker: Procédé · plasma, laser, oxycoupage, jet d’eau | Process · plasma, laser, oxyfuel, waterjet
level: debutant
schema: Article
status: brouillon
tags: plasma, laser, fiber laser, oxyfuel, waterjet, process choice, cutting process, thickness, haz, cut quality, hypertherm, trumpf, flow, esab
related: plasma-cutting, fiber-laser, oxyfuel, waterjet
prices: no
fr_slug: plasma-laser-oxycoupage-jet-d-eau
en_slug: plasma-laser-oxyfuel-waterjet
fr_title: Choisir plasma, laser, oxycoupage ou jet d’eau
en_title: Choose plasma, laser, oxyfuel or waterjet
fr_desc: Plasma, laser fibre, oxycoupage ou jet d’eau : matière, épaisseur, qualité de bord et chaleur, d’après Hypertherm, Trumpf, ESAB et Flow.
en_desc: Plasma, fiber laser, oxyfuel or waterjet: material, thickness, edge quality and heat, from Hypertherm, Trumpf, ESAB and Flow.
reviewed: 2026-12-28
---
=== fr
**Brouillon — à réviser par Michaël.** Ce guide aide à choisir un procédé de découpe. Il ne remplace pas la charte de la machine réellement installée.

Un atelier québécois qui coupe de la tôle se fait souvent poser la même question : plasma, laser fibre, oxycoupage ou jet d’eau ? Il n’y a pas de gagnant unique. Hypertherm le dit clairement : chaque procédé a des forces et des limites, et parfois la bonne réponse est d’en combiner deux. Ce guide reprend les comparaisons publiées par les fabricants, sans inventer de vitesse ni d’épaisseur « magique ».

## Module 1 — Quatre procédés, quatre familles

| Procédé | Famille | Ce qui coupe | Guides |
|---|---|---|---|
| Plasma | Thermique | Un arc de gaz ionisé fond le métal ; le jet le chasse | [[plasma-cutting]] |
| Laser fibre | Thermique | Un faisceau concentré fond ou vaporise ; un gaz d’assistance chasse la matière | [[fiber-laser]] |
| Oxycoupage | Thermique (chimique) | La flamme porte l’acier à l’inflammation ; l’oxygène l’oxyde | [[oxyfuel]] |
| Jet d’eau | Érosif | L’eau, souvent avec abrasif, use la matière | [[waterjet]] |

Hypertherm classe le plasma, l’oxycoupage et le laser comme procédés thermiques, et le jet d’eau comme procédé érosif. La chaleur change le bord, la zone affectée et les opérations suivantes (soudage, taraudage, peinture).

## Module 2 — Ce que chaque procédé peut couper

| Procédé | Matières (selon le fabricant) | Limite à retenir |
|---|---|---|
| Plasma | Métaux conducteurs : acier, inox, aluminium, cuivre, laiton, titane | Hypertherm : le plasma ne coupe que les métaux conducteurs |
| Laser | Trumpf : métaux courants, et aussi certains non-métaux (plastique, verre, bois, céramique) selon la machine | Surface en bon état ; Hypertherm note des limites sur tôle rouillée ou peinte |
| Oxycoupage | ESAB : seulement l’acier (bas carbone, acier doux, certains faiblement alliés) | Pas l’inox, pas l’aluminium, pas le cuivre |
| Jet d’eau | Flow : jet abrasif pour métaux, verre, pierre, composites ; jet pur pour matières molles | Presque tout, y compris ce que la chaleur abîme |

> [!WARN] L’oxycoupage n’est pas un procédé « pour tout métal épais ». ESAB et Hypertherm le limitent à l’acier au carbone. Pour l’inox ou l’aluminium épais, on regarde le plasma, le laser ou le jet d’eau.

## Module 3 — Épaisseur : les fourchettes publiées, pas une règle d’atelier

Ces chiffres viennent des pages fabricants citées. Ils décrivent **où le procédé est souvent le plus à l’aise**, pas la capacité de votre machine. La capacité réelle se lit dans la charte de la source, de la tête et des consommables installés.

| Procédé | Fourchette publiée | Source |
|---|---|---|
| Plasma | Hypertherm : surtout le métal entre 6 et 80 mm (1/4 po à 3 po) ; jusqu’à 80 mm | Hypertherm, *Choosing a cutting process* |
| Oxycoupage | Hypertherm : surtout l’acier épais, 50 mm (2 po) et plus ; ESAB : acier de 0,5 mm à 250 mm | Hypertherm ; ESAB |
| Laser | Hypertherm : souvent 6 mm et moins, parfois jusqu’à 30 mm ; Trumpf : 0,5 mm à plus de 30 mm selon la machine | Hypertherm ; Trumpf |
| Jet d’eau | Hypertherm : jusqu’à 305 mm (12 po), plus épais avec un support adapté | Hypertherm ; Flow |

Hypertherm ajoute que l’oxycoupage peut techniquement couper plus mince, mais qu’il n’est pas pratique sur la tôle : moins précis, zone affectée large, plus lent. Pour cette raison, Hypertherm écrit que l’oxycoupage sert en général au-delà de 50 mm.

Trumpf précise aussi que la découpe laser à l’oxygène (*flame cutting*) sert surtout l’acier doux, y compris au-delà de 30 mm, et que la découpe à l’azote (*fusion cutting*) donne un bord sans oxyde, surtout utile en tôle mince.

## Module 4 — Qualité de bord, chaleur et opérations suivantes

Hypertherm juge une coupe sur l’angularité, le kerf, la tolérance, la zone affectée thermiquement, les scories et l’état de surface. Dans son tableau comparatif :

| Critère | Plasma | Oxycoupage | Laser | Jet d’eau |
|---|---|---|---|---|
| Qualité de coupe | Très bonne | Très bonne | Excellente | Exceptionnelle |
| Zone affectée | Plus large | Plus large | Plus étroite | Aucune |
| Vitesse à l’épaisseur idéale | Rapide | Rapide, après préchauffage | Rapide | Lente |
| Enceinte de sécurité | Non | Non | Oui | Non |
| Tôle rouillée ou peinte | Oui | Oui | Avec limites | Oui |

Le laser fibre, selon Trumpf, coupe sans contact : saignée à peine plus large que le faisceau, détails fins, peu de reprise. En contrepartie, Hypertherm indique qu’une enceinte de sécurité est requise, et le guide laser de CoupeFab rappelle la classe 4.

Le jet d’eau, selon Flow, n’a pas de zone affectée thermiquement. C’est le procédé à regarder quand la pièce est trempée, sensible à la chaleur, ou faite d’une matière que le plasma et le laser ne coupent pas proprement. Flow note aussi une conicité et un retard du jet ; on les réduit en ralentissant.

> [!TIP] Demandez la qualité **dont la pièce a besoin**, pas la plus belle coupe possible. Hypertherm rappelle qu’on peut parfois échanger un peu de qualité contre du débit, et qu’un bord prêt à souder évite du meulage.

## Module 5 — Vitesse et coût : ce que les fabricants publient

Hypertherm compare le plasma et l’oxycoupage ainsi : sur les calibres, le plasma serait environ **12 fois** plus rapide ; jusqu’à 1 po, environ **2 fois** plus rapide ; les perçages plasma sont aussi plus courts. Ce sont des ordres de grandeur Hypertherm, pas des temps de devis.

Côté investissement, Hypertherm classe en général : oxycoupage le moins cher, puis plasma et jet d’eau, laser le plus cher. Les coûts d’exploitation du jet d’eau sont indiqués plus élevés ($$$). Aucun prix d’achat ni taux horaire n’est repris ici : ils dépendent de la machine, du gaz, de l’abrasif et de l’atelier. Voir [[quoting]] et [[shop-rates-quebec]].

Hypertherm insiste aussi : le coût utile est le **coût par pièce** ou par pied coupé, pas seulement le coût horaire. Une machine lente qui évite le meulage peut coûter moins cher au total.

## Module 6 — Démarche pour choisir

1. **Lire la matière.** Acier au carbone, inox, aluminium, cuivre, composite, pierre ? Si ce n’est pas de l’acier, l’oxycoupage sort de la liste.
2. **Lire l’épaisseur réelle**, en décimale, pas seulement le calibre. Voir [[sheet-gauges]].
3. **Nommer la qualité de bord** : pièce visible, bord à souder, trou à tarauder, pièce trempée.
4. **Vérifier la chaleur.** Zone affectée interdite → jet d’eau. Bord sans oxyde pour peinture ou soudure → laser à l’azote, selon Trumpf.
5. **Comparer à la machine déjà en atelier**, ou au sous-traitant. Une table plasma bien réglée bat souvent un laser mal adapté, et l’inverse est vrai pour les petits trous.
6. **Lire la charte du fabricant** pour cette épaisseur : perçage, production, séparation. Hypertherm distingue ces trois capacités ; pour une table CNC, on regarde le perçage et la production.
7. **Faire un coupon** si le choix n’est pas évident : un carré et un trou, mesurés. Voir [[kerf]].

> [!EXAMPLE] **Support en acier doux de 12 mm, trous de boulon, petite série.** Hypertherm place le plasma dans sa zone 6–80 mm. Le laser peut convenir si les trous doivent être très ronds et le bord sans reprise. L’oxycoupage reste possible, mais Hypertherm le juge moins pratique sous 50 mm. Le jet d’eau coupe, plus lentement. Le choix se tranche avec la charte de la machine et un coupon, pas avec ce tableau seul.

## Module 7 — Sécurité, en une ligne par procédé

- **Plasma** : arc, UV, fumées (inox : chrome ; galvanisé : zinc), bruit. Captation avant d’allumer. Voir [[safety]].
- **Laser** : classe 4 ; enceinte ou zone contrôlée ; Hypertherm indique qu’une enceinte est requise. Voir [[fiber-laser]].
- **Oxycoupage** : gaz combustibles, oxygène, retours de flamme. Voir [[oxyfuel]].
- **Jet d’eau** : le jet coupe la chair ; personne sous la tête en pression. Voir [[waterjet]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Choisir seulement sur l’épaisseur maximale | Coupe lente, bord hors qualité | Lire perçage et production dans la charte |
| Oxycouper de l’inox ou de l’aluminium | Pas de coupe utile | Plasma, laser ou jet d’eau |
| Laser sur tôle rouillée sans essai | Coupe irrégulière | Nettoyer, ou autre procédé ; Hypertherm note des limites |
| Ignorer la zone affectée sur une pièce trempée | Dureté et cote perdues | Jet d’eau, ou reprise d’usinage prévue |
| Comparer deux devis au taux horaire seulement | Mauvais procédé « moins cher » | Coût par pièce, reprise comprise |
| Copier une vitesse d’un autre atelier | Scories, biseau, pièces hors cote | Charte de la machine installée |

## Liste de vérification

- [ ] Matière confirmée (et conductrice, si plasma)
- [ ] Épaisseur réelle mesurée, pas seulement le calibre
- [ ] Qualité de bord et opérations suivantes écrites (soudure, peinture, taraudage)
- [ ] Zone affectée thermiquement acceptable, ou jet d’eau envisagé
- [ ] Procédé compatible avec la matière (oxycoupage = acier seulement)
- [ ] Charte du fabricant lue pour cette machine et cette épaisseur
- [ ] Coupon prévu si le choix ou la cote est serré
- [ ] Sécurité du procédé retenue (fumées, laser classe 4, gaz, jet)

## FAQ

### Le laser remplace-t-il toujours le plasma ?
Non. Hypertherm place le laser surtout sur la tôle mince et les pièces à tolérance serrée, et le plasma sur le métal d’environ 6 à 80 mm. Pour de petits trous précis, le laser fibre fait souvent mieux ; pour de la plaque moyenne en atelier général, le plasma reste courant. Voir [[fiber-laser]] et [[plasma-cutting]].

### Peut-on oxycouper de l’inox ?
Pas avec le procédé standard. ESAB et Hypertherm limitent l’oxycoupage à l’acier au carbone et à certains aciers faiblement alliés. L’inox se coupe au plasma, au laser ou au jet d’eau.

### Le jet d’eau est-il toujours plus précis ?
Hypertherm lui attribue une qualité « exceptionnelle » et aucune zone affectée. Flow rappelle toutefois la conicité et le retard du jet : la précision dépend de la vitesse, de la tête et de la qualité demandée. Demandez la capacité de l’atelier qui coupe.

### Faut-il une seule machine pour tout ?
Hypertherm écrit qu’une combinaison de procédés peut être la meilleure réponse. Un atelier peut plasma-couper la plaque et sous-traiter le laser mince ou le jet d’eau des pièces sensibles à la chaleur.

## À valider en atelier (Michaël)

- Les procédés réellement disponibles chez vous et chez vos sous-traitants habituels.
- Les épaisseurs où vous passez du plasma au laser, ou du plasma à l’oxycoupage, dans votre atelier.
- Si le tableau Hypertherm (6–80 mm plasma, laser souvent ≤ 6 mm) correspond à ce que vous voyez au Québec.

## Sources

- [Hypertherm — Choosing a cutting process](https://www.hypertherm.com/solutions/technology/choosing-a-cutting-process/), consulté le 28 décembre 2026.
- [Hypertherm — Plasma cutter technology](https://www.hypertherm.com/solutions/technology/plasma-technology/), consulté le 28 décembre 2026.
- [Hypertherm — Understanding plasma attributes](https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-attributes/), consulté le 28 décembre 2026.
- [Trumpf — Laser cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/), consulté le 28 décembre 2026.
- [Trumpf — Flame cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/flame-cutting/), consulté le 28 décembre 2026.
- [Trumpf — Fusion cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/fusion-cutting/), consulté le 28 décembre 2026.
- [ESAB — What is oxy-fuel cutting?](https://esab.com/us/nam_en/esab-university/articles/what-is-oxy-fuel-cutting/), consulté le 28 décembre 2026.
- [Flow — Waterjet Dictionary](https://www.flowwaterjet.com/explore/waterjet-basics/waterjet-dictionary), consulté le 28 décembre 2026.

=== en
**Draft — to be reviewed by Michaël.** This guide helps choose a cutting process. It does not replace the cut chart of the machine actually on the floor.

A Quebec shop that cuts plate hears the same question: plasma, fiber laser, oxyfuel or waterjet? There is no single winner. Hypertherm says so directly: each process has strengths and limits, and sometimes the right answer is to combine two. This guide restates the manufacturers’ published comparisons, without inventing a speed or a magic thickness.

## Module 1 — Four processes, four families

| Process | Family | What cuts | Guides |
|---|---|---|---|
| Plasma | Thermal | An ionized-gas arc melts the metal; the jet blows it away | [[plasma-cutting]] |
| Fiber laser | Thermal | A focused beam melts or vaporizes; assist gas clears the kerf | [[fiber-laser]] |
| Oxyfuel | Thermal (chemical) | The flame brings steel to ignition; oxygen oxidizes it | [[oxyfuel]] |
| Waterjet | Erosive | Water, often with abrasive, wears the material away | [[waterjet]] |

Hypertherm classifies plasma, oxyfuel and laser as thermal processes, and waterjet as erosive. Heat changes the edge, the heat-affected zone and later operations (welding, tapping, painting).

## Module 2 — What each process can cut

| Process | Materials (per the maker) | Limit to remember |
|---|---|---|
| Plasma | Conductive metals: steel, stainless, aluminum, copper, brass, titanium | Hypertherm: plasma cuts electrically conductive metals only |
| Laser | Trumpf: common metals, and some non-metals (plastic, glass, wood, ceramic) depending on the machine | Surface in good condition; Hypertherm notes limits on rusty or painted plate |
| Oxyfuel | ESAB: steel only (low carbon, mild steel, some low-alloy steels) | Not stainless, not aluminum, not copper |
| Waterjet | Flow: abrasive jet for metals, glass, stone, composites; pure jet for soft materials | Nearly anything, including heat-sensitive work |

> [!WARN] Oxyfuel is not “the thick-metal process for everything.” ESAB and Hypertherm limit it to carbon steel. For thick stainless or aluminum, look at plasma, laser or waterjet.

## Module 3 — Thickness: published ranges, not a shop rule

These figures come from the manufacturer pages cited. They describe **where the process is often most at home**, not your machine’s capacity. Real capacity is read from the chart for the power supply, head and consumables actually installed.

| Process | Published range | Source |
|---|---|---|
| Plasma | Hypertherm: best for metal between 6 and 80 mm (1/4 in to 3 in); up to 80 mm | Hypertherm, *Choosing a cutting process* |
| Oxyfuel | Hypertherm: best for thick carbon steel, 50 mm (2 in) and above; ESAB: steel from 0.5 mm to 250 mm | Hypertherm; ESAB |
| Laser | Hypertherm: typically 6 mm and below, up to 30 mm in some cases; Trumpf: 0.5 mm to over 30 mm depending on the machine | Hypertherm; Trumpf |
| Waterjet | Hypertherm: up to 305 mm (12 in), thicker with suitable material support | Hypertherm; Flow |

Hypertherm adds that oxyfuel can technically cut thinner plate, but is not practical on sheet: less precise, large heat-affected zone, much slower. For that reason Hypertherm writes that oxyfuel is generally used above 50 mm.

Trumpf also states that oxygen laser cutting (*flame cutting*) is used mainly on mild steel, including above 30 mm, and that nitrogen cutting (*fusion cutting*) leaves an oxide-free edge, especially useful on thin sheet.

## Module 4 — Edge quality, heat and later operations

Hypertherm judges a cut on angularity, kerf, tolerance, heat-affected zone, dross and edge finish. In its comparison table:

| Criterion | Plasma | Oxyfuel | Laser | Waterjet |
|---|---|---|---|---|
| Cut quality | Very good | Very good | Excellent | Exceptional |
| Heat-affected zone | Larger | Larger | Smaller | None |
| Speed at ideal thickness | Fast | Fast, after preheat | Fast | Slow |
| Safety enclosure required | No | No | Yes | No |
| Rusty or painted plate | Yes | Yes | With limitations | Yes |

A fiber laser, according to Trumpf, cuts without contact: kerf barely wider than the beam, fine detail, little rework. In return, Hypertherm says a safety enclosure is required, and CoupeFab’s laser guide recalls Class 4.

Waterjet, according to Flow, has no heat-affected zone. That is the process to consider when the part is hardened, heat-sensitive, or made of a material plasma and laser do not cut cleanly. Flow also notes taper and stream lag; both drop when you slow down.

> [!TIP] Ask for the edge quality **the part needs**, not the prettiest cut possible. Hypertherm notes that shops sometimes trade a little quality for throughput, and that a weld-ready edge saves grinding.

## Module 5 — Speed and cost: what the makers publish

Hypertherm compares plasma and oxyfuel as follows: on gauge material, plasma is about **12 times** faster; up to 1 in, about **twice** as fast; plasma pierce times are also shorter. Those are Hypertherm orders of magnitude, not quote times.

On capital cost, Hypertherm generally ranks oxyfuel lowest, then plasma and waterjet, with laser typically highest. Waterjet operating cost is shown higher ($$$). No purchase price or hourly rate is copied here: those depend on the machine, gas, abrasive and shop. See [[quoting]] and [[shop-rates-quebec]].

Hypertherm also stresses that the useful figure is **cost per part** or per foot cut, not hourly cost alone. A slower machine that avoids grinding can cost less overall.

## Module 6 — How to choose

1. **Read the material.** Carbon steel, stainless, aluminum, copper, composite, stone? If it is not steel, oxyfuel leaves the list.
2. **Read the real thickness**, in decimals, not just the gauge. See [[sheet-gauges]].
3. **Name the edge quality**: visible part, weld edge, tapped hole, hardened part.
4. **Check heat.** Heat-affected zone forbidden → waterjet. Oxide-free edge for paint or weld → nitrogen laser, per Trumpf.
5. **Compare with the machine already in the shop**, or the job shop. A well-set plasma table often beats a poorly matched laser, and the reverse is true for small holes.
6. **Read the maker’s chart** for that thickness: pierce, production, severance. Hypertherm separates those three capacities; on a CNC table, look at pierce and production.
7. **Cut a coupon** if the choice is not obvious: a square and a hole, measured. See [[kerf]].

> [!EXAMPLE] **12 mm mild-steel bracket, bolt holes, small batch.** Hypertherm places plasma in its 6–80 mm range. Laser can fit if the holes must be very round and the edge needs little rework. Oxyfuel is still possible, but Hypertherm finds it less practical under 50 mm. Waterjet will cut, more slowly. The choice is settled with the machine chart and a coupon, not with this table alone.

## Module 7 — Safety, one line per process

- **Plasma**: arc, UV, fumes (stainless: chromium; galvanized: zinc), noise. Extraction on before the arc. See [[safety]].
- **Laser**: Class 4; enclosure or controlled area; Hypertherm says an enclosure is required. See [[fiber-laser]].
- **Oxyfuel**: fuel gases, oxygen, flashback. See [[oxyfuel]].
- **Waterjet**: the jet cuts flesh; nobody under a pressurized head. See [[waterjet]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Choosing only on maximum thickness | Slow cut, edge out of quality | Read pierce and production on the chart |
| Oxyfuel on stainless or aluminum | No useful cut | Plasma, laser or waterjet |
| Laser on rusty plate with no test | Uneven cut | Clean, or another process; Hypertherm notes limits |
| Ignoring HAZ on a hardened part | Hardness and size lost | Waterjet, or planned machining allowance |
| Comparing quotes on hourly rate only | Wrong “cheaper” process | Cost per part, including rework |
| Copying another shop’s speed | Dross, bevel, parts out of size | Chart for the machine on the floor |

## Checklist

- [ ] Material confirmed (and conductive, if plasma)
- [ ] Real thickness measured, not just the gauge
- [ ] Edge quality and later operations written down (weld, paint, tap)
- [ ] Heat-affected zone acceptable, or waterjet considered
- [ ] Process compatible with the material (oxyfuel = steel only)
- [ ] Maker’s chart read for this machine and thickness
- [ ] Coupon planned if the choice or the size is tight
- [ ] Process safety covered (fumes, Class 4 laser, gases, jet)

## FAQ

### Does laser always replace plasma?
No. Hypertherm places laser mainly on thin material and tight-tolerance parts, and plasma on metal of about 6 to 80 mm. For precise small holes, fiber laser often does better; for mid-range plate in a general shop, plasma remains common. See [[fiber-laser]] and [[plasma-cutting]].

### Can you oxyfuel-cut stainless?
Not with the standard process. ESAB and Hypertherm limit oxyfuel to carbon steel and some low-alloy steels. Stainless is cut with plasma, laser or waterjet.

### Is waterjet always more accurate?
Hypertherm rates its cut quality “exceptional” and gives it no heat-affected zone. Flow still notes taper and stream lag: accuracy depends on speed, head and the quality asked for. Ask the cutting shop for its published capability.

### Does a shop need one machine for everything?
Hypertherm writes that a combination of processes may be best. A shop can plasma-cut plate and subcontract thin laser work or waterjet for heat-sensitive parts.

## For Michaël to review

- The processes you actually have, and the job shops you already use.
- The thicknesses where you switch from plasma to laser, or from plasma to oxyfuel, in your shop.
- Whether Hypertherm’s table (plasma 6–80 mm, laser often ≤ 6 mm) matches what you see in Quebec.

## Sources

- [Hypertherm — Choosing a cutting process](https://www.hypertherm.com/solutions/technology/choosing-a-cutting-process/), consulted December 28, 2026.
- [Hypertherm — Plasma cutter technology](https://www.hypertherm.com/solutions/technology/plasma-technology/), consulted December 28, 2026.
- [Hypertherm — Understanding plasma attributes](https://www.hypertherm.com/solutions/technology/plasma-technology/plasma-attributes/), consulted December 28, 2026.
- [Trumpf — Laser cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/), consulted December 28, 2026.
- [Trumpf — Flame cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/flame-cutting/), consulted December 28, 2026.
- [Trumpf — Fusion cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/fusion-cutting/), consulted December 28, 2026.
- [ESAB — What is oxy-fuel cutting?](https://esab.com/us/nam_en/esab-university/articles/what-is-oxy-fuel-cutting/), consulted December 28, 2026.
- [Flow — Waterjet Dictionary](https://www.flowwaterjet.com/explore/waterjet-basics/waterjet-dictionary), consulted December 28, 2026.
