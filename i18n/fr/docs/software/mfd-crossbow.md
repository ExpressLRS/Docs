---
template: main.html
description: Intégration Backpack ExpressLRS avec le MFD Crossbow AAT.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Introduction {#introduction}
ExpressLRS fournit une intégration avec les trackers d'antenne MFD [Crossbow](https://myflydream.com/trackers-c-1/crossbow-tracker-p-1) et [mini Crossbow](https://myflydream.com/trackers-c-1/mini-crossbow-p-4), qui transmet sans fil la télémétrie depuis un module TX ELRS au Crossbow afin de suivre l'aéronef.

![Crossbow Integration](../assets/images/crossbow-bokeh.jpg)

### Comment est-ce que ça fonctionne ? {#how-does-it-work}
Afin de transmettre les données de télémétrie (que le TX reçoit depuis l'aéronef) vers le MFD Crossbow, nous avons tiré parti de la fonctionnalité "Backpack" qui est intégrée à de nombreux modules d'émission ELRS. Le Backpack permet à un module TX ELRS de communiquer avec des appareils à proximité en utilisant [ESP-NOW](https://www.espressif.com/en/solutions/low-power-solutions/esp-now), qui est un protocole pair à pair basé WiFi.

En flashant le firmware `MFD Crossbow Antenna Tracker Backpack` à un récepteur, il écoutera maintenant les paquets de télémétrie ESP-NOW, et les transmettra comme du MAVLink (via UART) au Crossbow.

Quand le firmware ELRS principal reçoit la télémétrie depuis l'aéronef, il l'envoie au dispositif TX-Backpack embarqué, qui la diffuse ensuite via ESP-NOW à n'importe quels récepteurs Backpack qui sont flashés avec votre bind phrase. Le récepteur sur le Crossbow reçoit ces paquets, et est capable de suivre l'aéronef.

### De quoi ai-je besoin ? {#what-do-i-need}
- Un module d'émission ELRS avec TX-Backpack interne.
- Un récepteur compatible Backpack - ceci peut être un récepteur ExpressLRS basé ESP, ou pour une meilleure performance WiFi, vous pouvez aussi utiliser un ESP32 dev board, etc.
- Un tracker MFD Crossbow (mini ou pleine taille)
- Le script LUA ELRS installé sur votre radiocommande
- Un aéronef équipé GPS avec un récepteur ELRS

### Que vais-je devoir faire pour configurer ceci ? {#what-will-i-need-to-do-to-set-this-up}

Pour parcourir ce guide, vous aurez besoin de :

- Mettre à jour le firmware sur votre TX et TX-Backpack (dépendamment de votre version actuelle)
- Flasher un récepteur ELRS, ou un dev board basé ESP comme récepteur Backpack
- Câbler le récepteur au Crossbow
- Configurer le Crossbow pour le protocole MAVLink
- Configurer ELRS via LUA pour le forwarding de télémétrie sur le Backpack

## Étape 1 : Flasher le firmware {#step-1-flash-firmware}

### Firmware de l'émetteur {#transmitter-firmware}
Assurez-vous que votre module d'émission, et le Backpack intégré sont à jour avec les dernières versions de release :

- Pour le firmware ELRS principal, suivez le [Guide de mise à jour du firmware](https://www.expresslrs.org/quick-start/getting-started/) pour des instructions détaillées.
- Pour le TX-Backpack, suivez le [Guide de firmware du TX Backpack](https://www.expresslrs.org/hardware/backpack/backpack-tx-setup/) pour des instructions détaillées.

Les versions minimales pour utiliser cette fonctionnalité sont :

- Firmware TX principal : `3.5.0`
- Firmware TX Backpack : `1.5.0`

### Sélectionner un récepteur Backpack {#select-a-backpack-receiver}
Sélectionnez un récepteur Backpack à utiliser sur le Crossbow.
La plupart des récepteurs ExpressLRS fonctionneront pour ceci (les récepteurs STM32 ne peuvent pas être utilisés car ils n'ont pas de WiFi).

Quand vous sélectionnez un récepteur pour cette intégration, la qualité de l'**antenne WiFi** (à ne pas confondre avec l'antenne ELRS) sur le récepteur est importante si vous voulez une portée décente (plus de 5 mètres). Certains récepteurs ELRS ont une antenne puce pour le WiFi embarqué, ce qui aide.

Le meilleur récepteur pour la portée WiFi est un ESP32 dev board :

<figure markdown>
![ESP32DevBoard](../assets/images/esp32-dev-board.png)
<figcaption>ESP32 Dev Board</figcaption>
</figure>

Ces-ci peuvent être trouvés sur Amazon à pas cher, et ont une bien meilleure portée WiFi qu'un récepteur ELRS standard.

Une fois que vous avez choisi un récepteur à utiliser, vous devez déterminer le type de MCU qu'il utilise :

- ESP8285 / ESP8266
- ESP32
- ESP32C3
- ESP32S3

Si vous utilisez un récepteur ELRS, vous pouvez chercher ceci (pour le matériel supporté) dans le fichier [targets.json](https://github.com/ExpressLRS/targets/blob/master/targets.json). Cliquez le lien [targets.json](https://github.com/ExpressLRS/targets/blob/master/targets.json), puis cherchez votre récepteur (p. ex. `RadioMaster RP1`) et notez le `platform` qu'il utilise :

<figure markdown>
![RP1Platform](../assets/images/find-platform.png)
<figcaption>Platform pour le RadioMaster RP1</figcaption>
</figure>

Si vous utilisez un ESP32 dev board, vérifiez la liste pour voir si c'est un `ESP32`, un `ESP32C3` ou un `ESP32S3`.

### Flasher le récepteur Backpack {#flash-the-backpack-receiver}
- Ouvrez l'ExpressLRS Configurator et sélectionnez `Backpack` dans la barre de menu à gauche.
- Sélectionnez la version de Release Backpack `1.5.0` ou plus récente depuis le menu déroulant `Releases`.
- Sélectionnez `MFD Crossbow Antenna Tracker Backpack` sous `Device category`
- Sélectionnez `Generic ESPxxxx Receiver` (où "ESPxxxx" est le platform pour votre type de récepteur) dans le menu déroulant `Device`
- Entrez votre Binding Phrase et votre SSID et mot de passe Home WiFi (Optionnel).
- Choisissez votre `Flashing Method` basé sur votre matériel (choisissez parmi les options ci-dessous) :

### Flashage via USB/UART {#flashing-via-usbuart}

Utilisez cette méthode si vous avez un FTDI (convertisseur USB vers série), ou si vous utilisez un ESP32 dev board connecté au PC via un câble USB.

- Assurez-vous d'avoir les pilotes installés pour votre FTDI, et que l'appareil apparaît comme un port COM dans le Device Manager quand branché.
- Connectez le récepteur au FTDI :

<figure markdown>
![FTDIConnection](../assets/images/FTDIConn.png)
<figcaption>Câblage du FTDI au récepteur</figcaption>
</figure>

- Maintenez enfoncé le bouton BOOT sur le récepteur / dev board, ou pontifiez temporairement les pads BOOT si le récepteur utilise des pads à la place (p. ex. avec une pince à épiler) pendant que vous branchez l'USB / FTDI au PC.
- Dans le Configurator, sélectionnez l'option `UART` sous `Flashing Method`.
- Assurez-vous d'avoir complété les étapes dans la section "Flasher le récepteur Backpack" ci-dessus, puis cliquez `Flash` sur l'ExpressLRS Configurator.
- Attendez que le processus se complète et vous devriez voir la notification `Success` verte.

### Flashage via WiFi {#flashing-via-wifi}

Si vous flasher un récepteur ExpressLRS, vous pouvez choisir d'utiliser WiFi pour flasher le firmware Backpack.

- Allumez le récepteur (avec aucun émetteur actif), et attendez qu'il entre en mode WiFi (LED clignotant rapidement).
- Si vous n'utilisez PAS le Home WiFi, connectez-vous au point d'accès WiFi `ExpressLRS RX` (le mot de passe est `expresslrs`) et naviguez votre navigateur à http://10.0.0.1/?force=true **REMARQUEZ LE ?force=true EXTRA SUR L'url**
- Si vous utilisez le Home WiFi, naviguez votre navigateur à http://elrs_rx.local/?force=true **REMARQUEZ LE ?force=true EXTRA SUR L'url**
- Dans le Configurator, sélectionnez l'option `WIFI` sous `Flashing Method`.
- Assurez-vous d'avoir complété les étapes dans la section "Flasher le récepteur Backpack" ci-dessus, puis cliquez `Build` sur l'ExpressLRS Configurator.
- Prenez le `firmware.bin.gz` construit (ne le décompressez PAS) et le glisser-déposer dans la section File Upload de la page web. Si vous utilisez un appareil basé ESP32, le nom de fichier peut être `firmware.bin`. Drag-and-drop-le dans la section File Upload de la page web.
- Cliquez `Update`. Attendez un peu (~10s) pour le "Update Success! Rebooting...". L'AP devrait disparaître et se déconnecter automatiquement.

<figure markdown>
![WiFi ESP](../assets/images/backpackwifiESP.png)
<figcaption>WiFi ESP</figcaption>
</figure>

## Étape 2 : Câbler le récepteur au Crossbow {#step-2-wire-the-receiver-to-the-crossbow}
Le récepteur communique via UART avec le Crossbow, utilisant le protocole MAVLink à 115200 baud.
Nous devons câbler le pad `tx` sur le récepteur à un des pins `rx` sur le Crossbow :

<figure markdown>
![CrossbowWiringDiagram](../assets/images/rx-to-crossbow-wiring-diagram-v2.png)
<figcaption>Schéma de câblage du Crossbow</figcaption>
</figure>

Le Crossbow mini peut communiquer via MAVLink sur `RX3` ou `RX1`, dépendamment du port que vous voulez utiliser :

<figure markdown>
![CrossbowPorts](../assets/images/crossbow-mini-plug.png)
<figcaption>Ports du Crossbow</figcaption>
</figure>

Si vous utilisez le L-Port sur le mini, vous obtenez aussi une source +5V et GND pour le récepteur :

<figure markdown>
![CrossbowRXWiring](../assets/images/rx-to-crossbow-wiring.jpg)
<figcaption>Exemple de câblage RX du Crossbow</figcaption>
</figure>

## Étape 3 : Configurer le Crossbow pour MAVLink {#step-3-configure-the-crossbow-for-mavlink}
Référez-vous au manuel utilisateur respectif pour votre modèle de Crossbow afin de changer l'UART au protocole MAVLink, à un débit baud de 115200.

Par exemple, sur le Crossbow mini, en supposant que vous utilisez le L-Port :

- Appui long sur le bouton gauche pour entrer dans le menu
- Appui court sur le bouton gauche jusqu'à ce que vous arriviez à `L-Baudrate` et appui court sur le bouton droit pour entrer
- Appui court sur le bouton gauche jusqu'à ce que `115200` soit surligné, et appui court sur le bouton droit pour confirmer
- Appui court sur le bouton gauche jusqu'à ce que `Exit` soit surligné, et appui court sur le bouton droit pour sortir
- Appui court sur le bouton gauche jusqu'à ce que vous arriviez à `Protocol` et appui court sur le bouton droit pour entrer
- Appui court sur le bouton gauche jusqu'à ce que `L:<protocol>` soit surligné, et appui court sur le bouton droit jusqu'à ce qu'il affiche `L:MAVLink`
- Appui court sur le bouton gauche jusqu'à ce que `Exit` soit surligné, et appui court sur le bouton droit pour sortir. Faites la même chose encore pour sortir du menu principal.

## Étape 4 : Activer la télémétrie Backpack dans le script LUA ELRS {#step-4-enable-backpack-telemetry-in-elrs-lua-script}
1. **Accédez au script LUA :**
      - Allumez votre émetteur et naviguez vers le menu System.
      - Exécutez le script LUA ELRS.

2. **Naviguez vers la section Backpack :**
      - Faites défiler pour trouver la section "Backpack" dans le script LUA.
      - Sélectionnez l'option "Telemetry".

3. **Activez la télémétrie Backpack :**
      - Définissez l'option "Telemetry" à `ESPNOW`.
      - Sortez du script.
      - Votre module TX est maintenant configuré pour diffuser la télémétrie au récepteur Backpack.

      **NOTE :** La télémétrie Backpack est transmise sur la bande WiFi 2.4G, via ESPNOW (cela devrait avoir un impact très limité sur tout signal LoRa, car il est modulé via OFDM comme un hotspot WiFi normal). Chaque message de télémétrie que votre émetteur reçoit depuis l'aéronef sera re-transmis via ESPNOW. Vous voudrez peut-être désactiver la Backpack Telemetry pour réduire votre empreinte sur le plancher de bruit RF quand vous ne l'utilisez pas, particulièrement si vous êtes à quelque chose comme un jour de course, où il y a souvent de la contention sur le spectre RF. Désactiver la Backpack Telemetry causera à ce que l'intégration Crossbow cesse de fonctionner.
      
      Pour désactiver la Backpack Telemetry (ne faites ceci que si vous n'utilisez PAS l'intégration Crossbow) :

      - Exécutez le script LUA ELRS.
      - Faites défiler pour trouver la section `Backpack` dans le script LUA.
      - Sélectionnez l'option "Telemetry".
      - Définissez l'option "Telemetry" à `Off`.
      - Sortez du script.

## Étape 5 : Définir le ratio de télémétrie {#step-5-set-the-telemetry-ratio}
Le Crossbow requiert des mises à jour fréquentes de coordonnées GPS afin de suivre l'aéronef, et de maintenir le lien.

La recommandation est d'utiliser un ratio de télémétrie de :

- `1:2` ou `1:4` si vous utilisez un débit de paquets bas tel que 50Hz ou 100Hz
- `1:2` à `1:8` si vous utilisez un débit de paquets plus haut tel que 250Hz ou au-dessus

Pour changer le ratio de télémétrie :

- Exécutez le script LUA ELRS.
- Faites défiler pour trouver l'option `Telem Ratio`.
- Sélectionnez le ratio comme ci-dessus.
- Sortez du script.

## Confirmation du fonctionnement {#confirming-operation}
Une fois configuré, allumez votre aéronef équipé GPS et établissez le lien entre votre émetteur et récepteur ELRS.
Assurez-vous que la télémétrie GPS est en train d'être reçue sur votre radiocommande (allez au menu `Model` dans EdgeTX, et inspectez la page Telemetry pour vous assurer que vous obtenez des coordonnées GPS).

L'écran de statut du Crossbow devrait maintenant montrer `DLink:100%` et `GPS:` devrait refléter le nombre de sats acquis. Une fois que `GPS:` est plus grand que 6, appuyez sur le bouton droit pour définir home, selon le manuel utilisateur.

## Dépannage {#troubleshooting}
Si vous rencontrez des problèmes :

- **Pas de données de télémétrie / DLink:0% :** Assurez-vous que l'option "Telemetry" est définie à `ESPNOW` dans la section Backpack du script LUA et que le firmware est à jour. Vérifiez aussi que votre Telemetry Ratio est défini à une valeur qui est capable de fournir des paquets de télémétrie fréquents. Comme règle de pouce, un ratio quelque part entre 1:2 et environ 1:16 (dépendamment de votre débit de paquets) suffira. Comme étape de dépannage, essayez 1:2 pour garantir que le tracker obtient des mises à jour régulières. Pour plus d'infos, voir ["Packet Rate and Telemetry Ratio"](https://www.expresslrs.org/quick-start/transmitters/lua-howto/#packet-rate-and-telemetry-ratio) et [Télémétrie](https://www.expresslrs.org/quick-start/pre-1stflight/#telemetry)

- **Problèmes de binding :** Vérifiez que la bind phrase est correctement définie et correspond entre le Backpack sur votre émetteur et le récepteur Backpack. Ceci devrait aussi correspondre à la bind phrase que vous utilisez pour les récepteurs ELRS réguliers.

- **Interférence / Portée faible :** La fonctionnalité Backpack Telemetry utilise un lien basé WiFi point à point pour transmettre la télémétrie. Le récepteur Backpack devrait être dans les 10m de l'émetteur ELRS (idéalement 5m ou moins si vous utilisez un récepteur ELRS) pour un bon signal WiFi. Certains émetteurs et récepteurs ELRS ont de meilleures antennes WiFi Backpack que d'autres, alors votre résultat pourrait varier dépendamment de votre matériel. Si vous êtes en train d'expérimenter des chutes dans le lien entre ELRS et le tracker, essayez de rapprocher les deux, ou considérez d'utiliser un ESP32 dev board comme le récepteur.
