---
id: coolant
hub: fundamentals
order: 42
nav: Arrosage et fluides de coupe | Coolant and cutting fluids
kicker: Fondamentaux · arrosage | Fundamentals · coolant
level: intermediaire
schema: HowTo
tags: coolant, arrosage, cutting fluid, fluide de coupe, emulsion, émulsion, mql, high pressure coolant, haute pression, through-tool, par le centre, precision coolant, chip control, dry machining, usinage à sec
related: feeds-speeds, tool-life, lathe-finish-chatter, stainless-steel
fr_slug: arrosage-fluides-de-coupe
en_slug: coolant-cutting-fluids
fr_title: Arrosage et fluides de coupe : émulsion, MQL, haute pression et où viser
en_title: Coolant and cutting fluids: emulsion, MQL, high pressure and where to aim
fr_desc: Les trois rôles du fluide de coupe, les types (émulsion, huile, air, MQL, cryogénie), arrosage dessus ou dessous en tournage, et les plages de pression utiles selon Sandvik Coromant.
en_desc: The three jobs of cutting fluid, the types (emulsion, oil, air, MQL, cryogenic), over versus under coolant in turning, and useful pressure ranges per Sandvik Coromant.
reviewed: 2026-11-28
---
=== fr
Le fluide de coupe a trois rôles : **évacuer les copeaux**, **refroidir** et **lubrifier** entre l’outil et la pièce. Bien appliqué, il améliore la sécurité du procédé, la durée de vie des outils et la qualité des pièces. Mal dirigé ou mal entretenu, il coûte cher sans rien apporter : pièces rouillées, bac qui sent, irritations de la peau. Ce guide couvre les types de fluide, où viser, quelle pression, comment mesurer et corriger la concentration, et l’entretien du bac.

## Module 1 — Les types de fluide

| Type | Description | Usage |
|---|---|---|
| **Émulsion** (soluble) | Eau + concentré (souvent 5 à 10 %) | Le plus courant en tournage et fraisage |
| **Huile entière** | Huile pure | Certaines machines (décolleteuses), taraudage, rectification |
| **Air comprimé** | Souffle | Évacue les copeaux, refroidit mal |
| **MQL** | Air + quantité minimale d’huile | Équipement spécial ; pièces presque sèches |
| **Cryogénie** | Gaz liquéfié | Refroidissement maximal, équipement spécial |

L’usinage **à sec** est parfois possible et avantageux (coût, environnement) avec le bon outil et le bon grade de carbure. En fraisage interrompu, il évite les chocs thermiques.

## Module 2 — Où viser

En tournage, Sandvik Coromant distingue trois façons d’arroser :

- **Arrosage de précision dessus** (côté face de coupe) : refroidit et améliore le contrôle des copeaux ; avec de la pression, aide à les fractionner.
- **Arrosage dessous** (côté dépouille) : évacue la chaleur de la plaquette et prolonge la durée de vie.
- **Arrosage conventionnel** (buses orientables, gros débit) : inonde la zone ; pas conçu pour la haute pression.

Sandvik recommande l’arrosage dessous pour la durée de vie, dessus (et dessous) quand le contrôle des copeaux pose problème, et les deux pour les grades de carbure à revêtement PVD mince (superalliages, inox) afin d’éviter la déformation plastique.

En fraisage et perçage : **par le centre** de l’outil quand c’est possible ; sinon, buses orientées **dans la coupe**, à vérifier après chaque changement d’outil.

> [!WARN] Arrosage intermittent sur des plaquettes carbure : chocs thermiques et fissures en peigne. Arrosez abondamment et sans interruption, ou pas du tout.

## Module 3 — Plages de pression (arrosage de précision, selon Sandvik Coromant)

| Pression | Effet |
|---|---|
| 7–10 bar (100–150 psi) | Meilleur contrôle des copeaux dans l’acier et les matières courantes |
| 70–80 bar (1 000–1 200 psi) | Fractionnement des copeaux |
| 150–200 bar (2 200–2 900 psi) | Matières exigeantes : inox duplex, superalliages |

La haute pression consomme de l’énergie et demande une pompe et un filtrage adaptés ; elle se justifie surtout en inox, en superalliages (voir [[inconel]]) et en perçage profond.

## Module 4 — Mesurer et corriger la concentration

Le **réfractomètre** donne une lecture en degrés Brix. Le fabricant du fluide fournit un **facteur de réfraction** propre à son produit.

> [!FORMULA] concentration (%) = lecture Brix × facteur de réfraction du fluide

