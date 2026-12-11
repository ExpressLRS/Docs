---
template: main.html
description: Guide de flashage des variantes de récepteurs NamimnoRC Flash 2.4GHz (ESP et STM32).
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! danger Avis important
    S'il s'agit de la première fois que vous flashez/mettez à jour votre récepteur ou que vous le mettez à jour depuis un firmware 2.x précédent via WiFi, assurez-vous d'abord qu'il a la version 2.5.2. Une fois le 2.5.2 flashé, vous pourrez ensuite le mettre à jour vers la 3.x via WiFi.

    Si vous le flashez directement en 3.x et que la popup "Not Enough Space" apparaît pendant le flashage via WiFi, flashez d'abord le récepteur en 2.5.2, puis flashez-le en 3.x.

    Si le firmware du récepteur est déjà en 3.x et que vous obtenez toujours l'erreur "Not Enough Space" lors du flashage via WiFi, assurez-vous de sélectionner la bonne méthode dans le Configurator (via WiFi dans ce cas). Consultez les étapes détaillées ci-dessous.

    Vous pouvez mettre à jour directement vers la 3.x via Passthrough ou via UART.

    Le Repartitioner est pour le **TX uniquement**.

## Vérifiez votre target {#check-your-target}

Il y a plus de RX basés sur `ESP8285` sur le marché en raison de la pénurie massive de puces `STM32`. Ceux-ci supportent la mise à jour via WiFi, et peuvent être facilement distingués avec quelques astuces. La façon la plus simple de le savoir est que si, à l'arrière du RX (le côté sans l'antenne U.fl/SMD), il y a un grand composant blanc avec l'étiquette **RainSun** (illustré ci-dessous). Si ce n'est pas là, vous avez un target basé STM32, si c'est le cas vous avez un target `_ESP_`, et pouvez mettre à jour en utilisant WiFi !

<figure markdown>
![RainSun Antenna](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/antenna.jpg){ width=30% }
<figcaption>RainSun Antenna</figcaption>
</figure>

!!! Note
    Les nouvelles versions du récepteur ont aussi l'antenne WiFi PCB, et n'ont pas l'antenne SMD RainSun mentionnée ci-dessus. Celles-ci utiliseront le même Target basé ESP, pas le target basé STM.

## Câblage de votre récepteur {#wiring-up-your-receiver}

!!! attention "Note"
    Il existe des contrôleurs de vol qui tirent les pads RX vers `LOW`, ce qui mettra involontairement les récepteurs basés ESP en `Bootloader Mode`. Une LED fixe sur ces récepteurs même avec le Module TX éteint est un signe qu'ils sont en Bootloader Mode. Si c'est le cas, rebranchez le récepteur sur un autre UART.

<figure markdown>
![NamimnoRC Flash](../../assets/images/Pinout-Flash.png){ width=80% }
<figcaption>Flash v1; ESP-based</figcaption>
![NamimnoRC Flash V2 SMD](../../assets/images/Namimno-Flash-RX-V2_S.png){ width=80% }
<figcaption>Flash V2 SMD; ESP-based</figcaption>
![NamimnoRC Flash V2 T](../../assets/images/Namimno-Flash-RX-V2_T.png){ width=80% }
<figcaption>Flash V2 T-Dipole; ESP-based</figcaption>
![NamimnoRC Flash V2 Diversity](../../assets/images/Namimno-Flash-RX-V2_D.png){ width=80% }
<figcaption>Flash V2 Diversity; ESP-based</figcaption>
</figure>

Les images ci-dessus montrent les broches du récepteur et leurs connexions. Comme nous avons affaire à une connexion UART, le RX du récepteur va vers un pad TX du FC, et le TX du récepteur va vers un pad RX non inversé du FC.

Consultez la page [Câblage du récepteur][Receiver Wiring] pour un guide plus approfondi et des procédures de dépannage. Certaines des procédures de mise à jour ci-dessous ne fonctionneront pas si votre récepteur n'est pas câblé correctement et ne se comporte pas correctement.

