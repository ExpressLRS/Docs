---
template: main.html
description: Le Backpack ExpressLRS ouvre de nouvelles possibilités, comme le réglage à distance de vos lunettes FPV.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Qu'est-ce qu'un Backpack ? {#what-is-a-backpack}

Un Backpack est un appareil additionnel qui facilite la communication sans fil entre un module ExpressLRS et un autre appareil (p. ex. un récepteur vidéo sur vos lunettes) en utilisant le protocole ESPnow.

<figure markdown>
![Communications Backpack](https://github.com/ExpressLRS/Backpack/raw/master/img/flow-diagram-backpack.jpg)
<figcaption>Communication entre un module ExpressLRS et un récepteur vidéo</figcaption>
</figure>

## Scénario d'utilisation {#usage-scenario}

Vous vous préparez à voler avec d'autres, et votre canal vidéo préféré est déjà utilisé. On vous demande d'utiliser R2 car c'est le seul libre. En utilisant le [script Lua ExpressLRS](../../quick-start/transmitters/lua-howto.md#vtx-administrator), vous changez le réglage en R2 (ceci pendant que votre aéronef est encore sans alimentation). Vous allumez vos lunettes équipées d'un VRX Backpack. Puis branchez votre aéronef. À l'établissement de la connexion, le VTX et le VRX sont automatiquement définis à R2. Vous êtes maintenant prêt à voler. Pas de bidouille de canaux dans l'OSD ni sur vos lunettes.

## Bon, je suis conquis. De quoi ai-je besoin pour faire ça fonctionner ? {#okay-im-sold-what-do-i-need-to-get-this-working}

Vous avez déjà la majorité du matériel requis. La plupart des modules ExpressLRS basés ESP viennent avec le TX Backpack. Pour le VRX Backpack, vous pouvez réutiliser n'importe quel récepteur ExpressLRS basé ESP (les récepteurs EP1/EP2 sont recommandés car ils ont des boot pads, au lieu de boot buttons), ou pour une route DIY complète, vous aurez besoin d'un module ESP-01F.

Un VRX Backpack du commerce est également disponible chez Happymodel : l'[EP82](https://www.happymodel.cn/index.php/2021/11/10/ep82-vrx-backpack-module-for-control-rapidfire-vrx-with-elrs-tx-module/)

Voir les tableaux ci-dessous pour une liste partielle des appareils supportés :

!!! info "Exigence Backpack"
    Toutes les nouvelles releases TX ExpressLRS après le 10 octobre 2023 requièrent un TX backpack pour être intégré dans le matériel.

    La liste ci-dessous n'est ni définitive ni exhaustive. 

### Targets TX-Backpack supportés {#supported-tx-backpack-targets}

| Module TX    | Support |
| ---------------------- | ---------------- |
| Happymodel ES24TX Pro | ✔️ Entièrement supporté  |
| Happymodel ES24TX  | ✔️ Entièrement supporté  |
| Happymodel Slim Pro  | ✔️ Entièrement supporté  |
| Happymodel Slim Ironman | ✔️ Entièrement supporté  |
| Happymodel Slim T-Lite| ✔️ Entièrement supporté  |
| Happymodel ES900TX  | ✔️ Entièrement supporté  |
| Happymodel ES915TX (version STM32)  | ❌ Non compatible  |
| FrSky R9M | ✔️ Supporté avec l'ajout d'un ESP8285 |
| FrSky R9 (tous les autres)  | ❌ Non compatible  |
| NamimnoRC Flash (version STM32)  | ✔️ Entièrement supporté |
| NamimnoRC Flash OLED(version ESP)  | ✔️ Entièrement supporté |
| NamimnoRC Voyager (version STM32)  | ✔️ Entièrement supporté |
| NamimnoRC Voyager OLED(version ESP)  | ✔️ Entièrement supporté |
| Axis Flying THOR  | ✔️ Entièrement supporté |
| HGLRC Hermes | ❌ Non compatible  |
| BETAFPV 2.4 Micro TX 1W | ✔️ Entièrement supporté  |
| BETAFPV 2.4 Micro TX 500mW | ❌ Non compatible  |
| BETAFPV 900 Micro TX | ❌ Non compatible  |
| RadioMaster Zorro  | ✔️ Entièrement supporté |
| RadioMaster Pocket  | ✔️ Entièrement supporté |
| Jumper Aion T-Pro Internal | ❌ Non compatible  |
| Jumper Aion Nano | ❌ Non compatible  |
| Vantac Lite | ❌ Non compatible  |
| ImmersionRC Ghost TX | ❌ Non compatible  |
| QuadKopters 2.4 TX | ❌ Non compatible  |
| SIYI FM30 | ❌ Non compatible  |
| DIY TX  | ✔️ Entièrement supporté avec l'ajout d'un ESP8285  |

!!! info "Backpacks récepteurs"
    TOUS les récepteurs ExpressLRS basés ESP peuvent être convertis en Backpacks récepteurs.

    La liste ci-dessous n'est ni définitive ni exhaustive.

### Targets VRX-Backpack supportés {#supported-vrx-backpack-targets}

| Target Backpack | Compatibilité | Testé ?|
| ---------------------- | ---------------- | ---------------- |
| Happymodel EP1/EP2 | ✔️ Compatible | Oui |
| Happymodel ES900RX | ✔️ Compatible | Oui |
| Happymodel EP82 | ✔️ Compatible | Oui |
| BETAFPV Nano 2.4 | ✔️ Compatible | Non |
| Flywoo EL24E | ✔️ Compatible | Non |
| Flywoo EL24P | ✔️ Compatible | Non |
| Ghost ATTO | ❌ Non compatible | N/A |
| HappyModel PP | ❌ Non compatible | N/A |
| HGLRC 2400RX | ✔️ Compatible | Non |
| JHEMCU / HiYOUNGER EP24S | ✔️ Compatible | Non |
| JHEMCU / HiYOUNGER SP24S | ✔️ Compatible | Non |
| JHEMCU / HiYOUNGER RX24T | ❓ Incertain | Non |
| Matek R24-S | ✔️ Compatible | Non |
| Matek R24-D | ✔️ Compatible | Non |
| Jumper Aion RX | ✔️ Compatible | Non |
| Vantac 2.4GHz RX | ✔️ Compatible | Non |
| Namimno Flash (ESP) | ✔️ Compatible | Non |
| QuadKopters Nano | ✔️ Compatible | Non |
| SIYI FR Mini | ❌ Non compatible | N/A |

### Les récepteurs vidéo actuellement supportés incluent : {#video-receivers-currently-supported-include}

| Module VRX    | Support |
| ---------------------- | ---------------- |
| ImmersionRC Rapidfire  | ✔️ Entièrement supporté (versions 1.2.5 du firmware rapidFIRE et plus tardives)  |
| SkyZone SteadyView | ✔️ Entièrement supporté  |
| TBS Fusion  | ✔️ Entièrement supporté (FTDI requis)  |
| Module RX5808 générique (certains)  | ✔️ Entièrement supporté  |
| Module FENIX  | ✔️ Entièrement supporté  |
| HDZero VRX4  | ✔️ Entièrement supporté  |
| Lunettes HDZero (intégré, aucun mod requis)  | ✔️ Entièrement supporté  |

## Je suis prêt à continuer. Que faire ensuite ? {#im-ready-to-proceed-what-do-i-do-next}

Si votre module TX est déjà équipé d'un TX backpack (voir la liste ci-dessus), votre prochaine étape est de mettre à jour le firmware du backpack. Procédez à la [page de configuration du TX Backpack](backpack-tx-setup.md) pour plus de détails.

Si vous utilisez un module TX DIY et voulez ajouter un backpack à celui-ci, procédez au [Wiki Backpack](https://github.com/ExpressLRS/Backpack/wiki).

Pour le VRX Backpack, vous aurez besoin de d'abord mettre à jour le firmware sur l'appareil ESP. Le firmware dépendra fortement duquel module VRX vous l'utiliserez dessus. Procédez à la [page de configuration du VRX Backpack](backpack-vrx-setup.md) pour plus d'infos.

## Utilisation du Backpack {#backpack-usage}

### Codes de statut LED {#led-status-codes}

* Fixe - Le backpack est allumé et prêt à recevoir des paquets.
* Clignotement rapide continu - Le mode WiFi est actif, et soit le point d'accès est prêt pour la connexion soit le Backpack s'est connecté à votre réseau WiFi local (0.2.0 ; Home Network SSID et Password ont été définis).
* Double clignotement, pause - Le Backpack est en mode Binding. En utilisant le script Lua ExpressLRS, appuyez sur `Bind`, et le TX Backpack devrait se biner avec le VRX Backpack.

### Opération du bouton (si présent) {#button-operation-if-present}

* Appuyer et maintenir le bouton enfoncé pendant l'allumage met l'appareil en mode Bootloader. De ici, vous pouvez flasher le firmware via UART en utilisant un dongle FTDI (USB vers UART Bridge). La LED sur l'appareil Backpack sera FIXE quand dans ce mode.
* Une pression simple pendant le mode Normal ou Binding mettra l'appareil en mode WiFi.
* Une pression simple pendant le mode WiFi remettra l'appareil en mode Normal.

### Binding {#binding}

Tout comme n'importe quel appareil ExpressLRS, vous pouvez définir une **Binding Phrase** pour les deux le TX Backpack et le VRX Backpack de sorte qu'ils se binadent automatiquement entre eux pendant l'allumage. Cette Binding Phrase peut être la même que ce que vous avez utilisé avec vos autres appareils ExpressLRS ou peut être entièrement différente. Le concept est le même.

Si vous préférez binder manuellement, la procédure est la suivante :

1. Assurez-vous que vous n'avez pas flashé le firmware VRX avec une Binding Phrase.
2. Faites un cycle d'alimentation du VRX Backpack 3 fois toutes les ~30s. Cet intervalle donne assez de temps pour que vos lunettes et module VRX s'allument et s'éteignent plus gracieusement. Si votre VRX Backpack a un bouton, il peut aussi être utilisé pour faire un cycle d'alimentation de l'appareil en cyclant entre le mode WiFi et le mode Normal 3x (comme le mode WiFi redémarre l'appareil).
3. La LED sur le Backpack devrait maintenant clignoter deux fois suivie d'une brève pause, puis répète, indiquant qu'il est en mode Binding.
4. En utilisant le script Lua ExpressLRS, naviguez vers l'option `Bind`. Appuyez une fois, et la LED sur les deux Backpacks devrait clignoter une fois et rester FIXE par la suite.
5. Vos Backpacks sont maintenant binés et connectés, et vous pouvez maintenant utiliser **VTX Administrator** sur le script Lua ExpressLRS pour synchroniser vos modules VTX et VRX.

### Timeouts {#timeouts}

Quand en mode Binding (double clignotement & pause) et aucun paquet Bind n'a été reçu dans les 120s, le VRX Backpack basculera en mode WiFi. Ceci fournit aux utilisateurs un moyen d'entrer en mode WiFi quand leur VRX Backpack n'a pas de bouton.
