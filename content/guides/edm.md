---
id: edm
hub: process
order: 45
nav: Électroérosion (fil et enfonçage) | EDM (wire and sinker)
kicker: Procédé · usinage non conventionnel | Process · non-conventional machining
level: intermediaire
schema: Article
tags: edm, wire edm, sinker edm, ram edm, electroerosion, fil, enfoncage, dielectric, deionized water, graphite electrode, recast layer, white layer, skim cut, taper, hardened steel, carbide
related: tolerances, five-axis, ph-17-4, inconel
fr_slug: electroerosion-fil-enfoncage
en_slug: edm-wire-sinker
fr_title: Électroérosion (EDM) à fil et par enfonçage : principe, usages et limites
en_title: EDM, wire and sinker: how it works, what it’s for and its limits
fr_desc: L’électroérosion enlève la matière par étincelles, sans effort de coupe : fil pour les profils débouchants et les dépouilles, enfonçage pour les cavités borgnes. Matières, couche refondue, passes de finition et quand la choisir.
en_desc: EDM removes material with sparks, with no cutting force: wire for through profiles and tapers, sinker for blind cavities. Materials, recast layer, skim passes and when to choose it.
reviewed: 2026-11-28
---
=== fr
L’électroérosion (*EDM, Electrical Discharge Machining*) enlève la matière par une succession d’**étincelles** entre une électrode et la pièce, dans un liquide **diélectrique**. Pas de contact, pas d’effort de coupe : la dureté de la matière n’a presque pas d’importance, seule sa **conductivité** compte. C’est lent, mais ça coupe le carbure et l’acier trempé, et le fil fait des coins intérieurs qu’aucune fraise ne fera. Ce guide compare le fil et l’enfonçage, explique la couche refondue, chiffre le décalage de fil et le temps de coupe, et liste ce qu’il faut préciser pour sous-traiter.

## Module 1 — Fil ou enfonçage ?

| Critère | EDM à fil | EDM par enfonçage (*sinker / ram*) |
|---|---|---|
| Électrode | Fil fin dévidé en continu (le plus souvent laiton, parfois revêtu) | Électrode usinée à la forme (graphite ou cuivre) |
| Diélectrique | Eau déminéralisée en général | Huile diélectrique en général |
| Formes | Profils **débouchants**, dépouilles (axes U et V), poinçons et matrices | Cavités **borgnes**, nervures fines, formes 3D, angles vifs intérieurs |
| Départ | Trou de départ (ou bord de pièce) | Surface de la pièce |
| Usages | Matrices de découpe, engrenages, pièces en carbure, fentes fines | Moules, empreintes, détails impossibles à fraiser |

## Module 2 — Points forts et limites

**Points forts :**

- Matières **trempées**, carbure, superalliages (voir [[inconel]]) usinées après traitement thermique, donc sans déformation de trempe à reprendre.
- Pas de bavure ni d’effort : pièces minces ou fragiles.
- Angles intérieurs très vifs, limités par le rayon du fil plus l’entrefer, ou par la forme de l’électrode.
- Précision et répétabilité élevées avec passes de finition.

**Limites :**

- **Lent** comparé au fraisage.
- Matière **conductrice** seulement.
- **Couche refondue** (*recast / white layer*) : métal refondu et resolidifié en surface, dur, parfois fissuré et contraint. Les passes de finition à basse énergie (*skim cuts*) la réduisent ; certaines spécifications exigent sa limitation ou son retrait.
- **Électrolyse** en eau : Makino signale qu’un courant résiduel peut piquer ou fissurer les aciers à outils et appauvrir le carbure en cobalt ; les générateurs à tension alternée l’évitent, au prix d’une coupe plus lente.
- Électrodes d’enfonçage à fabriquer (coût, usure).

## Module 3 — Décalage de fil et coins intérieurs

Le centre du fil doit passer à **rayon du fil + entrefer** du contour.

> [!EXAMPLE] **Décalage** (valeurs illustratives ; l’entrefer dépend du générateur et de la passe).
> - Fil de **0,25 mm** : rayon 0,125 mm. Entrefer en finition : 0,02 mm.
> - Décalage = 0,125 + 0,02 = **0,145 mm** par côté.
> - Rayon intérieur minimal possible : **0,145 mm**. Un coin plus vif demande un fil plus fin (0,20 mm, voire moins) ou l’enfonçage.

> [!NOTE] Makino rappelle qu’en pièce épaisse, le fil fléchit au milieu de la coupe : il laisse de la matière dans les coins intérieurs et peut creuser les coins extérieurs. Une ébauche moins rapide, plus juste, réduit le nombre de passes de finition.

## Module 4 — Estimer le temps de coupe

