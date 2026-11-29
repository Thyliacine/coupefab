---
id: vectric
hub: software
group: cam
order: 60
mono: Vc
nav: Vectric VCarve / Aspire | Vectric VCarve / Aspire
kicker: Logiciel · FAO routeur | Software · router CAM
level: debutant
schema: HowTo
tags: vectric, vcarve, aspire, cut2d, router, v-carving, signs, tiling, toolpaths, post processor
related: cnc-router, feeds-speeds, ugs-grbl, post-processors
fr_slug: vectric-vcarve-aspire
en_slug: vectric-vcarve-aspire
fr_title: Vectric VCarve et Aspire : choisir l’édition et réussir ses parcours au routeur
en_title: Vectric VCarve and Aspire: picking the edition and getting router toolpaths right
fr_desc: VCarve Desktop, VCarve Pro ou Aspire : ce qui les distingue (taille de travail, 3D), la configuration du travail, les parcours profil, poche et V-carving, et le choix du post pour votre routeur.
en_desc: VCarve Desktop, VCarve Pro or Aspire: what sets them apart (job size, 3D), job setup, profile, pocket and V-carving toolpaths, and choosing the post for your router.
reviewed: 2026-11-28
---
=== fr
Dans les ateliers de routeur (enseigne, ébénisterie, gravure décorative, armoires), les logiciels **Vectric** sont partout : on dessine en 2D, on crée les parcours et on sort le G-code dans le même programme. La gamme compte Cut2D, VCarve et Aspire, chacun en édition Desktop ou Pro selon la taille de la machine (V12.5 au moment d’écrire). Ce guide aide à choisir l’édition, puis suit un travail du début à la fin : configuration du travail, parcours profil, poche et V-carving, ponts, prévisualisation et post.

## Module 1 — Quelle édition

| Produit | Ce qu’il fait | Desktop | Pro |
|---|---|---|---|
| Cut2D | Dessin et parcours 2D (profil, poche, perçage) | Travail jusqu’à 24 × 24 po | Taille illimitée + outils de production |
| VCarve | Cut2D + V-carving, chanfreins, cannelures, moulures, import de modèles 3D | 24 × 24 po | Illimitée + incrustations VCarve |
| Aspire | VCarve Pro + **modélisation 3D** de reliefs | — | Taille illimitée |

Ce que l’édition Pro ajoute selon le tableau de comparaison de Vectric : imbrication en forme réelle, fusion de parcours, modèles de parcours (*templates*), *gadgets*, fiches de réglage, zones interdites, copie en réseau de parcours ; et pour VCarve Pro, les incrustations (*inlays*).

> [!NOTE] Avec Desktop, on peut quand même couper plus grand que 24 × 24 po avec le **pavage** (*tiling*) : le logiciel découpe le travail en sections et on déplace la planche entre les sections. C’est faisable, mais chaque recalage est une occasion d’erreur.

> [!TIP] La bonne question n’est pas « quel logiciel est le meilleur », c’est « quelle est la taille de la table, et la production se fera-t-elle en série ». Table de 24 × 24 po ou moins, hobby ou petites séries : Desktop. Table de 4 × 8 pi, panneaux d’armoires, imbrication : Pro.

## Module 2 — Configurer le travail

1. **Simple ou double face.**
2. **Dimensions et épaisseur** de la planche. Mesurez l’épaisseur au pied à coulisse à plusieurs endroits : le contreplaqué « 3/4 » mesure rarement 19,05 mm.
3. **Origine XY** : coin ou centre. Elle doit être celle que vous prendrez sur la machine.
4. **Zéro Z** : dessus du matériau ou surface de la table. Choisissez une convention et gardez-la.
5. **Unités** (mm ou po) et **position de départ / dégagement** (hauteur sûre).

> [!WARN] Zéro Z « dessus du matériau » dans le logiciel et zéro Z pris sur la table à la machine : chaque passe est décalée de l’épaisseur de la planche. Selon le sens de l’erreur, l’outil coupe dans le vide ou s’enfonce dans la table.

## Module 3 — Les parcours de base

| Parcours | Usage | Réglages clés |
|---|---|---|
| **Profil** | Découper une pièce ou un contour | Intérieur, extérieur ou sur la ligne ; profondeur ; passes ; ponts ; entrée en rampe |
| **Poche** | Évider une zone à fond plat | Outil de dégrossissage, outil de finition, recouvrement |
| **Perçage** | Trous ronds au diamètre de l’outil | Profondeur, pas de débourrage |
| **V-carving** | Lettrage et décoration en V | Angle de l’outil, profondeur plate optionnelle |
| **Chanfrein, cannelure, moulure** (VCarve) | Bords et décors | Profil d’outil |
| **Usinage 3D** | Reliefs (Aspire) ou modèles importés | Dégrossissage puis finition, pas latéral |

