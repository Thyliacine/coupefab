---
id: copper-brass
hub: materials
order: 30
nav: Cuivre, laiton, bronze | Copper, brass, bronze
kicker: Matériaux · alliages cuivreux | Materials · copper alloys
level: debutant
schema: Article
prices: yes
tags: copper, cuivre, brass, laiton, bronze, c110, c11000, c360, c36000, c932, c93200, c954, c95400, sae 660, aluminum bronze, machinability, bushing, busbar, laser, waterjet
related: materials-grades, feeds-speeds, waterjet, fiber-laser
fr_slug: cuivre-laiton-bronze-c110-c360-c932-c954
en_slug: copper-brass-bronze-c110-c360-c932-c954
fr_title: Cuivre, laiton et bronze : C110, C360, C932 et C954, usinabilité et coupe
en_title: Copper, brass and bronze: C110, C360, C932 and C954, machinability and cutting
fr_desc: Le cuivre C110 (conducteur, difficile à usiner), le laiton C360 (référence d’usinabilité 100), le bronze C932 (SAE 660, coussinets) et le bronze d’aluminium C954 : usages, usinage, coupe laser/jet d’eau/plasma, avec lien vers les prix publiés.
en_desc: C110 copper (conductive, hard to machine), C360 brass (machinability reference 100), C932 bronze (SAE 660, bushings) and C954 aluminum bronze: uses, machining, laser/waterjet/plasma cutting, linked to published prices.
reviewed: 2026-11-28
---
=== fr
Les alliages cuivreux sont désignés par le système **UNS** (C + 5 chiffres, souvent abrégé à 3 : C11000 = C110). Leur usinabilité se mesure sur une échelle où le **laiton de décolletage C36000 = 100**, selon la Copper Development Association (CDA). Ce guide présente les quatre alliages courants, leurs propriétés utiles (usinabilité, conductivité, densité), les calculs de poids et de résistance électrique, l’usinage et la coupe de la tôle.

## Module 1 — Les quatre alliages du catalogue

| Alliage | Nom courant | Usinabilité (C360 = 100) | Conductivité (% IACS) | Densité (lb/po³) | Usage typique |
|---|---|---|---|---|---|
| **C11000** (C110) | Cuivre électrolytique ETP | **20** | **101** | 0,322 | Barres omnibus, conducteurs, échangeurs, plaques de masse |
| **C36000** (C360) | Laiton de décolletage (au plomb) | **100** (référence) | 26 | 0,307 | Raccords, pièces décolletées, quincaillerie |
| **C93200** (C932) | Bronze au plomb et à l’étain, « SAE 660 » | **70** | 12 | 0,322 | Coussinets, bagues, plaques d’usure |
| **C95400** (C954) | Bronze d’aluminium | **60** | 13 | 0,269 | Bagues fortement chargées, engrenages, pièces d’usure |

Valeurs de la CDA (Copper.org). Les indices d’usinabilité sont **relatifs**, pas des vitesses de coupe.

## Module 2 — Les calculs utiles

> [!FORMULA]
> - Poids (lb) = volume (po³) × densité (lb/po³)
> - Résistance électrique R = ρ × L ÷ A, avec ρ ≈ 1,724 × 10⁻⁸ Ω·m à 100 % IACS ; à x % IACS, ρ = 1,724 × 10⁻⁸ ÷ (x ÷ 100)

> [!EXAMPLE] **Barre omnibus 1/4 × 2 × 48 po** (valeurs d’illustration).
> - Volume : 0,25 × 2 × 48 = 24 po³.
> - En C110 : 24 × 0,322 ≈ **7,7 lb** ; en C360 : 24 × 0,307 ≈ 7,4 lb.

> [!EXAMPLE] **Résistance d’une barre de 6 × 50 mm sur 1 m** (calcul de principe).
> - Section : 300 mm² = 300 × 10⁻⁶ m².
> - Cuivre à 100 % IACS : 1,724 × 10⁻⁸ × 1 ÷ 300 × 10⁻⁶ ≈ **57 µΩ**.
> - Laiton C360 (26 % IACS) : environ **221 µΩ**, soit près de 4 fois plus : le laiton ne remplace pas le cuivre dans une barre omnibus.

## Module 3 — Usiner

- **C360** : copeaux fragmentés, finition excellente, grandes vitesses ; outils à **angle de coupe nul ou faible** pour éviter que l’outil « tire » dans la matière (recommandation courante pour le laiton).
- **C110** : très ductile et collant ; copeaux longs, arête rapportée. Outils très affûtés à coupe positive, lubrification, évacuation des copeaux. Avec un indice de 20 contre 100, attendez-vous à des vitesses et des temps de cycle très différents du laiton (voir [[feeds-speeds]]).
- **C932** : s’usine bien grâce au plomb ; c’est le choix classique des bagues usinées à partir de barres creuses coulées en continu.
- **C954** : plus dur et plus abrasif ; carbure recommandé, vitesses plus modérées.

