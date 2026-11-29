---
id: inconel
hub: materials
order: 50
nav: Inconel 625 et 718 | Inconel 625 and 718
kicker: Matériaux · superalliages de nickel | Materials · nickel superalloys
level: avance
schema: Article
prices: yes
tags: inconel, 625, 718, nickel alloy, superalloy, hrsa, work hardening, aging, solution annealed, ceramic inserts, carbide, waterjet, laser, machining
related: ph-17-4, stainless-steel, tool-life, waterjet
fr_slug: inconel-625-718-usinage
en_slug: inconel-625-718-machining
fr_title: Inconel 625 et 718 : propriétés d’usage, usinage et découpe des superalliages de nickel
en_title: Inconel 625 and 718: what they’re for, machining and cutting nickel superalloys
fr_desc: Pourquoi l’Inconel est si difficile à usiner (écrouissage, chaleur, abrasion), différences entre 625 et 718 (durcissable par vieillissement), stratégie d’outils carbure et céramique, et découpe jet d’eau, laser ou plasma.
en_desc: Why Inconel is so hard to machine (work hardening, heat, abrasion), differences between 625 and 718 (age-hardenable), carbide and ceramic tooling strategy, and waterjet, laser or plasma cutting.
reviewed: 2026-11-28
---
=== fr
« Inconel » est une marque (Special Metals) devenue nom commun pour les **superalliages à base de nickel** (HRSA, *heat resistant super alloys*). Ils gardent leur résistance à haute température et résistent à la corrosion, exactement ce qui les rend difficiles à usiner : la chaleur reste dans l’outil, la matière **s’écrouit** et elle est abrasive. La règle qui revient dans tous les guides d’outilleurs : ne jamais « caresser » la matière. Ce guide compare le 625 et le 718, décrit les trois étapes d’usinage de Sandvik Coromant, chiffre l’épaisseur de copeau et l’angle d’attaque, et couvre la découpe de plaque.

## Module 1 — 625 et 718

| Critère | Alliage 625 (UNS N06625) | Alliage 718 (UNS N07718) |
|---|---|---|
| Durcissement | Par solution solide (pas de vieillissement) | **Durcissable par vieillissement** (précipitation de phases gamma prime et gamma seconde) |
| Nickel | Base nickel | 50 à 55 % (nickel + cobalt) selon Special Metals |
| Points forts | Corrosion, soudabilité, fatigue | Très haute résistance mécanique de −253 à environ 700 °C |
| Usages typiques | Chimie, marin, revêtements, soufflets | Turbines (disques, arbres, fixations), pétrole et gaz, réservoirs cryogéniques |
| Usinage | Difficile | Difficile ; encore plus après vieillissement |

Le 718 vieilli typique suit une mise en solution entre 925 et 1 010 °C (1 700–1 850 °F, souvent 980 °C / 1 800 °F) puis un vieillissement à 720 °C (1 325 °F) pendant 8 h, refroidi au four jusqu’à 620 °C (1 150 °F) et maintenu à cette température, pour 18 h de vieillissement au total, selon la fiche Special Metals.

## Module 2 — Les trois étapes d’usinage (Sandvik Coromant)

| Étape | Profondeur de passe | État typique | Outils |
|---|---|---|---|
| **FSM** (première étape) | Jusqu’à 10 mm | Doux, environ 26 HRC | Carbure revêtu, fortes avances, gros copeaux, basses vitesses ; céramiques si machine et brut le permettent. Jusqu’à 80 % du poids initial enlevé |
| **ISM** (étape intermédiaire) | 0,5 à 5 mm | Vieilli, 36 à 46 HRC | Céramiques pour la productivité si la stabilité le permet |
| **LSM** (dernière étape) | 0,2 à 1 mm | Vieilli | **Carbure** pour une zone déformée minimale et des contraintes résiduelles correctes ; vitesse **≤ 60 m/min** sur les pièces critiques, usure d’outil **≤ 0,2 mm** |

> [!NOTE] Conséquence pratique : l’essentiel de la matière s’enlève à l’état doux ; ce qui reste à enlever à l’état vieilli doit être planifié avec le traiteur thermique et l’outilleur.

