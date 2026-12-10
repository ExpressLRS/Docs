---
template: main.html
description: Pour optimiser la performance d'ExpressLRS, il a différents modes de switch expliqués en détail ici.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! warning AVERTISSEMENT 
    SI vous utilisez `Arm using CH5`, **mettez votre switch d'armement sur AUX1**, et définissez-le comme **~1000 est désarmé, ~2000 est armé**.

## Résumé des modes de configuration de switch {#summary-of-switch-configuration-modes}

Ce tableau résume les modes de configuration de switch, les positions de switch de canal disponibles et les résolutions, le taux de mise à jour de canal, et le débit de paquets tel qu'il s'applique à chaque canal ou canal auxiliaire du contrôleur de vol (Aux). Sous le tableau sont les descriptions pour chaque option.

| Canal | Contrôleur <br/>de vol | Hybrid | Wide | Full Res <br/>8ch | Full Res <br/>16ch Rate/2 | Full Res <br/>12ch Mixed |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1   | Sticks | **Portée<br/>normale** | **Portée<br/>normale** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 2   | Sticks | **Portée<br/>normale** | **Portée<br/>normale** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 3   | Sticks | **Portée<br/>normale** | **Portée<br/>normale** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 4   | Sticks | **Portée<br/>normale** | **Portée<br/>normale** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 5 | Aux 1 | **2-pos<br/>Arm** | **2-pos<br/>Arm** | **CRSF Ext<br/>Limits<br/>Arm*** | CRSF Ext<br/>Limits<sup>H</sup><br/>**Arm*** | CRSF Ext<br/>Limits<sup>H</sup><br/>**Arm*** |
| 6   | Aux 2 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 7   | Aux 3 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 8   | Aux 4 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 9   | Aux 5 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 10  | Aux 6 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 11  | Aux 7 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 12  | Aux 8 | *16-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 13  | Aux 9 | - | - | - | CRSF Ext<br/>Limits<sup>H</sup> | - |
| 14  | Aux 10 | **2-pos<br/>Arm*** | **2-pos<br/>Arm*** | **2-pos<br/>Arm*** | CRSF Ext<br/>Limits<sup>H</sup> | **2-pos<br/>Arm*** |
| 15  | Aux 11 | LQ% | LQ% | LQ% | CRSF Ext<br/>Limits<sup>H</sup> | LQ% |
| 16  | Aux 12 | RSSI% | RSSI% | RSSI% | CRSF Ext<br/>Limits<sup>H</sup> | RSSI% |
|  | Débits de <br/>paquets | 50 jusqu'à <br/>F1000 | 50 jusqu'à <br/>F1000 | Full Res <br/>seulement | Full Res <br/>seulement | Full Res <br/>seulement |

<small>* v4.0 changes, with the introduction of the new arming methods</small>
 
### Position de switch / résolution de canal {#switch-position-channel-resolution}

