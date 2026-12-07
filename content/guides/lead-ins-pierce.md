---
id: lead-ins-pierce
hub: fundamentals
order: 21
nav: Entrées, sorties et perçage | Lead-ins and pierce
kicker: Fondamentaux · plasma | Fundamentals · plasma
level: intermediaire
schema: HowTo
tags: plasma, lead-in, lead-out, pierce height, pierce delay, ihs, thc, holes, laser, waterjet
related: kerf, plasma-cutting, sheetcam, plasma-troubleshooting
fr_slug: entrees-sorties-percage-plasma
en_slug: lead-ins-pierce-height
fr_title: Entrées, sorties, hauteur et délai de perçage en découpe plasma
en_title: Lead-ins, lead-outs, pierce height and pierce delay in plasma cutting
fr_desc: Où placer l’entrée, quelle forme lui donner, pourquoi percer plus haut que la hauteur de coupe, comment régler le délai, et les trous propres — avec les valeurs qui viennent de votre charte.
en_desc: Where to place the lead-in, what shape to give it, why pierce higher than cut height, how to set the delay, and clean holes — with the values that come from your chart.
reviewed: 2026-12-07
status: brouillon
---
=== fr
Le perçage est le moment le plus dur pour les consommables : le métal en fusion est projeté vers la torche avant que l’arc ne traverse. L’entrée (lead-in) emmène ensuite l’arc stabilisé jusqu’au contour, et la sortie (lead-out) le termine sans marquer la pièce. Bien réglés, ils font la différence entre une pièce propre et une pièce à meuler. Ce guide montre d’où viennent les réglages, comment lire une charte, où placer et comment former l’entrée, le sens de coupe, les trous et le perçage des tôles épaisses.

## Module 1 — Les réglages et d’où ils viennent

| Réglage | Rôle | Source de la valeur |
|---|---|---|
| Hauteur de perçage | Protéger la torche des projections | Charte de coupe de la source (souvent exprimée par rapport à la hauteur de coupe) |
| Délai de perçage | Laisser l’arc traverser avant de bouger | Charte de coupe, selon l’épaisseur |
| Hauteur de coupe | Distance pendant la coupe | Charte de coupe |
| Tension d’arc (THC) | Maintien de la hauteur | Charte ; mode automatique selon la commande |
| Longueur d’entrée | Arc stable avant le contour | Essais ; près de l’épaisseur maximale de perçage, Hypertherm conseille une entrée à peu près égale à l’épaisseur |

> [!WARN] Ne copiez pas une hauteur ou un délai « universel » trouvé sur un forum. Les chartes Hypertherm, par exemple, donnent ces valeurs par épaisseur, ampérage, gaz et jeu de consommables — c’est la seule base honnête.

## Module 2 — Exemple : lire une charte pour 12 mm

> [!EXAMPLE] **Acier doux de 12 mm, Powermax125, 125 A, air** (charte Hypertherm « Mild steel – 125 A – air »).
> - Hauteur de coupe **4,6 mm** ; hauteur de perçage initiale **9 mm**, soit **200 %** de la hauteur de coupe ; délai de perçage **0,5 s**.
> - Vitesse « meilleure qualité » **2 050 mm/min** à 164 V ; saignée 1,3 mm.
> - Une entrée de 6 mm (valeur illustrative, à régler à l’essai) se parcourt en 6 ÷ 2 050 × 60 ≈ **0,18 s** : elle coûte presque rien en temps.
> - La même charte passe en **départ sur le bord** dès 30 mm : sur ce système, la capacité de perçage (25 mm) est inférieure à la capacité de coupe (40 mm dans la charte).

## Module 3 — Où placer l’entrée