## Configuration de votre contrôleur de vol {#configuring-your-flight-controller}

Pour bien configurer votre contrôleur de vol, veuillez suivre la [page Configure FC](configuring-fc.md). Ces paramètres s'appliquent à INAV, Betaflight et aux autres logiciels de contrôleur de vol.

L'onglet Ports doit être configuré de sorte que le Serial RX soit sur l'UART où vous avez soudé le récepteur.

Le protocole du récepteur est `CRSF` avec `serialrx_inverted = off` et `serialrx_halfduplex = off`.

Les étapes suivantes ne pourront pas progresser correctement et vous aurez des problèmes plus tard si l'un de ces paramètres est défini différemment. Une fois votre logiciel de contrôleur de vol configuré, fermez son Configurator et débranchez/rebranchez le câble USB du FC ou de votre ordinateur pour rafraîchir la connexion et vous vous assurancez que le port n'est pas occupé.

Certaines des procédures suivantes ne fonctionneront pas, en particulier la méthode via Passthrough ; ou votre récepteur ne sera pas entièrement fonctionnel, si ces paramètres sont incorrects.

## Mise à jour du firmware de votre récepteur (ESP-based) {#updating-your-receiver-firmware-esp-based}

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough.png)
    </figure>

    1. Assurez-vous que le [câblage du récepteur][Receiver Wiring] est correct et que votre contrôleur de vol est [configuré][Configured].

        !!! Warning Étape importante !
            Il s'agit d'une étape importante pour garantir le succès de la mise à jour. Si ce n'est pas fait, retournez aux pages concernées.

        - Déconnectez et fermez votre application Configurator de FC (Betaflight Configurator, INAV Configurator, etc.).
        - Coupez puis rétablissez l'alimentation du contrôleur de vol.
            - Si vous avez branché une LiPo, débranchez-la.
            - Débranchez/rebranchez le câble USB de votre contrôleur de vol ou de votre ordinateur.
            - Branchez une LiPo si votre récepteur **ne s'allume pas** avec seulement l'USB connecté au contrôleur de vol. Assurez-vous de faire circuler de l'air sur votre émetteur vidéo (VTX) pour le maintenir au frais. Vous pouvez aussi débrancher temporairement le VTX du contrôleur de vol.

    2. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

        <br clear="right" />
    3. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device:
            - `NamimnoRC Flash ESP 2.4GHz RX`
            - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

    4. Définissez la méthode de flashage sur `BetaflightPassthrough`

        <figure markdown>
        ![via Passthrough](../../assets/images/Method_RX_Passthrough.png)
        </figure>

    5. Définissez les [options de firmware][firmware options] pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
        - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
    6. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    7. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    8. La LED du récepteur devrait revenir au pattern de LED Slow Blinking après quelques secondes.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>