| Label | Description |
|:---:| --- |
| **Portée normale** | 10-bit ou 1024 positions mappées à PWM 988us à 2012us (1 bit = 1us) |
| **CRSF Ext Limits** | 10-bit ou 1024 positions mappées à PWM 885us à 2115us (1 bit = 1.23046875us) |
| **64-pos** | 6-bit qui est bon pour les modes de vol, flaps, train, etc. |
| **16-pos** | 4-bit qui est bon pour les modes de vol, flaps, train, etc. |
| **6-pos** | 3-bit qui est bon pour les modes de vol, flaps, train, etc. |
| **2-pos** | 1-bit pour Arm, ~1000us est l'état **désarmé** et ~2000us est l'état **armé** (voir les explications ci-dessous de pourquoi l'état armé est très important pour la sécurité et la performance) |
| **LQ%** | Link Quality % (RQly) exprimé comme une valeur 988us à 2012us |
| **RSSI%** | RSSI dBm % (1RSS/2RSS) exprimé comme une valeur 988us à 2012us |


!!! warning AVERTISSEMENT 
    SI vous utilisez `Arm using CH5`, **mettez votre switch d'armement sur AUX1**, et définissez-le comme **~1000 est désarmé, ~2000 est armé**.

!!! note "Sortie PWM 5 ExpressLRS 3.x"
    Si vous utilisez un récepteur avec des sorties PWM et que vous souhaitez utiliser la sortie PWM 5 sur le récepteur pour un servo, un train, etc. Allez dans l'interface WiFi du récepteur et mappez n'importe lequel des autres canaux vers la sortie PWM 5. Le canal Mixer 5 va toujours être utilisé pour armer le module TX, et sera un canal 2-position.

    N'est plus nécessaire à partir d'ExpressLRS 4.x. Sélectionnez l'un des modes Full Res et le canal 5 sera un canal entièrement proportionnel, comme les autres.

### Taux de mise à jour de canal versus débit de paquets {#channel-update-rate-versus-packet-rate}

| Label | Description |
|:---:| --- |
| **En gras** | Ce canal sera inclus dans chaque paquet au débit de paquets sélectionné (donc un débit de paquets 150Hz = taux de mise à jour de canal 150Hz) |
| H <br/> Demi-taux | La moitié des canaux sont inclus dans chaque paquet - Taux/2 (donc un débit de paquets 100Hz coupé en deux = taux de mise à jour de canal 50Hz) |
| RR <br/> Round Robin | Ces canaux attendent leur tour pour être envoyés dans un paquet (donc un débit de paquets 150Hz envoie un canal toutes les 7 packets = taux de mise à jour de canal 22Hz) |
| 50 jusqu'à<br/>F1000 | Les modes de switch **Hybrid** et **Wide** ne sont disponibles qu'aux débits de paquets 50Hz, 150Hz, 250Hz, 500Hz, D250Hz, D500Hz, F500Hz et F1000Hz |
| 100&333<br/>seulement | Les modes de switch **Full Resolution** (**8ch**, **16ch Rate/2**, **12ch Mixed**) ne sont disponibles qu'aux débits de paquets 100Hz Full et 333Hz Full |
 
## Description détaillée des modes de configuration de switch {#detailed-description-of-switch-configuration-modes}

!!! note
    Le mode de configuration de switch ne peut être changé que lorsqu'un récepteur n'est pas connecté à l'émetteur et quand l'émetteur n'est pas armé. Le mode est changé en utilisant la configuration LUA dans EdgeTX / OpenTX ou en utilisant des boutons, joystick, écran, etc. sur l'émetteur lui-même. 

ExpressLRS a quelques options pour comment les switches sont transmis ; Hybrid, Wide, Full Res 8ch, Full Res 16ch Rate/2, Full Res 12ch Mixed.

### Modes de configuration de switch Hybrid et Wide {#hybrid-and-wide-switch-configuration-modes}

Ces deux modes de switch ne sont disponibles que quand les débits de paquets 50Hz, 150Hz, 250Hz, 500Hz, D250Hz, D500Hz, F500Hz et F1000Hz sont sélectionnés.

Les entrées de stick (Chan 1-4) sont envoyées avec chaque paquet à la résolution de portée normale de 10-bit ou 1024 positions mappées à un PWM de 988us à 2012us (1 bit = 1us) ce qui correspond à -100% et 100% dans EdgeTX / OpenTX.

<figure markdown>
![Normal Range](../assets/images/channelrange-normal.png)
</figure>

Le premier switch (Chan 5 / AUX 1) est envoyé avec chaque paquet. **METTRE VOTRE ARM SUR CE CANAL / AUX 1**. Il est utilisé pour activer les garde-fous et les paramètres de performance dans le logiciel et le matériel. Voir la FAQ ci-dessous. Ce switch est 1-bit / 2-position et est mappé à un PWM de **~1000us pour désarmé et ~2000us pour armé**.

Pour les 7 switches restants (Chan 6 jusqu'à 12 /  AUX 2 jusqu'à AUX 8), seulement un switch est envoyé avec chaque paquet et est fait défiler à chaque paquet (Round Robin).

En mode **Hybrid**, AUX2-AUX7 / Chan6-11 sont 3-bit et peuvent être utilisés comme des switches 2-position, 3-position ou 6-position ou des boutons sélecteurs. Ceux-ci sont mappés à un PWM de 1000us à 2000us.

|Switch<br/>2-pos |Switch<br/>3-pos |Switch<br/>6-pos | PWM d'entrée<br/>de canal approx. (us) | Sortie<br/>de canal (us) | Mode ArduPilot
|:--: | :--: | :--: | :--: | :--: | --
|1|1|1|988 | 1000 | Mode1 (position haute pour 2-pos / 3-pos)
|||2|1192 | 1275 | Mode2
|||3|1398 | 1425 | Mode3
||2|-|1500 | 1500 | Mode4 (position centrale en 3-pos)
|||4|1602 | 1575 | Mode4
|||5|1807 | 1725 | Mode5
|2|3|6|2012 | 2000 | Mode6 (position basse pour 2-pos / 3-pos)

En mode **Hybrid**, AUX8 / Chan12 est 4-bit / 16-position et est mappé à la table PWM ci-dessous. Il faut 7 paquets pour envoyer l'ensemble complet des switches avant de revenir en cycle à AUX2. Vous pouvez empiler tous vos modes ici, style Bardwell, ou obtenir une action de pan de caméra low-res (180 degrés / 16 = ~11 deg par position ce qui n'est pas terrible). Les esprits mathématiques astucieux remarqueront qu'il n'y a pas de "position centrale" (1500us) dans un switch 16-position, donc utiliser AUX8 avec un switch 3-position signifie que ça sortira à 1533 au contrôleur de vol.

