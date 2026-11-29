---
id: efficient-machinist
hub: shop
order: 1
nav: Le machiniste efficace | The efficient machinist
kicker: Atelier · méthodes de travail | Shop · work methods
level: intermediaire
schema: HowTo
featured: yes
tags: efficacité, réglage, SMED, premier article, gestion des outils, documentation, ergonomie, 5S, maths d’atelier, setup reduction
related: fixturing, measuring-inspection, tool-life, work-offsets, shop-math, probing
reviewed: 2026-11-28
published: 2026-11-28
fr_slug: machiniste-efficace
en_slug: efficient-machinist
fr_title: Le machiniste efficace : planifier, régler vite, réussir la première pièce et durer
en_title: The efficient machinist: plan, set up fast, get the first part right, and last
fr_desc: Réduction du temps de réglage, planification d’une job, contrôle de première pièce, gestion des outils, documentation, maths rapides et ergonomie : les habitudes qui font gagner des heures sans courir.
en_desc: Setup reduction, job planning, first-article checks, tool management, documentation, quick shop math and ergonomics: the habits that save hours without rushing.
---
=== fr
Être efficace, ce n’est pas courir autour de la machine. Les machinistes qui sortent le plus de pièces bonnes dans une semaine ne bougent pas plus vite que les autres : ils **perdent moins de temps**. Ils ne cherchent pas leurs outils, ils ne refont pas la première pièce trois fois, ils n’attendent pas un dessin à jour, et ils ne se brisent pas le dos à 15 h. Ce guide rassemble ces habitudes, de la planification jusqu’à la fin de quart.

## Où passe vraiment le temps

Une job, ce n’est pas seulement le temps de cycle. Découpez votre journée honnêtement :

| Bloc | Ce que c’est | Ce qu’on peut y gagner |
|---|---|---|
| Préparation | Lire le dessin, sortir la matière, préparer les outils et le montage | Beaucoup : presque tout peut se faire **pendant que la machine coupe** une autre job |
| Réglage | Monter l’étau ou le gabarit, prendre les origines, charger les outils, mesurer les longueurs | Beaucoup : c’est le terrain de la réduction du temps de réglage |
| Première pièce | Prouver le programme, mesurer, corriger | Énormément si on la réussit du premier coup |
| Production | Cycle, chargement, contrôle en cours | Le chargement et le contrôle, plus que les avances |
| Attente et recherche | Chercher un outil, une jauge, une réponse, un chariot | Tout : c’est du temps perdu pur |

> [!KEY] Avant d’augmenter une avance de 10 %, regardez ce qui se passe quand la broche **ne tourne pas**. C’est presque toujours là que dort le temps.

## Planifier : lire la job avant de toucher la machine

Ne montez rien avant d’avoir lu le dessin **au complet**, cartouche et notes comprises. Dix minutes ici évitent une heure plus tard.

1. **Le cartouche et les notes** : révision du dessin, matière, état (recuit, prétraité), tolérances générales, finition, traitements. Voir [[reading-drawings-gdt]].
2. **Les cotes critiques** : encerclez celles qui ont une tolérance serrée, une référence (datum) ou un état de surface. Ce sont elles qui dictent l’ordre des opérations et le montage.
3. **L’ordre des opérations** : écrivez-le, même à la main. Quelles faces en premier, combien de prises, quelle face sert de référence pour la suivante.
4. **La liste d’outils** : comparez-la avec ce qui est déjà dans la machine. Chaque outil que vous n’avez pas à changer, c’est du réglage en moins.
5. **La matière** : vérifiez la nuance, les dimensions brutes et la quantité **avant** de commencer. Une barre trop courte découverte à la 18ᵉ pièce, c’est une demi-journée.
6. **Le contrôle** : de quels instruments aurez-vous besoin ? Une bague, un tampon, un micromètre de la bonne plage ? Sortez-les maintenant.
7. **Les questions** : s’il y a un doute sur une cote, on le pose **avant** de couper, par écrit, au responsable ou au client.

