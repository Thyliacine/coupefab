---
id: feeds-speeds
hub: fundamentals
order: 4
nav: Avances et vitesses | Feeds and speeds
kicker: Fondamentaux · usinage | Fundamentals · machining
level: intermediaire
schema: HowTo
tags: feeds, speeds, rpm, chip load, sfm, chip thinning, mill, router, lathe, aluminum, steel, stainless
related: cutting-tools, tool-life, milling-troubleshooting, materials-grades, drilling-reaming, cnc-mill
prices: yes
reviewed: 2026-12-07
status: brouillon
fr_slug: avances-vitesses
en_slug: feeds-and-speeds
fr_title: Avances et vitesses : les formules, la méthode, et d’où viennent les chiffres
en_title: Feeds and speeds: the formulas, the method, and where the numbers come from
fr_desc: Vitesse de coupe, tr/min, avance par dent, amincissement des copeaux, débit de copeaux : les formules exactes en métrique et en impérial, et comment partir des données du fabricant d’outils.
en_desc: Cutting speed, RPM, chip load, chip thinning, removal rate: the exact formulas in metric and imperial, and how to start from the tool maker’s data.
---
=== fr
Soyons francs : un outil qui casse n’a souvent pas un « mauvais » chiffre dans le programme, il a un chiffre que personne n’a calculé. Quelqu’un a copié l’avance d’une autre job, ou baissé l’avance « pour être gentil » avec la machine. Ce guide donne la méthode à appliquer à chaque nouvel outil : partir de la fiche du **fabricant de l’outil**, faire les deux ou trois calculs, puis ajuster en écoutant la coupe. Pas de tableau magique : la bonne valeur dépend de l’outil, de la matière, de l’engagement et de la rigidité de votre montage.

## Les grandeurs, en mots d’atelier

Avant de calculer, il faut parler la même langue que le catalogue. Sept grandeurs suffisent.

| Symbole | Grandeur | Ce que ça veut dire au plancher | Unités |
|---|---|---|---|
| Vc (ou SFM) | Vitesse de coupe | La vitesse de l’arête qui frotte sur la matière. C’est **elle** qui chauffe et use l’outil. | m/min (ou pi/min) |
| n | Vitesse de broche | Ce que vous tapez après le S. | tr/min |
| D | Diamètre | De l’outil en fraisage, **de la pièce** en tournage. | mm (ou po) |
| z | Nombre de dents | Les goujures qui coupent vraiment. | — |
| fz | Avance par dent (charge de copeau) | L’épaisseur de métal que chaque dent arrache. C’est **elle** qui casse les arêtes. | mm/dent (ou po/dent) |
| vf | Avance de table | Ce que vous tapez après le F. | mm/min (ou po/min) |
| ap / ae | Profondeur axiale / engagement radial | Combien l’outil est enfoncé, et combien il mord sur le côté. | mm |

> [!KEY] Deux chiffres pilotent tout : **Vc** (la chaleur, donc l’usure) et **fz** (la charge mécanique, donc l’écaillage et la casse). Le S et le F du programme en découlent.

## Les quatre formules à connaître par cœur

| Calcul | Métrique | Impérial |
|---|---|---|
| Vitesse de broche | n = (Vc × 1000) / (π × D) | n = (SFM × 12) / (π × D) ≈ 3,82 × SFM / D |
| Avance de table (fraisage) | vf = n × z × fz | vf = n × z × fz |
| Avance (tournage) | vf = n × fn (fn en mm/tr) | vf = n × fn (po/tr) |
| Débit de copeaux (fraisage) | Q = ap × ae × vf / 1000 (cm³/min) | Q = ap × ae × vf (po³/min) |

> [!FORMULA] Raccourci impérial très utilisé : **tr/min ≈ 3,82 × SFM ÷ diamètre en pouces**. Le 3,82, c’est 12 ÷ π.

> [!TIP] En tournage, le D est celui de la **pièce**, pas de l’outil. Quand vous dressez une face vers le centre, le diamètre baisse : c’est pour ça que le tour en vitesse de coupe constante (G96) monte en régime, et qu’on le plafonne avec G50 (FANUC) ou l’équivalent de votre commande.

## Trois exemples résolus

Les valeurs de départ ci-dessous sont **des exemples pour pratiquer le calcul**, pas des recommandations : prenez toujours celles de la fiche de votre outil.

