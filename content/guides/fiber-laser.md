---
id: fiber-laser
hub: process
order: 2
nav: Laser fibre | Fiber laser
kicker: Procédé · découpe thermique | Process · thermal cutting
level: debutant
schema: Article
tags: fiber laser, laser cutting, assist gas, nitrogen, oxygen, lightburn, safety, class 4
related: plasma-cutting, laser-troubleshooting, lightburn, safety, nesting, cut-charts
prices: yes
fr_slug: laser-fibre
en_slug: fiber-laser-cutting
fr_title: Découpe laser fibre : gaz d’assistance, épaisseurs, sécurité et choix
en_title: Fiber laser cutting: assist gas, thicknesses, safety and choosing
fr_desc: Comment coupe un laser fibre, oxygène, azote ou air comprimé, ce qui fait la qualité du bord, la sécurité laser classe 4 et la différence avec le plasma — pour décider en connaissance de cause.
en_desc: How a fiber laser cuts, oxygen versus nitrogen versus compressed air, what makes edge quality, class 4 laser safety and how it differs from plasma — to decide with your eyes open.
reviewed: 2026-11-28
---
=== fr
Un laser fibre concentre un faisceau infrarouge (autour de 1 µm de longueur d’onde) sur un point minuscule ; un **gaz d’assistance** chasse le métal fondu. Résultat : saignée fine, petits détails nets, peu de biseau et des vitesses très élevées en tôle mince. Le prix d’entrée et l’exigence de sécurité sont plus élevés qu’en plasma. Ce guide explique le choix du gaz, les facteurs de qualité du bord, une estimation de temps de coupe, la comparaison avec le plasma et la sécurité.

## Module 1 — Le gaz d’assistance change tout

| Gaz | Effet (selon Trumpf) | Pression indiquée | Usage typique |
|---|---|---|---|
| Oxygène (*flame cutting*) | Le métal chauffé brûle ; la réaction libère jusqu’à **5 fois** l’énergie du laser ; bord oxydé | Jusqu’à 6 bar | Acier doux, y compris plus de 30 mm |
| Azote ou argon (*fusion cutting*) | Gaz inerte qui souffle le métal fondu ; **bord sans oxyde** ; le laser fournit toute l’énergie | 2 à 20 bar | Inox, aluminium, acier dont le bord sera soudé ou peint sans préparation |
| Air comprimé | Compromis économique (azote + oxygène) | Selon le fabricant | Tôle mince, quand le fabricant le permet |

Conséquences pratiques : à l’azote, les vitesses élevées ne s’obtiennent qu’en tôle mince, et le perçage est plus difficile ; certaines machines percent à l’oxygène puis passent à l’azote. L’azote à haute pression consomme beaucoup de gaz, souvent un des premiers postes de coût d’exploitation. Utilisez les tableaux de paramètres de votre machine (puissance, gaz, épaisseur).

## Module 2 — Qualité du bord : les facteurs

| Facteur | Symptôme si mal réglé | Correctif |
|---|---|---|
| Position du foyer, buse | Bord rugueux, bavure | Revenir au tableau du fabricant, contrôler le centrage de buse |
| Pression et pureté du gaz | Bord jauni (azote), bavure | Vérifier pression, pureté et fuites |
| Vitesse | Trop lente : bavure et brûlures ; trop rapide : coupe non traversante | Ajuster par petits pas |
| Fenêtre de protection | Chute de qualité soudaine sur toutes les pièces | Inspecter et nettoyer ou remplacer |
| État de la tôle | Éclaboussures, perçages ratés | Tôle propre ; film plastique du côté recommandé |

## Module 3 — Estimer un temps de coupe

Temps ≈ longueur de coupe ÷ vitesse + nombre de perçages × temps de perçage.

> [!EXAMPLE] **Plaque 300 × 300 mm avec 8 trous Ø 20 mm** (vitesses et temps de perçage d’illustration ; prenez ceux de votre tableau).
> - Longueur : 4 × 300 + 8 × π × 20 ≈ **1 703 mm** ; 9 perçages.
> - Tôle mince, 10 m/min, perçage 0,5 s : 1,703 ÷ 10 × 60 ≈ 10,2 s + 4,5 s ≈ **15 s**.
> - Tôle plus épaisse, 2,5 m/min, perçage 1,5 s : 40,9 s + 13,5 s ≈ **54 s**.
> - Le perçage pèse un tiers du temps en tôle mince : réduire le nombre de perçages (coupe en chaîne, voir [[nesting]]) paye vite.

## Module 4 — Laser ou plasma ?

| Critère | Laser fibre | Plasma |
|---|---|---|
| Petits trous, détails | Excellent | Limité (conicité) |
| Biseau | Très faible | Présent, selon la qualité de la source |
| Tôle épaisse | Possible selon la puissance, coût élevé | Fort, économique |
| Coût d’achat | Élevé | Bas à moyen |
| Sécurité | Classe 4 : enceinte ou zone contrôlée | Arc UV, fumées, bruit |

Voir aussi [[plasma-cutting]].

## Module 5 — Sécurité laser