1. **Côté chute.** Pour un contour extérieur, l’entrée part de la chute ; pour un trou, elle part de l’intérieur du trou (qui tombera).
2. **Loin des arêtes fonctionnelles.** Évitez une face d’appui, un trou de précision ou un bord visible ; le point d’entrée laisse presque toujours une marque.
3. **Dans un coin si possible.** Sur un contour extérieur, entrer près d’un angle cache la marque.
4. **Assez loin du contour.** Le cratère de perçage doit être entièrement dans la chute.
5. **Ordre de coupe.** Petits éléments intérieurs d’abord, contour extérieur en dernier, pour que la pièce ne bouge pas avant la fin.

## Module 4 — Forme de l’entrée et de la sortie

| Forme | Usage typique |
|---|---|
| Droite perpendiculaire | Simple, contours extérieurs |
| Arc tangent | Trous et contours où l’on veut éviter une encoche |
| Droite + arc | Compromis courant en FAO plasma |
| Sortie courte ou nulle, surcoupe faible | Éviter l’entaille au point de fermeture |

Une **surcoupe** (overcut) trop longue entaille la pièce ; trop courte, elle laisse une languette. Réglez-la à l’essai, par petits pas.

## Module 5 — Sens de coupe

Le jet plasma tourne : un côté de la saignée est plus droit que l’autre. Avec un anneau de turbulence standard (rotation horaire), le côté droit dans le sens d’avance est en général le meilleur : on coupe les contours extérieurs **dans le sens horaire** et les trous **dans le sens antihoraire**. Vérifiez la recommandation du manuel de la torche : certains consommables tournent à l’inverse.

## Module 6 — Trous propres

- Les petits trous plasma ont un biseau et une conicité plus marqués. Les fabricants publient des recommandations (diamètre minimal par rapport à l’épaisseur, vitesse réduite, désactivation du THC dans le trou) ; Hypertherm commercialise par exemple sa technologie True Hole sur certains systèmes haut de gamme.
- Désactivez ou verrouillez le **THC** sur les petits trous et dans les coins (fonction « anti-plongée » de la commande) : la vitesse baisse, la tension monte, la torche plongerait.
- Pour un trou fonctionnel précis : percer ou aléser après, ou passer au laser.

## Module 7 — Perçage des tôles épaisses

Au-delà de la capacité de perçage indiquée par le fabricant, on perce « en mouvement » (moving pierce) ou on démarre depuis le bord (edge start). La capacité de perçage est **inférieure** à la capacité de coupe annoncée : lisez bien les deux chiffres dans la fiche de la source.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Hauteur de perçage trop basse ou délai trop court | Buse et bouclier usés vite, projections collées | Hauteur et délai de la charte (ex. 9 mm et 0,5 s à 12 mm) |
| Délai trop court pour l’épaisseur | Pas de traversée, arc qui s’éteint | Délai de la charte pour l’épaisseur réelle |
| Entrée trop courte ou mal placée | Cratère qui mord la pièce | Allonger l’entrée, perçage entièrement dans la chute |
| Surcoupe trop longue, sortie mal orientée | Encoche au point de fermeture | Réduire la surcoupe par petits pas |
| THC actif à basse vitesse | Torche qui plonge dans les trous | Verrouiller le THC dans les trous et les coins |

## Liste de vérification

- [ ] Hauteur et délai de perçage lus sur la ligne de charte de l’épaisseur réelle
- [ ] Perçage entièrement dans la chute, jamais sur le bord de la pièce
- [ ] Sens de coupe choisi pour que le bon côté de la saignée soit sur la pièce (manuel de la torche)
- [ ] THC verrouillé dans les trous et les coins
- [ ] Petits trous : THC coupé ou verrouillé, et vitesse réduite, comme le recommandent les fabricants pour le système installé
- [ ] Au-delà de la capacité de perçage : perçage en mouvement ou départ du bord, pas un perçage à l’arrêt

## FAQ

### Faut-il une entrée pour le marquage ?
Non : le marquage se fait à faible courant, sans perçage traversant. Utilisez l’opération de marquage du FAO.

