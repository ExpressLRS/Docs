---
template: main.html
description: Archive des defines de firmware supprimés ou remplacés avec les versions de suppression et les remplacements.
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note
    Cette page contient les anciens user_defines.txt qui ont été supprimés ou remplacés par de nouveaux defines.

Les nouveaux éléments doivent être ajoutés en haut de la liste pour que la dernière entrée ici soit la plus ancienne. L'ordre de chaque entrée devrait être `[code]definename[/code]` suivi du texte original de la documentation, se terminant par un paragraphe séparé "**REMOVED** [version] [remplacement ou raison de la suppression]".

## Defines obsolètes {#obsolete-defines}

```
USE_DIVERSITY
```
Active la diversité à commutation d'antenne pour les RX qui la supportent. Peut être laissée activée pour le matériel sans diversité, à l'exception des builds DIY qui n'ont pas peuplé le switch RF.

{++**REMOVED** 3.0. Diversity is now a receiver option, changed via Lua for devices that support it in hardware.++}

```
DYNPOWER_THRESH_UP=15
DYNPOWER_THRESH_DN=21
```
Change les seuils RSSI utilisés par l'algorithme Dynamic Power. Si la moyenne mobile RSSI est en dessous de `DYNPOWER_THRESH_UP` dBm de la limite de sensibilité, l'algorithme augmentera la puissance de sortie d'un cran. De même, si le RSSI est au-dessus de `DYNPOWER_THRESH_DN` de la limite de sensibilité, la puissance sera diminuée d'un cran.

{++**REMOVED** 3.0. The dynamic power algorithm uses SNR which is defined per-rate so the thresholds are more complicated than 2 defines.++}

```
NO_SYNC_ON_ARM
```
**no sync on arm** ne transmet pas de paquets de sync pendant que armé. Ceci est utile pour la course car il y a moins de temps & de paquets gaspillés 🗑️ à envoyer de paquets de sync (un paquet toutes les 5 secondes si connecté). **CEPENDANT** si vous faites du long portée sérieuse ⛰️, gardez ceci désactivé car, dans le cas d'un failsafe soutenu, le lien ne peut pas être récupéré pendant que armé.

AUX1 est le canal qu'ExpressLRS utilise pour détecter "ARMED", et cette fonctionnalité suppose qu'une **valeur basse du switch d'armement est désarmé, et une valeur haute est armé**. OpenTX peut inverser votre switch si vous préférez qu'il soit mécaniquement inversé. Il est préférable de ne pas activer no sync on arm quand vous configurez ExpressLRS pour la première fois car ça peut être une source de confusion.

{++**REMOVED** 3.0. Replaced with "Race" telemetry mode, which also disables sending SYNC on arm.++}

```
FEATURE_OPENTX_SYNC
FEATURE_OPENTX_SYNC_AUTOTUNE
```

Ces fonctionnalités activent une **latence plus basse** 🏃‍♂️ et un **offset** depuis la radiocommande OpenTX vers le TX. La première est une latence plus basse qui devrait être gardée activée. La seconde est plus expérimentale et peut abaisser l'offset depuis la radiocommande en le réglant aussi proche que possible de `0`, mais est expérimentale (même en 1.0) et est préférable de la laisser désactivée.

