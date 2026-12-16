---
template: main.html
description: Guide de flashage du module TX ImmersionRC Ghost 2.4GHz basé STM32 via STLink.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

## Flashage/mise à jour du firmware du module TX {#flashingupdating-tx-module-firmware}

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! warning AVERTISSEMENT
        Cette méthode est **irréversible**. Vous ne pourrez pas revenir au firmware ImmersionRC Ghost avec cette méthode. Vous êtes avertis !

    Guide vidéo(10 min) :
    
    <figure markdown>
    <iframe width="560" height="315" src="https://www.youtube.com/embed/fHxx2Cc3Hz0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
    </figure>

    1. Démontez soigneusement votre module TX pour accéder à la carte principale.

    2. Connectez votre dongle STLink V2 aux pads montrés dans les images ci-dessous :

        - Câblez `3.3v`, `GND`, `CLK` et `DIO` à leurs broches respectives de votre côté depuis le StLink. (Vous pouvez alimenter avec le StLink mais sur la deuxième image, la radio est utilisée pour alimenter le module).  

        <figure markdown>
        ![Guide de câblage STLink](https://i.imgur.com/58wxHZe.png){ width=45% }
        ![STLink alimenté par la radio](https://i.imgur.com/vztruRj.png){ width=45% }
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
            - `ImmersionRC 2.4 GHz`

        - Device:
            - `Ghost 2.4GHz TX`
            - `Ghost Lite 2.4GHz TX`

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

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    !!! info
        Cette méthode requiert OpenTX 2.3.12 ou plus récent; ou EdgeTX 2.4.0 ou plus récent.

        Cette méthode ne peut être utilisée que pour METTRE À JOUR le firmware sur un module Ghost déjà converti

    1. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

        <br clear="right" />
    2. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category:
            - `ImmersionRC 2.4 GHz`

        - Device:
            - `Ghost 2.4GHz TX`
            - `Ghost Lite 2.4GHz TX`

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
            - Assurez-vous que le modèle actuel sélectionné sur la radio est configuré pour l'utilisation d'ExpressLRS. Consultez le guide [Préparation de la radiocommande][Radio Preparation].

    11. Avec le [script Lua ExpressLRS][ExpressLRS Lua Script] dans la page Outils, vérifiez si la version du firmware a été mise à jour.

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Radio Preparation]: tx-prep.md
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
