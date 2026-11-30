---
id: safety
hub: shop
order: 1
nav: Sécurité et CNESST | Safety and CNESST
kicker: Atelier · sécurité | Shop · safety
level: debutant
schema: Article
tags: safety, ppe, fumes, ventilation, cnesst, rsst, plasma, laser, noise, uv, hexavalent chromium, combustible dust
related: lockout-cadenassage, plasma-cutting, fiber-laser, press-brake, buying-cnc-canada, consumables
fr_slug: securite-cnc-cnesst
en_slug: cnc-shop-safety
fr_title: Sécurité en atelier CNC : EPI, fumées, bruit, rayonnement et repères CNESST
en_title: CNC shop safety: PPE, fumes, noise, radiation and CNESST pointers
fr_desc: Les risques propres à la découpe plasma et laser, au routage et au pliage, l’équipement de protection adapté, la captation des fumées à la source et les références CNESST et RSST au Québec.
en_desc: The hazards specific to plasma and laser cutting, routing and bending, the right protective equipment, capturing fumes at the source, and CNESST and RSST references in Quebec.
reviewed: 2026-11-28
---
=== fr
Ce guide n’est pas un programme de prévention : c’est un aide-mémoire pour repérer les risques des procédés CNC courants et savoir où chercher les exigences officielles. Au Québec, la référence est la **CNESST** et le **Règlement sur la santé et la sécurité du travail (RSST)**. Les manuels de sécurité des fabricants (sources plasma, lasers, presses) complètent ces obligations. On y trouve les risques par procédé, la captation des fumées, le choix de la teinte au plasma et le calcul de la durée d’exposition au bruit.

## Module 1 — Les risques par procédé

| Procédé | Risques principaux |
|---|---|
| Plasma | Fumées métalliques, rayonnement UV de l’arc, bruit, chocs électriques, brûlures, incendie ; hydrogène possible avec l’aluminium sur table à eau |
| Laser | Source classe 4 (yeux, peau) : la machine fermée est souvent un produit classe 1, mais le risque revient porte ouverte ou en entretien ; fumées, incendie |
| Routeur | Poussières fines (bois, MDF), projection de pièces, bruit, incendie de poussières |
| Fraiseuse / tour | Happement (vêtements, cheveux, gants), projections de copeaux, fluides de coupe |
| Presse plieuse | Écrasement au point de pincement, chute de pièces |
| Jet d’eau | Jet haute pression, bruit, boues |

## Module 2 — Fumées : capter à la source

La CNESST rappelle que la ventilation locale par extraction doit capter les fumées **au plus près du point d’émission**, que le travailleur ne doit pas se trouver entre la source et l’aspiration, et que l’air extrait doit être rejeté loin des prises d’air neuf. Elle précise aussi qu’un poste fixe de soudage doit être muni d’une ventilation par aspiration à la source ; l’INRS donne la même règle pour le coupage.

> [!WARN] Découper ou souder de l’**inox** produit des fumées contenant du chrome, notamment du chrome hexavalent, dont l’exposition est réglementée. Les tôles **galvanisées** dégagent des fumées de zinc. Les revêtements (peinture, huile) ajoutent leurs propres contaminants : les nettoyer avant de couper quand c’est possible.

## Module 3 — Teinte de protection au plasma

La fiche n° 31 de l’American Welding Society et la norme ANSI Z49.1 (tableau repris par Miller) donnent la même teinte minimale et la même teinte suggérée selon le courant de coupe plasma :

| Courant (A) | Teinte minimale | Teinte suggérée |
|---|---|---|
| Moins de 20 | 4 | 4 |
| 20 à 40 | 5 | 5 |
| 40 à 60 | 6 | 6 |
| 60 à 80 | 8 | 8 |
| 80 à 300 | 8 | 9 |
| 300 à 400 | 9 | 12 |
| 400 à 800 | 10 | 14 |

> [!EXAMPLE] **Choisir sa teinte.**
> - Plasma manuel à 45 A : teinte **6**.
> - Table à 65 A : teinte **8**.
> - Procédé à 105 A : teinte 8 au minimum, **9** suggérée.
> Règle de l’AWS : commencer par une teinte trop foncée pour voir la zone, puis éclaircir jusqu’à une vision suffisante, **sans descendre sous la teinte minimale**. Le manuel de la source fait foi.