| Switch Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| PWM&nbsp;d'entrée&nbsp;de&nbsp;canal&nbsp;approx.&nbsp;(us) | 988 | 1056 | 1125 | 1193 | 1261 | 1329 | 1398 | 1466 | 1534 | 1602 | 1671 | 1739 | 1807 | 1875 | 1944 | 2012 | 
| PWM&nbsp;de&nbsp;sortie&nbsp;de&nbsp;canal&nbsp;(us) | 1000 | 1066 | 1133 | 1200 | 1266 | 1333 | 1400 | 1467 | 1533 | 1600 | 1666 | 1733 | 1800 | 1866 | 1933 | 2000 |

En mode **Wide**, AUX2-AUX8 / Chan6-12 sont 6-bit / 64-position. Il faut 8 paquets pour envoyer l'ensemble complet des switches avant de revenir en cycle à AUX2 (un de plus que **Hybrid**). **Wide** utilise le 8e slot pour transmettre des données extra au récepteur, incluant la puissance actuelle de l'émetteur. Notez qu'dans ExpressLRS 3.x, le mode switch Wide est 64-position pour les ratios de télémétrie 1:2 et 1:4, mais 128-position pour tous les autres ratios de télémétrie.

Si vous utilisez ArduPilot en mode **Wide** vous verrez que les sorties de canal ne s'alignent pas très bien avec la plage de sortie standard -100% (988us) à +100% (2012us) dans EdgeTX / OpenTX quand vous utilisez un sélecteur 6-position comme entrée. Les deux premières et les deux dernières positions sont binées dans le Mode 1 et le Mode 6 respectivement. Pour obtenir les 6 modes ArduPilot complets, allez à la page Outputs sur la configuration de modèle OpenTX et définissez le min / max pour les canaux à -75% / +75%.

### Modes de configuration de switch Full Resolution :new: {#full-resolution-switch-configuration-modes}

Ces modes de switch viennent en trois saveurs basées sur le nombre de canaux de sortie que vous souhaitez et ne sont disponibles qu'aux débits de paquets 100Hz Full et 333Hz Full.

=== "Version 4.0 Changes"
    1. **8ch** - Les canaux 1 à 8 sont envoyés 10-bit, au débit de paquets sélectionné.

    2. **16ch Rate/2** - Tous les canaux sont envoyés 10-bit mais à demi-taux.

    3. **12ch Mixed** - Les canaux 1 à 4 sont envoyés 10-bit au débit de paquets sélectionné. Les canaux 5 à 12 sont ensuite envoyés à 10-bit mais à demi-taux.

=== "Version 3.x"
    1. **8ch** - Les canaux 1 à 4 et les canaux 6 à 9 sont envoyés 10-bit, au débit de paquets sélectionné, avec le canal 5 (AUX1) en 1-bit (2-position) pour l'Arming.

    2. **16ch Rate/2** - Tous les canaux sont envoyés 10-bit mais à demi-taux.

    3. **12ch Mixed** - Les canaux 1 à 4 sont envoyés 10-bit avec le canal 5 (AUX1) en 1-bit (2-position) pour l'Arming au débit de paquets sélectionné. Les canaux 6 à 13 sont ensuite envoyés à 10-bit mais à demi-taux.

Toutes ces positions 10-bit ou 1024 sont mappées à PWM 885us à 2115us dans ce qui est appelé **"CRSF Extended Limits"**

<figure markdown>
![CRSF Extended Limits](../assets/images/channelrange-crsf.png)
</figure>

## FAQ {#faq}

### <span class="custom-heading" data-id="1">Qu'est-ce qui est si important avec l'Arming ?</span> {#whats-so-important-with-arming}

??? Note Qu'y a-t-il de si important avec l'armement ?

    **SAFETY**

    Votre émetteur et récepteur agissent différemment quand “armé” et quand “désarmé”. Quand désarmé, l'émetteur et le récepteur sont libres d'ajuster leur communication afin de rendre les opérations LUA et autres configurations plus réactives. Quand "désarmé", tout apparaîtra fonctionner de façon appropriée mais aucun des garde-fous ne sera en place et la performance ne sera pas ce que vous attendez. 

    !!! warning inline end "Aucun garde-fou"
        Sans ces garde-fous, ces actions peuvent interrompre la transmission OTA causant des déconnexions et ultimement le failsafe.

    Quand `Armé`, ces garde-fous sont appliqués :

    - Toutes les entrées "Button" sur les modules TX externes sont désactivées
    - Tous les "Joystick" (boutons 5-way) sur les modules TX externes sont désactivés
    - Bump to Share est désactivé
    - VTX Admin est désactivé
    - Le changement de canal VTX intégré est désactivé

    **PERFORMANCE**

    Quand `Armé`, ces fonctionnalités de performance sont activées :

    - Dynamic Power est entièrement activé
        - Manquer un paquet de télémétrie poussera la puissance de transmission au Max
        - Une déconnexion soudaine ou un Failsafe poussera la puissance de transmission au Max
    - Le mode de télémétrie de course désactive la télémétrie
        - Tous les paquets sont alors dédiés aux paquets de contrôle.
    - Certains contrôles de ventilateur basés sur la thermique sont activés
        - Disponible sur certains modules TX sélectionnés

