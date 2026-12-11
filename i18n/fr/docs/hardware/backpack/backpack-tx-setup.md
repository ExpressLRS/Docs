---
template: main.html
description: Comment configurer, flasher, et mettre à jour votre TX Backpack ExpressLRS.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Guide de firmware du TX Backpack {#transmitter-backpack-firmware-guide}

<figure markdown>
![Configurator Backpack](../../assets/images/backpackconf.png)
<figcaption>Configurator Backpack</figcaption>
</figure>

La plupart des modules ExpressLRS basés ESP viennent avec le TX Backpack. Un "TX Backpack" se réfère à un microcontrôleur additionnel capable WiFi à l'intérieur du module TX, qui peut communiquer sans fil avec des "récepteurs Backpack". Ceci permet au TX de communiquer avec d'autres appareils tels que vos lunettes (pour changer le canal VRX), des timers de course, des trackers d'antenne, des stations de contrôle au sol, etc.

### Configuration {#setup}

- Ouvrez l'ExpressLRS Configurator et sélectionnez `Backpack` dans la barre de menu à gauche.
- Sélectionnez la dernière version de Release Backpack depuis le menu déroulant `Releases`.
- Sélectionnez votre target d'appareil. S'il y a un target qui correspond à votre matériel, utilisez-le. Si vous ne pouvez pas trouver un target qui correspond à votre module TX, utilisez les targets `Generic backpack for any TX module`.
- Entrez votre Binding Phrase et votre SSID et mot de passe Home WiFi (Optionnel).
- Choisissez votre `Flashing Method` basé sur votre matériel (choisissez parmi les options ci-dessous) :

### Flashage via USB/UART (pour les anciens modules TX avec DIP switches / jumper pins) {#flashing-via-usbuart-for-older-tx-modules-with-dip-switches-jumper-pins}

S'applique à : Les anciens modules TX qui ont des DIP switches ou jumper pins, p. ex. `Happymodel TX modules`. Les modules d'émission récents ne requièrent aucune préparation préalable avant de flasher le firmware TX-Backpack. Si votre module TX n'a pas de DIP switches ou jumper pins, vous pouvez sauter cette étape, et procéder au flashage via Passthrough ou WiFi.

Pour les anciens modules TX comme les Happymodel TX Modules, vous aurez besoin de déplacer les jumpers ou DIP switches dans la position correcte avant de flasher le firmware. Veuillez voir la section Flashage USB/UART de votre module TX particulier pour la position du jumper ou DIP switch.

- [Jumpers ES24TX](../../quick-start/transmitters/es24tx.md#via-uart)
- [Jumpers ES900TX](../../quick-start/transmitters/es900tx.md#via-uart)

Vous avez besoin d'activer le jumper ou DIP switch `Backpack Flashing` (paire du milieu). L'ouverture du boîtier du module sera aussi nécessaire pour accéder aux boutons sur les modules. Assurez-vous que votre ordinateur reconnaît votre module TX comme un `USB to UART Bridge`. Les pilotes Windows sont linkés dans les Guides de flashage.

Pour les modules TX NamimnoRC Flash et Voyager sans écran OLED (Gen 1 basés STM), assurez-vous d'être capable d'accéder à la page Backpack Web Update (voir [Guide de flashage](../../quick-start/transmitters/flash2400.md)) via WiFi.

Pour les modules TX Happymodel, connectez-vous à votre ordinateur via USB. Comme énoncé ci-dessus, le module devrait être détecté comme un `USB to UART Bridge` et les jumpers/DIP switches sont définis dans la position correcte (les pins/switches du milieu devraient être On).

**Danse des boutons :** Quelques boutons doivent être pressés sur le module pendant que le firmware compile. Appuyez et maintenez le bouton `GPI0` puis le bouton `RST` (GPIO est toujours pressé) puis relâchez le bouton `RST` et ensuite le bouton `GPIO`.

<figure markdown>
![Boutons du module](../../assets/images/backpackbuttons.jpg)
<figcaption>Boutons du module</figcaption>
</figure>

- Dans le Configurator, sélectionnez l'option `UART` sous `Flashing Method`.
- Assurez-vous d'avoir complété les étapes dans la section Configuration ci-dessus, puis cliquez `Flash` sur l'ExpressLRS Configurator.
- Attendez que le processus se complète et vous devriez voir la notification `Success` verte.
- Débranchez l'USB et changez la position des jumpers/DIP switches pour la `Normal Operation` (reportez-vous à la page Guide de flashage du module pour la position correcte).
- Remettez le cover du module et attachez-le à votre baie de module.

### Flashage via Passthrough {#flashing-via-passthrough}

S'applique à : Les modules TX plus récents qui n'ONT PAS de DIP switches / jumper pins, p. ex. `Radiomaster Ranger Series`

- Branchez un câble USB Data dans le module TX.
- Dans le Configurator, sélectionnez l'option `Passthrough` sous `Flashing Method`.
- Assurez-vous d'avoir complété les étapes dans la section Configuration ci-dessus, puis cliquez `Flash` sur l'ExpressLRS Configurator.
- Attendez que le processus se complète et vous devriez voir la notification `Success` verte.

### Flashage via WiFi {#flashing-via-wifi}

S'applique à : Tous les modules TX qui ont un Backpack (cette méthode suppose que le firmware Backpack a été flashé dans le passé et est fonctionnel).

- En utilisant le script Lua ExpressLRS, naviguez vers `WiFi Connectivity` et sélectionnez `Enable Backpack WiFi`.
- Le script Lua montrera brièvement `Sending`, puis reviendra au menu WiFi.
- Le point d'accès WiFi Backpack (ou Home WiFi, si vous l'avez activé) va s'activer.

!!! info "Home WiFi"
    Avec votre Home Network SSID et Password définis, quand vous activez le mode WiFi via le script Lua (`WiFi Connectivity` -> `Enabled Backpack WiFi`), le Backpack essaiera de se connecter à votre réseau Home WiFi. Une fois connecté, vous pouvez accéder à la page Web Update via http://elrs_txbp.local/ et uploader votre firmware là.

- Si vous n'utilisez PAS le Home WiFi, connectez-vous au point d'accès WiFi `ExpressLRS TX Backpack` (le mot de passe est `expresslrs`) et naviguez votre navigateur à http://10.0.0.1/.
- Si vous utilisez le Home WiFi, naviguez votre navigateur à http://elrs_txbp.local/.
- Dans le Configurator, sélectionnez l'option `WIFI` sous `Flashing Method`.
- Assurez-vous d'avoir complété les étapes dans la section Configuration ci-dessus, puis cliquez `Flash` sur l'ExpressLRS Configurator.
- Attendez que le processus se complète et vous devriez voir la notification `Success` verte.

- Alternativement, vous pouvez builder le fichier de firmware, puis le glisser à la WebUI. Pour faire ceci, assurez-vous d'avoir complété les étapes dans la section Configuration ci-dessus, puis cliquez `Build` sur l'ExpressLRS Configurator.
- Prenez le `firmware.bin.gz` construit (ne le décompressez PAS) et drag-and-drop-le dans la section File Upload de la page web. Si vous utilisez un Backpack basé ESP32, le nom de fichier peut être `firmware.bin`. Drag-and-drop-le dans la section File Upload de la page web.
- Cliquez `Update`. Attendez un peu (~10s) pour le "Update Success! Rebooting...". L'AP devrait disparaître et se déconnecter automatiquement.

<figure markdown>
![ESP WiFi](../../assets/images/backpackwifiESP.png)
<figcaption>WiFi ESP</figcaption>
</figure>

### Flashage via WiFi (anciens modules TX NamimnoRC Gen1) {#flashing-via-wifi-older-namimnorc-gen1-tx-modules}

Pour les modules TX NamimnoRC de première génération (Pas d'OLED), vous aurez à d'abord `Build` le firmware Backpack. Une fois buildé, prenez le fichier `backpack.bin` depuis le dossier que l'ExpressLRS Configurator a ouvert. Ouvrez l'URL http://elrs_tx.local sur votre navigateur et faites défiler jusqu'à où la section **WiFi Backpack Firmware Update** est (montrée dans l'image ci-dessous). Si la page ne charge pas, assurez-vous d'avoir suivi le guide de flashage Wifi pour ces modules (voir [Guide de flashage](../../quick-start/transmitters/flash2400.md#via-wifi)).

<figure markdown>
![Backpack WiFi](../../assets/images/backpackwifi.png)
<figcaption>Backpack Wifi</figcaption>
</figure>

Attendez un peu (~10s) après que le message "Update Success! Rebooting..." apparaît avant de faire un cycle d'alimentation du module. Votre TX Backpack devrait maintenant être prêt.

### Flashage via ETX Passthrough {#flashing-via-etx-passthrough}

S'applique à : Les modules TX ExpressLRS internes, p. ex. `RadioMaster Zorro TX Backpack`, `RadioMaster TX16S Backpack`, etc.

!!! info Pour info
    Cette méthode est le résultat de l'effort collaboratif entre EdgeTX, RadioMaster, et ExpressLRS.

- Avec votre radiocommande allumée, connectez un câble USB data au port USB data de la radio.
- Sélectionnez `USB Serial(Debug)` ou `USB Serial(VCP)` dans la fenêtre d'options qui pop up.

<figure markdown>
![photo usb](../../assets/images/tx-internalUSBPlugged.jpg)
</figure>

<figure markdown>
![Option Debug](../../assets/images/tx-internalSerialDebug.jpg)
</figure>

- Dans le Configurator, sélectionnez l'option `EdgeTXPassthrough` sous `Flashing Method`.
- Assurez-vous d'avoir complété les étapes dans la section Configuration ci-dessus, puis cliquez `Flash` sur l'ExpressLRS Configurator.
- Attendez que le processus se complète et vous devriez voir la notification `Success` verte.
- Débranchez l'USB de la radiocommande et c'est parti !

## Comment vérifier que vous avez mis à jour le firmware du TX Backpack ? {#how-to-check-you-have-updated-the-tx-backpack-firmware}

Assurez-vous de définir les jumpers ou DIP switches sur vos modules (si requis, p. ex. les Happymodel TX Modules) à la position `Normal Operation` (reportez-vous au haut de cette page). Ceci permet à la puce ESP32 principale de parler à la puce Backpack. Le Backpack **NE** fonctionnera pas correctement si les DIP switches ou jumper pins ne sont pas dans la position `Normal Operation`.

!!! info "Attention"
    Changez la position des DIP switches ou jumper pins à `Normal Operation` si requis pour votre module (p. ex. Happymodel TX modules).

Navigatez vers le dossier `WiFi Connectivity` du script Lua ExpressLRS et sélectionnez `Enable Backpack WiFi`. Scannez pour les points d'accès, et **ExpressLRS TX Backpack** devrait apparaître. Connectez-vous à lui et pointez votre navigateur à http://10.0.0.1/.

Si vous avez défini votre Home Network SSID et Password, pointez votre navigateur à http://elrs_txbp.local/.

Le banner principal vous montrera quel genre d'appareil c'est et la version de firmware qui est flashée dedans.

## Configurer votre VRX Backpack {#setup-your-vrx-backpack}

Procédez à la section [Configuration du VRX Backpack](backpack-vrx-setup.md) pour configurer votre VRX Backpack, si désiré.

## Opération {#operation}

La section [Utilisation du Backpack](esp-backpack.md#backpack-usage) fournit plus de détails sur l'opération du Backpack ExpressLRS, incluant le Binding, les codes de statut LED, et plus.
