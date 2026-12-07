---
id: surface-finish
hub: fundamentals
order: 12
nav: État de surface (Ra, Rz) | Surface finish (Ra, Rz)
kicker: Fondamentaux · qualité | Fundamentals · quality
level: intermediaire
schema: Article
tags: état de surface, rugosité, Ra, Rz, classes N, rugosimètre, rayon de bec, avance, surface finish, roughness
related: lathe-finish-chatter, reading-drawings-gdt, cutting-tools, measuring-inspection
reviewed: 2026-12-07
status: brouillon
published: 2026-11-28
fr_slug: etat-de-surface-rugosite-ra
en_slug: surface-finish-roughness-ra
fr_title: État de surface : lire Ra et Rz, prévoir le fini au tour et à la fraiseuse, et le mesurer
en_title: Surface finish: reading Ra and Rz, predicting finish on the lathe and mill, and measuring it
fr_desc: Ra, Rz, classes N et micro-pouces, symboles du dessin, calcul du fini théorique avec l’avance et le rayon de bec, ce qui dégrade le fini, et comment le contrôler au rugosimètre ou au comparateur.
en_desc: Ra, Rz, N grades and microinches, drawing symbols, theoretical finish from feed and nose radius, what spoils a finish, and how to check it with a profilometer or comparator.
---
=== fr
« Fini miroir », « beau fini », « fini machine » : au plancher on dit n’importe quoi. Sur un dessin, l’état de surface est une **valeur mesurable**, presque toujours un Ra en micromètres ou en micro-pouces. Savoir d’où vient cette valeur permet de choisir l’avance et la plaquette **avant** de couper, au lieu de repasser trois fois.

## Ra, Rz : ce que les chiffres mesurent

- **Ra** (rugosité moyenne arithmétique) : la moyenne des écarts du profil autour de sa ligne moyenne. C’est la valeur la plus courante sur les dessins.
- **Rz** : la hauteur moyenne entre pics et creux sur plusieurs longueurs de base. Elle réagit davantage aux rayures et aux pics isolés.
- Deux surfaces peuvent avoir le même Ra et se comporter différemment (étanchéité, glissement). C’est pour ça que certains dessins précisent Rz, ou le sens des stries.

> [!NOTE] La norme ISO 21920 (2021) remplace l’ancienne ISO 1302 pour l’indication des états de surface sur les dessins ; vous verrez encore les deux sur des dessins existants. En Amérique du Nord, l’ASME B46.1 sert de référence pour les paramètres.

## Unités et classes N

1 µm = 39,37 µpo (micro-pouces). Les dessins anciens ou européens utilisent parfois des classes N :

| Classe N | Ra (µm) | Ra (µpo) | Ordre de grandeur typique |
|---|---|---|---|
| N5 | 0,4 | 16 | Rectification fine, rodage |
| N6 | 0,8 | 32 | Finition soignée au tour ou à la fraiseuse, rectification |
| N7 | 1,6 | 63 | Bonne finition d’usinage |
| N8 | 3,2 | 125 | Usinage courant |
| N9 | 6,3 | 250 | Ébauche soignée |
| N10 | 12,5 | 500 | Ébauche, oxycoupage soigné |

Ce sont des ordres de grandeur : la valeur atteinte dépend de la machine, de l’outil, de la matière et de la rigidité.

## Prévoir le fini au tour

En tournage, la rugosité théorique vient de la trace laissée par le rayon de bec à chaque tour :

> [!FORMULA] Rmax (µm) ≈ fn² × 1000 / (8 × rε) · et Ra ≈ Rmax / 4 environ (fn en mm/tr, rε en mm)

> [!EXAMPLE] Plaquette au rayon 0,8 mm, avance 0,2 mm/tr : Rmax ≈ 0,04 × 1000 / 6,4 ≈ 6,25 µm, soit un Ra théorique d’environ 1,6 µm. Pour viser 0,8 µm de Ra avec le même rayon, il faut environ diviser l’avance par √2 : fn ≈ 0,14 mm/tr. Ou passer à un rayon de 1,6 mm, ou à une plaquette planeuse (wiper).

> [!TIP] Le fini réel est toujours moins bon que le théorique si la machine vibre ou si l’arête est usée. Quand le calcul dit 1,6 et que la mesure donne 3,2, cherchez d’abord les vibrations et l’usure, pas l’avance. Voir [[lathe-finish-chatter]].

## Prévoir le fini à la fraiseuse

En fraisage, le fini dépend surtout de :

- **L’avance par dent** et le nombre de dents effectives (un faux-rond fait travailler une seule dent : la trace double).
- **Le recouvrement** (stepover) avec une fraise hémisphérique : plus il est petit, plus les crêtes sont basses.
- **La planéité de l’outil** en surfaçage : une fraise à surfacer avec une plaquette planeuse efface les crêtes.
- **Le sens de coupe** : en avalant (climb), on obtient généralement un meilleur fini sur une machine CNC rigide.

> [!FORMULA] hauteur de crête (fraise hémisphérique) ≈ R − √(R² − (stepover / 2)²)