La vitesse d’ébauche au fil se donne en **surface par heure** (longueur × épaisseur). Makino cite des vitesses annoncées de première passe dépassant 25 po²/h (≈ 16 000 mm²/h) sur les machines récentes ; la vitesse réelle dépend de la matière, du fil, de la pression de rinçage et de la précision voulue.

> [!EXAMPLE] **Matrice de 50 mm d’épaisseur, contour de 200 mm** (valeurs illustratives).
> - Surface de coupe : 200 × 50 = **10 000 mm²**.
> - À 7 000 mm²/h (vitesse prudente en acier trempé) : ≈ **1 h 26 min** d’ébauche.
> - Plus deux passes de finition, plus rapides en surface mais à basse énergie : comptez souvent autant que l’ébauche, ou davantage selon le fini.
> - Consommation de fil (Makino, fil de 0,010 po ≈ 0,25 mm) : environ 1 800 pi (≈ 550 m) par heure.

## Module 5 — Démarche type (fil)

1. Concevoir la pièce en tenant compte du **trou de départ** et des **attaches** (pour que la chute ne tombe pas et que la pièce ne bouge pas avant la finition).
2. Programmer le contour (FAO fil : ESPRIT, Mastercam Wire, etc.) avec **décalage** de fil et nombre de passes ; voir [[esprit]].
3. Brider la pièce à plat, l’aligner (palpage du fil sur une face).
4. Ébauche puis **passes de finition** selon la tolérance et le fini.
5. Retirer les attaches et finir.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Demander de l’EDM pour ce qu’une fraise fait | Coût et délai inutiles | Fraiser quand c’est possible |
| Oublier la couche refondue sur une pièce en fatigue | Amorce de fissure | Passes de finition ou retrait spécifié |
| Pas de trou de départ prévu | Opération supplémentaire | Trou de départ sur le dessin |
| Angle intérieur plus vif que le fil | Impossible à fil | Rayon ≥ décalage, ou enfonçage |
| Ébauche trop rapide en pièce épaisse | Pièce bombée, coins faux | Ébauche plus juste |

## Liste de vérification pour sous-traiter de l’EDM

- [ ] Matière et état (trempé ? dureté) indiqués
- [ ] Tolérances et fini de surface réalistes pour le procédé
- [ ] Exigence sur la couche refondue si la pièce est critique
- [ ] Rayons intérieurs compatibles avec le fil
- [ ] Trou de départ prévu ou à percer par le sous-traitant
- [ ] Modèle 3D ou DXF propre, face de référence indiquée (voir [[dxf-best-practices]])

## FAQ

### L’EDM peut-il couper le verre ou le plastique ?
Non : il faut une matière conductrice.

### Pourquoi l’EDM à fil est-il si précis ?
Pas d’effort de coupe ni d’usure d’outil significative (le fil est neuf en permanence), et des passes de finition successives.

### Fil laiton ou fil revêtu ?
Le laiton reste le plus utilisé ; les fils revêtus coûtent plus cher mais améliorent le rinçage et la vitesse dans certaines applications, selon Makino.

## À valider en atelier (Michaël)

- Vos sous-traitants EDM et les pièces que vous leur confiez.
- Vitesses réelles observées chez eux pour estimer les délais.

## Sources

