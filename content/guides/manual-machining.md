---
id: manual-machining
hub: process
order: 8
nav: Fraiseuse et tour conventionnels | Manual mill and lathe
kicker: Procédés · usinage conventionnel | Processes · manual machining
level: debutant
schema: HowTo
tags: tour conventionnel, fraiseuse conventionnelle, Bridgeport, DRO, alignement de la tête, étau, chercheur d’arête, mandrin 4 mors, filetage au tour, manual lathe, manual mill
related: safety, measuring-inspection, shop-math, cnc-mill, cnc-lathe
reviewed: 2026-12-07
status: brouillon
published: 2026-11-28
fr_slug: fraiseuse-tour-conventionnels
en_slug: manual-mill-and-lathe
fr_title: Fraiseuse et tour conventionnels : les gestes de base qui font un bon machiniste, même en CNC
en_title: Manual mill and lathe: the basic skills that make a good machinist, even on CNC
fr_desc: Aligner la tête et l’étau, prendre une arête, lire un DRO, centrer au mandrin 4 mors, aligner la contre-poupée, fileter au chariot supérieur, et les règles de sécurité qui ne se négocient pas.
en_desc: Tramming the head and indicating the vise, finding an edge, reading a DRO, centring in a 4-jaw chuck, aligning the tailstock, threading with the compound, and the safety rules that aren’t negotiable.
---
=== fr
On apprend encore le métier sur des machines conventionnelles au DEP, et ce n’est pas par nostalgie. Sur un tour ou une fraiseuse manuelle, on **sent** la coupe : on entend l’outil qui frotte, on voit le copeau changer de couleur, on comprend pourquoi un montage vibre. Ces réflexes-là servent tous les jours devant une CNC. Et pour une pièce unique, une réparation ou une reprise rapide, la conventionnelle est souvent plus rapide que de programmer.

## Sécurité d’abord

> [!WARN] Règles qui ne se négocient pas, sur un tour comme sur une fraiseuse :
> - **Jamais de gants**, de manches amples, de bijoux ou de cheveux longs détachés près d’une pièce ou d’un outil en rotation.
> - **La clé de mandrin ne reste jamais dans le mandrin.** Main sur la clé tant qu’elle y est. Les protecteurs de mandrin modernes empêchent le démarrage si la clé est présente, ou utilisent une clé à ressort.
> - Protecteur de mandrin en place et fonctionnel ; arrêt d’urgence accessible.
> - Lunettes de sécurité en tout temps ; on enlève les copeaux **machine arrêtée**, au crochet ou à la brosse, jamais à la main ni à l’air comprimé vers soi.
> - On ne mesure pas une pièce en rotation.

Voir aussi [[safety]] et [[lockout-cadenassage]].

## La fraiseuse : préparer avant de couper

### Aligner la tête (tramming)

Sur une fraiseuse à tête orientable, la broche doit être perpendiculaire à la table, sinon le surfaçage laisse des marches.

1. Fixez un comparateur dans la broche avec un bras qui balaie un grand cercle (le plus grand possible).
2. Touchez la table (ou une cale rectifiée) à l’avant et à l’arrière, puis à gauche et à droite, en tournant la broche **à la main**.
3. Ajustez la tête jusqu’à ce que les lectures soient égales dans les deux sens, puis resserrez et revérifiez : le serrage fait souvent bouger la tête.

### Aligner l’étau

1. Comparateur dans la broche, palpeur contre la mâchoire fixe.
2. Déplacez la table le long de la mâchoire et notez l’écart d’un bout à l’autre.
3. Tapotez l’étau au maillet doux jusqu’à une lecture constante, serrez, revérifiez.

> [!TIP] Vérifiez l’étau à chaque montage important, même s’il « n’a pas bougé ». Ça prend deux minutes et ça évite une pièce hors équerre.

### Prendre une arête

