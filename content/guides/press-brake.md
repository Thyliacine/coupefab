---
id: press-brake
hub: process
order: 7
nav: Presse plieuse | Press brake
kicker: Procédé · formage | Process · forming
level: intermediaire
schema: HowTo
tags: press brake, bending, air bending, v-die, tonnage, inside radius, springback, sheet metal
related: bend-allowance, solidworks-sheet-metal, tolerances, materials-grades
prices: yes
fr_slug: presse-plieuse
en_slug: press-brake-bending
fr_title: Presse plieuse : abaque de pliage, tonnage et choix du V
en_title: Press brake: bend chart, tonnage and choosing the V
fr_desc: Abaque de pliage et tonnage de presse plieuse : règle des 8 fois l’épaisseur, rayon intérieur, tonnes par pied et retour élastique, d’après Steve Benson (The Fabricator).
en_desc: Press-brake bend chart and tonnage: the 8× thickness rule, inside radius, tons per foot and springback, from Steve Benson (The Fabricator).
reviewed: 2026-12-07
status: brouillon
---
=== fr
La presse plieuse forme la tôle entre un poinçon et une matrice en V. En **pliage en l’air** (le plus courant), l’angle dépend de la profondeur de pénétration du poinçon et le rayon intérieur dépend surtout de l’**ouverture du V**. Bien choisir le V, c’est donc choisir le rayon, le tonnage et la stabilité de l’angle. Ce guide couvre les règles de Benson, deux exemples chiffrés, le retour élastique, la sécurité et les erreurs courantes. En atelier au Québec, le tableau qui relie l’épaisseur, l’ouverture du V, le rayon et le tonnage s’appelle souvent un **abaque de pliage**. Ce guide n’en publie pas un universel : les règles ci-dessous servent à calculer la ligne qui correspond à votre outillage.

## Module 1 — Trois règles et une formule

Steve Benson, ancien président du Precision Sheet Metal Technology Council de la FMA, les résume dans *The Fabricator* :

| Règle | Énoncé | Limite |
|---|---|---|
| Règle des 8× | Ouverture du V ≈ 8 × épaisseur (base : acier laminé à froid 60 000 psi) ; donne un rayon intérieur proche de l’épaisseur | Le facteur peut varier de 6× à 12× selon l’épaisseur ; ne tient pas compte de la matière |
| Règle des 20 % | Rayon intérieur ≈ % de l’ouverture du V : **15–17 %** acier laminé à froid, **20–22 %** inox 304, **9–11 %** aluminium 5052-H32 | Décrit le rayon obtenu, ne choisit pas le V (ignore retour élastique et tonnage) |
| Pli « vif » | Pour l’acier doux, le pli devient vif quand le rayon intérieur descend vers environ **63 %** de l’épaisseur : le poinçon marque la tôle | En dessous, il faut frapper ou mater, pas plier en l’air |

**Tonnage par pied de pli** (acier 60 000 psi = facteur 1) :

tonnes/pi = [ (575 × T²) / V ] × facteur matière

avec T et V en pouces. Le facteur matière = résistance à la traction ÷ 60 000 psi (par exemple 85 000 psi → 1,4). Multipliez par la longueur de pli en pieds et comparez à la capacité de la presse **et** de l’outillage.

## Module 2 — Démarche pas à pas

1. **Vérifier le rayon demandé** : il doit être supérieur au rayon de pli vif, sinon il est physiquement impossible en l’air.
2. **Choisir l’ouverture du V** : point de départ 8 × T, puis ajuster pour approcher le rayon voulu avec la règle des 20 %.
3. **Calculer le tonnage** avec la formule et la longueur de pli ; vérifier presse et outils.
4. **Calculer le rayon réel** avec le V disponible (règle des 20 %, valeur médiane).
5. **Calculer la déduction de pli** avec ce rayon — voir [[bend-allowance]].
6. **Vérifier l’aile minimale** : l’aile doit reposer sur les deux épaules du V pendant tout le pli.
7. **Planifier la séquence** pour éviter les collisions avec le poinçon et le bâti.
8. **Pli d’essai**, mesure de l’angle et des ailes, correction.

## Module 3 — Exemples chiffrés

> [!EXAMPLE] **Inox 304, T = 0,075 po, V = 0,551 po, traction 85 000 psi (facteur 1,4)** (exemple de l’article de Benson).
> - Tonnage = [(575 × 0,075²) ÷ 0,551] × 1,4 ≈ **8,2 tonnes par pied**.
> - Rayon intérieur ≈ 0,551 × 21 % ≈ **0,116 po**.

> [!EXAMPLE] **Acier laminé à froid de 3 mm (0,118 po), pli de 1 200 mm (3,94 pi)** (application des règles de Benson ; longueur de pli illustrative).
> - V de départ : 8 × 3 = **24 mm** (0,945 po).
> - Rayon intérieur attendu : 24 × 15–17 % ≈ **3,6 à 4,1 mm**. Rayon de pli vif : 0,63 × 3 ≈ 1,9 mm, donc le pli en l’air reste possible.
> - Tonnage : (575 × 0,118²) ÷ 0,945 ≈ **8,5 tonnes/pi** ; × 3,94 pi ≈ **33 tonnes** (tonnes courtes américaines, ≈ 30 t métriques).
> - On compare ce chiffre à la capacité de la presse **et** à la charge admissible de l’outillage par pied (ou par mètre).

