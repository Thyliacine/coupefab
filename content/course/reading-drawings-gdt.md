voice: machinist
prereq: shop-math
=== fr
intro: Avant de toucher à la machine, on lit le cartouche. La norme, les unités, la révision et la tolérance générale évitent plus de pièces refusées que n’importe quel outil. Ensuite seulement viennent les références et les cadres de tolérance, avec une question : comment le contrôleur va-t-il mesurer la pièce ?
key:
- Le cartouche d’abord : norme, unités, tolérance générale, matière, révision, projection.
- Les références s’appliquent dans l’ordre : primaire (3 points), secondaire (2), tertiaire (1).
- Une cote absente se demande au client ; elle ne se mesure jamais sur le dessin.
- L’écart de position en diamètre vaut 2 × √(ΔX² + ΔY²) : X 0,06 et Y 0,08 donnent ⌀0,20.
- Avec Ⓜ, la tolérance d’un trou grandit avec son diamètre réel : ⌀10,15 sur un MMC de ⌀10,0 donne ⌀0,1 + 0,15 = ⌀0,25.
tips:
- Surlignez les cotes critiques et les cadres de tolérance avant de programmer : ce sont elles qui dictent le montage.
- Fixez la pièce sur ses références, dans leur ordre, chaque fois que c’est possible.
quiz:
? Une cote manque sur le dessin. Que faire ?
- La mesurer à la règle sur le PDF
+ La demander au client
- Prendre la valeur du modèle sans le dire
= « Ne pas mesurer sur le dessin » : une cote manquante se confirme avec le client.
? Combien de points de contact au minimum pour une référence primaire plane ?
- 1
- 2
+ 3
= Primaire 3 points, secondaire 2, tertiaire 1.
? Que veut dire ⌀0,1 Ⓜ dans un cadre de position ?
+ Zone cylindrique de 0,1 mm de diamètre, au maximum de matière
- Rayon de 0,1 mm
- Planéité de 0,1 mm
= Le ⌀ indique une zone cylindrique ; Ⓜ, la condition au maximum de matière.
? Un trou est décalé de X 0,06 et Y 0,08 mm par rapport à sa position théorique. Quel est l’écart de position exprimé en diamètre ?
- ⌀0,10
- ⌀0,14
+ ⌀0,20
= 2 × √(0,06² + 0,08²) = 2 × 0,10 = ⌀0,20.
? Trou ⌀10,0–10,2, position ⌀0,1 Ⓜ. Le trou mesure ⌀10,15 et l’écart de position est ⌀0,20. La pièce est-elle bonne ?
- Non, ⌀0,20 dépasse ⌀0,1
+ Oui, la tolérance devient ⌀0,25 avec le bonus
- Impossible à dire sans MMT
= Bonus = 10,15 − 10,0 = 0,15 ; tolérance = 0,1 + 0,15 = ⌀0,25 ≥ ⌀0,20. Sans Ⓜ, la pièce serait refusée.
=== en
intro: Before touching the machine, read the title block. The standard, units, revision and general tolerance prevent more rejected parts than any tool. Only then come datums and feature control frames, with one question: how will inspection measure the part?
key:
- Title block first: standard, units, general tolerance, material, revision, projection.
- Datums apply in order: primary (3 points), secondary (2), tertiary (1).
- A missing dimension is asked of the customer; it is never scaled from the drawing.
- Position deviation as a diameter is 2 × √(ΔX² + ΔY²): X 0.06 and Y 0.08 give ⌀0.20.
- With Ⓜ, a hole’s tolerance grows with its actual size: ⌀10.15 against an MMC of ⌀10.0 gives ⌀0.1 + 0.15 = ⌀0.25.
tips:
- Highlight critical dimensions and feature control frames before programming: they drive the fixturing.
- Locate the part on its datums, in order, whenever you can.
quiz:
? A dimension is missing from the print. What should be done?
- Scale it off the PDF
+ Ask the customer
- Quietly use the model’s value
= “Do not scale drawing”: a missing dimension is confirmed with the customer.
? Minimum contact points for a flat primary datum?
- 1
- 2
+ 3
= Primary 3 points, secondary 2, tertiary 1.
? What does ⌀0.1 Ⓜ mean in a position frame?
+ A cylindrical zone 0.1 mm in diameter, at maximum material condition
- A 0.1 mm radius
- 0.1 mm flatness
= ⌀ means a cylindrical zone; Ⓜ means maximum material condition.
? A hole is off its true position by X 0.06 and Y 0.08 mm. What is the position deviation expressed as a diameter?
- ⌀0.10
- ⌀0.14
+ ⌀0.20
= 2 × √(0.06² + 0.08²) = 2 × 0.10 = ⌀0.20.
? Hole ⌀10.0–10.2, position ⌀0.1 Ⓜ. The hole measures ⌀10.15 and the position deviation is ⌀0.20. Is the part good?
- No, ⌀0.20 exceeds ⌀0.1
+ Yes, the tolerance becomes ⌀0.25 with the bonus
- Can’t tell without a CMM
= Bonus = 10.15 − 10.0 = 0.15; tolerance = 0.1 + 0.15 = ⌀0.25 ≥ ⌀0.20. Without Ⓜ, the part would be rejected.
