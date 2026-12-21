---
id: heat-treatment
hub: materials
order: 3
nav: Traitements thermiques et dureté | Heat treatment and hardness
kicker: Matériaux · traitements | Materials · treatments
level: intermediaire
schema: Article
tags: traitement thermique, trempe, revenu, recuit, normalisation, cémentation, nitruration, dureté, Rockwell, HRC, Brinell, heat treatment, hardness
related: alloy-4140-4340, ph-17-4, steel-1018-hr-cr, materials-grades
reviewed: 2026-11-28
published: 2026-11-28
fr_slug: traitement-thermique-durete
en_slug: heat-treatment-hardness
fr_title: Traitements thermiques et dureté : ce que le machiniste doit savoir avant et après le four
en_title: Heat treatment and hardness: what a machinist needs to know before and after the furnace
fr_desc: Recuit, normalisation, trempe et revenu, détente, cémentation, nitruration et trempe par induction ; échelles Rockwell, Brinell et Vickers ; quand usiner avant ou après, et comment prévoir la déformation.
en_desc: Annealing, normalising, quench and temper, stress relief, carburising, nitriding and induction hardening; Rockwell, Brinell and Vickers scales; when to machine before or after, and how to plan for distortion.
---
=== fr
Le machiniste ne fait pas le traitement thermique : c’est le travail du traiteur thermique. Mais c’est **lui** qui doit laisser la bonne surépaisseur, choisir quoi usiner avant et quoi finir après, et lire la dureté sur le certificat. Une pièce bien usinée qui revient tordue du four, c’est souvent une question qu’on n’a pas posée au départ.

## Les traitements, en clair

| Traitement | Ce qu’il fait | Pourquoi on le demande |
|---|---|---|
| Recuit | Chauffage puis refroidissement lent : adoucit l’acier | Faciliter l’usinage ou le formage |
| Normalisation | Chauffage puis refroidissement à l’air : affine le grain | Uniformiser la structure d’un acier laminé ou forgé |
| Détente (relaxation des contraintes) | Chauffage sous la température de transformation | Réduire les contraintes d’usinage ou de soudage avant la finition |
| Trempe | Chauffage puis refroidissement rapide (huile, eau, polymère, gaz) | Durcir |
| Revenu | Réchauffage après trempe | Réduire la fragilité ; régler le compromis dureté/ténacité |
| Cémentation (carburation) | Enrichir la surface en carbone, puis tremper | Surface dure, cœur tenace (engrenages, axes) |
| Nitruration | Diffusion d’azote à température plus basse | Surface dure avec peu de déformation |
| Trempe par induction | Chauffage local rapide puis trempe | Durcir une zone précise (portée, dents) |

> [!KEY] Trempe **et** revenu vont ensemble : une pièce trempée sans revenu est dure mais fragile. Sur un bon de commande, on écrit la dureté finale visée (par exemple une plage HRC), pas seulement « trempé ».

## Lire une dureté

| Échelle | Pénétrateur | Où on la voit |
|---|---|---|
| Rockwell C (HRC) | Cône diamant | Aciers trempés, outillage |
| Rockwell B (HRB) | Bille | Aciers doux, laiton, aluminium |
| Brinell (HB / HBW) | Bille, grande empreinte | Barres et plaques livrées, pièces moulées, aciers recuits ou prétraités |
| Vickers (HV) | Pyramide diamant | Couches minces, laboratoire, cémentation |

Les conversions entre échelles sont **approximatives** et dépendent de la matière : utilisez une table de conversion reconnue pour l’acier, et notez toujours l’échelle d’origine.

> [!EXAMPLE] L’acier 4140 « prétraité » (pre-hard) est couramment vendu autour de **28 à 32 HRC** selon les fiches de fournisseurs, soit environ 271 à 301 HB d’après les tables de conversion ASTM E140 (certaines fiches affichent une plage plus large, 269–321 HB). Il s’usine encore bien avec du carbure, sans traitement après usinage. À l’état recuit, il est nettement plus doux. Voir [[alloy-4140-4340]].

## Usiner avant ou après ?

| Situation | Méthode courante |
|---|---|
| Dureté finale modérée (ordre de 28 à 35 HRC) | Acheter prétraité et usiner fini |
| Pièce trempée dure, tolérances serrées | Ébaucher à l’état recuit, laisser une surépaisseur, traiter, puis finir en rectification ou en usinage dur |
| Pièce soudée ou fortement ébauchée | Ébaucher, détente, puis finir |
| Inox à durcissement structural (17-4 PH) | Usiner en condition A ou dans une condition revenue, puis vieillir selon la fiche ; voir [[ph-17-4]] |
| Surface seulement à durcir | Cémentation, nitruration ou induction ; masquer les zones à garder douces (filets, trous à reprendre) |

