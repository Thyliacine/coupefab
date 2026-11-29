voice: mechanic
prereq: plasma-troubleshooting
=== fr
intro: Un THC qui chasse, c’est une torche qui monte et descend sans arrêt, ou qui plonge dans les coins. Avant de toucher au gain, on regarde les consommables et la tension de consigne : la tension d’arc monte avec l’usure, et le THC fait exactement ce qu’on lui demande.
key:
- Plongée dans les coins : la machine ralentit, la tension monte ; activez l’anti-plongée.
- Oscillation continue : gain trop élevé, bruit électrique ou consigne instable.
- Torche qui monte peu à peu : consommables usés ou consigne trop haute.
- Anti-plongée sur la vitesse : à 90 % d’une coupe à 2 540 mm/min, le THC se bloque sous 2 286 mm/min.
tips:
- Notez la tension réelle avec des consommables neufs : c’est votre référence.
- Séparez les câbles de la torche des câbles de signal pour réduire le bruit.
quiz:
? La torche plonge dans les coins. Cause ?
+ La vitesse baisse, la tension monte et le THC descend
- La tôle est trop mince
- Le kerf est faux
= L’anti-plongée bloque la hauteur quand la vitesse chute.
? La torche monte peu à peu pendant la coupe. Premier suspect ?
- Le DXF
+ Des consommables usés
- La vitesse des rapides
= La tension d’arc augmente avec l’usure.
? Oscillation continue. Que réduire ?
+ Le gain ou la sensibilité du THC
- La pression d’air à zéro
- L’épaisseur
= Un gain trop élevé fait chasser la hauteur.
? Coupe à 2 540 mm/min, VAD Threshold à 90 %. Sous quelle vitesse le THC se bloque-t-il ?
- 2 540 mm/min
+ 2 286 mm/min
- 1 778 mm/min
= 2 540 × 0,90 = 2 286 mm/min.
? Dans QtPlasmaC, quand le THC devient-il actif après le perçage ?
- Dès que l’arc est transféré
+ À 99,9 % de la vitesse de coupe, puis après le THC Delay
- Après la première entrée seulement
= La documentation l’explique : on laisse la tension se stabiliser.
=== en
intro: A hunting THC is a torch that bobs up and down nonstop, or dives in corners. Before touching gain, look at consumables and the set voltage: arc voltage rises with wear, and the THC does exactly what it’s told.
key:
- Diving in corners: the machine slows, voltage rises; turn on anti-dive.
- Continuous oscillation: gain too high, electrical noise or unstable setpoint.
- Torch slowly rising: worn consumables or setpoint too high.
- Velocity anti-dive: at 90% of a 100 in/min cut, the THC locks below 90 in/min.
tips:
- Record actual voltage with new consumables: that’s your baseline.
- Route torch leads away from signal cables to cut noise.
quiz:
? The torch dives in corners. Cause?
+ Speed drops, voltage rises and the THC lowers the torch
- Sheet too thin
- Wrong kerf
= Anti-dive locks height when speed drops.
? The torch slowly climbs during the cut. First suspect?
- The DXF
+ Worn consumables
- Rapid speed
= Arc voltage rises with wear.
? Constant oscillation. What do you reduce?
+ THC gain or sensitivity
- Air pressure to zero
- Thickness
= Too much gain makes the height hunt.
? Cutting at 100 in/min, VAD Threshold at 90%. Below what speed does the THC lock?
- 100 in/min
+ 90 in/min
- 70 in/min
= 100 × 0.90 = 90 in/min.
? In QtPlasmaC, when does the THC become active after the pierce?
- As soon as the arc transfers
+ At 99.9% of cut feed rate, then after the THC Delay
- Only after the first lead-in
= The documentation explains it: the voltage is allowed to settle.
