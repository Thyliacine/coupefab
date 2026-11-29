---
id: tool-life
hub: shop
order: 40
nav: Durée de vie des outils | Tool life
kicker: Atelier · outillage | Shop · tooling
level: intermediaire
schema: HowTo
tags: tool life, tool wear, flank wear, crater wear, built-up edge, chipping, notch wear, plastic deformation, taylor, cutting speed, insert, end mill, tool management
related: feeds-speeds, milling-troubleshooting, lathe-finish-chatter, inconel
fr_slug: duree-vie-outils-usure
en_slug: tool-life-wear
fr_title: Durée de vie des outils de coupe : lire l’usure, la prolonger et la gérer
en_title: Cutting tool life: reading wear, extending it and managing it
fr_desc: Usure en dépouille, cratère, arête rapportée, écaillage, entaille, déformation plastique : comment reconnaître chaque mode, sa cause et son correctif, le rôle dominant de la vitesse de coupe, et un système simple de suivi en atelier.
en_desc: Flank wear, crater, built-up edge, chipping, notch, plastic deformation: how to recognize each mode, its cause and fix, the dominant role of cutting speed, and a simple shop tracking system.
reviewed: 2026-11-28
---
=== fr
Un outil s’use toujours ; la question est **comment** et **à quelle vitesse**. Selon Sandvik Coromant, l’usure en **dépouille** (*flank wear*), régulière et prévisible, est le mode souhaitable et sert souvent de critère de fin de vie. Tous les autres modes signalent un problème à corriger. Ce guide aide à lire l’usure, chiffre l’effet de la vitesse avec l’équation de Taylor, propose une démarche d’amélioration et un suivi simple.

## Module 1 — Lire l’usure

| Mode | À quoi ça ressemble | Causes typiques | Correctif |
|---|---|---|---|
| Usure en dépouille | Bande d’usure régulière sous l’arête | Usure normale ; trop rapide si vitesse trop élevée | Réduire la vitesse, grade de carbure plus résistant à l’usure |
| Cratère | Creux sur la face de coupe | Diffusion/chimie à haute température (vitesse élevée) | Réduire la vitesse, grade revêtu adapté |
| Arête rapportée (BUE) | Matière soudée sur l’arête | Matière collante (alu, inox, cuivre), vitesse/température trop basses | Augmenter la vitesse, arête plus vive, lubrification |
| Écaillage | Petits éclats sur l’arête | Coupe interrompue, vibrations, arête trop fragile | Grade plus tenace, arête renforcée, rigidité |
| Usure en entaille | Encoche à la profondeur de passe | Écrouissage (inox, superalliages), croûte | Varier la profondeur de passe, angle d’attaque plus faible |
| Déformation plastique | Arête affaissée | Température et effort excessifs | Réduire vitesse/avance, grade plus dur |
| Fissures thermiques | Fissures perpendiculaires à l’arête | Chocs thermiques (arrosage intermittent) | Arrosage continu ou à sec selon la recommandation |

> [!NOTE] Critère de fin de vie courant en essai : usure en dépouille **VB max = 0,3 mm** (c’est celui des essais de l’Université de Lund cités en source). La norme ISO 3685 (essais en tournage) retient pour le carbure une usure moyenne VB = 0,3 mm, ou VB max = 0,6 mm si l’usure est irrégulière. En production, le critère réel est souvent la cote ou le fini.

## Module 2 — Ce qui use le plus : la vitesse

Sandvik Coromant indique que la durée de vie dépend surtout de la **vitesse de coupe**, puis de l’avance, et peu de la profondeur de passe. L’équation de **Taylor** formalise ce lien :

> [!FORMULA] V × Tⁿ = C, donc T₂ = T₁ × (V₁ ÷ V₂)^(1/n)

> [!EXAMPLE] **Durée de vie de 30 min à 200 m/min ; pièce de 2 min de coupe à cette vitesse** (exposant n = 0,25 pris pour l’illustration ; pour le carbure, les valeurs publiées vont d’environ 0,2 à 0,5).
> - À 180 m/min (−10 %) : T = 30 × (200 ÷ 180)⁴ ≈ **46 min** ; coupe de 2,22 min par pièce ; ≈ **20 pièces** par arête au lieu de 15.
> - À 240 m/min (+20 %) : T = 30 × (200 ÷ 240)⁴ ≈ **14 min** ; coupe de 1,67 min ; ≈ **8 pièces** par arête.
> - Gagner 17 % de temps de coupe coûte ici près de la moitié des arêtes. Le bon réglage dépend du coût d’une arête et du temps de changement.

Le modèle de Taylor est utile pour raisonner, mais limité : les modèles plus récents ajoutent l’avance et l’épaisseur de copeau. En pratique, pour gagner de la durée de vie sans perdre de productivité, on **baisse un peu la vitesse et on augmente l’avance** (dans les limites de l’outil et de la finition).

## Module 3 — Démarche d’amélioration

