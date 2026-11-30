---
id: fusion-cam
hub: software
group: cam
order: 20
mono: F
nav: Fusion (FAO) | Fusion CAM
kicker: Logiciel · FAO | Software · CAM
level: debutant
schema: HowTo
tags: fusion, fusion 360, autodesk, cam, manufacture, adaptive, plasma, laser, waterjet, post processor, personal use
related: post-processors, feeds-speeds, work-offsets, sheetcam
fr_slug: fusion-fao-debuter
en_slug: fusion-cam-getting-started
fr_title: Débuter en FAO avec Autodesk Fusion : fraisage 2D, découpe plasma et post-traitement
en_title: Getting started with Autodesk Fusion CAM: 2D milling, plasma cutting and posting
fr_desc: Configuration (setup), opérations 2D, Adaptive, profil de découpe plasma ou laser, simulation et post-processeur dans l’espace Fabrication de Fusion, plus les limites réelles de la licence Usage personnel.
en_desc: Setup, 2D operations, Adaptive, plasma or laser profiling, simulation and post processing in Fusion’s Manufacture workspace, plus the real limits of the Personal Use licence.
reviewed: 2026-11-28
---
=== fr
Autodesk Fusion réunit CAO et FAO dans un même fichier : la pièce modélisée est usinée dans l’espace **Fabrication** (*Manufacture*), et toute modification du modèle se propage aux parcours après régénération. Autodesk l’offre en licence gratuite limitée (Usage personnel) et en abonnement commercial. Ce guide couvre les limites de la licence Usage personnel, la démarche de fraisage 2D, le profilage plasma, laser et jet d’eau avec un exemple de compensation du kerf, et les posts.

## Module 1 — Licences : ce que l’Usage personnel ne fait pas

| Fonction | Usage personnel | Commercial |
|---|---|---|
| Fraisage 2,5 et 3 axes, tournage, fabrication (profilage) | Oui | Oui |
| Déplacements rapides (G0) | **Liaisons à l’avance de coupe au maximum** | Oui |
| Changement d’outil automatique | Non (un post par outil) | Oui |
| Palpage, 3+2, 4 et 5 axes | Non | Selon l’abonnement et les extensions |
| Documents modifiables actifs | 10 | Illimité |
| Usage | Non commercial, revenus de moins de 1 000 $ US par an | Commercial |

> [!WARN] Autodesk réserve l’Usage personnel aux projets non commerciaux faits à domicile, par des personnes qui génèrent moins de 1 000 $ US par an, et l’exclut de l’emploi principal et des entreprises. Un atelier qui facture des pièces a besoin d’un abonnement commercial.

> [!EXAMPLE] **Un travail à trois outils en Usage personnel.**
> - Surfaçage (T1), évidement (T2), perçage (T3) : le post refuse plusieurs outils dans un même fichier.
> - Résultat : **trois fichiers** à charger l’un après l’autre, avec changement d’outil et remise à zéro de la longueur à la main entre chacun.

## Module 2 — Démarche de fraisage 2D

1. Ouvrir l’espace **Fabrication**, onglet Fraisage.
2. Créer une **configuration** (*Setup*) : orientation du système de coordonnées de travail (WCS), origine (coin ou centre du brut, voir [[work-offsets]]), type et taille du brut.
3. Choisir ou créer les outils dans la **bibliothèque d’outils** ; renseigner diamètre, longueur de sortie, nombre de dents et vitesses (voir [[feeds-speeds]]).
4. Ajouter les opérations : **Surfaçage**, **2D Adaptive** (évidement à engagement constant), **2D Contour**, **Perçage**.
5. Régler dans chaque opération : hauteurs (dégagement, retrait, haut, bas), passes, surépaisseur, entrées et sorties.
6. **Simuler** avec le brut et le porte-outil réel ; vérifier collisions et matière restante.
7. **Post-traiter** : choisir le post de la machine, la sortie et le programme ; relire l’en-tête du G-code.

## Module 3 — Découpe plasma, laser et jet d’eau

Fusion traite ces procédés comme du profilage 2D :

- Outil de type plasma, laser ou jet d’eau, avec **largeur de saignée** (kerf), hauteurs de perçage et de coupe, délai de perçage.
- Opération **Profil 2D** de découpe : sélection des contours, côté de compensation, entrées et sorties, mode de compensation (dans l’ordinateur : Fusion décale le parcours ; dans la commande : G41/G42 sur la machine).
- Pour les tables Langmuir, utilisez les posts publiés par le fabricant afin que le contrôle de hauteur fonctionne (voir [[firecontrol]]).

