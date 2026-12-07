---
id: plasma-cutting
hub: process
order: 1
nav: Plasma CNC | CNC plasma
kicker: Procédé · découpe thermique | Process · thermal cutting
level: debutant
schema: HowTo
tags: plasma, cnc, thc, air plasma, high definition, hypertherm, table, water table, downdraft
related: kerf, plasma-troubleshooting, lead-ins-pierce, consumables, thc-hunting, sheetcam
prices: yes
fr_slug: decoupe-plasma-cnc
en_slug: cnc-plasma-cutting
fr_title: Découpe plasma CNC : comment ça marche et comment bien démarrer
en_title: CNC plasma cutting: how it works and how to start right
fr_desc: Principe de l’arc plasma, plasma à l’air ou haute définition, contrôle de hauteur (THC), table à eau ou aspirante, chaîne logicielle et réglages : la vue d’ensemble pour choisir et réussir ses premières coupes.
en_desc: How the plasma arc works, air versus high-definition plasma, torch height control (THC), water or downdraft table, software chain and settings: the overview to choose well and nail your first cuts.
reviewed: 2026-12-07
status: brouillon
---
=== fr
La découpe plasma fait fondre le métal avec un arc électrique concentré dans un gaz ionisé, et le jet chasse le métal fondu. Elle coupe tous les métaux conducteurs (acier, inox, aluminium) vite, pour un coût de machine bien plus bas qu’un laser. Ses points faibles : une saignée plus large et un léger biseau. Une table plasma, c’est une chaîne de maillons ; quand une coupe est mauvaise, on remonte la chaîne au lieu de tourner les boutons au hasard. Ce guide donne la vue d’ensemble et la méthode pour réussir les premières coupes.

## Module 1 — La chaîne complète

| Maillon | Rôle | Guides |
|---|---|---|
| DAO | Dessiner la pièce, exporter un DXF propre | [[dxf-best-practices]], [[bricscad]] |
| FAO | Kerf, entrées, ordre de coupe, imbrication, post | [[sheetcam]], [[fusion-cam]], [[pronest]] |
| Commande | Exécuter le G-code, gérer le palpage (IHS) et le THC | [[linuxcnc]], [[mach]], [[firecontrol]] |
| Source plasma | Courant, gaz, consommables | [[consumables]] |
| Table | Mécanique, support de tôle, captation des fumées | [[buying-cnc-canada]] |

> [!TIP] Quand une coupe est mauvaise, posez les questions dans cet ordre : le fichier est-il propre ? La ligne de la charte est-elle la bonne ? Les consommables sont-ils bons ? L’air est-il sec ? La masse est-elle bien serrée ? La mécanique a-t-elle du jeu ? On trouve presque toujours la cause avant d’arriver au bout.

## Module 2 — Air ou haute définition ?

| | Plasma à l’air (type Powermax) | Haute définition / précision (type XPR) |
|---|---|---|
| Gaz | Air comprimé | Oxygène, azote, mélanges selon la matière |
| Qualité | Bonne en tôle mince et moyenne | Biseau réduit, meilleurs trous |
| Coût | Machine et consommables abordables | Investissement industriel |
| Atelier type | Petits ateliers, fabrication générale | Production, pièces de précision |

## Module 3 — Lire la charte de coupe

Tout part de la **charte de coupe** du fabricant de la source, pour **votre** torche, **votre** courant et **vos** consommables. Elle donne :

| Colonne | Ce que c’est |
|---|---|
| **Épaisseur** | Épaisseur de la tôle |
| **Hauteur de coupe** | Distance entre la protection (shield) et la tôle pendant la coupe |
| **Hauteur de perçage initiale** | Distance au moment où la torche s’allume, avant de descendre à la hauteur de coupe |
| **Délai de perçage** | Temps pendant lequel la torche reste immobile à la hauteur de perçage |
| **Vitesse et tension « meilleure qualité »** | Point de départ pour le meilleur angle, le moins de scories, le meilleur fini |
| **Vitesse et tension « production »** | 70 à 80 % de la vitesse maximale : plus de pièces, pas forcément le meilleur fini |
| **Largeur de saignée (kerf)** | Mesurée par le fabricant aux réglages « meilleure qualité » |

> [!NOTE] La tension d’arc monte quand les consommables s’usent. Avec une consigne de tension fixe, la torche se retrouve trop haute au fil de l’usure ; c’est pourquoi on remonte un peu la consigne, ou qu’on utilise une tension échantillonnée au début de chaque coupe. Voir [[cut-charts]].

