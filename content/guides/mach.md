---
id: mach
hub: software
group: control
order: 10
mono: M4
nav: Mach3 / Mach4 | Mach3 / Mach4
kicker: Logiciel · commande | Software · control
level: intermediaire
schema: Article
tags: mach3, mach4, machpro, machlabs, newfangled, control software, motion controller, ess, smoothstepper, plugin, steps per unit, plasma, thc, screen set, retrofit
related: linuxcnc, post-processors, gcode, ugs-grbl
fr_slug: mach3-mach4
en_slug: mach3-mach4
fr_title: Mach3, Mach4 et MachPro : où en est le logiciel de commande CNC sur PC
en_title: Mach3, Mach4 and MachPro: where the PC CNC control software stands
fr_desc: Statut actuel de Mach3 (plus mis à jour), Mach4 Hobby et Industrial (maintenance) et MachPro, rôle du contrôleur de mouvement, et ce qu’il faut vérifier avant de moderniser une vieille machine sous Mach3.
en_desc: Current status of Mach3 (no longer updated), Mach4 Hobby and Industrial (maintenance) and MachPro, the role of the motion controller, and what to check before upgrading an old Mach3 machine.
codes: mach
reviewed: 2026-11-28
---
=== fr
La famille **Mach** pilote depuis longtemps des tables plasma, des routeurs et des fraiseuses converties, à partir d’un PC Windows. Beaucoup de machines usagées tournent encore sous Mach3, et elles coupent très bien. Avant de toucher à une de ces machines, faites l’inventaire et la sauvegarde ; ensuite seulement, décidez de garder, de migrer ou de changer de commande. Ce guide donne la marche à suivre.

## Module 1 — Comment la chaîne fonctionne

| Maillon | Rôle |
|---|---|
| **Logiciel Mach** (sur le PC) | Lit le G-code, affiche l’écran, gère les macros et les décalages |
| **Plugin** | Le pilote qui fait parler Mach avec le contrôleur |
| **Contrôleur de mouvement** (Ethernet SmoothStepper, cartes Vital Systems, PMDX, M31…) | Génère les impulsions pas/direction et lit les entrées (fins de course, sonde, THC) |
| **Variateurs et moteurs** | Font bouger les axes |

Mach3 a été conçu d’abord pour le **port parallèle**, qui a pratiquement disparu des PC récents. Mach4 a besoin d’un plugin et d’une carte de contrôle de mouvement ; l’éditeur ne recommande pas le port parallèle seul avec Mach4.

> [!WARN] Le **plugin** doit être compatible avec la version exacte de Mach **et** le micrologiciel du contrôleur. Mettre à jour un seul des trois peut arrêter la machine. Vérifiez la liste du fabricant du contrôleur avant toute mise à jour.

## Module 2 — Où en sont les produits (vérifié le 28 novembre 2026)

| Produit | Statut chez MachLabs |
|---|---|
| **Mach3** | Classé « Legacy » ; encore vendu, plus développé |
| **Mach4 Hobby / Industrial** | Classés « Legacy » ; licence liée à l’identifiant du PC (PC ID) |
| **MachPro** | Produit recommandé par l’éditeur ; Windows 10 et 11 seulement ; le contrôleur M31 est le seul « certifié » |

L’éditeur s’appelle maintenant **MachLabs**. Passer de Mach3 ou Mach4 à MachPro demande une **nouvelle licence** ; depuis Mach3, il faut aussi refaire la configuration de la machine. Certains contrôleurs des anciennes installations ne sont pas pris en charge par MachPro.

> [!NOTE] Une licence Mach4 ou MachPro fonctionne sur le PC dont vous avez fourni l’identifiant. Changer de PC de commande veut dire gérer la licence : prévoyez-le avant que le vieux PC lâche.

## Module 3 — L’inventaire avant de toucher à quoi que ce soit

Une machine qui marche est une configuration qui marche. Documentez-la au complet :

- [ ] Copie de **tout** le dossier Mach (profils, macros, écrans, plugins, licence) sur une clé USB
- [ ] Une image disque du PC de commande si possible
- [ ] Marque et modèle du **contrôleur de mouvement**, version du plugin et du micrologiciel
- [ ] Pour chaque axe : **pas par unité**, vitesse, accélération, sens, broches de pas et de direction
- [ ] Entrées et sorties : fins de course, retour à l’origine, arrêt d’urgence, sonde, THC, relais de torche ou de broche
- [ ] Le post FAO utilisé (SheetCam, Fusion…) et un programme connu qui fonctionne — voir [[post-processors]]

