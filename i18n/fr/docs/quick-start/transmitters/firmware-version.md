---
template: main.html
description: Connaissez la version du firmware de votre module TX ExpressLRS.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Pourquoi devez-vous connaître la version du firmware ? {#why-do-you-have-to-know-the-firmware-version}

Connaître la version du firmware ExpressLRS actuellement dans vos appareils déterminera s'il est nécessaire de mettre à jour vers une version plus récente ou si vous pouvez simplement binder vos appareils ensemble sans mise à jour. Pour les nouveaux dans le loisir, ou pour ceux qui commencent tout juste avec ExpressLRS, flasher un nouvel appareil peut être un peu intimidant. 

Il est tout de même recommandé de mettre à jour votre équipement vers la dernière version de firmware pour vous assurer d'avoir tous les correctifs de bugs et les dernières fonctions.

## Version du firmware du module d'émission {#transmitter-module-firmware-version}
Il y a trois méthodes pour déterminer quelle version de firmware vous avez actuellement sur votre module d'émission

=== "via Lua Script"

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

    4. Faites défiler jusqu'en bas de la page et vous devriez voir la version actuelle flashée dans votre module TX.
        - Montre que les deux ont la version de firmware 3.2.1 avec le hash Git 8dbbdb.

        <figure markdown>
        ![Info version ExpressLRS couleur](../../assets/images/LuaColor-version_info.jpg)
        <figcaption>Ligne de version du script Lua ExpressLRS sur écrans couleur</figcaption>
        </figure>

        <figure markdown>
        ![Info version ExpressLRS N&B](../../assets/images/LuaBW-version_info.jpg)
        <figcaption>Ligne de version du script Lua ExpressLRS sur écrans monochromes</figcaption>
        </figure>

=== "via OLED Screen"

    Si votre module TX externe est équipé d'un écran, l'écran d'accueil devrait afficher les différents paramètres actuellement configurés sur le module. Cela affichera aussi la version de firmware actuelle flashée dans le module.

    <figure markdown>
    ![Info version ExpressLRS couleur](../../assets/images/OLED-version_info.jpg)
    <figcaption>Ligne de version de l'écran OLED</figcaption>
    </figure>

=== "via Web UI"

    1. Mettez votre module en mode WiFi.

        === "using the ExpressLRS Lua Script" 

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
            5. Sélectionnez `Enable WiFi` et appuyez sur ++enter++.
            
                <figure markdown>
                ![Lua WiFi]
                </figure>
            
            6. L'écran `WiFi Running` apparaîtra. Votre module TX est maintenant en mode WiFi.
                - Si le script s'est arrêté et affiche une Syntax Error, ne vous inquiétez pas. Le module est toujours en mode WiFi. La Syntax Error pourrait être parce que vous êtes sur une radio plus ancienne, un firmware EdgeTX/OpenTX plus ancien ou les deux. Cela pourrait aussi être dû au fait que votre module TX est sur une version de firmware antérieure et que vous utilisez un script Lua plus récent.

        === "using Auto WiFi mode"

            1. Avec votre module TX déconnecté de la baie de module de votre radio, alimentez-le soit via une source d'alimentation externe (2S) soit en branchant un câble USB dans son port USB.
            2. Laissez-le au moins 60s et la LED RGB passera à un motif de LED verte respirante indiquant qu'il est maintenant en mode WiFi.
                - Le paramètre Auto WiFi On Interval contrôle combien de temps l'appareil attendra pour initier le mode WiFi quand il est alimenté et qu'il ne reçoit pas de paquets CRSF valides.
                - Les modules TX avec un écran OLED afficheront aussi un message pour indiquer qu'il est en mode WiFi.

    2. Scannez pour l'Access Point `ExpressLRS TX`.
        ![WiFi Hotspot]{ align=right }

        - Si votre module TX a été précédemment flashé avec votre SSID et mot de passe WiFi domestique, et qu'il est capable de se connecter à ce réseau WiFi, alors l'Access Point n'apparaîtra pas.
        - `expresslrs` est le mot de passe pour cet Access Point.

        ??? question "Où est l'Access Point ? (cliquez/tapez pour développer)"
            Si vous ne trouvez pas l'Access Point, assurez-vous que l'appareil que vous utilisez est capable de se connecter à des réseaux WiFi 2.4GHz. Essayez aussi de rapprocher les appareils.
                
            Si vous ne trouvez toujours pas l'Access Point, il est probable que vous l'avez configuré avec votre SSID et mot de passe WiFi avant, et qu'il s'est connecté à votre réseau WiFi.

        <br clear="right" />

    3. Chargez l'interface Web sur votre navigateur en utilisant ces adresses :
        - http://10.0.0.1/ - Si vous vous êtes connecté à l'Access Point `ExpressLRS TX`
            
            !!! Note
                Cette adresse IP est aussi souvent utilisée par certains routeurs. Les ordinateurs avec une connexion ethernet à leurs routeurs constateront que cette page ne charge pas l'interface Web ExpressLRS et charge à la place les tableaux de bord de configuration de leur routeur ou modem FAI.

                Nous recommandons de vous déconnecter du réseau d'abord ou d'essayer un appareil différent à la place, p. ex. smartphone ou tablette.
        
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

    4. La bannière de l'interface Web devrait vous indiquer la version de firmware flashée dans votre module TX.

        <figure markdown>
        ![Bannière de l'interface Web](../../assets/images/web-banner.png)
        <figcaption>Bannière de l'interface Web ExpressLRS </figcaption>
        </figure>

<hr />

Une fois que vous avez déterminé la version de firmware actuellement flashée dans votre module d'émission, vous pouvez maintenant décider de continuer à l'utiliser telle quelle ou de mettre à jour vers la dernière version.

!!! Info "Schéma de versionnage"
    Le schéma de versionnage du firmware ExpressLRS est basé sur le [schéma de versionnage sémantique](https://semver.org/).

    Une version est définie ou formatée comme "Majeur.Mineur.Correctif"

        - majeur = nouvelle fonctionnalité majeure et/ou changements incompatibles
        - mineur = fonctions mineures ou améliorations et/ou nouveaux targets
        - correctif = corrections de bugs
    
    Ce premier nombre dans la chaîne de version devrait correspondre entre un module TX et un récepteur.
    Examples:

    - un module TX avec une chaîne de version de 3.1.2 se synchronisera et fonctionnera avec un récepteur avec la version de firmware 3.0.1
    - un module TX avec une chaîne de version de 3.2.0 ne se synchronisera PAS ni ne se bindera avec un récepteur avec la version de firmware 2.4.0


Pour la dernière version de firmware ExpressLRS, consultez la [page Releases sur Git Hub](https://github.com/ExpressLRS/ExpressLRS/releases)

## Je connais la version. Et maintenant ? {#i-know-the-version-what-now}

=== "I have an old version"

    Consultez la [page suivante](../transmitters/updating.md) pour la procédure de mise à jour typique ou développez la section `Updating Transmitters` du menu à gauche comme illustré ci-dessous.

    <figure markdown>
    ![Menu Updating Transmitters](../../assets/images/menusectionUpdatingTransmitters.png)
    </figure>

    Vous pouvez aussi utiliser la barre de recherche en haut de cette page pour chercher le guide de mise à jour/flashage spécifique pour votre module TX.

=== "I have a recent one"

    Consultez la [procédure de binding](../binding.md) pour synchroniser votre module TX avec votre récepteur.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw.png
[WiFi Hotspot]: ../../assets/images/WifiHotspotTX.png