## Module 4 — Le THC en clair

La tension de l’arc augmente avec sa longueur : si la torche s’éloigne de la tôle, la tension monte ; si elle s’approche, elle baisse. Le **THC** (contrôle de hauteur par la tension) monte ou descend le Z pour garder la tension visée.

Le piège : la tension **monte aussi quand la machine ralentit**, dans les coins et les petits trous. Un THC qui ne sait pas que la machine ralentit fait **plonger** la torche. D’où le **verrouillage du THC** sous un seuil de vitesse (anti-plongée), proposé par les commandes plasma courantes (« corner lock » ou « velocity anti-dive » dans LinuxCNC QtPlasmaC, par exemple).

> [!WARN] Un THC actif pendant le perçage ou dans un petit trou fait plus de mal que de bien. Il doit s’activer seulement une fois l’arc stabilisé, en coupe à vitesse stable. Si la torche oscille, voir [[thc-hunting]].

## Module 5 — Les réglages qui comptent

- **Courant** et **jeu de consommables** assortis, choisis dans la charte selon l’épaisseur.
- **Vitesse** : trop lente = scories en bas (« boulettes ») et saignée large ; trop rapide = arc qui traîne vers l’arrière, scories dures, biseau.
- **Hauteur de coupe**, tenue par le THC.
- **Hauteur et délai de perçage**, et **IHS** (palpage initial de la tôle, par flotteur ou par contact ohmique).
- **Air** propre et sec, à la pression du manuel. L’eau dans l’air use les consommables très vite.
- **Entrées et sorties** : l’entrée se fait dans la chute, jamais sur le bord de la pièce. Voir [[lead-ins-pierce]].

> [!EXAMPLE] **Un petit trou propre à l’air.** Trou de Ø 12 mm dans de l’acier doux de 10 mm : le diamètre est plus grand que l’épaisseur, on peut le faire au plasma. Méthode courante pour les trous de Ø 37 mm et moins, jusqu’à un diamètre égal à l’épaisseur (citée dans la documentation LinuxCNC) :
> - courant recommandé pour les consommables ;
> - hauteur de coupe **fixe**, **THC coupé** ;
> - **60 à 70 %** de la vitesse de la charte : si la charte donne 2 000 mm/min, on coupe le trou à 1 200–1 400 mm/min ;
> - entrée perpendiculaire, qui part au centre ou près du centre ;
> - pas de sortie : léger dépassement ou arrêt anticipé de la torche, selon ce qui marche le mieux.
> La saignée sera plus large qu’en coupe droite : ajustez la taille du trou par essais. Pour un trou plus petit que l’épaisseur, percez-le.

## Module 6 — Table à eau ou table aspirante

| | Table à eau | Table aspirante (downdraft) |
|---|---|---|
| Fumées | Une partie piégée par l’eau | Captées par un dépoussiéreur |
| Déformation | Refroidit la tôle | Pas de refroidissement |
| Entretien | Vidange, boues, gel l’hiver dans un local non chauffé | Filtres, risque de poussières combustibles (aluminium) |

> [!WARN] Couper de l’aluminium au-dessus d’une table à eau peut produire de l’hydrogène qui s’accumule sous la tôle. Les fabricants de sources et de tables publient des mises en garde (agitation de l’eau, évacuation) : lisez celles de votre équipement avant de couper de l’aluminium.

> [!TIP] Sur une table à eau, gardez le niveau assez haut sous la tôle (la documentation LinuxCNC parle d’environ 40 mm sous le niveau de coupe comme minimum) et ne laissez pas la torche baigner en permanence : elle rouille.

## Module 7 — Premières coupes : la méthode

1. Choisir une épaisseur courante (par exemple de l’acier doux de 3 à 6 mm).
2. Prendre la **ligne exacte** de la charte : courant, consommables, vitesse, hauteurs, délai.
3. Couper un **coupon de mesure** (un carré et un trou) : méthode dans [[kerf]].
4. Régler le kerf dans la FAO, recouper.
5. Ajuster la vitesse par petits pas en lisant les scories : voir [[plasma-troubleshooting]].
6. Noter les réglages qui marchent dans la bibliothèque d’outils de la FAO.

> [!TIP] Changez **un seul** réglage à la fois entre deux coupons, et écrivez-le au crayon gras sur le coupon. Une pile de coupons annotés vaut mieux que n’importe quel forum.

## Module 8 — Sécurité