> [!KEY] Profil **extérieur** pour garder la pièce, **intérieur** pour garder le trou. Sur la ligne seulement si la largeur de l’outil n’a pas d’importance.

### Ponts (tabs)

Au dernier passage, une pièce libre peut être prise par l’outil et projetée. Les **ponts** laissent de petites attaches de matière que l’on coupe ensuite au couteau ou à la ponceuse.

- Plusieurs ponts par pièce, répartis ; plus sur les pièces légères ou petites.
- Ponts en 3D (triangulaires) pour une coupe plus facile.
- Sur une table à vide efficace, on peut parfois s’en passer ; sur une table à brides, presque jamais.

> [!TIP] Placez les ponts sur des faces droites, pas dans les courbes : on les ponce plus facilement.

## Module 4 — Le V-carving en chiffres

Avec un outil en V, la profondeur dépend de la largeur du trait. Pour un outil d’angle total *a* :

> [!FORMULA] profondeur = (largeur ÷ 2) ÷ tan(*a* ÷ 2)

> [!EXAMPLE] **Lettre de 10 mm de large.**
> - Outil 90° : tan(45°) = 1, profondeur = 5 ÷ 1 = **5,0 mm**.
> - Outil 60° : tan(30°) ≈ 0,577, profondeur = 5 ÷ 0,577 ≈ **8,7 mm**.
> - Dans un contreplaqué de 12 mm, le 60° descend à près des trois quarts de l’épaisseur et peut faire éclater la couche de surface. Avec une **profondeur plate** de 3 mm, Vectric limite la descente et finit le fond avec un outil plat.
> Pour des lettres larges, choisissez un angle plus ouvert ou une profondeur plate.

## Module 5 — Avances, prévisualisation et post

**Avance.** La base des avances au routeur est la charge par dent (*chip load*) :

> [!FORMULA] avance (mm/min) = tr/min × nombre de dents × charge par dent (mm)

Exemple de calcul : 18 000 tr/min × 2 dents × 0,10 mm = 3 600 mm/min. La charge par dent juste dépend de l’outil et de la matière : partez des données du fabricant de l’outil. Voir [[feeds-speeds]].

**Prévisualisation.** Lancez la prévisualisation 3D de tous les parcours avant de sauvegarder. Cherchez : pièces qui ne sont pas détachées, ponts manquants, poche qui traverse, V-carving trop profond.

**Post.** Vectric fournit des posts par marque de machine et par commande (grbl, Mach, LinuxCNC, contrôleurs de fabricants), en mm ou en pouces, avec ou sans changement d’outil automatique. Choisissez celui de **votre** machine et de vos unités. Voir [[post-processors]] et [[ugs-grbl]].

> [!WARN] Un post en pouces sur une machine réglée en millimètres (ou l’inverse) donne une pièce à l’échelle 25,4. Coupez d’abord « dans l’air », Z relevé, si le post est nouveau.

## Module 6 — Série et production (éditions Pro)

- **Imbrication en forme réelle** : place les pièces dans les panneaux pour réduire la chute. Voir [[nesting]].
- **Modèles de parcours** : sauvegardent la séquence d’opérations d’une pièce type pour l’appliquer à une autre géométrie.
- **Fiches de réglage** : imprimées pour l’opérateur, avec les outils et l’origine.
- **Gadgets** : petits programmes qui automatisent des séquences (par exemple, appliquer un modèle à chaque feuille imbriquée et sortir les fichiers).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Zéro Z différent entre logiciel et machine | Coupe dans le vide ou dans la table | Une seule convention, écrite sur la fiche |
| Épaisseur mal mesurée | Ponts trop minces ou pièce non traversée | Mesurer à plusieurs endroits |
| Pas de ponts | Pièce projetée en fin de coupe | Ponts ou bridage par le vide |
| Profil sur la ligne au lieu d’extérieur | Pièce trop petite d’un rayon d’outil | Choisir extérieur ou intérieur |
| V-carving trop profond sur trait large | Éclatement de la surface | Angle plus ouvert ou profondeur plate |
| Mauvais post (unités) | Pièce à l’échelle 25,4 | Vérifier le post, essai à vide |

## Liste de vérification

- [ ] Épaisseur mesurée, entrée dans la configuration du travail
- [ ] Origine XY et zéro Z identiques au réglage machine
- [ ] Profils intérieurs ou extérieurs corrects
- [ ] Ponts en place
- [ ] Prévisualisation 3D vérifiée
- [ ] Post de la machine et unités justes
- [ ] Avances calculées à partir des données de l’outil

