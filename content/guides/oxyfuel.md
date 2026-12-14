---
id: oxyfuel
hub: process
order: 25
nav: Oxycoupage | Oxyfuel cutting
kicker: Procédé · coupe thermique | Process · thermal cutting
level: debutant
schema: HowTo
tags: oxyfuel, oxy-acetylene, oxy-propane, cutting torch, preheat, tip, drag lines, slag, thick plate, flashback arrestor, victor, esab
related: plasma-cutting, safety, weld-prep, kerf
fr_slug: oxycoupage
en_slug: oxyfuel-cutting
fr_title: Coupe à la flamme (oxycoupage) : réglage, qualité et sécurité
en_title: Flame cutting (oxyfuel): setup, cut quality and safety
fr_desc: Coupe à la flamme (oxycoupage) : quand elle bat le plasma sur l’acier au carbone épais, choix de buse, flamme de préchauffage, stries, scories et sécurité des gaz.
en_desc: Flame cutting (oxyfuel): when it beats plasma on thick carbon steel, choosing the tip, setting the preheat flame, reading drag lines and slag, and gas safety.
reviewed: 2026-11-28
---
=== fr
L’oxycoupage — en atelier, la **coupe à la flamme** — ne « fond » pas l’acier : la flamme de **préchauffage** (acétylène, propane, gaz naturel ou autre gaz combustible, avec oxygène) porte l’acier à sa température d’inflammation, puis un jet d’**oxygène pur** l’oxyde et chasse l’oxyde fondu. C’est pourquoi le procédé marche très bien sur l’**acier au carbone et faiblement allié**, mais pas sur l’inox ni l’aluminium, dont les oxydes protègent le métal. Ce guide compare l’oxycoupage au plasma, décrit l’équipement et la démarche, lit une charte de buse avec un exemple chiffré et aide à diagnostiquer la coupe.

## Module 1 — Oxycoupage ou plasma ?

| Critère | Oxycoupage | Plasma |
|---|---|---|
| Matières | Acier au carbone et faiblement allié | Tout métal conducteur (acier, inox, alu…) |
| Épaisseur | Très à l’aise en forte épaisseur | Avantagé en mince et moyen |
| Vitesse en mince | Lente | Rapide |
| Investissement | Faible (chalumeau, gaz) | Plus élevé (source, consommables) |
| Plusieurs torches à la fois | Courant sur les grandes tables | Possible mais coûteux |
| Zone affectée thermiquement | Plus large | Plus étroite |

## Module 2 — Équipement

- Bouteilles ou réseau d’**oxygène** et de **gaz combustible**, détendeurs adaptés à chaque gaz.
- **Clapets antiretour et dispositifs anti-retour de flamme** (*flashback arrestors*) selon les exigences du fabricant.
- Chalumeau coupeur ou torche machine, **buses** (*tips*) choisies selon l’épaisseur et le gaz combustible.
- Allumeur à friction (jamais de briquet), lunettes ou visière à teinte adaptée, gants, vêtements ignifuges.

## Module 3 — Démarche (coupe manuelle ou machine)

1. Choisir la **buse** pour l’épaisseur dans la charte du fabricant (Victor, ESAB, Harris…) ; elle donne aussi pressions, vitesse et kerf.
2. Régler les **pressions** de la charte aux détendeurs, gaz qui circulent.
3. Allumer le combustible, ajouter l’oxygène de préchauffage jusqu’à une **flamme neutre** : cônes intérieurs nets et brillants, sans panache de combustible. ESAB précise que la flamme la plus chaude correspond au cône intérieur le plus court qui reste très brillant.
4. Ouvrir l’oxygène de coupe et retoucher le préchauffage (les cônes changent quand le jet s’ouvre).
5. Chauffer le départ (bord de tôle de préférence) jusqu’au rouge cerise, puis ouvrir le jet de coupe et avancer.
6. Garder la torche **perpendiculaire** et à **hauteur constante** ; en machine, préchauffage fort pour percer puis préchauffage réduit pour avancer.