- **Chercheur d’arête mécanique** : broche à basse vitesse (l’ordre de quelques centaines de tr/min selon le fabricant), on approche jusqu’à ce que la pointe « saute ». La position de l’arête est alors au **rayon** du palpeur (lisez le diamètre gravé : par exemple 0,200 po chez Starrett, soit 0,100 po de rayon, ou 6 mm en métrique, soit 3 mm).
- **Lecture du DRO** : remettez l’axe à zéro, puis décalez du rayon du palpeur dans le bon sens. Vérifiez le sens : c’est l’erreur classique.

## Le tour : centrer et aligner

### Mandrin 3 mors ou 4 mors ?

| Mandrin | Avantage | Limite |
|---|---|---|
| 3 mors universel | Rapide : les mors bougent ensemble | Concentricité limitée par le mandrin ; pièces rondes ou hexagonales |
| 4 mors indépendants | Centrage très précis, pièces carrées ou décentrées | Plus long à régler |
| Pince | Excellente concentricité, petites barres | Plage de serrage étroite |

### Centrer au mandrin 4 mors

1. Serrez légèrement les quatre mors, la pièce à peu près au centre.
2. Comparateur sur la pièce, tournez **à la main**.
3. Repérez le point le plus haut, desserrez le mors opposé d’un peu et resserrez celui du point haut de la **moitié** de l’écart.
4. Répétez sur l’autre paire de mors, puis affinez jusqu’à la lecture voulue. Serrez progressivement en croix.

### Aligner la contre-poupée

Une contre-poupée décalée fait un cône quand on tourne entre pointes ou avec la pièce supportée. Tournez une barre d’essai, mesurez les deux bouts au micromètre, et décalez la contre-poupée de la **moitié** de la différence de diamètre.

## Fileter au tour conventionnel

Pour un filet à 60° (métrique ou unifié), la méthode classique consiste à incliner le chariot supérieur à **29° à 29,5°** par rapport à la perpendiculaire à l’axe (selon la graduation de votre chariot, le cadran affichera 29–29,5° ou 60,5–61°) et à avancer avec lui : l’outil coupe surtout sur un flanc, ce qui donne un copeau plus propre et moins d’effort.

1. Réglez la boîte de vitesses pour le pas voulu (tableau de la machine).
2. Alignez l’outil à 60° avec une jauge de filetage (fish tail) bien perpendiculaire à la pièce.
3. Prenez des passes de plus en plus petites, avec l’embrayage du chariot sur le même repère de l’indicateur de filetage (ou en laissant l’écrou embrayé et en inversant la broche pour un pas métrique sur un tour impérial).
4. Contrôlez à la bague, au peigne ou avec la méthode des trois fils.

> [!TIP] Faites toujours un filet d’essai sur une chute avant la vraie pièce quand vous changez de pas. C’est là qu’on se rend compte qu’un levier de la boîte n’est pas à la bonne place.

## Bien lire ses cadrans

- **Diamètre ou rayon** : sur beaucoup de tours, le cadran du chariot transversal est gradué au **diamètre** (une graduation enlève deux fois sa valeur au rayon). Vérifiez votre machine.
- **Jeu (backlash)** : approchez toujours la cote dans le même sens ; si vous dépassez, revenez en arrière au-delà du jeu, puis repartez.
- **DRO** : il lit la position réelle de la table, sans le jeu des vis, mais il ne voit pas la flexion de l’outil.

## Erreurs fréquentes

- Laisser la clé dans le mandrin.
- Prendre l’arête sans compenser le rayon du chercheur, ou dans le mauvais sens.
- Surfacer avec une tête mal alignée : surface en marches.
- Oublier le jeu des vis en revenant sur une cote.
- Confondre graduation au diamètre et au rayon.

## Liste de vérification

