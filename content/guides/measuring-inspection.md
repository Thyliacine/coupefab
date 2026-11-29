---
id: measuring-inspection
hub: shop
order: 48
nav: Mesure et contrôle | Measuring and inspection
kicker: Atelier · métrologie | Shop · inspection
level: debutant
schema: HowTo
tags: measuring, mesure, inspection, contrôle, métrologie, caliper, pied à coulisse, micrometer, micromètre, abbe, parallax, parallaxe, thermal expansion, dilatation, first article, première pièce, gauge, jauge
related: tolerances, probing, fixturing, lathe-finish-chatter
fr_slug: mesure-controle-pied-a-coulisse-micrometre
en_slug: measuring-inspection-caliper-micrometer
fr_title: Mesure et contrôle en atelier : pied à coulisse, micromètre et erreurs à éviter
en_title: Shop measuring and inspection: calipers, micrometers and the errors to avoid
fr_desc: Choisir l’instrument selon la tolérance, comprendre le principe d’Abbe, éviter les erreurs de force, de parallaxe et de température, et organiser le contrôle de première pièce.
en_desc: Choosing the instrument for the tolerance, understanding Abbe’s principle, avoiding force, parallax and temperature errors, and organizing first-article inspection.
reviewed: 2026-11-28
---
=== fr
Une pièce n’est bonne que si on peut le **prouver par la mesure**. Le pied à coulisse est pratique, mais il n’est pas l’instrument de toutes les tolérances, et une mesure dépend autant de la méthode (force, position, température) que de l’instrument. Ce guide résume les règles de base d’après les guides de Mitutoyo : choisir l’instrument, comprendre le principe d’Abbe, éviter les grandes sources d’erreur et organiser le contrôle de première pièce.

## Module 1 — Choisir l’instrument

| Instrument | Points forts | Limites |
|---|---|---|
| **Pied à coulisse** | Polyvalent : extérieur, intérieur, profondeur, épaulement | Ne respecte pas le principe d’Abbe ; sensible à la force et au basculement du bec |
| **Micromètre** | Échelle dans l’axe de mesure (principe d’Abbe respecté), cliquet de force | Une plage de 25 mm par instrument ; sensible à la chaleur de la main |
| **Comparateur** | Écarts, faux-rond, alignement, planéité relative | Mesure relative, nécessite une référence |
| **Jauges entre / n’entre pas** | Rapide et sans interprétation en production | Pas de valeur chiffrée |
| **Cales étalons, bagues** | Référence pour régler et vérifier les instruments | Manipulation soignée, gants |

> [!NOTE] **Résolution ≠ précision.** Mitutoyo le souligne : la résolution est constante, la précision obtenue varie beaucoup selon la méthode. Un affichage à 0,01 mm ne garantit pas une mesure juste à 0,01 mm.

### La règle des dix

Une règle d’atelier courante : l’instrument doit être environ **dix fois plus précis** que la tolérance à vérifier. Une tolérance de ± 0,01 mm (intervalle de 0,02 mm) demande donc un instrument fiable à environ 0,002 mm : un micromètre, pas un pied à coulisse. À adapter selon les exigences qualité du client : la règle remonte à la MIL-STD-120 (1950), et beaucoup d’exigences d’étalonnage actuelles retiennent plutôt 4 pour 1 (Mitutoyo).

## Module 2 — Le principe d’Abbe

« La précision maximale est obtenue quand l’échelle et l’axe de mesure sont confondus. » Le micromètre respecte ce principe ; pas le pied à coulisse. Si le bec mobile bascule (force excessive, guide usé), l’erreur grandit avec la distance entre l’échelle et le point de contact.

> [!EXAMPLE] **Basculement du bec (exemple de Mitutoyo).** Un basculement de 0,01 mm sur 50 mm, avec des becs de 40 mm : erreur au bout des becs = 40 × 0,01 ÷ 50 = **0,008 mm**. Mesurer près de la règle réduit cette erreur.

## Module 3 — Les sources d’erreur