> [!EXAMPLE] **Fraisage métrique.** Fraise carbure 3 dents de 10 mm dans un alliage d’aluminium ; la fiche donne Vc = 300 m/min et fz = 0,05 mm/dent.
> - n = 300 × 1000 / (π × 10) ≈ 9 549 tr/min
> - vf = 9 549 × 3 × 0,05 ≈ 1 432 mm/min
> - Si votre broche plafonne à 8 000 tr/min : Vc réelle = π × 10 × 8 000 / 1000 ≈ 251 m/min, et vf = 8 000 × 3 × 0,05 = 1 200 mm/min. On garde le fz, on suit le régime.

> [!EXAMPLE] **Fraisage impérial.** Fraise carbure ½ po, 3 dents, dans du 6061 ; la fiche donne 800 SFM et 0,002 po/dent.
> - n ≈ 3,82 × 800 / 0,5 ≈ 6 112 tr/min
> - vf = 6 112 × 3 × 0,002 ≈ 36,7 po/min

> [!EXAMPLE] **Tournage.** Barre de Ø50 mm, la fiche de la plaquette donne Vc = 200 m/min et fn = 0,2 mm/tr.
> - n = 200 × 1000 / (π × 50) ≈ 1 273 tr/min
> - vf = 1 273 × 0,2 ≈ 255 mm/min (en G95 on programme directement F0.2 en mm/tr)

## L’amincissement des copeaux : le piège des parcours adaptatifs

Quand l’engagement radial ae est **inférieur à la moitié du diamètre**, le copeau réel est plus mince que le fz programmé. Pour une fraise à épaulement droit :

> [!FORMULA] épaisseur max ≈ fz × 2 × √( (ae/D) × (1 − ae/D) )

Pour garder l’épaisseur de copeau visée, on **augmente fz** en conséquence. C’est le principe des parcours à engagement constant (Dynamic Motion dans Mastercam, Adaptive dans Fusion) : faible ae, grande ap, fz augmentée.

> [!EXAMPLE] Reprenons la fraise de 10 mm à ae = 1 mm (10 % du diamètre) : facteur = 2 × √(0,1 × 0,9) = 0,6. Pour garder 0,05 mm d’épaisseur réelle, fz ≈ 0,05 / 0,6 ≈ 0,083 mm/dent, donc vf ≈ 9 549 × 3 × 0,083 ≈ 2 387 mm/min.

> [!TIP] Un copeau trop mince frotte au lieu de couper : chaleur, usure rapide, écrouissage de l’inox. Si un outil chauffe sans raison, vérifiez d’abord l’épaisseur réelle du copeau avant de toucher au régime.

## La méthode, pas à pas

1. **Trouver la fiche** du fabricant de l’outil pour la matière (groupe ISO P acier, M inox, K fonte, N aluminium, S superalliages, H matières trempées) : elle donne Vc et fz de départ selon le diamètre et l’engagement.
2. **Calculer n** avec la formule ; plafonner au maximum de la broche. Si n est plafonné, recalculer Vc réelle et garder le fz.
3. **Calculer vf** = n × z × fz, corrigé pour l’amincissement si ae < D/2.
4. **Vérifier la machine** : puissance et couple de broche à ce régime, avance maximale, rigidité. Sur une petite machine, réduisez l’**engagement** (ap, ae), pas le fz à l’aveugle.
5. **Commencer prudemment**, par exemple avec la correction d’avance (override) réduite au premier passage, puis monter en écoutant et en regardant les copeaux.
6. **Lire les copeaux** et noter ce qui marche dans la bibliothèque d’outils de la FAO, avec la machine et le montage. C’est cette fiche-là qui vaut de l’or la prochaine fois.

## Lire la coupe : copeaux, son et fini

| Ce que vous voyez ou entendez | Cause probable | Premier réflexe |
|---|---|---|
| Copeaux poussiéreux, fins comme de la farine | Copeau trop mince (fz trop bas ou amincissement oublié) | Monter le fz, pas baisser le régime |
| Sifflement aigu, marques régulières (broutage) | Vibration : porte-à-faux, montage, régime dans une zone instable | Raccourcir l’outil, rigidifier, essayer un régime un peu plus haut ou plus bas |
| Grondement, broche qui force | Trop de matière : ap/ae ou fz trop élevés pour la machine | Réduire l’engagement d’abord |
| Copeaux soudés sur l’arête (aluminium) | Arête rapportée : lubrification, revêtement ou vitesse inadaptés | Vérifier l’arrosage et le grade d’outil prévu pour l’aluminium |
| Usure rapide en dépouille | Vc trop haute pour la matière ou le grade | Baisser la Vc (le régime) |
| Arêtes écaillées | fz trop élevé, vibrations ou chocs | Baisser le fz, vérifier la rigidité |