> [!EXAMPLE] **Carré de 100 mm, kerf de 1,5 mm** (valeurs d’illustration).
> - Compensation « dans l’ordinateur » : parcours décalé de 1,5 ÷ 2 = 0,75 mm vers l’extérieur ; pièce à **100 mm**.
> - Sans compensation : la saignée mange 0,75 mm de chaque côté ; pièce à 100 − 1,5 = **98,5 mm**.
> - Compensation cumulée (ordinateur **et** commande en G41) : décalage double ; pièce à environ 100 + 1,5 = **101,5 mm**.
> Ne cumulez jamais les deux. Voir [[kerf]].

## Module 4 — Post-processeurs

La **bibliothèque de post-processeurs** d’Autodesk propose des posts génériques et par fabricant (Haas, Fanuc, Mach, LinuxCNC, grbl, plasma…). Un post modifié se met dans un dossier personnel pour survivre aux mises à jour. Voir [[post-processors]].

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Origine du WCS différente de celle réglée sur la machine | Usinage au mauvais endroit | Documenter l’origine dans la feuille de configuration |
| Hauteurs référencées au modèle au lieu du brut | Passes dans le vide ou trop profondes | Revoir les hauteurs « Haut » et « Bas » |
| Rapides lents en Usage personnel pris pour un bogue | Temps perdu à chercher | C’est une limite de licence |
| Post générique sur une commande spécifique | Codes mal interprétés | Post du fabricant, test à vide |
| Kerf compensé deux fois | Pièce trop grande d’un kerf | Un seul mode de compensation |

## Liste de vérification avant le premier usinage

- [ ] Brut et origine identiques au montage réel
- [ ] Outils mesurés, numéros d’outil cohérents avec la machine
- [ ] Simulation sans collision
- [ ] Bon post, unités vérifiées (G20/G21)
- [ ] Premier passage en l’air ou avec un Z décalé

## FAQ

### Fusion peut-il imbriquer des pièces de tôle ?
Fusion propose une fonction d’imbrication (*Arrange*) et une extension d’imbrication avancée selon l’abonnement. Pour un atelier plasma, comparez avec la solution intégrée à SheetCam (voir [[nesting]]).

### Le 3+2 et le palpage sont-ils possibles ?
Pas en Usage personnel : Autodesk les réserve aux abonnements payants (voir [[probing]]).

## À valider en atelier (Michaël)

- Post utilisé sur votre table et réglages de hauteur éprouvés.

## Sources

