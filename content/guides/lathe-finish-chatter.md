---
id: lathe-finish-chatter
hub: shop
order: 42
nav: Tournage : fini et vibrations | Turning: finish and chatter
kicker: Atelier · tournage | Shop · turning
level: intermediaire
schema: HowTo
tags: tournage, turning, chatter, vibration, broutage, surface finish, fini de surface, ra, nose radius, rayon de bec, wiper, planeur, overhang, porte-à-faux, boring bar, barre d’alésage, centre height, hauteur de centre
related: cnc-lathe, tool-life, feeds-speeds, tolerances
fr_slug: tournage-fini-surface-vibrations
en_slug: turning-surface-finish-chatter
fr_title: Tournage : obtenir un bon fini et éliminer les vibrations (broutage)
en_title: Turning: getting a good surface finish and eliminating chatter
fr_desc: Rayon de bec, avance et plaquettes planeuses (wiper) pour le fini ; angle d’attaque, profondeur de passe, porte-à-faux et hauteur de centre contre les vibrations ; tableau de diagnostic tiré des recommandations Sandvik Coromant.
en_desc: Nose radius, feed and wiper inserts for finish; entering angle, depth of cut, overhang and centre height against chatter; a diagnosis table based on Sandvik Coromant’s recommendations.
reviewed: 2026-11-28
---
=== fr
Un mauvais fini en tournage vient presque toujours de l’une de deux causes : **la géométrie** (avance trop forte pour le rayon de bec, copeaux qui frottent la pièce, usure) ou **les vibrations** (broutage) dues à un manque de rigidité ou à des efforts radiaux trop élevés. Ce guide aide à distinguer les deux, chiffre le lien entre avance, rayon et rugosité, donne les porte-à-faux maximaux recommandés pour les barres d’alésage et une démarche de diagnostic dans le bon ordre.

## Module 1 — Fini de surface : avance, rayon de bec et plaquettes planeuses

À rayon de bec égal, **le fini se dégrade vite quand l’avance augmente**. Les plaquettes **planeuses** (*wiper*) lissent la surface et permettent d’avancer plus vite à fini égal, surtout en chariotage et dressage rectilignes.

> [!FORMULA] Ra théorique (µm) ≈ f² ÷ (32 × r) × 1 000 (f en mm/tr, r en mm). Inversement : f ≈ √(Ra × 32 × r ÷ 1 000).

Tableau Sandvik Coromant (valeurs théoriques pour les rayons standard, mesurées dans un acier faiblement allié pour les planeuses) :

| Avance (mm/tr) | Standard r 0,8 mm — Ra (µm) | Planeuse r 0,8 mm — Ra (µm) |
|---|---|---|
| 0,15 | 0,70 | 0,25 |
| 0,20 | 1,25 | 0,35 |
| 0,30 | 3,23 | 0,55 |
| 0,40 | 5,75 | 0,70 |

La formule simple donne des valeurs du même ordre (1,56 µm à 0,20 mm/tr) ; les tableaux des fabricants diffèrent selon la méthode de calcul.

> [!EXAMPLE] **Viser Ra 0,8 µm avec un rayon de 0,8 mm** (valeurs d’illustration).
> - Plaquette standard : f ≈ √(0,8 × 32 × 0,8 ÷ 1 000) ≈ **0,14 mm/tr**.
> - Planeuse : d’après le tableau Sandvik, environ 0,55 µm à **0,30 mm/tr**.
> - Passer de 0,14 à 0,30 mm/tr divise le temps de finition par environ **2,1** à fini égal ou meilleur.

> [!TIP] Pour améliorer le fini : planeuse ou rayon plus grand, puis réduire l’avance. Mais un grand rayon augmente les efforts radiaux et favorise les vibrations : c’est un compromis.

## Module 2 — Vibrations : causes et correctifs

| Symptôme / cause | Correctif (Sandvik Coromant) |
|---|---|
| Efforts radiaux élevés, surtout en alésage | Angle d’attaque plus grand (KAPR 90°) ; rayon de bec plus petit |
| Profondeur de passe trop faible, la plaquette frotte | Augmenter la profondeur ; prendre une passe plus grande que le rayon de bec |
| Géométrie qui crée de grands efforts | Géométrie positive ; réduire l’avance |
| Porte-à-faux long | Réduire le porte-à-faux ; plus gros diamètre de barre ; barre carbure ou amortie |
| Serrage de la barre insuffisant | Longueur de serrage recommandée : **4 × le diamètre** de la barre |
| Outil mal positionné | Vérifier la hauteur de centre |
| Usure en dépouille excessive | Grade de carbure plus résistant à l’usure ou vitesse réduite |