- [ ] Pas de gants, de manches amples, de bijoux ni de cheveux libres ; lunettes ; clé de mandrin retirée
- [ ] Protecteur de mandrin en place ; arrêt d’urgence à portée
- [ ] Tête de fraiseuse d’équerre au comparateur, revérifiée après serrage
- [ ] Étau aligné au comparateur avant un montage important
- [ ] Chercheur d’arête : décalage du **rayon** (pas du diamètre), dans le bon sens
- [ ] Contre-poupée vérifiée sur une barre d’essai avant de tourner entre pointes
- [ ] Filetage : pas de la boîte, outil à 60° à la jauge, filet d’essai sur une chute
- [ ] Cadran lu au diamètre ou au rayon selon la machine, jeu des vis repris dans le même sens

## FAQ

### Pourquoi apprendre la conventionnelle si l’atelier est tout CNC ?
Parce qu’on comprend mieux la coupe, le montage et la mesure. Et parce qu’une pièce unique ou une réparation se fait souvent plus vite à la main que par la programmation. Voir [[careers-quebec]] pour la formation au Québec.

## À valider en atelier (Michaël)

- Les machines conventionnelles de l’atelier (marque, cadran au diamètre ou au rayon) à donner en exemple.
- Les vitesses de chercheur d’arête recommandées pour le modèle utilisé.

## Sources