> [!TIP] Avant d’ébaucher une pièce qui part au four, demandez au traiteur thermique la surépaisseur qu’il recommande pour cette matière et cette taille, et écrivez-la sur le dessin de procédé. Ça dépend du traitement, de la géométrie et de la finition prévue : il n’y a pas un chiffre universel.

## Prévoir la déformation

- **Symétrie** : enlevez la matière de façon équilibrée des deux côtés ; une pièce ébauchée d’un seul côté bouge au four.
- **Sections** : évitez les changements brusques d’épaisseur et les coins vifs, qui concentrent les contraintes et peuvent fissurer à la trempe.
- **Trous et filets** : les filets durcis sont fragiles et difficiles à reprendre. Taraudez avant si le traitement le permet, ou faites masquer.
- **Contrôle** : mesurez les cotes critiques avant et après traitement. La différence vous apprend la surépaisseur à laisser la prochaine fois.

> [!WARN] Usiner ou rectifier une pièce trempée génère de la chaleur : une brûlure de rectification peut adoucir ou fissurer la surface. Respectez les paramètres du fabricant de la meule ou de l’outil CBN.

La plaque anti-abrasion (Hardox, AR400) est déjà livrée trempée à cœur. La chauffer comme un 4140 à traiter, c’est la revenir : les maximums sont ceux du fabricant. Voir [[wear-plate]].

## Ce qu’il faut sur le bon de commande au traiteur

- [ ] Matière exacte et état de livraison (certificat d’usine joint si possible).
- [ ] Traitement demandé et dureté visée, avec l’échelle (HRC, HB…) et l’endroit de la mesure.
- [ ] Profondeur de couche visée pour une cémentation ou une nitruration.
- [ ] Zones à masquer (filets, trous, surfaces à souder).
- [ ] Exigences de certificat ou de rapport de dureté.
- [ ] Contraintes de déformation (planéité, rectitude) s’il y en a.

## Erreurs fréquentes

- Commander « trempé » sans dureté visée ni revenu.
- Finir toutes les cotes avant le four sans surépaisseur.
- Comparer une dureté Brinell et une dureté Rockwell sans conversion.
- Oublier de masquer des filets avant la cémentation.
- Ébaucher une seule face d’une plaque épaisse avant la détente.

## FAQ

### Puis-je vérifier la dureté à l’atelier ?
Avec un duromètre adapté et étalonné, oui. Une lime de test donne une indication grossière, pas une valeur à reporter sur un rapport.

### Pourquoi mon 1018 ne durcit-il pas à la trempe ?
Un acier à bas carbone comme le 1018 ne prend pas beaucoup de dureté à cœur à la trempe simple ; on le cémente pour durcir la surface. Voir [[steel-1018-hr-cr]].

## À valider en atelier (Michaël)

- Les traiteurs thermiques utilisés par l’atelier au Québec et leurs délais habituels.
- Les surépaisseurs que l’atelier laisse avant trempe pour les pièces typiques.

## Sources

