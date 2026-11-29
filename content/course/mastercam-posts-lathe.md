voice: machinist
prereq: post-processors, cnc-lathe
=== fr
intro: Dans Mastercam, le G-code passe par trois pièces : définition machine, définition de commande, post. Le post vient du revendeur, pour votre modèle et votre commande exacts, et il se valide sur une pièce simple. Au tour, trois réglages font tomber les cotes ou casser une pièce : X en diamètre, limite de régime avant G96, une seule compensation de bec.
key:
- Définition machine (axes, courses, composants) + définition de commande (comportement) + post (NCI vers G-code).
- Les posts Mastercam sont fournis et maintenus par le revendeur.
- Vérifiez cycles G71/G76, G96 et limite de régime (G50 ou G92 selon la commande).
- G96 : tr/min = 1 000 × Vc ÷ (π × D) ; à Ø 2 mm et 200 m/min, plus de 31 000 tr/min sans limite.
- Compensation de bec : Ordinateur, Commande, Usure ou Désactivée — une seule à la fois.
tips:
- Définissez le brut, le mandrin et les mors : la simulation de tournage en dépend.
- Gardez un programme de test de tournage pour chaque nouvelle version du post.
quiz:
? Qui fournit habituellement le post Mastercam ?
+ Le revendeur
- Le fabricant de plaquettes
- Le client
= Le revendeur livre et maintient le post avec les définitions.
? Que traduit le post-processeur ?
- Le DXF en modèle 3D
+ Le fichier intermédiaire NCI en G-code
- Le G-code en dessin
= Le NCI devient le G-code de votre commande.
? Pourquoi définir le mandrin et les mors dans Mastercam ?
+ Pour simuler les collisions et les approches correctement
- Pour calculer le prix
- Ce n’est pas utile
= Sans eux, la simulation ne voit pas ce qui peut frapper.
? Vc = 200 m/min, Ø 10 mm. Régime approximatif ?
- 637 tr/min
+ 6 366 tr/min
- 31 831 tr/min
= 1 000 × 200 ÷ (π × 10) ≈ 6 366 tr/min.
=== en
intro: In Mastercam, G-code goes through three pieces: machine definition, control definition, post. The post comes from the reseller, for your exact model and control, and is proven on a simple part. On the lathe, three settings decide whether parts come out right or get thrown: X as diameter, a speed limit before G96, one nose compensation only.
key:
- Machine definition (axes, travels, components) + control definition (behaviour) + post (NCI to G-code).
- Mastercam posts are supplied and maintained by the reseller.
- Check G71/G76 cycles, G96 and the spindle limit (G50 or G92 depending on control).
- G96: RPM = 1,000 × Vc ÷ (π × D); at Ø 2 mm and 200 m/min, over 31,000 RPM without a limit.
- Nose compensation: Computer, Control, Wear or Off — only one at a time.
tips:
- Define stock, chuck and jaws: lathe simulation depends on them.
- Keep a lathe test program for each new post version.
quiz:
? Who usually supplies the Mastercam post?
+ The reseller
- The insert maker
- The customer
= The reseller delivers and maintains the post with the definitions.
? What does the post-processor translate?
- DXF to 3D model
+ The intermediate NCI file into G-code
- G-code into a drawing
= NCI becomes your control’s G-code.
? Why define chuck and jaws in Mastercam?
+ To simulate collisions and approaches correctly
- To compute the price
- It’s pointless
= Without them, the simulation can’t see what might get hit.
? Vc = 200 m/min, Ø 10 mm. Approximate RPM?
- 637 RPM
+ 6,366 RPM
- 31,831 RPM
= 1,000 × 200 ÷ (π × 10) ≈ 6,366 RPM.