- [INRS — Le tour (ED 912), fiche de sécurité (PDF)](https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-912.pdf), consulté le 28 novembre 2026.
- [Polytechnique Montréal — Fiche de sécurité : tours conventionnels (PDF)](https://share.polymtl.ca/alfresco/service/api/path/content;cm:content/workspace/SpacesStore/Company%20Home/Sites/sante-et-securite-au-travail-web/documentLibrary/sante_securite_web/risques_SST/securite_machines/02_references_externes_securite_machines/fiche_securite_tours_conventionnels.pdf?guest=true).
- [CNESST — Guide : protecteurs fixes et distances de sécurité (PDF)](https://www.cnesst.gouv.qc.ca/sites/default/files/documents/securite-machines-phenomenes-dangereux.pdf).
=== en
The trade is still taught on manual machines in Quebec’s DEP programs, and it isn’t nostalgia. On a manual lathe or mill you **feel** the cut: you hear the tool rubbing, you see the chip change colour, you understand why a setup chatters. Those reflexes are used every day in front of a CNC. And for a one-off, a repair or a quick rework, the manual machine is often faster than programming.

## Safety first

> [!WARN] Rules that aren’t negotiable, on a lathe as on a mill:
> - **No gloves**, loose sleeves, jewellery or loose long hair near a rotating part or tool.
> - **The chuck key never stays in the chuck.** Hand on the key while it’s in. Modern chuck guards prevent start-up when the key is in, or use a spring-loaded key.
> - Chuck guard in place and working; emergency stop within reach.
> - Safety glasses at all times; clear chips **with the machine stopped**, with a hook or brush, never by hand or with compressed air toward yourself.
> - Never measure a rotating part.

See also [[safety]] and [[lockout-cadenassage]].

## The mill: prepare before you cut

### Tramming the head

On a swivel-head mill, the spindle must be square to the table, or facing leaves steps.

1. Mount an indicator in the spindle on an arm that sweeps a large circle (as large as possible).
2. Touch the table (or a ground parallel) front and back, then left and right, turning the spindle **by hand**.
3. Adjust the head until the readings match both ways, then tighten and recheck: tightening often moves the head.

### Indicating the vise

1. Indicator in the spindle, tip against the fixed jaw.
2. Move the table along the jaw and note the difference end to end.
3. Tap the vise with a soft mallet until the reading is constant, tighten, recheck.

> [!TIP] Check the vise on every important setup, even if it “hasn’t moved”. It takes two minutes and saves an out-of-square part.

### Finding an edge

- **Mechanical edge finder**: spindle at low speed (a few hundred rpm, per the maker), approach until the tip “kicks”. The edge is then at the finder’s **radius** (read the diameter marked on yours: for example 0.200 in on a Starrett, so a 0.100 in radius, or 6 mm in metric, so 3 mm).
- **Reading the DRO**: zero the axis, then offset by the finder radius in the right direction. Check the direction: it’s the classic mistake.

## The lathe: centring and aligning

### 3-jaw or 4-jaw chuck?

| Chuck | Advantage | Limit |
|---|---|---|
| 3-jaw universal | Fast: the jaws move together | Concentricity limited by the chuck; round or hex parts |
| 4-jaw independent | Very precise centring, square or offset parts | Slower to set |
| Collet | Excellent concentricity, small bar | Narrow clamping range |

### Centring in a 4-jaw chuck

1. Lightly snug all four jaws, part roughly centred.
2. Indicator on the part, turn **by hand**.
3. Find the high spot, back off the opposite jaw slightly and tighten the high-spot jaw by **half** the difference.
4. Repeat on the other pair of jaws, then refine to the reading you need. Tighten progressively in a cross pattern.

### Aligning the tailstock

An offset tailstock cuts a taper when turning between centres or with the part supported. Turn a test bar, mic both ends, and offset the tailstock by **half** the diameter difference.

## Threading on a manual lathe

For a 60° thread (metric or unified), the classic method is to set the compound at **29° to 29.5°** from the perpendicular to the axis (depending on how your compound is graduated, the dial will read 29–29.5° or 60.5–61°) and feed with it: the tool cuts mostly on one flank, giving a cleaner chip and less force.

1. Set the gearbox for the pitch you need (machine chart).
2. Square the 60° tool with a thread gauge (fish tail) against the part.
3. Take progressively smaller passes, engaging the half-nut on the same thread-dial mark (or leaving it engaged and reversing the spindle for a metric pitch on an imperial lathe).
4. Check with a ring gauge, a thread gauge or the three-wire method.

> [!TIP] Always cut a test thread on scrap before the real part when you change pitch. That’s where you find out a gearbox lever isn’t where it should be.

## Reading your dials

- **Diameter or radius**: on many lathes the cross-slide dial reads in **diameter** (one division removes twice its value on the radius). Check your machine.
- **Backlash**: always approach a dimension from the same direction; if you overshoot, back off past the backlash, then come in again.
- **DRO**: it reads the real table position, without screw backlash, but it can’t see tool deflection.

## Common mistakes

- Leaving the key in the chuck.
- Picking up an edge without compensating the finder radius, or in the wrong direction.
- Facing with an out-of-tram head: stepped surface.
- Forgetting screw backlash when coming back to a dimension.
- Mixing up diameter and radius dial readings.

## Checklist

- [ ] No gloves, loose sleeves, jewellery or loose hair; safety glasses; chuck key out
- [ ] Chuck guard in place; e-stop within reach
- [ ] Mill head square on an indicator, rechecked after clamping
- [ ] Vise indicated in before an important setup
- [ ] Edge finder: offset by the **radius** (not the diameter), in the right direction
- [ ] Tailstock checked on a test bar before turning between centres
- [ ] Threading: gearbox pitch, tool at 60° on a gauge, test thread on a scrap
- [ ] Dials read as diameter or radius for that machine, backlash taken up in the same direction

## FAQ

### Why learn manual machining if the shop is all CNC?
Because you understand cutting, workholding and measuring better. And because a one-off or a repair is often faster by hand than by programming. See [[careers-quebec]] for training in Quebec.

## For Michaël to review

- The shop’s manual machines (brand, diameter or radius dial) to use as examples.
- Recommended edge-finder speeds for the model in use.

## Sources

- [INRS — Le tour (ED 912), safety sheet (French, PDF)](https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-912.pdf), consulted November 28, 2026.
- [Polytechnique Montréal — Safety sheet: manual lathes (French, PDF)](https://share.polymtl.ca/alfresco/service/api/path/content;cm:content/workspace/SpacesStore/Company%20Home/Sites/sante-et-securite-au-travail-web/documentLibrary/sante_securite_web/risques_SST/securite_machines/02_references_externes_securite_machines/fiche_securite_tours_conventionnels.pdf?guest=true).
- [CNESST — Guide: fixed guards and safety distances (French, PDF)](https://www.cnesst.gouv.qc.ca/sites/default/files/documents/securite-machines-phenomenes-dangereux.pdf).