Les lasers de découpe industriels sont de **classe 4** : le faisceau direct ou réfléchi peut causer des lésions oculaires et cutanées et allumer un feu. Une machine **enclose** et verrouillée peut être classée globalement en classe 1 en fonctionnement normal. Exigences de base : enceinte ou zone contrôlée, verrouillages qui fonctionnent, lunettes spécifiques à la longueur d’onde pour l’entretien faisceau ouvert, extraction des fumées, extincteur adapté. Références : IEC 60825-1 et ANSI Z136.1. Voir [[safety]].

> [!WARN] Cuivre et laiton réfléchissent fortement : les lasers fibre les coupent mieux que les lasers CO₂, mais la réflexion arrière peut endommager la source si les paramètres et les protections ne sont pas ceux du fabricant.

Les graveurs à diode ou à fibre de faible puissance (galvo) gravent et marquent ; ils ne coupent pas de tôle d’acier. Leur logiciel courant est LightBurn (voir [[lightburn]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Couper à l’oxygène une pièce à peindre en poudre | Oxyde qui fait décoller la peinture | Azote, ou enlever l’oxyde avant peinture |
| Comparer des machines sur l’épaisseur maximale | Capacité de qualité surestimée | Comparer l’épaisseur coupée **avec la qualité voulue** |
| Ignorer la fenêtre de protection | Qualité qui chute, optique abîmée | Inspection à chaque quart |
| Couper du cuivre sans les paramètres du fabricant | Réflexion arrière, source endommagée | Paramètres et protections du fabricant |
| Oublier le temps de perçage dans un devis | Temps sous-estimé | Ajouter perçages × temps de perçage |

## Liste de vérification

- [ ] Tableau de paramètres du fabricant pour la puissance, le gaz et l’épaisseur
- [ ] Bon gaz d’assistance à la pression et à la pureté prévues
- [ ] Position du foyer et buse vérifiées
- [ ] Fenêtre de protection propre
- [ ] Tôle propre ; film plastique du côté recommandé
- [ ] Cuivre et laiton : paramètres et protections du fabricant
- [ ] Enceinte et verrouillages intacts (laser de classe 4)

## FAQ

### Combien d’épaisseur coupe un laser de X kW ?
Cela dépend de la matière, du gaz et de la qualité visée. Les fabricants publient des tableaux par puissance ; comparez la capacité **de qualité** et non la capacité maximale.

### Faut-il un DXF différent ?
Non, mais le laser permet des détails plus fins : vérifiez que les petits éléments sont voulus. Voir [[dxf-best-practices]].

## À valider en atelier (Michaël)

- Les ateliers laser du Québec qui acceptent la sous-traitance (à nommer seulement avec leur accord).
- Des vitesses et temps de perçage réels pour remplacer les valeurs d’illustration de l’exemple.

## Sources

- [Trumpf — Fusion cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/fusion-cutting/) : azote ou argon, 2 à 20 bar, bord sans oxyde. Consulté le 28 novembre 2026.
- [Trumpf — Flame cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/flame-cutting/) : oxygène jusqu’à 6 bar, jusqu’à 5 fois l’énergie du laser, plus de 30 mm. Consulté le 28 novembre 2026.
- [Air Products — Laser assist gases: what are the options?](https://www.airproducts.co.uk/applications/laser/assist-gas-options) : oxygen pour l’acier doux (réaction exothermique, bord oxydé), azote haute pression pour un bord sans oxyde. Consulté le 28 novembre 2026.
- [IEC 60825-1 — Safety of laser products](https://webstore.iec.ch/en/publication/3587), consulté le 28 novembre 2026.
- [ANSI Z136.1 — Safe Use of Lasers (Laser Institute of America)](https://www.lia.org/resources/laser-safety-information/laser-safety-standards/ansi-z136-standards/z136-1), consulté le 28 novembre 2026.

=== en
A fiber laser focuses an infrared beam (around 1 µm wavelength) onto a tiny spot; an **assist gas** blows away the molten metal. The result: a narrow kerf, crisp small details, little bevel and very high speeds in thin sheet. Entry price and safety demands are higher than for plasma. This guide covers gas choice, edge-quality factors, a cut-time estimate, the comparison with plasma, and safety.

## Module 1 — Assist gas changes everything

| Gas | Effect (per Trumpf) | Stated pressure | Typical use |
|---|---|---|---|
| Oxygen (flame cutting) | Heated metal burns; the reaction releases up to **5 times** the laser energy; oxidized edge | Up to 6 bar | Mild steel, including over 30 mm |
| Nitrogen or argon (fusion cutting) | Inert gas blows out molten metal; **oxide-free edge**; the laser supplies all the energy | 2 to 20 bar | Stainless, aluminum, steel to be welded or painted without prep |
| Compressed air | Economical compromise (nitrogen + oxygen) | Per manufacturer | Thin sheet, when the manufacturer allows it |

In practice: with nitrogen, high speeds are only reached in thin sheet, and piercing is harder; some machines pierce with oxygen then switch to nitrogen. High-pressure nitrogen uses a lot of gas, often one of the first operating-cost items. Use your machine’s parameter tables (power, gas, thickness).

## Module 2 — Edge quality: the factors

| Factor | Symptom when wrong | Fix |
|---|---|---|
| Focus position, nozzle | Rough edge, dross | Back to the manufacturer’s table, check nozzle centering |
| Gas pressure and purity | Yellowed edge (nitrogen), dross | Check pressure, purity and leaks |
| Speed | Too slow: dross and burning; too fast: cut doesn’t go through | Adjust in small steps |
| Protective window | Sudden quality drop on every part | Inspect and clean or replace |
| Sheet condition | Spatter, failed pierces | Clean sheet; plastic film on the recommended side |

## Module 3 — Estimating cut time

Time ≈ cut length ÷ speed + number of pierces × pierce time.

> [!EXAMPLE] **12 × 12 in plate with 8 holes of 3/4 in** (illustrative speeds and pierce times; use your table’s).
> - Length: 4 × 12 + 8 × π × 0.75 ≈ **66.8 in**; 9 pierces.
> - Thin sheet, 400 in/min, 0.5 s pierce: 66.8 ÷ 400 × 60 ≈ 10.0 s + 4.5 s ≈ **14.5 s**.
> - Thicker sheet, 100 in/min, 1.5 s pierce: 40.1 s + 13.5 s ≈ **54 s**.
> - Piercing is a third of the time in thin sheet: fewer pierces (chain cutting, see [[nesting]]) pays off fast.

## Module 4 — Laser or plasma?

| Criterion | Fiber laser | Plasma |
|---|---|---|
| Small holes, detail | Excellent | Limited (taper) |
| Bevel | Very small | Present, depends on source quality |
| Thick plate | Possible depending on power, high cost | Strong, economical |
| Purchase cost | High | Low to medium |
| Safety | Class 4: enclosure or controlled area | UV arc, fumes, noise |

See also [[plasma-cutting]].

## Module 5 — Laser safety

Industrial cutting lasers are **class 4**: the direct or reflected beam can injure eyes and skin and start fires. An **enclosed**, interlocked machine can be classified class 1 overall in normal operation. Basics: enclosure or controlled area, working interlocks, wavelength-specific eyewear for open-beam service, fume extraction, a suitable extinguisher. References: IEC 60825-1 and ANSI Z136.1. See [[safety]].

> [!WARN] Copper and brass are highly reflective: fiber lasers cut them better than CO₂ lasers, but back-reflection can damage the source if parameters and protections aren’t the manufacturer’s.

Low-power diode or fiber (galvo) engravers engrave and mark; they don’t cut steel sheet. Their common software is LightBurn (see [[lightburn]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Cutting a powder-coat part with oxygen | Oxide makes the coating flake | Nitrogen, or remove oxide before coating |
| Comparing machines on maximum thickness | Quality capacity overstated | Compare thickness cut **at the quality you need** |
| Ignoring the protective window | Quality drops, optics damaged | Inspect every shift |
| Cutting copper without manufacturer parameters | Back-reflection, damaged source | Manufacturer parameters and protections |
| Forgetting pierce time in a quote | Time underestimated | Add pierces × pierce time |

## Checklist

- [ ] Manufacturer’s parameter table for power, gas and thickness
- [ ] Right assist gas at the planned pressure and purity
- [ ] Focus position and nozzle checked
- [ ] Clean protective window
- [ ] Clean sheet; plastic film on the recommended side
- [ ] Copper and brass: manufacturer parameters and protections
- [ ] Enclosure and interlocks intact (class 4 laser)

## FAQ

### How thick does an X kW laser cut?
It depends on material, gas and target quality. Manufacturers publish tables by power; compare **quality** capacity, not maximum capacity.

### Do I need a different DXF?
No, but laser allows finer detail: make sure small features are intended. See [[dxf-best-practices]].

## For Michaël to review

- Quebec laser shops that accept subcontract work (to be named only with their agreement).
- Real speeds and pierce times to replace the illustrative values in the example.

## Sources

- [Trumpf — Fusion cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/fusion-cutting/): nitrogen or argon, 2 to 20 bar, oxide-free edge. Consulted November 28, 2026.
- [Trumpf — Flame cutting](https://www.trumpf.com/en_INT/solutions/applications/laser-cutting/flame-cutting/): oxygen up to 6 bar, up to 5 times the laser energy, over 30 mm. Consulted November 28, 2026.
- [Air Products — Laser assist gases: what are the options?](https://www.airproducts.co.uk/applications/laser/assist-gas-options): oxygen for mild steel (exothermic reaction, oxidized edge), high-pressure nitrogen for an oxide-free edge. Consulted November 28, 2026.
- [IEC 60825-1 — Safety of laser products](https://webstore.iec.ch/en/publication/3587), consulted November 28, 2026.
- [ANSI Z136.1 — Safe Use of Lasers (Laser Institute of America)](https://www.lia.org/resources/laser-safety-information/laser-safety-standards/ansi-z136-standards/z136-1), consulted November 28, 2026.