- [Gateway Metals — 4140 PH data sheet (PDF)](https://gatewaymetals.com/wp-content/uploads/2023/04/Gateway-4140-PH-Data-Sheet.pdf) (dureté de livraison 28–32 HRC), consulté le 28 novembre 2026.
- [ASTM E18 — Standard Test Methods for Rockwell Hardness of Metallic Materials](https://www.astm.org/e0018-22.html).
- [ASTM E10 — Standard Test Method for Brinell Hardness of Metallic Materials](https://www.astm.org/e0010-18.html).
=== en
The machinist doesn’t do the heat treatment: that’s the heat treater’s job. But the machinist **is** the one who has to leave the right stock, decide what to machine before and what to finish after, and read the hardness on the cert. A well-machined part that comes back from the furnace bent is often a question nobody asked at the start.

## The treatments, plainly

| Treatment | What it does | Why you ask for it |
|---|---|---|
| Annealing | Heat then cool slowly: softens the steel | Easier machining or forming |
| Normalising | Heat then air cool: refines the grain | Even out the structure of rolled or forged steel |
| Stress relief | Heat below the transformation temperature | Reduce machining or welding stresses before finishing |
| Hardening (quench) | Heat then cool fast (oil, water, polymer, gas) | Harden |
| Tempering | Reheat after quenching | Reduce brittleness; set the hardness/toughness trade-off |
| Carburising (case hardening) | Enrich the surface with carbon, then quench | Hard surface, tough core (gears, shafts) |
| Nitriding | Nitrogen diffusion at a lower temperature | Hard surface with little distortion |
| Induction hardening | Fast local heating then quench | Harden a specific zone (journal, teeth) |

> [!KEY] Quench **and** temper go together: a part quenched without tempering is hard but brittle. On a purchase order, write the final target hardness (a HRC range, for example), not just “hardened”.

## Reading hardness

| Scale | Indenter | Where you see it |
|---|---|---|
| Rockwell C (HRC) | Diamond cone | Hardened steels, tooling |
| Rockwell B (HRB) | Ball | Mild steel, brass, aluminum |
| Brinell (HB / HBW) | Ball, large indent | Bar and plate as delivered, castings, annealed or pre-hard steels |
| Vickers (HV) | Diamond pyramid | Thin layers, lab work, case depth |

Conversions between scales are **approximate** and material-dependent: use a recognised conversion table for steel, and always note the original scale.

> [!EXAMPLE] “Pre-hard” 4140 is commonly sold around **28 to 32 HRC** per supplier data sheets, about 271 to 301 HB by the ASTM E140 conversion tables (some data sheets print a wider 269–321 HB range). It still machines well with carbide, with no treatment after machining. Annealed, it’s noticeably softer. See [[alloy-4140-4340]].

## Machine before or after?

| Situation | Common approach |
|---|---|
| Moderate final hardness (around 28 to 35 HRC) | Buy pre-hard and machine to finish |
| Hard quenched part, tight tolerances | Rough annealed, leave stock, treat, then finish by grinding or hard machining |
| Welded or heavily roughed part | Rough, stress relieve, then finish |
| Precipitation-hardening stainless (17-4 PH) | Machine in condition A or an aged condition, then age per the data sheet; see [[ph-17-4]] |
| Surface-only hardening | Carburise, nitride or induction; mask areas that must stay soft (threads, holes to rework) |

> [!TIP] Before roughing a part that’s going to the furnace, ask the heat treater what stock they recommend for that material and size, and write it on the process drawing. It depends on the treatment, the geometry and the planned finish: there’s no universal number.

## Planning for distortion

- **Symmetry**: remove material evenly from both sides; a part roughed on one side only moves in the furnace.
- **Sections**: avoid sudden thickness changes and sharp corners, which concentrate stress and can crack during quench.
- **Holes and threads**: hardened threads are brittle and hard to rework. Tap before if the treatment allows, or have them masked.
- **Check**: measure critical dimensions before and after treatment. The difference tells you the stock to leave next time.

> [!WARN] Machining or grinding a hardened part generates heat: grinding burn can soften or crack the surface. Follow the wheel or CBN tool maker’s parameters.

Wear plate (Hardox, AR400) is already delivered through-hardened. Heating it the way you would send 4140 for treatment tempers it: the ceilings are the maker’s. See [[wear-plate]].

## What goes on the heat-treat purchase order

- [ ] Exact material and delivery condition (mill cert attached if possible).
- [ ] Treatment requested and target hardness, with the scale (HRC, HB…) and where to measure.
- [ ] Target case depth for carburising or nitriding.
- [ ] Areas to mask (threads, holes, surfaces to weld).
- [ ] Certificate or hardness report requirements.
- [ ] Distortion limits (flatness, straightness) if any.

## Common mistakes

- Ordering “hardened” with no target hardness or temper.
- Finishing every dimension before the furnace with no stock.
- Comparing a Brinell and a Rockwell reading without conversion.
- Forgetting to mask threads before carburising.
- Roughing only one face of a thick plate before stress relief.

## FAQ

### Can I check hardness in the shop?
With a suitable, calibrated hardness tester, yes. A file test gives a rough indication, not a value for a report.

### Why won’t my 1018 harden when quenched?
A low-carbon steel like 1018 doesn’t gain much through-hardness from a plain quench; it’s case-hardened to get a hard surface. See [[steel-1018-hr-cr]].

## For Michaël to review

- The Quebec heat treaters the shop uses and their usual lead times.
- The stock the shop leaves before hardening on typical parts.

## Sources

- [Gateway Metals — 4140 PH data sheet (PDF)](https://gatewaymetals.com/wp-content/uploads/2023/04/Gateway-4140-PH-Data-Sheet.pdf) (delivered hardness 28–32 HRC), consulted November 28, 2026.
- [ASTM E18 — Standard Test Methods for Rockwell Hardness of Metallic Materials](https://www.astm.org/e0018-22.html).
- [ASTM E10 — Standard Test Method for Brinell Hardness of Metallic Materials](https://www.astm.org/e0010-18.html).