> [!WARN] Ne restez jamais dans l’axe d’une fraise qui casse ou d’une pièce mal serrée : portes fermées, lunettes, et main près de l’arrêt d’avance (feed hold) au premier passage d’un nouveau programme.

## Routeur CNC

Sur un routeur, la broche tourne vite et la machine est moins rigide : on raisonne surtout en **charge de copeau** (fz), à partir des tableaux du fabricant de la fraise (Onsrud, Amana, Harvey…). Trop lent pour le régime donne de la poussière et de la chaleur, pas une coupe « plus douce ». Voir [[cnc-router]] et [[router-tearout]].

## Erreurs fréquentes

- Réduire l’avance sans réduire le régime : copeau trop mince, frottement, usure.
- Oublier l’amincissement en parcours adaptatif : l’outil travaille bien en dessous de sa charge de conception.
- Confondre avance par dent et avance par tour.
- Appliquer une Vc d’outil carbure à un outil HSS (ou l’inverse).
- Copier les paramètres d’une machine rigide sur une petite fraiseuse sans réduire l’engagement.

## Liste de vérification

- [ ] Fiche du fabricant de **cet** outil, pour le groupe ISO de la matière, pas un chiffre copié d’une autre job
- [ ] n calculé, puis plafonné au maximum de la broche ; si plafonné, Vc réelle recalculée et fz conservé
- [ ] vf = n × z × fz, corrigé pour l’amincissement quand ae < D/2
- [ ] Puissance, couple et rigidité vérifiés ; sur une petite machine, réduire l’engagement (ap, ae) avant de baisser fz à l’aveugle
- [ ] Premier passage avec la correction d’avance réduite, main près de l’arrêt d’avance, portes fermées
- [ ] Ce qui marche noté dans la bibliothèque d’outils, avec la machine et le montage

## FAQ

### Où trouver des données fiables gratuitement ?
Les catalogues et calculateurs des fabricants d’outils (Sandvik Coromant, Kennametal, Harvey Tool, Iscar…). Ce sont des points de départ pour des machines rigides : adaptez à la vôtre.

### Faut-il partir du haut ou du bas de la plage du catalogue ?
Sur une machine légère ou un montage en porte-à-faux, partez du bas de la plage et montez. Sur une machine rigide avec un montage court, le milieu de la plage est un bon départ. Dans les deux cas, c’est la coupe qui tranche.

### Et pour le plasma ou le laser ?
Ce ne sont pas des « avances et vitesses » d’outil coupant : la vitesse de coupe vient de la charte du fabricant de la source. Voir [[kerf]].

## À valider en atelier (Michaël)

- Une ou deux combinaisons outil-matière éprouvées à donner en exemple, avec la machine.
- Les marques d’outils réellement achetées au Québec.
- Le tableau « Lire la coupe » : à confirmer avec l’expérience de l’atelier.

## Sources