1. **Force de mesure** : le pied à coulisse n’a pas de dispositif de force constante ; mesurer avec une force légère et régulière. Le micromètre se lit au cliquet.
2. **Bout des becs** : mesurer le plus près possible de la règle, pas avec la pointe.
3. **Parallaxe** (vernier) : lire bien en face.
4. **Petits alésages** : l’épaisseur des becs intérieurs fausse la mesure ; enfoncer les becs au maximum, ou utiliser une jauge ou un micromètre d’intérieur.
5. **Température** : écart entre l’instrument et la pièce, pièce chaude sortant de la machine, chaleur de la main sur le micromètre.

### La température en chiffres

La référence pour les mesures dimensionnelles est **20 °C**. L’acier se dilate d’environ 10,2 µm par mètre et par degré (valeur citée par Mitutoyo pour l’échelle en inox et l’acier), l’aluminium d’environ 23 µm par mètre et par degré (21 à 24 selon l’alliage). Les aciers courants vont d’environ 10,8 à 12,5 µm.

> [!EXAMPLE] **Pièce d’aluminium de 100 mm, mesurée à 35 °C au sortir de la machine.**
> - Dilatation : 100 × 15 × 0,000 023 ≈ **0,035 mm**.
> - L’instrument en acier, à 20 °C, ne compense pas : la pièce paraît plus grande de 0,035 mm.
> - Une cote de 100,00 ± 0,02 mesurée « bonne » à 100,02 sera à environ 99,99 une fois refroidie : encore bonne, mais une cote mesurée à 99,99 à chaud sera hors tolérance à froid (≈ 99,955).
> D’où la règle : on valide une cote serrée **pièce refroidie**.

> [!TIP] Mitutoyo montre que la chaleur de la main dilate le bâti d’un micromètre et une barre étalon. Tenez le micromètre par ses isolants, ou portez des gants pour régler sur une cale.

## Module 4 — Contrôle de première pièce

1. Instruments étalonnés, nettoyés et à zéro.
2. Pièce et instrument à la même température.
3. Cotes critiques mesurées avec l’instrument adapté (micromètre, jauge, MMT).
4. Résultats notés avec le numéro de plan et la **révision**.
5. Correcteurs d’usure ajustés avant la série ; fréquence de contrôle décidée pour la suite.

