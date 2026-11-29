voice: mechanic
prereq: plasma-cutting, thc-hunting
=== fr
intro: LinuxCNC avec QtPlasmaC, c’est une commande plasma très complète et gratuite, mais qui demande du soin au montage. La base : un PC à faible latence ou une carte Mesa, une tension d’arc divisée et isolée (THCAD), puis un fichier de matériaux rempli depuis le tableau de coupe et un anti-plongée activé.
key:
- PC dédié à noyau temps réel ; carte Mesa (choix courant) ou port parallèle sur PC à très faible latence ; version stable 2.9.10.
- Tension d’arc divisée et isolée (Mesa THCAD) ; modes 0, 1, 2 selon Arc OK et THC.
- THC actif à 99,9 % de la vitesse de coupe, après le délai THC ; VAD verrouille sous le seuil.
- Détection de trous : #<holes> = 1 ralentit les trous de moins de 32 mm à 60 %.
tips:
- Testez la latence du PC avant d’installer quoi que ce soit d’autre.
- Mettez la tension d’arc divisée de la source sur une entrée isolée, jamais directement.
quiz:
? Quelle carte d’interface est le choix courant pour le plasma sous LinuxCNC ?
+ Une carte Mesa
- Un port parallèle sur portable
- Une clé USB
= Ethernet ou PCI ; un port parallèle reste possible sur un PC à très faible latence.
? Pourquoi une carte isolée pour la tension d’arc ?
+ La tension d’arc est dangereuse et doit être isolée
- Pour aller plus vite
- Ce n’est pas nécessaire
= La source fournit une tension divisée, à mesurer isolée.
? À quoi sert le seuil VAD ?
+ Bloquer le THC quand la vitesse baisse (anti-plongée)
- Régler le kerf
- Changer d’outil
= Velocity anti-dive.
? Vitesse 2 500 mm/min, VAD 90 %. Sous quelle vitesse le THC se verrouille-t-il ?
- 2 497,5 mm/min
+ 2 250 mm/min
- 1 250 mm/min
= 2 500 × 0,90 = 2 250 mm/min.
=== en
intro: LinuxCNC with QtPlasmaC is a very complete free plasma control, but it needs care to build. The basics: a low-latency PC or a Mesa card, divided and isolated arc voltage (THCAD), then a materials file filled from the cut chart and anti-dive switched on.
key:
- Dedicated real-time PC; a Mesa card (common choice) or a parallel port on a very low-latency PC; stable release 2.9.10.
- Divided, isolated arc voltage (Mesa THCAD); modes 0, 1, 2 depending on Arc OK and THC.
- THC active at 99.9% of cut speed, after the THC delay; VAD locks it below the threshold.
- Hole sensing: #<holes> = 1 slows holes under 32 mm to 60%.
tips:
- Test PC latency before installing anything else.
- Feed the supply’s divided arc voltage to an isolated input, never directly.
quiz:
? Which interface card is the common choice for plasma on LinuxCNC?
+ A Mesa card
- A laptop parallel port
- A USB stick
= Ethernet or PCI; a parallel port is still possible on a very low-latency PC.
? Why an isolated card for arc voltage?
+ Arc voltage is dangerous and must be isolated
- Speed
- It isn’t needed
= The supply provides divided voltage to be measured isolated.
? What does VAD do?
+ Locks THC when speed drops (anti-dive)
- Sets kerf
- Changes tools
= Velocity anti-dive.
? Speed 2,500 mm/min, VAD 90%. Below what speed does the THC lock?
- 2,497.5 mm/min
+ 2,250 mm/min
- 1,250 mm/min
= 2,500 × 0.90 = 2,250 mm/min.
