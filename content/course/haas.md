voice: machinist
prereq: gcode, work-offsets
=== fr
intro: Une Haas ressemble beaucoup à une Fanuc, mais elle a ses habitudes. Le réglage 15, par exemple, exige que le H corresponde au numéro d’outil ; sinon, alarme. G154 ajoute des origines, G187 règle la précision en grande vitesse, et le cahier de programmation Haas donne les formules de vitesse et d’avance.
key:
- G54–G59 comme Fanuc, puis G110–G129 et G154 P1–P99 pour plus d’origines.
- Réglage 15 : le H de G43 doit correspondre au numéro d’outil.
- G187 E règle le compromis précision/vitesse ; le réglage 85 fixe la valeur par défaut.
- Taraudage rigide : avance = RPM ÷ filets par pouce (7/16-14 à 525 tr/min → 37,5 po/min).
tips:
- Gardez la liste de vos réglages modifiés : une mise à jour peut les remettre par défaut.
- Utilisez G154 pour les montages multiples plutôt que de réécrire G54.
quiz:
? Alarme sur T3 M6 G43 H5. Pourquoi ?
+ Le réglage 15 exige H = numéro d’outil
- G43 n’existe pas sur Haas
- La broche est arrêtée
= H5 ne correspond pas à l’outil 3.
? Comment appeler l’origine n° 20 de la plage G154 ?
+ G154 P20
- G74
- G20
= G154 P1–P99 donne 99 origines ; P20 est le même registre que G129.
? À quoi sert G187 ?
- Au filetage
+ Au réglage de précision en grande vitesse
- Au perçage
= Avec E de 0,0001 à 0,25.
? Foret à pointer de 1/2 po à 220 SFM. Vitesse de broche environ ?
- 840 tr/min
+ 1 681 tr/min
- 3 360 tr/min
= 220 × 3,82 ÷ 0,5 ≈ 1 681 tr/min.
? Taraud 7/16-14 en G84 à 525 tr/min. Avance ?
- 7 350 po/min
+ 37,5 po/min
- 3,75 po/min
= 525 ÷ 14 = 37,5 po/min.
=== en
intro: A Haas looks a lot like a Fanuc, but it has its own habits. Setting 15, for example, requires H to match the tool number, or you get an alarm. G154 adds work offsets, G187 sets high-speed accuracy, and the Haas programming workbook gives the speed and feed formulas.
key:
- G54–G59 like Fanuc, then G110–G129 and G154 P1–P99 for more offsets.
- Setting 15: the H in G43 must match the tool number.
- G187 E sets the accuracy/speed trade-off; setting 85 sets the default.
- Rigid tapping: feed = RPM ÷ threads per inch (7/16-14 at 525 rpm → 37.5 in/min).
tips:
- Keep a list of settings you changed: an update can reset them.
- Use G154 for multiple fixtures rather than rewriting G54.
quiz:
? Alarm on T3 M6 G43 H5. Why?
+ Setting 15 requires H = tool number
- G43 doesn’t exist on Haas
- Spindle is stopped
= H5 doesn’t match tool 3.
? How do you call offset number 20 in the G154 range?
+ G154 P20
- G74
- G20
= G154 P1–P99 gives 99 offsets; P20 is the same register as G129.
? What is G187 for?
- Threading
+ High-speed accuracy control
- Drilling
= With E from 0.0001 to 0.25.
? 1/2 in spot drill at 220 SFM. Spindle speed about?
- 840 rpm
+ 1,681 rpm
- 3,360 rpm
= 220 × 3.82 ÷ 0.5 ≈ 1,681 rpm.
? 7/16-14 tap in G84 at 525 rpm. Feed?
- 7,350 in/min
+ 37.5 in/min
- 3.75 in/min
= 525 ÷ 14 = 37.5 in/min.
