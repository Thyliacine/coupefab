---
id: threading
hub: fundamentals
order: 41
nav: Taraudage et filetage à la fraise | Tapping and thread milling
kicker: Fondamentaux · filetage | Fundamentals · threading
level: intermediaire
schema: HowTo
tags: tapping, taraudage, rigid tapping, taraudage rigide, g84, g74, thread milling, filetage à la fraise, fraise à fileter, form tap, taraud à refouler, pitch, pas, tpi, blind hole, trou borgne
related: canned-cycles, cnc-mill, feeds-speeds, haas
fr_slug: taraudage-filetage-fraise
en_slug: tapping-thread-milling
fr_title: Taraudage ou filetage à la fraise : choisir la méthode et programmer sans casser
en_title: Tapping or thread milling: picking the method and programming without breakage
fr_desc: Quand tarauder et quand fileter à la fraise, la règle avance = pas × tr/min du taraudage rigide, un exemple G84, et les précautions pour les trous borgnes et les pièces chères.
en_desc: When to tap and when to thread mill, the rigid tapping rule feed = pitch × RPM, a G84 example, and precautions for blind holes and expensive parts.
reviewed: 2026-11-28
---
=== fr
Deux méthodes dominent pour les filets intérieurs sur un centre d’usinage : le **taraudage** (rapide, économique, surtout pour les petits filets) et le **filetage à la fraise** (plus sûr et plus flexible). Un taraud cassé au fond d’une pièce presque finie est l’un des pires scénarios en usinage ; le bon choix de méthode, un perçage au bon diamètre et une avance calculée l’évitent presque toujours. Ce guide compare les méthodes, donne les calculs de perçage, d’avance et de profondeur, puis la correction d’avance en filetage à la fraise.

## Module 1 — Comparer les méthodes

| Critère | Taraudage | Filetage à la fraise |
|---|---|---|
| Vitesse | Très rapide | Plus lent (interpolation hélicoïdale) |
| Outils | Un taraud par dimension | Une fraise couvre plusieurs diamètres de même pas |
| Bris d’outil | Taraud cassé souvent difficile à retirer | La fraise se retire toujours de la pièce |
| Copeaux | Dépend de la matière et du taraud | Coupe interrompue, bon fractionnement |
| Fond de trou borgne | Filets incomplets sur l’entrée du taraud | Filets complets près du fond |
| Ajustement | Fixé par le taraud | Réglable par la compensation de rayon |
| Machine | Toute machine, taraudage rigide ou porte-taraud | Interpolation X, Y, Z simultanée |

**Règle simple** : beaucoup de trous de même taille → taraudage. Pièce chère, matière difficile, paroi mince, filet près du fond ou grand diamètre → filetage à la fraise. Un filet extérieur sur un tenon ne se fait qu’à la fraise (ou au tour).

## Module 2 — Diamètre et profondeur de perçage

| Type de taraud | Diamètre de perçage (métrique) | Exemple M8 × 1,25 |
|---|---|---|
| **À couper** | ≈ diamètre nominal − pas | 8 − 1,25 = **6,8 mm** |
| **À refouler** (formage) | Plus grand, souvent proche de nominal − 0,5 × pas : **voir la fiche du fabricant** | ≈ 7,4 mm |

> [!WARN] Un taraud à refouler dans un trou percé pour un taraud à couper casse presque à coup sûr : la matière n’a nulle part où aller.

> [!EXAMPLE] **Trou borgne M8 × 1,25, 12 mm de filet complet.**
> - Entrée du taraud (chanfrein) : environ 3 filets, soit 3 × 1,25 = **3,75 mm** de filets incomplets.
> - Marge au fond : 1 mm.
> - Perçage au plein diamètre : 12 + 3,75 + 1 = **16,75 mm**, plus la pointe du foret de 6,8 mm à 118° (≈ 0,30 × 6,8 ≈ 2,04 mm) : `Z` du perçage ≈ **−18,8**.
> - `Z` du taraudage : **−15,75** (12 + 3,75), pour que le taraud ne touche jamais le fond.
> Vérifiez le nombre de filets d’entrée sur la fiche du taraud (forme B, C, E…).

## Module 3 — Taraudage rigide : avance = pas × vitesse

En taraudage rigide, l’avance et la vitesse de broche sont synchronisées :

- **Métrique** : avance (mm/min) = pas (mm) × tr/min. M8 × 1,25 à 500 tr/min → **625 mm/min**.
- **Pouces** : avance (po/min) = (1 ÷ filets par pouce) × tr/min. 7/16-14 à 500 tr/min → **35,7143 po/min**.

