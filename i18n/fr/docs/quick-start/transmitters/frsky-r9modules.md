---
template: main.html
description: Guide de flashage pour les modules TX 900MHz basés STM32 FrSky R9M et R9M Lite Pro.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

!!! warning
    Le R9M Lite Pro **ne peut pas** être flashé via OpenTX ou EdgeTX (méthode Stock_BL), et requiert donc un STLink v2 pour flasher. Consultez le guide [ci-dessous](#via-stlink)

## Flashage/mise à jour du firmware du module TX {#flashingupdating-tx-module-firmware}

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    !!! info
        Cette méthode requiert OpenTX 2.3.12 ou plus récent; ou EdgeTX 2.4.0 ou plus récent.

    1. Téléchargez et enregistrez [`r9m_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9m_elrs_bl.frk?raw=true)(14kb) sur la carte SD de votre radio, dans le dossier `/FIRMWARE`.

    2. Flashez `r9m_elrs_bl.frk` dans votre module TX :

        - Accédez au menu Système sur votre radio.  
            - Sur les radios plus récentes, vous pouvez appuyer sur la touche ++"SYS"++ pour ouvrir le menu Système
            - Sur les radios plus anciennes, ou les radios qui n'ont qu'une touche menu, appuyez longuement sur la touche ++context-menu++ pour ouvrir le menu Système
        - En utilisant la/les touche(s) ++"Page"++, naviguez jusqu'à la page SD-HC Card.
        - Faites défiler vers le bas et ouvrez le dossier `FIRMWARE` où vous pouvez trouver le fichier **r9m_elrs_bl.frk**.
        - Flashez le fichier frk en maintenant la touche ++"Enter"++ et en sélectionnant "Flash external module"

        !!! info "Pour info"
            Vous n'avez besoin de flasher le Bootloader QU'UNE FOIS. Une fois qu'il est flashé dans le module, vous **ne devez pas** le reflasher à chaque mise à jour.

        Guide vidéo :
        <figure markdown>
        <iframe width="560" height="315" src="https://www.youtube.com/embed/DG3f-lnNlms" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
        </figure>

    3. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

        <br clear="right" />
    4. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `FrSky 900 MHz`

        - Device:
            - `FrSky R9M 900MHz TX`
            - `FrSky R9M Lite 900MHz TX`

    5. Définissez la méthode de flashage sur `Stock_BL`

        <figure markdown>
        ![via BL](../../assets/images/Method_TX_StockBL.png)
        </figure>

    6. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).

    7. Cliquez sur le bouton ++"Build"++.

        <figure markdown>
        ![Build]
        </figure>
        
    8. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    9. Un dossier Temp va s'ouvrir avec le fichier **firmware.elrs**. Copiez-collez le fichier firmware.elrs dans la carte SD de votre radio (de préférence dans le dossier `/FIRMWARE` pour un accès facile).

    10. Sur votre radio, ouvrez le menu Système.  

        - Sur les radios plus récentes, vous pouvez appuyer sur la touche ++"SYS"++ pour ouvrir le menu Système
        - Sur les radios plus anciennes, ou les radios qui n'ont qu'une touche menu, appuyez longuement sur la touche ++context-menu++ pour ouvrir le menu Système

    11. En utilisant la/les touche(s) ++"Page"++, naviguez jusqu'à la page SD-HC Card, faites défiler vers le bas et ouvrez le dossier `FIRMWARE` où vous pouvez trouver le fichier **firmware.elrs**.

    12. Surlignez le fichier et maintenez enfoncé le bouton ++"Enter"++ et sélectionnez "Flash External ELRS". Attendez que le firmware soit écrit.

        ??? tip "Pas de synchronisation (cliquez/tapez pour développer)"
            - Assurez-vous d'avoir mis à jour le firmware OpenTX/EdgeTX de votre radio vers une version plus récente
            - Assurez-vous que le modèle actuel sélectionné sur la radio est configuré pour l'utilisation d'ExpressLRS. Consultez le guide [Préparation de la radiocommande][Radio Preparation].

    13. Avec le [script Lua ExpressLRS][ExpressLRS Lua Script] dans la page Outils du menu Système, vérifiez si la version du firmware a été mise à jour.

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! warning AVERTISSEMENT
        Cette méthode est **irréversible**. Vous ne pourrez pas revenir au firmware FrSky avec cette méthode. Vous êtes avertis !

    1. Démontez soigneusement votre module TX pour accéder à la carte principale.

    2. Connectez votre dongle STLink V2 aux pads montrés dans les images ci-dessous :

        <figure markdown>
        ![R9M-stlink](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/FrSky%20R9M%20(2018%20model)%20st%20link%20connection.png)
        <figcaption>Connexion STLink du R9M</figcaption>
        </figure>

        <figure markdown>
        ![R9M Lite](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS/de61d9f59d5b606ccd5b92ceb5f666d33646c938/img/stlink_connection_r9m_lite.JPG)
        <figcaption>Connexion STLink du R9M Lite</figcaption>
        </figure>

        <figure markdown>
        ![R9M Lite Pro](../../assets/images/R9LitePro-STLINK.jpg)
        <figcaption>Connexion STLink du R9M Lite Pro</figcaption>
        </figure>

    3. Connectez votre dongle STLink V2 au port USB de votre ordinateur. Assurez-vous qu'il est correctement détecté.

    4. Avant de flasher, désactivez `'Readout Protection'`. Pour ce faire, téléchargez le [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) et suivez cette vidéo [tutoriel rapide](https://youtu.be/SEYQ1HpRmk0). Après cela, vous pouvez maintenant déconnecter (Target -> Disconnect) et fermer le ST-Link Utility.

    5. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

        <br clear="right" />
    6. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `FrSky 900 MHz`

        - Device:
            - `FrSky R9M 900MHz TX`
            - `FrSky R9M Lite 900MHz TX`
            - `FrSky R9M Lite Pro 900MHz TX`

    7. Définissez la méthode de flashage sur `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_TX_STLink.png)
        </figure>

    8. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).

    9. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    11. Déconnectez le dongle STLink V2 du PCB du module TX et remontez le module.
    12. Réattachez votre module TX dans votre radio et, en utilisant le [script Lua ExpressLRS][ExpressLRS Lua Script], vérifiez si la version du firmware a été mise à jour.

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Radio Preparation]: tx-prep.md
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