> [!TIP] Gardez une feuille de planification par job dans une pochette avec le dessin : opérations, outils, origines, instruments, questions posées et réponses reçues. Elle devient la feuille de réglage de la prochaine fois.

## Réduire le temps de réglage

La méthode SMED (changement d’outillage en moins de dix minutes), formalisée par Shigeo Shingo, repose sur une idée simple : séparer ce qui **exige** que la machine soit arrêtée (réglage interne) de ce qui peut se faire pendant qu’elle produit (réglage externe), puis faire passer le plus possible de l’interne vers l’externe. Le Lean Enterprise Institute la résume en six étapes : mesurer le réglage actuel, séparer interne et externe, convertir, réduire l’interne qui reste, réduire l’externe, et standardiser.

| Tâche | Interne ou externe ? | Comment la sortir de l’arrêt machine |
|---|---|---|
| Assembler les outils dans leurs porte-outils | Externe | Préparer pendant la job précédente, idéalement sur un banc de préréglage |
| Mesurer les longueurs d’outils | Souvent interne | Préréglage hors machine, ou palpeur d’outil pour l’automatiser (voir [[probing]]) |
| Chercher les mors, les vis, les cales | Devrait être zéro | Chariot de réglage préparé à l’avance, tout au même endroit |
| Monter l’étau et l’aligner | Interne | Étaux sur goupilles ou système de serrage à point zéro : on ne réaligne plus |
| Prendre l’origine pièce | Interne | Butée fixe et origine standard, ou palpeur de pièce |
| Charger le programme et vérifier | Interne | Programme déjà transféré et simulé ; en-tête standard |

Les gestes qui paient le plus en atelier :

- **Une origine standard** : même coin de l’étau, même butée, même G54 pour les jobs semblables. Voir [[work-offsets]].
- **Des mors doux numérotés et rangés** avec le numéro de pièce. On ne les refait pas pour la reprise. Voir [[fixturing]].
- **Un jeu d’outils « résidents »** qui reste toujours dans la machine (foret à pointer, fraises courantes, chanfreineur) avec des numéros fixes.
- **Un chariot de réglage** : outils, jauges, clés, cales, dessin, feuille de réglage. Tout arrive à la machine en un voyage.

> [!TIP] Chronométrez un réglage une fois, avec un collègue qui note chaque étape. On découvre toujours deux ou trois déplacements inutiles. C’est gratuit et c’est souvent l’exercice le plus rentable de l’année.

## La première pièce bonne du premier coup

La première pièce, c’est là qu’un bon réglage devient de l’argent, ou une pièce de rebut.

1. **Simuler** le programme dans la FAO et regarder les déplacements rapides près du montage.
2. **Vérifier les correcteurs** : bon numéro de longueur (H), bon rayon (D), bonne origine active. Voir [[gcode]].
3. **Premier passage prudent** : correction d’avance réduite, rapide à 25 %, bloc par bloc dans les zones à risque, main près de l’arrêt d’avance.
4. **Laisser de la matière** sur les cotes critiques avec le correcteur d’usure (par exemple quelques centièmes), mesurer, puis corriger le correcteur au lieu d’éditer le programme.
5. **Mesurer toutes les cotes** de la première pièce, pas seulement celles qui semblent difficiles. Notez les valeurs mesurées sur un rapport de premier article. Voir [[measuring-inspection]].
6. **Faire approuver** la première pièce si l’atelier ou le client l’exige, avant de lancer la série.

> [!WARN] Corriger une cote en modifiant le programme à la machine sans le reporter dans la FAO, c’est préparer une erreur pour la prochaine fois. Utilisez les correcteurs d’usure, et notez toute modification du programme pour qu’elle revienne dans le fichier source.

## Contrôle en cours de série

- **Un plan simple** : par exemple la première pièce au complet, puis les cotes critiques à intervalle fixe, et après chaque changement d’outil ou d’insert.
- **Noter les mesures**, pas seulement « bon » ou « pas bon ». Une cote qui dérive lentement se voit sur une colonne de chiffres, jamais dans la mémoire.
- **Mesurer dans les mêmes conditions** : pièce à la même température, même instrument, même endroit sur la pièce.
- **Corriger tôt** : fixer un seuil d’action (par exemple la moitié de la tolérance, une règle d’atelier courante, pas une norme) ; quand la tendance l’atteint, on corrige le correcteur d’usure, on n’attend pas d’être hors tolérance.