> [!NOTE] C360 et C932 contiennent du **plomb**. Ventilation, hygiène (lavage des mains) et gestion des copeaux selon les règles applicables ; pour l’eau potable, des alliages sans plomb existent (règles NSF/ANSI 61/372).

## Module 4 — Couper la tôle et la plaque

- **Laser fibre** : le cuivre et le laiton sont très **réfléchissants** ; possible sur les machines prévues pour, avec les recettes du fabricant. Ne pas improviser (voir [[fiber-laser]]).
- **Jet d’eau** : la solution sans risque de réflexion ni zone thermique ; voir [[waterjet]].
- **Plasma** : possible sur le cuivre et le laiton avec les bons procédés, qualité de bord moindre ; vérifiez la charte de la source.
- **Routeur / fraiseuse** : très bien pour le laiton en plaque.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Usiner du C110 comme du laiton | Copeaux qui collent, mauvais fini, outil brûlé | Outil affûté, coupe positive, lubrification |
| Outil à forte coupe positive dans le laiton | Prise brutale, vibrations | Angle de coupe nul ou faible |
| Couper du cuivre au laser sans recette ni protection anti-réflexion | Risque pour la source laser | Recette du fabricant ou jet d’eau |
| Choisir du C932 pour l’eau potable | Plomb non conforme | Alliage sans plomb |
| Remplacer le cuivre par du laiton dans un conducteur | Résistance environ 4 fois plus élevée, échauffement | Rester en C110 |

## Liste de vérification de commande

- [ ] Désignation UNS exacte (C11000, C36000, C93200, C95400)
- [ ] Forme : barre pleine, barre creuse (coussinets), plaque, tôle
- [ ] État (doux, demi-dur, dur pour le cuivre)
- [ ] Exigence « sans plomb » si eau potable
- [ ] Comparer les prix publiés dans le [[prix]] (le cuivre suit fortement le marché)

## FAQ

### Bronze ou laiton pour une bague ?
Pour un coussinet, on choisit un **bronze** (C932 pour usage général, C954 pour charges élevées) ; le laiton C360 sert surtout aux pièces décolletées.

### Pourquoi le prix du cuivre varie-t-il autant ?
Il suit le cours du métal sur les marchés (LME/COMEX) ; vérifiez les prix courants avant de soumissionner (voir [[quoting]]).

## À valider en atelier (Michaël)

- Vos fournisseurs habituels de barres creuses C932 et vos usages du C954.

## Sources