### <span class="custom-heading" data-id="2">Pourquoi continuez-vous à dire "*put arm on AUX1*" ?</span> {#why-do-you-keep-saying-put-arm-on-aux1}

??? Note "Pourquoi continuez-vous à dire "*put arm on AUX1*" ?"
    Pour des raisons de sécurité et de performance.

    AUX1 est envoyé avec chaque paquet sortant, c'est la façon la plus fiable d'être capable de dire à votre modèle de désarmer. Si votre switch d'armement est sur un autre canal aux, il peut y avoir plusieurs paquets avant que ce switch soit transmis, et il n'y a aucune garantie que le RX reçoive réellement ce paquet. Il y a une chance non négligeable que votre modèle **ne désarme jamais** si la qualité de lien est basse et s'il se trouve que le paquet contenant le switch d'armement est manqué à chaque fois. Forcer le switch d'armement dans chaque paquet sur AUX1 signifie que si **n'importe quel** paquet est reçu par ExpressLRS, ça désarmera votre modèle, pas juste une chance de moins de 1 sur 7.

    Ceci protège aussi contre les désarmements involontaires causés par un paquet corrompu changeant la valeur du switch d'armement à désarmé. Betaflight requiert que 4x commandes "disarm" soient reçues avant le désarmement pour se garder de cette possibilité. Avec arm sur AUX1, un seul paquet corrompu ne peut pas désarmer votre modèle. Avec arm sur AUX2-8, la valeur de switch corrompue unique sera envoyée 6 fois avant que la valeur soit rafraîchie, mais le contrôleur de vol aurait déjà désarmé à ce point.

    Veuillez utiliser Aux 1 / Chan 5 avec ~1000us comme état **désarmé** et ~2000us comme état **armé**.

### <span class="custom-heading" data-id="3">J'utilise un switch 3-pos pour arm, ce logiciel est inutilisable ?</span> {#i-use-a-3-pos-switch-for-arm-this-software-is-unusable}

??? Note "J'utilise un switch 3-pos pour arm, ce logiciel est inutilisable ?"
    Bonne nouvelle, vous pouvez toujours utiliser un switch 3-position pour armer ! Cependant, vous aurez besoin d'ajuster les paramètres d'entrée de modèle / mixer pour AUX1 dans EdgeTX / OpenTX pour remapper le switch pour être un switch 2-position / on-off. Si votre switch d'armement 3-position avait aussi une seconde fonction, telle que l'activation de Blackbox, utilisez simplement l'un des autres canaux pour envoyer le même switch sur un second canal en utilisant les paramètres d'entrée de modèle / mixer EdgeTX / OpenTX.

### <span class="custom-heading" data-id="4">Et le mode de switch un bit "Normal" ?</span> {#what-about-normal-one-bit-switch-mode}

??? Note "Et le mode de switch un bit "Normal" ?"
    Dans la version 1.0 d'ExpressLRS, il y avait aussi un mode de switch appelé "Normal" où il y avait huit switches 1-position envoyés dans chaque paquet. Ce mode a été retiré dans la version 2.0 à cause de son impopularité et l'espace flash a été utilisé pour d'autres fonctionnalités. Veuillez utiliser les modes Hybrid ou Wide et tous les débits de paquets haute performance.

### <span class="custom-heading" data-id="5">Chaque fois que je change le mode de switch dans Lua, ça change de retour ! Mon émetteur est cassé ?</span> {#every-time-i-change-switch-mode-in-lua-it-changes-back-is-my-transmitter-broken}

??? Note "Chaque fois que je change le mode de switch dans Lua, ça change de retour ! Mon émetteur est cassé ?"
    Si le Lua se charge alors vous savez que ça communique avec votre émetteur. Cependant, le mode de switch ne peut être changé que quand un récepteur n'est pas connecté et fait apparaître comme si les changements ne se sauvent pas. Ceci est fait pour assurer la cohérence entre l'interprétation RX et TX des données de switch étant activement transmises. Ceci est un garde-fou. Éteignez votre récepteur, attendez le callout "Telemetry Lost", et le changement de mode de switch va stick / se sauvegarder. Le récepteur parlera à l'émetteur quand il est allumé pour handshake sur les nouveaux paramètres.

<script src="../../assets/javascripts/admonition-enhancement.js"></script>