Pour lire les tolérances et le GD&T du plan : [[tolerances]] et [[reading-drawings-gdt]]. Pour mesurer sur la machine : [[probing]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Valider ± 0,01 mm au pied à coulisse | Pièces douteuses acceptées | Micromètre ou jauge |
| Mesurer une pièce chaude | Hors cote une fois refroidie | Attendre le retour à la température de l’atelier |
| Serrer fort le pied à coulisse | Basculement, erreur | Force légère et régulière |
| Mesurer avec la pointe des becs | Erreur d’Abbe maximale | Près de la règle |
| Régler le micromètre à main nue | Dilatation | Isolants ou gants |
| Plan sans révision noté | Mauvaise version contrôlée | Révision sur le rapport |

## Liste de vérification

- [ ] Instruments étalonnés et à zéro
- [ ] Instrument au moins ~10 fois plus précis que la tolérance
- [ ] Pièce et instrument à la même température
- [ ] Cotes critiques mesurées avec l’instrument adapté
- [ ] Résultats notés avec le numéro de plan et la révision
- [ ] Correcteurs d’usure ajustés avant la série

## FAQ

### Quand passer au micromètre ?
Quand la tolérance devient serrée par rapport à la précision du pied à coulisse ; la règle des dix donne un ordre de grandeur (à valider selon vos exigences qualité).

### Pourquoi mes mesures changent selon l’opérateur ?
Force de mesure, position sur les becs et lecture : standardisez la méthode et privilégiez les instruments à force constante.

### Faut-il étalonner un instrument neuf ?
Il est livré avec un certificat, mais il entre ensuite dans le programme d’étalonnage de l’atelier comme les autres.

## À valider en atelier (Michaël)

- Règle de choix d’instrument utilisée chez nous.
- Fréquence d’étalonnage des instruments.
- Temps d’attente avant mesure des pièces chaudes.

## Sources

- [Mitutoyo — Quick Guide to Precision Measuring Instruments (PDF)](https://www2.mitutoyo.co.jp/eng/support/service/catalog/08/E11003.pdf) : principe d’Abbe, sources d’erreur du pied à coulisse, exemple de basculement, dilatation du micromètre tenu à la main, coefficient (10,2 ± 1) × 10⁻⁶ /K. Consulté le 28 novembre 2026.
- [Mitutoyo — Calipers, quick guide (PDF)](https://www2.mitutoyo.co.jp/eng/products/menu/QuickGuide_Calipers.pdf) : résolution et précision, force de mesure. Consulté le 28 novembre 2026.
- [Modern Machine Shop — The rule of thumb (part 1)](https://www.mmsonline.com/articles/the-rule-of-thumb-part-1) : règle du 10 pour 1, résolution ≈ 1/10 de l’intervalle de tolérance. Consulté le 28 novembre 2026.
- [Mitutoyo America — Decision rules, TAR and TUR (PDF)](https://www.mitutoyo.com/webfoo/wp-content/uploads/15005A.pdf) : MIL-STD-120 (1950), 10:1 devenu souvent 4:1. Consulté le 28 novembre 2026.
- [ISO 1:2022 — Température de référence normale pour les spécifications géométriques des produits](https://www.iso.org/standard/80702.html) : 20 °C. Consulté le 28 novembre 2026.
- [Engineering ToolBox — Linear thermal expansion coefficients](https://www.engineeringtoolbox.com/linear-expansion-coefficients-d_95.html) : aluminium 23 (alliages 21–24), acier 10,8–12,5 µm/(m·K). Consulté le 28 novembre 2026.

=== en
A part is only good if you can **prove it by measurement**. The caliper is handy, but it is not the instrument for every tolerance, and a measurement depends as much on method (force, position, temperature) as on the instrument. This guide sums up the basics from Mitutoyo’s guides: choosing the instrument, understanding Abbe’s principle, avoiding the main error sources and organising first-article inspection.

## Module 1 — Choosing the instrument

| Instrument | Strengths | Limits |
|---|---|---|
| **Caliper** | Versatile: outside, inside, depth, step | Doesn’t follow Abbe’s principle; sensitive to force and jaw tilt |
| **Micrometer** | Scale in line with the measurement (Abbe’s principle), ratchet for force | One 25 mm range per instrument; sensitive to hand heat |
| **Dial indicator** | Deviations, runout, alignment, relative flatness | Relative measurement, needs a reference |
| **Go / no-go gauges** | Fast and unambiguous in production | No numeric value |
| **Gauge blocks, rings** | Reference to set and check instruments | Careful handling, gloves |

> [!NOTE] **Resolution ≠ accuracy.** Mitutoyo stresses it: resolution is constant, achievable accuracy varies a lot with method. A 0.01 mm display doesn’t guarantee a measurement accurate to 0.01 mm.

### The rule of ten

A common shop rule: the instrument should be about **ten times more accurate** than the tolerance being checked. A ± 0.01 mm tolerance (0.02 mm band) therefore needs an instrument good to about 0.002 mm: a micrometer, not a caliper. Adjust to the customer’s quality requirements: the rule dates back to MIL-STD-120 (1950), and many current calibration requirements use 4:1 instead (Mitutoyo).

## Module 2 — Abbe’s principle

“Maximum accuracy is obtained when the scale and the measurement axis are on the same line.” The micrometer follows this principle; the caliper does not. If the moving jaw tilts (excess force, worn guide), the error grows with the distance between the scale and the contact point.

> [!EXAMPLE] **Jaw tilt (Mitutoyo’s example).** A tilt of 0.01 mm over 50 mm, with 40 mm jaws: error at the jaw tip = 40 × 0.01 ÷ 50 = **0.008 mm**. Measuring close to the beam reduces it.

## Module 3 — Error sources

1. **Measuring force**: the caliper has no constant-force device; measure with a light, steady force. Read the micrometer with the ratchet.
2. **Jaw tips**: measure as close to the beam as possible, not with the tips.
3. **Parallax** (vernier): read straight on.
4. **Small bores**: inside-jaw thickness skews the reading; push the jaws in fully, or use a gauge or inside micrometer.
5. **Temperature**: instrument vs part difference, hot part fresh off the machine, hand heat on the micrometer.

### Temperature by the numbers

The reference for dimensional measurement is **20 °C**. Steel expands about 10.2 µm per metre per degree (the value Mitutoyo cites for stainless scales and steel), aluminium about 23 µm per metre per degree (21 to 24 depending on alloy). Common steels range from about 10.8 to 12.5 µm.

> [!EXAMPLE] **100 mm aluminium part, measured at 35 °C straight off the machine.**
> - Expansion: 100 × 15 × 0.000023 ≈ **0.035 mm**.
> - The steel instrument at 20 °C does not compensate: the part reads 0.035 mm large.
> - A 100.00 ± 0.02 dimension that reads “good” at 100.02 will be about 99.99 once cool: still good, but one read at 99.99 hot will be out of tolerance cold (≈ 99.955).
> Hence the rule: approve tight dimensions on a **cooled part**.

> [!TIP] Mitutoyo shows that hand heat expands a micrometer frame and a setting standard. Hold the micrometer by its insulators, or wear gloves when setting on a block.

## Module 4 — First-article inspection

1. Instruments calibrated, clean and zeroed.
2. Part and instrument at the same temperature.
3. Critical dimensions measured with the right instrument (micrometer, gauge, CMM).
4. Results recorded with the drawing number and **revision**.
5. Wear offsets adjusted before the run; inspection frequency set for the rest.

To read the print’s tolerances and GD&T: [[tolerances]] and [[reading-drawings-gdt]]. To measure on the machine: [[probing]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Approving ± 0.01 mm with a caliper | Doubtful parts accepted | Micrometer or gauge |
| Measuring a hot part | Out of size once cool | Wait for shop temperature |
| Squeezing the caliper hard | Tilt, error | Light, steady force |
| Measuring with the jaw tips | Maximum Abbe error | Close to the beam |
| Setting the micrometer bare-handed | Expansion | Insulators or gloves |
| No drawing revision recorded | Wrong version inspected | Revision on the report |

## Checklist

- [ ] Instruments calibrated and zeroed
- [ ] Instrument at least ~10 times more accurate than the tolerance
- [ ] Part and instrument at the same temperature
- [ ] Critical dimensions measured with the right instrument
- [ ] Results recorded with drawing number and revision
- [ ] Wear offsets adjusted before the run

## FAQ

### When should I switch to a micrometer?
When the tolerance gets tight relative to the caliper’s accuracy; the rule of ten gives an order of magnitude (validate against your quality requirements).

### Why do readings change from one operator to another?
Measuring force, position on the jaws and reading: standardise the method and favour constant-force instruments.

### Does a new instrument need calibration?
It ships with a certificate, but then joins the shop’s calibration programme like the others.

## For Michaël to review

- Our instrument selection rule.
- Instrument calibration frequency.
- Waiting time before measuring hot parts.

## Sources

- [Mitutoyo — Quick Guide to Precision Measuring Instruments (PDF)](https://www2.mitutoyo.co.jp/eng/support/service/catalog/08/E11003.pdf): Abbe’s principle, caliper error sources, tilt example, hand-held micrometer expansion, coefficient (10.2 ± 1) × 10⁻⁶ /K. Consulted November 28, 2026.
- [Mitutoyo — Calipers, quick guide (PDF)](https://www2.mitutoyo.co.jp/eng/products/menu/QuickGuide_Calipers.pdf): resolution and accuracy, measuring force. Consulted November 28, 2026.
- [Modern Machine Shop — The rule of thumb (part 1)](https://www.mmsonline.com/articles/the-rule-of-thumb-part-1): 10-to-1 rule, resolution ≈ 1/10 of the tolerance spread. Consulted November 28, 2026.
- [Mitutoyo America — Decision rules, TAR and TUR (PDF)](https://www.mitutoyo.com/webfoo/wp-content/uploads/15005A.pdf): MIL-STD-120 (1950), 10:1 now often stated as 4:1. Consulted November 28, 2026.
- [ISO 1:2022 — Standard reference temperature for geometrical product specification](https://www.iso.org/standard/80702.html): 20 °C. Consulted November 28, 2026.
- [Engineering ToolBox — Linear thermal expansion coefficients](https://www.engineeringtoolbox.com/linear-expansion-coefficients-d_95.html): aluminium 23 (alloys 21–24), steel 10.8–12.5 µm/(m·K). Consulted November 28, 2026.