> [!EXAMPLE] **Correction d’un bac** (valeurs illustratives ; prenez le facteur et la plage de votre fiche technique).
> - Lecture 2,7 °Bx, facteur 1,5 : concentration = 2,7 × 1,5 ≈ **4 %**. Cible : **6 %**.
> - Bac de **400 L** à 4 % : il contient 16 L de concentré.
> - Concentré pur à ajouter (x) : (16 + x) ÷ (400 + x) = 0,06 → 16 + x = 24 + 0,06x → x = 8 ÷ 0,94 ≈ **8,5 L**.
> - S’il n’y a pas la place dans le bac, retirez d’abord du fluide, ou faites l’appoint avec un prémélange plus concentré que la cible.

> [!NOTE] L’eau s’évapore, le concentré reste : un bac qu’on complète toujours au même prémélange devient de plus en plus concentré. Mesurez avant chaque appoint et ajustez le prémélange en conséquence.

> [!TIP] **Calculateur :** quantité de concentré et d’eau, correction du bassin et lecture du réfractomètre, avec la capacité du réservoir de plus de 200 machines : [calculateur de liquide de coupe](/outils/calculateur-liquide-de-coupe/).

## Module 5 — Entretenir le bac

| Signe | Cause probable | Action |
|---|---|---|
| Odeur d’œuf pourri (lundi matin) | Bactéries anaérobies, fluide stagnant | Circulation, écumage, correction de concentration ; vidange si persistant |
| Pellicule d’huile en surface | Huile de fuite (glissières, hydraulique) | Écumer régulièrement |
| Mousse | Concentration trop forte, eau très douce, débit élevé | Mesurer, corriger |
| Rouille sur pièces et table | Concentration trop faible | Mesurer, ajouter du concentré |
| Irritation de la peau | Concentration trop forte, fluide contaminé | Corriger ; gants, crème barrière, lavage des mains |

- Ajoutez du **prémélange**, jamais de l’eau seule ou du concentré pur directement en grande quantité sans mesurer.
- Nettoyez le bac et les copeaux accumulés lors des vidanges.
- Éliminez le fluide usé selon les règles locales : il ne va pas à l’égout.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Concentration « à l’œil » | Rouille ou mousse | Réfractomètre et facteur du fabricant |
| Arrosage intermittent sur carbure | Fissures thermiques | Abondant ou à sec |
| Buses mal orientées après un changement d’outil | Copeaux recoupés, usure | Vérifier à chaque outil |
| Appoint à l’eau seule | Concentration qui baisse | Prémélange mesuré |
| Huile de fuite jamais écumée | Bac qui sent | Écumage régulier |

## Liste de vérification

- [ ] Concentration mesurée (réfractomètre) et dans la plage du fabricant
- [ ] Facteur de réfraction du fluide noté près du réfractomètre
- [ ] Buses dirigées vers la zone de coupe, pas vers le porte-outil
- [ ] Arrosage par le centre utilisé quand l’outil le permet
- [ ] Pression adaptée à la matière
- [ ] Bac écumé et fluide entretenu (odeur, mousse, huiles étrangères)

## FAQ

### À sec ou arrosé en fraisage ?
Ça dépend de la matière et du grade de carbure ; en fraisage interrompu, l’arrosage peut causer des fissures thermiques. Suivez la recommandation du fabricant d’outils. Sandvik Coromant recommande toutefois le fluide pour la finition de l’inox et de l’aluminium (éviter que le métal se colle à la surface), les alliages réfractaires à basse vitesse et les parois minces.

### La haute pression vaut-elle l’investissement ?
Pour l’inox, les superalliages et le perçage profond, souvent oui ; elle consomme plus d’énergie, à prendre en compte.

### À quelle fréquence mesurer ?
Au minimum à chaque appoint, et selon un calendrier fixe (par exemple chaque semaine) noté dans l’entretien de la machine ; voir [[preventive-maintenance]].

## À valider en atelier (Michaël)

- Fluides, facteurs de réfraction et concentrations utilisés chez nous.
- Pression disponible sur nos machines.
- Fréquence de mesure et de vidange.

## Sources

