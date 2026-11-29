---
id: gibbscam
hub: software
group: cam
order: 41
mono: Gb
nav: GibbsCAM | GibbsCAM
kicker: Logiciel · FAO | Software · CAM
level: intermediaire
schema: Article
tags: gibbscam, sandvik, cambrio, multi-task machining, mtm, swiss, mill-turn, 2.5 axis, production milling, post processor, machine simulation
related: esprit, swiss-turn-mill, mastercam-2d, post-processors
fr_slug: gibbscam-fao
en_slug: gibbscam-cam
fr_title: GibbsCAM : FAO de production, du fraisage 2,5 axes au multitâche
en_title: GibbsCAM: production CAM, from 2.5-axis milling to multitasking
fr_desc: GibbsCAM (Sandvik) : interface orientée atelier, modules fraisage, tournage et multitâche (MTM) pour tours-fraiseurs et suisses, synchronisation et posts fournis. Démarche, forces, limites et comparaison.
en_desc: GibbsCAM (Sandvik): shop-floor oriented interface, milling, turning and multitask (MTM) modules for turn-mills and Swiss-types, synchronization and supplied posts. Workflow, strengths, limits and comparison.
reviewed: 2026-11-28
---
=== fr
**GibbsCAM** est une FAO pensée pour l’atelier : on travaille sur la pièce avec des fenêtres d’opérations visuelles plutôt qu’avec de longs arbres de paramètres. Elle couvre le fraisage 2,5 et 3 axes, le tournage, le 5 axes, l’électroérosion à fil et surtout le **multitâche** (*Multi-Task Machining*, MTM) pour les tours-fraiseurs et les décolleteuses suisses. GibbsCAM fait partie de Sandvik depuis l’achat de Cambrio en octobre 2021 ; la version courante est **GibbsCAM 2027**. Ce guide présente l’offre, la démarche de programmation, ce qui fait réussir le multitâche et comment évaluer le logiciel avant d’acheter.

## Module 1 — L’offre

| Produit (nom actuel) | Pour quoi |
|---|---|
| GO Milling | Fraisage 2,5 et 3 axes, perçage, filetage |
| GO Turning | Tournage 2 axes |
| GO MTM | Tours-fraiseurs multi-broches, multi-tourelles, synchronisation |
| GO Swiss | Décolleteuses suisses |
| GO 5-Axis | Usinage 4 et 5 axes |
| GO Wire EDM | Électroérosion à fil |
| GO Viewer and Operator | Consultation et préparation côté atelier |

Options proposées autour : gestion d’outils (ToolManageriQ), optimisation et simulation tierces (Vericut), programmation automatique (up2parts). Les noms et les découpages de licence évoluent : vérifiez l’offre exacte auprès du revendeur.

> [!NOTE] GibbsCAM 2026 a introduit un nouveau moteur d’usinage 3D avancé basé sur la technologie ModuleWorks, selon l’éditeur ; la 2027 poursuit sur la lisibilité, la simulation et le multi-axes.

## Module 2 — Démarche (fraisage 2,5 axes)

1. **Importer** la géométrie (ou la dessiner) et définir le **brut**.
2. **Outils** : les créer ou les tirer de la bibliothèque, avec longueurs de sortie réelles.
3. **Opération** : contour, poche, perçage, filetage… en sélectionnant la géométrie.
4. **Paramètres** : profondeurs, pas, entrées et sorties, dégagements.
5. **Simuler** : enlèvement de matière, puis machine complète si elle est modélisée.
6. **Post-traiter** avec le post de la machine, relire le code, faire un essai à vide.

> [!TIP] Construisez les outils avec la **longueur de sortie réelle** et le porte-outil réel. Une simulation avec un outil plus court que celui qui est dans la broche ne voit pas les collisions du porte-outil.

## Module 3 — Le multitâche (MTM et Swiss)

Sur un tour-fraiseur ou un suisse, plusieurs outils coupent en même temps. La FAO doit savoir ce que fait chaque **flux** (*flow*) et quand il doit attendre l’autre.

| Élément | Ce qu’il faut définir |
|---|---|
| Machine | Broches, contre-broche, tourelles, axes, courses, limites |
| Flux | Quelle tourelle ou quel porte-outil exécute quelles opérations |
| Synchronisation | Codes d’attente entre flux, transferts de pièce, coupes simultanées |
| Post | Post **multi-flux** fait pour le modèle exact et sa commande |
| Simulation | Machine complète, tous flux ensemble |

