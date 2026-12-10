---
template: main.html
description: Les User Defines sont des flags de firmware assimilables aux Firmware Options. Vous pouvez utiliser ces defines avec le Mode Manuel dans l'ExpressLRS Configurator.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

Avec plus de fonctionnalités étant ajoutées constamment, [`./src/user_defines.txt`](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/user_defines.txt) est devenu compliqué 🤷‍♂️. Alors nous allons le décomposer ! 🔨

!!! info

    Ceci est la liste complète des User Defines actuellement supportés et vous aiderait dans le cas où vous auriez l'intention de compiler le firmware en utilisant la [Toolchain](toolchain-install.md) ou le mode manuel sur l'ExpressLRS Configurator.

## Introduction aux Defines {#defines-101}

- Si ceux-ci sont utilisés dans le Mode Manuel du Configurator ou user_defines.txt, la valeur doit commencer par `-D`. Exemple : `NO_SYNC_ON_ARM` serait `-DNO_SYNC_ON_ARM`.
- Une définition utilisateur qui commence par `#` est "commentée", c.-à-d. pas active.

## Binding Phrase {#binding-phrase}

```
MY_BINDING_PHRASE="default ExpressLRS binding phrase"
```
!!! Important
    Cette étape est simple mais **importante**. Le TX et le RX ONT BESOIN d'avoir la même binding phrase ou **ExpressLRS NE FONCTIONNERA PAS**. Quiconque utilise la même binding phrase que vous sera capable de contrôler votre modèle, alors soyez unique. Définissez quelque chose de mémorable, et limitez à des phrases alpha-numériques conformes à l'alphabet latin<sup>*</sup>.

Les récepteurs flashés avec des builds de firmware qui n'ont pas les binding phrases activées supporteront et requerront la méthode de binding traditionnelle. 📜 Pour le matériel ESP/ESP32, cette valeur peut aussi être changée à travers le WebUI.

Cette fonctionnalité peut, mais ne devrait pas être utilisée comme une fonctionnalité de model match (pour verrouiller un émetteur spécifique unique à un récepteur spécifique unique). Pour cette utilisation, l'[option Model Match](model-config-match.md#model-match).

<small><sup>*</sup> This phrase gets md5 hashed and gets built into the binary you will be flashing.</small>

## Domaine réglementaire {#regulatory-domain}

```
Regulatory_Domain_AU_915
Regulatory_Domain_EU_868
Regulatory_Domain_AU_433
Regulatory_Domain_EU_433
Regulatory_Domain_FCC_915
Regulatory_Domain_ISM_2400
```
Ceci est un relativement simple - activez le domaine réglementaire où vous êtes. `EU 868` 🇪🇺  est conforme à la fréquence mais **n'est pas** conforme LBT 👂 . Toute autre bande est presque conforme 👿  mais pourrait ne pas être pleinement conforme pour votre domaine réglementaire.

```
TLM_REPORT_INTERVAL_MS=240LU
```
Le module TX envoie la télémétrie LinkStats à l'OpenTX fréquemment pour laisser la radiocommande savoir que la connexion est toujours active et réduire les avertissements "Telemetry Lost". Réduire cette valeur pourrait réduire les avertissements causés par des erreurs de radiocommande à des débits baud plus élevés. Ceci n'affecte que la connexion du module TX à la radiocommande et ne fait rien avec la connexion de télémétrie du récepteur. La valeur par défaut est **240LU**. Lorsque vous changez cette valeur, suffixez votre valeur de millisecondes avec **LU**. Par exemple, pour spécifier un taux de mise à jour LinkStats de 100ms, vous devez l'entrer comme ceci : **100LU**.

## Limite de puissance de sortie {#output-power-limit}

````
UNLOCK_HIGHER_POWER
````
Par défaut la puissance max du matériel est limitée à ce qu'il peut sortir en sécurité sans refroidissement extra. Certain matériel supporte d'augmenter la puissance en activant l'option suivante. Vérifiez la page [matériel supporté](../hardware/hardware-selection.md) pour voir si ceci est disponible et quelles modifications de refroidissement peuvent être faites. En activant ceci, vous risquez des dommages permanents à votre matériel, parfois même quand vous ajoutez du refroidissement extra. Par exemple, les modules R9M vont griller sans refroidissement.

## Options de performance {#performance-options}

```
LOCK_ON_FIRST_CONNECTION
```
Verrouillage du mode RF - Quand le RX attend une connexion, il cycl à travers tous les débits disponibles en attendant une connexion sur chacun. Par défaut, ExpressLRS reviendra à ce mode après une déconnexion (failsafe). Si `LOCK_ON_FIRST_CONNECTION` est utilisé, ELRS ne cyclera pas après une déconnexion, mais au lieu restera au débit où la dernière connexion était. Ceci rend le ré-établissement de connexion rapide, parce que le RX écoute toujours au bon débit. Ceci est généralement ce que tout le monde veut, mais il y a de l'utilité à être capable de basculer le TX au débit le plus bas pour obtenir plus de portée pour rétablir un lien avec un modèle tombé, ce qui ne peut pas arriver si le RX est verrouillé au débit précédent.

