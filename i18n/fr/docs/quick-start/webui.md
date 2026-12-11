---
template: main.html
description: L'interface Web ExpressLRS est une partie essentielle de l'écosystème ExpressLRS. Les mises à jour et la configuration Wi-Fi peuvent s'effectuer depuis celle-ci.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Comment accéder à l'interface Web {#how-to-get-to-the-web-ui}
=== "Receivers"
   
    1. Mettez votre récepteur en mode WiFi.

        === "Auto WiFi On"

            1. Assurez-vous que votre radio et votre module TX sont éteints.

            2. Réalimentez votre récepteur (éteignez-le puis rallumez-le). La LED du récepteur devrait clignoter lentement comme illustré ci-dessous. 
        
                <figure markdown>
                ![RX Waiting](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
                </figure>

                ??? warning "La LED du récepteur ne clignote pas ! (cliquez/tapez pour développer)"
                    Si sa LED reste fixement allumée, elle peut être en mode bootloader si vous venez juste de la câbler. [Recâblez](../quick-start/receivers/wiring-up.md) votre récepteur sur un autre UART. Si vous avez déjà tenté de le mettre à jour auparavant, il a peut-être un soft-brick. Suivez la procédure d'[unbricking](../quick-start/unbricking.md) pour le remettre en état de marche.

            3. Attendez environ 60 secondes ou jusqu'à ce que la LED du récepteur clignote rapidement ou alterne entre le vert ou le jaune indiquant qu'il est maintenant en mode WiFi.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Récepteur basé ESP8285 avec LED monochrome</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Récepteur basé ESP32 avec LED RGB</figcaption>
                </figure>


        === "via Lua Script"
            1. Assurez-vous que le récepteur et le module TX sont synchronisés et bindés. Les indicateurs RSSI sur l'écran d'accueil de votre radio devraient être visibles et la LED du récepteur devrait être fixe, comme illustré.

                <figure markdown>
                ![RX Bound](../assets/images/LED_ON.gif)
                </figure>

            2. Appuyez sur la touche ++"SYS"++ de votre radio.
                - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
                - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
            3. Vous êtes maintenant dans le menu Outils où les scripts Lua peuvent être trouvés. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.

                <figure markdown>
                ![Lua Script]
                </figure>

                - Si le script est introuvable, téléchargez-le depuis [cette page](./transmitters/lua-howto.md) et enregistrez-le dans le dossier Scripts/Tools/ de la carte SD de votre radio.
            4. Appuyez sur ++enter++ pour le charger.

                <figure markdown >
                ![Lua Running]
                </figure> 

                - Si le script est bloqué sur un écran "Loading...", revenez à la page [Préparation de la radiocommande](./transmitters/tx-prep.md) et assurez-vous d'avoir configuré votre radio correctement pour l'utilisation d'ExpressLRS.
                - il devrait y avoir un C dans le coin supérieur droit du script Lua indiquant que le module TX et le récepteur sont connectés.
            5. Faites défiler vers le bas et sélectionnez `Wifi Connectivity` et appuyez sur ++enter++.
            6. Sélectionnez `Enable RX WiFi` et appuyez sur ++enter++.

                <figure markdown>
                ![Lua WiFi RX]
                </figure>

            7. L'écran `WiFi Running` apparaîtra brièvement. Votre récepteur est maintenant en mode WiFi comme indiqué par la LED clignotant rapidement.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Récepteur basé ESP8285 avec LED monochrome</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Récepteur basé ESP32 avec LED RGB</figcaption>
                </figure>

                !!! info "Note"
                    Il est normal que le récepteur se déconnecte du module TX une fois qu'il est en mode WiFi. Vous entendrez votre radio annoncer "Telemetry Lost" si vous avez le pack sonore sur la carte SD de votre radio.


        === "via Button"
            1. Si votre récepteur est équipé d'un bouton boot, vous pouvez l'utiliser pour mettre le récepteur en mode WiFi. 
                - Localisez le bouton boot sur votre récepteur :

            	<figure markdown>
            	![betafpv SuperD](../assets/images/BetaFPVSuperD.png)
           		<figcaption>Exemple de récepteur avec bouton Boot</figcaption>
            	</figure>
			
            2. Appuyez et maintenez le bouton boot sur le récepteur pendant 5 secondes. La LED devrait commencer à clignoter rapidement indiquant que le récepteur est en mode WiFi.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Récepteur basé ESP8285 avec LED monochrome</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Récepteur basé ESP32 avec LED RGB</figcaption>
                </figure>
				
    4. Scannez pour l'Access Point `ExpressLRS RX`. 
        ![WiFi Hotspot](../assets/images/WifiHotspot.png){ align=right }

        - Si votre récepteur a été précédemment flashé avec votre SSID et mot de passe WiFi domestique, et qu'il peut se connecter à ce réseau WiFi, alors l'Access Point n'apparaîtra pas.
        - `expresslrs` est le mot de passe pour cet Access Point.

        <br clear="right" />

    3. Chargez l'interface Web sur votre navigateur en utilisant ces adresses :
        - http://10.0.0.1/ - Si vous vous êtes connecté à l'Access Point `ExpressLRS RX`

            !!! Note
                Cette adresse IP est aussi souvent utilisée par certains routeurs. Les ordinateurs avec une connexion ethernet à leurs routeurs constateront que cette page ne charge pas l'interface Web ExpressLRS et charge à la place les tableaux de bord de configuration de leur routeur ou modem FAI.

                Nous recommandons de vous déconnecter du réseau d'abord ou d'essayer un appareil différent à la place, p. ex. smartphone ou tablette.

            !!! Note
                Sur certains appareils, une invite de connexion réseau peut apparaître. Cliquer dessus montrera souvent une version incomplète de l'interface web qui ne se comportera pas comme attendu. Veuillez naviguer manuellement vers http://10.0.0.1/ dans votre navigateur à la place.

        - http://elrs_rx.local - Si vous avez précédemment défini votre SSID et mot de passe WiFi domestique dans votre récepteur quand vous l'avez flashé.

            !!! Note
                Si votre navigateur ne peut pas résoudre cette adresse, il est probable que MDNS n'est pas configuré et fonctionnel sur votre ordinateur ou réseau.

            ??? tip "Utilisez l'adresse IP à la place ! (cliquez/tapez pour développer)"
                === "The `arp` Command"

                    1. Ouvrez une fenêtre d'invite de commandes sur votre ordinateur.
                    2. Exécutez la commande `arp -a` qui listera tous les appareils du réseau.
                    3. Essayez chacune des adresses IP marquées comme `Dynamic` comme URL dans votre navigateur jusqu'à arriver à l'interface Web ExpressLRS.

                === "Router DHCP List"
                    1. Connectez-vous au tableau de bord de votre routeur.
                    2. Vérifiez la liste DHCP et cherchez l'appareil "elrs".
                    3. Prenez note de l'adresse IP donnée par votre routeur.
                    4. Utilisez cette adresse IP dans votre navigateur comme URL.
    
=== "TX Modules"

    1. Mettez votre module en mode wifi.

        === "via ExpressLRS Lua Script" 

            1. Appuyez sur la touche ++"SYS"++ de votre radio.
                - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
                - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
            2. Vous êtes maintenant dans le menu Outils où les scripts Lua peuvent être trouvés. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.

                <figure markdown>
                ![Lua Script]
                </figure>

                - Si le script est introuvable, téléchargez-le depuis [cette page](./transmitters/lua-howto.md) et enregistrez-le dans le dossier Scripts/Tools/ de la carte SD de votre radio.
            3. Appuyez sur ++enter++ pour le charger.

                <figure markdown >
                ![Lua Running]
                </figure> 

                - Si le script est bloqué sur un écran "Loading...", revenez à la page [Préparation de la radiocommande](./transmitters/tx-prep.md) et assurez-vous d'avoir configuré votre radio correctement pour l'utilisation d'ExpressLRS.
            4. Faites défiler vers le bas et sélectionnez `Wifi Connectivity` et appuyez sur ++enter++.
            5. Sélectionnez `Enable WiFi` et appuyez sur ++enter++.

                <figure markdown>
                ![Lua WiFi]
                </figure>

            6. L'écran `WiFi Running` apparaîtra. Votre module TX est maintenant en mode WiFi.
                - Si le script s'est arrêté et affiche une Syntax Error, ne vous inquiétez pas. Le module est toujours en mode WiFi. La Syntax Error pourrait être parce que vous êtes sur une radio plus ancienne, un firmware EdgeTX/OpenTX plus ancien ou les deux. Cela pourrait aussi être dû au fait que votre module TX est sur une version de firmware antérieure et que vous utilisez un script Lua plus récent.

        === "External Module detached from Radio"

            1. Avec votre module TX déconnecté de la baie de module de votre radio, alimentez-le soit via une source d'alimentation externe (2S) soit en branchant un câble USB dans son port USB.
            2. Laissez-le pendant 60s et la LED RGB passera à un motif de LED verte respirante indiquant qu'il est maintenant en mode WiFi.
                - Les modules TX avec un écran OLED afficheront aussi un message concernant le mode WiFi.

    2. Scannez pour l'Access Point `ExpressLRS TX`. 
        ![WiFi Hotspot](../assets/images/WifiHotspotTX.png){ align=right }

        - Si votre module TX a été précédemment flashé avec votre SSID et mot de passe WiFi domestique, et qu'il peut se connecter à ce réseau WiFi, alors l'Access Point n'apparaîtra pas.
        - `expresslrs` est le mot de passe pour cet Access Point.

        <br clear="right" />

    3. Chargez l'interface Web sur votre navigateur en utilisant ces adresses :
        - http://10.0.0.1/ - Si vous vous êtes connecté à l'Access Point `ExpressLRS TX`

            !!! Note
                Cette adresse IP est aussi souvent utilisée par certains routeurs. Les ordinateurs avec une connexion ethernet à leurs routeurs constateront que cette page ne charge pas l'interface Web ExpressLRS et charge à la place les tableaux de bord de configuration de leur routeur ou modem FAI.

                Nous recommandons de vous déconnecter du réseau d'abord ou d'essayer un appareil différent à la place, p. ex. smartphone ou tablette.

            !!! Note
                Sur certains appareils, une invite de connexion réseau peut apparaître. Cliquer dessus montrera souvent une version incomplète de l'interface web qui ne se comportera pas comme attendu. Veuillez naviguer manuellement vers http://10.0.0.1/ dans votre navigateur à la place.

        - http://elrs_tx.local - Si vous avez précédemment défini votre SSID et mot de passe WiFi domestique dans votre module TX quand vous l'avez flashé.

            !!! Note
                Si votre navigateur ne peut pas résoudre cette adresse, il est probable que MDNS n'est pas configuré et fonctionnel sur votre ordinateur ou réseau.

            ??? tip "Utilisez l'adresse IP à la place ! (cliquez/tapez pour développer)"
                === "The `arp` Command"

                    1. Ouvrez une fenêtre d'invite de commandes sur votre ordinateur.
                    2. Exécutez la commande `arp -a` qui listera tous les appareils du réseau.
                    3. Essayez chacune des adresses IP marquées comme `Dynamic` comme URL dans votre navigateur jusqu'à arriver à l'interface Web ExpressLRS.

                === "Router DHCP List"
                    1. Connectez-vous au tableau de bord de votre routeur.
                    2. Vérifiez la liste DHCP et cherchez l'appareil "elrs".
                    3. Prenez note de l'adresse IP donnée par votre routeur.
                    4. Utilisez cette adresse IP dans votre navigateur comme URL.

## L'interface Web ExpressLRS expliquée {#the-expresslrs-web-ui-explained}

L'interface Web ExpressLRS est une partie essentielle de l'écosystème ExpressLRS. Dans les premières versions du projet, son utilisation principale est la mise à jour du firmware ExpressLRS et le log ou debug (sur du matériel sélectionné).

ExpressLRS 3.0 a davantage étendu les capacités de l'interface Web ExpressLRS. Les utilisateurs peuvent changer les paramètres de firmware, incluant la Binding Phrase, le protocole de récepteur, le domaine réglementaire (sur les appareils 900MHz) et plus encore.

ExpressLRS 4.0 améliore ceci avec une nouvelle mise en page permettant d'afficher plus de sections ou pages aux utilisateurs, incluant la page Hardware Layout précédemment cachée.

=== "ExpressLRS 4.0+ Web UI"
    ## ExpressLRS 4.0 Web UI {#expresslrs-40-web-ui}

    ExpressLRS 4.0 a apporté des changements à la façon dont l'interface Web ExpressLRS est présentée, avec quelques mises à jour QOL. La mise en page a changé, favorisant un menu de navigation vertical afin de montrer beaucoup plus, incluant l'accès aux pages et options précédemment « cachées ».

    ### Onglet Information {#information-tab}
    Cet onglet affichera les informations de base sur l'appareil, incluant le nom du matériel, la version de firmware, le hash de commit GitHub, la puce radio, le domaine réglementaire, le UID de binding et toutes les options qui ont été changées par défaut ou depuis les paramètres flashés.

    <figure markdown>
    ![Onglet Information](../assets/images/webui/information.png)
    </figure>

    ### Onglet Binding {#binding-tab}

    Utilisez cet onglet pour mettre à jour la Binding Phrase ou le UID sur votre appareil ExpressLRS. Les appareils avec la même Binding Phrase, et conséquemment, le même UID sont bindés ensemble et devraient se connecter et se synchroniser au démarrage.

    Les récepteurs bindés de façon traditionnelle recevront les quatre derniers chiffres du UID depuis le TX, et apparaîtront aussi dans cet onglet.

    Par défaut, le MAC du matériel est utilisé pour déterminer le UID.

    <figure markdown>
    ![Onglet Binding RX](../assets/images/webui/bindingRX.png)
    <figcaption>Onglet Binding de l'interface Web du récepteur</figcaption>
    </figure>

    <figure markdown>
    ![Onglet Binding TX](../assets/images/webui/bindingTX.png)
    <figcaption>Onglet Binding de l'interface Web du module TX</figcaption>
    </figure>

    ### Onglet Options {#options-tab}

    Cet onglet héberge toutes les Runtime Options pour l'appareil. Les Runtime Options sont les paramètres que vous avez définis pendant le flashage du firmware. Tous les changements faits dans cet onglet seront remplacés par les paramètres flashés dans l'appareil.

    <figure markdown>
    ![Onglet Options RX](../assets/images/webui/optionsRX.png)
    <figcaption>Onglet Options de l'interface Web du récepteur</figcaption>
    </figure>

    <figure markdown>
    ![Onglet Options TX](../assets/images/webui/optionsTX.png)
    <figcaption>Onglet Options de l'interface Web du module TX</figcaption>
    </figure>

    ### Onglet Connections {#connections-tab}

    Cet onglet permet aux utilisateurs de changer les paramètres de chaque broche de sortie PWM et/ou de leur réassigner une fonction différente. Consultez [Récepteurs PWM](../hardware/pwm-receivers.md) et [Protocoles série](../software/serial-protocols.md) pour plus d'informations. Cet onglet n'apparaît que pour les récepteurs avec des sorties PWM disponibles.

    <figure markdown>
    ![Onglet Connections](../assets/images/webui/connections.png)
    </figure>

    ### Onglet Serial {#serial-tab}

    Cet onglet permet aux utilisateurs de changer le protocole série et le débit d'un récepteur basé UART, ou d'un récepteur PWM configuré avec des broches définies pour la sortie série. Consultez [Protocoles série](../software/serial-protocols.md) pour plus d'informations.

    <figure markdown>
    ![Onglet Serial](../assets/images/webui/serial.png)
    </figure>

    ### Onglet Buttons {#buttons-tab}

    Cet onglet vous permet de changer le fonctionnement des boutons Mode sur certains modules TX externes. Vous pouvez aussi changer la couleur LED pour chacun des boutons sur les modules avec illumination séparée pour les boutons (comme la RadioMaster Bandit ou Ranger).

    <figure markdown>
    ![Onglet Buttons](../assets/images/webui/buttons.png)
    </figure>

    Les actions qui peuvent être effectuées sont :

    - None (le bouton ne fait rien ; utile si un utilisateur ne veut qu'une seule action sur le bouton)
    - Increase Power (incrémente la puissance de sortie d'un cran, p. ex. 25 -> 50mW, 50 -> 100mW etc)
    - Go to VTX Band Menu (saute directement au menu sur l'écran TFT/OLED, si présent)
    - Go to VTX Channel Menu (saute directement au menu sur l'écran TFT/OLED, si présent)
    - Send VTX Settings (envoie les paramètres VTX admin actuels au FC/Backpack)
    - Start WiFi (démarre immédiatement le mode WiFi)
    - Enter Binding Mode (dit au TX de commencer à envoyer des messages de binding)

    ### Onglet Import/Export {#importexport-tab}

    Cet onglet vous permet d'exporter ou d'importer la configuration par modèle du module TX. Consultez [Model Config Matching](../software/model-config-match.md).

    <figure markdown>
    ![Onglet Import/Export](../assets/images/webui/import-export.png)
    </figure>

    ### Onglet WiFi {#wifi-tab}

    Cet onglet vous permet de changer la connectivité réseau WiFi de l'appareil et comment il se comportera quand il est en mode WiFi.

    <figure markdown>
    ![Onglet WiFi](../assets/images/webui/wifi.png)
    </figure>

    ### Onglet Update {#update-tab}

    L'onglet Update est où vous pouvez uploader le fichier de firmware que le ExpressLRS Configurator ou le ExpressLRS Web Flasher a préparé pour vous.

    <figure markdown>
    ![Onglet Update](../assets/images/webui/update.png)
    </figure>

    ### Hardware Layout {#hardware-layout}

    Cet onglet est réservé aux utilisateurs avancés uniquement. Il contient les assignations de broches matériel, les instructions de gestion d'alimentation et les définitions de capacités matériel. N'éditez aucun des paramètres ici à moins que vous ne sachiez ce que vous faites ou qu'on vous l'ait indiqué.

    !!! warning AVERTISSEMENT
        N'éditez PAS les paramètres ici si vous ne savez pas à quoi ils servent ou quelles implications ils ont sur votre matériel. Définir le niveau de puissance max à 2W ne fera pas fonctionner votre récepteur sans PA à 2W. Cela peut sembler être en 2W mais cela ne fonctionnera pas à 2W.

    <figure markdown>
    ![Onglet HW Layout](../assets/images/webui/hardware.png)
    </figure>

    ### Continuous Wave {#continuous-wave}

    Cet onglet est réservé aux utilisateurs avancés uniquement. Ceci permet à un utilisateur de mettre la puce RF dans un mode où elle émet une onde continue à la fréquence centrale pour laquelle le module est fait. Cela peut aider à déterminer s'il y a un décalage de fréquence ou une déviation par rapport à la fréquence idéale. Consultez [Erreur de fréquence de cristal](../hardware/crystal-frequency-error.md).

    <figure markdown>
    ![Onde cont.](../assets/images/webui/continuouswave.png)
    </figure>

    ### LR1121 Firmware {#lr1121-firmware}

    Cet onglet est réservé aux utilisateurs avancés uniquement. Ceci permet à un utilisateur de flasher manuellement la puce RF Semtech LR1121 utilisée sur le matériel double bande. ExpressLRS peut aussi le faire automatiquement au besoin.

    !!! warning AVERTISSEMENT
        Ne flashsez PAS le chipset RF LR1121 sans recherche ou connaissance préalable. Flasher le firmware incorrect ou incompatible rendra votre appareil inutilisable et pourra nécessiter un reflashage via une connexion série ou la ré-upload du firmware correct du chipset RF.

    <figure markdown>
    ![Fw LR1121](../assets/images/webui/lr1121fw.png)
    </figure>

=== "ExpressLRS 3.0+ Web UI"
    ## ExpressLRS 3.0 Web UI {#expresslrs-30-web-ui}

    ### La bannière {#the-banner}

    <figure markdown>
        ![Bannière de l'interface Web](../assets/images/web-banner.png)
        <figcaption>Bannière de l'interface Web ExpressLRS </figcaption>
    </figure>

    ### L'onglet Options {#the-options-tab}

    Cet onglet permet aux utilisateurs de changer les options de firmware sans reflasher leurs appareils. Il permet aussi l'import et l'export de la configuration d'un appareil à l'autre, utile pour configurer du matériel de secours.

    Options communes aux récepteurs et aux modules TX :

    - Binding Phrase : Saisissez votre Binding Phrase ici si vous voulez la mettre à jour depuis le paramètre d'usine ou depuis un paramètre flashé antérieur.

        !!! abstract "C'est vide !"
            Ce champ ne stocke pas la Binding Phrase en texte clair. Si le champ vous apparaît vide, comme illustré, ne vous inquiétez pas. Le champ suivant, UID, a l'information.

    - UID : Au fur et à mesure que vous saisissez votre Binding Phrase dans le champ ci-dessus, ce champ en lecture seule se mettra à jour avec la traduction UID. C'est ce qui est réellement sauvegardé dans votre appareil.

    - Regulatory Domain : Ceci s'applique uniquement au système 900MHz. Ce champ permet aux utilisateurs de changer le domaine réglementaire de leur appareil.

        !!! abstract "Et pour le 2.4GHz ?"
            Le paramètre de domaine réglementaire EU_CE est une option de compilation et le code LBT doit être intégré pour qu'il fonctionne correctement.
    
    - WiFi "Auto On" Interval (en secondes) : Ce champ vous permet de changer la rapidité à laquelle le WiFi s'active automatiquement quand l'appareil est alimenté et qu'il ne reçoit pas de signal CRSF valide (pour les modules TX) ou de paquets de synchronisation (pour les récepteurs).

    === "Receiver Options"

        <figure markdown>
            ![Bannière de l'interface Web](../assets/images/web-options-rx.png)
            <figcaption>Onglet Options du récepteur ExpressLRS</figcaption>
        </figure>

        - UART Baud : Le débit baud auquel le récepteur enverra et recevra des signaux vers ou depuis un contrôleur de vol ou un autre appareil connecté en série. Dans des circonstances normales, ce paramètre devrait être laissé au débit par défaut de 420000 baud.
        - Exception : Si vous exécutez le firmware KISS/Kiss Ultra, définissez le débit baud UART du récepteur à 400000, car KISS utilise ce débit baud pour le CRSF.

        - Invert TX Pin : Ce paramètre devrait aussi être laissé désactivé ou décoché dans des circonstances normales. Il inverse le signal CRSF sortant de la broche TX du récepteur.
        - Les récepteurs qui seront connectés à un pad SBUS sur des contrôleurs de vol sans pads RX non-inverseurs supplémentaires devraient activer ce paramètre. De plus, la commande `set serialrx_inverted = on` sera nécessaire dans la configuration du contrôleur de vol.

        - Lock on First Connection : Ce paramètre accélère la reconnexion d'un récepteur et d'un module TX si vous ne changez jamais votre mode RF/débit de paquets.

    === "TX Module Options"

        <figure markdown>
            ![Bannière de l'interface Web](../assets/images/web-options-tx.png)
            <figcaption>Onglet Options du module TX ExpressLRS</figcaption>
        </figure>

        - TLM Report Interval : Ce paramètre contrôle la fréquence à laquelle les paquets de télémétrie sont renvoyés à la radio. 240LU est le paramètre par défaut et est déjà rapide pour EdgeTX ou OpenTX.

        - UART Inverted : Gardez ceci activé ou coché si vous utilisez votre module TX sur une radio OpenTX ou EdgeTX. Les broches S.Port dans les baies de modules externes sont des broches bidirectionnelles inverseuses.

        - Fan Runtime (en secondes) : Ce paramètre contrôle pendant combien de temps le ventilateur sur le module TX continuera de tourner même après que la puissance de transmission actuelle du module soit déjà inférieure au paramètre Fan Threshold du script Lua.

    ### L'onglet WiFi {#the-wifi-tab}

    <figure markdown>
    ![Bannière de l'interface Web](../assets/images/web-homenetwork.png)
    <figcaption>Onglet WiFi de l'interface Web ExpressLRS</figcaption>
    </figure>

    ### L'onglet Model {#the-model-tab}

    <figure markdown>
    ![Bannière de l'interface Web](../assets/images/web-rxmodel.png)
    <figcaption>Onglet Model de l'interface Web du récepteur ExpressLRS</figcaption>
    </figure>

    <figure markdown>
    ![Bannière de l'interface Web](../assets/images/web-pwmoutput.png)
    <figcaption>Paramètres de sortie de l'interface Web du récepteur PWM ExpressLRS</figcaption>
    </figure>

    ### L'onglet Buttons {#the-buttons-tab}

    Cette section est disponible pour les modules TX externes avec deux boutons Mode :

    - the RadioMaster Ranger
    - the RadioMaster Bandit
    - the RadioMaster Nomad
    - the BetaFPV Super G

    <figure markdown>
    ![Bannière de l'interface Web](../assets/images/web-buttonsTX.png)
    <figcaption>Onglet Buttons du module TX ExpressLRS</figcaption>
    </figure>

    Les actions qui peuvent être effectuées sont :

    - None (le bouton ne fait rien ; utile si un utilisateur ne veut qu'une seule action sur le bouton)
    - Increase Power (incrémente la puissance de sortie d'un cran, p. ex. 25 -> 50mW, 50 -> 100mW etc)
    - Go to VTX Band Menu (saute directement au menu sur l'écran TFT/OLED, si présent)
    - Go to VTX Channel Menu (saute directement au menu sur l'écran TFT/OLED, si présent)
    - Send VTX Settings (envoie les paramètres VTX admin actuels au FC/Backpack)
    - Start WiFi (démarre immédiatement le mode WiFi)
    - Enter Binding Mode (dit au TX de commencer à envoyer des messages de binding)

    ### L'onglet Update {#the-update-tab}

    === "Receiver Update Tab"
        <figure markdown>
        ![Bannière de l'interface Web](../assets/images/web-update-rx.png)
        <figcaption>Onglet Update du récepteur ExpressLRS</figcaption>
        </figure>

    === "TX Module Update Tab"
        <figure markdown>
        ![Bannière de l'interface Web](../assets/images/web-update-tx.png)
        <figcaption>Onglet Update du module TX ExpressLRS</figcaption>
        </figure>

[Lua Script]: ../assets/images/lua1.jpg
[Lua Running]: ../assets/images/lua/config-bw.png
[Lua WiFi]: ../assets/images/lua/wifi-bw.png
[Lua WiFi RX]: ../assets/images/lua/wifi-bw-rx.png
