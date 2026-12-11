---
template: main.html
description: Connaissez la version du firmware de votre récepteur ExpressLRS.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Pourquoi devez-vous connaître la version du firmware ? {#why-do-you-have-to-know-the-firmware-version}

Connaître la version du firmware ExpressLRS actuellement dans vos appareils déterminera s'il est nécessaire de mettre à jour vers une version plus récente ou si vous pouvez simplement binder vos appareils ensemble sans mise à jour. Pour les nouveaux dans le loisir, ou pour ceux qui commencent tout juste avec ExpressLRS, flasher un nouvel appareil peut être un peu intimidant.

Il est tout de même recommandé de mettre à jour votre équipement vers la dernière version du firmware pour être sûr d'avoir tous les correctifs de bugs et les dernières fonctionnalités.

## Version du firmware du récepteur {#receiver-firmware-version}

=== "via Web UI"

    1. Mettez votre récepteur en mode WiFi.

        === "using Auto WiFi mode"

            1. Allumez votre récepteur.
                            
                - Si vous devez brancher une LiPo pour allumer votre récepteur :

                    - assurez-vous d'avoir déjà vérifié le câblage de l'étape précédente.
                    - assurez-vous de faire circuler de l'air sur votre émetteur vidéo (VTX). Vous pouvez aussi le débrancher temporairement du contrôleur de vol.

                - S'il est déjà alimenté et connecté, ou en sync avec un module TX, éteignez d'abord la radiocommande et le module TX, puis redémarrez (éteignez, puis rallumez) le récepteur.

            2. Laissez-le au moins 60s et la LED passera soit à un pattern Rapid Blinking, soit à un pattern de LED Green Breathing (pour les récepteurs utilisant une LED RGB), indiquant qu'il est maintenant en WiFi Mode.

                - Le paramètre Auto WiFi On Interval contrôle combien de temps l'appareil attendra pour initier le mode WiFi quand il est alimenté et qu'il ne reçoit pas de paquets CRSF valides.

                <figure markdown>
                ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                </figure>

        === "using the ExpressLRS Lua Script" 

            !!! Note
                Cette méthode ne fonctionne que si votre récepteur est déjà synchronisé et bindé avec votre module TX.

            1. Appuyez sur la touche ++"SYS"++ de votre radio.
                - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
                - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
            2. Vous êtes maintenant dans le menu Outils où les scripts Lua peuvent être trouvés. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.
                - Si le script est introuvable, téléchargez-le depuis [cette page](../transmitters/lua-howto.md) et enregistrez-le dans le dossier Scripts/Tools/ de la carte SD de votre radio.
            3. Appuyez sur ++enter++ pour le charger.
            
                <figure markdown >
                ![Lua Running]
                </figure> 

                - Si le script est bloqué sur un écran "Loading...", revenez à la page [Préparation de la radiocommande](../transmitters/tx-prep.md) et assurez-vous d'avoir configuré votre radio correctement pour l'utilisation d'ExpressLRS.
            4. Faites défiler vers le bas et sélectionnez `Wifi Connectivity` et appuyez sur ++enter++.
            5. Sélectionnez `Enable RX WiFi` et appuyez sur ++enter++.
            
                <figure markdown>
                ![Lua WiFi]
                </figure>
            
            6. La LED du récepteur passera soit à un pattern Rapid Blinking, soit à un pattern de LED Green Breathing (pour les récepteurs utilisant une LED RGB), indiquant qu'il est maintenant en WiFi Mode.

                <figure markdown>
                ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                </figure>

    2. Scannez pour l'Access Point `ExpressLRS RX`. 
        ![WiFi Hotspot]{ align=right }

        - Si votre récepteur a été flashé précédemment avec le SSID et le mot de passe de votre WiFi domestique, et qu'il est capable de se connecter à ce réseau WiFi, alors l'Access Point n'apparaîtra pas.
        - `expresslrs` est le mot de passe pour cet Access Point.

        ??? question "Où est l'Access Point ? (cliquez/tapez pour développer)"
            Si vous ne trouvez pas l'Access Point, assurez-vous que l'appareil que vous utilisez est capable de se connecter à des réseaux WiFi 2.4GHz. Essayez aussi de rapprocher les appareils.
                
            Si vous ne trouvez toujours pas l'Access Point, il est probable que vous l'avez configuré avec votre SSID et mot de passe WiFi avant, et qu'il s'est connecté à votre réseau WiFi.

        <br clear="right" />

    3. Chargez l'interface Web sur votre navigateur en utilisant ces adresses :
        - http://10.0.0.1/ - Si vous vous êtes connecté à l'Access Point `ExpressLRS RX`
            
            !!! Note
                Cette adresse IP est aussi souvent utilisée par certains routeurs. Les ordinateurs avec une connexion ethernet à leurs routeurs constateront que cette page ne charge pas l'interface Web ExpressLRS et charge à la place les tableaux de bord de configuration de leur routeur ou modem FAI.

                Nous recommandons de vous déconnecter du réseau d'abord ou d'essayer un appareil différent à la place, p. ex. smartphone ou tablette.
        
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

    4. La bannière du Web UI devrait vous indiquer la version du firmware flashée dans votre récepteur.

        <figure markdown>
        ![Bannière de l'interface Web](../../assets/images/web-banner-rx.png)
        <figcaption>Bannière de l'interface Web ExpressLRS </figcaption>
        </figure>

=== "via Lua Script"

    !!! Note
        Cette méthode ne fonctionne que si votre récepteur est déjà synchronisé et bindé avec votre module TX.

    1. Appuyez sur la touche ++"SYS"++ de votre radio.

        - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
        - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.

    2. Vous êtes maintenant dans le menu Outils où les scripts Lua peuvent être trouvés. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.

        - Si le script est introuvable, téléchargez-le depuis [cette page](../transmitters/lua-howto.md) et enregistrez-le dans le dossier Scripts/Tools/ de la carte SD de votre radio.

    3. Appuyez sur la touche ++enter++ pour activer le script.

        <figure markdown >
        ![Lua Running]
        </figure> 

        - Si le script est bloqué sur un écran "Loading...", revenez à la page [Préparation de la radiocommande](../transmitters/tx-prep.md) et assurez-vous d'avoir configuré votre radio correctement pour l'utilisation d'ExpressLRS.

    4. Faites défiler jusqu'en bas de la page et sélectionnez `Other Devices`.

    5. Appuyez sur la touche ++enter++ pour ouvrir le dossier.

    6. Sélectionnez le périphérique récepteur et appuyez sur ++enter++ pour interroger ses paramètres.

    7. L'image ci-dessous montre les informations de version du firmware du récepteur.
        - Montre que le récepteur Happymodel EP a la version de firmware 3.2.1 avec le hash Git 8dbbdb.

        <figure markdown>
        ![Info version RX ExpressLRS couleur](../../assets/images/LuaColor-RXversion_info.jpg)
        <figcaption>Ligne de version du récepteur sur radio à écran couleur</figcaption>
        </figure>

<hr />

Une fois que vous avez déterminé la version du firmware actuellement flashée dans votre récepteur, vous pouvez maintenant décider de l'utiliser telle quelle ou de mettre à jour vers la dernière version.

!!! Info "Schéma de versionnage"
    Le schéma de versionnage du firmware ExpressLRS est basé sur le [schéma de versionnage sémantique](https://semver.org/).

    Une version est définie ou formatée comme "Majeur.Mineur.Correctif"

        - majeur = nouvelle fonctionnalité majeure et/ou changements incompatibles
        - mineur = fonctions mineures ou améliorations et/ou nouveaux targets
        - correctif = corrections de bugs
    
    Ce premier nombre dans la chaîne de version devrait correspondre entre un module TX et un récepteur.
    Examples:

    - un récepteur avec une chaîne de version 3.1.2 se synchronisera et fonctionnera avec un module TX avec la version de firmware 3.0.1
    - un récepteur avec une chaîne de version 3.2.0 ne se synchronisera PAS et ne se bindera pas avec un module TX avec la version de firmware 2.4.0


Pour la dernière version de firmware ExpressLRS, consultez la [page Releases sur Git Hub](https://github.com/ExpressLRS/ExpressLRS/releases)

## Je connais la version. Et maintenant ? {#i-know-the-version-what-now}

=== "I have an old version"

    Voir la [page suivante](../receivers/updating.md) pour la procédure de mise à jour typique, ou développez la section `Updating Receivers` du menu à gauche montrée ci-dessous.

    <figure markdown>
    ![Menu Updating Receivers](../../assets/images/menusectionUpdatingReceivers.png)
    </figure>

    Vous pouvez aussi utiliser la barre de recherche en haut de cette page pour chercher le guide de mise à jour/flashage spécifique à votre récepteur.

=== "I have a recent one"

    Voir la [Procédure de binding](../binding.md) pour synchroniser votre récepteur avec votre module TX.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[WiFi Hotspot]: ../../assets/images/WifiHotspot.png