## Gérer les outils comme un inventaire

- **Numérotation fixe** : l’outil 1 est toujours le même type d’outil dans cette machine. Les programmes deviennent plus faciles à lire et à réutiliser.
- **Durée de vie notée** : nombre de pièces ou minutes de coupe par arête, inscrit sur la feuille de réglage. On change l’insert avant qu’il casse, pas après. Voir [[tool-life]].
- **Porte-outils propres** : cônes et pinces nettoyés et inspectés. Un copeau dans un cône, c’est du faux-rond garanti.
- **Faux-rond vérifié** au comparateur sur les petits outils : quelques microns de faux-rond chargent une seule dent et usent l’outil prématurément.
- **Réapprovisionnement** : un minimum par type d’insert et de fraise courante, et une seule personne responsable de la commande.

## Documenter pour la prochaine fois

La meilleure documentation est celle qu’on lit vraiment. Courte, au même endroit, avec des photos.

| Document | Ce qu’il contient | Où le garder |
|---|---|---|
| Feuille de réglage | Montage (photo), origines, liste d’outils avec longueurs de sortie, correcteurs, temps de cycle | Avec le programme et dans la pochette de la job |
| Rapport de premier article | Toutes les cotes du dessin, mesure, instrument, signature | Dossier qualité |
| Notes de job | Ce qui a mal tourné, ce qui a marché, questions au client | Feuille de réglage, section « notes » |
| Programme | Version, date, nom de qui l’a modifié, dans l’en-tête en commentaires | Serveur ou répertoire unique, pas sur une clé USB |

> [!TIP] Une photo du montage prise au téléphone, avec la butée et le numéro de mors visibles, remplace une page de texte. Imprimez-la sur la feuille de réglage.

## Maths d’atelier : les raccourcis qui font gagner du temps

Les détails sont dans [[shop-math]], mais voici les calculs à avoir en tête tous les jours :

| Besoin | Raccourci | Exemple |
|---|---|---|
| Régime en impérial | tr/min ≈ 3,82 × SFM ÷ D (po) | 400 SFM, Ø0,5 po → ≈ 3 056 tr/min |
| Régime en métrique | tr/min ≈ 318 × Vc ÷ D (mm) | 100 m/min, Ø10 mm → ≈ 3 183 tr/min |
| Pouces ↔ mm | × 25,4 et ÷ 25,4 | 0,250 po = 6,35 mm |
| Foret de taraudage métrique (pas gros) | D − P | M8 × 1,25 → 6,8 mm |
| Avance de taraudage rigide | F = pas × tr/min (G94) | M6 × 1 à 500 tr/min → F500 mm/min |
| Cercle de perçage | X = R cos θ, Y = R sin θ | R 50, 30° → X 43,30, Y 25,00 |

Le 318 vient de 1000 ÷ π, et le 3,82 de 12 ÷ π. Voir [[feeds-speeds]] et [[threading]].

## Ergonomie : durer 30 ans dans le métier

Selon la CNESST, les lésions musculosquelettiques (TMS) sont les plus fréquentes dans tous les milieux de travail ; mains, poignets, coudes, épaules, cou et dos sont les plus touchés. En atelier, ils viennent surtout du levage répété, des postures penchées et des gestes répétitifs.

- **Hauteur de travail** : plan de travail environ 5 à 10 cm au-dessus du coude pour le travail de précision (avec appui des avant-bras), 5 à 10 cm sous le coude pour le travail léger ou mécanique ; un tapis anti-fatigue devant la machine.
- **Levage** : étaux, gabarits et barres lourdes avec le palan ou un chariot élévateur. On garde les charges près du corps.
- **Gestes répétitifs** : alternez les tâches pendant une longue série, et utilisez des outils de serrage adaptés (clé dynamométrique, serrage pneumatique) plutôt que de forcer.
- **Gants** : jamais près d’une broche ou d’un mandrin en rotation. Voir [[safety]].
- **Le 5S**, en version atelier : un endroit pour chaque chose, nettoyé en fin de quart. Moins de recherche, moins de chutes, moins de copeaux dans les cônes.