=== "via UART"

    <figure markdown>
    ![via UART](../../assets/images/Method_RX_UART.png)
    </figure>

    1. Connectez votre récepteur à votre adaptateur UART comme illustré sur l.image ci-dessous.

        <figure markdown>
        ![Câblage FTDI](../../assets/images/FTDIConn.png)
        </figure>

        - OUI, vous aurez besoin de déconnecter votre récepteur de votre contrôleur de vol et de le connecter à un adaptateur UART/FTDI.

    2. Si votre récepteur a des Boot Pads au lieu d'un Boot Button, soudez les Boot Pads ensemble ou connectez-les à la masse (Ground). Si votre récepteur a un Boot Button, localisez-le puis appuyez dessus et maintenez-le enfoncé.

    3. Branchez votre adaptateur UART dans un port USB de votre ordinateur.
        - La LED du récepteur devrait s'allumer en fixe (Solid). Si elle clignote, répétez l'étape précédente.
        - Une fois que la LED du récepteur est allumée en fixe (Solid), relâchez/dépressez le bouton du récepteur s'il en a un.

        ??? Warning La LED du récepteur est déjà fixe (cliquez/tapez pour développer)
            Si la LED du récepteur est devenue fixe suite à une mise à jour échouée, et que vous reflashhez via cette méthode, vous devez toujours faire l'étape précédente : mettre manuellement le récepteur en Bootloader Mode. Cela assure que le récepteur est bien dans un état Bootloader plutôt que dans une boucle de démarrage aléatoire.
        
    4. Déterminez si votre adaptateur UART est détecté correctement en tant que périphérique USB-to-UART.

        ![CP210x]{ align=right }

        - Les utilisateurs Windows peuvent vérifier via le Gestionnaire de périphériques, dans le groupement de périphériques Ports.
        - Des pilotes seront nécessaires si l'adaptateur UART n'est pas détecté correctement. Ceci est indiqué par un triangle d'avertissement jaune :material-alert-outline: dans le Gestionnaire de périphériques.
        - Les puces d'adaptateurs USB-to-UART courantes incluent : [CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers?tab=downloads), [FTDI FT232](https://ftdichip.com/drivers/vcp-drivers/), [CH340](https://sparks.gogo.co.nz/ch340.html) et le [CH9102](https://sparks.gogo.co.nz/ch340.html) (pages de téléchargement des pilotes liées).

        <br clear="right" />

    5. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

        <br clear="right" />
    6. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device:
            - `NamimnoRC Flash ESP 2.4GHz RX`
            - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

    7. Définissez la méthode de flashage sur `UART`

        <figure markdown>
        ![via UART](../../assets/images/Method_RX_UART.png)
        </figure>

    8. Définissez les [options de firmware][firmware options] pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
        - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
    9. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    11. Si votre récepteur a un boot pad au lieu d'un boot button, assurez-vous de le déconnecter de la masse ou de retirer le pont de soudure que vous avez réalisé à l'étape 2.

    12. La LED du récepteur devrait revenir au pattern de LED Slow Blinking après quelques secondes.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>

