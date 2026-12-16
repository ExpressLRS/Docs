---
template: main.html
description: Comment connecter, configurer, flasher, et mettre à jour votre VRX Backpack de lunettes ExpressLRS.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Méthodes de flashage pour l'appareil Backpack : {#flashing-methods-for-backpack-device}

Avant de câbler votre VRX Backpack dans votre module VRX, vous DEVEZ d'abord flasher le firmware du VRX Backpack, soit via WiFi ou UART/FTDI.

Les bons candidats VRX Backpack sont les récepteurs EP1 ou EP2 de Happymodel car ceux-ci ont des Boot pads au lieu de Boot buttons. Le Boot pad sera détourné pour le signal SPI Clock du module VRX.

Le firmware VRX que vous flasherez dans votre appareil Backpack dépendra du module VRX que vous souhaitez y connecter. Si vous ne flash pas le firmware correct, il ne fonctionnera pas correctement.

### Flashage via WiFi (récepteurs ExpressLRS basés ESP) {#flashing-via-wifi-esp-based-expresslrs-receivers}

Allumez votre appareil VRX Backpack sélectionné (connectez les pads 5v et GND à n'importe quelle source d'alimentation 5v). Laissez-le entrer en mode WiFi Update (LED clignotant rapidement) et chargez la page WiFi Update. Dans la barre d'adresse de votre navigateur, ajoutez `?force=true` pour assurer qu'il acceptera le firmware VRX Backpack. L'URL résultante devrait lire `http://10.0.0.1/?force=true` (si vous vous êtes connecté via Access Point) ou `http://elrs_rx.local/?force=true` (si votre appareil s'est connecté à votre réseau WiFi local).

!!! note "Note"
    Le `?force=true` n'est pas nécessaire pour les récepteurs basés ESP avec le firmware d'usine. Il est seulement requis si vous avez flashé le firmware du récepteur Backpack sur celui-ci précédemment.