```gcode
T18 M06 (TARAUD 7/16-14)
G90 G54 G00 X0.625 Y0.625
S500
G43 H18 Z1. M08
G84 G99 Z-0.65 R0.1 F35.7143
X-0.625 Y-0.625
G80 G00 Z1. M09
```

Sur Haas, `G84` démarre la broche lui-même ; `G74` taraude à gauche. Voir [[canned-cycles]].

> [!TIP] Écrivez toutes les décimales de l’avance. Arrondir 35,7143 à 36 crée un décalage de 0,8 % entre la broche et l’axe : sur 10 filets, le taraud est tiré ou repoussé.

## Module 4 — Filetage à la fraise : la correction d’avance

La fraise fait **un tour d’hélice par pas** et descend (ou monte) d’un pas par tour. Le piège : l’avance programmée s’applique au **centre** de l’outil, mais la coupe se fait à la **périphérie**.

> [!FORMULA] filet intérieur : avance au centre = avance à la périphérie × (D − d) ÷ D (D = diamètre majeur du filet, d = diamètre de la fraise)

> [!EXAMPLE] **M12 × 1,75 intérieur, fraise à fileter Ø 9,5 mm** (valeurs illustratives).
> - Rayon de la trajectoire du centre : (12 − 9,5) ÷ 2 = **1,25 mm**.
> - Avance voulue à la périphérie (fiche de l’outil) : 300 mm/min.
> - Avance à programmer au centre : 300 × (12 − 9,5) ÷ 12 = **62,5 mm/min**.
> Programmer 300 mm/min au centre ferait couper la périphérie près de cinq fois trop vite : bris de fraise.

La plupart des FAO et des cycles de filetage appliquent cette correction ; vérifiez-la quand vous écrivez l’hélice à la main. L’ajustement final du filet se fait par le **correcteur de rayon** (`D`), en contrôlant à la jauge.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Arrondir l’avance de taraudage | Filets abîmés, taraud qui force | Toutes les décimales |
| Percer trop court dans un trou borgne | Le taraud touche le fond et casse | Profondeur = filet + entrée + marge |
| Perçage « à couper » pour un taraud à refouler | Taraud cassé | Diamètre de la fiche |
| Avance de filetage à la fraise non corrigée | Fraise cassée | × (D − d) ÷ D |
| Tarauder une pièce de grande valeur en dernier sans plan B | Pièce perdue | Fraise à fileter |

## Liste de vérification

- [ ] Diamètre de perçage adapté au type de taraud (à couper ou à refouler, selon la fiche)
- [ ] Profondeur de perçage plus grande que la profondeur filetée (trou borgne)
- [ ] Avance = pas × tr/min (taraudage rigide)
- [ ] Avance corrigée au centre (filetage à la fraise)
- [ ] Lubrification adaptée à la matière
- [ ] Jauge tampon entre / n’entre pas sur la première pièce

## FAQ

### Le filetage à la fraise est-il toujours plus lent ?
Généralement oui pour les petits filets, mais il évite les arrêts pour taraud cassé et réduit le nombre d’outils au magasin.

### Puis-je fileter à l’extérieur avec une fraise à fileter ?
Oui, en interpolation autour d’un tenon, ce qu’un taraud ne peut pas faire. Pour un filet extérieur, la correction devient × (D + d) ÷ D.

### Que faire d’un taraud cassé ?
Selon la matière et la valeur de la pièce : extracteur à doigts si le taraud dépasse, sinon électroérosion (voir [[edm]]). D’où l’intérêt de ne pas en arriver là.

## À valider en atelier (Michaël)

- Méthode privilégiée chez nous selon la matière (inox, aluminium, acier).
- Marques de tarauds et de fraises à fileter utilisées.

## Sources

