---
id: nesting
hub: fundamentals
order: 22
nav: Imbrication | Nesting
kicker: Fondamentaux · tôlerie | Fundamentals · sheet metal
level: intermediaire
schema: HowTo
tags: nesting, plasma, laser, waterjet, sheetcam, pronest, yield, remnant, common line
related: sheetcam, pronest, kerf, materials-grades
prices: yes
fr_slug: imbrication
en_slug: nesting
fr_title: Imbrication : placer plus de pièces par tôle sans risquer la coupe
en_title: Nesting: more parts per sheet without risking the cut
fr_desc: Espacement, marge de bord, rotation, chutes réutilisables, coupe en ligne commune et ordre de coupe : la méthode pour mieux utiliser chaque tôle, en SheetCam, ProNest ou autre.
en_desc: Spacing, edge margin, rotation, reusable remnants, common-line cutting and cut order: the method to use every sheet better, in SheetCam, ProNest or another CAM.
reviewed: 2026-11-28
---
=== fr
L’imbrication (*nesting*) place les pièces sur la tôle pour minimiser la chute. Chaque point de rendement réduit directement le coût matière de chaque pièce (voir [[quoting]]). Mais une imbrication trop serrée fait bouger les pièces, surchauffe la tôle et ruine la qualité. Ce guide donne les paramètres qui comptent, la démarche, le calcul honnête du rendement avec un exemple chiffré, la coupe en ligne commune et les pièces qui basculent.

## Module 1 — Les paramètres qui comptent

| Paramètre | Pourquoi | Comment le fixer |
|---|---|---|
| Espacement entre pièces | Laisser passer entrées, kerf et chaleur | Au moins l’espace nécessaire aux entrées (voir [[lead-ins-pierce]]) ; plus en tôle épaisse |
| Marge de bord | Bord de tôle rarement droit, souvent abîmé | Mesurer vos tôles ; prévoir pinces ou butées |
| Rotation permise | Mieux remplir | Respecter le sens de laminage si la pièce est pliée ou visible |
| Pièces dans les trous | Utiliser l’intérieur des grandes découpes | Activer si le FAO le permet, en vérifiant l’ordre |
| Ordre de coupe | Pièce qui bouge, accumulation de chaleur | Intérieurs d’abord, répartir la chaleur sur la tôle |

## Module 2 — Démarche pas à pas

1. **Préparer les pièces** avec leurs opérations complètes (kerf, entrées) : SheetCam, par exemple, imbrique à partir des parcours existants (voir [[sheetcam]] et [[kerf]]).
2. **Définir la tôle réelle** : dimensions mesurées, marge de bord, zones abîmées.
3. **Définir les quantités** et les priorités (pièces urgentes d’abord).
4. **Choisir les rotations** : libres, par 90°, ou bloquées (sens de grain, brossage).
5. **Lancer l’imbrication automatique**, comparer les variantes (rendement, longueur des déplacements).
6. **Corriger à la main** : déplacer une pièce isolée, ajouter des petites pièces dans les vides.
7. **Vérifier l’ordre** de coupe et la répartition de la chaleur.
8. **Enregistrer la chute** réutilisable (dimensions, grade, épaisseur) pour le prochain travail.

## Module 3 — Rendement : le calculer honnêtement

> [!FORMULA]
> - Pièces par rangée = arrondi inférieur de (longueur − 2 × marge + espacement) ÷ (pièce + espacement)
> - Rendement = surface des pièces ÷ surface de tôle **consommée**
> - Une chute vraiment réutilisée se retire de la surface consommée ; sinon, elle compte comme perte.

> [!EXAMPLE] **Plaques de 290 × 200 mm sur une tôle 4 × 8 pi (1 219 × 2 438 mm), marge de 10 mm** (valeurs d’illustration).
> - Espacement 10 mm : (2 438 − 20 + 10) ÷ 300 = 8,09 → **8** sur la longueur ; (1 219 − 20 + 10) ÷ 210 = 5,76 → **5** sur la largeur ; **40 pièces**.
> - Espacement 15 mm : (2 438 − 20 + 15) ÷ 305 = 7,98 → **7** ; 7 × 5 = **35 pièces**. Cinq millimètres de plus coûtent cinq pièces.
> - Rendement à 40 pièces : 40 × 0,058 m² = 2,32 m² sur 2,97 m², soit **78 %**.
> - Il reste une bande de 1 219 − (5 × 200 + 4 × 10 + 20) = 159 mm × 2 438 mm ≈ 0,39 m². Si elle est étiquetée et réutilisée : 2,32 ÷ (2,97 − 0,39) ≈ **90 %**.

