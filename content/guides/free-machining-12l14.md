---
id: free-machining-12l14
hub: materials
order: 14
nav: 12L14 et 1215 (décolletage) | 12L14 and 1215 (free-machining)
kicker: Matériaux · aciers de décolletage | Materials · free-machining steels
level: intermediaire
schema: Article
prices: yes
tags: 12l14, 1215, 1117, 1144, free machining, leaded steel, resulfurized, screw machine, swiss, machinability, weldability, lead, chip control
related: steel-1018-hr-cr, swiss-turn-mill, feeds-speeds, cnc-lathe
fr_slug: acier-decolletage-12l14-1215
en_slug: free-machining-steel-12l14-1215
fr_title: Aciers de décolletage 12L14 et 1215 : usinabilité, limites et quand les éviter
en_title: Free-machining steels 12L14 and 1215: machinability, limits and when to avoid them
fr_desc: Pourquoi le 12L14 (au plomb) et le 1215 (resulfuré) s’usinent beaucoup plus vite que le 1018, et pourquoi il ne faut pas les souder ni les utiliser n’importe où. Comparatif et choix.
en_desc: Why 12L14 (leaded) and 1215 (resulfurized) machine much faster than 1018, and why you shouldn’t weld them or use them everywhere. Comparison and selection.
reviewed: 2026-11-28
---
=== fr
Les aciers de **décolletage** sont conçus pour l’usinage en série (tours automatiques, décolleteuses de type suisse) : leurs additions (soufre, phosphore et **plomb** pour le 12L14) fragmentent le copeau, réduisent les efforts et améliorent le fini. En échange, ils perdent en soudabilité, en ductilité et en résistance aux chocs. Ce guide explique ce que font ces additions, compare le 12L14 au 1215, au 1018 et au 1144, chiffre le gain de cadence et liste les cas où il ne faut pas les utiliser.

## Module 1 — Ce que font les additions

| Élément (12L14, % en masse) | Teneur | Effet |
|---|---|---|
| Carbone | 0,15 max | Acier doux, pas de trempe à cœur |
| Manganèse | 0,85–1,15 | Forme des sulfures avec le soufre |
| Soufre | 0,26–0,35 | Inclusions de sulfure de manganèse qui cassent le copeau |
| Phosphore | 0,04–0,09 | Copeau plus cassant, meilleur fini |
| **Plomb** | 0,15–0,35 | Fines particules qui lubrifient l’arête et réduisent les efforts |

Équivalents proches : UNS G12144, 11SMnPb30 (1.0718) en Europe, SUM24L au Japon. Le **1215** a la même base soufre-phosphore, **sans plomb**.

## Module 2 — Comparatif

| Critère | 12L14 | 1215 | 1018 | 1144 |
|---|---|---|---|---|
| Plomb | Oui | Non | Non | Non |
| Usinabilité (base B1112 = 100) | ~160–170 % | ~135 % | ~78 % | ~76 % (83 % en « stress-proof ») |
| Contrôle du copeau | Excellent | Très bon | Copeaux longs | Bon |
| Soudabilité | **À éviter** | Médiocre | Bonne | Médiocre |
| Limite élastique typique (étiré à froid) | ~415 MPa | ~415 MPa | ~370 MPa | 690 MPa **minimum** (« stress-proof », ASTM A311 classe B) |
| Cémentation | Limitée, moins prévisible | Limitée | Bonne | Trempe par induction possible |
| Usages | Raccords, douilles, axes non critiques | Idem sans plomb | Pièces soudées ou cémentées | Arbres plus résistants |

> [!NOTE] **Deux bases d’usinabilité.** Les tableaux de distributeurs utilisent souvent B1112 = 100 ; celui du Metals Service Center Institute (MSCI) utilise 1212 = 100 (1018 à 70, 1213/1215 à 136, 12L15 à 170). Les ordres de grandeur concordent, mais ne mélangez pas les chiffres de deux tableaux.

## Module 3 — Le gain de cadence en chiffres

L’indice d’usinabilité est, en gros, une **vitesse de coupe relative** à durée de vie d’outil égale.