- [Sandvik Coromant — Threading](https://www.sandvik.coromant.com/en-us/knowledge/threading) : avantages du taraudage et du filetage à la fraise. Consulté le 28 novembre 2026.
- [Sandvik Coromant — What is thread milling?](https://www.sandvik.coromant.com/en-us/knowledge/threading/thread-milling) : cas où le filetage à la fraise s’impose. Consulté le 28 novembre 2026.
- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf) : G84, règle 1/TPI × tr/min, exemple 7/16-14. Consulté le 28 novembre 2026.
- [Walter — Technical Compendium, Threading (PDF)](https://cdn.walter-tools.com/files/sitecollectiondocuments/downloads/global/manuals/en-gb/technical-compendium-threading-2024-en.pdf) : entrées de taraud (forme B 3,5–5 filets, forme C 2–3 filets), profondeur de perçage ≥ filetage utile + entrée + marge. Consulté le 28 novembre 2026.
- [Jarvis Cutting Tools — Forming tap drill sizes](https://www.jarviscuttingtools.com/forming-tap-drill-sizes) : M8 × 1,25 à refouler, foret de 7,4 mm. Consulté le 28 novembre 2026.
- [Harvey Tool — Single form thread milling guide (PDF)](https://harveyperformance.widen.net/content/cmtvmjvfdu/pdf/SF_822700.pdf?u=d9orjt) : avance interne corrigée = (D − d) ÷ D × avance linéaire. Consulté le 28 novembre 2026.
- [OSG — Thread mill technical guide (PDF)](https://res.cloudinary.com/osg-usa-inc/image/upload/v1709319433/Literature/03%20-%20Charts%20and%20Guides/Technical%20Guides/OSG_-_Literature_-_Other_-_Technical_Data_-_Threadmill_-_Vol_1_-_IA.pdf) : Vf = f × z × n × (D ± Dc) ÷ D. Consulté le 28 novembre 2026.

=== en
Two methods dominate for internal threads on a machining centre: **tapping** (fast, cheap, especially for small threads) and **thread milling** (safer and more flexible). A tap broken at the bottom of a nearly finished part is one of the worst scenarios in machining; the right method, the right drill size and a calculated feed almost always prevent it. This guide compares the methods, gives the drill size, feed and depth calculations, then the feed correction for thread milling.

## Module 1 — Comparing methods

| Criterion | Tapping | Thread milling |
|---|---|---|
| Speed | Very fast | Slower (helical interpolation) |
| Tools | One tap per size | One cutter covers several diameters of the same pitch |
| Tool breakage | Broken tap often hard to remove | The cutter always comes out of the part |
| Chips | Depends on material and tap | Interrupted cut, good chip breaking |
| Blind hole bottom | Incomplete threads on the tap’s lead | Full threads close to the bottom |
| Fit | Set by the tap | Adjustable through cutter compensation |
| Machine | Any machine, rigid tapping or tapping head | Simultaneous X, Y, Z interpolation |

**Simple rule**: lots of holes the same size → tap. Expensive part, difficult material, thin wall, thread near the bottom or large diameter → thread mill. An external thread on a boss can only be milled (or turned).

## Module 2 — Drill size and depth

| Tap type | Drill size (metric) | M8 × 1.25 example |
|---|---|---|
| **Cutting** | ≈ nominal diameter − pitch | 8 − 1.25 = **6.8 mm** |
| **Forming** (roll) | Larger, often close to nominal − 0.5 × pitch: **see the maker’s data sheet** | ≈ 7.4 mm |

> [!WARN] A forming tap in a hole drilled for a cutting tap breaks almost every time: the material has nowhere to go.

> [!EXAMPLE] **Blind M8 × 1.25 hole, 12 mm of full thread.**
> - Tap lead (chamfer): about 3 threads, i.e. 3 × 1.25 = **3.75 mm** of incomplete thread.
> - Clearance at the bottom: 1 mm.
> - Drill at full diameter: 12 + 3.75 + 1 = **16.75 mm**, plus the 6.8 mm drill’s 118° point (≈ 0.30 × 6.8 ≈ 2.04 mm): drill `Z` ≈ **−18.8**.
> - Tapping `Z`: **−15.75** (12 + 3.75), so the tap never touches the bottom.
> Check the number of lead threads on the tap’s data sheet (form B, C, E…).

## Module 3 — Rigid tapping: feed = pitch × speed

In rigid tapping, feed and spindle speed are synchronised:

- **Metric**: feed (mm/min) = pitch (mm) × RPM. M8 × 1.25 at 500 RPM → **625 mm/min**.
- **Inch**: feed (in/min) = (1 ÷ threads per inch) × RPM. 7/16-14 at 500 RPM → **35.7143 in/min**.

```gcode
T18 M06 (TAP 7/16-14)
G90 G54 G00 X0.625 Y0.625
S500
G43 H18 Z1. M08
G84 G99 Z-0.65 R0.1 F35.7143
X-0.625 Y-0.625
G80 G00 Z1. M09
```

On Haas, `G84` starts the spindle itself; `G74` taps left-hand. See [[canned-cycles]].

> [!TIP] Write all the feed decimals. Rounding 35.7143 to 36 creates a 0.8% mismatch between spindle and axis: over 10 threads, the tap is pulled or pushed.

## Module 4 — Thread milling: the feed correction

The cutter makes **one helix turn per pitch** and moves down (or up) one pitch per turn. The trap: the programmed feed applies at the tool **centre**, but cutting happens at the **periphery**.

> [!FORMULA] internal thread: centre feed = periphery feed × (D − d) ÷ D (D = thread major diameter, d = cutter diameter)

> [!EXAMPLE] **Internal M12 × 1.75, 9.5 mm thread mill** (illustrative values).
> - Tool-centre path radius: (12 − 9.5) ÷ 2 = **1.25 mm**.
> - Desired periphery feed (tool data sheet): 300 mm/min.
> - Feed to program at the centre: 300 × (12 − 9.5) ÷ 12 = **62.5 mm/min**.
> Programming 300 mm/min at the centre would make the periphery cut nearly five times too fast: broken cutter.

Most CAM systems and threading cycles apply this correction; check it when you write the helix by hand. Final thread fit is set with the **radius offset** (`D`), checked with a gauge.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Rounding the tapping feed | Damaged threads, tap straining | All decimals |
| Drilling too shallow in a blind hole | Tap bottoms out and breaks | Depth = thread + lead + clearance |
| Cutting-tap drill size for a forming tap | Broken tap | Data-sheet size |
| Uncorrected thread-milling feed | Broken cutter | × (D − d) ÷ D |
| Tapping a high-value part last with no plan B | Lost part | Thread mill |

## Checklist

- [ ] Drill size suited to the tap type (cutting or forming, per the data sheet)
- [ ] Drill depth greater than thread depth (blind hole)
- [ ] Feed = pitch × RPM (rigid tapping)
- [ ] Feed corrected at centre (thread milling)
- [ ] Lubrication suited to the material
- [ ] Go / no-go plug gauge on the first part

## FAQ

### Is thread milling always slower?
Usually yes for small threads, but it avoids downtime from broken taps and reduces the number of tools in the magazine.

### Can I cut external threads with a thread mill?
Yes, interpolating around a boss, which a tap cannot do. For an external thread, the correction becomes × (D + d) ÷ D.

### What about a broken tap?
Depending on material and part value: a finger extractor if the tap sticks out, otherwise EDM (see [[edm]]). Hence the value of never getting there.

## For Michaël to review

- Our preferred method by material (stainless, aluminium, steel).
- Tap and thread-mill brands we use.

## Sources

- [Sandvik Coromant — Threading](https://www.sandvik.coromant.com/en-us/knowledge/threading): advantages of tapping and thread milling. Consulted November 28, 2026.
- [Sandvik Coromant — What is thread milling?](https://www.sandvik.coromant.com/en-us/knowledge/threading/thread-milling): when thread milling is the right call. Consulted November 28, 2026.
- [Haas — Mill Programming Workbook (PDF)](https://haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/mill---programming-workbook.pdf): G84, 1/TPI × RPM rule, 7/16-14 example. Consulted November 28, 2026.
- [Walter — Technical Compendium, Threading (PDF)](https://cdn.walter-tools.com/files/sitecollectiondocuments/downloads/global/manuals/en-gb/technical-compendium-threading-2024-en.pdf): tap chamfer forms (form B 3.5–5 threads, form C 2–3 threads), drill depth ≥ usable thread + chamfer + margin. Consulted November 28, 2026.
- [Jarvis Cutting Tools — Forming tap drill sizes](https://www.jarviscuttingtools.com/forming-tap-drill-sizes): M8 × 1.25 forming, 7.4 mm drill. Consulted November 28, 2026.
- [Harvey Tool — Single form thread milling guide (PDF)](https://harveyperformance.widen.net/content/cmtvmjvfdu/pdf/SF_822700.pdf?u=d9orjt): adjusted internal feed = (D − d) ÷ D × linear feed. Consulted November 28, 2026.
- [OSG — Thread mill technical guide (PDF)](https://res.cloudinary.com/osg-usa-inc/image/upload/v1709319433/Literature/03%20-%20Charts%20and%20Guides/Technical%20Guides/OSG_-_Literature_-_Other_-_Technical_Data_-_Threadmill_-_Vol_1_-_IA.pdf): Vf = f × z × n × (D ± Dc) ÷ D. Consulted November 28, 2026.
