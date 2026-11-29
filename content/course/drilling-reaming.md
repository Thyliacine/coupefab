voice: machinist
prereq: shop-math, gcode
=== fr
intro: Un foret carbure pointé à 90° casse souvent au premier trou : les coins attaquent avant le centre. C’est pour ça qu’il faut soigner les trois étapes d’un trou : le pointage, l’évacuation des copeaux et la finition à la cote. Bien faites, elles rendent le perçage presque ennuyeux, et c’est exactement ce qu’on veut.
learn:
- Choisir le pointage selon l’angle de pointe du foret
- Calculer la longueur de pointe et le Z d’un trou borgne ou débouchant
- Choisir entre G81, G82, G83 et G73
- Trouver le bon foret de taraudage et aléser un trou tolérancé
key:
- Pour un foret carbure, l’angle de pointage doit être égal ou supérieur à l’angle de pointe du foret.
- La profondeur du dessin est au plein diamètre : ajoutez la longueur de pointe (≈ 0,3 × D à 118°).
- Foret de taraudage métrique à pas gros ≈ diamètre − pas ; les tarauds à refouler demandent plus gros.
- Un trou tolérancé se perce sous-cote, puis s’alèse.
tips:
- Un foret qui crie ou des copeaux bleuis dans les goujures : passez au brise-copeaux ou au débourrage avant de toucher à l’avance.
- Ressortez l’alésoir à l’avance, jamais en rapide.
quiz:
? Quel foret pour un taraud à coupe M10 × 1,5 ?
- 9,0 mm
+ 8,5 mm
- 8,0 mm
= 10 − 1,5 = 8,5 mm, comme dans les tables des fabricants.
? Vous pointez avant un foret carbure à 140°. Quel angle de foret à pointer ?
- 90°
- 118°
+ 140° ou un peu plus
= Le centre du foret doit toucher en premier ; un angle plus petit fait attaquer les coins.
? Un trou profond dont les copeaux bourrent : quel cycle ?
- G81
- G82
+ G83
= G83 ressort complètement l’outil à chaque passe pour vider les copeaux.
=== en
intro: A carbide drill spotted at 90° often breaks on the first hole: the corners hit before the centre. That’s why the three steps of a hole deserve attention: the spot, chip evacuation and finishing to size. Done right, they make drilling almost boring, and that’s exactly what you want.
learn:
- Pick the spot angle for the drill’s point angle
- Work out tip length and Z for a blind or through hole
- Choose between G81, G82, G83 and G73
- Find the right tap drill and ream a toleranced hole
key:
- For a carbide drill, the spot angle should be equal to or larger than the drill’s point angle.
- The print depth is full diameter: add the tip length (≈ 0.3 × D at 118°).
- Coarse metric tap drill ≈ diameter − pitch; form taps need a bigger drill.
- A toleranced hole is drilled undersize, then reamed.
tips:
- A squealing drill or blued chips in the flutes: switch to chip-break or full peck before touching the feed.
- Retract the reamer at feed, never in rapid.
quiz:
? What drill for an M10 × 1.5 cutting tap?
- 9.0 mm
+ 8.5 mm
- 8.0 mm
= 10 − 1.5 = 8.5 mm, as in the tool makers’ charts.
? You’re spotting before a 140° carbide drill. Which spot angle?
- 90°
- 118°
+ 140° or a little more
= The drill’s centre must touch first; a smaller angle makes the corners hit.
? A deep hole whose chips are packing: which cycle?
- G81
- G82
+ G83
= G83 fully retracts the tool every peck to clear the chips.