## Module 3 — Barres d’alésage : porte-à-faux maximal

Porte-à-faux maximal recommandé par Sandvik Coromant, en multiples du diamètre de barre :

| Type de barre | Chariotage | Gorge | Filetage |
|---|---|---|---|
| Acier | 4 × D | 3 × D | 3 × D |
| Carbure | 6 × D | 5 × D | 5 × D |
| Acier amortie | 10 × D | 5 × D | 5 × D |
| Amortie renforcée carbure | 14 × D | 7 × D | 7 × D |

Les autres fabricants donnent des ordres de grandeur voisins pour le chariotage : ISCAR, acier jusqu’à 4 × D, carbure jusqu’à 6–7 × D, antivibratoire jusqu’à 10 × D (14 × D pour ses barres les plus longues) ; Kennametal, acier « environ 3 × D », carbure ou métal lourd jusqu’à 6 × D, amortie 10 × D et plus. Kennametal recommande aussi de serrer la barre sur au moins 4 × D, comme Sandvik.

> [!EXAMPLE] **Alésage de 60 mm de profondeur, barre de 12 mm au maximum** (valeurs d’illustration).
> - Barre acier : 4 × 12 = 48 mm, insuffisant.
> - Barre carbure : 6 × 12 = 72 mm, convient.
> - À porte-à-faux égal, la rigidité d’une barre croît avec la puissance 4 du diamètre : une barre de 16 mm est (16 ÷ 12)⁴ ≈ **3,2 fois** plus rigide qu’une barre de 12 mm. Prenez toujours la plus grosse barre qui entre.

## Module 4 — Démarche de diagnostic

1. **Regarder la surface** : marques régulières et sonores = vibrations ; surface « poilue » ou rayée = copeaux ou usure.
2. **Vérifier l’arête** à la loupe : usure en dépouille, arête rapportée, écaillage (voir [[tool-life]]).
3. **Réduire le porte-à-faux** de l’outil et de la pièce ; ajouter la contre-pointe si la pièce est longue.
4. **Ajuster la géométrie** : profondeur > rayon de bec, angle d’attaque près de 90°, rayon plus petit si ça vibre.
5. **Ajuster les conditions** : avance et vitesse recommandées par le fabricant de plaquettes (voir [[feeds-speeds]] et [[cnc-lathe]]).

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Réduire la profondeur pour « calmer » les vibrations | La plaquette frotte et vibre davantage | Profondeur > rayon de bec |
| Grand rayon de bec en alésage long | Efforts radiaux, broutage | Rayon plus petit, KAPR 90° |
| Barre acier au-delà de 4 × D | Vibrations | Barre carbure ou amortie |
| Ignorer l’usure | Fini qui se dégrade avant la casse | Inspecter l’arête |
| Baisser la vitesse contre une arête rapportée | Arête rapportée aggravée | Augmenter plutôt la vitesse |

## Liste de vérification

- [ ] Hauteur de centre vérifiée
- [ ] Porte-à-faux dans les limites du type de barre ; serrage sur 4 × D
- [ ] Profondeur de passe plus grande que le rayon de bec
- [ ] Avance calculée pour la rugosité visée ; planeuse envisagée
- [ ] Arrosage dirigé sur la zone de coupe en finition

## FAQ

### Pourquoi ça vibre surtout en alésage ?
La barre d’alésage est en porte-à-faux. Plus elle sort, plus elle fléchit. Réduisez le porte-à-faux et choisissez une barre carbure ou amortie pour les grandes longueurs.

### Planeuse partout ?
Elle est conçue surtout pour le chariotage et le dressage rectilignes. Sur des profils complexes, l’effet est moindre.

### Quelle rugosité viser ?
Celle du dessin. Voir [[surface-finish]] et [[tolerances]].

## À valider en atelier (Michaël)

- Plaquettes et grades de carbure qui fonctionnent sur vos tours, par matière.
- Longueurs de barre d’alésage maximales en pratique.

## Sources