## Module 4 — Bruit : la durée permise

Depuis le 16 juin 2023, le RSST fixe la valeur limite d’exposition quotidienne à **85 dBA pour 8 h** (article 131), avec un facteur de bissection de **3 dB** : chaque hausse de 3 dBA divise par deux la durée permise (tableau de l’article 137).

| Niveau (dBA) | Durée maximale par jour |
|---|---|
| 85 | 8 h |
| 88 | 4 h |
| 91 | 2 h |
| 94 | 1 h |
| 97 | 30 min |
| 100 | 15 min |

> [!EXAMPLE] **Un poste mesuré à 94 dBA** (valeur d’illustration).
> - Durée maximale sans réduction : **1 h** par jour.
> - Ramener le poste à 88 dBA (encoffrement, éloignement) donne 4 h : chaque 3 dB gagné double la durée.
> Pour plusieurs tâches dans la journée, la CNESST publie une calculette ; la réduction à la source passe avant les protecteurs auditifs.

## Module 5 — Équipement de protection individuelle

| Risque | EPI typique | Référence |
|---|---|---|
| Arc plasma (UV) | Lunettes ou visière à teinte adaptée au courant (module 3) | CSA W117.2 ; manuel de la source |
| Laser (entretien faisceau ouvert) | Lunettes spécifiques à la longueur d’onde et à la puissance | IEC 60825-1, ANSI Z136.1 |
| Bruit | Protecteurs auditifs selon l’exposition mesurée | RSST |
| Projections, copeaux | Lunettes de sécurité, écran facial | CSA Z94.3 |
| Brûlures | Vêtements ignifuges, gants de cuir (jamais près d’un mandrin) | — |
| Fumées résiduelles | Protection respiratoire si l’exposition dépasse les valeurs, après la ventilation | RSST, programme de protection respiratoire |

L’EPI vient **après** les mesures à la source (enceinte, captation, protecteurs) : c’est la dernière barrière.

## Module 6 — Poussières combustibles et protecteurs