> [!EXAMPLE] **Pourquoi la synchronisation paie.** Pièce de tour-fraiseur : opérations côté broche principale = 3 min 00 s, côté contre-broche = 2 min 00 s (valeurs d’illustration).
> - En séquence : 3:00 + 2:00 = **5:00** par pièce, plus le transfert.
> - En parallèle, la contre-broche finit la pièce *n* pendant que la principale travaille la pièce *n + 1* : le cycle est limité par le flux le plus long, soit environ **3:00** plus le transfert et les attentes.
> - Équilibrer les flux (déplacer une opération de la principale vers la contre-broche) peut descendre le cycle sous 3:00.
> C’est là que le temps de programmation se gagne ou se perd : une attente mal placée, et une tourelle reste immobile.

> [!WARN] Un post multi-flux « presque bon » est dangereux : une attente manquante peut lancer deux tourelles l’une vers l’autre. Tout changement de post se teste à vide, porte fermée, avance réduite. Voir [[swiss-turn-mill]].

## Module 4 — Forces et limites

| Forces | Limites |
|---|---|
| Interface visuelle, prise en main rapide pour un machiniste | Moins répandue que Mastercam dans certaines régions (recrutement, échanges de fichiers) |
| Multitâche et suisse solides | Coût des modules avancés |
| Posts fournis et maintenus par l’éditeur ou le revendeur | Dépendance au revendeur pour les posts |
| Liens avec l’outillage Sandvik Coromant (par exemple, inserts CoroTurn Prime) | Peu orientée tôle et découpe 2D |

## Module 5 — Évaluer avant d’acheter

1. **Liste des machines** avec marque, modèle et commande exacts. Demandez un post existant et testé pour chacune.
2. **Pièce d’essai réelle** : faites programmer une pièce de votre carnet de commandes pendant la démonstration ; mesurez le temps et lisez le code.
3. **Soutien local** : revendeur au Québec ou en Ontario, langue, délais pour une correction de post.
4. **Formation** : nombre de jours, sur place ou à distance.
5. **Échange CAO** : formats que vous recevez (STEP, Parasolid, SolidWorks natif).
6. **Coût total** : licence, maintenance annuelle, modules, postes.

> [!SHOP] Le post compte autant que le logiciel. Une FAO excellente avec un post qui demande trois corrections manuelles par programme coûte plus cher qu’une FAO moyenne avec un post propre.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Machine multitâche mal définie | Synchronisation fausse, collisions | Modèle machine validé par le revendeur |
| Bibliothèque d’outils pas à jour | Longueurs et avances fausses | Bibliothèque tenue par une personne |
| Post modifié sans essai à vide | Erreur à la première pièce | Essai à vide systématique |
| Simulation sans porte-outil | Collision non vue | Modéliser les porte-outils |
| Choix sur démonstration générique | Surprise en production | Pièce d’essai réelle |

## Liste de vérification

- [ ] Post disponible et testé pour chacune de vos machines
- [ ] Pièce réelle programmée en démonstration
- [ ] Soutien local et délais de correction de post connus
- [ ] Formation prévue
- [ ] Formats CAO compatibles
- [ ] Coût total sur trois ans calculé

## FAQ

### GibbsCAM ou ESPRIT ?
Les deux visent le multitâche et les suisses ; ESPRIT appartient à Hexagon, GibbsCAM à Sandvik. Comparez sur vos machines, vos posts et le soutien local. Voir [[esprit]].

### GibbsCAM fait-il la découpe de tôle ?
Ce n’est pas sa spécialité. Pour la tôle, voir [[sheetcam]] et [[pronest]].

### Existe-t-il une version étudiante ?
GibbsCAM propose une licence étudiante et une édition pour l’enseignement ; voyez le site de l’éditeur pour les conditions.

## À valider en atelier (Michaël)

- Retours d’utilisateurs GibbsCAM dans votre réseau.
- Revendeur et soutien de post disponibles au Québec.

## Sources