## Module 4 — Lire une charte de buse

> [!EXAMPLE] **Plaque de 1 po (25,4 mm), acétylène, charte Victor reprise par American Torch Tip.**
> - Buse **n° 2** ; oxygène de coupe 35/40 psig ; oxygène de préchauffage 4/9 psig ; acétylène 3/6 psig ; vitesse **15 à 19 po/min** ; kerf **0,09 po** (environ 2,3 mm).
> - Une coupe droite de 8 pi (96 po) prend 96 ÷ 19 ≈ **5,1 min** à 96 ÷ 15 ≈ **6,4 min**, sans compter le préchauffage du départ.
> - En machine, la compensation de saignée vaut la moitié du kerf : environ 0,045 po (1,1 mm) de chaque côté.
> - La même charte rappelle que le débit de soutirage d’une bouteille d’acétylène ne doit jamais dépasser **1/7 de son contenu par heure** ; s’il faut plus de débit, il faut une rampe de bouteilles. ESAB reprend la même règle ; la norme CGA G-1 la juge « généralement acceptable » pour le coupage et donne des limites plus basses (1/10 par heure en usage intermittent, 1/15 en continu) quand l’entraînement d’acétone pose problème.

## Module 5 — Lire la coupe

| Observation | Cause probable | Correctif |
|---|---|---|
| Stries presque verticales, bord net | Réglage correct | — |
| Stries très inclinées vers l’arrière, coupe qui se perd | Trop vite ou pas assez d’oxygène de coupe | Ralentir, vérifier pression et buse |
| Arête supérieure arrondie, beaucoup de scories | Trop lent ou préchauffage trop fort | Accélérer, réduire le préchauffage |
| Gouges irrégulières | Buse sale ou abîmée, vitesse irrégulière | Nettoyer ou changer la buse |
| Scories adhérentes | Hauteur ou vitesse inadéquate | Ajuster selon la charte |

## Module 6 — Sécurité : non négociable

- [ ] Bouteilles attachées debout, chapeaux en place pendant le transport
- [ ] Détendeurs et boyaux en bon état, test de fuite à l’eau savonneuse
- [ ] Antiretours en place ; jamais d’huile ni de graisse sur l’équipement d’oxygène
- [ ] Zone dégagée de combustibles, extincteur à portée, permis de travail à chaud si requis
- [ ] Ventilation et protection contre les fumées (voir [[safety]])

> [!WARN] Un retour de flamme (*flashback*) se produit quand la flamme remonte dans le chalumeau. Fermez immédiatement les robinets selon la séquence du fabricant et faites inspecter l’équipement avant de le réutiliser.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Buse choisie « à l’œil » | Coupe lente ou bord dégradé | Buse et pressions de la charte pour l’épaisseur et le gaz |
| Flamme carburante ou oxydante au lieu de neutre | Préchauffage inefficace, bord abîmé | Régler les cônes nets et brillants ; retoucher après ouverture du jet |
| Soutirage d’acétylène trop rapide | Acétone entraînée, risque | Débit limité à 1/7 du contenu par heure (moins selon CGA G-1 en usage continu) ; rampe si besoin |
| Huile ou graisse sur l’équipement d’oxygène | Risque d’inflammation violente | Équipement propre, jamais lubrifié |
| Couper de l’inox au chalumeau | Pas de coupe | Plasma, laser ou jet d’eau |

## FAQ

### Acétylène ou propane ?
L’acétylène donne une flamme plus chaude et concentrée (préchauffage rapide, perçage rapide) ; le propane est souvent moins cher pour les longues coupes en épaisseur, avec des buses spécifiques. Suivez la charte de la buse pour le gaz choisi.

### Peut-on oxycouper l’inox ?
Pas avec un chalumeau standard : utilisez le plasma, le laser ou le jet d’eau. Voir [[plasma-cutting]].

## À valider en atelier (Michaël)

- Vos buses et gaz habituels pour la plaque épaisse (les valeurs de l’exemple viennent de la charte Victor, pas de vos tables).
- Les règles de permis de travail à chaud chez vos clients.