> [!TIP] Prenez en photo chaque écran de configuration (Motor Tuning, Ports and Pins, Homing/Limits). C’est plus rapide que de tout recopier, et c’est la référence la plus simple quand on reconfigure sur une autre commande.

## Module 4 — Les pas par unité : le réglage qui fait la cote

Le contrôleur envoie des impulsions ; Mach doit savoir combien d’impulsions donnent 1 mm (ou 1 po).

**Vis à billes** : pas par unité = (pas par tour du moteur × micropas) ÷ pas de la vis.
**Courroie** : pas par unité = (pas par tour × micropas) ÷ (nombre de dents × pas de la courroie).
**Crémaillère** : on divise par la distance parcourue pour un tour du pignon (avec la réduction s’il y en a une).

> [!EXAMPLE] **Deux axes, deux calculs.**
> - Axe Z sur vis de 5 mm de pas, moteur 200 pas/tour, variateur à 10 micropas : 200 × 10 ÷ 5 = **400 pas/mm**.
> - Axe X sur courroie GT2 (pas de 2 mm) et poulie de 20 dents, même moteur et variateur : 2 000 ÷ (20 × 2) = **50 pas/mm**.
> Vérification : commandez un déplacement de 100 mm et mesurez-le avec une règle ou un comparateur. Si la machine fait 99,6 mm, nouveau réglage = 400 × 100 ÷ 99,6 ≈ 401,6 pas/mm. Si l’écart est gros (le double, la moitié), cherchez d’abord un réglage de micropas ou un pas de vis erroné.

> [!WARN] Ne corrigez pas un problème mécanique avec les pas par unité. Une courroie qui saute ou une vis avec du jeu donne une erreur qui varie d’une fois à l’autre ; un mauvais réglage donne une erreur proportionnelle et répétable.

## Module 5 — Garder, migrer ou remplacer

| Situation | Piste |
|---|---|
| Machine Mach3 qui fonctionne, PC stable | Garder ; sauvegarder ; ne pas mettre à jour Windows ou le plugin sans raison |
| PC qui vieillit, matériel encore bon | Préparer un PC de rechange identique avec la même configuration, testé |
| Besoin de nouvelles fonctions, matériel récent | Évaluer MachPro avec un contrôleur pris en charge |
| Plasma avec contrôle de hauteur | Vérifier la compatibilité THC (plugin, écran) avant de changer quoi que ce soit — voir [[thc-hunting]] |
| Envie de logiciel libre | [[linuxcnc]] |
| Commande sans PC | [[masso]] ou [[centroid-acorn]] |
| Petit routeur ou laser | Une carte grbl/grblHAL avec [[ugs-grbl]] |

## Module 6 — Premier démarrage après une migration

1. **Arrêt d’urgence** d’abord : il doit couper le mouvement avant tout autre test.
2. **Sens des axes** en déplacement manuel lent (jog) : X+ vers la droite, Y+ vers l’arrière, Z+ vers le haut, sur une fraiseuse classique.
3. **Fins de course** : déclenchez chacune à la main, regardez l’entrée réagir à l’écran.
4. **Retour à l’origine** (homing) : vitesse réduite, main sur l’arrêt d’urgence.
5. **Limites logicielles** (soft limits) une fois l’origine fiable.
6. **Pas par unité** vérifiés sur 100 mm (module 4).
7. **Programme connu**, à vide, Z relevé au-dessus de la pièce.

> [!WARN] Sur une table plasma, testez le relais de torche et le THC **sans** allumer l’arc (ou sans gaz) avant le premier vrai perçage.

## Erreurs fréquentes

| Erreur | Conséquence | Correction |
|---|---|---|
| Mettre à jour Mach, le plugin ou Windows sans sauvegarde | Machine arrêtée | Sauvegarde complète d’abord, une mise à jour à la fois |
| Pas par unité recopiés sans vérifier | Cotes fausses en proportion | Déplacement de 100 mm mesuré |
| Croire que tout contrôleur suit MachPro | Contrôleur non pris en charge | Liste de compatibilité de MachLabs |
| Oublier le post FAO | Programmes qui ne tournent plus | Garder le post et un programme témoin |
| Licence liée à un PC qui lâche | Machine sans commande | Prévoir le transfert de licence |

## FAQ

### Puis-je installer Mach3 sur Windows 11 ?
Mach3 n’est plus développé et date d’une époque Windows bien antérieure. La compatibilité dépend surtout du contrôleur de mouvement et de son plugin. Testez sur un PC de rechange avant de remplacer un PC qui fonctionne.

