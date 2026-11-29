voice: machinist
prereq: cnc-lathe, reading-drawings-gdt
=== fr
intro: Une pièce peut respecter le Ra du dessin et se faire quand même retourner parce qu’elle « n’a pas l’air belle ». C’est pour ça qu’il faut traiter l’état de surface comme une cote : lire la valeur, calculer ce que l’avance et la plaquette vont donner, et mesurer dans le bon sens.
learn:
- Lire Ra, Rz, les classes N et les micro-pouces
- Prévoir la rugosité au tour avec l’avance et le rayon de bec
- Calculer la hauteur de crête d’une fraise hémisphérique
- Mesurer correctement au rugosimètre ou au comparateur
key:
- Ra en µm × 39,37 ≈ Ra en µpo ; N7 = 1,6 µm = 63 µpo.
- Au tour, Rmax ≈ fn² × 1000 / (8 × rε) ; diviser l’avance par √2 divise la rugosité par deux.
- Si le fini réel est pire que le calcul, cherchez d’abord les vibrations et l’usure.
- On mesure perpendiculairement aux stries.
tips:
- Une plaquette planeuse (wiper) permet souvent de garder l’avance et d’améliorer le fini.
- Ne jugez jamais un fini au reflet.
quiz:
? Une plaquette de rayon 0,8 mm à 0,2 mm/tr donne un Ra théorique d’environ :
- 0,4 µm
+ 1,6 µm
- 6,3 µm
= Rmax ≈ 6,25 µm et Ra ≈ Rmax / 4 ≈ 1,6 µm. Sandvik publie 1,62 µm mesuré dans ces conditions avec une plaquette standard (0,37 µm avec une plaquette wiper WMX).
? Ra 3,2 µm correspond à environ :
- 32 µpo
+ 125 µpo
- 250 µpo
= 3,2 × 39,37 ≈ 126, arrondi à 125 µpo (classe N8).
? Le fini est pire que prévu et une stridulation aiguë accompagne la coupe. Premier suspect ?
- L’avance trop basse
+ Les vibrations (broutage)
- Le rayon de bec trop grand
= Un bruit aigu et des stries régulières pointent vers le broutage : rigidité, porte-à-faux, régime.
=== en
intro: A part can meet the print’s Ra and still come back because it “doesn’t look right”. That’s why surface finish should be treated like a dimension: read the value, work out what the feed and insert will give, and measure in the right direction.
learn:
- Read Ra, Rz, N grades and microinches
- Predict roughness on the lathe from feed and nose radius
- Work out the scallop height of a ball end mill
- Measure correctly with a profilometer or comparator
key:
- Ra in µm × 39.37 ≈ Ra in µin; N7 = 1.6 µm = 63 µin.
- On the lathe, Rmax ≈ fn² × 1000 / (8 × rε); dividing feed by √2 halves the roughness.
- If the real finish is worse than the maths, look for chatter and wear first.
- Measure across the lay.
tips:
- A wiper insert often lets you keep the feed and still improve the finish.
- Never judge a finish by its shine.
quiz:
? A 0.8 mm nose radius at 0.2 mm/rev gives a theoretical Ra of about:
- 0.4 µm
+ 1.6 µm
- 6.3 µm
= Rmax ≈ 6.25 µm and Ra ≈ Rmax / 4 ≈ 1.6 µm. Sandvik publishes 1.62 µm measured under these conditions with a standard insert (0.37 µm with a WMX wiper insert).
? Ra 3.2 µm is about:
- 32 µin
+ 125 µin
- 250 µin
= 3.2 × 39.37 ≈ 126, rounded to 125 µin (grade N8).
? Finish is worse than expected and the cut squeals. First suspect?
- Feed too low
+ Vibration (chatter)
- Nose radius too large
= A high-pitched noise and regular marks point to chatter: rigidity, stick-out, rpm.