=== "via WiFi"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_RX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "Attention!"
            Cette option n'est possible que si vous n'avez pas préalablement flashé ou configuré votre récepteur avec le SSID et le mot de passe de votre WiFi domicile, ou s'il est incapable de se connecter à ce réseau WiFi parce que le routeur est éteint ou inaccessible.

        1. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
            ![Configurator Release]{ align=right }

            - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
            - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

            <br clear="right" />

        2. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.
            
            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        3. Définissez la méthode de flashage sur `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Définissez les [options de firmware][firmware options] pour votre appareil.
            - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
            - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
            - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
        5. Cliquez sur le bouton ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Une fois le processus de build terminé, une fenêtre de dossier Temp contenant vos binaires de firmware devrait apparaître.

            ![Temp RX]{ align=right }

            - Ne fermez pas ce dossier Temp parce que c'est là que vous prendrez votre firmware dans les étapes ultérieures. Si vous prévoyez d'utiliser votre téléphone ou tablette pour uploader le fichier de firmware plus tard, copiez le fichier de firmware dans votre appareil.

            !!! tip AVIS
                Avec la sortie d'ExpressLRS 3.3.0 et d'ExpressLRS Configurator 1.6.0, un seul fichier apparaîtra. Le fichier sera au format gzip (`firmware.bin.gz`). Utilisez ce fichier tel quel, sans l'extraire ni le dézipper.

            <br clear="right" />
            
        7. Mettez votre récepteur en mode WiFi.

            === "using Auto WiFi mode"

                1. Allumez votre récepteur.
                            
                    - Si vous devez brancher une LiPo pour allumer votre récepteur :

                        - assurez-vous d'avoir déjà vérifié le câblage depuis l'étape [Câblage du récepteur][Receiver Wiring].
                        - assurez-vous de faire circuler de l'air sur votre émetteur vidéo (VTX). Vous pouvez aussi le débrancher temporairement du contrôleur de vol.

                    - S'il est déjà alimenté et connecté ou synchronisé avec un module TX, éteignez d'abord la radiocommande et le module TX, puis faites un power-cycle (éteignez, puis rallumez) au récepteur.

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

            ??? Warning Mon récepteur a une LED fixe et n'entre pas en WiFi Mode ! (cliquez/tapez pour développer)
                Revenez à l'étape [Câblage du récepteur][Receiver Wiring].
                
                Si vous avez précédemment tenté de mettre à jour votre récepteur, il y a une possibilité qu'il ait été soft-bricked. Suivez la procédure [Unbricking][Unbricking] pour le récupérer.

        8. À l'aide d'un appareil capable WiFi tel que votre smartphone ou ordinateur portable, cherchez le Point d'Accès `ExpressLRS RX`. Connectez-vous à ce Point d'Accès.

            ![WiFi Hotspot](../../assets/images/WifiHotspot.png){ align=right }

            - Si votre récepteur est flashé ou configuré avec le SSID et le mot de passe de votre WiFi domicile, et peut se connecter à ce réseau WiFi, alors le Point d'Accès n'apparaîtra pas.
            - `expresslrs` est le mot de passe pour cet Access Point.

            ??? question "Où est l'Access Point ? (cliquez/tapez pour développer)"
                Si vous ne trouvez pas l'Access Point, assurez-vous que l'appareil que vous utilisez est capable de se connecter à des réseaux WiFi 2.4GHz. Essayez aussi de rapprocher les appareils.

                Si vous ne trouvez toujours pas l'Access Point, il est probable que vous l'avez configuré avec votre SSID et mot de passe WiFi avant, et qu'il s'est connecté à votre réseau WiFi.

            <br clear="right" />

        9. Une fois connecté au Point d'Accès `ExpressLRS RX`, ouvrez une fenêtre de navigateur et tapez l'adresse IP `10.0.0.1` dans la barre d'adresse puis appuyez sur ++enter++. L'interface Web ExpressLRS se chargera.
        10. Activez l'onglet `Update`.

            <figure markdown>
            ![Bannière de l'interface Web][Web UI Banner]
            </figure>

            - Si votre récepteur est encore sur une version de firmware antérieure, il n'y a pas d'onglet Update, et vous devrez plutôt faire défiler vers le bas pour trouver la section Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        11. Glissez-déposez le fichier de firmware depuis le dossier Temp dans le champ File Upload.
            - Vous pouvez aussi utiliser le bouton Browse ou Choose File et parcourir vous-même pour le fichier, surtout si vous l'avez copié/déplacé ailleurs à une étape antérieure.
        12. Cliquez sur le bouton ++"Update"++ pour démarrer la procédure de mise à jour.
        13. Attendez que le fichier de firmware soit uploadé et flashé dans votre appareil. Cela ne prend qu'une minute ou deux, et vous verrez le message popup de succès.

            <figure markdown>
            ![Success WiFi]
            </figure>

        14. La LED du récepteur devrait revenir au pattern de LED Slow Blinking après quelques secondes.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Manual Upload via Local WiFi"

        !!! Info "Attention!"
            Cette option n'est possible que si vous avez préalablement flashé ou configuré votre récepteur avec le SSID et le mot de passe de votre WiFi domicile et que l'appareil est capable de se connecter à ce réseau WiFi.

        1. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
            ![Configurator Release]{ align=right }

            - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
            - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

            <br clear="right" />
        2. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        3. Définissez la méthode de flashage sur `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Définissez les [options de firmware][firmware options] pour votre appareil.
            - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
            - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
            - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
        5. Cliquez sur le bouton ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Une fois le processus Build terminé, une fenêtre du dossier Temp devrait apparaître contenant vos binaires de firmware.
            ![Temp RX]{ align=right }

            - Ne fermez pas ce dossier Temp parce que c'est là que vous prendrez votre firmware dans les étapes ultérieures. Si vous prévoyez d'utiliser votre téléphone ou tablette pour uploader le fichier de firmware plus tard, copiez le fichier de firmware dans votre appareil.

            !!! tip AVIS
                Avec la sortie d'ExpressLRS 3.3.0 et d'ExpressLRS Configurator 1.6.0, un seul fichier apparaîtra. Le fichier sera au format gzip (`firmware.bin.gz`). Utilisez ce fichier tel quel, sans l'extraire ni le dézipper.

            <br clear="right" />

        7. Mettez votre récepteur en mode WiFi.

            === "using Auto WiFi mode"

                1. Allumez votre récepteur.
                            
                    - Si vous devez brancher une LiPo pour allumer votre récepteur :

                        - assurez-vous d'avoir déjà vérifié le câblage depuis l'étape [Câblage du récepteur][Receiver Wiring].
                        - assurez-vous de faire circuler de l'air sur votre émetteur vidéo (VTX). Vous pouvez aussi le débrancher temporairement du contrôleur de vol.

                    - S'il est déjà alimenté et connecté ou synchronisé avec un module TX, éteignez d'abord la radiocommande et le module TX, puis faites un power-cycle (éteignez, puis rallumez) au récepteur.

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

            ??? Warning Mon récepteur a une LED fixe et n'entre pas en WiFi Mode ! (cliquez/tapez pour développer)
                Revenez à l'étape [Câblage du récepteur][Receiver Wiring].
                
                Si vous avez précédemment tenté de mettre à jour votre récepteur, il y a une possibilité qu'il ait été soft-bricked. Suivez la procédure [Unbricking][Unbricking] pour le récupérer.

        8. Avec votre récepteur maintenant en WiFi Mode et ayant pu se connecter à votre réseau WiFi local, ouvrez une fenêtre de navigateur sur n'importe quel appareil capable WiFi également connecté au même réseau WiFi local. Tapez l'adresse http://elrs_rx.local dans la barre d'adresse de votre navigateur. L'interface Web ExpressLRS devrait se charger.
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

        9. Activez l'onglet `Update`.

            <figure markdown>
            ![Bannière de l'interface Web][Web UI Banner]
            </figure>

            - Si votre récepteur est encore sur une version de firmware antérieure, il n'y a pas d'onglet Update, et vous devrez plutôt faire défiler vers le bas pour trouver la section Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        10. Glissez-déposez le fichier de firmware depuis le dossier Temp dans le champ File Upload.
            - Vous pouvez aussi utiliser le bouton Browse ou Choose File et parcourir vous-même pour le fichier, surtout si vous l'avez copié/déplacé ailleurs à une étape antérieure.
        11. Cliquez sur le bouton ++"Update"++ pour démarrer la procédure de mise à jour.
        12. Attendez que le fichier de firmware soit uploadé et flashé dans votre appareil. Cela ne prend qu'une minute ou deux, et vous verrez le message popup de succès.

            <figure markdown>
            ![Success WiFi]
            </figure>

        13. La LED du récepteur devrait revenir au pattern de LED Slow Blinking après quelques secondes.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Auto Upload"

        !!! Info "Attention!"
            Cette option n'est possible que si vous avez préalablement flashé ou configuré votre récepteur avec le SSID et le mot de passe de votre WiFi domicile et que l'appareil est capable de se connecter à ce réseau WiFi.
            
            MDNS doit aussi fonctionner pour que votre navigateur puisse résoudre l'adresse http://elrs_rx.local et charger l'interface Web ExpressLRS depuis cette adresse.

        1. Mettez votre récepteur en mode WiFi.

            === "using Auto WiFi mode"

                1. Allumez votre récepteur.
                            
                    - Si vous devez brancher une LiPo pour allumer votre récepteur :

                        - assurez-vous d'avoir déjà vérifié le câblage depuis l'étape [Câblage du récepteur][Receiver Wiring].
                        - assurez-vous de faire circuler de l'air sur votre émetteur vidéo (VTX). Vous pouvez aussi le débrancher temporairement du contrôleur de vol.

                    - S'il est déjà alimenté et connecté ou synchronisé avec un module TX, éteignez d'abord la radiocommande et le module TX, puis faites un power-cycle (éteignez, puis rallumez) au récepteur.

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

            ??? Warning Mon récepteur a une LED fixe et n'entre pas en WiFi Mode ! (cliquez/tapez pour développer)
                Revenez à l'étape [Câblage du récepteur][Receiver Wiring].
                
                Si vous avez précédemment tenté de mettre à jour votre récepteur, il y a une possibilité qu'il ait été soft-bricked. Suivez la procédure [Unbricking][Unbricking] pour le récupérer.

        2. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
            ![Configurator Release]{ align=right }

            - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
            - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

            <br clear="right" />
        3. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        4. Définissez la méthode de flashage sur `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        5. Définissez les [options de firmware][firmware options] pour votre appareil.
            - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
            - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).
            - Identifiants du réseau WiFi local (Optionnel. Seront utilisés la prochaine fois que l'appareil passera en mode WiFi).
        6. Cliquez sur le bouton ++"Flash"++.

            <figure markdown>
            ![Flash]
            </figure>
        
        7. Attendez que l'upload se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

            <figure markdown>
            ![Journal de mise à jour WiFi](../../assets/images/WifiUpdateLog.png)
            </figure>

        8. La LED du récepteur devrait revenir au pattern de LED Slow Blinking après quelques secondes.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

## Mise à jour du firmware de votre récepteur (STM-based) {#updating-your-receiver-firmware-stm-based}

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Assurez-vous que le [câblage du récepteur][Receiver Wiring] est correct et que votre contrôleur de vol est [configuré][Configured].

        !!! Warning Étape importante !
            Il s'agit d'une étape importante pour garantir le succès de la mise à jour. Si ce n'est pas fait, retournez aux pages concernées.

        - Déconnectez et fermez votre application Configurator de FC (Betaflight Configurator, INAV Configurator, etc.).
        - Si votre récepteur s'allume avec seulement l'USB connecté à votre contrôleur de vol, débranchez-le. Appuyez sur le boot button du récepteur (pas du FC) et maintenez-le enfoncé, puis branchez l'USB. Relâchez le bouton juste après que la LED soit devenue fixe.
        - Si votre récepteur ne s'allume qu'avec une LiPo connectée à votre contrôleur de vol, débranchez-la. Ensuite, débranchez/rebranchez le câble USB de votre contrôleur de vol. Ne rebranchez pas encore la LiPo.

    2. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

        <br clear="right" />
    3. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash STM 2.4GHz RX`

    4. Définissez la méthode de flashage sur `BetaflightPassthrough`

        <figure markdown>
        ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
        </figure>

    5. Définissez les [options de firmware][firmware options] pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).

    6. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
    
    7. Attendez que les lignes `Retry...` apparaissent dans le Build Log. Connectez la LiPo pour allumer le récepteur s'il ne s'allume qu'avec une LiPo connectée.

        - Les lignes `Retry...` n'apparaîtront pas si votre récepteur est déjà en bootloader mode et s'allume par USB.
        
    8. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    9. La LED du récepteur devrait revenir au pattern de LED Slow Blinking après quelques secondes.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Déconnectez le récepteur de votre contrôleur de vol.

    2. Câblez le récepteur sur un dongle STLink V2. Trouvez les pads CLK, DIO, 3v3 et Gnd et connectez-les aux broches correspondantes du dongle.

    3. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

        <br clear="right" />
    4. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash STM 2.4GHz RX`

    5. Définissez la méthode de flashage sur `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
        </figure>

    6. Définissez les [options de firmware][firmware options] pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).

    7. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
          
    8. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    9. La LED du récepteur devrait revenir au pattern de LED Slow Blinking après quelques secondes.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

    10. Rebranchez votre récepteur à votre contrôleur de vol.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp RX]: ../../assets/images/build-temp-rx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[Web UI Banner]: ../../assets/images/web-update-rx.png
[Success WiFi]: ../../assets/images/receiverWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[Receiver Wiring]: ../receivers/wiring-up.md
[Unbricking]: ../unbricking.md
[Configured]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