1. **Observer** l’arête usée à la loupe (×10) et identifier le mode.
2. **Corriger la cause** (module 1), un paramètre à la fois.
3. **Mesurer** la durée de vie (pièces, minutes en coupe ou longueur usinée).
4. **Standardiser** : la valeur retenue va dans la bibliothèque d’outils de la FAO et dans la fiche de réglage (voir [[feeds-speeds]]).

## Module 4 — Système de suivi simple

| Donnée | Pourquoi |
|---|---|
| Référence outil + grade de carbure | Comparer les fournisseurs |
| Matière usinée | La durée de vie n’a de sens que par matière |
| Vitesse, avance, profondeur | Reproduire les conditions |
| Pièces ou minutes par arête | Indicateur principal |
| Mode de fin de vie | Détecter les problèmes (écaillage ≠ usure normale) |

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Attendre la casse pour changer l’outil | Pièce rebutée, porte-outil abîmé | Changement planifié selon la durée mesurée |
| Réduire l’avance pour « ménager » l’outil | Frottement, écrouissage, usure plus rapide | Baisser la vitesse plutôt que l’avance |
| Ignorer le faux-rond | Une dent travaille pour toutes | Vérifier au comparateur |
| Changer de grade sans noter les conditions | Comparaison impossible | Fiche de suivi |
| Monter la vitesse de 20 % sans calcul | Durée de vie divisée par deux environ | Estimer avec Taylor, puis mesurer |

## Liste de vérification

- [ ] Montage rigide, porte-à-faux minimal
- [ ] Faux-rond de l’outil vérifié (fraises)
- [ ] Arrosage adapté (ou air pour certaines opérations)
- [ ] Évacuation des copeaux (pas de recoupe)
- [ ] Changement d’outil planifié avant la rupture

## FAQ

### Faut-il toujours arroser ?
Non : certaines opérations de fraisage en carbure tolèrent mieux l’air ou le sec (moins de chocs thermiques). Suivez la recommandation du fabricant de l’outil (voir [[coolant]]).

### Pourquoi une fraise neuve casse-t-elle tout de suite ?
Souvent faux-rond, porte-à-faux, entrée trop brutale ou copeau trop épais ; voir [[milling-troubleshooting]].

## À valider en atelier (Michaël)

- Votre méthode de suivi de durée de vie et vos critères de changement d’outil.

## Sources