- [Sandvik Coromant — Troubleshooting in turning](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/troubleshooting-turning) : causes et correctifs des vibrations et du mauvais fini. Consulté le 28 novembre 2026.
- [Sandvik Coromant — How to achieve good component quality in turning](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/how-to-achieve-good-component-quality-in-turning) : tableau Ra standard/planeuse, profondeur > rayon de bec. Consulté le 28 novembre 2026.
- [Sandvik Coromant — Tool set-up (general turning)](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/tool-set-up) : serrage 4 × D, porte-à-faux maximal par type de barre. Consulté le 28 novembre 2026.
- [ISCAR — Anti-vibration boring bars with exchangeable turning heads (NPA 27/2017)](https://iscar.com/newarticles.aspx/countryid/1/newarticleid/2344) : acier ≤ 4 × D, carbure ≤ 6–7 × D, antivibratoire ≤ 10 × D (jusqu’à 14 × D). Consulté le 28 novembre 2026.
- [Kennametal — Boring bar basics & anti-vibration strategies](https://www.kennametal.com/us/en/resources/blog/metal-cutting/the-basics-of-boring.html) : acier ≈ 3 × D, carbure 6 × D, amortie ≥ 10 × D, serrage ≥ 4 × D. Consulté le 28 novembre 2026.
- [FM Carbide — Turning formula calculator](https://fmcarbide.com/pages/interactive-turning-formula-calculator) : Ra = f² ÷ (32 × r) ; 0,2 mm/tr sur r 0,8 mm → 1,6 µm. Consulté le 28 novembre 2026.
- [Indumor — Turning surface roughness calculator](https://indumor.com/en/calculators/turning-surface-roughness-calculator.php) : Ra ≈ 1000 × f² ÷ (32 × r), 1,56 µm à 0,2 mm/tr et r 0,8 mm. Consulté le 28 novembre 2026.

=== en
Poor turned finish almost always comes from one of two causes: **geometry** (feed too high for the nose radius, chips rubbing the part, wear) or **vibration** (chatter) from lack of rigidity or high radial forces. This guide helps tell them apart, puts numbers on feed, radius and roughness, gives the recommended maximum boring-bar overhangs, and a diagnostic routine in the right order.

## Module 1 — Surface finish: feed, nose radius and wiper inserts

At the same nose radius, **finish degrades quickly as feed rises**. **Wiper** inserts smooth the surface and allow higher feed at the same finish, especially in straight turning and facing.

> [!FORMULA] Theoretical Ra (µm) ≈ f² ÷ (32 × r) × 1,000 (f in mm/rev, r in mm). Conversely: f ≈ √(Ra × 32 × r ÷ 1,000).

Sandvik Coromant table (theoretical values for standard radii, measured in low-alloy steel for wipers):

| Feed (mm/rev) | Standard r 0.8 mm — Ra (µm) | Wiper r 0.8 mm — Ra (µm) |
|---|---|---|
| 0.15 | 0.70 | 0.25 |
| 0.20 | 1.25 | 0.35 |
| 0.30 | 3.23 | 0.55 |
| 0.40 | 5.75 | 0.70 |

The simple formula gives values of the same order (1.56 µm at 0.20 mm/rev); maker tables differ by calculation method.

> [!EXAMPLE] **Targeting Ra 0.8 µm with a 0.8 mm radius** (illustrative values).
> - Standard insert: f ≈ √(0.8 × 32 × 0.8 ÷ 1,000) ≈ **0.14 mm/rev**.
> - Wiper: per Sandvik’s table, about 0.55 µm at **0.30 mm/rev**.
> - Going from 0.14 to 0.30 mm/rev cuts finishing time by about **2.1×** at equal or better finish.

> [!TIP] To improve finish: wiper or larger radius, then lower feed. But a large radius raises radial forces and invites chatter: it’s a trade-off.

## Module 2 — Vibration: causes and fixes

| Symptom / cause | Fix (Sandvik Coromant) |
|---|---|
| High radial forces, especially boring | Larger entering angle (KAPR 90°); smaller nose radius |
| Depth of cut too small, insert rubs | Increase depth; take a cut larger than the nose radius |
| Geometry creating high forces | Positive geometry; lower feed |
| Long overhang | Reduce overhang; larger bar diameter; carbide or damped bar |
| Insufficient bar clamping | Recommended clamping length: **4 × bar diameter** |
| Tool badly positioned | Check centre height |
| Excessive flank wear | More wear-resistant grade or lower speed |

## Module 3 — Boring bars: maximum overhang

Sandvik Coromant’s recommended maximum overhang, in multiples of bar diameter:

| Bar type | Turning | Grooving | Threading |
|---|---|---|---|
| Steel | 4 × D | 3 × D | 3 × D |
| Carbide | 6 × D | 5 × D | 5 × D |
| Steel damped | 10 × D | 5 × D | 5 × D |
| Carbide-reinforced damped | 14 × D | 7 × D | 7 × D |

Other makers give similar orders of magnitude for turning: ISCAR, steel up to 4 × D, carbide up to 6–7 × D, anti-vibration up to 10 × D (14 × D for its longest bars); Kennametal, steel “about 3 × D”, carbide or heavy metal up to 6 × D, damped 10 × D or more. Kennametal also recommends clamping at least 4 × D, as Sandvik does.

> [!EXAMPLE] **60 mm deep bore, 12 mm bar maximum** (illustrative values).
> - Steel bar: 4 × 12 = 48 mm, not enough.
> - Carbide bar: 6 × 12 = 72 mm, fine.
> - At the same overhang, bar stiffness grows with the fourth power of diameter: a 16 mm bar is (16 ÷ 12)⁴ ≈ **3.2 times** stiffer than a 12 mm bar. Always take the biggest bar that fits.

## Module 4 — Diagnostic routine

1. **Look at the surface**: regular, noisy marks = vibration; fuzzy or scratched surface = chips or wear.
2. **Check the edge** under a loupe: flank wear, built-up edge, chipping (see [[tool-life]]).
3. **Reduce overhang** of tool and part; add the tailstock for long parts.
4. **Adjust geometry**: depth > nose radius, entering angle near 90°, smaller radius if it chatters.
5. **Adjust conditions**: feed and speed from the insert maker (see [[feeds-speeds]] and [[cnc-lathe]]).

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Reducing depth to “calm” chatter | Insert rubs and chatters more | Depth > nose radius |
| Large nose radius in a long bore | Radial forces, chatter | Smaller radius, KAPR 90° |
| Steel bar beyond 4 × D | Vibration | Carbide or damped bar |
| Ignoring wear | Finish degrades before breakage | Inspect the edge |
| Lowering speed against built-up edge | Worse built-up edge | Raise speed instead |

## Checklist

- [ ] Centre height checked
- [ ] Overhang within the bar type’s limit; clamped over 4 × D
- [ ] Depth of cut larger than nose radius
- [ ] Feed computed for target roughness; wiper considered
- [ ] Coolant aimed at the cut for finishing

## FAQ

### Why does it chatter mostly when boring?
The boring bar overhangs. The further it sticks out, the more it deflects. Reduce overhang and use a carbide or damped bar for long reaches.

### Wipers everywhere?
They’re designed mainly for straight turning and facing. On complex profiles the effect is smaller.

### What roughness should I target?
The drawing’s. See [[surface-finish]] and [[tolerances]].

## For Michaël to review

- Inserts and carbide grades that work on your lathes, by material.
- Practical maximum boring-bar lengths.

## Sources

- [Sandvik Coromant — Troubleshooting in turning](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/troubleshooting-turning): causes and fixes for vibration and poor finish. Consulted November 28, 2026.
- [Sandvik Coromant — How to achieve good component quality in turning](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/how-to-achieve-good-component-quality-in-turning): standard/wiper Ra table, depth > nose radius. Consulted November 28, 2026.
- [Sandvik Coromant — Tool set-up (general turning)](https://www.sandvik.coromant.com/en-us/knowledge/general-turning/tool-set-up): 4 × D clamping, maximum overhang by bar type. Consulted November 28, 2026.
- [ISCAR — Anti-vibration boring bars with exchangeable turning heads (NPA 27/2017)](https://iscar.com/newarticles.aspx/countryid/1/newarticleid/2344): steel ≤ 4 × D, carbide ≤ 6–7 × D, anti-vibration ≤ 10 × D (up to 14 × D). Consulted November 28, 2026.
- [Kennametal — Boring bar basics & anti-vibration strategies](https://www.kennametal.com/us/en/resources/blog/metal-cutting/the-basics-of-boring.html): steel ≈ 3 × D, carbide 6 × D, damped ≥ 10 × D, clamp ≥ 4 × D. Consulted November 28, 2026.
- [FM Carbide — Turning formula calculator](https://fmcarbide.com/pages/interactive-turning-formula-calculator): Ra = f² ÷ (32 × r); 0.2 mm/rev on r 0.8 mm → 1.6 µm. Consulted November 28, 2026.
- [Indumor — Turning surface roughness calculator](https://indumor.com/en/calculators/turning-surface-roughness-calculator.php): Ra ≈ 1000 × f² ÷ (32 × r), 1.56 µm at 0.2 mm/rev and r 0.8 mm. Consulted November 28, 2026.
