---
id: qualite-air-plasma
hub: shop
order: 46
nav: Air du plasma | Plasma air supply
kicker: Atelier · air comprimé | Shop · compressed air
level: debutant
schema: HowTo
status: brouillon
tags: plasma, air comprime, compressed air, iso 8573, hypertherm, powermax, dew point, point de rosee
related: consumables, plasma-troubleshooting, preventive-maintenance, plasma-cutting
fr_slug: air-comprime-plasma-iso-8573
en_slug: plasma-compressed-air-iso-8573
fr_title: Air comprimé pour le plasma : eau, huile et ISO 8573
en_title: Compressed air for plasma: water, oil and ISO 8573
fr_desc: La classe d’air ISO 8573 n’est pas la même d’un manuel Hypertherm à l’autre. Ce que le Powermax45 SYNC et le Powermax65/85 publient, et quoi vérifier avant de changer les consommables.
en_desc: The ISO 8573 air class is not the same from one Hypertherm manual to the next. What the Powermax45 SYNC and Powermax65/85 publish, and what to check before you blame the consumables.
reviewed: 2026-12-14
---
=== fr
Une coupe plasma moche, des consommables qui meurent vite, une épaisseur qui ne passe plus : Hypertherm écrit que l’air sale fait exactement ça. Ce guide ne donne pas une classe unique « pour tout le plasma ». Il recopie ce que deux manuels Powermax et le manuel d’installation du XPR460 impriment, et il dit comment les lire. Le manuel de **votre** source, à **sa** révision, reste le document qui compte. Les autres marques ont le leur ; il n’est pas recopié ici.

> [!WARN] **Brouillon — à réviser par Michaël.** Les classes et les points de rosée viennent des manuels cités. Deux endroits du manuel Powermax45 SYNC ne donnent pas la même classe : les deux phrases sont rapportées, aucune n’est « corrigée ».

## Module 1 — Ce que l’air sale fait, selon Hypertherm

Le manuel de l’opérateur Powermax65/85 (806650, révision 4) dit que si la qualité de l’alimentation est mauvaise, les vitesses de coupe baissent, la qualité se dégrade, la capacité d’épaisseur diminue et la vie des consommables raccourcit. Le correctif qu’il nomme est une filtration d’air optionnelle, pas un nouveau jeu de consommables en premier.