- [Sandvik Coromant — Wear on cutting edges](https://www.sandvik.coromant.com/en-us/knowledge/materials/wear-on-cutting-edges), consulté le 28 novembre 2026.
- [Sandvik Coromant — How to improve tool life in turning](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/how-to-improve-tool-life-in-turning), consulté le 28 novembre 2026.
- [Johansson et al. — Assessment of different tool life models (Université de Lund, PDF)](https://lup.lub.lu.se/search/files/61985840/Assessment_of_different_tool_life_models_submitted_manuscript.pdf) : modèle de Taylor et extensions, critère VB max = 0,3 mm. Consulté le 28 novembre 2026.
- [ISO 3685:1993 — Essais de durée de vie des outils de tournage à partie active unique (extrait, PDF)](https://cdn.standards.iteh.ai/samples/9151/fa7bcfc3345a409091210d0fafe0676d/ISO-3685-1993.pdf). Consulté le 28 novembre 2026.
- [MTI — Tool wear and tool life](https://www.mactool.com/atlas/metal-cutting/tool-wear-and-tool-life/) : modes d’usure, exposant n de Taylor (carbure 0,2–0,5), critère ISO 3685 VB 0,3 / 0,6 mm. Consulté le 28 novembre 2026.
- [Sandvik Coromant — Milling troubleshooting](https://www.sandvik.coromant.com/en-gb/knowledge/milling/troubleshooting-milling) : arête rapportée, entaille, fissures thermiques. Consulté le 28 novembre 2026.

=== en
Tools always wear; the question is **how** and **how fast**. Per Sandvik Coromant, **flank wear**, steady and predictable, is the desirable mode and often the end-of-life criterion. Every other mode signals a problem to fix. This guide helps read wear, quantifies the effect of speed with Taylor’s equation, and offers an improvement routine and simple tracking.

## Module 1 — Reading wear

| Mode | What it looks like | Typical causes | Fix |
|---|---|---|---|
| Flank wear | Even wear land under the edge | Normal wear; too fast if speed too high | Lower speed, more wear-resistant grade |
| Crater | Hollow on the rake face | High-temperature diffusion/chemistry (high speed) | Lower speed, suitable coated grade |
| Built-up edge (BUE) | Material welded on the edge | Sticky material (aluminum, stainless, copper), speed/temperature too low | Raise speed, sharper edge, lubrication |
| Chipping | Small chips on the edge | Interrupted cut, vibration, edge too fragile | Tougher grade, reinforced edge, rigidity |
| Notch wear | Notch at depth-of-cut line | Work hardening (stainless, superalloys), scale | Vary depth of cut, smaller entering angle |
| Plastic deformation | Sagging edge | Excessive temperature and force | Lower speed/feed, harder grade |
| Thermal cracks | Cracks perpendicular to the edge | Thermal shock (intermittent coolant) | Continuous coolant or dry per recommendation |

> [!NOTE] Common end-of-life criterion in testing: flank wear **VB max = 0.3 mm** (used in the Lund University tests cited below). ISO 3685 (turning tests) uses, for carbide, an average VB = 0.3 mm, or VB max = 0.6 mm when wear is uneven. In production, the real criterion is often size or finish.

## Module 2 — What wears most: speed

Sandvik Coromant says tool life depends mostly on **cutting speed**, then feed, and little on depth of cut. **Taylor’s** equation formalizes this:

> [!FORMULA] V × Tⁿ = C, so T₂ = T₁ × (V₁ ÷ V₂)^(1/n)

> [!EXAMPLE] **30 min tool life at 200 m/min; part with 2 min of cutting at that speed** (exponent n = 0.25 used for illustration; published values for carbide run from about 0.2 to 0.5).
> - At 180 m/min (−10%): T = 30 × (200 ÷ 180)⁴ ≈ **46 min**; 2.22 min cutting per part; ≈ **20 parts** per edge instead of 15.
> - At 240 m/min (+20%): T = 30 × (200 ÷ 240)⁴ ≈ **14 min**; 1.67 min cutting; ≈ **8 parts** per edge.
> - Saving 17% of cutting time costs nearly half the edges here. The right setting depends on edge cost and change time.

Taylor’s model is useful for reasoning but limited: newer models add feed and chip thickness. In practice, to gain tool life without losing productivity, **lower speed a little and raise feed** (within tool and finish limits).

## Module 3 — Improvement routine

1. **Look** at the worn edge under a loupe (×10) and identify the mode.
2. **Fix the cause** (Module 1), one parameter at a time.
3. **Measure** tool life (parts, minutes in cut or length machined).
4. **Standardize**: the chosen value goes into the CAM tool library and setup sheet (see [[feeds-speeds]]).

## Module 4 — Simple tracking

| Data | Why |
|---|---|
| Tool reference + carbide grade | Compare suppliers |
| Material machined | Tool life only means something per material |
| Speed, feed, depth | Reproduce conditions |
| Parts or minutes per edge | Main indicator |
| End-of-life mode | Spot problems (chipping ≠ normal wear) |

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Waiting for breakage to change the tool | Scrapped part, damaged holder | Planned change based on measured life |
| Lowering feed to “spare” the tool | Rubbing, work hardening, faster wear | Lower speed rather than feed |
| Ignoring runout | One tooth does all the work | Check with an indicator |
| Changing grade without recording conditions | No valid comparison | Tracking sheet |
| Raising speed 20% without a calculation | Tool life roughly halved | Estimate with Taylor, then measure |

## Checklist

- [ ] Rigid setup, minimal overhang
- [ ] Tool runout checked (end mills)
- [ ] Suitable coolant (or air for some operations)
- [ ] Chip evacuation (no recutting)
- [ ] Tool change planned before breakage

## FAQ

### Should you always use coolant?
No: some carbide milling operations do better with air or dry (less thermal shock). Follow the tool maker’s recommendation (see [[coolant]]).

### Why does a new end mill break right away?
Often runout, overhang, too harsh an entry or too thick a chip; see [[milling-troubleshooting]].

## For Michaël to review

- Your tool-life tracking method and tool-change criteria.

## Sources

- [Sandvik Coromant — Wear on cutting edges](https://www.sandvik.coromant.com/en-us/knowledge/materials/wear-on-cutting-edges), consulted November 28, 2026.
- [Sandvik Coromant — How to improve tool life in turning](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/how-to-improve-tool-life-in-turning), consulted November 28, 2026.
- [Johansson et al. — Assessment of different tool life models (Lund University, PDF)](https://lup.lub.lu.se/search/files/61985840/Assessment_of_different_tool_life_models_submitted_manuscript.pdf): Taylor model and extensions, VB max = 0.3 mm criterion. Consulted November 28, 2026.
- [ISO 3685:1993 — Tool-life testing with single-point turning tools (sample, PDF)](https://cdn.standards.iteh.ai/samples/9151/fa7bcfc3345a409091210d0fafe0676d/ISO-3685-1993.pdf). Consulted November 28, 2026.
- [MTI — Tool wear and tool life](https://www.mactool.com/atlas/metal-cutting/tool-wear-and-tool-life/): wear modes, Taylor exponent n (carbide 0.2–0.5), ISO 3685 VB 0.3 / 0.6 mm criterion. Consulted November 28, 2026.
- [Sandvik Coromant — Milling troubleshooting](https://www.sandvik.coromant.com/en-gb/knowledge/milling/troubleshooting-milling): built-up edge, notch wear, thermal cracks. Consulted November 28, 2026.