- [Sandvik Coromant — How to apply coolant and cutting fluid in turning](https://www.sandvik.coromant.com/en-gb/knowledge/general-turning/how-to-apply-coolant-and-cutting-fluid-in-turning) : rôles, types de fluides, arrosage dessus et dessous, plages de pression. Consulté le 28 novembre 2026.
- [Sandvik Coromant — Troubleshooting in turning](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/troubleshooting-turning) : fissures thermiques et arrosage intermittent.
- [Sandvik Coromant — Fraisage à sec ou avec fluide](https://www.sandvik.coromant.com/en-us/knowledge/milling/dry-milling-or-with-cutting-fluid) : chocs thermiques, ébauche à sec, exceptions. Consulté le 28 novembre 2026.
- [Kennametal — Essential tips for troubleshooting indexable milling](https://www.kennametal.com/us/en/resources/blog/metal-cutting/essential-tips-for-troubleshooting-indexable-milling.html) : fissures thermiques en fraisage. Consulté le 28 novembre 2026.
- [ISCAR — JETCUT, outils pour arrosage haute pression](https://www.iscar.com/en-us/products/turning/jetcut-line) : arrosage 70 bar pour le contrôle des copeaux. Consulté le 28 novembre 2026.
- [Master Fluid Solutions — Technical Bulletin #110](https://www.masterfluids.com/na/en-us/technical-information/technical-bulletin.php?tbid=110) : concentration typique 5–10 %, facteur Brix comme multiplicateur. Consulté le 28 novembre 2026.
- [Castrol — Maintaining Coolant (PDF)](https://www.castrol.com/content/dam/castrol/country-sites-new/en_us/united-states/home/documents/learn/image-coolant-reference-materials-digital.pdf) : concentration = Brix × facteur, bactéries et huile étrangère. Consulté le 28 novembre 2026.
- [HSE — COSHH MW5 : Managing fluid quality (PDF)](https://www.hse.gov.uk/pubns/guidance/mw5.pdf) : évaporation, appoint sous la concentration cible, contrôles quotidiens et hebdomadaires, huile étrangère. Consulté le 28 novembre 2026.
- [oelheld — Troubleshooting for water miscible coolants](https://www.oelheld.com/en/service/faqs/troubleshooting-for-water-miscible-coolants/) : causes de mousse, de corrosion et d’irritation. Consulté le 28 novembre 2026.

=== en
Cutting fluid has three jobs: **clear chips**, **cool** and **lubricate** between tool and part. Applied well, it improves process security, tool life and part quality. Poorly aimed or poorly maintained, it costs money and gives nothing back: rusty parts, a smelly sump, skin irritation. This guide covers fluid types, where to aim, what pressure, how to measure and correct concentration, and sump care.

## Module 1 — Fluid types

| Type | Description | Use |
|---|---|---|
| **Emulsion** (soluble) | Water + concentrate (often 5 to 10%) | Most common in turning and milling |
| **Straight oil** | Neat oil | Some machines (screw machines), tapping, grinding |
| **Compressed air** | Blast | Clears chips, cools poorly |
| **MQL** | Air + minimum quantity of oil | Special equipment; nearly dry parts |
| **Cryogenic** | Liquefied gas | Maximum cooling, special equipment |

**Dry** machining is sometimes possible and worthwhile (cost, environment) with the right tool and carbide grade. In interrupted milling it avoids thermal shock.

## Module 2 — Where to aim

In turning, Sandvik Coromant distinguishes three ways to apply coolant:

- **Precision overhead coolant** (rake face side): cools and improves chip control; with pressure, helps break chips.
- **Precision under coolant** (flank side): removes heat from the insert and extends tool life.
- **Conventional flood** (adjustable nozzles, high flow): floods the zone; not designed for high pressure.

Sandvik recommends under coolant for tool life, overhead (and under) when chip control is a problem, and both for thin PVD-coated carbide grades (superalloys, stainless) to avoid plastic deformation.

In milling and drilling: **through-tool** whenever possible; otherwise nozzles aimed **into the cut**, checked after every tool change.

> [!WARN] Intermittent coolant on carbide inserts: thermal shock and comb cracks. Flood steadily, or run dry.

## Module 3 — Pressure ranges (precision coolant, per Sandvik Coromant)

| Pressure | Effect |
|---|---|
| 7–10 bar (100–150 psi) | Better chip control in steel and common materials |
| 70–80 bar (1,000–1,200 psi) | Chip breaking |
| 150–200 bar (2,200–2,900 psi) | Demanding materials: duplex stainless, superalloys |

High pressure uses energy and needs a suitable pump and filtration; it pays off mostly in stainless, superalloys (see [[inconel]]) and deep drilling.

## Module 4 — Measuring and correcting concentration

The **refractometer** reads in degrees Brix. The fluid maker gives a **refractive factor** specific to its product.

> [!FORMULA] concentration (%) = Brix reading × the fluid’s refractive factor

> [!EXAMPLE] **Correcting a sump** (illustrative values; use the factor and range from your data sheet).
> - Reading 2.7 °Bx, factor 1.5: concentration = 2.7 × 1.5 ≈ **4%**. Target: **6%**.
> - **400 L** sump at 4%: it holds 16 L of concentrate.
> - Neat concentrate to add (x): (16 + x) ÷ (400 + x) = 0.06 → 16 + x = 24 + 0.06x → x = 8 ÷ 0.94 ≈ **8.5 L**.
> - If the sump has no room, draw some fluid off first, or top up with a premix richer than the target.

> [!NOTE] Water evaporates, concentrate stays: a sump always topped up with the same premix gets richer and richer. Measure before every top-up and adjust the premix accordingly.

> [!TIP] **Calculator:** concentrate and water amounts, sump correction and refractometer reading, with tank capacity for 200+ machines: [cutting fluid calculator](/outils/calculateur-liquide-de-coupe/).

## Module 5 — Sump care

| Sign | Likely cause | Action |
|---|---|---|
| Rotten-egg smell (Monday morning) | Anaerobic bacteria, stagnant fluid | Circulation, skimming, concentration correction; dump if it persists |
| Oil film on top | Tramp oil (way lube, hydraulics) | Skim regularly |
| Foam | Concentration too high, very soft water, high flow | Measure, correct |
| Rust on parts and table | Concentration too low | Measure, add concentrate |
| Skin irritation | Concentration too high, contaminated fluid | Correct; gloves, barrier cream, hand washing |

- Add **premix**; never large amounts of plain water or neat concentrate without measuring.
- Clean the sump and accumulated chips when dumping.
- Dispose of spent fluid per local rules: it does not go down the drain.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Concentration “by eye” | Rust or foam | Refractometer and maker’s factor |
| Intermittent coolant on carbide | Thermal cracks | Flood or dry |
| Nozzles off-target after a tool change | Recut chips, wear | Check every tool |
| Topping up with plain water | Concentration drops | Measured premix |
| Tramp oil never skimmed | Smelly sump | Regular skimming |

## Checklist

- [ ] Concentration measured (refractometer) and within the maker’s range
- [ ] Fluid’s refractive factor posted next to the refractometer
- [ ] Nozzles aimed at the cutting zone, not the holder
- [ ] Through-tool coolant used when the tool allows
- [ ] Pressure suited to the material
- [ ] Sump skimmed and fluid maintained (smell, foam, tramp oil)

## FAQ

### Dry or flood in milling?
It depends on the material and carbide grade; in interrupted milling, coolant can cause thermal cracks. Follow the tool maker’s recommendation. Sandvik Coromant still recommends fluid for finishing stainless and aluminium (to stop metal smearing onto the surface), for heat-resistant alloys at low speed, and for thin walls.

### Is high pressure worth the investment?
For stainless, superalloys and deep drilling, often yes; it uses more energy, which must be accounted for.

### How often should I measure?
At least at every top-up, and on a fixed schedule (weekly, for example) logged in the machine’s maintenance; see [[preventive-maintenance]].

## For Michaël to review

- Fluids, refractive factors and concentrations we use.
- Pressure available on our machines.
- Measuring and dumping frequency.

## Sources

- [Sandvik Coromant — How to apply coolant and cutting fluid in turning](https://www.sandvik.coromant.com/en-gb/knowledge/general-turning/how-to-apply-coolant-and-cutting-fluid-in-turning): roles, fluid types, overhead and under coolant, pressure ranges. Consulted November 28, 2026.
- [Sandvik Coromant — Troubleshooting in turning](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/troubleshooting-turning): thermal cracks and intermittent coolant.
- [Sandvik Coromant — Dry milling or with cutting fluid](https://www.sandvik.coromant.com/en-us/knowledge/milling/dry-milling-or-with-cutting-fluid): thermal shock, dry roughing, exceptions. Consulted November 28, 2026.
- [Kennametal — Essential tips for troubleshooting indexable milling](https://www.kennametal.com/us/en/resources/blog/metal-cutting/essential-tips-for-troubleshooting-indexable-milling.html): thermal cracks in milling. Consulted November 28, 2026.
- [ISCAR — JETCUT high-pressure coolant tools](https://www.iscar.com/en-us/products/turning/jetcut-line): 70-bar coolant for chip control. Consulted November 28, 2026.
- [Master Fluid Solutions — Technical Bulletin #110](https://www.masterfluids.com/na/en-us/technical-information/technical-bulletin.php?tbid=110): typical 5–10% concentration, Brix factor as a multiplier. Consulted November 28, 2026.
- [Castrol — Maintaining Coolant (PDF)](https://www.castrol.com/content/dam/castrol/country-sites-new/en_us/united-states/home/documents/learn/image-coolant-reference-materials-digital.pdf): concentration = Brix × factor, bacteria and tramp oil. Consulted November 28, 2026.
- [HSE — COSHH MW5: Managing fluid quality (PDF)](https://www.hse.gov.uk/pubns/guidance/mw5.pdf): evaporation, top up below target, daily and weekly checks, tramp oil. Consulted November 28, 2026.
- [oelheld — Troubleshooting for water miscible coolants](https://www.oelheld.com/en/service/faqs/troubleshooting-for-water-miscible-coolants/): causes of foam, corrosion and skin irritation. Consulted November 28, 2026.