Quand il cycl à travers les débits, le RX commence avec le débit de paquets le plus rapide et travaille vers le plus lent, puis répète. Il attend `PACKET_INTERVAL * PACKS_PER_HOP * HOP_COUNT * 1.1` à chaque débit. Exemple : 4ms * 4 * 80 * 1.1 = 1.408s pour 250Hz. La durée est étendue 10x si un paquet valide est reçu pendant ce temps. Même avec `LOCK_ON_FIRST_CONNECTION`, le débit peut être changé en changeant le débit TX utilisant ELRS.lua pendant que connecté, ou en redémarrant électriquement le RX.

```
FAN_MIN_RUNTIME=30
```
Pour les appareils TX avec des ventilateurs, FAN_MIN_RUNTIME garde le ventilateur tournant même après que le niveau de puissance est descendu sous le Fan Threshold configuré. Ceci empêche le ventilateur de s'allumer et s'éteindre toutes les quelques secondes si le niveau de puissance change constamment. Le défaut est 30 secondes si non défini, la valeur peut être 0-254. Il y a toujours un court délai avant que le ventilateur est activé, ce qui ne peut pas être désactivé.

## Options de compatibilité {#compatibility-options}

```
UART_INVERTED
```
Ceci **ne fonctionne que** avec les TXes basés `ESP32` (ne fonctionnera pas avec les modules sans inversion/non-inversion intégrée), mais active la compatibilité avec les radios qui sortent du CRSF inversé, tels que le FrSky QX7, TBS Tango 2, RadioMaster TX16S. Vous voulez garder ceci activé dans la plupart des cas. Si votre radio est un T8SG V2 ou vous utilisez le firmware Deviation mettez ce réglage off.

```
RCVR_INVERT_TX
```
Ceci **ne fonctionne que** avec les RXes basés `ESP8266/ESP8285`. Inverse la broche TX dans le code du récepteur pour permettre qu'une broche RX inversée sur le contrôleur de vol soit utilisée (généralement labellisée entrée SBUS ou RXI). Sortie CRSF inversée. La broche RX (télémétrie) n'est pas affectée. La mise à jour via_BetaflightPassthrough ne fonctionnera pas, seulement via_Wifi. Notez que juste parce que cette description inclut le mot SBUS, ça ne veut pas dire que le RX sortira du SBUS. C'est toujours un protocole CRSF, seulement inversé, alors CRSF devrait toujours être le protocole de récepteur sélectionné dans le logiciel du contrôleur de vol.

```
RCVR_UART_BAUD=420000
```
Utilisez un débit baud personnalisé sur le récepteur au lieu du débit 420000 baud par défaut. Ceci est utile pour un FC KISS v1 (qui tourne à 400000) ou tout autre débit baud bizarre, comme 115200 pour interfacer avec un Arduino.

```
USE_R9MM_R9MINI_SBUS
```
**Ceci n'active pas le protocole SBUS** il change simplement la broche utilisée pour la communication de ces deux broches latérales (A9 et A10) pour utiliser la broche labellisée "SBUS" sur le RX, qui est inversée. Ceci est utile pour les `F4 FCs` qui n'ont qu'une entrée de récepteur UART RX inversée. 🔼. Ceci est dans un seul sens, alors vous perdez la liaison descendante de télémétrie vers votre radiocommande ainsi que le flashage passthrough. Activer ceci active la sortie de protocole CRSF sur la broche `S.BUS` 🚌 de votre `R9MM/R9Mini`. `set serialrx_inverted = ON` pourrait aussi être nécessaire dans Betaflight 🐝 pour la compatibilité

## Options réseau {#network-options}

```
AUTO_WIFI_ON_INTERVAL=30
```
⚠️ Doit être défini si vous planifiez mettre à jour votre RX via WiFi sans utiliser un bouton sur le RX ⚠️ Ceci va automatiquement activer le WiFi 📶 pour **n'importe quel module** qui a un `ESP8285` dessus si aucune connexion TX n'est établie après N secondes du démarrage (le 30 est le temps). Ceci active le poussage de mises à jour de firmware au RX en se connectant à son réseau WiFi et en visitant `http://10.0.0.1`.

```
HOME_WIFI_SSID
HOME_WIFI_PASSWORD
```

Ces options définissent l'Accès au Réseau Domicile pour votre matériel avec WiFi. Avec ces définis, les appareils essaieront de se connecter à votre Réseau WiFi existant quand vous cliquez sur "(WiFi) Update" sur le script Lua ExpressLRS (pour certains modules TX) ou automatiquement après votre temps d'intervalle défini. Une fois que les appareils se connectent à votre WiFi Domicile, la page de Mise à jour peut être accessible n'importe où, depuis n'importe quel appareil sur le même réseau. La page de mise à jour WiFi du module TX peut être atteinte en utilisant l'adresse http://elrs_tx.local, tandis que la page de mise à jour des récepteurs peut être atteinte via http://elrs_rx.local.