Croisez avec le prix de la tôle : le [comparateur de prix](/prix/) donne le $/pi² publié par épaisseur et grade.

## Module 4 — Coupe en ligne commune

Deux pièces rectangulaires peuvent partager une coupe : un seul passage sépare les deux. Gain de temps et de matière, mais :

- le kerf doit être exactement compensé, sinon les deux pièces sont fausses ;
- en plasma, les deux côtés de la saignée ne sont pas identiques (un côté plus biseauté) ;
- les pièces peuvent basculer en fin de coupe.

ProNest et les FAO laser de production gèrent la ligne commune (voir [[pronest]]) ; en plasma léger, testez avant d’en faire une habitude.

## Module 5 — Pièces qui basculent

Petites pièces sur une table à lattes : elles tombent ou basculent et accrochent la torche. Solutions : micro-attaches (*tabs*), ordre de coupe, regrouper les petites pièces au-dessus des lattes, ou laisser un pont de matière.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Imbriquer sans les entrées | Entrées qui débordent dans la pièce voisine | Opérations complètes avant imbrication |
| Espacement trop serré en tôle épaisse | Chaleur, déformation, scories | Espacement selon l’épaisseur |
| Espacement trop large « par sécurité » | Pièces perdues sur chaque tôle | Calculer le nombre de pièces |
| Rotation libre sur des pièces brossées ou pliées | Grain ou pli dans le mauvais sens | Bloquer la rotation |
| Oublier les zones de pinces ou de butées | Collision ou pièce incomplète | Marge de bord mesurée |

## Liste de vérification

- [ ] Opérations complètes avant imbrication
- [ ] Dimensions et marge de la tôle réelle
- [ ] Rotations compatibles avec grain et pliage
- [ ] Ordre de coupe : intérieurs d’abord, chaleur répartie
- [ ] Chute réutilisable enregistrée

## FAQ

### L’imbrication automatique fait-elle mieux qu’un humain ?
Elle essaie beaucoup plus de variantes qu’on ne peut le faire à la main, ce qui aide surtout avec de nombreuses pièces différentes. Sur quelques pièces simples, un placement manuel peut faire aussi bien : comparez le rendement des deux, puis corrigez à la main.

### Faut-il un logiciel dédié ?
Pour un atelier plasma léger, l’imbrication de SheetCam peut suffire. Pour la production multi-tôles, avec inventaire de chutes, rapports de coût et ligne commune, des logiciels comme ProNest sont conçus pour ça.

## À valider en atelier (Michaël)

- L’espacement et la marge de bord que vous utilisez par épaisseur.
- Votre gestion des chutes (étiquetage, rangement).

## Sources