> [!WARN] La fatigue est un facteur de risque. Si vous sentez que vous allez trop vite pour la prochaine opération, arrêtez-vous une minute. Une collision coûte plus cher que toutes les minutes gagnées dans la journée. Voir [[alarm-crash-response]].

## Les habitudes, en résumé

- [ ] Dessin lu au complet et ordre des opérations écrit avant de toucher la machine.
- [ ] Outils, montage et instruments préparés pendant que la machine coupe autre chose.
- [ ] Origine standard, butées fixes et mors doux numérotés.
- [ ] Matière laissée sur les cotes critiques à la première pièce, corrigée avec l’usure.
- [ ] Mesures notées en cours de série, pas seulement « bon ».
- [ ] Durée de vie des arêtes notée, changement avant le bris.
- [ ] Feuille de réglage mise à jour, avec photo, avant de démonter.
- [ ] Poste nettoyé et rangé en fin de quart.

## Erreurs fréquentes

- Accélérer les avances alors que le temps se perd au réglage et à la recherche.
- Démonter un montage sans avoir documenté les origines et les outils.
- Lancer la série avant d’avoir mesuré toutes les cotes de la première pièce.
- Éditer le programme à la machine sans mettre à jour le fichier source.
- Garder les réponses du client « dans sa tête » au lieu de les écrire sur la job.

## FAQ

### Par où commencer si mon atelier n’a aucune méthode ?
Par la feuille de réglage et le chariot de réglage. C’est peu coûteux, ça se met en place en une semaine, et ça rend chaque reprise plus rapide.

### Un préréglage d’outils hors machine vaut-il l’investissement ?
Ça dépend du nombre de changements d’outils par semaine. Faites le calcul avec vos propres réglages chronométrés : temps de mesure en machine multiplié par le nombre d’outils et de réglages, comparé au prix du banc et au taux horaire de la machine (voir [[shop-rates-quebec]]).

### Faut-il viser zéro réglage ?
Non : il faut viser des réglages **prévisibles**. Un réglage de 20 minutes qui se répète toujours pareil vaut mieux qu’un réglage de 10 minutes qui tourne parfois à deux heures.

## À valider en atelier (Michaël)

- Ajouter un exemple réel de feuille de réglage de SMF Mécanique (anonymisée), avec photo de montage.
- Confirmer le plan de contrôle en série type utilisé à l’atelier.
- Ajouter un chronométrage avant/après d’un réglage réel, si disponible.

## Sources