## Module 4 — Retour élastique

Après le pli, la tôle se relâche un peu. Il augmente avec la résistance de la matière et le rapport rayon/épaisseur. On compense en pliant au-delà de l’angle (commande CNC avec correction d’angle, ou essais).

## Module 5 — Sécurité

Le point de pincement entre poinçon et matrice est l’un des plus dangereux de l’atelier. Protecteurs, rideaux lumineux ou dispositifs de protection conformes, pédale protégée, formation. Au Québec, voir les exigences de la CNESST sur les protecteurs de machines (RSST). Voir [[safety]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| V trop étroit pour « faire un petit rayon » | Surcharge de l’outil ou de la presse | Recalculer le tonnage ; accepter le rayon du V ou changer de procédé |
| Rayon de la CAO différent du rayon réel | Déplié faux | Rayon de la CAO = rayon obtenu avec le V réel |
| Aile trop courte | L’aile tombe dans le V | Aile minimale vérifiée avant de couper |
| Pli parallèle au laminage sur aluminium traité, sans vérifier le rayon minimal | Fissures | Orienter la pièce ou augmenter le rayon |

## Liste de vérification

- [ ] Rayon demandé supérieur au rayon de pli vif
- [ ] Ouverture du V choisie (départ 8 × T, ajustée avec la règle des 20 %)
- [ ] Tonnage calculé pour la longueur de pli, comparé à la presse **et** à l’outillage
- [ ] Déduction de pli calculée avec le rayon réel
- [ ] Aile minimale respectée (repose sur les deux épaules du V)
- [ ] Séquence de pliage vérifiée pour éviter les collisions
- [ ] Sens de laminage vérifié pour les petits rayons (aluminium traité)
- [ ] Protecteurs, rideaux lumineux et pédale protégée en place ; cadenassage pour changer l’outillage (voir [[lockout-cadenassage]])
- [ ] Pli d’essai mesuré (angle et ailes) avant la série

## FAQ

### Pliage en l’air, frappe ou matage ?
En l’air : un jeu d’outils pour plusieurs angles, peu de tonnage, angle sensible aux variations. Frappe (bottoming) et matage (coining) : angle plus constant, beaucoup plus de tonnage.

## À valider en atelier (Michaël)

- Les ouvertures de V disponibles, la capacité des presses et la charge admissible de l’outillage.
- La longueur de pli de 1 200 mm de l’exemple (illustrative).
- Une séquence de pliage type à illustrer.

## Sources

- [The Fabricator — Six steps for selecting the right die for press brakes (S. Benson)](https://www.thefabricator.com/thefabricator/article/bending/six-steps-for-selecting-the-right-die-for-press-brakes), consulté le 28 novembre 2026.
- [WILA — V-opening (règle de 6 à 8 × l’épaisseur, rayon naturel en % de l’ouverture)](https://www.wilatooling.com/en-us/knowledge-innovation/knowledge-articles/v-opening/), consulté le 28 novembre 2026.
- [KD Machinery — Press brakes buying guide (formule 575 × T² ÷ V)](https://www.kdmachinery.com/buying-guide/fabrication-buying-guide/press-brakes/), consulté le 28 novembre 2026.
- [CNESST — Règlement sur la santé et la sécurité du travail (RSST)](https://www.legisquebec.gouv.qc.ca/fr/document/rc/S-2.1,%20r.%2013), consulté le 28 novembre 2026.
=== en
A press brake forms sheet between a punch and a V-die. In **air bending** (the most common), the angle depends on punch penetration depth and the inside radius depends mostly on the **V opening**. Choosing the V means choosing the radius, the tonnage and angle stability. This guide covers Benson’s rules, two worked examples, springback, safety and common mistakes. On the shop floor, the table that ties thickness, V opening, radius and tonnage together is usually called a **bend chart**. This guide does not publish a universal one: the rules below are how you calculate the row that matches your tooling.

## Module 1 — Three rules and a formula

Steve Benson, former chair of the FMA’s Precision Sheet Metal Technology Council, sums them up in *The Fabricator*:

| Rule | Statement | Limit |
|---|---|---|
| 8× rule | V opening ≈ 8 × thickness (based on 60,000 psi cold-rolled steel); gives an inside radius close to thickness | The factor can range 6× to 12× with thickness; ignores material type |
| 20 percent rule | Inside radius ≈ % of V opening: **15–17%** cold-rolled steel, **20–22%** 304 stainless, **9–11%** 5052-H32 aluminum | Describes the resulting radius, does not pick the V (ignores springback and tonnage) |
| Sharp bend | For mild steel, a bend turns sharp when the inside radius drops to about **63%** of thickness: the punch digs into the sheet | Below that you must bottom or coin, not air bend |

**Tonnage per foot of bend** (60,000 psi steel = factor 1):

tons/ft = [ (575 × T²) / V ] × material factor

with T and V in inches. Material factor = tensile strength ÷ 60,000 psi (e.g. 85,000 psi → 1.4). Multiply by bend length in feet and compare with the capacity of the press **and** the tooling.

## Module 2 — Step by step

1. **Check the specified radius**: it must exceed the sharp-bend radius, or it is physically impossible in air bending.
2. **Choose the V opening**: start at 8 × T, then adjust toward the target radius with the 20 percent rule.
3. **Compute tonnage** with the formula and bend length; check press and tooling.
4. **Compute the real radius** with the available V (20 percent rule, median value).
5. **Compute bend deduction** with that radius — see [[bend-allowance]].
6. **Check minimum flange**: the flange must rest on both die shoulders throughout the bend.
7. **Plan the sequence** to avoid collisions with the punch and frame.
8. **Test bend**, measure angle and flanges, correct.

## Module 3 — Worked examples

> [!EXAMPLE] **304 stainless, T = 0.075 in, V = 0.551 in, tensile 85,000 psi (factor 1.4)** (example from Benson’s article).
> - Tonnage = [(575 × 0.075²) ÷ 0.551] × 1.4 ≈ **8.2 tons per foot**.
> - Inside radius ≈ 0.551 × 21% ≈ **0.116 in**.

> [!EXAMPLE] **3 mm (0.118 in) cold-rolled steel, 1,200 mm (3.94 ft) bend** (applying Benson’s rules; bend length is illustrative).
> - Starting V: 8 × 3 = **24 mm** (0.945 in).
> - Expected inside radius: 24 × 15–17% ≈ **3.6 to 4.1 mm**. Sharp-bend radius: 0.63 × 3 ≈ 1.9 mm, so air bending is still possible.
> - Tonnage: (575 × 0.118²) ÷ 0.945 ≈ **8.5 tons/ft**; × 3.94 ft ≈ **33 tons** (US short tons, ≈ 30 metric tonnes).
> - Compare that figure with the press capacity **and** the tooling’s rated load per foot (or per metre).

## Module 4 — Springback

After bending, the sheet relaxes slightly. It grows with material strength and radius-to-thickness ratio. Compensate by overbending (CNC control with angle correction, or trials).

## Module 5 — Safety

The pinch point between punch and die is one of the most dangerous in the shop. Guards, light curtains or compliant safeguarding devices, guarded foot pedal, training. In Quebec, see CNESST machine-guarding requirements (RSST). See [[safety]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| V too narrow “to get a small radius” | Overloaded tooling or press | Recompute tonnage; accept the V’s radius or change process |
| CAD radius different from the real radius | Wrong flat | CAD radius = radius from the real V |
| Flange too short | Flange falls into the V | Check minimum flange before cutting |
| Bend parallel to the grain on heat-treated aluminum, without checking minimum radius | Cracks | Reorient the part or increase the radius |

## Checklist

- [ ] Requested radius larger than the sharp-bend radius
- [ ] V opening chosen (start at 8 × T, adjusted with the 20% rule)
- [ ] Tonnage calculated for the bend length, compared with the press **and** the tooling
- [ ] Bend deduction calculated with the real radius
- [ ] Minimum flange respected (rests on both V shoulders)
- [ ] Bend sequence checked for collisions
- [ ] Grain direction checked for tight radii (heat-treated aluminum)
- [ ] Guards, light curtains and guarded foot pedal in place; lockout to change tooling (see [[lockout-cadenassage]])
- [ ] Test bend measured (angle and flanges) before the run

## FAQ

### Air bending, bottoming or coining?
Air: one tool set for many angles, low tonnage, angle sensitive to variation. Bottoming and coining: more consistent angle, much more tonnage.

## For Michaël to review

- Available V openings, press capacities and tooling load ratings.
- The 1,200 mm bend length in the example (illustrative).
- A typical bend sequence to illustrate.

## Sources

- [The Fabricator — Six steps for selecting the right die for press brakes (S. Benson)](https://www.thefabricator.com/thefabricator/article/bending/six-steps-for-selecting-the-right-die-for-press-brakes), consulted November 28, 2026.
- [WILA — V-opening (6–8 × thickness rule, natural radius as % of the opening)](https://www.wilatooling.com/en-us/knowledge-innovation/knowledge-articles/v-opening/), consulted November 28, 2026.
- [KD Machinery — Press brakes buying guide (575 × T² ÷ V formula)](https://www.kdmachinery.com/buying-guide/fabrication-buying-guide/press-brakes/), consulted November 28, 2026.
- [CNESST — Regulation respecting occupational health and safety (RSST)](https://www.legisquebec.gouv.qc.ca/en/document/cr/S-2.1,%20r.%2013), consulted November 28, 2026.
