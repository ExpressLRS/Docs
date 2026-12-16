---
template: main.html
description: ExpressLRS peut limiter sa puissance de transmission au niveau nécessaire pour maintenir une bonne santé du signal.
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Description {#description}

Dynamic Power permet au module TX de baisser sa puissance de sortie depuis le niveau de puissance configuré en utilisant les informations de signal du RX. Le TX baissera la puissance si le niveau de signal est au-dessus d'un seuil (voir ci-dessous) et montera la puissance si ce n'est pas le cas, s'il a un LQ bas, ou s'il y a une chute soudaine de LQ. Parce que Dynamic Power dépend de la télémétrie, la télémétrie doit être activée. C'est-à-dire, "Telem Ratio" doit être défini à n'importe quoi sauf "Off" ou "Race".

!!! warning AVERTISSEMENT
    Dynamic Power dépend de la télémétrie. Si aucune télémétrie n'est reçue alors que l'appareil est armé, le niveau de puissance sera relevé au niveau maximal configuré.

### Comment configurer Dynamic Power {#how-to-configure-dynamic-power}

Dans le script Lua ELRS, sélectionnez `> TX Power`. Il y a trois éléments configurables.

* `Max Power` : La puissance de sortie ne dépassera jamais ce niveau de sortie de puissance dans aucune situation.
* `Dynamic` : Trois options sont disponibles.
    - `Off` : Puissance fixe, définissez toujours la puissance à la sortie `Max Power` configurée.
    - `Dyn` : La puissance dynamique est activée.
    - `AUX9`-`AUX12` : La puissance dynamique est activée seulement quand ce canal AUX est `high`, et la puissance est fixe à la `Max Power` quand `low`. [Vidéo de démo](https://www.youtube.com/watch?v=wdPWw2xu8Ig)
* `Fan Thresh` : Seuil de ventilateur. Si le module a un ventilateur, il sera activé à partir de ce niveau de puissance après un court délai.

Un autre réglage important est de vous assurer que votre aéronef est **armé** sur AUX1=`high` (~2000us). Voir [Modes de switch](switch-config.md) pour plus d'informations à propos des canaux AUX.

## Détails {#details}

### Puissance de démarrage {#starting-power}

Au démarrage du module avec Dynamic Power activé, la puissance de transmission est définie à la puissance minimale supportée.

### Abaissement de puissance {#lowering-power}

Pour les modes non-FLRC, Dynamic Power utilise le rapport signal sur bruit (SNR) moyen reporté par le récepteur. Si le SNR est au-dessus d'un seuil, la puissance sera abaissée d'un niveau. SNR est utilisé parce qu'il prend en compte l'interférence (le "bruit" dans signal-sur-bruit) et n'est pas affecté par les récepteurs avec des LNA, qui boostent le RSSI dBm. Les seuils pour abaisser la puissance sont spécifiques à chaque débit de paquets. Par exemple, 250Hz (LoRa) abaissera la puissance si SNR est >= 9.5 mais 150Hz (LoRa) abaissera la puissance si le SNR est >= 8.5.

Pour les modes FLRC (débits de paquets commençant par `F` ou `D`) Dynamic Power calcule la moyenne des dernières lectures RSSI dBm du RX. Si le RSSI est >= -83dBm, la puissance de transmission est abaissée d'un niveau.

Pour les deux algorithmes, la puissance ne sera abaissée que si la qualité de lien (LQ) est de 95% ou plus.

### Augmentation de puissance {#raising-power}

L'opposé de l'algorithme d'"abaissement de puissance" est également en place, pour augmenter lentement la puissance au besoin, comme lorsqu'on s'éloigne lors d'un vol longue portée. Les algorithmes sont les mêmes que pour l'abaissement de puissance, sauf avec des seuils différents. Exemples :

  * 250Hz (LoRa) monte la puissance si SNR <= 3.0
  * 150Hz (LoRa) monte la puissance si SNR <= 0.0
  * F500 (FLRC) monte la puissance si RSSI <= -89 dBm. Notez que tous les modes FLRC utilisent cette même limite.

Pour être proactif quand la télémétrie n'est pas reçue, Dynamic Power augmentera aussi la puissance d'un niveau pour chaque paquet de télémétrie manqué, en commençant quand deux sont manqués d'affilée.

  * Le TX manque le premier paquet de télémétrie : aucune action, maintient le niveau de puissance
  * Le TX manque le deuxième paquet de télémétrie : augmente la puissance de 1 niveau
  * Le TX manque le troisième paquet de télémétrie : augmente la puissance de 1 niveau
  * ...
  * Le TX reçoit un paquet de télémétrie : les conditions normales de montée / descente s'appliquent

En plus de la montée en puissance lente, trois conditions basées sur le LQ monteront la puissance immédiatement à la valeur maximale configurée.

1. Si le LQ descend un jour sous la limite stricte (50 % LQ), la puissance sautera au maximum.
2. Si le LQ chute soudainement en une seule mise à jour de télémétrie comparé à la moyenne mobile. Ceci est destiné à réagir au vol derrière une structure où le LQ prend soudainement un coup et est attendu de descendre davantage. Exemple : le LQ tourne à 100% (comme ExpressLRS le fait dans la plupart des conditions) et le TX reçoit un paquet de télémétrie avec 80% LQ, la puissance sautera au max.
3. Si la télémétrie est entièrement perdue avec le switch d'armement haut. Chaque fois que le TX est "déconnecté" tout en étant armé, la puissance sautera au max.

Finalement, si le LQ reporté est sous 85% et qu'aucune autre condition n'a été remplie cette période, augmentez la puissance d'un niveau.

## Remarques {#notes}

### Ratio de télémétrie minimum recommandé {#minimum-recommended-telemetry-ratio}

Parce que la puissance dynamique dépend des informations revenant du RX pour savoir comment ajuster la puissance, la puissance dynamique n'est disponible que si le "Telemetry Ratio" n'est pas défini à Off / Race. N'importe quel ratio permettra son fonctionnement, mais l'algorithme est optimisé autour d'avoir au moins 2x paquets de télémétrie Link Statistics par seconde, ce qui est fourni avec l'option de télémétrie "Std". Si vous utilisez un ratio de télémétrie manuel, il est recommandé d'utiliser **au moins** le ratio suggéré ci-dessous.

| Débit de paquets air | Ratio de télémétrie |
|---|---|
| 1000Hz | 1:128 |
| 500Hz | 1:128 |
| 250Hz | 1:64 |
| 200Hz | 1:64 |
| 150Hz | 1:32 |
| 100Hz | 1:32 |
| 50Hz | 1:16 |

Au démarrage, la puissance de sortie sera définie à la valeur la plus basse possible. Si la télémétrie est perdue pendant que désarmé, la puissance de sortie restera à la valeur actuelle jusqu'à ce que la télémétrie soit reçue à nouveau. Ceci est destiné à empêcher le TX de tout le monde de cracher au max de puissance quand on échange les batteries.

### Affichage de puissance OSD {#osd-power-display}

Pour voir la puissance de sortie actuelle sur votre OSD FPV, activez l'élément OSD `TX Uplink Power` et définissez `Switch Mode` à `Wide` dans le lua ELRS. `TX Uplink Power` n'est pas disponible si `Switch Mode` est défini à `Hybrid`, ou sur les versions plus anciennes de Betaflight (<4.3.0) et iNav (<2.6.0). 

### Lecture de puissance EdgeTX / OpenTX {#edgetx-opentx-power-readout}

Alternativement, une fonction spéciale de radiocommande peut être utilisée pour générer une notification audio quand le niveau de puissance TX change.

* Définissez un switch logique à `|Δ|>x` / `TPWR` / `1mW` comme illustré dans L04 ci-dessous. Le switch logique se déclenche quand la puissance change d'au moins 1mW.

<figure markdown>
![Page de switch logique OpenTX, L04 est défini à delta absolu égal ou plus grand que x, TPWR, 1mW](../assets/images/IMG_9220.png)
</figure>

* Pour une lecture quand la puissance change, définissez une fonction spéciale déclenchée depuis le switch logique, et assignez `Play Value` / `TPWR` / `1x` (SF10 dans l'image). Si au lieu vous préférez que la puissance soit lue périodiquement, choisissez un switch pour activer la fonction spéciale, et assignez `Play Value` / `TPWR` / (SF11 dans l'image, avec un intervalle de 10s).

<figure markdown>
![Page de fonction spéciale OpenTX, SF10 est défini à L04, Play Value, TPWR, 1x. SF11 est défini à SB1 down, Play Value, TPWR, 10s](../assets/images/IMG_9221.png)
</figure>

!!! note "Note"
    OpenTX n'a pas de valeur pour 50mW dans le protocole CRSF Telemetry et sera plutôt lu comme 0mW. Les versions EdgeTX 2.5.0 et plus récentes ont la lecture 50mW appropriée.
