---
template: main.html
description: Guide de flashage du module TX NamimnoRC Flash 2.4GHz OLED.
---

<figure markdown>
![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)
</figure>

## Flashage/mise à jour du firmware de Flash OLED {#flashingupdating-the-flash-oled-firmware}

!!! danger Avis important
    Si vous flashez/mettez à jour votre module TX via WiFi pour la première fois depuis le firmware d'usine, ou depuis un firmware plus ancien, vers le firmware ExpressLRS 3.x, vous devrez d'abord le flasher en version 2.5.2, puis le flasher avec le binaire [Repartitioner](https://github.com/ExpressLRS/repartitioner) [fichier](https://github.com/ExpressLRS/repartitioner/releases/download/1.0/repartitioner.bin) (clic droit, enregistrer sous/enregistrer le fichier sous). S'il affiche un Target Mismatch, cliquez simplement sur `Flash Anyway`. Ce n'est qu'ensuite que vous pourrez flasher en firmware 3.x via WiFi.

    Joshua Bardwell a une vidéo à ce sujet [ici](https://www.youtube.com/watch?v=2kcRi1cHejM).

    La mise à jour vers 3.x via UART ou ETX Passthrough ne requiert pas le firmware 2.5.2 ni le Repartitioner.

=== "via WiFi"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_TX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "Attention!"
            Cette option n'est possible que si vous n'avez pas précédemment flashé ou configuré votre module TX avec votre SSID et mot de passe WiFi domestique, ou s'il ne parvient pas à se connecter à ce réseau WiFi, car le routeur est éteint ou injoignable.

        1. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
            ![Configurator Release]{ align=right }

            - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
            - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

            <br clear="right" />

        2. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

        3. Définissez la méthode de flashage sur `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        4. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
            - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
            - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
            - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
        5. Cliquez sur le bouton ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Une fois le processus de build terminé, une fenêtre de dossier Temp contenant vos binaires de firmware devrait apparaître.

            ![Temp TX]{ align=right }

            - Ne fermez pas ce dossier Temp parce que c'est là que vous prendrez votre firmware dans les étapes ultérieures. Si vous prévoyez d'utiliser votre téléphone ou tablette pour uploader le fichier de firmware plus tard, copiez le fichier de firmware dans votre appareil.

            !!! tip AVIS
                Avec la sortie d'ExpressLRS 3.3.0 et de ExpressLRS Configurator 1.6.0, seul un fichier apparaîtra. Utilisez le fichier `firmware.bin` pour les étapes suivantes.

            <br clear="right" />
            
        7. Appuyez sur la touche ++"SYS"++ de votre radio pour afficher le menu Outils, où vous pouvez trouver les scripts Lua.
            - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
            - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.

        8. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Si le script est introuvable, téléchargez-le depuis [cette page](../transmitters/lua-howto.md) et enregistrez-le dans le dossier Scripts/Tools/ de la carte SD de votre radio.

        9. Appuyez sur ++enter++ pour le charger.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Si le script est bloqué sur un écran "Loading...", revenez à la page [Préparation de la radiocommande](../transmitters/tx-prep.md) et assurez-vous d'avoir configuré votre radio correctement pour l'utilisation d'ExpressLRS.
        10. Faites défiler vers le bas et sélectionnez `WiFi Connectivity` et appuyez sur ++enter++.
        11. Sélectionnez `Enable WiFi` et appuyez sur ++enter++.

            <figure markdown>
            ![Lua WiFi]
            </figure>

        12. L'écran `WiFi Running` apparaîtra. Votre module TX est maintenant en mode WiFi.
            - Ne vous inquiétez pas si le script s'arrête et affiche une Syntax Error. Le module est toujours en mode WiFi. La Syntax Error pourrait être parce que vous êtes sur une radio plus ancienne, un firmware EdgeTX/OpenTX plus ancien, ou les deux. Cela pourrait aussi être parce que votre module TX est sur une version de firmware antérieure, et que vous utilisez un script Lua plus récent.

        13. En utilisant un appareil capable WiFi tel que votre smartphone ou ordinateur portable, scannez pour l'Access Point `ExpressLRS TX`. Connectez-vous à cet Access Point.

            ![Hotspot WiFi](../../assets/images/WifiHotspotTX.png){ align=right }

            - Si votre module TX a été précédemment flashé avec votre SSID et mot de passe WiFi domestique, et qu'il est capable de se connecter à ce réseau WiFi, alors l'Access Point n'apparaîtra pas.
            - `expresslrs` est le mot de passe pour cet Access Point.

            ??? question "Où est l'Access Point ? (cliquez/tapez pour développer)"
                Si vous ne trouvez pas l'Access Point, assurez-vous que l'appareil que vous utilisez est capable de se connecter à des réseaux WiFi 2.4GHz. Essayez aussi de rapprocher les appareils.
                
                Si vous ne trouvez toujours pas l'Access Point, il est probable que vous l'avez configuré avec votre SSID et mot de passe WiFi avant, et qu'il s'est connecté à votre réseau WiFi.

            <br clear="right" />

        14. Une fois connecté à l'Access Point `ExpressLRS TX`, ouvrez une fenêtre de navigateur, saisissez l'adresse IP `10.0.0.1` dans la barre d'adresse, et appuyez sur ++enter++. L'interface Web ExpressLRS va se charger.
        15. Activez l'onglet `Update`.

            <figure markdown>
            ![onglet mise à jour TX][TX update tab]
            </figure>

            - Si votre module TX est toujours sur une version de firmware antérieure, alors il n'y a pas d'onglet Update, et au lieu de cela, vous devrez faire défiler vers le bas pour trouver la section Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        16. Glissez-déposez le fichier de firmware depuis le dossier Temp dans le champ File Upload.
            - Vous pouvez aussi utiliser le bouton Browse ou Choose File et parcourir vous-même pour le fichier, surtout si vous l'avez copié/déplacé ailleurs à une étape antérieure.
        17. Cliquez sur le bouton ++"Update"++ pour démarrer la procédure de mise à jour.
        18. Attendez que le fichier de firmware soit uploadé et flashé dans votre appareil. Cela ne prend qu'une minute ou deux, et vous verrez le message popup de succès.

            <figure markdown>
            ![Success WiFi]
            </figure>

        19. Sur votre radio, l'écran `WiFi Running` devrait disparaître et devrait revenir au menu WiFi Connectivity du script Lua ExpressLRS.
        20. Appuyez longuement sur la touche ++"RTN"++ pour quitter le script Lua ExpressLRS. Puis rechargez-le pour vérifier la version du firmware ExpressLRS et confirmer que votre module TX a été mis à jour.

    === "Manual Upload via Local WiFi"

        !!! Info "Attention!"
            Cette option n'est possible que si vous avez précédemment flashé ou configuré votre module TX avec votre SSID et mot de passe WiFi domestique et que le module est capable de se connecter à ce réseau WiFi.

        1. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
            ![Configurator Release]{ align=right }

            - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
            - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

            <br clear="right" />
        2. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

        3. Définissez la méthode de flashage sur `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        4. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
            - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
            - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
            - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
        5. Cliquez sur le bouton ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Une fois le processus de build terminé, une fenêtre de dossier Temp contenant vos binaires de firmware devrait apparaître.
            ![Temp TX]{ align=right }

            - Ne fermez pas ce dossier Temp parce que c'est là que vous prendrez votre firmware dans les étapes ultérieures. Si vous prévoyez d'utiliser votre téléphone ou tablette pour uploader le fichier de firmware plus tard, copiez le fichier de firmware dans votre appareil.

            !!! tip AVIS
                Avec la sortie d'ExpressLRS 3.3.0 et de ExpressLRS Configurator 1.6.0, seul un fichier apparaîtra. Utilisez le fichier `firmware.bin` pour les étapes suivantes.

            <br clear="right" />
        7. Appuyez sur la touche ++"SYS"++ de votre radio pour afficher le menu Outils, où vous pouvez trouver les scripts Lua.
            - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
            - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.

        8. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Si le script est introuvable, téléchargez-le depuis [cette page](../transmitters/lua-howto.md) et enregistrez-le dans le dossier Scripts/Tools/ de la carte SD de votre radio.

        9. Appuyez sur ++enter++ pour le charger.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Si le script est bloqué sur un écran "Loading...", revenez à la page [Préparation de la radiocommande](../transmitters/tx-prep.md) et assurez-vous d'avoir configuré votre radio correctement pour l'utilisation d'ExpressLRS.
        10. Faites défiler vers le bas et sélectionnez `Wifi Connectivity` et appuyez sur ++enter++.
        11. Sélectionnez `Enable WiFi` et appuyez sur ++enter++.
            
            <figure markdown>
            ![Lua WiFi]
            </figure>

        12. L'écran `WiFi Running` apparaîtra. Votre module TX est maintenant en mode WiFi.
            - Ne vous inquiétez pas si le script s'arrête et affiche une Syntax Error. Le module est toujours en mode WiFi. La Syntax Error pourrait être parce que vous êtes sur une radio plus ancienne, un firmware EdgeTX/OpenTX plus ancien, ou les deux. Cela pourrait aussi être parce que votre module TX est sur une version de firmware antérieure, et que vous utilisez un script Lua plus récent.

        13. Avec votre module maintenant en mode WiFi et ayant pu se connecter à votre réseau WiFi local, ouvrez une fenêtre de navigateur sur n'importe quel appareil capable WiFi qui est aussi connecté au même réseau WiFi local. Saisissez l'adresse http://elrs_tx.local dans la barre d'adresse de votre navigateur. L'interface Web ExpressLRS devrait se charger.
            - Si votre navigateur ne peut pas résoudre cette adresse et ne peut pas charger l'interface Web ExpressLRS, cela signifie que MDNS ne fonctionne pas sur votre appareil ou réseau.

            ??? tip "MDNS ne fonctionne pas! (cliquez/tapez pour développer)"
                === "The `arp` Command"

                    1. Ouvrez une fenêtre d'invite de commandes sur votre ordinateur.
                    2. Exécutez la commande `arp -a`, qui listera tous les appareils du réseau.
                    3. Essayez chacune des adresses IP marquées comme `Dynamic` comme URL dans votre navigateur jusqu'à arriver à l'interface Web ExpressLRS.

                === "Router DHCP List"
                    1. Connectez-vous au tableau de bord de votre routeur.
                    2. Vérifiez la liste DHCP et cherchez l'appareil "elrs".
                    3. Prenez note de l'adresse IP donnée par votre routeur.
                    4. Utilisez cette adresse IP dans votre navigateur comme URL.

        14. Activez l'onglet `Update`.

            <figure markdown>
            ![onglet mise à jour TX][TX update tab]
            </figure>

            - Si votre module TX est toujours sur une version de firmware antérieure, alors il n'y a pas d'onglet Update, et au lieu de cela, vous devrez faire défiler vers le bas pour trouver la section Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        15. Glissez-déposez le fichier de firmware depuis le dossier Temp dans le champ File Upload.
            - Vous pouvez aussi utiliser le bouton Browse ou Choose File et parcourir vous-même pour le fichier, surtout si vous l'avez copié/déplacé ailleurs à une étape antérieure.
        16. Cliquez sur le bouton ++"Update"++ pour démarrer la procédure de mise à jour.
        17. Attendez que le fichier de firmware soit uploadé et flashé dans votre appareil. Cela ne prend qu'une minute ou deux, et vous verrez le message popup de succès.

            <figure markdown>
            ![Success WiFi]
            </figure>

        18. Sur votre radio, l'écran `WiFi Running` devrait disparaître et devrait revenir au menu WiFi Connectivity du script Lua ExpressLRS.
        19. Appuyez longuement sur la touche ++"RTN"++ pour quitter le script Lua ExpressLRS. Puis rechargez-le pour vérifier la version du firmware ExpressLRS et confirmer que votre module TX a été mis à jour.

    === "Auto Upload"

        !!! Info "Attention!"
            Cette option n'est possible que si vous avez précédemment flashé ou configuré votre module TX avec votre SSID et mot de passe WiFi domestique et que le module est capable de se connecter à ce réseau WiFi.
            
            MDNS doit aussi fonctionner pour que votre navigateur puisse résoudre l'adresse http://elrs_tx.local et charger l'interface Web ExpressLRS depuis cette adresse.

        1. Appuyez sur la touche ++"SYS"++ de votre radio pour afficher le menu Outils, où vous pouvez trouver les scripts Lua.
            - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
            - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.

        2. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Si le script est introuvable, téléchargez-le depuis [cette page](../transmitters/lua-howto.md) et enregistrez-le dans le dossier Scripts/Tools/ de la carte SD de votre radio.

        3. Appuyez sur ++enter++ pour le charger.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Si le script est bloqué sur un écran "Loading...", revenez à la page [Préparation de la radiocommande](../transmitters/tx-prep.md) et assurez-vous d'avoir configuré votre radio correctement pour l'utilisation d'ExpressLRS.
        4. Faites défiler vers le bas et sélectionnez `Wifi Connectivity` et appuyez sur ++enter++.
        5. Sélectionnez `Enable WiFi` et appuyez sur ++enter++.
            
            <figure markdown>
            ![Lua WiFi]
            </figure>
            
        6. L'écran `WiFi Running` apparaîtra. Votre module TX est maintenant en mode WiFi.
            - Ne vous inquiétez pas si le script s'arrête et affiche une Syntax Error. Le module est toujours en mode WiFi. La Syntax Error pourrait être parce que vous êtes sur une radio plus ancienne, un firmware EdgeTX/OpenTX plus ancien, ou les deux. Cela pourrait aussi être parce que votre module TX est sur une version de firmware antérieure, et que vous utilisez un script Lua plus récent.
        7. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
            ![Configurator Release]{ align=right }

            - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
            - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

            <br clear="right" />
        8. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

        9. Définissez la méthode de flashage sur `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        10. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
            - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
            - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
            - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
        11. Cliquez sur le bouton ++"Flash"++.

            <figure markdown>
            ![Flash]
            </figure>
        
        12. Attendez que l'upload se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

            <figure markdown>
            ![Journal de mise à jour WiFi](../../assets/images/WifiUpdateLog.png)
            </figure>

        13. Sur votre radio, l'écran `WiFi Running` devrait disparaître et devrait revenir au menu WiFi Connectivity du script Lua ExpressLRS.
        14. Appuyez longuement sur la touche ++"RTN"++ pour quitter le script Lua ExpressLRS. Puis rechargez-le pour vérifier la version du firmware ExpressLRS et confirmer que votre module TX a été mis à jour.

=== "via UART"

    <figure markdown>
    ![via UART](../../assets/images/Method_TX_UART.png)
    </figure>

    1. Connectez votre module TX à votre ordinateur via un câble de données USB. Mieux vaut le retirer de votre radio.

    2. Déterminez si votre module TX est correctement détecté comme périphérique USB-SERIAL CH340.

        ![CP210x]{ align=right }

        - Les utilisateurs Windows peuvent vérifier via le Gestionnaire de périphériques, dans le groupement de périphériques Ports.
        - Des pilotes seront nécessaires si le module TX n'est pas détecté correctement. Ceci est indiqué par un triangle d'avertissement jaune :material-alert-outline: dans le Gestionnaire de périphériques.
        - Vous pouvez télécharger les pilotes depuis ici :  
            - Les utilisateurs Windows auront besoin des [Pilotes CH340](https://sparks.gogo.co.nz/assets/_site_/downloads/CH34x_Install_Windows_v3_4.zip) (Clic droit, Enregistrer sous) installés (Dézippez le contenu du fichier; Exécutez l'installateur exécutable) pour que ceci fonctionne correctement.  
            - Pour les autres systèmes d'exploitation, rendez-vous sur ce [site](http://www.wch-ic.com/downloads/CH341SER_ZIP.html) pour télécharger les pilotes dont vous avez besoin.

        <br clear="right" />
    3. Ce module TX a des interrupteurs pour changer la façon dont le port USB interagit avec les différents composants dans le module. Assurez-vous qu.il est défini comme illustré. Ceci est la position par défaut et à moins que vous ne l'ayez bougé avant, il n'y a pas besoin d'ouvrir le module.

        <figure markdown>
        ![Interrupteur de sélection UART](../../assets/images/flash_backpack.png)
        </figure>

        !!! attention
            La position gauche de l'interrupteur est pour flasher le [backpack](../../hardware/backpack/backpack-tx-setup.md). La position droite de l'interrupteur est pour flasher le TX lui-même. La position droite est la position par défaut, donc il n'y a pas besoin d'ouvrir votre module à moins que vous ayez besoin de débricker votre backpack TX !

    4. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

        <br clear="right" />
    5. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash OLED 2.4GHz TX`

    6. Définissez la méthode de flashage sur `UART`

        <figure markdown>
        ![via UART](../../assets/images/Method_TX_UART.png)
        </figure>

    7. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
        - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
    8. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    9. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.
    10. Débranchez votre module de l'USB.  
    11. Reconnectez votre module TX dans la baie de module externe de votre radio.
    12. Utilisez le script Lua ExpressLRS depuis le menu Outils, vérifiez si la version du firmware a été mise à jour.

## Flashage/mise à jour du firmware de Flash Non-OLED {#flashingupdating-the-flash-non-oled-firmware}

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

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
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash 2.4GHz TX`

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
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash 2.4GHz TX`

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