- [Copper Development Association — C11000](https://alloys.copper.org/alloy/C11000), consulté le 28 novembre 2026.
- [Copper Development Association — C36000](https://alloys.copper.org/alloy/C36000), consulté le 28 novembre 2026.
- [Copper Development Association — C93200](https://alloys.copper.org/alloy/C93200), consulté le 28 novembre 2026.
- [Copper Development Association — C95400](https://alloys.copper.org/alloy/C95400), consulté le 28 novembre 2026.
- [Concast — Continuous-cast machinability ratings (PDF)](https://www.concast.com/files/cast_machinability_ratings.pdf), consulté le 28 novembre 2026.
- [Mueller Brass — C36000, fiche technique (PDF)](https://muellerbrass.com/wp-content/uploads/MLT-259-C36000_2019.05_print.pdf) : angle de coupe 0–5° en tournage, 0° au foret. Consulté le 28 novembre 2026.
- [Deutsches Kupferinstitut — Recommended machining parameters for copper and copper alloys (PDF)](https://kupfer.de/wp-content/uploads/2021/08/Recommended-machining-parameters-for-copper-and-copper-alloys.pdf) : angles de coupe les plus grands pour le cuivre pur. Consulté le 28 novembre 2026.

=== en
Copper alloys are designated by the **UNS** system (C + 5 digits, often shortened to 3: C11000 = C110). Machinability is rated on a scale where **free-cutting brass C36000 = 100**, per the Copper Development Association (CDA). This guide covers the four common alloys, their useful properties (machinability, conductivity, density), weight and electrical-resistance math, machining and cutting sheet.

## Module 1 — The four catalogue alloys

| Alloy | Common name | Machinability (C360 = 100) | Conductivity (% IACS) | Density (lb/in³) | Typical use |
|---|---|---|---|---|---|
| **C11000** (C110) | Electrolytic tough pitch (ETP) copper | **20** | **101** | 0.322 | Busbars, conductors, heat exchangers, ground plates |
| **C36000** (C360) | Free-cutting (leaded) brass | **100** (reference) | 26 | 0.307 | Fittings, screw-machine parts, hardware |
| **C93200** (C932) | Leaded tin bronze, “SAE 660” | **70** | 12 | 0.322 | Bushings, bearings, wear plates |
| **C95400** (C954) | Aluminum bronze | **60** | 13 | 0.269 | Heavily loaded bushings, gears, wear parts |

Values from the CDA (Copper.org). Machinability ratings are **relative**, not cutting speeds.

## Module 2 — The useful math

> [!FORMULA]
> - Weight (lb) = volume (in³) × density (lb/in³)
> - Electrical resistance R = ρ × L ÷ A, with ρ ≈ 1.724 × 10⁻⁸ Ω·m at 100% IACS; at x% IACS, ρ = 1.724 × 10⁻⁸ ÷ (x ÷ 100)

> [!EXAMPLE] **1/4 × 2 × 48 in busbar** (illustrative values).
> - Volume: 0.25 × 2 × 48 = 24 in³.
> - In C110: 24 × 0.322 ≈ **7.7 lb**; in C360: 24 × 0.307 ≈ 7.4 lb.

> [!EXAMPLE] **Resistance of a 6 × 50 mm bar, 1 m long** (principle calculation).
> - Section: 300 mm² = 300 × 10⁻⁶ m².
> - Copper at 100% IACS: 1.724 × 10⁻⁸ × 1 ÷ 300 × 10⁻⁶ ≈ **57 µΩ**.
> - C360 brass (26% IACS): about **221 µΩ**, nearly 4 times more: brass doesn’t replace copper in a busbar.

## Module 3 — Machining

- **C360**: broken chips, excellent finish, high speeds; tools with **zero or low rake** to keep the tool from “pulling” into the material (common advice for brass).
- **C110**: very ductile and gummy; long chips, built-up edge. Very sharp positive-rake tools, lubrication, chip evacuation. With a rating of 20 versus 100, expect very different speeds and cycle times from brass (see [[feeds-speeds]]).
- **C932**: machines well thanks to lead; the classic choice for bushings machined from continuous-cast hollow bar.
- **C954**: harder and more abrasive; carbide recommended, moderate speeds.

> [!NOTE] C360 and C932 contain **lead**. Ventilation, hygiene (hand washing) and chip handling per applicable rules; for drinking water, lead-free alloys exist (NSF/ANSI 61/372 rules).

## Module 4 — Cutting sheet and plate

- **Fiber laser**: copper and brass are highly **reflective**; possible on machines built for it, with the builder’s recipes. Don’t improvise (see [[fiber-laser]]).
- **Waterjet**: no reflection risk and no heat-affected zone; see [[waterjet]].
- **Plasma**: possible on copper and brass with the right processes, lower edge quality; check the power source’s chart.
- **Router / mill**: very good for brass plate.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Machining C110 like brass | Sticky chips, poor finish, burnt tool | Sharp tool, positive rake, lubrication |
| High positive-rake tool in brass | Grabbing, chatter | Zero or low rake |
| Laser-cutting copper with no recipe or back-reflection protection | Risk to the laser source | Builder’s recipe or waterjet |
| Choosing C932 for drinking water | Non-compliant lead | Lead-free alloy |
| Swapping copper for brass in a conductor | About 4× the resistance, heating | Stay with C110 |

## Ordering checklist

- [ ] Exact UNS designation (C11000, C36000, C93200, C95400)
- [ ] Form: solid bar, hollow bar (bushings), plate, sheet
- [ ] Temper (soft, half-hard, hard for copper)
- [ ] “Lead-free” requirement if drinking water
- [ ] Compare published prices in [[prix]] (copper tracks the market closely)

## FAQ

### Bronze or brass for a bushing?
For a bearing, choose a **bronze** (C932 for general use, C954 for high loads); C360 brass is mostly for screw-machine parts.

### Why does the copper price move so much?
It tracks the metal price on the markets (LME/COMEX); check current prices before quoting (see [[quoting]]).

## For Michaël to review

- Your usual suppliers of C932 hollow bar and your uses of C954.

## Sources

- [Copper Development Association — C11000](https://alloys.copper.org/alloy/C11000), consulted November 28, 2026.
- [Copper Development Association — C36000](https://alloys.copper.org/alloy/C36000), consulted November 28, 2026.
- [Copper Development Association — C93200](https://alloys.copper.org/alloy/C93200), consulted November 28, 2026.
- [Copper Development Association — C95400](https://alloys.copper.org/alloy/C95400), consulted November 28, 2026.
- [Concast — Continuous-cast machinability ratings (PDF)](https://www.concast.com/files/cast_machinability_ratings.pdf), consulted November 28, 2026.
- [Mueller Brass — C36000 data sheet (PDF)](https://muellerbrass.com/wp-content/uploads/MLT-259-C36000_2019.05_print.pdf): 0–5° back rake for turning, 0° for drills. Consulted November 28, 2026.
- [German Copper Institute (DKI) — Recommended machining parameters for copper and copper alloys (PDF)](https://kupfer.de/wp-content/uploads/2021/08/Recommended-machining-parameters-for-copper-and-copper-alloys.pdf): largest rake angles for pure copper. Consulted November 28, 2026.