> [!EXAMPLE] Fraise hémisphérique de Ø10 mm (R = 5), recouvrement 0,5 mm : crête ≈ 5 − √(25 − 0,0625) ≈ 0,00625 mm = 6,3 µm de hauteur de crête.

## Ce qui dégrade le fini

| Symptôme | Cause probable | Correctif |
|---|---|---|
| Stries régulières, bruit aigu | Vibrations (broutage) | Rigidité, porte-à-faux, régime |
| Surface déchirée, arrachée | Arête rapportée, vitesse trop basse, mauvais grade | Monter Vc, lubrifier, grade adapté (aluminium, inox) |
| Fini qui se dégrade en série | Usure de l’arête | Changer l’arête à durée de vie fixe |
| Marques de reprise | Entrées et sorties d’outil, arrêt en contact | Entrées tangentielles, pas d’arrêt sur la surface |
| Copeaux qui rayent la pièce | Évacuation insuffisante | Arrosage dirigé, air, parcours |

## Mesurer l’état de surface

- **Rugosimètre (profilomètre)** : la référence. Respectez la longueur de mesure et le filtre (cut-off) demandés, et mesurez **perpendiculairement** aux stries d’usinage.
- **Échantillons de comparaison viso-tactiles** : plaquettes de référence par procédé (tournage, fraisage, rectification). Bons pour un contrôle rapide au poste, pas pour accepter une pièce serrée.
- **Ne pas** juger au reflet : une surface brillante n’a pas forcément un Ra faible.

> [!WARN] Une valeur de Ra mesurée parallèlement aux stries sera trop optimiste. En cas de doute sur la méthode, demandez au client ou au contrôle qualité comment la cote sera vérifiée.

## Erreurs fréquentes

- Confondre Ra en µm et en µpo (facteur d’environ 40).
- Augmenter le rayon de bec sans vérifier que la pièce et la machine supportent l’effort radial plus élevé.
- Chercher le fini dans l’avance alors que le problème vient des vibrations.
- Mesurer dans le sens des stries.

## Liste de vérification

- [ ] Unité du dessin identifiée : Ra en µm ou en µpo (le facteur est d’environ 40)
- [ ] Le symbole demande Ra ou Rz, pas « un beau fini »
- [ ] Fini théorique recalculé avec l’avance et le rayon de bec réellement utilisés
- [ ] Vibrations écartées avant de chercher le problème dans l’avance
- [ ] Mesure **perpendiculaire** aux stries, avec la longueur de mesure et le filtre demandés
- [ ] Échantillons viso-tactiles pour un contrôle rapide au poste seulement, pas pour accepter une cote serrée

## FAQ

### Pourquoi le dessin demande-t-il un Ra aussi bas sur une face sans fonction ?
Parfois par habitude du dessinateur. Posez la question **avant** de soumissionner ou d’usiner : un Ra plus serré que nécessaire coûte des passes de finition. Voir [[reading-drawings-gdt]].

## À valider en atelier (Michaël)

- Les Ra typiques obtenus sur les machines de l’atelier (tour, fraiseuse) en finition.
- L’instrument de mesure de rugosité disponible, s’il y en a un.

## Sources

