---
template: main.html
description: Guide de flashage des émetteurs internes 2.4GHz et 900MHz Jumper T-Pro.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

!!! danger "Avis important"
    Pas tous les Jumper T-Pro viennent avec un émetteur ELRS interne. Certains viennent avec un « module multi-protocole JP4in1 » ou « module multi-protocole CC2500 ». Ce tutoriel ne s'applique pas à ces Jumper T-Pro. Vérifiez la page où vous l'avez acheté pour déterminer quelle unité vous avez achetée.

!!! danger "Avis important"
    Si vous flashez/mettez à jour votre module TX via WiFi pour la première fois depuis le firmware d'usine, ou depuis un firmware plus ancien, vers le firmware ExpressLRS 3.x, vous devrez d'abord le flasher en version 2.5.2, puis le flasher avec le binaire [Repartitioner](https://github.com/ExpressLRS/repartitioner) [fichier](https://github.com/ExpressLRS/repartitioner/releases/download/1.0/repartitioner.bin) (clic droit, enregistrer sous/enregistrer le fichier sous). S'il affiche un Target Mismatch, cliquez simplement sur `Flash Anyway`. Ce n'est qu'ensuite que vous pourrez flasher en firmware 3.x via WiFi.

    Joshua Bardwell a une vidéo à ce sujet [ici](https://www.youtube.com/watch?v=2kcRi1cHejM).

    La mise à jour vers 3.x via UART ou ETX Passthrough ne requiert pas le firmware 2.5.2 ni le Repartitioner.

## Procédures de mise à jour et de récupération {#updating-and-recovery-procedures}

=== "via WiFi Updating"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_intTX_WiFi.png)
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
                - `Jumper 2.4 GHz`

            - Device: 
                - `Jumper AION T-Pro 2.4GHz TX`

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
                - `Jumper 2.4 GHz`

            - Device: 
                - `Jumper AION T-Pro 2.4GHz TX`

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
        4. Faites défiler vers le bas et sélectionnez `WiFi Connectivity` et appuyez sur ++enter++.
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
                - `Jumper 2.4 GHz`

            - Device: 
                - `Jumper AION T-Pro 2.4GHz TX`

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

=== "via ETX Passthrough Recovery"

    <figure markdown>
    ![via EdgeTX Passthrough](../../assets/images/Method_intTX_EdgeTXPassthrough.png)
    </figure>

    !!! info "Info"
        ETX Passthrough est le résultat de l'effort collaboratif entre RadioMaster, EdgeTX et ExpressLRS.

        Il n'est disponible que sur les radios avec des modules ExpressLRS internes.
    
    Avant de commencer, assurez-vous d'avoir la dernière version de firmware EdgeTX sur votre radio. Consultez la [documentation](https://github.com/EdgeTX/edgetx.github.io/wiki/EdgeTX-Installation-Guide) d'EdgeTX concernant le processus de mise à jour.

    Pour la `Jumper T-Pro`, mettez-la à au moins EdgeTX 2.7.1 (a55aff0) pour le support complet d'EdgeTX.

    !!! tip "Astuce"
        Pour assurer le succès de la mise à jour avec cette méthode, mettez à jour le firmware EdgeTX sur la radio au moins vers EdgeTX 2.7.1 (a55aff0). Le firmware EdgeTX qui vient avec cette radio est une version pré-release.

    ??? Tip "Procédure de mise à jour EdgeTX la plus simple (cliquez/tapez pour développer)"
        1. Visitez http://buddy.edgetx.org/.
        2. Sélectionnez la version EdgeTX et le modèle de radio que vous voulez mettre à jour depuis la colonne de gauche.
        3. Cliquez sur le bouton ++"Download .bin"++ au bas de la page.
        4. Enregistrez le fichier firmware dans la carte SD de votre radio, dans le dossier `Firmware`.
        5. Redémarrez la radio en mode DFU/Bootloader.
            - Éteignez votre radio.
            - Appuyez et maintenez les deux interrupteurs Trim horizontaux puis appuyez sur le bouton Power. L'écran devrait s'allumer. Relâchez les boutons.
            - Certaines radios ont une procédure différente, comme la BetaFPV Lite Radio 3 Pro. Consultez le manuel pour les étapes permettant de l'obtenir dans ce mode DFU/Bootloader.
        6. Sélectionnez `Write Firmware`.
        7. Naviguez jusqu'au fichier firmware EdgeTX que vous venez de télécharger.
        8. Suivez les invites à l'écran.
        9. Une fois l'écriture terminée, redémarrez la radio.
        10. Vérifiez la page Version de la radio pour vérifier que vous avez la version dont vous avez besoin.

    De plus, assurez-vous d'avoir un module ELRS interne sur votre radio. Les étapes suivantes s'appliquent uniquement aux radiocommandes avec des modules internes spécifiques ExpressLRS.  

    Le modèle actuel sur la radio devrait utiliser le [module ExpressLRS interne](../transmitters/tx-prep.md#rf-protocol). Testez ceci en chargeant le script Lua ExpressLRS depuis le menu Outils.

    Veillez également à bien configurer le paramètre supplémentaire suivant avant de poursuivre.

    1. Appuyez sur la touche ++"SYS"++ de la radio.
        - Les radios sans touche ++"SYS"++ dédiée devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
        - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
    2. Appuyez sur la touche ++"PAGE"++ jusqu'à atteindre la page Hardware.
    3. Faites défiler vers le bas jusqu'à voir les paramètres Serial Ports.
    4. Sélectionnez ou surlignez USB-VCP. Appuyez sur ++enter++ et utilisez la molette de défilement pour le mettre en mode `CLI` s'il est défini sur un paramètre différent. Appuyez une fois de plus sur ++enter++ pour confirmer les changements.
    5. Quittez le menu Hardware en appuyant longuement sur la touche ++"RTN"++.

    Avant de procéder, vous devrez démonter la radio. Vous aurez besoin d'un petit tournevis Philips pour ceci. Dix(10) petites vis Philips maintiennent les deux moitiés de la radio ensemble.

    <figure markdown>
    ![Vis du T-Pro](../../assets/images/tpro_screws.jpg)
    </figure>

    !!! warning "Manipuler avec soin"
        Il y a des fils connectant le module à la carte principale de la radio, ainsi que les fils de la batterie. Ne tirez pas sur la couverture arrière de la radio depuis sa moitié avant. Vous n'avez pas besoin de déconnecter les fils de la carte principale.

    Une fois que vous avez séparé les deux moitiés de la radio, vous devrez souder un morceau de fil sur le pad Boot dans un des interrupteurs momentané de la radio. Référez-vous à l'image ci-dessous pour savoir où souder les extrémités du fil.

    <figure markdown>
    ![Boot bricolé du T-Pro](../../assets/images/tpro_bootOnSwitch.jpg)
    </figure>

    Une fois que le fil est soudé adéquatement, remontez la radio. Serrez les dix(10) vis pour sécuriser les deux moitiés de la radio.  

    !!! note
        Si vous planifiez d'utiliser le switch comme canal Aux, retirez le fil après. Laisser ce fil connecté signifie que le canal Aux sortira un signal « High » constant.

    Suivez maintenant les étapes suivantes pour mettre à jour ou récupérer votre module ExpressLRS interne :

    1. Connectez votre radio allumée à votre ordinateur via un câble de données USB.

    2. Sur votre radio, faites défiler vers le bas et sélectionnez `USB Serial(VCP)` puis appuyez sur la touche ++enter++. Mettez votre radio de côté entre-temps.

        <figure markdown>
        ![Option de débogage](../../assets/images/tx-internalSerialDebug.jpg)
        </figure>

    3. Sur votre ordinateur, vérifiez si votre radio est correctement reconnue comme périphérique {==STMicroelectronics Virtual COM Port==}.

        !!! tip "Important"
            Ceci est une étape vitale et un point d'échec commun. Faites attention.

        Les utilisateurs Windows peuvent utiliser le Gestionnaire de périphériques pour vérifier si la radio est correctement reconnue.

        <figure markdown>
        ![Gestionnaire de périphériques](../../assets/images/DeviceMngr.png)
        </figure>

        :material-alert-outline: Les triangles d'avertissement jaune dans le Gestionnaire de périphériques, ou toute mention de `<Radio Name> Serial Port` signifient que les pilotes ne sont pas installés.

        [Téléchargez](https://www.st.com/en/development-tools/stsw-stm32102.html) le paquet de pilotes d'abord. Dézippez/extractez le contenu du paquet et lancez/exécutez (double-cliquez) le fichier d'installation (`VCP_V1.5.0_Setup_W7_x64_64bits.exe` pour les utilisateurs Windows 10/11).
        
        Une fois les pilotes installés, vérifiez à nouveau si la radio est maintenant correctement reconnue. Vous devrez peut-être d'abord débrancher-rebrancher le câble USB ou même redémarrer votre ordinateur.

        Vous n'avez généralement à faire ceci qu'une seule fois.
    
    4. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

        <br clear="right" />
    5. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `Jumper 2.4 GHz`

        - Device: 
            - `Jumper AION T-Pro 2.4GHz TX`

    6. Définissez la méthode de flashage sur `EdgeTXPassthrough`

        <figure markdown>
        ![via EdgeTX Passthrough](../../assets/images/Method_intTX_EdgeTXPassthrough.png)
        </figure>

    7. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
        - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
    8. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
    
    9. Attendez la section Passthrough Init ou Passthrough Done du log et appuyez sur le switch de la radio où vous avez câblé le bouton boot et maintenez-le enfoncé jusqu'à ce que le script se soit connecté. Voir l'image ci-dessous pour le bon timing.

        <figure markdown>
        ![Appui du T-Pro](../../assets/images/tpro_viaETXPress.png)
        </figure>

    10. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

        <figure markdown>
        ![T-Pro flashé](../../assets/images/tpro_viaETXSuccess.png)
        </figure>

        - Si vous n'avez pas réussi et que cela échoue, ne vous inquiétez pas. Réessayez simplement et cela devrait passer.

    11. Débranchez votre radio de l'USB.
    12. Utilisez le [script Lua ExpressLRS][ExpressLRS Lua Script] depuis le menu Outils, vérifiez si la version du firmware a été mise à jour ou si vous l'avez récupérée.

=== "via UART Recovery"

    <figure markdown>
    ![via UART](../../assets/images/Method_intTX_UART.png)
    </figure>

    1. Démontez la radio. Vous aurez besoin d'un petit tournevis Philips pour ceci. Dix(10) petites vis Philips maintiennent les deux moitiés de la radio ensemble.

        <figure markdown>
        ![Vis du T-Pro](../../assets/images/tpro_screws.jpg)
        </figure>

        !!! warning "Manipuler avec soin"
            Il y a des fils connectant le module à la carte principale de la radio, ainsi que les fils de la batterie. Ne tirez pas sur la couverture arrière de la radio depuis sa moitié avant. Vous n'avez pas besoin de déconnecter les fils de la carte principale.

    2. Déconnectez le module interne de la carte principale de la radio. Identifiez quelle version de carte vous avez. Le pin-out est différent :
        - T-PRO-ELRS-1W (pour les versions plus anciennes du t-pro)
            - Le fil blanc est le RX.
            - Le fil jaune est le TX.
            - Le fil rouge est la broche 5v.
            - Le fil noir est la broche Gnd.

        <figure markdown>
        ![T-Pro duplex](../../assets/images/tproUART.jpg)
        </figure>

        - T-PRO-ELRS-1W-V2.0 (pour les versions plus récentes)
            - La première broche est le TX.
            - La deuxième broche est le RX.
            - La troisième broche est la broche 5v.
            - La quatrième broche est la broche Gnd.
        <figure markdown>
        ![T-Pro duplex v2.0](../../assets/images/tproUART-v2.0.jpg)
        </figure>

    3. Connectez ces quatre fils dans votre dongle FTDI ou un adaptateur USB-vers-Serial : la broche RX dans la broche TX; la broche TX dans la broche RX; 5v à 5v, et Gnd à Gnd.

        <figure markdown>
        ![T-Pro sur Serial](../../assets/images/tproUART-USB.jpg)
        </figure>

    4. Avant de connecter le dongle FTDI/l'adaptateur Serial au port USB de votre ordinateur, maintenez enfoncé le bouton Boot. Gardez le bouton pressé jusqu'à ce que vous ayez connecté l'adaptateur Serial à votre port USB.  

    5. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre module TX.

        <br clear="right" />
    6. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `Jumper 2.4 GHz`

        - Device: 
            - `Jumper AION T-Pro 2.4GHz TX`

    7. Définissez la méthode de flashage sur `UART`

        <figure markdown>
        ![via UART](../../assets/images/Method_intTX_UART.png)
        </figure>

    8. Définissez les [options de firmware](../firmware-options.md) pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
        - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
    9. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

        !!! info "Attention"
            Des connexions incorrectes ou lâches peuvent causer l'échec de cette méthode. Si cela arrive, déconnectez l'adaptateur Serial de l'USB, assurez-vous d'avoir la connexion appropriée, et répétez le processus. Appuyez et maintenez le bouton boot avant de connecter l'adaptateur Serial à l'USB.  

    11. Déconnectez l'adaptateur FTDI/UART et reconnectez le module à la carte principale de la radio, comme illustré ci-dessous.
    
        <figure markdown>
        ![Connexion T-Pro](../../assets/images/tproUART-AllSet.jpg)
        </figure>

    11. Remontez la radio (mais ne mettez pas les vis encore) et vérifiez que vous avez un module fonctionnel une fois en exécutant le [script Lua ExpressLRS][ExpressLRS Lua Script].
    12. Une fois que vous avez vérifié que votre module ExpressLRS interne fonctionne, remettez les vis et serrez les choses. Buvez-en une et célébrez !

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
[ExpressLRS Lua Script]: lua-howto.md