- [Sandvik Coromant — Milling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions), consulté le 26 novembre 2026.
- [Sandvik Coromant — Turning formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/turning-formulas-definitions), consulté le 28 novembre 2026.
- [Harvey Performance — Chip thinning](https://www.harveyperformance.com/in-the-loupe/combat-chip-thinning/), consulté le 28 novembre 2026.
- [ISCAR — Milling Applications and Cutter Basics Guide (PDF)](https://www.iscar.com/Catalogs/Publication/Reference_Guide/english_1/Milling_Applications_and_Cutter_Basics_Guide/Milling_Applications_and_Cutter_Basics_Guide.pdf) : n = 1000 × vc ÷ (π × d), avance, amincissement du copeau. Consulté le 28 novembre 2026.
=== en
Let’s be frank: a tool that breaks often doesn’t have a “wrong” number in the program, it has a number nobody worked out. Someone copied the feed from another job, or turned the feed down “to go easy” on the machine. This guide gives the method to use on every new tool: start from the **tool maker’s** data sheet, do the two or three calculations, then adjust by listening to the cut. There is no magic table: the right value depends on the tool, the material, the engagement and how rigid your setup is.

## The quantities, in shop words

Before you calculate, you need to speak the catalogue’s language. Seven quantities are enough.

| Symbol | Quantity | What it means on the floor | Units |
|---|---|---|---|
| Vc (or SFM) | Cutting speed | How fast the cutting edge rubs past the material. **This** is what heats and wears the tool. | m/min (or ft/min) |
| n | Spindle speed | What you type after the S. | rpm |
| D | Diameter | Of the tool when milling, **of the part** when turning. | mm (or in) |
| z | Number of flutes | The flutes that actually cut. | — |
| fz | Feed per tooth (chip load) | How thick a bite each tooth takes. **This** is what chips and breaks edges. | mm/tooth (or in/tooth) |
| vf | Table feed | What you type after the F. | mm/min (or in/min) |
| ap / ae | Axial depth / radial engagement | How deep the tool is buried, and how much it bites from the side. | mm |

> [!KEY] Two numbers drive everything: **Vc** (heat, so wear) and **fz** (mechanical load, so chipping and breakage). The program’s S and F follow from them.

## The four formulas to know by heart

| Calculation | Metric | Imperial |
|---|---|---|
| Spindle speed | n = (Vc × 1000) / (π × D) | n = (SFM × 12) / (π × D) ≈ 3.82 × SFM / D |
| Table feed (milling) | vf = n × z × fz | vf = n × z × fz |
| Feed (turning) | vf = n × fn (fn in mm/rev) | vf = n × fn (in/rev) |
| Removal rate (milling) | Q = ap × ae × vf / 1000 (cm³/min) | Q = ap × ae × vf (in³/min) |

> [!FORMULA] A widely used imperial shortcut: **rpm ≈ 3.82 × SFM ÷ diameter in inches**. The 3.82 is 12 ÷ π.

> [!TIP] When turning, D is the **part** diameter, not the tool. Facing toward the centre, the diameter drops: that is why a lathe in constant surface speed (G96) speeds up, and why you cap it with G50 (FANUC) or your control’s equivalent.

## Three worked examples

The starting values below are **examples to practise the maths**, not recommendations: always take the ones on your tool’s data sheet.

> [!EXAMPLE] **Metric milling.** 10 mm 3-flute carbide end mill in an aluminum alloy; the sheet gives Vc = 300 m/min and fz = 0.05 mm/tooth.
> - n = 300 × 1000 / (π × 10) ≈ 9,549 rpm
> - vf = 9,549 × 3 × 0.05 ≈ 1,432 mm/min
> - If your spindle tops out at 8,000 rpm: real Vc = π × 10 × 8,000 / 1000 ≈ 251 m/min, and vf = 8,000 × 3 × 0.05 = 1,200 mm/min. Keep the fz, follow the rpm.

> [!EXAMPLE] **Imperial milling.** ½ in 3-flute carbide end mill in 6061; the sheet gives 800 SFM and 0.002 in/tooth.
> - n ≈ 3.82 × 800 / 0.5 ≈ 6,112 rpm
> - vf = 6,112 × 3 × 0.002 ≈ 36.7 in/min

> [!EXAMPLE] **Turning.** Ø50 mm bar, the insert sheet gives Vc = 200 m/min and fn = 0.2 mm/rev.
> - n = 200 × 1000 / (π × 50) ≈ 1,273 rpm
> - vf = 1,273 × 0.2 ≈ 255 mm/min (in G95 you program F0.2 in mm/rev directly)

## Chip thinning: the adaptive-toolpath trap

When radial engagement ae is **less than half the diameter**, the real chip is thinner than the programmed fz. For a square-shoulder end mill:

> [!FORMULA] max chip thickness ≈ fz × 2 × √( (ae/D) × (1 − ae/D) )

To keep the target chip thickness, **increase fz** accordingly. That is the principle behind constant-engagement toolpaths (Dynamic Motion in Mastercam, Adaptive in Fusion): low ae, deep ap, higher fz.

> [!EXAMPLE] Back to the 10 mm end mill at ae = 1 mm (10% of diameter): factor = 2 × √(0.1 × 0.9) = 0.6. To keep a real 0.05 mm chip, fz ≈ 0.05 / 0.6 ≈ 0.083 mm/tooth, so vf ≈ 9,549 × 3 × 0.083 ≈ 2,387 mm/min.

> [!TIP] A chip that is too thin rubs instead of cutting: heat, fast wear, work-hardened stainless. When a tool runs hot for no reason, check the real chip thickness before touching the rpm.

## The method, step by step

1. **Find the tool maker’s data** for the material (ISO group P steel, M stainless, K cast iron, N aluminum, S superalloys, H hardened): it gives starting Vc and fz by diameter and engagement.
2. **Compute n** with the formula; cap at spindle max. If n is capped, recompute the real Vc and keep the fz.
3. **Compute vf** = n × z × fz, corrected for chip thinning when ae < D/2.
4. **Check the machine**: spindle power and torque at that speed, max feed, rigidity. On a small machine, reduce **engagement** (ap, ae), not fz blindly.
5. **Start conservatively**, for example with the feed override turned down on the first pass, then step up while listening and watching the chips.
6. **Read the chips** and save what works in the CAM tool library, with the machine and setup. That note is worth gold next time.

## Reading the cut: chips, sound and finish

| What you see or hear | Likely cause | First move |
|---|---|---|
| Dusty chips, fine as flour | Chip too thin (fz too low or thinning ignored) | Raise fz, don’t drop rpm |
| High-pitched squeal, regular marks (chatter) | Vibration: stick-out, workholding, rpm in an unstable zone | Shorten the tool, stiffen the setup, try slightly higher or lower rpm |
| Growling, spindle labouring | Too much material: ap/ae or fz too high for the machine | Reduce engagement first |
| Chips welded to the edge (aluminum) | Built-up edge: coolant, coating or speed not suited | Check coolant and use a grade meant for aluminum |
| Fast flank wear | Vc too high for the material or grade | Lower Vc (rpm) |
| Chipped edges | fz too high, vibration or shock | Lower fz, check rigidity |

> [!WARN] Never stand in line with a breaking end mill or a badly clamped part: doors closed, safety glasses, and a hand near feed hold on the first run of a new program.

## CNC router

On a router the spindle is fast and the machine less rigid: think mainly in **chip load** (fz), from the bit maker’s charts (Onsrud, Amana, Harvey…). Too slow a feed for the rpm makes dust and heat, not a “gentler” cut. See [[cnc-router]] and [[router-tearout]].

## Common mistakes

- Lowering feed without lowering rpm: chip too thin, rubbing, wear.
- Ignoring chip thinning in adaptive paths: the tool runs well below its design load.
- Confusing feed per tooth with feed per revolution.
- Applying a carbide Vc to an HSS tool (or vice versa).
- Copying parameters from a rigid machine onto a small mill without reducing engagement.

## Checklist

- [ ] Data sheet for **this** tool, for the material’s ISO group, not a number copied from another job
- [ ] n calculated, then capped at spindle max; if capped, real Vc recomputed and fz kept
- [ ] vf = n × z × fz, corrected for chip thinning when ae < D/2
- [ ] Power, torque and rigidity checked; on a small machine, reduce engagement (ap, ae) before dropping fz blindly
- [ ] First pass with feed override down, a hand near feed hold, doors closed
- [ ] What works saved in the tool library, with the machine and the setup

## FAQ

### Where can I find reliable data for free?
Tool makers’ catalogues and calculators (Sandvik Coromant, Kennametal, Harvey Tool, Iscar…). They are starting points for rigid machines: adapt to yours.

### Should I start at the top or the bottom of the catalogue range?
On a light machine or a long-stick-out setup, start at the bottom of the range and work up. On a rigid machine with a short setup, the middle of the range is a good start. Either way, the cut has the final say.

### What about plasma or laser?
Those are not cutting-tool feeds and speeds: cut speed comes from the power source maker’s chart. See [[kerf]].

## For Michaël to review

- One or two proven tool–material combinations to give as examples, with the machine.
- Tool brands actually bought in Quebec.
- The “Reading the cut” table: confirm against shop experience.

## Sources

- [Sandvik Coromant — Milling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions), consulted November 26, 2026.
- [Sandvik Coromant — Turning formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/turning-formulas-definitions), consulted November 28, 2026.
- [Harvey Performance — Chip thinning](https://www.harveyperformance.com/in-the-loupe/combat-chip-thinning/), consulted November 28, 2026.
- [ISCAR — Milling Applications and Cutter Basics Guide (PDF)](https://www.iscar.com/Catalogs/Publication/Reference_Guide/english_1/Milling_Applications_and_Cutter_Basics_Guide/Milling_Applications_and_Cutter_Basics_Guide.pdf): n = 1000 × vc ÷ (π × d), feed, chip thinning. Consulted November 28, 2026.