La section alimentation en gaz du [Powermax45 SYNC](https://xnet.hypertherm.com/docs/en/Powermax45_SYNC_OM/eel1722548629387.html) dit la même chose : l’huile, l’eau, la vapeur et les autres contaminants finissent par endommager les composants internes. Une mauvaise qualité de gaz diminue la qualité et les vitesses de coupe, la capacité d’épaisseur et la vie des consommables. Elle ajoute un avis : certains compresseurs utilisent des lubrifiants synthétiques qui contiennent des esters, et les esters peuvent attaquer le polycarbonate du bol de filtre.

Voir [[consumables]], [[plasma-troubleshooting]] et [[preventive-maintenance]].

## Module 2 — Deux classes, pas une

ISO 8573-1 est la norme que ces manuels citent pour l’air comprimé. Hypertherm imprime la classe **et** les chiffres. On s’en tient aux chiffres imprimés.

| Document ouvert | Classe écrite | Point de rosée écrit | Huile écrite |
|---|---|---|---|
| Powermax65/85, manuel 806650 rév. 4, préparation du gaz | ISO 8573-1:2010 classe 1.2.2 | Inférieur à −40 °C (−40 °F) | Moins de 0,1 mg/m³ (aérosol, liquide et vapeur) |
| Powermax45 SYNC, tableau des caractéristiques, qualité du gaz air (fichier bibliothèque HYP290334) | ISO 8573-1 classe 1.2.2 | Pas répété sur cette ligne | « Clean, dry, oil free » sur la même ligne |
| Powermax45 SYNC, section alimentation en gaz (page en ligne et le même manuel) | ISO 8573-1:2010 classe 1.4.2 | 3 °C (37 °F) | 0,1 mg/m³ (aérosol, liquide et vapeur) |
| XPR460, manuel d’installation, ligne Air | Conforme à 8573-1:2010 classe 1.4.2 | Le tableau de classe 1.4.2 de cette page donne 3 °C (37 °F) | 0,1 mg/m³ |

Les comptes de particules que le Powermax65/85 et la section 1.4.2 du Powermax45 SYNC impriment sont les mêmes : dans 1 m³, au plus 20 000 particules de 0,1 à 0,5 µm, 400 de 0,5 à 1,0 µm, et 10 de 1,0 à 5,0 µm.

L’écart utile sur le plancher est l’eau. −40 °C et +3 °C ne sont pas le même air. Un compresseur qui « sort sec » au toucher peut quand même être au-dessus du point de rosée écrit dans le manuel.

> [!NOTE] Le Powermax45 SYNC porte donc **deux** classes dans le même manuel : 1.2.2 dans le tableau des caractéristiques, 1.4.2 dans la section alimentation, avec un point de rosée de 3 °C. Ce guide ne choisit pas laquelle est « la bonne ». La note de cette section dit de parler au fabricant du compresseur si vous coupez sous 3 °C, ou si vous n’êtes pas sûr que le compresseur respecte la norme. Au Québec, un atelier non chauffé en janvier est exactement ce cas.

Le manuel d’installation du XPR460 demande aussi la classe 1.4.2 pour l’air, et il écrit que les compresseurs doivent enlever l’huile avant d’alimenter le système. Encore une fois : c’est ce système-là, pas une règle pour la table d’à côté.

## Module 3 — Le filtre du bol ne suffit pas

La page [Add more gas filtration](https://xnet.hypertherm.com/docs/en/Powermax45_SYNC_OM/shq1722548629802.html) du Powermax45 SYNC dit que la source a un filtre interne, qu’il faut inspecter l’élément du bol et le remplacer au besoin, et que **ce filtre interne ne remplace pas une filtration externe suffisante**. Elle demande une filtration externe si le milieu est très chaud et humide, ou si le site amène de l’huile, des vapeurs ou d’autres contaminants dans la conduite. Elle ajoute que l’air sale et huileux est la cause de beaucoup de problèmes courants, et que dans certaines conditions il peut annuler la garantie de la source et de la torche.

Le montage qu’elle décrit, et que le manuel Powermax65/85 reprend, est une filtration coalescente en trois étages, **entre** le compresseur et la source :

1. filtre eau et particules ;
2. filtre à huile ;
3. filtre à vapeur d’huile.

Le manuel 65/85 dit d’installer les deux kits externes dans cet ordre pour ne pas endommager la conduite, et qu’une filtration ajoutée peut augmenter la pression minimale d’entrée. Les numéros de kits optionnels imprimés dans ces deux documents : 128647 (élimination d’eau et de saleté, « Eliminizer ») et 428719 (élimination d’huile, d’aérosols d’huile et de saleté). Ce sont des numéros de pièces Hypertherm, pas des prix.

Tout compresseur qui alimente le système doit avoir une filtration qui enlève l’huile. C’est écrit dans la section alimentation du Powermax45 SYNC et dans le tableau d’air du XPR460.

## Module 4 — Boyau et ruban, sur le Powermax45 SYNC seulement

Le manuel Powermax45 SYNC (HYP290334) donne ces règles de boyau pour **cette** source :

- moins de 15 m (50 pi) : diamètre intérieur d’au moins 10 mm (3/8 po) ;
- de 15 m à 30 m (50 à 100 pi) : diamètre intérieur d’au moins 13 mm (1/2 po) ;
- pas de boyau sous 10 mm (3/8 po) : un boyau trop petit nuit à la qualité et au rendement de coupe.

Le même manuel interdit le ruban PTFE sur les joints : il peut boucher valves, régulateurs et torches. Il demande un scellant liquide ou en pâte sur les filets mâles seulement. Ne reportez pas ces diamètres sur une autre source sans ouvrir son manuel.

## Démarche

1. Sortez le manuel de la source qui est sur la table, à la révision que vous avez, et notez la classe ISO 8573 et le point de rosée **imprimés**.
2. Vérifiez que le compresseur enlève l’huile avant la source, pas seulement qu’il « a un filtre ».
3. Si l’atelier est chaud et humide, ou si le bol montre de l’huile, ajoutez la filtration externe dans l’ordre eau, huile, vapeur d’huile.
4. Ensuite seulement, regardez les consommables. L’air sale raccourcit leur vie ; les changer sans sécher l’air recommence le même cycle.

## Erreurs fréquentes

| Ce qu’on voit | Ce que le manuel relie à l’air | Premier geste |
|---|---|---|
| Consommables courts, coupe moins belle, grosse épaisseur qui ne passe plus | Powermax65/85 : qualité d’alimentation mauvaise | Filtration, pas un troisième jeu de buses dans la même heure |
| Bol interne tout seul en juillet humide | Powermax45 SYNC : le filtre interne ne remplace pas l’externe | Filtration entre le compresseur et la source |
| Couper dans un garage non chauffé sous 3 °C | Section 1.4.2 du 45 SYNC : parler au fabricant du compresseur | Ne pas supposer que l’été et janvier sont le même air |
| Ruban PTFE sur le raccord d’air | Avis du manuel 45 SYNC : le ruban bouche valves et torches | Scellant liquide ou en pâte, filets mâles |
| Appliquer la classe du XPR à un Powermax, ou l’inverse | Les deux documents ne donnent pas la même classe | Le manuel de la machine qui coupe |

## Liste de vérification

- [ ] Manuel de **cette** source ouvert : classe ISO 8573 et point de rosée notés
- [ ] Le compresseur enlève l’huile avant d’alimenter le plasma
- [ ] Filtration externe si le local est chaud et humide, ou si la conduite apporte de l’huile
- [ ] Ordre des étages : eau et particules, puis huile, puis vapeur d’huile
- [ ] Élément du bol interne inspecté ; il ne compte pas comme seule filtration
- [ ] Boyau : le diamètre intérieur du manuel de cette source, pas celui du voisin
- [ ] Pas de ruban PTFE sur les joints si le manuel de la source l’interdit

## FAQ

### Pourquoi deux classes dans le Powermax45 SYNC ?
Le tableau des caractéristiques (manuel, fichier HYP290334) écrit « ISO 8573-1 Class 1.2.2 » pour l’air. La section alimentation en gaz du même manuel recommande la classe 1.4.2 de l’ISO 8573-1:2010, avec un point de rosée de 3 °C. Les deux phrases sont dans le document. La révision que vous avez en main tranche, pas ce guide.

### 1.2.2 et 1.4.2, ça change quoi ?
Sur l’huile, les passages ouverts donnent le même 0,1 mg/m³. Sur l’eau, le Powermax65/85 (classe 1.2.2) écrit un point de rosée sous −40 °C, et la section alimentation du Powermax45 SYNC (classe 1.4.2) écrit 3 °C. Ce n’est pas un détail de norme : c’est la différence entre un sécheur et un compresseur qui laisse passer l’humidité d’un été québécois.

### Le filtre dans la source suffit-il ?
Non. La page de filtration du Powermax45 SYNC dit que le filtre interne ne remplace pas une filtration externe suffisante, et elle demande l’externe dans un local très chaud et humide ou quand la conduite apporte de l’huile.

### Et les autres marques ?
Ce guide ne recopie que des manuels Hypertherm ouverts (Powermax45 SYNC, Powermax65/85 révision 4, installation XPR460). Une source Thermal Dynamics, ESAB ou une table maison a son propre texte. Sans ce texte ouvert, pas de classe ici.

## À valider en atelier (Michaël)

- La révision exacte du manuel Powermax45 SYNC que l’atelier garde : les deux classes viennent du fichier HYP290334 et de la page en ligne consultée le 14 décembre 2026.
- Si un compresseur d’atelier québécois tient vraiment −40 °C en janvier, ou seulement le 3 °C de la classe 1.4.2.

## Sources

- [Hypertherm — Powermax45 SYNC, Gas supply source](https://xnet.hypertherm.com/docs/en/Powermax45_SYNC_OM/eel1722548629387.html), consulté le 14 décembre 2026.
- [Hypertherm — Powermax45 SYNC, Add more gas filtration](https://xnet.hypertherm.com/docs/en/Powermax45_SYNC_OM/shq1722548629802.html), consulté le 14 décembre 2026.
- [Hypertherm — Powermax45 SYNC Operator Manual, fichier bibliothèque HYP290334 (PDF)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP290334&format=pdf) : ligne « Gas quality » classe 1.2.2, section alimentation classe 1.4.2, boyaux et avis PTFE. Consulté le 14 décembre 2026.
- [Hypertherm — Powermax65/85 Operator Manual, 806650 révision 4, fichier HYP115403](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP115403) : classe 1.2.2, point de rosée sous −40 °C, kits 128647 et 428719. Consulté le 14 décembre 2026.
- [Hypertherm — XPR460, Process-gas requirements](https://xnet.hypertherm.com/docs/en/XPR460_IM/skk1711044262292.html) : air conforme à la classe 1.4.2, compresseurs qui enlèvent l’huile. Consulté le 14 décembre 2026.

=== en
A rough plasma cut, consumables that die early, thickness that will not cut any more: Hypertherm writes that dirty air does exactly that. This guide does not publish one air class “for all plasma”. It copies what two Powermax manuals and the XPR460 installation manual print, and how to read them. The manual for **your** power source, at **its** revision, is the document that counts. Other brands have their own text; it is not copied here.

> [!WARN] **Draft — for Michaël to review.** Classes and dew points come from the cited manuals. Two places in the Powermax45 SYNC manual do not print the same class: both sentences are reported, and neither is “corrected”.

## Module 1 — What dirty air does, according to Hypertherm

The Powermax65/85 operator manual (806650, revision 4) says that if supply quality is poor, cut speeds decrease, cut quality deteriorates, thickness capability decreases and consumable life shortens. The fix it names is optional air filtration, not a new set of consumables first.

The gas-supply section of the [Powermax45 SYNC](https://xnet.hypertherm.com/docs/en/Powermax45_SYNC_OM/eel1722548629387.html) says the same thing: oil, water, vapor and other contaminants damage internal components over time. Poor gas quality decreases cut quality and cut speeds, thickness capability and consumable life. It adds a notice: some compressors use synthetic lubricants that contain esters, and esters can damage the polycarbonate in the air-filter bowl.

See [[consumables]], [[plasma-troubleshooting]] and [[preventive-maintenance]].

## Module 2 — Two classes, not one

ISO 8573-1 is the standard these manuals cite for compressed air. Hypertherm prints the class **and** the numbers. Stay with the printed numbers.

| Document opened | Class printed | Dew point printed | Oil printed |
|---|---|---|---|
| Powermax65/85, manual 806650 rev. 4, gas supply preparation | ISO 8573-1:2010 Class 1.2.2 | Less than −40 °C (−40 °F) | Less than 0.1 mg/m³ (aerosol, liquid and vapor) |
| Powermax45 SYNC, ratings table, air gas quality (library file HYP290334) | ISO 8573-1 Class 1.2.2 | Not repeated on that line | “Clean, dry, oil free” on the same line |
| Powermax45 SYNC, gas supply section (web page and the same manual) | ISO 8573-1:2010 Class 1.4.2 | 3 °C (37 °F) | 0.1 mg/m³ (aerosol, liquid and vapor) |
| XPR460 installation manual, Air row | Consistent with 8573-1:2010 Class 1.4.2 | The Class 1.4.2 table on that page gives 3 °C (37 °F) | 0.1 mg/m³ |

The particle counts printed in the Powermax65/85 manual and in the Powermax45 SYNC Class 1.4.2 section match: in 1 m³, at most 20,000 particles from 0.1 to 0.5 µm, 400 from 0.5 to 1.0 µm, and 10 from 1.0 to 5.0 µm.

The shop-floor gap is water. −40 °C and +3 °C are not the same air. A compressor that feels “dry” can still sit above the dew point printed in the manual.

> [!NOTE] The Powermax45 SYNC manual therefore carries **two** classes: 1.2.2 in the ratings table, 1.4.2 in the gas-supply section, with a 3 °C dew point. This guide does not pick which one is “right”. That section’s note says to talk to the compressor manufacturer if you cut below 3 °C, or if you are not sure the compressor meets the standard. In Quebec, an unheated shop in January is that case.

The XPR460 installation manual also asks for Class 1.4.2 on air, and it says compressors must remove oil before they supply the system. Again: that system, not a rule for the table next to it.

## Module 3 — The bowl filter is not enough

The Powermax45 SYNC page [Add more gas filtration](https://xnet.hypertherm.com/docs/en/Powermax45_SYNC_OM/shq1722548629802.html) says the power supply has an internal filter, that you inspect the bowl element and replace it as needed, and that **the internal filter does not take the place of sufficient external filtration**. It asks for external filtration if the environment is very warm and humid, or if the site introduces oil, vapors or other contaminants into the line. It adds that dirty, oily air is the root cause of many common problems, and that in some conditions it can void the warranty on the power supply and the torch.

The layout it describes, which the Powermax65/85 manual repeats, is a three-stage coalescing filter **between** the compressor and the power supply:

1. water and particle filter;
2. oil filter;
3. oil vapor filter.

The 65/85 manual says to install the two external kits in that order so you do not damage the gas line, and that added filtration can raise the minimum inlet pressure. Optional kit numbers printed in both documents: 128647 (water and dirt removal, “Eliminizer”) and 428719 (oil, oil aerosol and dirt removal). Those are Hypertherm part numbers, not prices.

Any compressor that supplies the system must have filtration that removes oil. That is written in the Powermax45 SYNC gas-supply section and in the XPR460 air table.

## Module 4 — Hose and tape, on the Powermax45 SYNC only

The Powermax45 SYNC manual (HYP290334) gives these hose rules for **that** system:

- under 15 m (50 ft): internal diameter of at least 10 mm (3/8 in);
- 15 m to 30 m (50 to 100 ft): internal diameter of at least 13 mm (1/2 in);
- no hose under 10 mm (3/8 in): a hose that is too small hurts cut quality and cut performance.

The same manual forbids PTFE tape on joints: it can clog valves, regulators and torches. It asks for a liquid or paste thread sealant on male threads only. Do not copy these diameters onto another system without opening its manual.

## Step by step

1. Take out the manual for the power source on the table, at the revision you have, and write down the ISO 8573 class and dew point **printed** there.
2. Check that the compressor removes oil before the power supply, not only that it “has a filter”.
3. If the shop is hot and humid, or the bowl shows oil, add external filtration in the order water, oil, oil vapor.
4. Only then look at the consumables. Dirty air shortens their life; changing them without drying the air starts the same cycle.

## Common mistakes

| What you see | What the manual ties to the air | First move |
|---|---|---|
| Short consumables, a worse cut, thick plate that will not cut | Powermax65/85: poor supply quality | Filtration, not a third set of nozzles in the same hour |
| Internal bowl only, in a humid July | Powermax45 SYNC: the internal filter does not replace external filtration | Filtration between the compressor and the power supply |
| Cutting in an unheated garage below 3 °C | 45 SYNC Class 1.4.2 section: talk to the compressor manufacturer | Do not assume summer and January are the same air |
| PTFE tape on the air fitting | 45 SYNC manual notice: tape clogs valves and torches | Liquid or paste sealant, male threads |
| Using the XPR class on a Powermax, or the reverse | The two documents do not print the same class | The manual of the machine that is cutting |

## Checklist

- [ ] Manual for **this** power source open: ISO 8573 class and dew point written down
- [ ] The compressor removes oil before it feeds the plasma
- [ ] External filtration if the room is hot and humid, or the line brings oil
- [ ] Stage order: water and particles, then oil, then oil vapor
- [ ] Internal bowl element inspected; it does not count as the only filtration
- [ ] Hose: the internal diameter in this system’s manual, not the neighbour’s
- [ ] No PTFE tape on joints if this system’s manual forbids it

## FAQ

### Why two classes in the Powermax45 SYNC?
The ratings table (manual, library file HYP290334) says “ISO 8573-1 Class 1.2.2” for air. The gas-supply section of the same manual recommends ISO 8573-1:2010 Class 1.4.2, with a 3 °C dew point. Both sentences are in the document. The revision in your hand decides, not this guide.

### What is the difference between 1.2.2 and 1.4.2?
On oil, the passages opened here give the same 0.1 mg/m³. On water, the Powermax65/85 (Class 1.2.2) prints a dew point below −40 °C, and the Powermax45 SYNC gas-supply section (Class 1.4.2) prints 3 °C. That is not a standards footnote. It is the difference between a dryer and a compressor that lets a Quebec summer’s moisture through.

### Is the filter inside the power supply enough?
No. The Powermax45 SYNC filtration page says the internal filter does not take the place of sufficient external filtration, and it asks for the external filter in a very warm, humid place or when the line brings oil.

### What about other brands?
This guide only copies Hypertherm manuals that were opened (Powermax45 SYNC, Powermax65/85 revision 4, XPR460 installation). A Thermal Dynamics or ESAB source, or a home-built table, has its own text. Without that text open, there is no class here.

## For Michaël to review

- The exact Powermax45 SYNC manual revision the shop keeps: the two classes come from library file HYP290334 and the web page consulted on 14 December 2026.
- Whether a Quebec shop compressor actually holds −40 °C in January, or only the 3 °C of Class 1.4.2.

## Sources

- [Hypertherm — Powermax45 SYNC, Gas supply source](https://xnet.hypertherm.com/docs/en/Powermax45_SYNC_OM/eel1722548629387.html), consulted 14 December 2026.
- [Hypertherm — Powermax45 SYNC, Add more gas filtration](https://xnet.hypertherm.com/docs/en/Powermax45_SYNC_OM/shq1722548629802.html), consulted 14 December 2026.
- [Hypertherm — Powermax45 SYNC Operator Manual, library file HYP290334 (PDF)](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP290334&format=pdf): gas-quality line Class 1.2.2, gas-supply section Class 1.4.2, hoses and the PTFE notice. Consulted 14 December 2026.
- [Hypertherm — Powermax65/85 Operator Manual, 806650 revision 4, file HYP115403](https://xnet.hypertherm.com/Xnet/library/download/?file=HYP115403): Class 1.2.2, dew point below −40 °C, kits 128647 and 428719. Consulted 14 December 2026.
- [Hypertherm — XPR460, Process-gas requirements](https://xnet.hypertherm.com/docs/en/XPR460_IM/skk1711044262292.html): air consistent with Class 1.4.2, compressors that remove oil. Consulted 14 December 2026.