Allez à la section Assets de la [Backpack Release](https://github.com/ExpressLRS/Backpack/releases) sur GitHub, `Download` le binaire adapté à votre module VRX. Uploadez ce binaire dans l'appareil VRX en utilisant la page Web Update. Attendez (~30s) jusqu'à ce que la LED sur l'appareil VRX se soit rallumée à nouveau.

Alternativement, vous pouvez utiliser l'ExpressLRS Configurator pour créer vos binaires pour vous. **Build** votre binaire, avec la `binding phrase` définie (Optionnel) ainsi que le Home Network SSID et Password (Optionnel ; disponible à partir de 0.2.0). Uploadez le binaire résultant sur la page WiFi Update comme décrit ci-dessus.

### Flashage via UART/FTDI {#flashing-via-uartftdi}

!!! note "Note"
    Cette méthode est meilleure à utiliser pour les VRX Backpacks DIY ESP01F, car ces appareils ne disposent d'aucun firmware d'usine. 

Connectez votre pin RX FTDI dans le pad TX de votre appareil VRX, et le pin TX FTDI dans le pad RX de l'appareil VRX ; puis les pads 5V et GND. Le Boot pad doit être ponté avec le pad Ground. Connectez votre FTDI, avec l'appareil VRX connecté, dans un port USB libre (la LED de l'appareil VRX devrait s'allumer FIXE). En utilisant l'ExpressLRS Configurator, sélectionnez votre module VRX, sélectionnez la méthode `via UART` et définissez votre `binding phrase` (Optionnel) et le Home Network SSID et Password (Optionnel ; Disponible à partir de 0.2.0). Cliquez **Build and Flash** et la compilation et le flashage devraient commencer. Si fait correctement, la barre Success devrait apparaître et votre VRX Backpack devrait maintenant être prêt pour être câblé dans votre module VRX sélectionné.

### Flashage TBS Fusion pour la première fois {#flashing-tbs-fusion-for-the-first-time}

Vous aurez besoin d'un dongle FTDI (USB to UART Bridge) pour flasher le firmware VRX Backpack dans votre module TBS Fusion pour la première fois. Vous devrez aussi suivre le [Guide Unbricking du module WiFi](https://team-blacksheep.freshdesk.com/support/solutions/articles/4000153255-tbs-cloud-unbrick-the-wifi-module?fbclid=IwAR0LlQEbzJ0kd7iG-W6yli3Ng90PlYGFLlkun7lFB5pcNIfGGNFvYFUuY5Q) TBS Fusion mais au lieu d'uploader le fichier WiFi Firmware de TBS, vous uploaderez le firmware VRX Backpack que l'ExpressLRS Configurator a compilé depuis **Build**.

Toute mise à jour de firmware subséquente peut être faite via WiFi.

## À partir de 0.2.0, vous pouvez aussi mettre à jour via votre Home WiFi {#starting-with-020-you-can-also-update-via-your-home-wifi}

Avec votre Home Network SSID et Password définis, quand vous activez le mode WiFi via le script Lua (`WiFi Connectivity` -> `Enabled VRX WiFi`), le Backpack essaiera de se connecter à votre réseau Home WiFi. Une fois connecté, vous pouvez accéder à la page Web Update via http://elrs_vrx.local/ et uploader votre firmware là.

L'ExpressLRS Configurator détectera aussi l'appareil après qu'il a été connecté. Il sera listé dans la section "Device List", et vous pouvez appuyer sur `SELECT`, de sorte que le target correct est automatiquement sélectionné pour **Build**.

Alternativement, vous pouvez aussi **Build and Flash** via le Configurator à travers WiFi sans avoir à accéder à la page Web Update (tout comme n'importe quel récepteur ExpressLRS basé ESP).

## Configuration du module VRX avant de tout câbler {#vrx-module-setup-before-wiring-it-all-up}

**IMPORTANT :** Vous aurez besoin de définir votre module VRX à la bande et au canal les plus hauts où il peut aller, généralement Race 8 (5917MHz) avant de câbler n'importe quel VRX Backpack. Ceci est pour assurer que le VRX Backpack sait "où il est" dans les canaux sélectionnables.

## Connexion du VRX Backpack à votre module VRX {#connecting-the-vrx-backpack-to-your-vrx-module}

Les modules VRX actuellement supportés incluent :

* ImmersionRC Rapidfire  
* SkyZone SteadyView
* Generic RX5808 Module
* FENIX Module
* Shark Byte RX5.1 HDZero Module

Les VRX Backpacks communiquent avec ces modules via SPI, et requièrent 3 lignes de signal : `CLK`, `DATA`, `CS`. Additionnellement, dépendamment de votre VRX Backpack, ils auront besoin soit de `5v` (récepteur ExpressLRS basé ESP) ou de `3.3v` (module ESP01F) et bien sûr de la ligne `GND`.

<figure markdown>
![backpack EP](../../assets/images/backpackEP.png)
</figure>

<figure markdown>
![Câblé](https://github.com/ExpressLRS/Backpack/raw/master/img/ep1-install-rapidfire/EP1-wired-boot0.JPG)
</figure>

Pour le module ESP01F, vous aurez à vous procurer un régulateur de tension tel qu'un `AMS1117` (régulateur de tension Low Drop-out 1A) qui abaissera la tension 5V depuis le module VRX vers le `3.3v` requis.

<figure markdown>
![Câblage ESP01f](https://github.com/ExpressLRS/Backpack/raw/master/img/esp-wiring-diagram.jpg)
</figure>

<figure markdown>
![Tout est câblé](https://github.com/ExpressLRS/Backpack/raw/master/img/heat-shrink.jpg)
</figure>

### Connexion Backpack Rapidfire {#rapidfire-backpack-connection}

Suivez le guide de câblage ci-dessous pour le module Rapidfire. Assurez-vous que le module VRX est défini à R8 (5917) pour que ceci fonctionne correctement.

<figure markdown>
![Rapidfire Connection](https://github.com/ExpressLRS/Backpack/raw/master/img/rf-wiring0diagram.jpg)
</figure>

<figure markdown>
![Rapidfire Backpack](https://github.com/ExpressLRS/Backpack/raw/master/img/esp-on-rf.jpg)
</figure>

Le VRX Backpack s'insère parfaitement dans la baie de module. Aucun modding plus avancé n'est requis.

<figure markdown>
![Rapidfire in Bay](https://github.com/ExpressLRS/Backpack/raw/master/img/installed.jpg)
</figure>

<figure markdown>
![Rapidfire Covered](https://github.com/ExpressLRS/Backpack/raw/master/img/front-cover.jpg)
</figure>

### Connexion Backpack SteadyView {#steadyview-backpack-connection}

Vous aurez besoin de dessouder 3 pins du module, ou de les couper. 

Suivez le câblage montré dans l'image ci-dessous :

<figure markdown>
![Câblage Steadyview](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Wiring.jpg)
</figure>

* Le fil bleu est le pin CLK (Pin 1 ; connecté au Boot pad, si vous utilisez un récepteur ExpressLRS).
* Le fil vert est le pin DATA (Pin 2 ; connecté au pad RX, si vous utilisez un récepteur ExpressLRS).
* Le fil jaune est le pin CS (Pin 3 ; connecté au pad TX, si vous utilisez un récepteur ExpressLRS).

Les fils d'alimentation sont connectés comme suit :

* Le fil noir est GND et connecté au Pin 7 du module VRX.
* Le fil rouge est l'alimentation 5V et est connecté au dernier pin du module (Pin 9).

<figure markdown>
![Rangement final](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Assembled.jpg)
</figure>

<figure markdown>
![Recouvert](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Lid-On.jpg)
</figure>

### Connexion du module Shark Byte RX5.1 HDZero {#shark-byte-rx51-hdzero-module-connection}

Le VRX a un UART facilement accessible sur la carte principale, qui est accédé en retirant les 4 vis qui sécurisent la plaque arrière.
Utilisez le montage de lunettes pour tirer la plaque arrière du boîtier.

Soudez votre backpack VRX comme illustré ci-dessous :

<figure markdown>
![Diagramme de câblage RX5.1 - GND-GND, TX-RX, RX-TX, 5V depuis le bord intérieur du régulateur de tension « N »](../../assets/images/RX5.1-Backpack-wiring.jpg)
</figure>

Il est improbable que vous puissiez fermer la plaque arrière avec le module backpack entre la plaque et la carte principale. Il y a deux solutions :

* Acheminez les fils hors des aérations de refroidissement et montez-les extérieurement
* Montez le backpack dans le patch avant, acheminant les fils à travers le montage de lunettes comme illustré ci-dessous :

<figure markdown>
![Module Backpack RX5.1 situé derrière les patches avant](../../assets/images/RX5.1-Backpack-patch-mounting.jpg)
</figure>

### Connexion RX5808 générique {#generic-rx5808-connection}

Assurez-vous que votre RX5808 tourne en mode SPI. Puis câblez-le comme illustré ci-dessous :
<figure markdown>
![Generic RX5808 wiring](../../assets/images/GenericRX5808.jpg)
</figure>

## Comment vérifier que vous avez mis à jour le firmware du VRX Backpack ? {#how-to-check-you-have-updated-the-vrx-backpack-firmware}

Navigatez vers le dossier `WiFi Connectivity` du script Lua ExpressLRS v3 et sélectionnez `Enable VRX WiFi`.
La LED commencera à clignoter rapidement.
Scannez pour les points d'accès et **ExpressLRS VRX Backpack** devrait apparaître. Connectez-vous à lui et pointez votre navigateur à http://10.0.0.1/.

Si vous avez défini votre Home Network SSID et Password, pointez votre navigateur à http://elrs_vrx.local/.

Le banner principal vous montrera quel genre d'appareil c'est et la version de firmware qui est flashée dedans.

## Configurer votre TX Backpack {#setup-your-tx-backpack}

Procédez à la section [Configuration du TX Backpack](backpack-tx-setup.md) pour configurer votre TX Backpack.

## Opération {#operation}

La section [Utilisation du Backpack](esp-backpack.md#backpack-usage) fournit plus de détails sur l'opération du Backpack ExpressLRS, incluant le Binding, les codes de statut LED, et plus.
