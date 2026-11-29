---
id: steel-1018-hr-cr
hub: materials
order: 12
nav: 1018 étiré à froid vs laminé à chaud | 1018 cold-drawn vs hot-rolled
kicker: Matériaux · acier au carbone | Materials · carbon steel
level: debutant
schema: Article
prices: yes
tags: 1018, 1020, a36, cold drawn, cold finished, hot rolled, crs, hrs, residual stress, distortion, keyway, carburizing, case hardening, machining, bar stock
related: mild-steel, free-machining-12l14, alloy-4140-4340, tolerances
fr_slug: acier-1018-etire-froid-vs-lamine-chaud
en_slug: 1018-cold-drawn-vs-hot-rolled
fr_title: Acier 1018 étiré à froid vs laminé à chaud (et A36) : tolérances, contraintes et usinage
en_title: 1018 cold-drawn vs hot-rolled (and A36): tolerances, residual stress and machining
fr_desc: Barre 1018 étirée à froid (CRS) ou laminée à chaud (HRS), ou A36 : fini, tolérances, résistance, contraintes résiduelles qui font gauchir les pièces usinées d’un seul côté, cémentation et soudage.
en_desc: 1018 cold-drawn (CRS) or hot-rolled (HRS) bar, or A36: finish, tolerances, strength, residual stresses that bow parts machined on one side, case hardening and welding.
reviewed: 2026-11-28
---
=== fr
Le **1018** (SAE/AISI, 0,15 à 0,20 % de carbone) est l’acier à barre le plus courant en usinage. Il se vend surtout **étiré à froid** (*cold drawn / cold finished*, « CRS ») et parfois **laminé à chaud** (« HRS »). L’**A36** est une norme de construction définie par une limite élastique minimale : on le trouve en plaques et profilés laminés à chaud. Les trois se ressemblent chimiquement, mais pas à l’usinage, et l’étiré à froid cache des contraintes qui font gauchir les pièces. Ce guide compare les trois, explique ce piège et comment l’éviter, puis couvre usinage, soudage, cémentation et commande.

## Module 1 — Comparatif

| Critère | 1018 étiré à froid | 1018 laminé à chaud | A36 laminé à chaud |
|---|---|---|---|
| Défini par | Composition (SAE J403), barre ASTM A108 | Composition, barre ASTM A576 | Propriétés mécaniques minimales (ASTM A36) |
| Surface | Lisse, propre | Calamine | Calamine |
| Tolérances dimensionnelles | Serrées (barre prête à l’emploi) | Larges | Larges |
| Limite élastique typique | ~370 MPa (54 ksi) | ~220 MPa (32 ksi) | 250 MPa (36 ksi) **minimum** |
| Résistance à la traction typique | ~440 MPa | ~400 MPa | 400–550 MPa |
| Allongement typique | ~15 % | ~25 % | 20–23 % |
| Contraintes résiduelles | **Élevées** | Faibles | Faibles |
| Usages | Arbres, goupilles, entretoises, pièces usinées | Pièces très usinées, soudées | Plaques, structures, mécano-soudure |

> [!NOTE] Valeurs typiques publiées par Noramark, pas des minimums garantis (sauf le minimum de la norme A36). Le 1018 n’a pas de propriétés mécaniques garanties à moins qu’une spécification de produit ne les impose : vérifiez le certificat d’usine.

## Module 2 — Le piège : les contraintes de l’étirage à froid

L’étirage laisse des **contraintes internes**. Quand on enlève de la matière **d’un seul côté** (rainure de clavette, poche, surfaçage dissymétrique), l’équilibre se rompt et la barre se **cintre**.

Solutions courantes :

1. Ébaucher des deux côtés en alternance, desserrer, laisser la pièce se relâcher, puis finir.
2. **Détendre** thermiquement après l’ébauche (Noramark indique 540 à 650 °C) si la pièce doit rester droite.
3. Usiner symétriquement quand c’est possible.
4. Choisir du **laminé à chaud**, de l’**A36** ou de la barre détendue ou rectifiée pour les pièces très évidées.

> [!TIP] Desserrer l’étau entre l’ébauche et la finition laisse la pièce prendre sa forme libre ; on la resserre ensuite légèrement pour finir.

## Module 3 — Les chiffres qui comptent

> [!EXAMPLE] **Poids d’une barre ronde de 1 po (25,4 mm) sur 1 m.**
> - Section : π × 12,7² ≈ **506,7 mm²**.
> - Volume : 506,7 × 1 000 ≈ 506 700 mm³ = **506,7 cm³**.
> - Masse : 506,7 × 7,87 g/cm³ ≈ **3,99 kg/m**.

> [!EXAMPLE] **Soudure sur du 1018 étiré.** La zone affectée thermiquement revient à peu près aux valeurs du laminé à chaud : de ~370 à ~220 MPa de limite élastique, soit environ **40 % de moins** (220 ÷ 370 ≈ 0,59). Une pièce dimensionnée sur la résistance de l’étiré ne la garde pas près de la soudure.

## Module 4 — Usinage