## Sources

- [ESAB — How does the oxy-fuel cutting process work?](https://esab.com/gb/eur_en/esab-university/blogs/how-does-the-oxy-fuel-cutting-process-work/), consulté le 28 novembre 2026.
- [ESAB — Oxy-fuel torch preheat and its proper adjustment](https://esab.com/us/nam_en/esab-university/blogs/oxy-fuel-torch-preheat-and-its-proper-adjustment/), consulté le 28 novembre 2026.
- [Victor (données reprises par un distributeur) — Oxy-fuel cut charts (PDF)](https://www.americantorchtip.com/wp-content/uploads/2021/03/Oxy-Fuel-Cut-Chart-Victor-1.pdf), consulté le 28 novembre 2026.
- [ESAB — The 1/7th rule for acetylene explained](https://esab.com/us/nam_en/esab-university/blogs/understanding-the-17th-rule-for-acetylene-key-insights-and-uses/), consulté le 28 novembre 2026.
- [Compressed Gas Association — CGA G-1, Acetylene (édition 2009, reproduction Public.Resource.Org)](https://law.resource.org/pub/us/cfr/ibr/003/cga.g-1.2009.pdf), consulté le 28 novembre 2026.
- [CNESST — Prévention et sécurité](https://www.cnesst.gouv.qc.ca/fr/prevention-securite), consulté le 28 novembre 2026.
=== en
Oxyfuel cutting — shops also call it **flame cutting** — doesn’t “melt” steel: the **preheat** flame (acetylene, propane, natural gas or another fuel gas, with oxygen) brings the steel to its ignition temperature, then a jet of **pure oxygen** oxidizes it and blows the molten oxide away. That’s why the process works very well on **carbon and low-alloy steel**, but not on stainless or aluminum, whose oxides protect the metal. This guide compares oxyfuel with plasma, covers equipment and workflow, reads a tip chart with a worked example and helps diagnose the cut.

## Module 1 — Oxyfuel or plasma?

| Criterion | Oxyfuel | Plasma |
|---|---|---|
| Materials | Carbon and low-alloy steel | Any conductive metal (steel, stainless, aluminum…) |
| Thickness | Very comfortable in heavy plate | Favoured in thin and medium |
| Speed on thin material | Slow | Fast |
| Investment | Low (torch, gas) | Higher (power source, consumables) |
| Several torches at once | Common on large tables | Possible but costly |
| Heat-affected zone | Wider | Narrower |

## Module 2 — Equipment

- **Oxygen** and **fuel gas** cylinders or supply, regulators matched to each gas.
- **Check valves and flashback arrestors** per the manufacturer’s requirements.
- Cutting torch or machine torch, **tips** chosen by thickness and fuel gas.
- Friction lighter (never a cigarette lighter), goggles or face shield with the right shade, gloves, flame-resistant clothing.

## Module 3 — Workflow (manual or machine)

1. Pick the **tip** for the thickness from the manufacturer’s chart (Victor, ESAB, Harris…); it also gives pressures, speed and kerf.
2. Set chart **pressures** at the regulators with gas flowing.
3. Light the fuel, add preheat oxygen to a **neutral flame**: sharp, bright inner cones with no fuel feather. ESAB notes that the hottest flame is the shortest inner cone that still looks very bright.
4. Open cutting oxygen and re-trim the preheat (cones change when the jet opens).
5. Heat the start (preferably a plate edge) to cherry red, then open the cutting jet and travel.
6. Keep the torch **square** and at **constant height**; on a machine, high preheat to pierce, then reduced preheat to travel.

## Module 4 — Reading a tip chart

> [!EXAMPLE] **1 in plate, acetylene, Victor chart reproduced by American Torch Tip.**
> - Tip **#2**; cutting oxygen 35/40 psig; preheat oxygen 4/9 psig; acetylene 3/6 psig; speed **15 to 19 in/min**; kerf **0.09 in**.
> - An 8 ft (96 in) straight cut takes 96 ÷ 19 ≈ **5.1 min** to 96 ÷ 15 ≈ **6.4 min**, not counting the start preheat.
> - On a machine, kerf compensation is half the kerf: about 0.045 in on each side.
> - The same chart warns that an acetylene cylinder’s withdrawal rate must never exceed **1/7 of its contents per hour**; if more flow is needed, use a manifold. ESAB states the same rule; CGA G-1 calls it “generally acceptable” for cutting and gives lower limits (1/10 per hour for intermittent use, 1/15 for continuous use) where acetone carry-over matters.

## Module 5 — Reading the cut

| Observation | Likely cause | Fix |
|---|---|---|
| Near-vertical drag lines, clean edge | Correct settings | — |
| Drag lines sweeping far back, cut lost | Too fast or not enough cutting oxygen | Slow down, check pressure and tip |
| Rounded top edge, heavy slag | Too slow or preheat too high | Speed up, reduce preheat |
| Irregular gouges | Dirty or damaged tip, uneven speed | Clean or replace the tip |
| Clinging slag | Wrong height or speed | Adjust per the chart |

## Module 6 — Safety: non-negotiable

- [ ] Cylinders secured upright, caps on for transport
- [ ] Regulators and hoses in good condition, soapy-water leak test
- [ ] Check valves fitted; never oil or grease on oxygen equipment
- [ ] Area clear of combustibles, extinguisher at hand, hot-work permit if required
- [ ] Ventilation and fume protection (see [[safety]])

> [!WARN] A flashback happens when the flame travels back into the torch. Close the valves immediately in the manufacturer’s sequence and have the equipment inspected before reuse.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Tip chosen “by eye” | Slow cut or poor edge | Chart tip and pressures for the thickness and gas |
| Carburizing or oxidizing flame instead of neutral | Poor preheat, damaged edge | Set sharp, bright cones; re-trim after opening the jet |
| Drawing acetylene too fast | Acetone carried over, hazard | Withdrawal limited to 1/7 of contents per hour (less under CGA G-1 for continuous use); manifold if needed |
| Oil or grease on oxygen equipment | Risk of violent ignition | Clean equipment, never lubricated |
| Cutting stainless with a torch | No cut | Plasma, laser or waterjet |

## FAQ

### Acetylene or propane?
Acetylene gives a hotter, more concentrated flame (fast preheat, fast pierce); propane is often cheaper for long cuts in heavy plate, with specific tips. Follow the tip chart for the chosen gas.

### Can you oxyfuel-cut stainless?
Not with a standard torch: use plasma, laser or waterjet. See [[plasma-cutting]].

## For Michaël to review

- Your usual tips and gases for heavy plate (the example values come from the Victor chart, not your tables).
- Hot-work permit rules at your customers.

## Sources

- [ESAB — How does the oxy-fuel cutting process work?](https://esab.com/gb/eur_en/esab-university/blogs/how-does-the-oxy-fuel-cutting-process-work/), consulted November 28, 2026.
- [ESAB — Oxy-fuel torch preheat and its proper adjustment](https://esab.com/us/nam_en/esab-university/blogs/oxy-fuel-torch-preheat-and-its-proper-adjustment/), consulted November 28, 2026.
- [Victor (data reproduced by a distributor) — Oxy-fuel cut charts (PDF)](https://www.americantorchtip.com/wp-content/uploads/2021/03/Oxy-Fuel-Cut-Chart-Victor-1.pdf), consulted November 28, 2026.
- [ESAB — The 1/7th rule for acetylene explained](https://esab.com/us/nam_en/esab-university/blogs/understanding-the-17th-rule-for-acetylene-key-insights-and-uses/), accessed November 28, 2026.
- [Compressed Gas Association — CGA G-1, Acetylene (2009 edition, Public.Resource.Org copy)](https://law.resource.org/pub/us/cfr/ibr/003/cga.g-1.2009.pdf), accessed November 28, 2026.
- [CNESST — Prevention and safety (French)](https://www.cnesst.gouv.qc.ca/fr/prevention-securite), consulted November 28, 2026.
