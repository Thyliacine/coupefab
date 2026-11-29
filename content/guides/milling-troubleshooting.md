---
id: milling-troubleshooting
hub: troubleshooting
order: 2
nav: Dépannage usinage | Milling troubleshooting
kicker: Dépannage · usinage | Troubleshooting · machining
level: intermediaire
schema: HowTo
tags: chatter, vibration, tool breakage, surface finish, built-up edge, chip evacuation, tool wear, milling, router
related: feeds-speeds, cnc-mill, cnc-router, work-offsets
fr_slug: depannage-usinage-broutage
en_slug: milling-troubleshooting-chatter
fr_title: Dépannage en usinage : broutage, bris d’outil, mauvais fini, cotes qui dérivent
en_title: Machining troubleshooting: chatter, tool breakage, poor finish, drifting sizes
fr_desc: Symptôme → cause → correctif pour le fraisage et le routage : vibrations, outils cassés, arête rapportée, mauvais état de surface, recoupe des copeaux et cotes qui changent en cours de série.
en_desc: Symptom → cause → fix for milling and routing: vibration, broken tools, built-up edge, poor surface finish, chip recutting and sizes that change during a run.
reviewed: 2026-11-28
---
=== fr
En usinage, un défaut a rarement une seule cause, et changer trois paramètres à la fois ne dit jamais lequel a aidé. La méthode d’atelier est simple : partir du **symptôme**, vérifier les causes de la plus probable à la moins probable, changer **une** chose, recouper, noter. Ce guide passe en revue les cinq problèmes les plus courants en fraisage (broutage, bris d’outil, mauvais état de surface, copeaux mal évacués, cotes qui dérivent) avec, pour chacun, ce qu’on regarde et ce qu’on corrige.

## Module 1 — La démarche

1. **Écouter et regarder** : son de coupe, forme et couleur des copeaux, état de l’arête, marques sur la pièce.
2. **Tenue de pièce et sortie d’outil** d’abord : ce sont les causes les plus fréquentes et les plus faciles à vérifier.
3. **Paramètres** contre la fiche du fabricant de l’outil : vitesse, avance par dent, engagement.
4. **Une variable à la fois**, recoupe, note sur la feuille de réglage.

> [!TIP] Gardez la pièce ratée et le copeau. Un copeau bleu sur de l’acier, un copeau en poudre, un copeau collé à l’arête : chacun raconte une cause différente.

## Module 2 — Broutage (vibrations)

Le broutage laisse des motifs réguliers sur la surface et un son aigu caractéristique.

| Cause | Correction |
|---|---|
| Outil trop sorti | Sortie minimale nécessaire (la flèche croît avec le cube de la sortie) |
| Pièce mal tenue, paroi mince | Meilleur serrage, appuis, laisser de la matière pour la rigidité jusqu’à la finition |
| Engagement radial trop grand | Parcours à engagement constant (Dynamic, Adaptive) |
| Régime dans une zone instable | Changer le régime en gardant l’avance par dent constante ; les plages stables sont des îlots, l’écart utile peut dépasser quelques pour cent |
| Porte-outil usé ou mal serré | Nettoyer cônes et pinces, remplacer la pince |
| Machine peu rigide (routeur, petite fraiseuse) | Réduire l’engagement plutôt que l’avance à l’aveugle |

> [!WARN] Réduire l’avance pour « calmer » le broutage peut empirer les choses : le copeau devient trop mince, l’outil frotte au lieu de couper, chauffe et s’use plus vite.

## Module 3 — Bris d’outil

| Moment | Cause probable | Correction |
|---|---|---|
| Dès la plongée | Plongée droite avec une fraise qui ne coupe pas au centre | Rampe ou hélice |
| En pleine passe | Copeaux recoupés, charge trop forte, broutage | Évacuation, engagement réduit |
| Dans un coin intérieur | Engagement qui augmente brusquement dans le coin | Arrondir le parcours, fraise plus petite pour le coin |
| Au premier contact | Mauvais correcteur de longueur ou décalage | Voir [[work-offsets]] |
| Petit foret | Pas de débourrage, avance trop forte | `G83`, avance du fabricant ; voir [[drilling-reaming]] |
| Outil qui casse « sans raison » après des heures | Usure non surveillée | Durée de vie notée ; voir [[tool-life]] |

## Module 4 — Mauvais état de surface

| Symptôme | Cause | Correction |
|---|---|---|
| Surface déchirée, aluminium collé sur l’arête | **Arête rapportée** | Vitesse plus élevée, outil poli ou revêtement adapté, lubrification |
| Surface brillante mais écrouie, outil chaud | **Copeau trop mince** (frottement) | Augmenter l’avance par dent ; tenir compte de l’amincissement |
| Marques irrégulières, bavures | Outil usé, arête écaillée | Changer l’outil |
| Marque à l’entrée et à la sortie | Reprise de parcours | Passe de finition continue, entrée en arc tangent |
| Ondulations régulières | Broutage | Module 2 |