- Le 1018 s’usine correctement mais il est un peu **collant** : copeaux filants et fini moins beau qu’en 12L14 ou 1045. Outils affûtés, angle de coupe positif, brise-copeaux et avance suffisante aident. Le décolletage en série préfère les aciers resulfurés (voir [[free-machining-12l14]]).
- Indices d’usinabilité publiés : environ 70 % sur la base 1212 = 100 (MSCI, AZoM) ; certains tableaux donnent 78 %, mais sur l’ancienne base B1112 = 100.
- L’A36 usiné s’use plus vite les outils (calamine abrasive) et demande souvent une passe pour nettoyer la surface.

## Module 5 — Soudage et cémentation

- Le 1018 et l’A36 se **soudent très bien**, sans préchauffage en épaisseurs courantes (ER70S-6, E7018). Les aciers au plomb ou resulfurés, eux, se soudent mal.
- Le 1018 ne **trempe pas à cœur** : trop peu de carbone.
- C’est un acier de **cémentation** classique : carburation vers 900–925 °C, trempe et revenu, pour une couche de 58–62 HRC sur 0,5 à 1,5 mm au-dessus d’un cœur tenace. Spécifiez la profondeur de couche et la dureté, pas « 1018 trempé ».

## Liste de vérification de commande

- [ ] Grade et état (1018 étiré, 1018 laminé à chaud, A36)
- [ ] Forme et dimension (rond, carré, plat, hexagonal)
- [ ] Tolérance requise (étiré, ou tourné, rectifié et poli)
- [ ] Détente si la pièce sera très évidée
- [ ] Longueur et coupe à longueur par le fournisseur
- [ ] Certificat d’usine si la résistance compte
- [ ] Comparer les prix publiés dans le [[prix]]

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Rainure profonde dans du 1018 étiré sans détente | Arbre cintré | Ébauche symétrique, détente, ou laminé à chaud |
| A36 pour une pièce de précision tournée | Surépaisseur, calamine abrasive | 1018 étiré |
| Supposer que A36 = 1018 | Composition et propriétés non équivalentes | Spécifier le bon grade |
| « 1018 trempé » sur le plan | Dureté non atteinte | Cémentation avec profondeur et dureté |
| Souder du 12L14 à la place du 1018 | Porosités, fissures | Identifier les barres |

## FAQ

### Pourquoi le 1018 étiré est-il plus résistant que le laminé à chaud ?
L’étirage à froid écrouit la barre ; la résistance augmente, la ductilité diminue, et des contraintes internes apparaissent.

### Peut-on tremper le 1018 à cœur ?
Pas efficacement : trop peu de carbone. On le cémente pour durcir la surface, ou on choisit un acier plus chargé en carbone ou allié (1045, 4140 ; voir [[alloy-4140-4340]]).

### Le 1018 est-il de l’« acier doux » ?
Oui, c’est l’un des aciers doux (moins d’environ 0,25 % de carbone). En tôle et en plaque, l’acier doux est plus souvent du 1008, du 1010 ou de l’A36 ; voir [[mild-steel]].

## À valider en atelier (Michaël)

- Vos cas de pièces cintrées et la méthode retenue.
- Recours à la détente thermique chez nous (fournisseur, coût, délai).

## Sources