- [Autodesk — Fusion for personal use (conditions)](https://www.autodesk.com/products/fusion-360/personal) : non commercial, moins de 1 000 $ US par an. Consulté le 28 novembre 2026.
- [Autodesk — Changes to Autodesk Fusion for personal use (limites FAO)](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Fusion-360-Free-License-Changes.html), consulté le 28 novembre 2026.
- [Product Design Online — The Fusion 360 personal use license is changing](https://productdesignonline.com/tips-and-tricks/the-fusion-360-personal-use-license-is-changing-september-2020/), consulté le 28 novembre 2026.
- [Autodesk — Changes to Fusion for personal use](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Fusion-360-Free-License-Changes.html) : rapides, changements d’outil, palpage, 3+2, 10 documents actifs. Consulté le 28 novembre 2026.
- [Autodesk — Fusion post library](https://cam.autodesk.com/hsmposts), consulté le 28 novembre 2026.
- [Autodesk Fusion — Aide en ligne](https://help.autodesk.com/view/fusion360/ENU/), consulté le 28 novembre 2026.

=== en
Autodesk Fusion combines CAD and CAM in one file: the modelled part is machined in the **Manufacture** workspace, and any model change flows to the toolpaths after regeneration. Autodesk offers it as a limited free licence (personal use) and as a commercial subscription. This guide covers the personal-use licence limits, the 2D milling routine, plasma, laser and waterjet profiling with a kerf-compensation example, and posts.

## Module 1 — Licences: what personal use doesn’t do

| Feature | Personal use | Commercial |
|---|---|---|
| 2.5- and 3-axis milling, turning, fabrication (profiling) | Yes | Yes |
| Rapid moves (G0) | **Linking moves at cutting feed at most** | Yes |
| Automatic tool change | No (one post per tool) | Yes |
| Probing, 3+2, 4- and 5-axis | No | Depending on subscription and extensions |
| Active editable documents | 10 | Unlimited |
| Use | Non-commercial, under US$1,000 a year in revenue | Commercial |

> [!WARN] Autodesk restricts personal use to home-based, non-commercial projects by individuals generating under US$1,000 a year, and excludes primary employment and company environments. A shop that bills for parts needs a commercial subscription.

> [!EXAMPLE] **A three-tool job under personal use.**
> - Facing (T1), pocketing (T2), drilling (T3): the post refuses several tools in one file.
> - Result: **three files** loaded one after another, with a manual tool change and length reset between each.

## Module 2 — 2D milling routine

1. Open the **Manufacture** workspace, Milling tab.
2. Create a **Setup**: work coordinate system (WCS) orientation, origin (stock corner or centre, see [[work-offsets]]), stock type and size.
3. Pick or create tools in the **tool library**; fill in diameter, stick-out, flute count and speeds (see [[feeds-speeds]]).
4. Add operations: **Face**, **2D Adaptive** (constant-engagement clearing), **2D Contour**, **Drill**.
5. In each operation set: heights (clearance, retract, top, bottom), passes, stock to leave, lead-ins and lead-outs.
6. **Simulate** with stock and the real holder; check collisions and rest material.
7. **Post process**: choose the machine’s post, output and program number; read the G-code header.

## Module 3 — Plasma, laser and waterjet cutting

Fusion treats these processes as 2D profiling:

- Plasma, laser or waterjet tool type, with **kerf width**, pierce and cut heights, pierce delay.
- **2D Profile** cutting operation: contour selection, compensation side, lead-ins and lead-outs, compensation mode (in computer: Fusion offsets the path; in control: G41/G42 on the machine).
- For Langmuir tables, use the builder’s published posts so torch height control works (see [[firecontrol]]).

> [!EXAMPLE] **100 mm square, 1.5 mm kerf** (illustrative values).
> - “In computer” compensation: path offset 1.5 ÷ 2 = 0.75 mm outward; part at **100 mm**.
> - No compensation: the kerf eats 0.75 mm per side; part at 100 − 1.5 = **98.5 mm**.
> - Double compensation (computer **and** control G41): double offset; part at about 100 + 1.5 = **101.5 mm**.
> Never stack the two. See [[kerf]].

## Module 4 — Post-processors

Autodesk’s **post library** offers generic and builder-specific posts (Haas, Fanuc, Mach, LinuxCNC, grbl, plasma…). Keep an edited post in a personal folder so it survives updates. See [[post-processors]].

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| WCS origin differs from the machine’s | Cutting in the wrong place | Document the origin on the setup sheet |
| Heights referenced to the model instead of stock | Air cuts or too-deep passes | Review “Top” and “Bottom” heights |
| Slow personal-use rapids taken for a bug | Time wasted troubleshooting | It’s a licence limit |
| Generic post on a specific control | Codes misread | Builder’s post, dry run |
| Kerf compensated twice | Part one kerf too big | One compensation mode only |

## Pre-first-cut checklist

- [ ] Stock and origin match the real setup
- [ ] Tools measured, tool numbers consistent with the machine
- [ ] Collision-free simulation
- [ ] Right post, units checked (G20/G21)
- [ ] First run in the air or with Z offset raised

## FAQ

### Can Fusion nest sheet-metal parts?
Fusion offers an *Arrange* nesting function and an advanced nesting extension depending on subscription. For a plasma shop, compare with SheetCam’s built-in nesting (see [[nesting]]).

### Are 3+2 and probing available?
Not under personal use: Autodesk reserves them for paid subscriptions (see [[probing]]).

## For Michaël to review

- Post used on your table and proven height settings.

## Sources

- [Autodesk — Fusion for personal use (terms)](https://www.autodesk.com/products/fusion-360/personal): non-commercial, under US$1,000 a year. Consulted November 28, 2026.
- [Autodesk — Changes to Autodesk Fusion for personal use (CAM limits)](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Fusion-360-Free-License-Changes.html), consulted November 28, 2026.
- [Product Design Online — The Fusion 360 personal use license is changing](https://productdesignonline.com/tips-and-tricks/the-fusion-360-personal-use-license-is-changing-september-2020/), consulted November 28, 2026.
- [Autodesk — Changes to Fusion for personal use](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Fusion-360-Free-License-Changes.html): rapids, tool changes, probing, 3+2, 10 active documents. Consulted November 28, 2026.
- [Autodesk — Fusion post library](https://cam.autodesk.com/hsmposts), consulted November 28, 2026.
- [Autodesk Fusion — Online help](https://help.autodesk.com/view/fusion360/ENU/), consulted November 28, 2026.
