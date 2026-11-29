voice: machinist
prereq: work-offsets
=== fr
intro: Au routeur, la moitié de la qualité vient du choix de la fraise et de la fixation. Une fraise montante arrache le dessus du contreplaqué ; une descendante le laisse net mais garde les copeaux dans la rainure. On choisit l’hélice selon la matière et la profondeur, on calcule l’avance à partir de la charge de copeau, puis on fixe la pièce pour qu’elle ne bouge pas à la dernière passe.
key:
- Montante : bonne évacuation, dessus arraché ; descendante : dessus net ; compression : deux faces nettes.
- Chaîne : dessin et parcours → envoi du G-code → origine et outils.
- Une charge de copeau trop faible brûle le bois : augmentez l’avance avant de baisser le régime.
- Avance = tr/min × goujures × charge de copeau ; réduire de 25 % à 2 × D de profondeur, de 50 % à 3 × D (Amana).
- Coupe traversante : origine Z sur le martyr, pas sur le panneau.
tips:
- Laissez des attaches ou une peau de 0,3 à 0,5 mm pour les petites pièces, ou utilisez la dépression.
- Faites l’origine Z sur la même surface que dans le FAO : dessus de la pièce ou table.
quiz:
? Quelle fraise pour un dessus de mélamine net en faible profondeur ?
- Montante
+ Descendante
- Simple goujure montante
= La descendante pousse les fibres vers le bas.
? Le bois brûle. Premier réflexe ?
+ Augmenter la charge de copeau (plus d’avance)
- Baisser l’avance
- Ajouter une passe de finition
= Un copeau trop mince frotte et chauffe.
? Panneau plaqué deux faces, découpe traversante. Quelle fraise ?
- Montante
- Descendante
+ Compression
= Elle comprime les deux faces vers le centre.
? Fraise 2 goujures à 18 000 tr/min, charge de 0,0031 po. Quelle avance ?
- 56 po/min
+ Environ 112 po/min
- 310 po/min
= 18 000 × 2 × 0,0031 ≈ 112 po/min.
=== en
intro: On a router, half the quality comes from the bit and the workholding. An up-cut bit tears the top of plywood; a down-cut leaves it clean but packs chips in the slot. Pick the spiral by material and depth, calculate feed from chip load, then hold the part so it can’t move on the last pass.
key:
- Upcut: good evacuation, torn top; downcut: clean top; compression: both faces clean.
- Chain: design and toolpaths → G-code sender → origin and tools.
- A chip load that’s too light burns wood: raise the feed before lowering rpm.
- Feed = RPM × flutes × chip load; cut it 25% at 2 × D depth, 50% at 3 × D (Amana).
- Through cut: Z zero on the spoilboard, not on the panel.
tips:
- Leave tabs or a 0.3 to 0.5 mm onion skin for small parts, or use vacuum.
- Set Z zero on the same surface as in CAM: top of part or table.
quiz:
? Which bit for a clean melamine top at shallow depth?
- Upcut
+ Downcut
- Single-flute upcut
= The downcut pushes fibres down.
? The wood is burning. First move?
+ Raise the chip load (more feed)
- Lower the feed
- Add a finishing pass
= A chip that’s too thin rubs and heats.
? Two-sided veneered panel, through cut. Which bit?
- Upcut
- Downcut
+ Compression
= It compresses both faces toward the centre.
? 2-flute bit at 18,000 RPM, 0.0031 in chip load. Feed?
- 56 in/min
+ About 112 in/min
- 310 in/min
= 18,000 × 2 × 0.0031 ≈ 112 in/min.