- [Lean Enterprise Institute — Single Minute Exchange of Die (SMED)](https://www.lean.org/lexicon-terms/single-minute-exchange-of-die/), consulté le 28 novembre 2026.
- [Lean Enterprise Institute — Setup Reduction (les six étapes)](https://www.lean.org/lexicon-terms/setup-reduction/). Consulté le 28 novembre 2026.
- [CNESST — Troubles musculosquelettiques (TMS)](https://www.cnesst.gouv.qc.ca/fr/prevention-securite/ergonomie-troubles-musculosquelettiques/troubles-musculosquelettiques-tms). Consulté le 28 novembre 2026.
- [Sandvik Coromant — Milling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions). Consulté le 28 novembre 2026.
- [Vorne — SMED executive summary (PDF)](https://www.vorne.com/learn/tools/single-minute-exchange-of-die/smed-executive-summary.pdf) : SMED de Shigeo Shingo, réglage interne et externe. Consulté le 28 novembre 2026.
- [CCHST — Travailler en position debout](https://www.cchst.ca/oshanswers/ergonomics/standing/standing_basic.html) : hauteurs de travail selon la tâche. Consulté le 28 novembre 2026.
- [MSD Prevention Guideline for Ontario — Standing workstation height](https://www.msdprevention.com/resource-library/standing-workstation-height-manual-tasks) : précision 5–10 cm au-dessus du coude. Consulté le 28 novembre 2026.
- [CCHST — Machines à travailler les métaux : tours](https://www.cchst.ca/oshanswers/safety_haz/metalworking/lathes.html) : pas de gants, bagues ni vêtements amples. Consulté le 28 novembre 2026.
=== en
Being efficient isn’t running around the machine. The machinists who ship the most good parts in a week don’t move faster than anyone else: they **lose less time**. They don’t hunt for tools, they don’t make the first part three times, they don’t wait for an updated drawing, and their back isn’t done by 3 p.m. This guide gathers those habits, from planning through end of shift.

## Where the time really goes

A job isn’t just cycle time. Split your day honestly:

| Block | What it is | What you can gain |
|---|---|---|
| Preparation | Reading the print, pulling stock, preparing tools and workholding | A lot: nearly all of it can happen **while the machine cuts** another job |
| Setup | Mounting the vise or fixture, picking up offsets, loading tools, measuring lengths | A lot: this is where setup reduction lives |
| First part | Proving the program, measuring, correcting | Huge, if you get it right the first time |
| Production | Cycle, loading, in-process checks | Loading and checking, more than feeds |
| Waiting and searching | Looking for a tool, a gauge, an answer, a cart | All of it: pure lost time |

> [!KEY] Before you bump a feed by 10%, look at what happens while the spindle **isn’t turning**. That’s almost always where the time is hiding.

## Planning: read the job before you touch the machine

Don’t mount anything until you’ve read the **whole** print, title block and notes included. Ten minutes here saves an hour later.

1. **Title block and notes**: drawing revision, material, condition (annealed, pre-hardened), general tolerances, finish, treatments. See [[reading-drawings-gdt]].
2. **Critical dimensions**: circle the ones with a tight tolerance, a datum or a surface finish. They drive the order of operations and the workholding.
3. **Order of operations**: write it down, even by hand. Which faces first, how many setups, which face is the reference for the next one.
4. **Tool list**: compare it with what’s already in the machine. Every tool you don’t have to swap is setup time saved.
5. **Stock**: check the grade, raw size and quantity **before** you start. A bar that’s too short discovered on part 18 costs half a day.
6. **Inspection**: which instruments will you need? A ring gauge, a plug gauge, a mic in the right range? Pull them now.
7. **Questions**: if a dimension is unclear, ask **before** you cut, in writing, to the lead or the customer.

> [!TIP] Keep one planning sheet per job in a sleeve with the print: operations, tools, offsets, instruments, questions asked and answers received. It becomes next time’s setup sheet.

## Cutting setup time

SMED (single-minute exchange of die), formalised by Shigeo Shingo, rests on a simple idea: separate what **requires** the machine to be stopped (internal setup) from what can be done while it runs (external setup), then move as much as possible from internal to external. The Lean Enterprise Institute sums it up in six steps: measure the current setup, separate internal and external, convert, shrink the remaining internal work, shrink the external work, and standardise.

| Task | Internal or external? | How to get it out of machine downtime |
|---|---|---|
| Assembling tools in holders | External | Prepare during the previous job, ideally on a presetter |
| Measuring tool lengths | Often internal | Preset off the machine, or a tool setter probe to automate it (see [[probing]]) |
| Looking for jaws, screws, parallels | Should be zero | A setup cart prepared ahead, everything in one place |
| Mounting and indicating the vise | Internal | Vises on dowel pins or a zero-point clamping system: no more re-indicating |
| Picking up work zero | Internal | Fixed stop and a standard zero, or a work probe |
| Loading and checking the program | Internal | Program already transferred and simulated; standard header |

The moves that pay the most on the shop floor:

- **A standard zero**: same vise corner, same stop, same G54 for similar jobs. See [[work-offsets]].
- **Numbered soft jaws stored** with the part number. You don’t re-cut them for the repeat order. See [[fixturing]].
- **A set of “resident” tools** that always stay in the machine (spot drill, common end mills, chamfer mill) with fixed numbers.
- **A setup cart**: tools, gauges, wrenches, parallels, print, setup sheet. Everything gets to the machine in one trip.

> [!TIP] Time one setup, with a co-worker writing down every step. You always find two or three useless trips. It’s free, and it’s often the best-paying exercise of the year.

## The first part right the first time

The first part is where a good setup turns into money, or into scrap.

1. **Simulate** the program in CAM and watch the rapids near the workholding.
2. **Check the offsets**: right length number (H), right radius (D), right active work offset. See [[gcode]].
3. **Careful first run**: feed override down, rapid at 25%, single block in risky areas, a hand near feed hold.
4. **Leave stock** on critical dimensions with the wear offset (a few hundredths, for example), measure, then adjust the offset instead of editing the program.
5. **Measure every dimension** on the first part, not only the ones that look hard. Record the measured values on a first-article report. See [[measuring-inspection]].
6. **Get the first part approved** if the shop or the customer requires it, before running the batch.

> [!WARN] Fixing a dimension by editing the program at the control without carrying it back to CAM sets up a mistake for next time. Use wear offsets, and note any program change so it goes back into the source file.

## In-process inspection

- **A simple plan**: for example the full first part, then critical dimensions at a fixed interval, and after every tool or insert change.
- **Write the numbers down**, not just “good” or “bad”. A slowly drifting dimension shows up in a column of numbers, never in your memory.
- **Measure under the same conditions**: part at the same temperature, same instrument, same spot on the part.
- **Correct early**: set an action limit (for example half the tolerance, a common shop rule, not a standard); when the trend reaches it, adjust the wear offset; don’t wait to be out of tolerance.

## Manage tools like inventory

- **Fixed numbering**: tool 1 is always the same kind of tool in that machine. Programs get easier to read and reuse.
- **Recorded tool life**: parts or cutting minutes per edge, written on the setup sheet. Change the insert before it breaks, not after. See [[tool-life]].
- **Clean holders**: tapers and collets cleaned and inspected. A chip in a taper is guaranteed runout.
- **Runout checked** with an indicator on small tools: a few microns of runout loads a single flute and wears the tool early.
- **Restocking**: a minimum per common insert and end mill, and one person responsible for ordering.

## Document for next time

The best documentation is the one people actually read. Short, in one place, with pictures.

| Document | What it holds | Where it lives |
|---|---|---|
| Setup sheet | Workholding (photo), offsets, tool list with stick-out, offsets, cycle time | With the program and in the job sleeve |
| First-article report | Every print dimension, measurement, instrument, sign-off | Quality file |
| Job notes | What went wrong, what worked, questions to the customer | Setup sheet, “notes” section |
| Program | Version, date, who changed it, as comments in the header | One server or folder, not a USB stick |

> [!TIP] A phone photo of the setup, with the stop and jaw number visible, replaces a page of text. Print it on the setup sheet.

## Shop math: the shortcuts that save time

Details are in [[shop-math]], but here are the calculations to carry in your head every day:

| Need | Shortcut | Example |
|---|---|---|
| Imperial rpm | rpm ≈ 3.82 × SFM ÷ D (in) | 400 SFM, Ø0.5 in → ≈ 3,056 rpm |
| Metric rpm | rpm ≈ 318 × Vc ÷ D (mm) | 100 m/min, Ø10 mm → ≈ 3,183 rpm |
| Inches ↔ mm | × 25.4 and ÷ 25.4 | 0.250 in = 6.35 mm |
| Metric tap drill (coarse) | D − P | M8 × 1.25 → 6.8 mm |
| Rigid tapping feed | F = pitch × rpm (G94) | M6 × 1 at 500 rpm → F500 mm/min |
| Bolt circle | X = R cos θ, Y = R sin θ | R 50, 30° → X 43.30, Y 25.00 |

The 318 is 1000 ÷ π, and the 3.82 is 12 ÷ π. See [[feeds-speeds]] and [[threading]].

## Ergonomics: lasting 30 years in the trade

According to the CNESST, musculoskeletal injuries (MSDs) are the most common in every kind of workplace; hands, wrists, elbows, shoulders, neck and back are hit most often. In a shop, they come mostly from repeated lifting, bent-over postures and repetitive motions.

- **Working height**: work surface about 5 to 10 cm above elbow height for precision work (with forearm support), 5 to 10 cm below elbow height for light or mechanical work; an anti-fatigue mat in front of the machine.
- **Lifting**: heavy vises, fixtures and bar with the hoist or a lift cart. Keep loads close to your body.
- **Repetitive motion**: alternate tasks during a long run, and use proper clamping tools (torque wrench, pneumatic clamping) instead of forcing.
- **Gloves**: never near a rotating spindle or chuck. See [[safety]].
- **5S**, shop-floor style: a place for everything, cleaned at end of shift. Less searching, fewer falls, fewer chips in tapers.

> [!WARN] Fatigue is a risk factor. If you feel you’re going too fast for the next operation, stop for a minute. One crash costs more than every minute saved that day. See [[alarm-crash-response]].

## The habits, in short

- [ ] Whole print read and order of operations written before touching the machine.
- [ ] Tools, workholding and instruments prepared while the machine cuts something else.
- [ ] Standard zero, fixed stops and numbered soft jaws.
- [ ] Stock left on critical dimensions on the first part, corrected with wear offsets.
- [ ] In-process measurements written down, not just “good”.
- [ ] Edge life recorded, change before breakage.
- [ ] Setup sheet updated, with a photo, before tearing down.
- [ ] Station cleaned and put away at end of shift.

## Common mistakes

- Pushing feeds when the time is lost in setup and searching.
- Tearing down a setup without documenting offsets and tools.
- Running the batch before measuring every dimension on the first part.
- Editing the program at the control without updating the source file.
- Keeping the customer’s answers “in your head” instead of writing them on the job.

## FAQ

### Where do I start if my shop has no method at all?
With the setup sheet and the setup cart. They’re cheap, take a week to put in place, and make every repeat order faster.

### Is an off-machine tool presetter worth it?
It depends on how many tool changes you do per week. Run the numbers with your own timed setups: in-machine measuring time times the number of tools and setups, against the presetter price and the machine’s hourly rate (see [[shop-rates-quebec]]).

### Should I aim for zero setup?
No: aim for **predictable** setups. A 20-minute setup that always goes the same way beats a 10-minute setup that sometimes turns into two hours.

## For Michaël to review

- Add a real (anonymised) SMF Mécanique setup sheet example, with a setup photo.
- Confirm the typical in-process inspection plan used in the shop.
- Add a before/after timing of a real setup, if available.

## Sources

- [Lean Enterprise Institute — Single Minute Exchange of Die (SMED)](https://www.lean.org/lexicon-terms/single-minute-exchange-of-die/), consulted November 28, 2026.
- [Lean Enterprise Institute — Setup Reduction (the six steps)](https://www.lean.org/lexicon-terms/setup-reduction/). Consulted November 28, 2026.
- [CNESST — Musculoskeletal disorders (French)](https://www.cnesst.gouv.qc.ca/fr/prevention-securite/ergonomie-troubles-musculosquelettiques/troubles-musculosquelettiques-tms). Consulted November 28, 2026.
- [Sandvik Coromant — Milling formulas and definitions](https://www.sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions). Consulted November 28, 2026.
- [Vorne — SMED executive summary (PDF)](https://www.vorne.com/learn/tools/single-minute-exchange-of-die/smed-executive-summary.pdf): Shigeo Shingo’s SMED, internal and external setup. Consulted November 28, 2026.
- [CCOHS — Working in a standing position](https://www.ccohs.ca/oshanswers/ergonomics/standing/standing_basic.html): work heights by task. Consulted November 28, 2026.
- [MSD Prevention Guideline for Ontario — Standing workstation height](https://www.msdprevention.com/resource-library/standing-workstation-height-manual-tasks): precision 5–10 cm above elbow. Consulted November 28, 2026.
- [CCOHS — Metalworking machines: lathes](https://www.ccohs.ca/oshanswers/safety_haz/metalworking/lathes.html): no gloves, rings or loose clothing. Consulted November 28, 2026.