Les deux requièrent [OpenTX `2.3.12`](https://www.open-tx.org/) ou au-dessus. Pour l'installer, vous aurez à utiliser l'application OpenTX companion.

Les utilisateurs de radio Deviation tels que ceux avec le T8SG v2/v3 devraient désactiver cette fonctionnalité.

Vous pouvez aussi utiliser [EdgeTX](https://github.com/EdgeTX/edgetx).

{++**REMOVED** After 2.2.0. Sync packets were always sent regardless of if this was enabled, but the sync offset would just be wrong if it wasn't defined.++}

```
USE_ESP8266_BACKPACK
```
Ceci active la communication avec le **[ESP Backpack](../hardware/backpack/esp-backpack.md)** pour les mises à jour over-the-air (`env:FrSky_TX_R9M_via_WiFi`) 🖥️ et le débogage via WebSocket 🔍. Décommenté par défaut, n'a pas besoin d'être changé.

{++**REMOVED** 2.0 development. Replaced with USE_TX_BACKPACK.++}

```
#-DHYBRID_SWITCHES_8
```
Change comment les canaux AUX sont envoyés dans l'air. L'option par défaut est le Mode Normal avec 8x switches 2-positions à basse latence. Activer `HYBRID_SWITCHES_8` change ceci en 1x 2-pos + 6x 7-pos + 1x 16-pos, avec seulement le 2-position étant à basse latence. En Mode Normal, tous les switches sont envoyés avec chaque paquet, en Mode Hybrid, seulement AUX1 est envoyé avec chaque paquet et le reste est fait défiler en rotation. Note : le mode switch DOIT correspondre entre le RX et le TX. Une explication détaillée des différences entre les deux options peut être trouvée dans [Modes de switch](switch-config.md), mais
  1. Si seulement des switches deux positions sont nécessaires, et qu'ils doivent être mis à jour aussi vite que possible : Mode Normal
  2. Presque tout le monde : Mode Hybrid (Mettez ARM sur AUX1)

{++**REMOVED** 2.0 development, all switch modes are available via Lua configuration. HYBRID_SWITCHES_8 is always enabled / available.++}

```
#-DENABLE_TELEMETRY
```
Ceci active le support de télémétrie avancé. Cette option doit être activée sur les deux **TX** et **RX**. Les messages de télémétrie suivants sont supportés :

* GPS
* BATTERY_SENSOR
* ATTITUDE
* DEVICE_INFO
* FLIGHT_MODE
* MSP_RESP

!!! note
    Augmentez le taux de télémétrie avec le script Lua ExpressLRS. Augmentez le taux jusqu'à ce que les avertissements de capteur perdu disparaissent. Il est normal de le régler jusqu'à 1:16 avec un taux de rafraîchissement de 200 Hz.

!!! note
    Il doit être activé ensemble avec **HYBRID_SWITCHES_8**.

{++**REMOVED** 2.0 development, ENABLE_TELEMETRY is always enabled. Advanced Telemetry will only be sent if telemetry messages are received from the FC.++}

```
-DUSE_500HZ
```
Ceci active le mode 500Hz pour les RX et TX 2.4 GHz. L'inconvénient est que vous devez abandonner le mode 25Hz pour ajouter le mode 500Hz. Il requiert [OpenTX 2.3.12 ou plus récent](https://www.open-tx.org/2021/06/14/opentx-2.3.12), [EdgeTX](https://github.com/EdgeTX/edgetx) ou un firmware de radio qui a CRSFShot ou Mixer Sync.

{++**REMOVED** 1.0.0-RC9, this option is now always enabled and in turn, 25Hz has been dropped/removed.++}

```
-DUSE_UART2
```
Ceci active l'intégration avec le **[module FENIX rx5805 pro-diversity de Jye](https://github.com/JyeSmith/FENIX-rx5808-pro-diversity)**

{++**REMOVED** Somewhere in the 1.0.0-RC cycle. Feature removed.++}

```
-DFAST_SYNC
```
Une option qui ajoute une sync initiale plus rapide, en changeant combien de temps le récepteur attend une connexion dans chaque mode tout en n'étant pas connecté. Cette option est maintenant par défaut, mais la désactiver peut aider à sync à des débits de paquets plus bas (50Hz et en dessous).

{++**REMOVED** 1.0.0-RC2 initial sync replaced with a full FHSS period wait++}

````
#-DR9M_UNLOCK_HIGHER_POWER
````
{++**REMOVED** 1.0.0-RC1 replaced with generic `-DUNLOCK_HIGHER_POWER`++}

```
#-DARM_CHANNEL=AUX1
```
Si vous utilisez un canal différent du défaut vous **devez** éditer 🔥 (ou vous pourriez ne pas pouvoir gagner la sync en sécurité - le défaut est listé dans `#DARM_CHANNEL` comme AUX1 qui est le canal 5).

NB Cette fonctionnalité suppose qu'une valeur basse du switch d'armement correspond au désarmement (disarmed) et une valeur haute à l'armement (armed). Si votre switch d'armement est inversé, cela ne fonctionnera pas correctement et le lien ne sera pas établi. Pour cette raison, il peut être préférable de ne pas activer no sync on arm quand vous configurez ExpressLRS pour la première fois car ça peut être une source de confusion.

{++**REMOVED** 1.0.0-RC1 AUX1 is **always** the arm switch now, no longer configurable++}

```
#-DLOCK_ON_50HZ
```
`LOCK_ON_50HZ` verrouille le RX en mode `50Hz` dès l'allumage. (Seulement recommandé pour le long portée, et en partie redondant avec la fonctionnalité précédente.) Fusionné dans la [Pull 143](https://github.com/ExpressLRS/ExpressLRS/pull/143)

{++**REMOVED** 1.0.0-RC1 not sure why this was removed++}

```
-DAUTO_WIFI_ON_BOOT
```
{++**REMOVED** 1.0.0-RC1 replaced with `-DAUTO_WIFI_ON_INTERVAL=X`++}
