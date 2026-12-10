---
template: main.html
description: Comment configurer, flasher, et mettre à jour votre Backpack ExpressLRS de lunettes HDZero.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Flashage du backpack des lunettes HDZero : {#flashing-the-hdzero-goggles-backpack}

Après avoir buildé le firmware VRX, copiez les 4 fichiers suivants dans un dossier nommé `ELRS` à la racine de la carte SD :
- firmware.bin
- partitions.bin
- bootloader.bin
- boot_app0.bin

Insérez la carte SD dans les lunettes et démarrez les lunettes comme d'habitude.

La première étape est d'assurer que vous avez le backpack activé dans la page `Connections` dans les lunettes.

![Connections](../../assets/images/hdzero/connections.png)

Faites défiler jusqu'à la page `Firmware` et sélectionnez l'option `Update ESP32`.

![Firmware](../../assets/images/hdzero/firmwarepage.png)

Les 4 fichiers de firmware seront flashés au backpack ESP32, et vous devriez voir une barre de progression avec le nom du fichier actuel en train d'être flashé au début.

![Uploading](../../assets/images/hdzero/uploading.png)

Quand l'upload s'est complété, la page affichera la version (ou la branche) du firmware de backpack qui est installé à côté du bouton de mise à jour.

![Complete](../../assets/images/hdzero/uploadcomplete.png)

## Démarrage du WiFi Backpack {#starting-backpack-wifi}

Pour démarrer le point final WiFi sur le backpack, naviguez vers la page `Connections` de l'UI des lunettes et sélectionnez l'option `Start Backpack WiFi`. Si vous avez configuré votre backpack avec vos identifiants WiFi maison, il tentera de s'y connecter et reviendra à la création d'un point d'accès s'il ne peut pas se connecter, avec le nom `ExpressLRS VRX Backpack` et le mot de passe `expresslrs`. La web UI sera disponible comme `http://elrs_vrx` ou `http://elrs_vrx.local`.

## Binding à votre émetteur {#binding-to-your-transmitter}

!!! info "Attention"
    Puisque les lunettes ont un bouton de bind dans la page `Connections` dans l'UI, l'option d'entrer en mode binding en faisant un cycle d'alimentation 3x pour binader a été désactivée.

Si vous avez entré la même binding phrase que sur votre module TX et TX backpack quand vous avez buildé le firmware du backpack des lunettes, votre appareil se connectera automatiquement. Vous pouvez valider ceci en regardant l'UID à côté du bouton `Start Backpack Binding` sur la page `Connections` dans l'UI des lunettes.

Si vous n'AVEZ PAS entré votre binding phrase dans l'ExpressLRS Configurator quand vous buildiez votre firmware de backpack, vous pouvez utiliser l'option `Start Backpack Binding` dans la page `Connections` dans l'UI. Une fois que vous avez sélectionné cette option, les lunettes attendront un message de bind de votre émetteur. Pour effectuer le bind depuis l'émetteur, chargez le script Lua ExpressLRS sur votre radiocommande et sélectionnez l'option `[Bind]` là. Quand le message est envoyé et que les lunettes ont reçu le message de bind, elles devraient afficher `Success` à la place du texte du bouton. Si elles ne reçoivent pas de message de bind, elles feront un timeout après 2 minutes et afficheront un message `Timeout`.

Vous pouvez valider le binding en naviguant vers la page `Connections` et en vérifiant que le UID correct est affiché à côté du bouton `Start Backpack Binding`.
