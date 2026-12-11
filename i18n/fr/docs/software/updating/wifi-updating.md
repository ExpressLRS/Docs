---
template: main.html
description: Mise à jour des appareils ExpressLRS via WiFi en utilisant hotspot, réseau domicile, ou méthodes de mise à jour automatique.
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Méthodes de flashage {#flashing-methods}

**Avec la sortie de v2.0.0, il y aura un total de 3 méthodes différentes pour flasher vos appareils via WiFi**

### Méthode 1 : Hotspot {#method-1-hotspot}

**Build**ez votre fichier de firmware, soit via l'ExpressLRS Configurator ou PlatformIO. L'ExpressLRS Configurator ouvrira un dossier pour vous où le fichier de firmware correct a été créé et devrait être nommé comme `<target name>-<version>.bin` (p. ex. pour le Happymodel ES24TX, le fichier sera `HappyModel_ES24TX_2400_TX-2.0.0.bin`). Pendant ce temps, PlatformIO devrait créer le fichier dans le dossier `\src\.pio\build\<target name>\` folder.

Mettez votre appareil en mode WiFi Updating. Pour les modules TX, ceci est accompli en utilisant le script Lua ExpressLRS. Sélectionnez `WiFi Connectivity` suivi de `Enable WiFi` depuis le script et ça devrait entrer en mode WiFi. Pour les récepteurs, allumez le récepteur et attendez que le temps `AUTO_WIFI_ON_INTERVAL` soit écoulé ou maintenez le boot button pour 5 secondes (continuez à maintenir au-delà du 'binding mode' à 1.5 secondes). Une fois que le récepteur est entré en mode WiFi, la LED sur le récepteur clignotera rapidement (LED mono-couleur) ou pulsera vert/jaune (LED RGB). Notez que sur certains récepteurs, le boot button est absent ou un but différent après que le récepteur a démarré. Voir le manuel utilisateur du récepteur.

Connectez-vous au hotspot que l'appareil a créé. Pour les modules TX, ce hotspot devrait apparaître comme **ExpressLRS TX** tandis que pour les récepteurs, le hotspot aura un nom tel que **ExpressLRS RX**. Ils ont le même mot de passe : `expresslrs`. 

??? Warning "Mise à jour sur les téléphones (cliquez/tapez pour développer)"
    Si votre ordinateur n'a pas de Wi-Fi, vous pouvez également utiliser un smartphone doté du Wi-Fi. La plupart des téléphones afficheront une notification après une connexion réussie. En effet, le téléphone ne reconnaît pas de connexion Internet. Il est recommandé de confirmer cette notification, car le téléphone pourrait sinon se déconnecter à nouveau.

    Sur iOS, la page WiFi Update pourrait s'ouvrir immédiatement. Vous pouvez la fermer via le bouton "Cancel" en haut à droite et choisir "Use without internet"

    <figure markdown>
    ![Confirmation iOS](../../assets/images/WifiHotspotIosAcknowledge.jpg)
    </figure>

    Sur Android, vous pourriez voir une notification. Cliquez la notification pour ouvrir la page WiFi Update puis appuyez sur les trois points en haut à droite et choisissez "Use this network as is".
    
    <figure markdown>
    ![Confirmation Android](../../assets/images/WifiHotspotAndroidAcknowledge.jpg)
    </figure>

    Maintenant continuez avec le guide ci-dessous.

!!! Note
    Les récepteurs, à cause de leurs tailles respectives, n'ont pas d'antennes WiFi robustes et il faudra les rapprocher de l'appareil depuis lequel vous vous connectez. La fenêtre qui s'ouvre peut facilement être fermée.

<figure markdown>
![Hotspot RX ExpressLRS](../../assets/images/WifiHotspot.png)
</figure>

<figure markdown>
![Hotspot TX ExpressLRS](../../assets/images/WifiHotspotTX.png)
</figure>

Naviguez votre navigateur à `http://10.0.0.1/` et la page WiFi Update devrait apparaître.

En utilisant le bouton `Choose File`, naviguez au dossier où le fichier Firmware est. Vous pouvez aussi drag-and-drop le fichier depuis la fenêtre du dossier dans le champ Choose File.

<figure markdown>
![Mise à jour firmware Web](../../assets/images/web-firmwareupdate.png)
</figure>

Cliquez le bouton `Update` adjacent au champ Upload, et le processus de Update devrait commencer. Une barre de progression sera montrée pour montrer le statut du Update.

<figure markdown>
![Progression de la mise à jour Web](../../assets/images/web-firmwareupdateProgress.png)
</figure>

Une fois que le processus de Update complète, une Popup devrait montrer le résultat du Update. Normalement, ça montrera le message de Succès. Autrement, quelques infos seront montrées pour la raison ça a échoué, comme un fichier de firmware incorrect, un vieux firmware ou un format de fichier de firmware incorrect.

<figure markdown>
![Mise à jour Web réussie](../../assets/images/web-firmwareupdateSuccess.png)
</figure>

**NE PAS** débrancher/éteindre l'appareil encore. Pour les modules TX, attendez que le script Lua revienne à son écran principal, indiquant que le module TX a redémarré. Pour les récepteurs, attendez jusqu'à ce que la LED ait recommencé à clignoter, ou vous pouvez même attendre que ça réactive le mode WiFi pour bonne mesure.

De plus, en utilisant cette même page Wifi Update, vous pouvez aussi configurer le récepteur pour se connecter à votre réseau Wifi local, en préparation pour les autres méthodes (meilleures).

<figure markdown>
![Connexion à la mise à jour Web](../../assets/images/web-joinnetwork.png)
</figure>

### Méthode 2 : Réseau domicile {#method-2-home-network}

Cette méthode ne fonctionnera que si l'appareil a été configuré pour se connecter au réseau Wifi local, soit via la section Join Network dans le Hotspot, soit il est flashé avec un firmware avec les options Home WiFi Network SSID et Password définis.

**Build**ez votre fichier de firmware, soit via l'ExpressLRS Configurator ou PlatformIO. L'ExpressLRS Configurator ouvrira un dossier pour vous où le fichier de firmware correct a été créé et devrait être nommé comme `<target name>-<version>.bin` (p. ex. pour le Happymodel ES24TX, le fichier sera `HappyModel_ES24TX_2400_TX-2.0.0.bin`). Pendant ce temps, PlatformIO devrait créer le fichier dans le dossier `\src\.pio\build\<target name>\`.

Mettez votre appareil en mode WiFi Updating. Pour les modules TX, ceci est accompli en utilisant le script Lua ExpressLRS. Simplement sélectionnez `WiFi Update` depuis le script et ça devrait se connecter à votre réseau WiFi. Pour les récepteurs, allumez le récepteur et attendez que le temps `AUTO_WIFI_ON_INTERVAL` soit écoulé et que la LED sur le récepteur clignote rapidement.

En utilisant votre navigateur, naviguez à la page Wifi Update. Pour les modules TX, ceci devrait être `http://elrs_tx.local` tandis que pour les récepteurs, l'URL devrait être `http://elrs_rx.local`.

En utilisant le bouton `Choose File`, naviguez au dossier où le fichier Firmware est. Vous pouvez aussi drag-and-drop le fichier depuis la fenêtre du dossier dans le champ Choose File.

<figure markdown>
![Mise à jour firmware Web](../../assets/images/web-firmwareupdate.png)
</figure>

Cliquez le bouton `Update` adjacent au champ Upload, et le processus de Update devrait commencer. Une barre de progression sera montrée pour montrer le statut du Update.

<figure markdown>
![Progression de la mise à jour Web](../../assets/images/web-firmwareupdateProgress.png)
</figure>

Une fois que le processus de Update complète, une Popup devrait montrer le résultat du Update. Normalement, ça montrera le message de Succès. Autrement, quelques infos seront montrées pour la raison ça a échoué, comme un fichier de firmware incorrect, un vieux firmware ou un format de fichier de firmware incorrect.

<figure markdown>
![Mise à jour Web réussie](../../assets/images/web-firmwareupdateSuccess.png)
</figure>

**NE PAS** débrancher/éteindre l'appareil encore. Pour les modules TX, attendez que le script Lua revienne à son écran principal, indiquant que le module TX a redémarré. Pour les récepteurs, attendez jusqu'à ce que la LED ait recommencé à clignoter, ou vous pouvez même attendre que ça réactive le mode WiFi pour bonne mesure.

### Méthode 3 : "Build and Flash" {#method-3-build-and-flash}

Cette méthode ne fonctionnera que si l'appareil a été configuré pour se connecter au réseau Wifi local, soit via la section Join Network dans le Hotspot, soit il est flashé avec un firmware avec les options Home WiFi Network SSID et Password définis.

Mettez votre appareil en mode WiFi Updating. Pour les modules TX, ceci est accompli en utilisant le script Lua ExpressLRS. Simplement sélectionnez `WiFi Update` depuis le script et ça devrait démarrer le Hotspot de Update. Pour les récepteurs, allumez le récepteur et attendez que le temps `AUTO_WIFI_ON_INTERVAL` soit écoulé et que la LED sur le récepteur clignote rapidement. 

Définissez vos User Defines ou Firmware Options. Assurez-vous d'avoir sélectionné le Target correct.

Avec PlatformIO, sélectionnez **Upload** avec le Wifi Target. Avec l'ExpressLRS Configurator, cliquez **Build and Flash**. Attendez que le Compile se termine et vous devriez voir une section du log comme l'image ci-dessous :

<figure markdown>
![Journal de mise à jour WiFi](../../assets/images/WifiUpdateLog.png)
</figure>

**NE PAS** débrancher/éteindre l'appareil encore. Pour les modules TX, attendez que le script Lua revienne à son écran principal, indiquant que le module TX a redémarré. Pour les récepteurs, attendez jusqu'à ce que la LED ait recommencé à clignoter, ou vous pouvez même attendre que ça réactive le mode WiFi pour bonne mesure.