- [Makino — EDM: when milling just won’t cut it](https://www.makino.com/en-us/machine-technology/machining-process/edm), consulté le 28 novembre 2026.
- [Makino — Wire EDM tutorial](https://www.makino.com/resources/content-library/article/archive/edm-wire-tutorial/198) : vitesses de coupe, diamètres et consommation de fil, électrolyse, précision des coins. Consulté le 28 novembre 2026.
- [SME — Electrical Discharge Machining study guide (PDF)](https://www.sme.org/globalassets/sme.org/media/training-guides/dv03pub14_study_guide.pdf).

=== en
Electrical discharge machining (**EDM**) removes material through a series of **sparks** between an electrode and the part, in a **dielectric** fluid. No contact, no cutting force: the material’s hardness hardly matters, only its **conductivity**. It is slow, but it cuts carbide and hardened steel, and wire makes inside corners no end mill ever will. This guide compares wire and sinker EDM, explains the recast layer, puts numbers on wire offset and cut time, and lists what to specify when subcontracting.

## Module 1 — Wire or sinker?

| Criterion | Wire EDM | Sinker (ram) EDM |
|---|---|---|
| Electrode | Thin wire fed continuously (mostly brass, sometimes coated) | Electrode machined to shape (graphite or copper) |
| Dielectric | Usually deionised water | Usually dielectric oil |
| Shapes | **Through** profiles, taper (U and V axes), punches and dies | **Blind** cavities, fine ribs, 3D shapes, sharp inside corners |
| Start | Start hole (or part edge) | Part surface |
| Uses | Blanking dies, gears, carbide parts, fine slots | Moulds, cavities, details impossible to mill |

## Module 2 — Strengths and limits

**Strengths:**

- **Hardened** materials, carbide, superalloys (see [[inconel]]) machined after heat treatment, so no heat-treat distortion to correct.
- No burr or force: thin or fragile parts.
- Very sharp inside corners, limited by wire radius plus spark gap, or by the electrode shape.
- High accuracy and repeatability with skim passes.

**Limits:**

- **Slow** compared with milling.
- **Conductive** materials only.
- **Recast layer** (white layer): remelted and resolidified metal at the surface, hard, sometimes cracked and stressed. Low-energy skim cuts reduce it; some specifications limit it or require its removal.
- **Electrolysis** in water: Makino notes residual current can pit or crack tool steels and deplete cobalt in carbide; alternating-voltage generators prevent it, at the cost of slower cutting.
- Sinker electrodes must be made (cost, wear).

## Module 3 — Wire offset and inside corners

The wire centre must run at **wire radius + spark gap** from the contour.

> [!EXAMPLE] **Offset** (illustrative values; the gap depends on the generator and the pass).
> - **0.25 mm** wire: 0.125 mm radius. Finishing gap: 0.02 mm.
> - Offset = 0.125 + 0.02 = **0.145 mm** per side.
> - Smallest possible inside radius: **0.145 mm**. A sharper corner needs finer wire (0.20 mm or less) or sinker EDM.

> [!NOTE] Makino points out that in thick parts the wire bows mid-cut: it leaves stock in inside corners and can gouge outside corners. A slower, more accurate rough cut reduces the number of skims.

## Module 4 — Estimating cut time

Wire roughing speed is given as **area per hour** (length × thickness). Makino cites advertised first-pass rates above 25 in²/h (≈ 16,000 mm²/h) on recent machines; the real rate depends on material, wire, flushing pressure and required accuracy.

> [!EXAMPLE] **50 mm thick die, 200 mm contour** (illustrative values).
> - Cut area: 200 × 50 = **10,000 mm²**.
> - At 7,000 mm²/h (a cautious rate in hardened steel): ≈ **1 h 26 min** of roughing.
> - Plus two skim passes, faster in area but at low energy: often count as much as the rough cut, or more depending on finish.
> - Wire use (Makino, 0.010 in ≈ 0.25 mm wire): about 1,800 ft (≈ 550 m) per hour.

## Module 5 — Typical workflow (wire)

1. Design the part with the **start hole** and **tabs** in mind (so the slug doesn’t drop and the part doesn’t move before finishing).
2. Program the contour (wire CAM: ESPRIT, Mastercam Wire, etc.) with wire **offset** and number of passes; see [[esprit]].
3. Clamp the part flat and align it (wire touch-off on a face).
4. Rough, then **skim passes** for tolerance and finish.
5. Remove tabs and finish.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Asking for EDM on what an end mill can do | Needless cost and lead time | Mill when possible |
| Ignoring recast on a fatigue part | Crack initiation | Skims or specified removal |
| No start hole planned | Extra operation | Start hole on the drawing |
| Inside corner sharper than the wire | Impossible on wire | Radius ≥ offset, or sinker |
| Roughing too fast in a thick part | Bellied part, wrong corners | More accurate rough cut |

## Checklist for subcontracting EDM

- [ ] Material and condition (hardened? hardness) stated
- [ ] Tolerances and surface finish realistic for the process
- [ ] Recast-layer requirement if the part is critical
- [ ] Inside radii compatible with the wire
- [ ] Start hole planned or to be drilled by the subcontractor
- [ ] Clean 3D model or DXF, datum face stated (see [[dxf-best-practices]])

## FAQ

### Can EDM cut glass or plastic?
No: the material must be conductive.

### Why is wire EDM so accurate?
No cutting force or significant tool wear (the wire is always fresh), and successive skim passes.

### Brass or coated wire?
Brass is still the most used; coated wires cost more but improve flushing and speed in some applications, according to Makino.

## For Michaël to review

- Your EDM subcontractors and the parts you send them.
- Real cutting rates seen there, for lead-time estimates.

## Sources

- [Makino — EDM: when milling just won’t cut it](https://www.makino.com/en-us/machine-technology/machining-process/edm), consulted November 28, 2026.
- [Makino — Wire EDM tutorial](https://www.makino.com/resources/content-library/article/archive/edm-wire-tutorial/198): cutting rates, wire diameters and consumption, electrolysis, corner accuracy. Consulted November 28, 2026.
- [SME — Electrical Discharge Machining study guide (PDF)](https://www.sme.org/globalassets/sme.org/media/training-guides/dv03pub14_study_guide.pdf).
