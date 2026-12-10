---
template: main.html
description: Si vous avez des problèmes avec votre FrSky X9D ou QX7 tout en utilisant ExpressLRS, vérifiez cette page !
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

Pendant pas mal de temps nous avons eu l'impression que la radio X9D(+) fonctionne bien avec les débits baud hauts, requis pour ExpressLRS. Cependant, certains utilisateurs rapportent que ça ne fonctionne pas comme ça devrait avec ExpressLRS. Par exemple :

- Le script Lua ExpressLRS affiche juste `Loading...`
- Le script Lua ExpressLRS affiche un comportement instable, particulièrement sur les débits de paquets plus hauts, affichant des valeurs différentes de `0/[SELECTED PACKET RATE]`
- Notification constante Telemetry Lost/Telemetry Recovered.

## Problème potentiel {#potential-problem}

Il est possible que la radio X9D(+) souffre aussi d'un circuit inverseur lent qui gaspille les signaux UART 400000 baud.

Comme vous le savez peut-être, pour le Taranis QX7(S) vous pouvez faire le [Crossfire inverter mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/) ou sélectionner un débit baud plus bas dans le menu Hardware (Page 6/7) d'OpenTX pour fixer le problème.

## Dépannage {#troubleshoot}

Bien, le verdict final n'est pas encore sorti, mais ce qui suit pourrait aider à résoudre le problème :

- Faites un mod matériel aussi sur votre X9D(+) comme vous pouvez tout lire ici dans [PR# 59](https://github.com/EdgeTX/edgetx/pull/59) pour EdgeTX. **Ceci requiert de changer la résistance 10k `R82` pour une résistance 1k**.
- Téléchargez un firmware OneBit_Status en utilisant [cette version OpenTX](https://heatermeter.com/dl/elrs/), basé sur OpenTX(2.3.12 ou 2.3.14) et activez le mode d'échantillonnage `ONEBIT` (System Menu -> Hardware). Le mode d'échantillonnage One Bit est aussi disponible sur EdgeTX.

<figure markdown>
![normal Sample Mode](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/SampleMode_Normal.jpg){ width=45% }
<figcaption>Sample Mode: Normal</figcaption>
![One-Bit Sample Mode](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/SampleMode_OneBit.jpg){ width=45% }
<figcaption>Sample Mode: OneBit</figcaption>
</figure>

* Sélectionnez `115200 baud` en utilisant la version OpenTX ci-dessus. (ExpressLRS vous exclura du débit de paquets 500Hz avec 2.4GHz, mais n'importe quel débit de paquets en dessous de ça devrait être stable maintenant.)

La chose agréable au sujet du build OpenTX ci-dessus est qu'il ajoute aussi deux lignes `Sync` additionnelles pour montrer le comportement OpenTX/UART actuel.
Ceci affichera dans votre Model Setup (Page 2/11) où vous sélectionnez le type de module externe (où vous avez sélectionné CRSF pour activer ELRS) :

<figure markdown>
![Sync Line](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/Sync.jpg){ width=60% }
</figure>

- La première ligne `Sync` affiche quelque chose comme `L00002R04000u`. `L` et `R` indiquent les microsecondes de Lag et Rate.
    - Le `L` est combien OpenTX essaie de compenser pour clouer le débit que vous avez sélectionné. (Plus c'est proche de 0 mieux c'est)
    - Le `R` est juste le débit de paquets que vous avez sélectionné en utilisant le script Lua ExpressLRS.
- La deuxième ligne `Sync` affiche quelque chose comme `G11 C00 F00`. Ceci signifie `G` (bons paquets), `C` (erreur CRC), `F` (erreur de framing). Le but est d'avoir zéro erreur ici. (N'oubliez pas d'alimenter votre récepteur pour qu'un lien soit établi !)

**Si ceci vous a aidé d'une façon ou d'une autre (bonne ou mauvaise) avec votre radio X9D(+), faites-le nous savoir sur le [discord ExpressLRS](https://discord.gg/dS6ReFY) !**