> [!EXAMPLE] **Douille Ø 20 mm, tournage sur 30 mm de long, avance 0,15 mm/tr** (valeurs illustratives ; prenez les vitesses de la fiche de l’outil).
> - 1018 à 120 m/min : n = 1 000 × 120 ÷ (π × 20) ≈ **1 910 tr/min** ; temps = 30 ÷ (0,15 × 1 910) ≈ **6,3 s**.
> - 12L14, vitesse multipliée par 165 ÷ 78 ≈ 2,1 (même base B1112) : ≈ 254 m/min, ≈ **4 040 tr/min** ; temps ≈ **3,0 s**.
> - Sur 10 000 pièces, la passe passe de 17,5 h à 8,3 h, si la machine tient ce régime. Sur une petite machine plafonnée à 3 000 tr/min, le gain réel est plus faible.

## Module 4 — Quand les choisir, quand les éviter

**Les choisir :**

- Grandes séries de pièces tournées où le temps de cycle domine le prix.
- Pièces non soudées, peu chargées, sans chocs ni fatigue sévère.
- **1215** quand une exigence (client, réglementation, marché) interdit le plomb.

**Les éviter :**

- Toute pièce **soudée**, brasée ou coupée au chalumeau : fumées de plomb, soudure poreuse et fissurée.
- Pièces de sécurité, chocs, fatigue (goupilles d’attelage, fixations structurales, pièces de levage) : préférez un acier allié traité (voir [[alloy-4140-4340]]) ou le 1144 selon la spécification.
- Pièces pliées, serties, évasées : les sulfures allongés fendent.
- Pièces qui travaillent à chaud : le plomb fragilise l’acier près de son point de fusion.
- Contact alimentaire ou eau potable : vérifier les exigences applicables.

> [!WARN] Usiner, meuler ou chauffer du 12L14 libère du plomb dans les copeaux, les poussières et les fumées : hygiène, ventilation, gestion des copeaux et de l’arrosage selon les règles de santé et sécurité (voir [[safety]]).

> [!NOTE] Le 12L14 rouille facilement : il est presque toujours zingué, nickelé ou bruni et huilé.

## Module 5 — Usinage en pratique

- Vitesses et avances plus élevées qu’en 1018, selon les fiches des fabricants d’outils (voir [[feeds-speeds]]).
- Très bon fini de surface en tournage ; matière de référence en décolletage de type suisse (voir [[swiss-turn-mill]]).
- Le plomb n’empêche pas l’usure d’outil : surveillez la durée de vie (voir [[tool-life]]).
- Copeaux et boues contiennent du plomb : bac séparé, élimination selon les règles locales.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Souder un support en 12L14 | Soudure poreuse et fissurée, fumées de plomb | 1018 ou acier soudable |
| Remplacer du 1018 par du 12L14 sans avis du concepteur | Ductilité et résistance aux chocs réduites | Validation par le concepteur |
| Plier ou sertir une pièce en 12L14 | Fissures | 1018 |
| Mélanger les barres au stock | Pièce soudée par erreur en 12L14 | Identifier les bouts de barre |
| Comparer des indices de deux tableaux | Mauvais choix | Une seule base |

## Liste de vérification

- [ ] La pièce ne sera ni soudée, ni brasée, ni pliée
- [ ] Aucune exigence « sans plomb » (sinon 1215)
- [ ] Sollicitations compatibles (pas de chocs ni fatigue critiques)
- [ ] Revêtement anticorrosion prévu
- [ ] Certificat matière si traçabilité exigée
- [ ] Comparer les prix publiés dans le [[prix]]

## FAQ

### Comment reconnaître du 12L14 dans le stock ?
Pas à l’œil : identifiez les barres (code couleur en bout, étiquette, certificat). Un essai de soudure n’est pas une méthode.

### Le 1215 est-il aussi rapide que le 12L14 ?
Un peu moins selon les tableaux publiés (environ 135 % contre 160–170 % sur la base B1112), mais il évite le plomb.