Le mode WiFi essaiera d'abord de se connecter au réseau spécifié avant de retomber et de créer un nouveau réseau WiFi. Le Réseau Domicile peut aussi être modifié depuis le site web.

## Autres options {#other-options}

```
JUST_BEEP_ONCE
MY_STARTUP_MELODY="<music string>|<bpm>|<semitone offset>" -or-
MY_STARTUP_MELODY="<rtttl string>"
```
Pour les TXes comme le R9M, ceci défini si le TX bippe seulement une fois **versus** jouer une chanson de démarrage. Actuellement, il est défini pour jouer la chanson de démarrage 🎼 , mais si vous ne l'aimez pas, décommentez ceci pour l'éteindre. ✖️

Pour tous vos besoins de personnalisation, utilisez `DMY_STARTUP_MELODY` pour définir votre propre mélodie de démarrage en utilisant la syntaxe BLHeli32 ou RTTTL. Pour BLHeli32, les paramètres `music string` et `bpm` sont requis, tandis que `semitone offset` est optionnel pour transposer la mélodie entière vers le haut ou le bas par la quantité de demi-tons définie.

Par exemple, les mélodies BLHeli32 sont disponibles sur [la chaîne youtube de Rox Wolf](https://www.youtube.com/playlist?list=PL_O0XT_1mZinetucKyuBUvkju8P7DEg-v), bien que certaines expérimentations pourraient être requises. :musical_note: Pour écrire votre propre mélodie, **[celui-ci (Sheet Music 101)](https://github.com/nseidle/AxelF_DoorBell/wiki/How-to-convert-sheet-music-into-an-Arduino-Sketch)** et **[celui-ci (BLHeli Piano)](https://dra6n.github.io/blhelikeyboard.github.io/)** sont des ressources utiles.

Le processus de build supporte aussi les chaînes de sonnerie au format RTTTL. Les mélodies RTTTL sont délimitées par des deux-points `:` et commencent avec une description versus le style BLHeli avec des pipes `|`. p. ex. `Mario:d=4,o=5,b=100:32p,16e6,16e6,16p,16e6,16p,16c6,16e6,16p,16g6,8p,16p,16g`

```
DISABLE_STARTUP_BEEP
```
Désactive la séquence de bips au démarrage du TX, mais le TX bippera encore quand la connexion CRSF est acquise

```
DISABLE_ALL_BEEPS
```
Désactive tous les bips du buzzer TX à n'importe quel état

```
USE_TX_BACKPACK
```
Active le code pour parler à un [backpack ESP8266](https://github.com/ExpressLRS/Backpack) connecté sur le module TX, et les paramètres Lua associés. Le target d'appareil devrait activer ceci automatiquement pour les appareils qui viennent avec ceci intégré, mais peut être ajouté à n'importe quel appareil. Le backpack TX permet l'intégration sans fil avec les modules VRX et le mirroring de télémétrie planifié via WiFi.

## Options de débogage {#debug-options}

```
DEBUG_LOG
```
Active les messages de débogage, envoyés à l'UART du Backpack TX si disponible sinon directement hors de l'UART CRSF principal (comme sur le récepteur).

```
DEBUG_LOG_VERBOSE
```
Utilisé pour voir le logging de débogage verbeux (des trucs spammy)

```
DEBUG_RX_SCOREBOARD
```
Imprime une lettre pour chaque paquet reçu ou manqué (débogage du récepteur)

```
DEBUG_CRSF_NO_OUTPUT
```
N'envoie pas les messages CRSF via l'UART CRSF (récepteur seulement). Utilisé pour ne voir que le logging et pas le logging mélangé avec du CRSF.

```
DEBUG_RCVR_LINKSTATS
```
Imprime une ligne de log pour chaque paquet de canaux reçu au RX `ID,Antenna,RSSI,LQ,SNR,PWR,FHSS,TimingOffset`. L'ID est généré du côté TX et écrase CH1-CH4 et incrémente une fois pour chaque paquet de canaux. Écrit directement vers Serial, et ne requiert pas DEBUG_LOG. Flashez les deux TX & RX avec ceci activé pour l'utiliser si l'ID est requis.

```
DEBUG_FREQ_CORRECTION
```
Active le reportage de FreqCorrection RF dans les LinkStatistics SNR du récepteur, diminue aussi le débit de paquets sur Team2.4 pour le temps additionnel requis pour inclure l'en-tête de paquet / activer FreqCorrection. La valeur FreqCorrection actuelle sera reportée dans RSNR dans les LinkStats échelonnées -127 à +127, où 127 est la déviation maximale autorisée. 200kHz pour Team2.4, 100kHz pour Team900. La puissance dynamique doit être OFF, sinon elle ajustera basées sur la FreqCorrection reportée dans SNR. **Le TX et le RX doivent tous avoir cette définition activée sinon ils ne se binaderont pas.**

## user_defines obsolètes {#obsolete-user_defines}

Voir [user_defines obsolètes](obsolete-defines.md)