### L’amincissement du copeau en chiffres

Quand l’engagement radial (ae) est inférieur à la moitié du diamètre, le copeau réel est plus mince que l’avance par dent programmée.

> [!FORMULA] épaisseur réelle ≈ fz × √(1 − (1 − 2 × ae ÷ D)²), pour ae < D ÷ 2

> [!EXAMPLE] **Fraise Ø 12 mm, engagement radial 1,2 mm (10 %).**
> - 1 − 2 × 1,2 ÷ 12 = 0,8 ; √(1 − 0,64) = **0,6**.
> - Avec fz = 0,05 mm programmé, le copeau réel ne fait que 0,03 mm : l’outil frotte.
> - Pour obtenir 0,05 mm réels : fz = 0,05 ÷ 0,6 ≈ **0,083 mm**.
> C’est ce que font les parcours à engagement constant : petite prise latérale, avance par dent relevée.

Voir [[feeds-speeds]] et [[surface-finish]].

## Module 5 — Copeaux et évacuation

Un copeau qui reste dans la poche est recoupé : chaleur, mauvais fini, casse.

- Air ou arrosage **dirigé dans la coupe**, pas sur le dessus de la pièce.
- Évacuation par paliers dans les poches profondes.
- Au routeur, hélice montante pour les rainures profondes (au prix d’un bord supérieur moins net) ; voir [[router-tearout]].
- Dans l’aluminium, moins de dents (2 ou 3) pour plus d’espace dans les goujures.

## Module 6 — Cotes qui dérivent en série

| Signe | Cause | Correction |
|---|---|---|
| Cotes qui changent progressivement | Usure d’outil | Correcteur d’usure, contrôle à fréquence fixe |
| Cotes qui changent le matin puis se stabilisent | Dilatation thermique de la machine | Cycle de réchauffement de broche |
| Cotes aléatoires | Pièce qui bouge, copeaux sous la pièce, butée mal fixée | Nettoyage, serrage, butée vérifiée |
| Écart constant sur un axe | Jeu, compensation, décalage | Vérification au comparateur |

> [!EXAMPLE] **Dilatation thermique.** L’acier s’allonge d’environ 11 à 12,5 µm par mètre et par degré selon la nuance (11,5 retenu ici). Une colonne ou une broche de 300 mm qui prend 10 °C entre le démarrage et la marche stable s’allonge de 0,000 011 5 × 300 × 10 ≈ **0,035 mm**. Assez pour sortir une cote à ± 0,02 mm. D’où le réchauffement avant les pièces serrées.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Changer plusieurs paramètres à la fois | Cause inconnue | Une variable, une coupe, une note |
| Réduire l’avance contre le broutage | Frottement, usure | Réduire l’engagement ou la sortie |
| Ignorer l’amincissement du copeau | Outil qui frotte en petite prise latérale | Relever fz |
| Arrosage sur la pièce et non dans la coupe | Copeaux recoupés | Buse orientée |
| Pas de réchauffement | Premières pièces hors cote | Cycle de réchauffement |

## Liste de vérification de dépannage

- [ ] Symptôme décrit (son, surface, moment)
- [ ] Copeau et pièce gardés
- [ ] Tenue de pièce et sortie d’outil vérifiées
- [ ] Paramètres comparés à la fiche de l’outil
- [ ] Une seule variable changée
- [ ] Résultat noté sur la feuille de réglage

## FAQ

### Faut-il ralentir quand ça broute ?
Pas automatiquement. Réduire l’engagement radial, raccourcir l’outil ou décaler légèrement le régime règle souvent mieux le problème que réduire l’avance, qui peut amincir le copeau et faire frotter l’outil.

### Pourquoi mon outil s’use-t-il vite en inox ?
L’inox écrouit : un outil qui frotte durcit la surface pour la passe suivante. Gardez une charge de copeau suffisante et un outil affûté ; voir [[stainless-steel]].

## À valider en atelier (Michaël)

- Les causes de bris que vous voyez le plus souvent.
- La durée du cycle de réchauffement utilisée sur vos machines.

## Sources