- Arc électrique et lumière : protection des yeux de teinte adaptée, gants, vêtements sans fibres synthétiques.
- Fumées : captation en marche avant d’allumer, surtout sur l’inox (chrome) et le galvanisé (zinc).
- Électricité : la source et la torche portent des tensions mortelles ; coupez l’alimentation avant de changer les consommables.
- Incendie : pas de matières inflammables à portée des étincelles, extincteur près de la table.

Voir [[safety]].

## Dépannage rapide

Une mauvaise coupe se corrige une variable à la fois. Les signes du module 5, avec le détail dans [[plasma-troubleshooting]] :

| Ce que vous voyez | Piste |
|---|---|
| Scories en bas, « boulettes », saignée large | Vitesse trop lente |
| Arc qui traîne vers l’arrière, scories dures, biseau | Vitesse trop rapide |
| Hauteur qui varie, torche qui plonge dans un coin | Contrôle de hauteur : [[thc-hunting]] |
| Buse ovalisée, pertes d’arc, usure très rapide | Consommables et air : [[consumables]] |

Sens de coupe, ligne de charte et consommables d’abord ; ensuite seulement la vitesse, la hauteur, puis le courant.

## Liste de vérification

- [ ] Ligne de la charte de coupe choisie : courant, consommables, vitesse, hauteurs, délai de perçage
- [ ] Consommables assortis au courant et en bon état
- [ ] Air propre et sec, à la pression du manuel
- [ ] IHS qui fonctionne ; THC actif seulement en coupe stable, verrouillé dans les coins
- [ ] Kerf mesuré sur un coupon et réglé dans la FAO
- [ ] Captation des fumées en marche (table à eau ou aspirante entretenue)
- [ ] Aluminium sur table à eau : consignes du fabricant suivies (hydrogène)
- [ ] Réglages qui marchent notés dans la bibliothèque de la FAO

## FAQ

### Quelle épaisseur peut-on couper ?
Les fabricants distinguent la capacité de **perçage**, la capacité de **coupe de production** et la capacité de **séparation** (coupe lente, qualité médiocre). Pour une table CNC, regardez la capacité de perçage et de production, pas la séparation.

### Le plasma remplace-t-il un laser ?
Pour beaucoup de pièces de structure et de fabrication générale, oui. Pour de petits trous précis, des détails fins et des bords sans biseau, le laser fibre fait mieux. Voir [[fiber-laser]].

### Pourquoi mes pièces ont-elles un côté plus biseauté que l’autre ?
Le gaz tourne dans la torche : un côté de la saignée est toujours meilleur. On choisit le sens de coupe pour que le bon côté soit sur la pièce (sens horaire pour les contours extérieurs, antihoraire pour les trous, avec la plupart des torches). Vérifiez dans le manuel de la vôtre.

## À valider en atelier (Michaël)

- Les sources et tables les plus courantes chez vos clients et collègues.
- Vos réglages de démarrage favoris pour une première coupe.
- Le sens de coupe recommandé pour les torches utilisées en atelier.

## Sources