## FAQ

### Puis-je passer de Desktop à Pro plus tard ?
Vectric propose des mises à niveau entre éditions et entre produits ; voyez leur page de prix pour les conditions actuelles.

### VCarve ou Aspire ?
VCarve importe et usine des modèles 3D existants. Aspire permet de les **créer** (reliefs sculptés). Si vous ne modélisez pas de reliefs, VCarve suffit.

### Vectric fonctionne-t-il pour le plasma ou le laser ?
Il existe des posts pour certaines tables plasma et certains lasers, mais Vectric est pensé pour le routeur. Pour le plasma, voyez [[sheetcam]] ; pour le laser, [[lightburn]].

## À valider en atelier (Michaël)

- Vos réglages types de ponts et de passes pour le contreplaqué et le MDF.
- Les charges par dent de départ pour vos outils les plus courants.

## Sources

- [Vectric — Comparaison des produits](https://www.vectric.com/compare/), consulté le 28 novembre 2026.
- [Vectric — VCarve (Desktop et Pro, V12.5)](https://www.vectric.com/products/vcarve/), consulté le 28 novembre 2026.
- [Vectric — Aspire](https://www.vectric.com/products/aspire/), consulté le 28 novembre 2026.
- [Vectric — Cut2D](https://www.vectric.com/products/cut2d/), consulté le 28 novembre 2026.
- [Amana Tool — Speed chart, outils droits et plongeants (PDF)](https://www.amanatool.com/pub/media/productattachments/Solid-Carbide-and-Carbide-Tipped-Straight-Plunge-Speed-Chart.pdf) : charge par dent = avance ÷ (tr/min × nombre de dents) (source indépendante). Consulté le 28 novembre 2026.

=== en
In router shops (signs, cabinetry, decorative carving, casework), **Vectric** software is everywhere: you draw in 2D, create toolpaths and output G-code in the same program. The range is Cut2D, VCarve and Aspire, each in a Desktop or Pro edition depending on machine size (V12.5 at the time of writing). This guide helps you pick the edition, then follows a job from start to finish: job setup, profile, pocket and V-carve toolpaths, tabs, preview and post.

## Module 1 — Which edition

| Product | What it does | Desktop | Pro |
|---|---|---|---|
| Cut2D | 2D drawing and toolpaths (profile, pocket, drilling) | Jobs up to 24 × 24 in | Unlimited size + production tools |
| VCarve | Cut2D + V-carving, chamfer, fluting, moulding, 3D model import | 24 × 24 in | Unlimited + VCarve inlays |
| Aspire | VCarve Pro + **3D relief modelling** | — | Unlimited size |

What the Pro edition adds, per Vectric’s comparison table: true shape nesting, merging toolpaths, toolpath templates, gadgets, job setup sheets, keep-out zones, array copy toolpath; and for VCarve Pro, inlays.

> [!NOTE] With Desktop you can still cut larger than 24 × 24 in using **tiling**: the software splits the job into sections and you move the board between sections. It works, but every re-registration is a chance for error.

> [!TIP] The right question is not “which software is best” but “how big is the table, and will it run production”. Table 24 × 24 in or smaller, hobby or small runs: Desktop. 4 × 8 ft table, cabinet panels, nesting: Pro.

## Module 2 — Job setup

1. **Single or double sided.**
2. **Size and thickness** of the board. Measure thickness with calipers in several places: “3/4” plywood is rarely 19.05 mm.
3. **XY origin**: corner or centre. It must match the one you will set on the machine.
4. **Z zero**: material top or table surface. Pick a convention and keep it.
5. **Units** (mm or in) and **home / safe Z**.

> [!WARN] Z zero “material top” in the software and Z zero set on the table at the machine: every pass is offset by the board thickness. Depending on the direction of the error, the tool cuts air or digs into the table.

## Module 3 — Basic toolpaths

| Toolpath | Use | Key settings |
|---|---|---|
| **Profile** | Cut out a part or contour | Inside, outside or on the line; depth; passes; tabs; ramp entry |
| **Pocket** | Clear a flat-bottomed area | Roughing tool, finishing tool, stepover |
| **Drilling** | Round holes at the tool diameter | Depth, peck |
| **V-carve** | Lettering and V decoration | Tool angle, optional flat depth |
| **Chamfer, fluting, moulding** (VCarve) | Edges and decoration | Tool profile |
| **3D machining** | Reliefs (Aspire) or imported models | Rough then finish, stepover |

> [!KEY] **Outside** profile to keep the part, **inside** to keep the hole. On the line only if tool width does not matter.

### Tabs

On the last pass, a free part can be caught by the tool and thrown. **Tabs** leave small bridges of material you cut afterward with a knife or sander.

- Several tabs per part, spread out; more on small or light parts.
- 3D (triangular) tabs for easier removal.
- On a strong vacuum table you can sometimes skip them; on a clamp table, almost never.

> [!TIP] Put tabs on straight faces, not in curves: they sand off more easily.

## Module 4 — V-carving by the numbers

With a V-bit, depth depends on stroke width. For a tool with included angle *a*:

> [!FORMULA] depth = (width ÷ 2) ÷ tan(*a* ÷ 2)

> [!EXAMPLE] **A 10 mm wide letter.**
> - 90° bit: tan(45°) = 1, depth = 5 ÷ 1 = **5.0 mm**.
> - 60° bit: tan(30°) ≈ 0.577, depth = 5 ÷ 0.577 ≈ **8.7 mm**.
> - In 12 mm plywood, the 60° bit goes down nearly three quarters of the thickness and can blow out the face veneer. With a 3 mm **flat depth**, Vectric limits the plunge and finishes the floor with a flat tool.
> For wide letters, choose a wider angle or a flat depth.

## Module 5 — Feeds, preview and post

**Feed.** Router feeds start from chip load:

> [!FORMULA] feed (mm/min) = RPM × number of flutes × chip load (mm)

Worked arithmetic: 18,000 RPM × 2 flutes × 0.10 mm = 3,600 mm/min. The right chip load depends on the tool and material: start from the tool maker’s data. See [[feeds-speeds]].

**Preview.** Run the 3D preview of all toolpaths before saving. Look for: parts not cut free, missing tabs, a pocket that goes through, V-carving too deep.

**Post.** Vectric ships posts by machine brand and control (grbl, Mach, LinuxCNC, makers’ controllers), in mm or inches, with or without automatic tool change. Pick the one for **your** machine and units. See [[post-processors]] and [[ugs-grbl]].

> [!WARN] An inch post on a machine set to millimetres (or the reverse) gives a part scaled by 25.4. Run “in the air”, Z raised, first when the post is new.

## Module 6 — Runs and production (Pro editions)

- **True shape nesting**: places parts on panels to reduce scrap. See [[nesting]].
- **Toolpath templates**: save the sequence of operations of a typical part to apply to other geometry.
- **Setup sheets**: printed for the operator, with tools and origin.
- **Gadgets**: small programs that automate sequences (for example, apply a template to every nested sheet and output the files).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Z zero differs between software and machine | Cutting air or the table | One convention, written on the sheet |
| Thickness mismeasured | Tabs too thin or part not cut through | Measure in several places |
| No tabs | Part thrown on the last pass | Tabs or vacuum hold-down |
| Profile on the line instead of outside | Part undersize by a tool radius | Pick outside or inside |
| V-carve too deep on a wide stroke | Face blow-out | Wider angle or flat depth |
| Wrong post (units) | Part scaled by 25.4 | Check the post, dry run |

## Checklist

- [ ] Thickness measured, entered in job setup
- [ ] XY origin and Z zero match the machine setup
- [ ] Inside or outside profiles correct
- [ ] Tabs in place
- [ ] 3D preview checked
- [ ] Machine post and units correct
- [ ] Feeds calculated from tool data

## FAQ

### Can I move from Desktop to Pro later?
Vectric offers upgrades between editions and products; see their pricing page for current terms.

### VCarve or Aspire?
VCarve imports and machines existing 3D models. Aspire lets you **create** them (sculpted reliefs). If you do not model reliefs, VCarve is enough.

### Does Vectric work for plasma or laser?
There are posts for some plasma tables and some lasers, but Vectric is built for routers. For plasma see [[sheetcam]]; for laser, [[lightburn]].

## For Michaël to review

- Your usual tab and pass settings for plywood and MDF.
- Starting chip loads for your most common tools.

## Sources

- [Vectric — Product comparison](https://www.vectric.com/compare/), consulted November 28, 2026.
- [Vectric — VCarve (Desktop and Pro, V12.5)](https://www.vectric.com/products/vcarve/), consulted November 28, 2026.
- [Vectric — Aspire](https://www.vectric.com/products/aspire/), consulted November 28, 2026.
- [Vectric — Cut2D](https://www.vectric.com/products/cut2d/), consulted November 28, 2026.
- [Amana Tool — Straight and plunge bit speed chart (PDF)](https://www.amanatool.com/pub/media/productattachments/Solid-Carbide-and-Carbide-Tipped-Straight-Plunge-Speed-Chart.pdf): chip load = feed ÷ (RPM × number of flutes) (independent source). Consulted November 28, 2026.