### Mes profils Mach3 passent-ils dans MachPro ?
Pas directement : la migration depuis Mach3 demande de refaire la configuration. D’où l’intérêt des photos et de l’inventaire du module 3.

### Le port parallèle suffit-il ?
Pour Mach3 sur un vieux PC qui fonctionne, il peut rester en service. Pour une nouvelle installation, utilisez un contrôleur de mouvement externe.

## À valider en atelier (Michaël)

- Retour sur une migration Mach3 réelle (contrôleur, plugin, temps passé).
- Les contrôleurs les plus courants sur les machines usagées vues en atelier.

## Sources

- [MachLabs (Mach3, Mach4, MachPro)](https://www.mach-labs.com/), consulté le 28 novembre 2026.
- [MachLabs — FAQ MachPro (licences, mise à niveau, Windows)](https://www.mach-labs.com/resources/faqs/), consulté le 28 novembre 2026.
- [MachLabs — Mach4 Hobby (plugin, port parallèle, licence par PC)](https://www.mach-labs.com/product/mach4-hobby/), consulté le 28 novembre 2026.
- [MachLabs — MachPro (contrôleurs certifiés)](https://www.mach-labs.com/product/machpro/), consulté le 28 novembre 2026.
- [Warp9 TD — What is a SmoothStepper](https://w9td.com/index.php/gettingstarted/what-is-a-smoothstepper), consulté le 28 novembre 2026.
- [LinuxCNC — StepConf (pas moteur, micropas, rapport de poulies, pas de vis)](https://linuxcnc.org/docs/stable/html/config/stepconf.html) : source indépendante pour le calcul des pas par unité. Consulté le 28 novembre 2026.

=== en
The **Mach** family has long run plasma tables, routers and converted mills from a Windows PC. Plenty of used machines still run Mach3, and they cut just fine. Before touching one of these machines, take inventory and back up; only then decide whether to keep, migrate or change control. This guide gives the steps.

## Module 1 — How the chain works

| Link | Role |
|---|---|
| **Mach software** (on the PC) | Reads G-code, shows the screen, handles macros and offsets |
| **Plugin** | The driver that lets Mach talk to the controller |
| **Motion controller** (Ethernet SmoothStepper, Vital Systems, PMDX, M31 boards…) | Generates step/direction pulses and reads inputs (limits, probe, THC) |
| **Drives and motors** | Move the axes |

Mach3 was designed first for the **parallel port**, which has all but disappeared from modern PCs. Mach4 needs a plugin and a motion control board; the publisher doesn’t recommend the parallel port alone with Mach4.

> [!WARN] The **plugin** must match the exact Mach version **and** the controller firmware. Updating just one of the three can stop the machine. Check the controller maker’s list before any update.

## Module 2 — Where the products stand (checked November 28, 2026)

| Product | Status at MachLabs |
|---|---|
| **Mach3** | Listed as “Legacy”; still sold, no longer developed |
| **Mach4 Hobby / Industrial** | Listed as “Legacy”; licence tied to the PC ID |
| **MachPro** | The publisher’s recommended product; Windows 10 and 11 only; the M31 controller is the only “certified” one |

The publisher is now **MachLabs**. Moving from Mach3 or Mach4 to MachPro needs a **new licence**; from Mach3 you also have to redo the machine configuration. Some controllers from older installs aren’t supported by MachPro.

> [!NOTE] A Mach4 or MachPro licence works on the PC whose ID you supplied. Changing control PC means dealing with the licence: plan for it before the old PC dies.

## Module 3 — Inventory before touching anything

A machine that works is a configuration that works. Document all of it:

- [ ] Copy of the **whole** Mach folder (profiles, macros, screens, plugins, licence) on a USB stick
- [ ] A disk image of the control PC if possible
- [ ] Make and model of the **motion controller**, plugin and firmware versions
- [ ] For each axis: **steps per unit**, velocity, acceleration, direction, step and direction pins
- [ ] Inputs and outputs: limits, home, E-stop, probe, THC, torch or spindle relay
- [ ] The CAM post used (SheetCam, Fusion…) and a known-good program — see [[post-processors]]

> [!TIP] Photograph every configuration screen (Motor Tuning, Ports and Pins, Homing/Limits). It’s quicker than copying everything down, and it’s the simplest reference when you reconfigure on another control.

## Module 4 — Steps per unit: the setting that makes the size

The controller sends pulses; Mach needs to know how many pulses make 1 mm (or 1 in).

**Ball screw**: steps per unit = (motor steps per rev × microsteps) ÷ screw lead.
**Belt**: steps per unit = (steps per rev × microsteps) ÷ (number of teeth × belt pitch).
**Rack**: divide by the distance travelled for one pinion revolution (including any reduction).

> [!EXAMPLE] **Two axes, two calculations.**
> - Z axis on a 5 mm lead screw, 200 step/rev motor, drive at 10 microsteps: 200 × 10 ÷ 5 = **400 steps/mm**.
> - X axis on a GT2 belt (2 mm pitch) and 20-tooth pulley, same motor and drive: 2,000 ÷ (20 × 2) = **50 steps/mm**.
> Check: command a 100 mm move and measure it with a rule or dial indicator. If the machine moves 99.6 mm, new setting = 400 × 100 ÷ 99.6 ≈ 401.6 steps/mm. If the error is large (double, half), first look for a wrong microstep setting or screw lead.

> [!WARN] Don’t fix a mechanical problem with steps per unit. A skipping belt or a screw with backlash gives an error that changes from one move to the next; a wrong setting gives a proportional, repeatable error.

## Module 5 — Keep, migrate or replace

| Situation | Option |
|---|---|
| Working Mach3 machine, stable PC | Keep it; back up; don’t update Windows or the plugin without a reason |
| Ageing PC, hardware still good | Prepare an identical spare PC with the same configuration, tested |
| Need new features, recent hardware | Evaluate MachPro with a supported controller |
| Plasma with height control | Check THC compatibility (plugin, screen) before changing anything — see [[thc-hunting]] |
| Want open source | [[linuxcnc]] |
| PC-free control | [[masso]] or [[centroid-acorn]] |
| Small router or laser | A grbl/grblHAL board with [[ugs-grbl]] |

## Module 6 — First start-up after a migration

1. **E-stop** first: it must kill motion before any other test.
2. **Axis direction** with slow jogs: X+ to the right, Y+ to the back, Z+ up, on a typical mill.
3. **Limit switches**: trip each by hand and watch the input react on screen.
4. **Homing**: reduced speed, hand on the E-stop.
5. **Soft limits** once homing is reliable.
6. **Steps per unit** checked over 100 mm (module 4).
7. **Known program**, dry, Z raised above the part.

> [!WARN] On a plasma table, test the torch relay and THC **without** striking the arc (or without gas) before the first real pierce.

## Common mistakes

| Mistake | Consequence | Fix |
|---|---|---|
| Updating Mach, the plugin or Windows without a backup | Machine down | Full backup first, one update at a time |
| Steps per unit copied without checking | Sizes off in proportion | Measured 100 mm move |
| Assuming any controller runs MachPro | Unsupported controller | MachLabs compatibility list |
| Forgetting the CAM post | Programs no longer run | Keep the post and a test program |
| Licence tied to a dying PC | Machine with no control | Plan the licence transfer |

## FAQ

### Can I install Mach3 on Windows 11?
Mach3 is no longer developed and dates from a much earlier Windows era. Compatibility depends mostly on the motion controller and its plugin. Test on a spare PC before replacing one that works.

### Do my Mach3 profiles carry over to MachPro?
Not directly: migrating from Mach3 means redoing the configuration. Hence the photos and inventory in module 3.

### Is the parallel port enough?
For Mach3 on an old PC that works, it can stay in service. For a new install, use an external motion controller.

## For Michaël to review

- Feedback on a real Mach3 migration (controller, plugin, time spent).
- The most common controllers on used machines seen in the shop.

## Sources

- [MachLabs (Mach3, Mach4, MachPro)](https://www.mach-labs.com/), accessed November 28, 2026.
- [MachLabs — MachPro FAQ (licences, upgrades, Windows)](https://www.mach-labs.com/resources/faqs/), consulted November 28, 2026.
- [MachLabs — Mach4 Hobby (plugin, parallel port, per-PC licence)](https://www.mach-labs.com/product/mach4-hobby/), consulted November 28, 2026.
- [MachLabs — MachPro (certified controllers)](https://www.mach-labs.com/product/machpro/), consulted November 28, 2026.
- [Warp9 TD — What is a SmoothStepper](https://w9td.com/index.php/gettingstarted/what-is-a-smoothstepper), consulted November 28, 2026.
- [LinuxCNC — StepConf (motor steps, microstepping, pulley ratio, leadscrew pitch)](https://linuxcnc.org/docs/stable/html/config/stepconf.html): independent source for the steps-per-unit calculation. Consulted November 28, 2026.