### Le 12L14 est-il aussi résistant que le 1018 ?
La résistance typique à l’état étiré à froid est voisine, mais le 12L14 est nettement moins ductile et plus sensible aux entailles.

## À valider en atelier (Michaël)

- Vos règles de stockage et d’identification des barres de décolletage.
- Gestion des copeaux de 12L14 chez nous.

## Sources

- [Metals Service Center Institute — Machinability ratings](https://www.msci.org/topic/machinability-ratings/) : base 1212 = 100, barres étirées à froid. Consulté le 28 novembre 2026.
- [Charter Steel — Technical reference guide (PDF)](https://www.chartersteel.com/documents/technical-pocket-book-guide-digital.pdf).
- [MatGrade — AISI 12L14 : composition, usinabilité, 12L14 vs 1215, 1018 et 1144](https://www.matgrade.com/materials/aisi-12l14/), consulté le 28 novembre 2026.
- [Engineering ToolBox — Machinability of metals (AISI, B1112 = 100)](https://www.engineeringtoolbox.com/machinability-metals-d_1450.html), consulté le 28 novembre 2026.
- [Niagara LaSalle — StressProof (1144, ASTM A311 classe B), fiche PDF](https://www.niagaralasalle.com/wp-content/uploads/2024/08/stressproof.pdf), consulté le 28 novembre 2026.

=== en
**Free-machining** steels are designed for production machining (automatic lathes, Swiss-type screw machines): their additions (sulfur, phosphorus and **lead** for 12L14) break up the chip, reduce cutting forces and improve finish. In exchange they lose weldability, ductility and impact resistance. This guide explains what the additions do, compares 12L14 with 1215, 1018 and 1144, puts numbers on the cycle-time gain and lists when not to use them.

## Module 1 — What the additions do

| Element (12L14, wt %) | Content | Effect |
|---|---|---|
| Carbon | 0.15 max | Mild steel, no through-hardening |
| Manganese | 0.85–1.15 | Forms sulfides with the sulfur |
| Sulfur | 0.26–0.35 | Manganese sulfide inclusions that break chips |
| Phosphorus | 0.04–0.09 | More brittle chip, better finish |
| **Lead** | 0.15–0.35 | Fine particles that lubricate the edge and cut forces |

Close equivalents: UNS G12144, 11SMnPb30 (1.0718) in Europe, SUM24L in Japan. **1215** has the same sulfur-phosphorus base, **without lead**.

## Module 2 — Comparison

| Criterion | 12L14 | 1215 | 1018 | 1144 |
|---|---|---|---|---|
| Lead | Yes | No | No | No |
| Machinability (B1112 = 100 basis) | ~160–170% | ~135% | ~78% | ~76% (83% stress-proof) |
| Chip control | Excellent | Very good | Long chips | Good |
| Weldability | **Avoid** | Poor | Good | Poor |
| Typical yield (cold drawn) | ~60 ksi (415 MPa) | ~60 ksi | ~54 ksi | 100 ksi (690 MPa) **minimum** (stress-proof, ASTM A311 Class B) |
| Case hardening | Limited, less predictable | Limited | Good | Induction possible |
| Uses | Fittings, bushings, non-critical pins | Same, lead-free | Welded or carburized parts | Stronger shafts |

> [!NOTE] **Two machinability bases.** Distributor tables often use B1112 = 100; the Metals Service Center Institute (MSCI) table uses 1212 = 100 (1018 at 70, 1213/1215 at 136, 12L15 at 170). Orders of magnitude agree, but don’t mix figures from two tables.

## Module 3 — The cycle-time gain by the numbers

The machinability index is roughly a **relative cutting speed** for equal tool life.

> [!EXAMPLE] **20 mm dia bushing, 30 mm turning length, 0.15 mm/rev feed** (illustrative values; use the speeds from your tool’s data sheet).
> - 1018 at 120 m/min: n = 1,000 × 120 ÷ (π × 20) ≈ **1,910 RPM**; time = 30 ÷ (0.15 × 1,910) ≈ **6.3 s**.
> - 12L14, speed times 165 ÷ 78 ≈ 2.1 (same B1112 basis): ≈ 254 m/min, ≈ **4,040 RPM**; time ≈ **3.0 s**.
> - Over 10,000 parts, that pass drops from 17.5 h to 8.3 h, if the machine can hold that RPM. On a small machine capped at 3,000 RPM, the real gain is smaller.

## Module 4 — When to choose them, when to avoid them

**Choose them for:**

- Large runs of turned parts where cycle time drives price.
- Non-welded, lightly loaded parts with no impact or severe fatigue.
- **1215** when a requirement (customer, regulation, market) rules out lead.

**Avoid them for:**

- Any part that is **welded**, brazed or torch-cut: lead fumes, porous and cracked welds.
- Safety, impact or fatigue parts (hitch pins, structural fasteners, lifting hardware): prefer a heat-treated alloy steel (see [[alloy-4140-4340]]) or 1144 per the specification.
- Bent, crimped or flared parts: sulfide stringers split.
- Parts that run hot: lead embrittles steel near its melting point.
- Food or drinking-water contact: check the applicable requirements.

> [!WARN] Machining, grinding or heating 12L14 releases lead into chips, dust and fumes: hygiene, ventilation, chip and coolant handling per health and safety rules (see [[safety]]).

> [!NOTE] 12L14 rusts easily: it is almost always zinc- or nickel-plated, or black-oxided and oiled.

## Module 5 — Machining in practice

- Higher speeds and feeds than 1018, per tool makers’ data sheets (see [[feeds-speeds]]).
- Very good turned finish; the benchmark material for Swiss-type work (see [[swiss-turn-mill]]).
- Lead doesn’t stop tool wear: track tool life (see [[tool-life]]).
- Chips and sludge contain lead: separate bin, disposal per local rules.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Welding a 12L14 bracket | Porous, cracked weld, lead fumes | 1018 or a weldable steel |
| Swapping 1018 for 12L14 without the designer | Less ductility and impact resistance | Designer sign-off |
| Bending or crimping a 12L14 part | Cracks | 1018 |
| Mixing bars in stock | Part welded in 12L14 by mistake | Mark bar ends |
| Comparing indices from two tables | Wrong choice | One basis only |

## Checklist

- [ ] Part won’t be welded, brazed or bent
- [ ] No “lead-free” requirement (otherwise 1215)
- [ ] Loads compatible (no critical impact or fatigue)
- [ ] Corrosion coating planned
- [ ] Material cert if traceability is required
- [ ] Compare published prices in the [[prix]]

## FAQ

### How do I recognise 12L14 in stock?
Not by eye: identify bars (end colour code, tag, cert). A weld test is not a method.

### Is 1215 as fast as 12L14?
A little slower per published tables (about 135% versus 160–170% on the B1112 basis), but it avoids lead.

### Is 12L14 as strong as 1018?
Typical cold-drawn strength is similar, but 12L14 is noticeably less ductile and more notch-sensitive.

## For Michaël to review

- Your storage and identification rules for free-machining bar.
- How we handle 12L14 chips.

## Sources

- [Metals Service Center Institute — Machinability ratings](https://www.msci.org/topic/machinability-ratings/): 1212 = 100 basis, cold-drawn bars. Consulted November 28, 2026.
- [Charter Steel — Technical reference guide (PDF)](https://www.chartersteel.com/documents/technical-pocket-book-guide-digital.pdf).
- [MatGrade — AISI 12L14: chemistry, machinability, 12L14 vs 1215, 1018 and 1144](https://www.matgrade.com/materials/aisi-12l14/), consulted November 28, 2026.
- [Engineering ToolBox — Machinability of metals (AISI, B1112 = 100)](https://www.engineeringtoolbox.com/machinability-metals-d_1450.html), consulted November 28, 2026.
- [Niagara LaSalle — StressProof (1144, ASTM A311 Class B), PDF data sheet](https://www.niagaralasalle.com/wp-content/uploads/2024/08/stressproof.pdf), consulted November 28, 2026.