### Délai plus long = plus sûr ?
Pas forcément : Hypertherm explique qu’un délai trop long laisse l’arc « errer » en cherchant le bord d’un trou déjà percé. Le délai de la charte est une moyenne sur la vie des consommables ; il peut devoir augmenter avec l’usure. Suivez la charte, puis ajustez à l’essai.

## À valider en atelier (Michaël)

- Les longueurs d’entrée types selon l’épaisseur sur les tables de l’atelier (6 mm dans l’exemple est illustratif).
- Le sens de coupe recommandé pour les consommables utilisés.
- Les valeurs de charte de la source réellement installée (l’exemple utilise la Powermax125).

## Sources

- [Hypertherm — How to use the cut charts](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/bzv0315406918125.html), consulté le 28 novembre 2026.
- [Hypertherm — Mild steel, 125 A, air (exemple de charte avec hauteur et délai de perçage)](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/vkl1065237733940.html), consulté le 28 novembre 2026.
- [Hypertherm — Powermax125 Service Manual 808070, p. 107 : perçage en machine (reproduction ManualsDir)](https://www.manualsdir.com/manuals/772331/hypertherm-powermax125-service-manua.html?page=107), consulté le 28 novembre 2026.
- [LinuxCNC — Plasma Cutting Primer](https://linuxcnc.org/docs/stable/html/plasma/plasma-cnc-primer.html), consulté le 28 novembre 2026.
- [Langmuir Systems — THC guide (Torch Speed Cutoff, SMART Voltage)](https://www.langmuirsystems.com/pages/thc-guide), consulté le 28 novembre 2026.
=== en
Piercing is the hardest moment for consumables: molten metal is blown back toward the torch before the arc breaks through. The lead-in then carries the stabilized arc to the contour, and the lead-out ends it without marking the part. Set well, they make the difference between a clean part and a part to grind. This guide shows where the settings come from, how to read a chart, where to place and how to shape the lead-in, cut direction, holes and piercing thick plate.

## Module 1 — The settings and where they come from

| Setting | Job | Source of the value |
|---|---|---|
| Pierce height | Protect the torch from spatter | The power supply’s cut chart (often expressed relative to cut height) |
| Pierce delay | Let the arc break through before moving | Cut chart, by thickness |
| Cut height | Distance while cutting | Cut chart |
| Arc voltage (THC) | Height control | Chart; automatic mode depends on the control |
| Lead-in length | Stable arc before the contour | Testing; near maximum pierce thickness, Hypertherm advises a lead-in roughly equal to the thickness |

> [!WARN] Do not copy a “universal” height or delay from a forum. Hypertherm charts, for example, give these values by thickness, amperage, gas and consumable set — the only honest baseline.

## Module 2 — Example: reading a chart for 1/2 in

> [!EXAMPLE] **1/2 in mild steel, Powermax125, 125 A, air** (Hypertherm “Mild steel – 125 A – air” chart).
> - Cut height **0.18 in**; initial pierce height **0.36 in**, i.e. **200%** of cut height; pierce delay **0.5 s**.
> - “Best quality” speed **75 in/min** at 164 V; kerf 0.051 in.
> - A 1/4 in lead-in (illustrative value, tune by testing) takes 0.25 ÷ 75 × 60 ≈ **0.2 s**: it costs almost nothing in time.
> - The same chart switches to **edge start** from 1-1/4 in: on this system the pierce capacity (1 in) is lower than the cut capacity (1-1/2 in in the chart).

## Module 3 — Where to place the lead-in

1. **Scrap side.** For an outside profile, the lead-in starts in the scrap; for a hole, it starts inside the hole (which will drop).
2. **Away from functional edges.** Avoid a datum face, a precision hole or a visible edge; the entry point almost always leaves a mark.
3. **Into a corner when possible.** On an outside profile, entering near a corner hides the mark.
4. **Far enough from the contour.** The pierce crater must sit entirely in the scrap.
5. **Cut order.** Small inside features first, outside profile last, so the part does not move before the end.

## Module 4 — Lead-in and lead-out shapes

| Shape | Typical use |
|---|---|
| Straight perpendicular | Simple, outside profiles |
| Tangent arc | Holes and profiles where you want to avoid a nick |
| Line + arc | Common compromise in plasma CAM |
| Short or no lead-out, small overcut | Avoid a gouge at the closing point |

Too long an **overcut** gouges the part; too short leaves a tab. Tune it by testing in small steps.

## Module 5 — Cut direction

The plasma jet swirls: one side of the kerf is squarer than the other. With a standard swirl ring (clockwise), the right side in the direction of travel is usually the good side: cut outside profiles **clockwise** and holes **counter-clockwise**. Check the torch manual: some consumables swirl the other way.

## Module 6 — Clean holes

- Small plasma holes show more bevel and taper. Manufacturers publish guidance (minimum diameter relative to thickness, reduced speed, THC off in the hole); Hypertherm, for example, markets True Hole technology on some high-end systems.
- Disable or lock the **THC** on small holes and in corners (the control’s anti-dive function): speed drops, voltage rises, the torch would dive.
- For a precise functional hole: drill or ream afterward, or go to laser.

## Module 7 — Piercing thick plate

Beyond the maker’s stated pierce capacity, use a moving pierce or an edge start. Pierce capacity is **lower** than the advertised cut capacity: read both numbers on the source’s spec sheet.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Pierce height too low or delay too short | Nozzle and shield wear fast, stuck spatter | Chart height and delay (e.g., 0.36 in and 0.5 s at 1/2 in) |
| Delay too short for the thickness | No break-through, arc goes out | Chart delay for the actual thickness |
| Lead-in too short or badly placed | Crater bites into the part | Lengthen the lead-in, pierce fully in the scrap |
| Overcut too long, lead-out badly oriented | Nick at the closing point | Reduce the overcut in small steps |
| THC active at low speed | Torch dives in holes | Lock the THC in holes and corners |

## Checklist

- [ ] Pierce height and delay read from the chart row for the real thickness
- [ ] Pierce entirely in the scrap, never on the part edge
- [ ] Cut direction chosen so the good side of the kerf is on the part (torch manual)
- [ ] THC locked in holes and corners
- [ ] Small holes: THC off or locked, and speed reduced, as the makers recommend for the installed system
- [ ] Past pierce capacity: moving pierce or edge start, not a stationary pierce

## FAQ

### Do I need a lead-in for marking?
No: marking runs at low current without a through pierce. Use the CAM marking operation.

### Longer delay = safer?
Not necessarily: Hypertherm explains that too long a delay lets the arc “wander” while looking for the edge of an already pierced hole. The chart delay is an average over consumable life; it may need to increase as parts wear. Follow the chart, then tune by testing.

## For Michaël to review

- Typical lead-in lengths by thickness on the shop’s tables (the 1/4 in in the example is illustrative).
- The recommended cut direction for the consumables in use.
- Chart values for the power supply actually installed (the example uses the Powermax125).

## Sources

- [Hypertherm — How to use the cut charts](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/bzv0315406918125.html), consulted November 28, 2026.
- [Hypertherm — Mild steel, 125 A, air (example chart with pierce height and delay)](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/vkl1065237733940.html), consulted November 28, 2026.
- [Hypertherm — Powermax125 Service Manual 808070, p. 107: machine-torch piercing (ManualsDir copy)](https://www.manualsdir.com/manuals/772331/hypertherm-powermax125-service-manua.html?page=107), accessed November 28, 2026.
- [LinuxCNC — Plasma Cutting Primer](https://linuxcnc.org/docs/stable/html/plasma/plasma-cnc-primer.html), consulted November 28, 2026.
- [Langmuir Systems — THC guide (Torch Speed Cutoff, SMART Voltage)](https://www.langmuirsystems.com/pages/thc-guide), consulted November 28, 2026.
