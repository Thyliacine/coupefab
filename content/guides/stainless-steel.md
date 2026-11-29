---
id: stainless-steel
hub: materials
order: 15
nav: Inox : 303, 304, 316 | Stainless: 303, 304, 316
kicker: Matériaux · inox | Materials · stainless
level: debutant
schema: Article
prices: yes
tags: stainless, inox, 303, 304, 304l, 316, 316l, 430, austenitic, work hardening, machinability, passivation, 2b, #4, nitrogen, laser, plasma
related: materials-grades, ph-17-4, feeds-speeds, laser-troubleshooting
fr_slug: inox-303-304-316
en_slug: stainless-steel-303-304-316
fr_title: Inox en atelier : 303, 304 et 316, écrouissage, usinage, coupe et finition
en_title: Stainless steel in the shop: 303, 304 and 316, work hardening, machining, cutting and finish
fr_desc: 303 pour l’usinage, 304 pour l’usage général, 316 pour la corrosion : différences, finis de tôle (2B, #4), écrouissage et comment l’éviter, coupe laser à l’azote et plasma, outils dédiés, avec lien vers les prix publiés.
en_desc: 303 for machining, 304 for general use, 316 for corrosion: differences, sheet finishes (2B, #4), work hardening and how to avoid it, nitrogen laser and plasma cutting, dedicated tools, linked to published prices.
reviewed: 2026-11-28
---
=== fr
Les inox austénitiques **303, 304 et 316** couvrent la majorité des besoins d’atelier. Ils se ressemblent à l’œil, mais pas à l’usinage ni à la corrosion. Leur grand piège commun : l’**écrouissage**, c’est-à-dire l’inox qui durcit sous l’outil s’il frotte au lieu de couper. Ce guide compare les grades, chiffre un point de départ de vitesse, explique comment usiner sans écrouir, couper, éviter la contamination et commander.

## Module 1 — Les trois grades (et le 430)

| Grade | Particularité | Usage | En atelier |
|---|---|---|---|
| **303** | Environ **10 fois plus de soufre** que le 304 (Carpenter) : le copeau se fragmente | Pièces usinées en série (barres) | **Le plus facile à usiner** ; corrosion et soudabilité moindres ; rarement en tôle |
| **304 / 304L** | Inox « 18-8 » de base ; L = bas carbone pour le soudage | Tôle, tubes, équipements alimentaires, usage général | Plus d’usure d’outil, copeaux filandreux (nids d’oiseau) ; meilleur fini que le 303 |
| **316 / 316L** | Molybdène ajouté → meilleure résistance aux chlorures | Marin, chimique, pharmaceutique, sels de déglaçage | Copeaux plus tenaces, demande plus de puissance que le 304 |
| 430 (ferritique) | Magnétique, sans nickel | Électroménager, décoration | Moins cher, corrosion moindre |

Des fabricants de pièces citent des indices d’usinabilité de l’ordre de **75–80 %** pour le 303, environ **45 %** pour le 304 et **35–40 %** pour le 316 (KGL ; référence : acier de décolletage). Wexmar place le 316 près du 304, vers 45 %. Retenez surtout l’ordre 303 > 304 ≥ 316.

## Module 2 — Un point de départ de vitesse

> [!EXAMPLE] **Une pièce tourne bien en 303 à 150 m/min ; le client la veut maintenant en 304, puis en 316.** Avec les indices du module 1 (78 %, 45 %, 37,5 %, milieux de plage) :
> - 304 : 150 × 45 ÷ 78 ≈ **87 m/min** comme premier essai.
> - 316 : 150 × 37,5 ÷ 78 ≈ **72 m/min** (avec l’indice de 45 % de Wexmar, on obtiendrait 87 m/min ; partir de la valeur basse).
> - C’est un point de départ, pas une valeur : la fiche de l’outil et l’usure observée tranchent (voir [[feeds-speeds]] et [[tool-life]]). Réduisez la **vitesse**, pas l’avance : une avance trop faible fait frotter et écrouir.

## Module 3 — Usiner sans écrouir

- Outils **affûtés** à coupe positive, carbure revêtu ; changer avant l’usure avancée.
- **Avance franche et continue** : ne jamais laisser l’outil frotter ou s’arrêter en matière (pas de temporisation).
- Couper **sous** la couche écrouie de la passe précédente (profondeur suffisante).
- Montage rigide, arrosage abondant ; brise-copeaux adapté au 304 et au 316 pour éviter les nids d’oiseau.
- Pour un beau fini brillant, le 304 fait mieux que le 303 (Carpenter) ; précisez le fini voulu au fournisseur de barres avant de commander.

## Module 4 — Couper l’inox

- **Laser fibre à l’azote** : bord propre et non oxydé ; un bord bleui signale souvent un gaz contaminé (voir [[laser-troubleshooting]] et [[fiber-laser]]).
- **Plasma** : chartes inox (air, ou gaz spécifiques selon la source, ex. F5 ou H35 sur certains systèmes) ; voir [[cut-charts]].
- **Pas d’oxycoupage** standard (voir [[oxyfuel]]).

## Module 5 — Finis et contamination

| Fini | Aspect | Usage |
|---|---|---|
| 2B | Laminé à froid, mat satiné | Usage industriel général |
| #4 (brossé) | Ligné, satiné | Visible : comptoirs, habillages |
| BA | Brillant recuit | Décoratif, réfléchissant |

Commandez le **film protecteur** si la face est visible, et précisez le **sens du brossage** pour les pièces #4. Utilisez des outils, brosses, disques et tables **dédiés à l’inox**, ou une protection (film, bois) sur les tables en acier : les particules de fer incrustées rouillent et tachent. Nettoyage et **passivation** selon les règles de l’art si nécessaire.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Choisir du 303 pour une pièce soudée ou en milieu salin | Soudabilité et corrosion insuffisantes | 304L ou 316L |
| Laisser l’outil frotter ou temporiser | Surface écrouie, outil brûlé | Avance franche, pas d’arrêt en matière |
| Baisser l’avance quand l’outil s’use vite | Plus d’écrouissage | Baisser la vitesse |
| Mêmes brosses que pour l’acier | Rouille de contamination | Outils dédiés inox |
| 304 en milieu chloré (sel, piscine) | Piqûres | 316 |

## Liste de vérification de commande

- [ ] Grade exact (304 vs 304L, 316 vs 316L)
- [ ] Fini (2B, #4, BA) et film protecteur
- [ ] Épaisseur en calibre **et** décimale (table inox, voir [[sheet-gauges]])
- [ ] Certificat d’usine si exigé
- [ ] Comparer les prix publiés dans le [[prix]]

## FAQ

### L’inox 304 est-il magnétique ?
À l’état recuit, très peu ; il peut le devenir légèrement après écrouissage (pliage, usinage). Ce n’est pas un test fiable du grade.

### 17-4PH, c’est aussi de l’inox ?
Oui, un inox martensitique à durcissement structural, traité thermiquement : voir [[ph-17-4]].

## À valider en atelier (Michaël)

- Vos paramètres d’usinage types pour le 304 et le 316 (pour remplacer le calcul d’illustration).
- Les finis les plus demandés par vos clients.

## Sources

- [Carpenter Technology — Ideas for machining austenitic stainless steels](https://www.carpentertechnology.com/blog/ideas-for-machining-austenitic-stainless-steels) : 303 à 10 fois plus de soufre que le 304, copeaux et puissance du 316. Consulté le 28 novembre 2026.
- [Wexmar — Machining 303, 304 and 316 stainless: work hardening, tooling and cost](https://wexmar.com/blog/machining-303-304-316-stainless-work-hardening-tooling-cost/), consulté le 28 novembre 2026.
- [KGL Manufacturing — Stainless steel machinability: 303, 304, 316 and 17-4 PH compared](https://www.kglmfg.com/resources/blog/stainless-steel-machinability-grades/), consulté le 28 novembre 2026.

=== en
Austenitic stainless **303, 304 and 316** cover most shop needs. They look alike but don’t machine or resist corrosion alike. Their big shared trap is **work hardening**: stainless hardens under the tool if it rubs instead of cutting. This guide compares the grades, works out a starting speed, and explains how to machine without work hardening, cut, avoid contamination and order.

## Module 1 — The three grades (and 430)

| Grade | Feature | Use | In the shop |
|---|---|---|---|
| **303** | About **10 times more sulfur** than 304 (Carpenter): the chip breaks up | Production-machined parts (bar) | **Easiest to machine**; lower corrosion resistance and weldability; rarely sheet |
| **304 / 304L** | Basic “18-8” stainless; L = low carbon for welding | Sheet, tube, food equipment, general use | More tool wear, stringy chips (birdnesting); better finish than 303 |
| **316 / 316L** | Molybdenum added → better chloride resistance | Marine, chemical, pharma, road salt | Tougher chips, needs more horsepower than 304 |
| 430 (ferritic) | Magnetic, no nickel | Appliances, decorative | Cheaper, less corrosion resistance |

Parts makers quote machinability ratings around **75–80%** for 303, about **45%** for 304 and **35–40%** for 316 (KGL; free-machining steel baseline). Wexmar puts 316 close to 304, around 45%. Mostly remember the order 303 > 304 ≥ 316.

## Module 2 — A starting speed

> [!EXAMPLE] **A part runs well in 303 at 500 SFM; the customer now wants it in 304, then 316.** Using the Module 1 ratings (78%, 45%, 37.5%, mid-range):
> - 304: 500 × 45 ÷ 78 ≈ **290 SFM** as a first try.
> - 316: 500 × 37.5 ÷ 78 ≈ **240 SFM** (with Wexmar’s 45% rating it would be 290 SFM; start from the lower value).
> - This is a starting point, not a value: the tool data sheet and observed wear decide (see [[feeds-speeds]] and [[tool-life]]). Lower **speed**, not feed: too light a feed rubs and work hardens.

## Module 3 — Machining without work hardening

- **Sharp**, positive-rake tools, coated carbide; change before advanced wear.
- **Firm, continuous feed**: never let the tool rub or stop in the cut (no dwell).
- Cut **below** the work-hardened layer from the previous pass (enough depth).
- Rigid setup, plenty of coolant; chip breaker suited to 304 and 316 to avoid birdnesting.
- For a bright finish, 304 does better than 303 (Carpenter); tell the bar supplier the finish you need before ordering.

## Module 4 — Cutting stainless

- **Fiber laser with nitrogen**: clean, oxide-free edge; a blued edge often signals contaminated gas (see [[laser-troubleshooting]] and [[fiber-laser]]).
- **Plasma**: stainless charts (air, or specific gases depending on the source, e.g. F5 or H35 on some systems); see [[cut-charts]].
- **No standard oxyfuel cutting** (see [[oxyfuel]]).

## Module 5 — Finishes and contamination

| Finish | Look | Use |
|---|---|---|
| 2B | Cold rolled, matte satin | General industrial use |
| #4 (brushed) | Grained, satin | Visible: counters, cladding |
| BA | Bright annealed | Decorative, reflective |

Order **protective film** if the face is visible, and specify **grain direction** for #4 parts. Use **stainless-only** tools, brushes, discs and tables, or protection (film, wood) on steel tables: embedded iron particles rust and stain. Clean and **passivate** to good practice when needed.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Choosing 303 for a welded or salty-environment part | Poor weldability and corrosion | 304L or 316L |
| Letting the tool rub or dwell | Work-hardened surface, burnt tool | Firm feed, no stopping in the cut |
| Lowering feed when the tool wears fast | More work hardening | Lower speed |
| Same brushes as for steel | Contamination rust | Stainless-only tools |
| 304 in chlorides (salt, pools) | Pitting | 316 |

## Ordering checklist

- [ ] Exact grade (304 vs 304L, 316 vs 316L)
- [ ] Finish (2B, #4, BA) and protective film
- [ ] Thickness in gauge **and** decimal (stainless table, see [[sheet-gauges]])
- [ ] Mill certificate if required
- [ ] Compare published prices in the [[prix]]

## FAQ

### Is 304 magnetic?
Annealed, barely; it can become slightly magnetic after work hardening (bending, machining). It’s not a reliable grade test.

### Is 17-4PH stainless too?
Yes, a heat-treated precipitation-hardening martensitic stainless: see [[ph-17-4]].

## For Michaël to review

- Your typical machining parameters for 304 and 316 (to replace the illustrative calculation).
- The finishes your customers ask for most.

## Sources

- [Carpenter Technology — Ideas for machining austenitic stainless steels](https://www.carpentertechnology.com/blog/ideas-for-machining-austenitic-stainless-steels): 303 has 10 times more sulfur than 304, 316 chips and horsepower. Consulted November 28, 2026.
- [Wexmar — Machining 303, 304 and 316 stainless: work hardening, tooling and cost](https://wexmar.com/blog/machining-303-304-316-stainless-work-hardening-tooling-cost/), consulted November 28, 2026.
- [KGL Manufacturing — Stainless steel machinability: 303, 304, 316 and 17-4 PH compared](https://www.kglmfg.com/resources/blog/stainless-steel-machinability-grades/), consulted November 28, 2026.
