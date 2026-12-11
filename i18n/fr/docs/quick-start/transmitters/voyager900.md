---
template: main.html
description: Guide de flashage du module TX NamimnoRC Voyager 900MHz basé STM32.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

## Flashage/mise à jour du firmware du module TX {#flashingupdating-the-tx-module-firmware}

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    1. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

        <br clear="right" />
    2. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `NamimnoRC 900 MHz`

        - Device: 
            - `NamimnoRC Voyager 900MHz TX`

    3. Définissez la méthode de flashage sur `Stock_BL`

        <figure markdown>
        ![via BL](../../assets/images/Method_TX_StockBL.png)
        </figure>

    4. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).

    5. Cliquez sur le bouton ++"Build"++.

        <figure markdown>
        ![Build]
        </figure>
        
    6. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    7. Un dossier Temp va s'ouvrir avec le fichier **firmware.elrs**. Copiez-collez le fichier firmware.elrs dans la carte SD de votre radio (de préférence dans le dossier `/FIRMWARE` pour un accès facile).

    8. Sur votre radio, ouvrez le menu Système.

        - Sur les radios plus récentes, vous pouvez appuyer sur la touche ++"SYS"++ pour ouvrir le menu Système
        - Sur les radios plus anciennes, ou les radios qui n'ont qu'une touche menu, appuyez longuement sur la touche ++context-menu++ pour ouvrir le menu Système

    9. En utilisant la/les touche(s) ++"Page"++, naviguez jusqu'à la page SD-HC Card, faites défiler vers le bas et ouvrez le dossier `FIRMWARE` où vous pouvez trouver le fichier **firmware.elrs**.

    10. Surlignez le fichier et maintenez enfoncé le bouton ++"Enter"++ et sélectionnez "Flash External ELRS". Attendez que le firmware soit écrit.

        ??? tip "Pas de synchronisation (cliquez/tapez pour développer)"
            - Assurez-vous d'avoir mis à jour le firmware OpenTX/EdgeTX de votre radio vers une version plus récente
            - Assurez-vous que le modèle actuel sélectionné sur la radio est configuré pour l'utilisation d'ExpressLRS. Consultez le guide [Préparation de la radiocommande].

    11. Avec le [script Lua ExpressLRS][ExpressLRS Lua Script] dans la page Outils, vérifiez si la version du firmware a été mise à jour.

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! attention 
        N'utilisez cette méthode que si le firmware a été corrompu.

    1. Démontez votre module TX pour accéder à la carte principale.

        <figure markdown>
            ![NamimnoRC Voyager Backside](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnoback.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

        <figure markdown>
            ![NamimnoRC Voyager cable](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/cable.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

    2. Connectez votre dongle STLink V2 aux pads montrés dans l'image ci-dessous.

        <figure markdown>
        ![NamimnoRC Pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnopinout.png){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

    3. Connectez votre dongle STLink V2 au port USB de votre ordinateur. Assurez-vous qu'il est correctement détecté.

    4. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

        <br clear="right" />
    5. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `NamimnoRC 900 MHz`

        - Device: 
            - `NamimnoRC Voyager 900MHz TX`

    6. Définissez la méthode de flashage sur `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_TX_STLink.png)
        </figure>

    7. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).

    8. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    9. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    10. Déconnectez le dongle STLink V2 du PCB du module TX et remontez le module.
    11. Réattachez votre module TX dans votre radio et, en utilisant le [script Lua ExpressLRS][ExpressLRS Lua Script], vérifiez si la version du firmware a été mise à jour.

[Lua Script]: ../../assets/images/lua1.jpg
[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp TX]: ../../assets/images/build-temp-tx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[TX update tab]: ../../assets/images/web-update-tx.png
[Success WiFi]: ../../assets/images/txmoduleWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