- [Sandvik Coromant — Turning formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/turning-formulas-definitions) (rugosité théorique en tournage), consulté le 28 novembre 2026.
- [Sandvik Coromant — Plaquettes wiper WMX, brochure C-1040:083 (PDF)](https://theengineer.markallengroup.com/production/content/uploads/2011/11/C-1040-083.pdf) : Ra mesuré 1,62 µm (rε 0,8, fn 0,2, plaquette standard) contre 0,37 µm en wiper. Consulté le 28 novembre 2026.
- [ISO 21920-1:2021 — Spécification géométrique des produits — Texture de surface : Profil — Partie 1 : Indication](https://www.iso.org/standard/72196.html).
- [Noramark — Surface finish chart (Ra et classes N)](https://www.noramark.com/resources/charts/surface-finish-chart/).
=== en
“Mirror finish”, “nice finish”, “machine finish”: on the floor we say all sorts of things. On a print, surface finish is a **measurable value**, almost always an Ra in micrometres or microinches. Knowing where that value comes from lets you pick the feed and the insert **before** you cut, instead of making three extra passes.

## Ra, Rz: what the numbers measure

- **Ra** (arithmetic mean roughness): the average deviation of the profile around its mean line. It’s the most common value on prints.
- **Rz**: the average peak-to-valley height over several sampling lengths. It reacts more to scratches and isolated peaks.
- Two surfaces can have the same Ra and behave differently (sealing, sliding). That’s why some prints specify Rz, or the lay direction.

> [!NOTE] ISO 21920 (2021) replaces the older ISO 1302 for indicating surface texture on drawings; you’ll still see both on existing prints. In North America, ASME B46.1 is the reference for the parameters.

## Units and N grades

1 µm = 39.37 µin (microinches). Older or European prints sometimes use N grades:

| N grade | Ra (µm) | Ra (µin) | Typical order of magnitude |
|---|---|---|---|
| N5 | 0.4 | 16 | Fine grinding, honing |
| N6 | 0.8 | 32 | Careful finish turning or milling, grinding |
| N7 | 1.6 | 63 | Good machined finish |
| N8 | 3.2 | 125 | Standard machining |
| N9 | 6.3 | 250 | Careful roughing |
| N10 | 12.5 | 500 | Roughing, careful oxyfuel cutting |

These are orders of magnitude: what you actually get depends on the machine, tool, material and rigidity.

## Predicting finish on the lathe

In turning, theoretical roughness comes from the track the nose radius leaves on every revolution:

> [!FORMULA] Rmax (µm) ≈ fn² × 1000 / (8 × rε) · and Ra ≈ Rmax / 4 roughly (fn in mm/rev, rε in mm)

> [!EXAMPLE] 0.8 mm nose radius, 0.2 mm/rev feed: Rmax ≈ 0.04 × 1000 / 6.4 ≈ 6.25 µm, so a theoretical Ra of about 1.6 µm. To aim for 0.8 µm Ra with the same radius, divide the feed by about √2: fn ≈ 0.14 mm/rev. Or go to a 1.6 mm radius, or a wiper insert.

> [!TIP] The real finish is always worse than theory if the machine vibrates or the edge is worn. When the maths says 1.6 and you measure 3.2, look for chatter and wear first, not feed. See [[lathe-finish-chatter]].

## Predicting finish on the mill

In milling, finish depends mostly on:

- **Feed per tooth** and the number of flutes actually cutting (runout makes one flute do the work: the mark doubles).
- **Stepover** with a ball end mill: the smaller it is, the lower the scallops.
- **Tool flatness** when facing: a face mill with a wiper insert wipes out the ridges.
- **Cut direction**: climb milling usually gives a better finish on a rigid CNC.

> [!FORMULA] scallop height (ball end mill) ≈ R − √(R² − (stepover / 2)²)

> [!EXAMPLE] Ø10 mm ball end mill (R = 5), 0.5 mm stepover: scallop ≈ 5 − √(25 − 0.0625) ≈ 0.00625 mm = 6.3 µm scallop height.

## What spoils a finish

| Symptom | Likely cause | Fix |
|---|---|---|
| Regular marks, high-pitched noise | Vibration (chatter) | Rigidity, stick-out, rpm |
| Torn, smeared surface | Built-up edge, speed too low, wrong grade | Raise Vc, lubricate, proper grade (aluminum, stainless) |
| Finish worsening through a batch | Edge wear | Change edges at a fixed tool life |
| Witness marks | Tool entries and exits, dwelling in contact | Tangential entries, no dwell on the surface |
| Chips scratching the part | Poor evacuation | Directed coolant, air, toolpath |

## Measuring surface finish

- **Profilometer**: the reference. Use the specified evaluation length and cut-off, and measure **across** the machining lay.
- **Visual-tactile comparison samples**: reference plates by process (turning, milling, grinding). Good for a quick check at the machine, not for accepting a tight part.
- **Don’t** judge by shine: a shiny surface doesn’t necessarily have a low Ra.

> [!WARN] An Ra measured along the lay will read too optimistic. If you’re unsure about the method, ask the customer or QC how the requirement will be checked.

## Common mistakes

- Mixing up Ra in µm and µin (a factor of about 40).
- Increasing nose radius without checking the part and machine can take the higher radial force.
- Chasing finish with feed when the problem is chatter.
- Measuring along the lay.

## Checklist

- [ ] Drawing unit identified: Ra in µm or in µin (the factor is about 40)
- [ ] The symbol asks for Ra or Rz, not “a nice finish”
- [ ] Theoretical finish recomputed with the feed and nose radius actually used
- [ ] Vibration ruled out before hunting the problem in the feed
- [ ] Measurement **across** the lay, with the traverse length and filter the callout asks for
- [ ] Visual-tactile comparison samples for a quick check at the machine only, not to accept a tight part

## FAQ

### Why does the print call for such a low Ra on a non-functional face?
Sometimes it’s just the drafter’s habit. Ask **before** quoting or machining: a tighter Ra than needed costs finishing passes. See [[reading-drawings-gdt]].

## For Michaël to review

- Typical Ra achieved on the shop’s machines (lathe, mill) in finishing.
- The roughness measuring instrument available, if any.

## Sources

- [Sandvik Coromant — Turning formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/turning-formulas-definitions) (theoretical roughness in turning), consulted November 28, 2026.
- [Sandvik Coromant — WMX wiper inserts, brochure C-1040:083 (PDF)](https://theengineer.markallengroup.com/production/content/uploads/2011/11/C-1040-083.pdf): measured Ra 1.62 µm (rε 0.8, fn 0.2, standard insert) versus 0.37 µm with a wiper. Consulted November 28, 2026.
- [ISO 21920-1:2021 — Geometrical product specifications — Surface texture: Profile — Part 1: Indication](https://www.iso.org/standard/72196.html).
- [Noramark — Surface finish chart (Ra and N grades)](https://www.noramark.com/resources/charts/surface-finish-chart/).