## Module 3 — Épaisseur de copeau et angle d’attaque

Sandvik signale qu’une épaisseur de copeau **inférieure à 0,1 mm** génère plus de chaleur et écrouit la surface. L’usure en **entaille** (*notch*) à la profondeur de passe est le problème principal : elle est maximale quand la profondeur dépasse le rayon de bec avec un angle d’attaque de 90°.

> [!FORMULA] épaisseur de copeau hex ≈ fn × sin(kr) (kr = angle d’attaque ; à 45°, hex ≈ fn × 0,71)

> [!EXAMPLE] **Plaquette à kr = 45° (type CNMX ou SNMG).**
> - Pour garder hex ≥ 0,1 mm : fn ≥ 0,1 ÷ 0,71 ≈ **0,14 mm/tr**.
> - À fn = 0,25 mm/tr (exemple de données Sandvik) : hex ≈ 0,25 × 0,71 ≈ **0,18 mm**.
> - Plaquette ronde Ø 12 mm : profondeur de passe ≤ 0,15 × 12 = **1,8 mm** pour rester sous un angle d’attaque effectif de 45°.

Règles Sandvik contre l’entaille :

- Angle d’attaque aussi petit que possible (**max 60°, min 25°**).
- Plaquettes rondes : angle d’attaque effectif ≤ 45°, soit une profondeur ≤ 0,15 × diamètre.
- **Rampe** : faire varier la profondeur de passe pour étaler l’entaille sur l’arête (surtout avec les céramiques et les plaquettes rondes).

## Module 4 — Règles d’atelier

- **Épaisseur de copeau minimale** : ne jamais « caresser » ; une avance trop faible écrouit la surface et détruit l’outil suivant.
- **Pas d’arrêt en matière**, pas de reprise dans la couche écrouie.
- **Arrosage** abondant, haute pression si possible (voir [[coolant]]) ; montage très rigide.
- **Céramiques** en coupe continue sur machine rigide ; elles s’écaillent en coupe interrompue.
- **Changement d’arête** à un nombre de pièces fixe plutôt qu’à l’usure avancée.
- Vitesses nettement plus basses que pour l’inox ; suivre la fiche de l’outil (voir [[feeds-speeds]]) et surveiller l’usure (voir [[tool-life]]).

## Module 5 — Découpe de tôle et de plaque

| Procédé | Remarques |
|---|---|
| Jet d’eau | Le plus sûr pour la qualité : aucune zone affectée thermiquement ; voir [[waterjet]] |
| Laser fibre | Courant en mince à l’azote selon la machine et la recette ; voir [[fiber-laser]] |
| Plasma | Possible (chartes « inox/alliages » selon la source), zone thermique et bord à reprendre |
| Scie / disque abrasif | Lent, usure élevée |

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Vitesses d’inox | Outil détruit en quelques secondes | Fiche de l’outil pour HRSA |
| Avance trop faible « pour être prudent » | Écrouissage, usure accélérée | hex ≥ 0,1 mm |
| Angle d’attaque de 90° avec ap > rayon de bec | Entaille rapide | kr 25–60°, rampe |
| Céramique en coupe interrompue | Écaillage de la plaquette | Carbure |
| Grosse ébauche du 718 déjà vieilli | Temps de cycle et coût d’outils multipliés | Ébauche à l’état doux |

## Liste de vérification

- [ ] Alliage et état exacts (625 recuit ; 718 mis en solution ou vieilli, spécification AMS)
- [ ] Certificat matière et traçabilité (souvent exigés en aéronautique)
- [ ] Gamme planifiée selon les étapes FSM, ISM, LSM
- [ ] Outils dédiés, neufs ou en bon état ; stratégie validée sur un essai
- [ ] Avance qui garde l’épaisseur de copeau au-dessus de 0,1 mm
- [ ] Prix vérifié : le nickel est cher et volatil (voir le [[prix]])

## FAQ

### L’Inconel est-il magnétique ?
Les alliages 625 et 718 sont essentiellement non magnétiques à température ambiante.

### Peut-on remplacer l’Inconel par de l’inox 316 ?
Pas sans avis du concepteur : à haute température ou en milieu très corrosif, le 316 n’offre pas les mêmes propriétés. Voir [[stainless-steel]].

