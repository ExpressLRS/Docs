---
template: main.html
description: Contrôle VTX série
title: Serial VTX
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTE"
    SmartAudio/Tramp sont des protocoles définis de façon lâche, avec des cas limites, des interprétations erronées et des implémentations clonées bâclées. ExpressLRS *n'a pas* l'intention de supporter la vaste majorité des VTX. SmartAudio a été testé sur un TBS Unify Pro32 HV, et Tramp a été testé sur un ImmersionRC Tramp HV, et les deux ont été testés avec OpenVTX. Ça pourrait fonctionner sur d'autres matériels, mais ce n'est pas garanti et des changements ne seront pas faits pour accommoder des implémentations cassées.

!!! note "NOTE"
    ESP32 est la seule plateforme supportée pour SmartAudio/Tramp pour l'instant ; les récepteurs ESP8266 ne disposent pas de la fonctionnalité UART nécessaire pour faire ceci correctement et ne sont donc pas supportés.

## Description {#description}

ExpressLRS a maintenant le support pour contrôler un émetteur vidéo externe à travers les protocoles SmartAudio/Tramp. Ceci est une fonctionnalité puissante pour les utilisateurs PWM+FPV qui n'ont pas de contrôleur de vol pour gérer leurs paramètres VTX.

## Exigences matérielles {#hardware-requirements}

Utiliser le contrôle VTX série requiert au moins une broche UART TX secondaire assignée sur votre récepteur basé ESP32, comme le RadioMaster RP4TD ou le BetaFPV SuperP. Vous pourriez avoir besoin d'assigner une broche comme Serial TX en utilisant la section "Other devices" du script Lua, ou en utilisant le [Web UI RX](../quick-start/webui.md) si un n'est pas déjà configuré.

## Exigences logicielles {#software-requirements}

Assurez-vous que votre module d'émission et votre récepteur sont à jour avec les dernières versions de release ; suivez le [Guide de mise à jour du firmware](../quick-start/getting-started.md) pour des instructions détaillées.

La version minimale pour utiliser cette fonctionnalité est :
- Firmware récepteur : `3.5.0`

## Configuration du contrôle VTX série (via Lua) {#setting-up-serial-vtx-control-via-lua}

1. Ouvrez le script Lua ExpressLRS, faites défiler jusqu'en bas et sélectionnez `Other Devices`, puis sélectionnez votre récepteur.

1. Sélectionnez `Output Map`, et assignez un `Output Ch` disponible comme `Serial2 TX`.

1. Sélectionnez "BACK" pour revenir au menu RX principal

1. Sélectionnez `Protocol2` et définissez-le à `SmartAudio` ou `Tramp`. Ceci configure le RX pour sortir du SmartAudio ou du Tramp sur la broche précédemment sélectionnée.

1. Câblez la `Output Ch` sélectionnée à la broche SmartAudio ou Tramp de votre émetteur vidéo

1. Sélectionnez "BACK" pour revenir au menu Lua principal

1. Vous pouvez maintenant utiliser la fonction ExpressLRS [VTX Administrator](../quick-start/transmitters/lua-howto.md#vtx-administrator) pour contrôler votre VTX

## Détails d'implémentation {#implementation-details}

ExpressLRS n'a pas l'intention de supporter le contrôle VTX complet, et particulièrement pas la fonctionnalité "VTX Table". À cette fin, voici quelques-unes des décisions d'implémentation que nous avons faites en supportant SmartAudio/Tramp

### Bandes/Canaux {#bandschannels}

Seulement les bandes A/B/E/F/R/L et les canaux 1-8 sont supportés. Les fréquences personnalisées et les VTX non-5.8GHz ne fonctionnent pas, et nous ne cherchons pas à les faire fonctionner.

### Bidirectionnalité {#bidirectionality}

Ces protocoles supportent des méthodes pour confirmer les paramètres sur le VTX et les mettre à jour sur l'appareil contrôlant (contrôleur de vol, RX). Notre implémentation est unidirectionnelle seulement.

### Niveaux de puissance SmartAudio {#smartaudio-power-levels}

SmartAudio a 3 façons différentes de spécifier un niveau de puissance : une valeur de sortie DAC brute, une sortie de puissance en dBm, ou un "niveau de puissance" commençant à 0. Nous avons choisi d'implémenter la troisième option.

Voici le résultat sur un Unify Pro32 HV

| VTX Administrator "Pwr Lvl" | Puissance de sortie en dBm | Puissance de sortie en mW |
|-----------------------------|---------------------|--------------------|
| 1                           | 14                  | 25                 |
| 2                           | 23                  | 200                |
| 3                           | 27                  | 500                |
| 4                           | 29                  | 800                |

### Mode pit SmartAudio {#smartaudio-pit-mode}

SmartAudio propose là encore 3 façons différentes de faire la même chose : le mode pit peut être spécifié comme "in-range", "out-range", **les deux en même temps**, ainsi que d'un indicateur d'activation (documenté à l'envers par rapport au fonctionnement réel). Il est difficile de déterminer la façon "correcte" d'entrer/sortir du pitmode, et ça ne s'est jamais comporté comme je m'y attendais dans les tests. YMMV.

### Niveaux de puissance Tramp {#tramp-power-levels}

ImmersionRC Tramp prend une approche complètement différente des niveaux de puissance ; envoyez simplement la puissance de sortie que vous voulez en mW. Malheureusement ceci ne correspond pas à notre approche "Pwr Lvl" depuis VTX Administrator, alors nous avons dû déterminer arbitrairement quelques niveaux de puissance de sortie. Le matériel ImmersionRC ne supportera que les 5 premiers ; les 3 derniers sont des options "YMMV" pour les émetteurs vidéo "autres" qui supportent le protocole Tramp.

| VTX Administrator "Pwr Lvl" | Puissance de sortie en mW                        |
|-----------------------------|-------------------------------------------|
| 1                           | 10                                        |
| 2                           | 25                                        |
| 3                           | 200                                       |
| 4                           | 400                                       |
| 5                           | 600                                       |
| 6                           | 1000 (non supporté par ImmersionRC Tramp) |
| 7                           | 1600 (non supporté par ImmersionRC Tramp) |
| 8                           | 3000 (non supporté par ImmersionRC Tramp) |