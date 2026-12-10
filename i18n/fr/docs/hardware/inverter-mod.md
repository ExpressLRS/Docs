---
template: main.html
description: Un court guide sur comment ajouter une résistance pour le R9M ACCST Inverter Mod.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

## Aperçu {#overview}

- Pour bénéficier du débit binaire plus élevé de 400 kilobits par seconde en utilisant `OpenTX`/`EdgeTX` vous avez besoin d'**ajouter une résistance de pull-up à l'inverseur** du port série sur le R9M 2018🗻🆙
- Fortement suggéré d'être fait pour quiconque cherche des débits de paquets plus élevés que standard en utilisant `ExpressLRS` 🔮

## Identification {#identification}

⚠️ Ceci n'est requis que pour la version 2018 du module qui a un logo `ACCST` sur le boîtier 🔍

## Modification {#modification}

Facile - connectez une **résistance de 300Ω à 1000Ω** entre le `3.3V` et la broche d'inverseur comme montré dans la photo 👧

<figure markdown>
![mod de résistance](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/FrSky%20R9M%20(2018%20model)%20resistor%20mod.png)
</figure>

## Notes de l'émetteur {#transmitter-notes}

Certaines Radios/Émetteurs requerront l'Inverter/[Crossfire Mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/) dépendamment du débit baud que vous voulez utiliser ou que vous pouvez utiliser. 

| Radio | Débit baud | Inverter/Crossfire Mod | R9M ACCST MOD |  Autres notes |
|---|---|---|---|---|
| X9D | 400000 | Non nécessaire | Requis | Voir [Dépannage](./x9d-troubleshooting.md) |
| X10S Express | 400000 | Non nécessaire | Requis | - |
| X10S | 400000 | Requis. [Guide de mod.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_for_FrSKY_Horus_X10S) | Requis | - |
| X12 | 400000 | Requis. [Guide de mod.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_fuer_FrSKY_Horus_X12) | Requis | - |
| QX7 | 400000 | Requis. [Guide de mod.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_for_FrSKY_Taranis_QX7) | Requis | Voir [Dépannage](./x9d-troubleshooting.md) |
| QX7 | 115200 | Non nécessaire | Non nécessaire | Le débit de paquets max supporté est 200Hz |
| Autres | 400000+ | Non nécessaire | Requis | TX16S, TX12, T16/T18, etc |

Les radios `ACCESS` n'ont pas besoin du mod Inverter/Crossfire.