### Pourquoi limiter la vitesse en finition ?
Sur les pièces critiques, Sandvik limite la vitesse à 60 m/min et l’usure à 0,2 mm pour contrôler la couche déformée et les contraintes résiduelles en surface, qui comptent pour la tenue en fatigue.

## À valider en atelier (Michaël)

- Vos expériences d’usinage d’Inconel (outils, vitesses, durée de vie) et vos fournisseurs.

## Sources

- [Sandvik Coromant — Heat resistant super alloys, application guide (PDF)](https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/downloads/global/technical%20guides/en-gb/c-2920-034.pdf) : étapes FSM, ISM, LSM, épaisseur de copeau, usure en entaille, angle d’attaque. Consulté le 28 novembre 2026.
- [Machining Doctor — Machining Inconel: turning, milling and drilling guide](https://www.machiningdoctor.com/machining-materials/machining-inconel/), consulté le 28 novembre 2026.
- [American Machinist — Rx for high-nickel anxiety](https://www.americanmachinist.com/machining-cutting/article/21895460/rx-for-high-nickel-anxiety).
- [Special Metals — Inconel alloy 718 (fiche technique)](https://www.specialmetals.com/documents/technical-bulletins/inconel/inconel-alloy-718.pdf) : composition, vieillissement, usages. Consulté le 28 novembre 2026.

=== en
“Inconel” is a trade name (Special Metals) that became the common word for **nickel-based superalloys** (HRSA, heat resistant super alloys). They keep their strength at high temperature and resist corrosion, which is exactly what makes them hard to machine: heat stays in the tool, the material **work-hardens** and it is abrasive. The rule in every tool maker’s guide: never “rub” the material. This guide compares 625 and 718, describes Sandvik Coromant’s three machining stages, puts numbers on chip thickness and entering angle, and covers plate cutting.

## Module 1 — 625 and 718

| Criterion | Alloy 625 (UNS N06625) | Alloy 718 (UNS N07718) |
|---|---|---|
| Strengthening | Solid solution (no ageing) | **Age-hardenable** (precipitation of gamma prime and gamma double-prime) |
| Nickel | Nickel base | 50 to 55% (nickel + cobalt) per Special Metals |
| Strengths | Corrosion, weldability, fatigue | Very high strength from −253 to about 700 °C |
| Typical uses | Chemical, marine, cladding, bellows | Turbines (discs, shafts, fasteners), oil and gas, cryogenic tanks |
| Machining | Difficult | Difficult; more so after ageing |

Typical aged 718 is solution-annealed at 925–1,010 °C (1,700–1,850 °F, often 980 °C / 1,800 °F), then aged at 720 °C (1,325 °F) for 8 h, furnace-cooled to 620 °C (1,150 °F) and held there for 18 h of total aging time, per the Special Metals data sheet.

## Module 2 — The three machining stages (Sandvik Coromant)

| Stage | Depth of cut | Typical condition | Tooling |
|---|---|---|---|
| **FSM** (first stage) | Up to 10 mm | Soft, about 26 HRC | Coated carbide, high feeds, large depths, low speeds; ceramics if machine and forging allow. Up to 80% of the original weight removed |
| **ISM** (intermediate stage) | 0.5 to 5 mm | Aged, 36 to 46 HRC | Ceramics for productivity where stability allows |
| **LSM** (last stage) | 0.2 to 1 mm | Aged | **Carbide** for a minimal deformed zone and correct residual stresses; speed **≤ 60 m/min** on critical parts, tool wear **≤ 0.2 mm** |

> [!NOTE] In practice: most of the material comes off in the soft condition; what remains to remove in the aged condition must be planned with the heat treater and the tool supplier.

## Module 3 — Chip thickness and entering angle

Sandvik notes that chip thickness **below 0.1 mm** generates more heat and work-hardens the surface. **Notch** wear at the depth-of-cut line is the main problem: it is worst when depth of cut exceeds the nose radius at a 90° entering angle.

> [!FORMULA] chip thickness hex ≈ fn × sin(kr) (kr = entering angle; at 45°, hex ≈ fn × 0.71)

> [!EXAMPLE] **Insert at kr = 45° (CNMX or SNMG type).**
> - To keep hex ≥ 0.1 mm: fn ≥ 0.1 ÷ 0.71 ≈ **0.14 mm/rev**.
> - At fn = 0.25 mm/rev (a Sandvik data example): hex ≈ 0.25 × 0.71 ≈ **0.18 mm**.
> - 12 mm round insert: depth of cut ≤ 0.15 × 12 = **1.8 mm** to stay under a 45° effective entering angle.

Sandvik’s rules against notching:

- Entering angle as small as possible (**max 60°, min 25°**).
- Round inserts: effective entering angle ≤ 45°, i.e. depth ≤ 0.15 × diameter.
- **Ramping**: vary the depth of cut to spread the notch along the edge (mainly with ceramics and round inserts).

## Module 4 — Shop rules

- **Minimum chip thickness**: never rub; too light a feed work-hardens the surface and kills the next tool.
- **No dwelling in the cut**, no re-cutting the work-hardened layer.
- **Coolant** in volume, high pressure if possible (see [[coolant]]); very rigid setup.
- **Ceramics** in continuous cuts on rigid machines; they chip in interrupted cuts.
- **Index edges** at a fixed part count rather than at advanced wear.
- Speeds well below stainless; follow the tool’s data sheet (see [[feeds-speeds]]) and watch wear (see [[tool-life]]).

## Module 5 — Cutting sheet and plate

| Process | Notes |
|---|---|
| Waterjet | Safest for quality: no heat-affected zone; see [[waterjet]] |
| Fiber laser | Common in thin gauges with nitrogen, depending on machine and recipe; see [[fiber-laser]] |
| Plasma | Possible (“stainless/alloy” charts depending on source), heat zone and edge to clean up |
| Saw / abrasive disc | Slow, high wear |

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Stainless speeds | Tool destroyed in seconds | Tool data sheet for HRSA |
| Feed too light “to be safe” | Work hardening, fast wear | hex ≥ 0.1 mm |
| 90° entering angle with ap > nose radius | Fast notching | kr 25–60°, ramping |
| Ceramic in an interrupted cut | Insert chipping | Carbide |
| Heavy roughing of already-aged 718 | Cycle time and tool cost multiplied | Rough in the soft condition |

## Checklist

- [ ] Exact alloy and condition (625 annealed; 718 solution-treated or aged, AMS spec)
- [ ] Material cert and traceability (often required in aerospace)
- [ ] Routing planned by FSM, ISM, LSM stages
- [ ] Dedicated tools, new or in good condition; strategy proven on a trial
- [ ] Feed that keeps chip thickness above 0.1 mm
- [ ] Price checked: nickel is expensive and volatile (see the [[prix]])

## FAQ

### Is Inconel magnetic?
Alloys 625 and 718 are essentially non-magnetic at room temperature.

### Can 316 stainless replace Inconel?
Not without the designer: at high temperature or in very corrosive service, 316 does not offer the same properties. See [[stainless-steel]].

### Why limit speed when finishing?
On critical parts, Sandvik limits speed to 60 m/min and wear to 0.2 mm to control the deformed layer and surface residual stresses, which matter for fatigue life.

## For Michaël to review

- Your Inconel machining experience (tools, speeds, tool life) and suppliers.

## Sources

- [Sandvik Coromant — Heat resistant super alloys, application guide (PDF)](https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/downloads/global/technical%20guides/en-gb/c-2920-034.pdf): FSM, ISM, LSM stages, chip thickness, notch wear, entering angle. Consulted November 28, 2026.
- [Machining Doctor — Machining Inconel: turning, milling and drilling guide](https://www.machiningdoctor.com/machining-materials/machining-inconel/), consulted November 28, 2026.
- [American Machinist — Rx for high-nickel anxiety](https://www.americanmachinist.com/machining-cutting/article/21895460/rx-for-high-nickel-anxiety).
- [Special Metals — Inconel alloy 718 (data sheet)](https://www.specialmetals.com/documents/technical-bulletins/inconel/inconel-alloy-718.pdf): chemistry, ageing, uses. Consulted November 28, 2026.