- [SheetCam LLC — Support Manuals (Auto Nesting Quick Start)](https://sheetcamshop.myshopify.com/pages/support), consulté le 28 novembre 2026.
- [Hypertherm — ProNest nesting software comparison](https://www.hypertherm.com/solutions/about-our-products/pronest-nesting-software/nesting-software-comparison/), consulté le 28 novembre 2026.

=== en
Nesting places parts on the sheet to minimize scrap. Every point of yield directly lowers the material cost of each part (see [[quoting]]). But nesting too tight makes parts move, overheats the sheet and ruins quality. This guide covers the parameters that matter, the routine, honest yield math with a worked example, common-line cutting and tipping parts.

## Module 1 — The parameters that matter

| Parameter | Why | How to set it |
|---|---|---|
| Part spacing | Room for lead-ins, kerf and heat | At least the room the lead-ins need (see [[lead-ins-pierce]]); more on thick plate |
| Edge margin | Sheet edges are rarely straight, often damaged | Measure your sheets; allow for clamps or stops |
| Allowed rotation | Better fill | Respect rolling direction if the part is bent or visible |
| Parts in holes | Use the inside of large cutouts | Turn on if CAM allows, checking cut order |
| Cut order | Moving parts, heat build-up | Inside features first, spread heat across the sheet |

## Module 2 — Step-by-step routine

1. **Prepare parts** with complete operations (kerf, lead-ins): SheetCam, for example, nests from existing toolpaths (see [[sheetcam]] and [[kerf]]).
2. **Define the real sheet**: measured size, edge margin, damaged areas.
3. **Set quantities** and priorities (urgent parts first).
4. **Choose rotations**: free, 90° steps, or locked (grain, brushed finish).
5. **Run auto-nesting**, compare variants (yield, travel length).
6. **Adjust by hand**: move an isolated part, drop small parts into gaps.
7. **Check cut order** and heat distribution.
8. **Record the reusable remnant** (size, grade, thickness) for the next job.

## Module 3 — Yield: computing it honestly

> [!FORMULA]
> - Parts per row = round down (length − 2 × margin + spacing) ÷ (part + spacing)
> - Yield = part area ÷ sheet area **consumed**
> - A remnant that is really reused is subtracted from consumed area; otherwise it counts as loss.

> [!EXAMPLE] **290 × 200 mm plates on a 4 × 8 ft sheet (1,219 × 2,438 mm), 10 mm margin** (illustrative values).
> - 10 mm spacing: (2,438 − 20 + 10) ÷ 300 = 8.09 → **8** along the length; (1,219 − 20 + 10) ÷ 210 = 5.76 → **5** across; **40 parts**.
> - 15 mm spacing: (2,438 − 20 + 15) ÷ 305 = 7.98 → **7**; 7 × 5 = **35 parts**. Five more millimetres cost five parts.
> - Yield at 40 parts: 40 × 0.058 m² = 2.32 m² out of 2.97 m², or **78%**.
> - A strip of 1,219 − (5 × 200 + 4 × 10 + 20) = 159 mm × 2,438 mm ≈ 0.39 m² is left. If it is labelled and reused: 2.32 ÷ (2.97 − 0.39) ≈ **90%**.

Combine with the sheet price: the [price tool](/en/sheet-prices/) gives the published $/sq ft by thickness and grade.

## Module 4 — Common-line cutting

Two rectangular parts can share a cut: one pass separates both. It saves time and material, but:

- kerf must be compensated exactly, or both parts are wrong;
- in plasma, the two sides of the kerf aren’t identical (one side more bevelled);
- parts can tip at the end of the cut.

ProNest and production laser CAM handle common line (see [[pronest]]); on light plasma, test before making it a habit.

## Module 5 — Tipping parts

Small parts on a slat table fall or tip and catch the torch. Fixes: micro-tabs, cut order, grouping small parts over slats, or leaving a material bridge.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Nesting without lead-ins | Lead-ins run into the next part | Complete operations before nesting |
| Spacing too tight on thick plate | Heat, distortion, dross | Spacing by thickness |
| Spacing too wide “to be safe” | Parts lost on every sheet | Compute the part count |
| Free rotation on brushed or bent parts | Grain or bend in the wrong direction | Lock rotation |
| Forgetting clamp or stop zones | Collision or incomplete part | Measured edge margin |

## Checklist

- [ ] Complete operations before nesting
- [ ] Real sheet size and margin
- [ ] Rotations compatible with grain and bending
- [ ] Cut order: inside first, heat spread out
- [ ] Reusable remnant recorded

## FAQ

### Does auto-nesting beat a human?
It tries far more variants than you can by hand, which helps most with many different parts. On a few simple parts, manual placement can do as well: compare the yield of both, then adjust by hand.

### Do you need dedicated software?
For a light plasma shop, SheetCam’s nesting can be enough. For multi-sheet production with remnant inventory, cost reports and common line, software like ProNest is built for it.

## For Michaël to review

- The spacing and edge margin you use by thickness.
- How you manage remnants (labelling, storage).

## Sources

- [SheetCam LLC — Support Manuals (Auto Nesting Quick Start)](https://sheetcamshop.myshopify.com/pages/support), consulted November 28, 2026.
- [Hypertherm — ProNest nesting software comparison](https://www.hypertherm.com/solutions/about-our-products/pronest-nesting-software/nesting-software-comparison/), consulted November 28, 2026.