- [LinuxCNC — Plasma Cutting Primer](https://linuxcnc.org/docs/stable/html/plasma/plasma-cnc-primer.html), consulté le 28 novembre 2026.
- [Hypertherm — How to use the cut charts](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/bzv0315406918125.html).
- [Langmuir Systems — THC guide](https://www.langmuirsystems.com/pages/thc-guide).
- [Hypertherm — Couper l’aluminium sur une table à eau (FAQ, en anglais)](https://www.hypertherm.com/resources/faqs/is-it-okay-to-plasma-cut-aluminum-on-a-water-table/), consulté le 28 novembre 2026.
- [Ryerson — 9 Things You May Not Know About Aluminum (hydrogène, coupe plasma avec eau)](https://www.ryerson.com/metal-resources/metal-market-intelligence/9-things-about-aluminum), consulté le 28 novembre 2026.
- [Hypertherm — Basic tips to improve plasma cut quality (sens de coupe)](https://www.hypertherm.com/resources/more-resources/articles/basic-tips-to-improve-plasma-cut-quality/), consulté le 28 novembre 2026.

=== en
Plasma cutting melts metal with an electric arc concentrated in an ionized gas, and the jet blows the molten metal away. It cuts any conductive metal (steel, stainless, aluminium) fast, for far less machine cost than a laser. Its weak points: a wider kerf and a slight bevel. A plasma table is a chain of links; when a cut is bad, you work back up the chain instead of turning knobs at random. This guide gives the big picture and the method for getting your first cuts right.

## Module 1 — The whole chain

| Link | Role | Guides |
|---|---|---|
| CAD | Draw the part, export a clean DXF | [[dxf-best-practices]], [[bricscad]] |
| CAM | Kerf, lead-ins, cut order, nesting, post | [[sheetcam]], [[fusion-cam]], [[pronest]] |
| Control | Run G-code, handle plate sensing (IHS) and THC | [[linuxcnc]], [[mach]], [[firecontrol]] |
| Plasma source | Current, gas, consumables | [[consumables]] |
| Table | Mechanics, slats, fume extraction | [[buying-cnc-canada]] |

> [!TIP] When a cut is bad, ask in this order: is the file clean? Is it the right cut chart line? Are the consumables good? Is the air dry? Is the ground clamp tight? Does the mechanics have play? You almost always find the cause before you get to the end.

## Module 2 — Air or high definition?

| | Air plasma (Powermax type) | High definition / precision (XPR type) |
|---|---|---|
| Gas | Compressed air | Oxygen, nitrogen, mixes by material |
| Quality | Good on thin and medium sheet | Less bevel, better holes |
| Cost | Affordable machine and consumables | Industrial investment |
| Typical shop | Small shops, general fabrication | Production, precision parts |

## Module 3 — Reading the cut chart

Everything starts from the source maker’s **cut chart**, for **your** torch, **your** current and **your** consumables. It gives:

| Column | What it is |
|---|---|
| **Thickness** | Plate thickness |
| **Cut height** | Distance between the shield and the plate while cutting |
| **Initial pierce height** | Distance when the torch fires, before it drops to cut height |
| **Pierce delay** | Time the torch stays still at pierce height |
| **“Best quality” speed and voltage** | Starting point for best angle, least dross, best finish |
| **“Production” speed and voltage** | 70 to 80% of maximum speed: more parts, not necessarily the best finish |
| **Kerf width** | Measured by the maker at best-quality settings |

> [!NOTE] Arc voltage rises as consumables wear. With a fixed voltage target, the torch ends up too high as they wear; that’s why you bump the target up a little, or use a voltage sampled at the start of each cut. See [[cut-charts]].

## Module 4 — THC, plainly

Arc voltage rises with arc length: if the torch moves away from the plate, voltage goes up; if it gets closer, voltage goes down. **THC** (torch height control by voltage) raises or lowers Z to hold the target voltage.

The trap: voltage **also rises when the machine slows**, in corners and small holes. A THC that doesn’t know the machine is slowing **dives** the torch. Hence **THC lock** below a speed threshold (anti-dive), offered by common plasma controls (“corner lock” or “velocity anti-dive” in LinuxCNC QtPlasmaC, for example).

> [!WARN] THC active during the pierce or in a small hole does more harm than good. It should only kick in once the arc is stable, cutting at steady speed. If the torch hunts, see [[thc-hunting]].

## Module 5 — The settings that matter

- **Current** and matching **consumable set**, chosen from the chart by thickness.
- **Speed**: too slow = low-speed dross (“balls”) and a wide kerf; too fast = arc lagging back, hard dross, bevel.
- **Cut height**, held by THC.
- **Pierce height and delay**, and **IHS** (initial plate sensing, by float switch or ohmic contact).
- **Air** clean and dry, at the manual’s pressure. Water in the air wears consumables out very fast.
- **Lead-ins and lead-outs**: the lead-in starts in the scrap, never on the part edge. See [[lead-ins-pierce]].

> [!EXAMPLE] **A clean small hole with air plasma.** A Ø 12 mm hole in 10 mm mild steel: the diameter is larger than the thickness, so plasma can do it. Common method for holes Ø 37 mm and under, down to a diameter equal to the thickness (quoted in the LinuxCNC documentation):
> - recommended current for the consumables;
> - **fixed** cut height, **THC off**;
> - **60 to 70%** of the chart speed: if the chart says 2,000 mm/min, cut the hole at 1,200–1,400 mm/min;
> - perpendicular lead-in starting at or near the centre;
> - no lead-out: slight over-burn or early torch off, whichever works best.
> The kerf will be wider than on a straight cut: tune hole size by testing. For a hole smaller than the thickness, drill it.

## Module 6 — Water table or downdraft

| | Water table | Downdraft table |
|---|---|---|
| Fumes | Partly trapped by the water | Captured by a dust collector |
| Distortion | Cools the plate | No cooling |
| Upkeep | Draining, sludge, freezing in an unheated building | Filters, combustible dust risk (aluminium) |

> [!WARN] Cutting aluminium over a water table can produce hydrogen that collects under the plate. Source and table makers publish warnings (water agitation, venting): read your equipment’s before cutting aluminium.

> [!TIP] On a water table, keep the level high enough under the plate (the LinuxCNC documentation suggests about 40 mm below the cut level as a minimum) and don’t leave the torch sitting in water: it corrodes.

## Module 7 — First cuts: the method

1. Pick a common thickness (say 3 to 6 mm mild steel).
2. Take the **exact line** from the chart: current, consumables, speed, heights, delay.
3. Cut a **test coupon** (a square and a hole): method in [[kerf]].
4. Set kerf in CAM, recut.
5. Adjust speed in small steps by reading the dross: see [[plasma-troubleshooting]].
6. Save the settings that work in the CAM tool library.

> [!TIP] Change **one** setting at a time between coupons, and write it on the coupon in paint marker. A stack of labelled coupons beats any forum.

## Module 8 — Safety

- Arc and light: eye protection of the right shade, gloves, no synthetic-fibre clothing.
- Fumes: extraction on before you fire, especially on stainless (chromium) and galvanized (zinc).
- Electricity: the source and torch carry lethal voltages; power off before changing consumables.
- Fire: nothing flammable within reach of sparks, extinguisher by the table.

See [[safety]].

## Quick troubleshooting

A bad cut is fixed one variable at a time. The signs from module 5, with the detail in [[plasma-troubleshooting]]:

| What you see | Where to look |
|---|---|
| Dross on the bottom, “balls”, wide kerf | Speed too slow |
| Arc lagging back, hard dross, bevel | Speed too fast |
| Height wandering, torch diving in a corner | Height control: [[thc-hunting]] |
| Oval nozzle, lost arcs, very fast wear | Consumables and air: [[consumables]] |

Cut direction, the chart row and the consumables first; only then speed, height, then current.

## Checklist

- [ ] Cut chart line chosen: current, consumables, speed, heights, pierce delay
- [ ] Consumables matched to current and in good shape
- [ ] Air clean and dry, at the manual’s pressure
- [ ] IHS working; THC active only in steady cutting, locked in corners
- [ ] Kerf measured on a coupon and set in CAM
- [ ] Fume extraction running (water or downdraft table maintained)
- [ ] Aluminium on a water table: maker’s instructions followed (hydrogen)
- [ ] Working settings saved in the CAM library

## FAQ

### How thick can it cut?
Makers distinguish **pierce** capacity, **production cut** capacity and **severance** capacity (slow cut, poor quality). For a CNC table, look at pierce and production capacity, not severance.

### Does plasma replace a laser?
For a lot of structural and general fabrication parts, yes. For small precise holes, fine detail and edges without bevel, a fibre laser does better. See [[fiber-laser]].

### Why is one side of my parts more bevelled than the other?
The gas swirls in the torch: one side of the kerf is always better. You choose cut direction so the good side is on the part (clockwise for outside contours, counter-clockwise for holes, with most torches). Check your torch’s manual.

## For Michaël to review

- The most common sources and tables among your customers and colleagues.
- Your favourite starting settings for a first cut.
- The recommended cut direction for the torches used in the shop.

## Sources

- [LinuxCNC — Plasma Cutting Primer](https://linuxcnc.org/docs/stable/html/plasma/plasma-cnc-primer.html), accessed November 28, 2026.
- [Hypertherm — How to use the cut charts](https://xnet.hypertherm.com/docs/en/Powermax125_retrofit_torch_OM/bzv0315406918125.html).
- [Langmuir Systems — THC guide](https://www.langmuirsystems.com/pages/thc-guide).
- [Hypertherm — Is it okay to plasma cut aluminum on a water table?](https://www.hypertherm.com/resources/faqs/is-it-okay-to-plasma-cut-aluminum-on-a-water-table/), accessed November 28, 2026.
- [Ryerson — 9 Things You May Not Know About Aluminum (hydrogen, plasma cutting with water)](https://www.ryerson.com/metal-resources/metal-market-intelligence/9-things-about-aluminum), accessed November 28, 2026.
- [Hypertherm — Basic tips to improve plasma cut quality (cut direction)](https://www.hypertherm.com/resources/more-resources/articles/basic-tips-to-improve-plasma-cut-quality/), accessed November 28, 2026.