- [GibbsCAM — Site officiel (gamme GO)](https://www.gibbscam.com/en), consulté le 28 novembre 2026.
- [GibbsCAM — GO Multi-Task Machining](https://www.gibbscam.com/en/go-multi-task-machining), consulté le 28 novembre 2026.
- [GibbsCAM — Nouveautés (2027)](https://www.gibbscam.com/en/whats-new), consulté le 28 novembre 2026.
- [GibbsCAM — Nouveautés 2026 (moteur 3D ModuleWorks)](https://www.gibbscam.com/en/whats-new-2026), consulté le 28 novembre 2026.
- [Sandvik — Acquisition de Cambrio (GibbsCAM, Cimatron, SigmaNEST)](https://www.home.sandvik/en/news-and-media/news/2021/07/sandvik-to-acquire-leading-cam-software-company-cambrio/), consulté le 28 novembre 2026.
- [Sandvik — Finalisation de l’acquisition de Cambrio (octobre 2021)](https://www.home.sandvik/en/news-and-media/news/2021/10/sandvik-completes-the-acquisition-of-leading-cam-software-company-cambrio/). Consulté le 28 novembre 2026.
- [Metal Supply — Sandvik slutför CAM-affär](https://www.metal-supply.se/article/view/815056/sandvik_slutfor_camaffar) : presse spécialisée, acquisition de Cambrio finalisée. Consulté le 28 novembre 2026.
- [CAMCO (revendeur) — New Advanced 3D Toolpath Engine in GibbsCAM 2026](https://support.camco-ne.com/support/solutions/articles/70000688333-new-advanced-3d-toolpath-engine-in-gibbscam-2026) : moteur 3 axes ModuleWorks. Consulté le 28 novembre 2026.

=== en
**GibbsCAM** is shop-floor CAM: you work on the part through visual operation windows rather than long parameter trees. It covers 2.5- and 3-axis milling, turning, 5-axis, wire EDM and above all **multi-task machining** (MTM) for mill-turns and Swiss-types. GibbsCAM has been part of Sandvik since the Cambrio acquisition in October 2021; the current release is **GibbsCAM 2027**. This guide covers the line-up, the programming workflow, what makes multi-task work, and how to evaluate the software before buying.

## Module 1 — The line-up

| Product (current name) | For |
|---|---|
| GO Milling | 2.5- and 3-axis milling, drilling, threading |
| GO Turning | 2-axis turning |
| GO MTM | Multi-spindle, multi-turret mill-turns, synchronisation |
| GO Swiss | Swiss-type lathes |
| GO 5-Axis | 4- and 5-axis machining |
| GO Wire EDM | Wire EDM |
| GO Viewer and Operator | Viewing and prep on the shop floor |

Options around it: tool management (ToolManageriQ), third-party optimisation and simulation (Vericut), automated programming (up2parts). Names and licence splits change: check the exact offer with the reseller.

> [!NOTE] GibbsCAM 2026 introduced a new advanced 3D machining engine based on ModuleWorks technology, per the publisher; 2027 continues on clarity, simulation and multi-axis.

## Module 2 — Workflow (2.5-axis milling)

1. **Import** the geometry (or draw it) and define the **stock**.
2. **Tools**: create them or pull them from the library, with real stick-out lengths.
3. **Operation**: contour, pocket, drill, thread… by selecting geometry.
4. **Parameters**: depths, stepover, entries and exits, clearances.
5. **Simulate**: material removal, then the full machine if it is modelled.
6. **Post** with the machine’s post, read the code, dry run.

> [!TIP] Build tools with the **real stick-out** and the real holder. A simulation with a tool shorter than the one in the spindle will not see holder collisions.

## Module 3 — Multi-task (MTM and Swiss)

On a mill-turn or Swiss, several tools cut at once. The CAM must know what each **flow** does and when it has to wait for another.

| Item | What to define |
|---|---|
| Machine | Spindles, sub-spindle, turrets, axes, travels, limits |
| Flows | Which turret or gang runs which operations |
| Synchronisation | Wait codes between flows, part transfers, simultaneous cuts |
| Post | A **multi-stream** post built for the exact model and control |
| Simulation | Full machine, all flows together |

> [!EXAMPLE] **Why synchronisation pays.** Mill-turn part: main-spindle operations = 3 min 00 s, sub-spindle = 2 min 00 s (illustrative values).
> - In sequence: 3:00 + 2:00 = **5:00** per part, plus the transfer.
> - In parallel, the sub-spindle finishes part *n* while the main spindle works on part *n + 1*: cycle time is limited by the longest flow, about **3:00** plus transfer and waits.
> - Balancing the flows (moving an operation from main to sub) can bring the cycle under 3:00.
> That is where programming time is won or lost: one badly placed wait and a turret sits idle.

> [!WARN] A multi-stream post that is “almost right” is dangerous: a missing wait can drive two turrets toward each other. Every post change gets a dry run, door closed, feed reduced. See [[swiss-turn-mill]].

## Module 4 — Strengths and limits

| Strengths | Limits |
|---|---|
| Visual interface, quick for a machinist to pick up | Less common than Mastercam in some regions (hiring, file exchange) |
| Strong multi-task and Swiss | Cost of advanced modules |
| Posts supplied and maintained by the publisher or reseller | Reliance on the reseller for posts |
| Links with Sandvik Coromant tooling (for example CoroTurn Prime inserts) | Little focus on sheet and 2D cutting |

## Module 5 — Evaluating before buying

1. **Machine list** with exact make, model and control. Ask for an existing, tested post for each.
2. **Real test part**: have a part from your order book programmed during the demo; time it and read the code.
3. **Local support**: reseller in Quebec or Ontario, language, turnaround for a post fix.
4. **Training**: number of days, on site or remote.
5. **CAD exchange**: formats you receive (STEP, Parasolid, native SolidWorks).
6. **Total cost**: licence, annual maintenance, modules, seats.

> [!SHOP] The post matters as much as the software. Excellent CAM with a post that needs three hand edits per program costs more than average CAM with a clean post.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Multi-task machine badly defined | Wrong synchronisation, collisions | Machine model validated by the reseller |
| Tool library out of date | Wrong lengths and feeds | One person owns the library |
| Post edited without a dry run | Error on the first part | Always dry run |
| Simulation without holders | Collision not seen | Model the holders |
| Choosing on a generic demo | Surprise in production | Real test part |

## Checklist

- [ ] Post available and tested for each of your machines
- [ ] Real part programmed in the demo
- [ ] Local support and post-fix turnaround known
- [ ] Training planned
- [ ] CAD formats compatible
- [ ] Three-year total cost calculated

## FAQ

### GibbsCAM or ESPRIT?
Both target multi-task and Swiss; ESPRIT belongs to Hexagon, GibbsCAM to Sandvik. Compare on your machines, your posts and local support. See [[esprit]].

### Does GibbsCAM do sheet cutting?
Not its specialty. For sheet, see [[sheetcam]] and [[pronest]].

### Is there a student version?
GibbsCAM offers a student licence and a classroom edition; see the publisher’s site for terms.

## For Michaël to review

- Feedback from GibbsCAM users in your network.
- Reseller and post support available in Quebec.

## Sources

- [GibbsCAM — Official site (GO line-up)](https://www.gibbscam.com/en), consulted November 28, 2026.
- [GibbsCAM — GO Multi-Task Machining](https://www.gibbscam.com/en/go-multi-task-machining), consulted November 28, 2026.
- [GibbsCAM — What’s New (2027)](https://www.gibbscam.com/en/whats-new), consulted November 28, 2026.
- [GibbsCAM — What’s New 2026 (ModuleWorks 3D engine)](https://www.gibbscam.com/en/whats-new-2026), consulted November 28, 2026.
- [Sandvik — Cambrio acquisition (GibbsCAM, Cimatron, SigmaNEST)](https://www.home.sandvik/en/news-and-media/news/2021/07/sandvik-to-acquire-leading-cam-software-company-cambrio/), consulted November 28, 2026.
- [Sandvik — Acquisition of Cambrio completed (October 2021)](https://www.home.sandvik/en/news-and-media/news/2021/10/sandvik-completes-the-acquisition-of-leading-cam-software-company-cambrio/). Consulted November 28, 2026.
- [Metal Supply — Sandvik slutför CAM-affär](https://www.metal-supply.se/article/view/815056/sandvik_slutfor_camaffar): trade press, Cambrio acquisition completed. Consulted November 28, 2026.
- [CAMCO (reseller) — New Advanced 3D Toolpath Engine in GibbsCAM 2026](https://support.camco-ne.com/support/solutions/articles/70000688333-new-advanced-3d-toolpath-engine-in-gibbscam-2026): ModuleWorks 3-axis engine. Consulted November 28, 2026.