- Les poussières fines d’aluminium (tables aspirantes plasma) et de bois (routeur) peuvent brûler ou exploser dans un dépoussiéreur. L’Aluminum Association et la norme NFPA 484 demandent un collecteur réservé à l’aluminium, sans mélange avec d’autres poussières ; vider régulièrement et suivre les consignes du fabricant du dépoussiéreur.
- Le RSST impose que les zones dangereuses des machines soient rendues inaccessibles (protecteurs, dispositifs de protection) et encadre les interventions de maintenance par le **cadenassage** (voir [[lockout-cadenassage]]). Une presse plieuse, une fraiseuse ou une table CNC n’y échappent pas (voir [[press-brake]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Masque jetable à la place de la captation | Exposition aux fumées | Captation à la source d’abord |
| Teinte trop claire « pour mieux voir » | Lésions oculaires (UV) | Teinte selon le courant |
| Gants près d’un mandrin ou d’une broche | Happement | Mains nues, manches serrées, cheveux attachés |
| Garde enlevé « juste pour ce réglage » | Accès à la zone dangereuse | Remettre le garde avant le premier cycle |
| Poussières d’aluminium et de bois dans le même collecteur | Risque d’incendie ou d’explosion | Collecteurs séparés |

## Liste de vérification d’un poste de découpe

- [ ] Captation des fumées à la source, en marche pendant la coupe
- [ ] EPI adapté au procédé (teinte, longueur d’onde, ouïe, yeux)
- [ ] Niveau de bruit connu et durée d’exposition respectée
- [ ] Extincteur adapté à proximité, zone dégagée des combustibles
- [ ] Arrêt d’urgence accessible et testé
- [ ] Cadenassage connu pour l’entretien (électricité, air, eau)
- [ ] Fiches de données de sécurité des fluides et des matières disponibles

## FAQ

### Une table à eau dispense-t-elle de la ventilation ?
Non. Elle réduit une partie des fumées, mais une captation adaptée reste recommandée. L’exposition réelle doit être évaluée.

### Qui peut mesurer le bruit de façon conforme ?
La CNESST indique qu’une évaluation approfondie demande une personne qualifiée (hygiéniste du travail, acousticien, etc.) ; l’association sectorielle paritaire (ASP), la mutuelle de prévention ou le réseau de santé publique en santé au travail peuvent orienter l’employeur.

## À valider en atelier (Michaël)

- Les pratiques de l’atelier (captation, EPI, mesures de bruit) qui pourraient servir d’exemple.

## Sources

- [CNESST — Ventilation des lieux de travail](https://www.cnesst.gouv.qc.ca/fr/prevention-securite/identifier-corriger-risques/liste-informations-prevention/ventilation-lieux-travail), consulté le 28 novembre 2026.
- [CNESST — Exposition au bruit](https://www.cnesst.gouv.qc.ca/fr/prevention-securite/identifier-corriger-risques/liste-informations-prevention/exposition-au-bruit), consulté le 28 novembre 2026.
- [Règlement sur la santé et la sécurité du travail (RSST), LégisQuébec](https://www.legisquebec.gouv.qc.ca/fr/document/rc/S-2.1,%20r.%2013) : article 137, durées d’exposition au bruit. Consulté le 28 novembre 2026.
- [American Welding Society — Fiche n° 31, protection des yeux et du visage en soudage et coupage (PDF)](https://aws-p-001-delivery.sitecorecontenthub.cloud/api/public/content/Fact-Sheet-No.31), consulté le 28 novembre 2026.
- [CSA W117.2:25 — Safety in welding, cutting and allied processes](https://store.csastandards.org/store/product/CSA_W117.2:25/), consulté le 28 novembre 2026.
- [Miller — Selecting the right welding helmet, tableau des teintes (réf. ANSI Z49.1:2021)](https://www.millerwelds.com/en-us/resources/knowledge-hub/welding-safety/selecting-the-right-welding-helmet-for-you), consulté le 28 novembre 2026.
- [Légis Québec — RSST, article 131 (valeur limite de 85 dBA), versions de la disposition](https://www.legisquebec.gouv.qc.ca/fr/version/rc/s-2.1,%20r.%2013?code=se%3A131&historique=20261102), consulté le 28 novembre 2026.
- [INSPQ — Guide de pratique pour l’identification et la mesure de l’exposition des travailleurs au bruit (avril 2025, PDF)](https://www.inspq.qc.ca/sites/default/files/publications/3537-guide-identification-mesure-exposition-travailleurs-bruit-avril-2025.pdf), consulté le 28 novembre 2026.
- [INRS — Opérations de soudage à l’arc et de coupage (ED 668, PDF)](https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-668.pdf), consulté le 28 novembre 2026.
- [OSHA — Controlling Hazardous Fume and Gases during Welding (FS-3647, PDF)](https://www.osha.gov/sites/default/files/publications/OSHA_FS-3647_WELDING.pdf), consulté le 28 novembre 2026.
- [Aluminum Association — Safe Handling of Aluminum Fine Particles (PDF)](https://www.aluminum.org/sites/default/files/2021-11/Safe_Handling-Aluminum_Fine_Particles.pdf), consulté le 28 novembre 2026.
- [MIT EHS — Laser Cutter Safety Guidance (PDF)](https://ehs.mit.edu/wp-content/uploads/MITEHS_Laser_Cutter_Guidance.pdf) : produit classe 1 contenant un laser classe 4. Consulté le 28 novembre 2026.
- [Hypertherm — Safety and Compliance Manual (PDF)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104686) : hydrogène et aluminium sur table à eau, fumées. Consulté le 28 novembre 2026.
- [ESAB — Plasma cutting aluminum on a water table?](https://esab.com/us/nam_en/esab-university/blogs/can-you-plasma-cut-aluminum-on-a-water-table/), consulté le 28 novembre 2026.

=== en
This guide isn’t a prevention program: it’s a checklist for spotting the risks of common CNC processes and knowing where to find the official requirements. In Quebec, the reference is the **CNESST** and the **Regulation respecting occupational health and safety (RSST)**. Manufacturers’ safety manuals (plasma sources, lasers, press brakes) add to those obligations. It covers risks by process, fume capture, choosing a plasma shade and calculating noise exposure time.

## Module 1 — Risks by process

| Process | Main risks |
|---|---|
| Plasma | Metal fumes, UV from the arc, noise, electric shock, burns, fire; possible hydrogen with aluminum on a water table |
| Laser | Class 4 source (eyes, skin): an enclosed machine is often a Class 1 product, but the hazard returns with the enclosure open or during maintenance; fumes, fire |
| Router | Fine dust (wood, MDF), thrown parts, noise, dust fire |
| Mill / lathe | Entanglement (clothing, hair, gloves), flying chips, cutting fluids |
| Press brake | Crushing at the pinch point, falling parts |
| Waterjet | High-pressure jet, noise, sludge |

## Module 2 — Fumes: capture at the source

The CNESST points out that local exhaust ventilation must capture fumes **as close as possible to the point of emission**, the worker must not stand between the source and the exhaust, and exhausted air must be discharged away from fresh-air intakes. It also states that a fixed welding station must have local exhaust ventilation; the INRS (France) gives the same rule for cutting.

> [!WARN] Cutting or welding **stainless** produces fumes containing chromium, including hexavalent chromium, whose exposure is regulated. **Galvanized** sheet gives off zinc fumes. Coatings (paint, oil) add their own contaminants: clean before cutting when possible.

## Module 3 — Plasma shade number

American Welding Society Fact Sheet No. 31 gives the minimum and suggested shade by plasma cutting current:

| Current (A) | Minimum shade | Suggested shade |
|---|---|---|
| Under 20 | 4 | 4 |
| 20 to 40 | 5 | 5 |
| 40 to 60 | 6 | 6 |
| 60 to 80 | 8 | 8 |
| 80 to 300 | 8 | 9 |
| 300 to 400 | 9 | 12 |
| 400 to 800 | 10 | 14 |

> [!EXAMPLE] **Choosing your shade.**
> - Handheld plasma at 45 A: shade **6**.
> - Table at 65 A: shade **8**.
> - Process at 105 A: shade 8 minimum, **9** suggested.
> AWS rule of thumb: start with a shade too dark to see the zone, then go lighter until the view is sufficient, **never below the minimum shade**. The power source manual governs.

## Module 4 — Noise: allowed duration

Since June 16, 2023 the RSST sets the daily exposure limit at **85 dBA for 8 h** (section 131), with a **3 dB** exchange rate: each 3 dBA increase halves the allowed time (table in section 137).

| Level (dBA) | Maximum time per day |
|---|---|
| 85 | 8 h |
| 88 | 4 h |
| 91 | 2 h |
| 94 | 1 h |
| 97 | 30 min |
| 100 | 15 min |

> [!EXAMPLE] **A station measured at 94 dBA** (illustrative value).
> - Maximum time without reduction: **1 h** a day.
> - Bringing the station down to 88 dBA (enclosure, distance) gives 4 h: every 3 dB gained doubles the time.
> For several tasks in a day, the CNESST publishes a calculator; reduction at the source comes before hearing protection.

## Module 5 — Personal protective equipment

| Risk | Typical PPE | Reference |
|---|---|---|
| Plasma arc (UV) | Glasses or face shield with shade for the current (Module 3) | CSA W117.2; source manual |
| Laser (open-beam maintenance) | Glasses specific to wavelength and power | IEC 60825-1, ANSI Z136.1 |
| Noise | Hearing protection based on measured exposure | RSST |
| Flying chips | Safety glasses, face shield | CSA Z94.3 |
| Burns | Flame-resistant clothing, leather gloves (never near a chuck) | — |
| Residual fumes | Respiratory protection if exposure exceeds limits, after ventilation | RSST, respiratory protection program |

PPE comes **after** source controls (enclosure, capture, guards): it’s the last barrier.

## Module 6 — Combustible dust and guards

- Fine aluminum dust (plasma downdraft tables) and wood dust (router) can burn or explode in a dust collector. The Aluminum Association and NFPA 484 call for a collector dedicated to aluminum, with no other dusts mixed in; empty it regularly and follow the collector maker’s instructions.
- The RSST requires machine danger zones to be made inaccessible (guards, protective devices) and governs maintenance work through **lockout** (see [[lockout-cadenassage]]). Press brakes, mills and CNC tables are no exception (see [[press-brake]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Disposable mask instead of capture | Fume exposure | Source capture first |
| Shade too light “to see better” | Eye injury (UV) | Shade by current |
| Gloves near a chuck or spindle | Entanglement | Bare hands, tight sleeves, hair tied back |
| Guard removed “just for this setup” | Access to the danger zone | Refit the guard before the first cycle |
| Aluminum and wood dust in the same collector | Fire or explosion risk | Separate collectors |

## Cutting station checklist

- [ ] Fume capture at the source, running during cutting
- [ ] PPE suited to the process (shade, wavelength, hearing, eyes)
- [ ] Noise level known and exposure time respected
- [ ] Suitable extinguisher nearby, area clear of combustibles
- [ ] E-stop accessible and tested
- [ ] Lockout known for maintenance (electrical, air, water)
- [ ] Safety data sheets for fluids and materials available

## FAQ

### Does a water table remove the need for ventilation?
No. It cuts some of the fumes, but proper capture is still recommended. Actual exposure must be assessed.

### Who can measure noise compliantly?
The CNESST says an in-depth assessment needs a qualified person (occupational hygienist, acoustician, etc.); the sector association (ASP), the prevention mutual or the public occupational health network can point the employer to one.

## For Michaël to review

- The shop’s practices (capture, PPE, noise measurements) that could serve as examples.

## Sources

- [CNESST — Ventilation des lieux de travail](https://www.cnesst.gouv.qc.ca/fr/prevention-securite/identifier-corriger-risques/liste-informations-prevention/ventilation-lieux-travail), consulted November 28, 2026.
- [CNESST — Exposition au bruit](https://www.cnesst.gouv.qc.ca/fr/prevention-securite/identifier-corriger-risques/liste-informations-prevention/exposition-au-bruit), consulted November 28, 2026.
- [Regulation respecting occupational health and safety (RSST), LégisQuébec](https://www.legisquebec.gouv.qc.ca/en/document/cr/S-2.1,%20r.%2013): section 137, noise exposure times. Consulted November 28, 2026.
- [American Welding Society — Fact Sheet No. 31, eye and face protection for welding and cutting (PDF)](https://aws-p-001-delivery.sitecorecontenthub.cloud/api/public/content/Fact-Sheet-No.31), consulted November 28, 2026.
- [CSA W117.2:25 — Safety in welding, cutting and allied processes](https://store.csastandards.org/store/product/CSA_W117.2:25/), consulted November 28, 2026.
- [Miller — Selecting the right welding helmet, shade chart (ref. ANSI Z49.1:2021)](https://www.millerwelds.com/en-us/resources/knowledge-hub/welding-safety/selecting-the-right-welding-helmet-for-you), consulted November 28, 2026.
- [Légis Québec — RSST, section 131 (85 dBA limit), versions of the provision (French)](https://www.legisquebec.gouv.qc.ca/fr/version/rc/s-2.1,%20r.%2013?code=se%3A131&historique=20261102), consulted November 28, 2026.
- [INSPQ — Practice guide for identifying and measuring workers’ noise exposure (April 2025, PDF, French)](https://www.inspq.qc.ca/sites/default/files/publications/3537-guide-identification-mesure-exposition-travailleurs-bruit-avril-2025.pdf), consulted November 28, 2026.
- [INRS — Arc welding and cutting operations (ED 668, PDF, French)](https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-668.pdf), consulted November 28, 2026.
- [OSHA — Controlling Hazardous Fume and Gases during Welding (FS-3647, PDF)](https://www.osha.gov/sites/default/files/publications/OSHA_FS-3647_WELDING.pdf), consulted November 28, 2026.
- [Aluminum Association — Safe Handling of Aluminum Fine Particles (PDF)](https://www.aluminum.org/sites/default/files/2021-11/Safe_Handling-Aluminum_Fine_Particles.pdf), consulted November 28, 2026.
- [MIT EHS — Laser Cutter Safety Guidance (PDF)](https://ehs.mit.edu/wp-content/uploads/MITEHS_Laser_Cutter_Guidance.pdf): Class 1 product containing a Class 4 laser. Consulted November 28, 2026.
- [Hypertherm — Safety and Compliance Manual (PDF)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP104686): hydrogen and aluminum on water tables, fumes. Consulted November 28, 2026.
- [ESAB — Plasma cutting aluminum on a water table?](https://esab.com/us/nam_en/esab-university/blogs/can-you-plasma-cut-aluminum-on-a-water-table/), consulted November 28, 2026.