- [Noramark — A36 vs 1018 steel](https://www.noramark.com/resources/grades/a36-vs-1018/) : définitions, propriétés comparées, choix. Consulté le 28 novembre 2026.
- [Noramark — 1018 steel: properties, machinability, uses](https://www.noramark.com/resources/materials/1018-steel/) : propriétés étiré et laminé à chaud, détente, cémentation, soudage. Consulté le 28 novembre 2026.
- [Metals Service Center Institute — Machinability ratings](https://www.msci.org/topic/machinability-ratings/) : base 1212 = 100.
- [AZoM — AISI 1018 (propriétés étiré à froid, usinabilité)](https://www.azom.com/article.aspx?ArticleID=6115), consulté le 28 novembre 2026.

=== en
**1018** (SAE/AISI, 0.15 to 0.20% carbon) is the most common bar steel in machining. It is sold mostly **cold drawn** (cold finished, “CRS”) and sometimes **hot rolled** (“HRS”). **A36** is a structural specification defined by a minimum yield strength: it comes as hot-rolled plate and shapes. All three are chemically similar but machine differently, and cold-drawn bar hides stresses that make parts warp. This guide compares the three, explains that trap and how to avoid it, then covers machining, welding, case hardening and ordering.

## Module 1 — Comparison

| Criterion | 1018 cold drawn | 1018 hot rolled | A36 hot rolled |
|---|---|---|---|
| Defined by | Chemistry (SAE J403), bar ASTM A108 | Chemistry, bar ASTM A576 | Minimum mechanical properties (ASTM A36) |
| Surface | Smooth, clean | Mill scale | Mill scale |
| Dimensional tolerances | Tight (ready-to-use bar) | Loose | Loose |
| Typical yield | ~370 MPa (54 ksi) | ~220 MPa (32 ksi) | 250 MPa (36 ksi) **minimum** |
| Typical tensile | ~440 MPa | ~400 MPa | 400–550 MPa |
| Typical elongation | ~15% | ~25% | 20–23% |
| Residual stress | **High** | Low | Low |
| Uses | Shafts, pins, spacers, machined parts | Heavily machined or welded parts | Plate, structures, weldments |

> [!NOTE] Typical values published by Noramark, not guaranteed minimums (except the A36 minimum). 1018 has no guaranteed mechanical properties unless a product spec adds them: check the mill cert.

## Module 2 — The trap: cold-drawing stresses

Drawing leaves **internal stresses**. When you remove material **from one side** (keyway, pocket, asymmetric facing), the balance breaks and the bar **bows**.

Common fixes:

1. Rough both sides alternately, unclamp, let the part relax, then finish.
2. **Stress relieve** after roughing (Noramark gives 540 to 650 °C) if the part must stay straight.
3. Machine symmetrically when possible.
4. Choose **hot-rolled**, **A36**, or stress-relieved or ground bar for heavily pocketed parts.

> [!TIP] Loosening the vise between roughing and finishing lets the part take its free shape; then clamp lightly to finish.

## Module 3 — The numbers that matter

> [!EXAMPLE] **Weight of a 1 in (25.4 mm) round bar, 1 m long.**
> - Section: π × 12.7² ≈ **506.7 mm²**.
> - Volume: 506.7 × 1,000 ≈ 506,700 mm³ = **506.7 cm³**.
> - Mass: 506.7 × 7.87 g/cm³ ≈ **3.99 kg/m**.

> [!EXAMPLE] **Welding cold-drawn 1018.** The heat-affected zone returns to roughly hot-rolled values: from ~370 to ~220 MPa yield, about **40% less** (220 ÷ 370 ≈ 0.59). A part sized on cold-drawn strength doesn’t keep it near the weld.

## Module 4 — Machining

- 1018 machines well but is a bit **gummy**: stringy chips and a poorer finish than 12L14 or 1045. Sharp tools, positive rake, chipbreakers and enough feed help. Production screw-machine work prefers resulfurised steels (see [[free-machining-12l14]]).
- Published machinability: about 70% on the 1212 = 100 basis (MSCI, AZoM); some tables give 78%, but on the older B1112 = 100 basis.
- Machining A36 wears tools faster (abrasive scale) and often needs a skim pass to clean the surface.

## Module 5 — Welding and case hardening

- 1018 and A36 **weld very well**, with no preheat in ordinary thicknesses (ER70S-6, E7018). Leaded or resulfurised steels do not.
- 1018 does **not through-harden**: too little carbon.
- It is a classic **carburising** steel: carburise around 900–925 °C, quench and temper, for a 58–62 HRC case 0.5 to 1.5 mm deep over a tough core. Specify case depth and hardness, not “hardened 1018”.

## Ordering checklist

- [ ] Grade and condition (1018 cold drawn, 1018 hot rolled, A36)
- [ ] Shape and size (round, square, flat, hex)
- [ ] Required tolerance (drawn, or turned, ground and polished)
- [ ] Stress relief if the part will be heavily pocketed
- [ ] Length and cut-to-length by the supplier
- [ ] Mill cert if strength matters
- [ ] Compare published prices in the [[prix]]

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Deep keyway in cold-drawn 1018 without stress relief | Bowed shaft | Symmetric roughing, stress relief, or hot rolled |
| A36 for a precision turned part | Extra stock, abrasive scale | Cold-drawn 1018 |
| Assuming A36 = 1018 | Chemistry and properties not equivalent | Specify the right grade |
| “Hardened 1018” on the print | Hardness not reached | Carburising with depth and hardness |
| Welding 12L14 instead of 1018 | Porosity, cracks | Mark bars |

## FAQ

### Why is cold-drawn 1018 stronger than hot rolled?
Cold drawing work-hardens the bar; strength rises, ductility drops, and internal stresses appear.

### Can 1018 be through-hardened?
Not effectively: too little carbon. Carburise it for a hard surface, or choose a higher-carbon or alloy steel (1045, 4140; see [[alloy-4140-4340]]).

### Is 1018 “mild steel”?
Yes, it is one of the mild steels (under about 0.25% carbon). In sheet and plate, mild steel is more often 1008, 1010 or A36; see [[mild-steel]].

## For Michaël to review

- Your bowed-part cases and the method chosen.
- Our use of stress relieving (supplier, cost, lead time).

## Sources

- [Noramark — A36 vs 1018 steel](https://www.noramark.com/resources/grades/a36-vs-1018/): definitions, compared properties, selection. Consulted November 28, 2026.
- [Noramark — 1018 steel: properties, machinability, uses](https://www.noramark.com/resources/materials/1018-steel/): cold-drawn and hot-rolled properties, stress relief, carburising, welding. Consulted November 28, 2026.
- [Metals Service Center Institute — Machinability ratings](https://www.msci.org/topic/machinability-ratings/): 1212 = 100 basis.
- [AZoM — AISI 1018 (cold-drawn properties, machinability)](https://www.azom.com/article.aspx?ArticleID=6115), consulted November 28, 2026.