- [Sandvik Coromant — Formules et définitions de fraisage](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions), consulté le 28 novembre 2026.
- [Harvey Performance — Combattre l’amincissement du copeau](https://www.harveyperformance.com/in-the-loupe/combat-chip-thinning/). Consulté le 28 novembre 2026.
- [LinuxCNC — G-codes (G83 débourrage)](https://linuxcnc.org/docs/stable/html/gcode/g-code.html). Consulté le 28 novembre 2026.
- [Sandvik Coromant — Milling troubleshooting](https://www.sandvik.coromant.com/en-gb/knowledge/milling/troubleshooting-milling) : vibrations, porte-à-faux, arête rapportée (augmenter vc), évacuation, 2 ou 3 dents. Consulté le 28 novembre 2026.
- [Haas — Mill Chatter, Troubleshooting (TG0100)](https://haascnc.com/service/troubleshooting-and-how-to/troubleshooting/mill-chatter---troubleshooting.html) : porte-à-faux ≤ 3 × D, charge par dent trop faible, engagement constant. Consulté le 28 novembre 2026.
- [Mitsubishi Materials — Length of cut](https://www.mmc-carbide.com/permanent/courses/70/length-of-cut.html) : flèche proportionnelle au cube du porte-à-faux. Consulté le 28 novembre 2026.
- [Cutting Tool Engineering — Using stability lobe diagrams to control chatter](https://ctemag.com/articles/using-stability-lobe-diagrams/) : plages de régime stables discrètes. Consulté le 28 novembre 2026.
- [Cutting Tool Engineering — Understanding and controlling thermal effects (PDF)](https://ctemag.com/wp-content/uploads/legacy/archive_pdf/0709-QualityControl.pdf) : acier ≈ 11,5–12 × 10⁻⁶/K, mise en chauffe. Consulté le 28 novembre 2026.
- [Engineering ToolBox — Linear thermal expansion coefficients](https://www.engineeringtoolbox.com/linear-expansion-coefficients-d_95.html) : acier 10,8–12,5 µm/(m·K), fonte grise 10,8. Consulté le 28 novembre 2026.

=== en
In machining, a defect rarely has a single cause, and changing three parameters at once never tells you which one helped. The shop method is simple: start from the **symptom**, check causes from most to least likely, change **one** thing, recut, write it down. This guide goes through the five most common milling problems (chatter, tool breakage, poor finish, poor chip evacuation, drifting sizes), with what to look at and what to fix for each.

## Module 1 — The method

1. **Listen and look**: cutting sound, chip shape and colour, edge condition, marks on the part.
2. **Workholding and tool stick-out** first: they are the most frequent causes and the easiest to check.
3. **Parameters** against the tool maker’s sheet: speed, feed per tooth, engagement.
4. **One variable at a time**, recut, note on the setup sheet.

> [!TIP] Keep the bad part and the chip. A blue chip on steel, a powdery chip, a chip welded to the edge: each tells a different story.

## Module 2 — Chatter

Chatter leaves regular patterns on the surface and a characteristic high-pitched sound.

| Cause | Fix |
|---|---|
| Tool sticking out too far | Minimum stick-out needed (deflection grows with the cube of stick-out) |
| Part poorly held, thin wall | Better clamping, supports, leave material for rigidity until finishing |
| Radial engagement too large | Constant-engagement toolpaths (Dynamic, Adaptive) |
| RPM in an unstable zone | Change RPM while keeping feed per tooth constant; stable ranges are islands, so the useful change can be more than a few percent |
| Worn or loose holder | Clean tapers and collets, replace the collet |
| Machine with low rigidity (router, small mill) | Reduce engagement rather than blindly reducing feed |

> [!WARN] Lowering feed to “calm” chatter can make things worse: the chip gets too thin, the tool rubs instead of cutting, heats up and wears faster.

## Module 3 — Tool breakage

| When | Likely cause | Fix |
|---|---|---|
| On the plunge | Straight plunge with a non-centre-cutting end mill | Ramp or helix |
| Mid-pass | Recut chips, too much load, chatter | Evacuation, less engagement |
| In an inside corner | Engagement jumps in the corner | Round the path, smaller tool for the corner |
| On first contact | Wrong length offset or work offset | See [[work-offsets]] |
| Small drill | No pecking, feed too high | `G83`, maker’s feed; see [[drilling-reaming]] |
| Tool breaks “for no reason” after hours | Untracked wear | Track tool life; see [[tool-life]] |

## Module 4 — Poor surface finish

| Symptom | Cause | Fix |
|---|---|---|
| Torn surface, aluminium welded to the edge | **Built-up edge** | Higher speed, polished tool or suitable coating, lubrication |
| Shiny but work-hardened surface, hot tool | **Chip too thin** (rubbing) | Raise feed per tooth; account for chip thinning |
| Irregular marks, burrs | Worn tool, chipped edge | Change the tool |
| Mark at entry and exit | Toolpath restart | Continuous finishing pass, tangent arc entry |
| Regular waves | Chatter | Module 2 |

### Chip thinning by the numbers

When radial engagement (ae) is less than half the diameter, the real chip is thinner than the programmed feed per tooth.

> [!FORMULA] real chip thickness ≈ fz × √(1 − (1 − 2 × ae ÷ D)²), for ae < D ÷ 2

> [!EXAMPLE] **Ø 12 mm end mill, 1.2 mm radial engagement (10%).**
> - 1 − 2 × 1.2 ÷ 12 = 0.8; √(1 − 0.64) = **0.6**.
> - With fz = 0.05 mm programmed, the real chip is only 0.03 mm: the tool rubs.
> - To get 0.05 mm real: fz = 0.05 ÷ 0.6 ≈ **0.083 mm**.
> That is what constant-engagement toolpaths do: small stepover, raised feed per tooth.

See [[feeds-speeds]] and [[surface-finish]].

## Module 5 — Chips and evacuation

A chip left in the pocket gets recut: heat, poor finish, breakage.

- Air or coolant **aimed into the cut**, not at the top of the part.
- Step-down evacuation in deep pockets.
- On a router, up-cut spiral for deep slots (at the cost of a less clean top edge); see [[router-tearout]].
- In aluminium, fewer flutes (2 or 3) for more flute space.

## Module 6 — Sizes drifting during a run

| Sign | Cause | Fix |
|---|---|---|
| Sizes change gradually | Tool wear | Wear offset, inspection at fixed frequency |
| Sizes change in the morning then settle | Machine thermal growth | Spindle warm-up cycle |
| Random sizes | Part moving, chips under the part, loose stop | Clean, clamp, check the stop |
| Constant error on one axis | Backlash, compensation, offset | Indicator check |

> [!EXAMPLE] **Thermal growth.** Steel grows about 11 to 12.5 µm per metre per degree depending on grade (11.5 used here). A 300 mm column or spindle that gains 10 °C between start-up and steady running grows 0.0000115 × 300 × 10 ≈ **0.035 mm**. Enough to push a ±0.02 mm dimension out. Hence the warm-up before tight parts.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Changing several parameters at once | Cause unknown | One variable, one cut, one note |
| Lowering feed against chatter | Rubbing, wear | Reduce engagement or stick-out |
| Ignoring chip thinning | Tool rubs at light stepover | Raise fz |
| Coolant on the part, not in the cut | Recut chips | Aim the nozzle |
| No warm-up | First parts out of size | Warm-up cycle |

## Troubleshooting checklist

- [ ] Symptom described (sound, surface, when)
- [ ] Chip and part kept
- [ ] Workholding and stick-out checked
- [ ] Parameters compared with the tool sheet
- [ ] Only one variable changed
- [ ] Result noted on the setup sheet

## FAQ

### Should I slow down when it chatters?
Not automatically. Reducing radial engagement, shortening the tool or shifting RPM slightly often works better than lowering feed, which can thin the chip and make the tool rub.

### Why does my tool wear fast in stainless?
Stainless work-hardens: a rubbing tool hardens the surface for the next pass. Keep enough chip load and a sharp tool; see [[stainless-steel]].

## For Michaël to review

- The breakage causes you see most often.
- The warm-up cycle length used on your machines.

## Sources

- [Sandvik Coromant — Milling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions), consulted November 28, 2026.
- [Harvey Performance — How to combat chip thinning](https://www.harveyperformance.com/in-the-loupe/combat-chip-thinning/). Consulted November 28, 2026.
- [LinuxCNC — G-codes (G83 peck drilling)](https://linuxcnc.org/docs/stable/html/gcode/g-code.html). Consulted November 28, 2026.
- [Sandvik Coromant — Milling troubleshooting](https://www.sandvik.coromant.com/en-gb/knowledge/milling/troubleshooting-milling): vibration, overhang, built-up edge (raise vc), chip evacuation, 2 or 3 flutes. Consulted November 28, 2026.
- [Haas — Mill Chatter, Troubleshooting (TG0100)](https://haascnc.com/service/troubleshooting-and-how-to/troubleshooting/mill-chatter---troubleshooting.html): stick-out ≤ 3 × D, chip load too small, constant engagement. Consulted November 28, 2026.
- [Mitsubishi Materials — Length of cut](https://www.mmc-carbide.com/permanent/courses/70/length-of-cut.html): deflection proportional to overhang cubed. Consulted November 28, 2026.
- [Cutting Tool Engineering — Using stability lobe diagrams to control chatter](https://ctemag.com/articles/using-stability-lobe-diagrams/): stable speed ranges are discrete. Consulted November 28, 2026.
- [Cutting Tool Engineering — Understanding and controlling thermal effects (PDF)](https://ctemag.com/wp-content/uploads/legacy/archive_pdf/0709-QualityControl.pdf): steel ≈ 11.5–12 × 10⁻⁶/K, warm-up. Consulted November 28, 2026.
- [Engineering ToolBox — Linear thermal expansion coefficients](https://www.engineeringtoolbox.com/linear-expansion-coefficients-d_95.html): steel 10.8–12.5 µm/(m·K), grey cast iron 10.8. Consulted November 28, 2026.
