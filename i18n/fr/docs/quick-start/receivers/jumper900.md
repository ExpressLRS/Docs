---
template: main.html
description: Guide de flashage du récepteur Jumper R9 Mini basé STM32 900MHz via STLink.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

## Flasher/mettre à jour le firmware de votre récepteur {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note "Note"
        La seule façon de flasher le Jumper R9 Mini vers ExpressLRS pour la première fois est d'utiliser STLink. Ceci est un processus à sens unique. Il n'y a pas de retour possible vers le firmware d'usine après le flashage.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Déconnectez le récepteur de votre contrôleur de vol.

    2. Câblez le récepteur sur un dongle STLink V2. Connectez `+ à 3v3`, `- à GND`, `C à CLK` et `D à DIO`.

        <figure markdown>
        ![Jumper R9 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/r900mini-rx/r900mini-side2-closeup.jpg){ style="display: block; margin-left: auto; margin-right: auto; width:70%;" }
        <figcaption>Jumper R9 Mini</figcaption>
        </figure>

        Parce que ces broches sont si petites, une option consiste à ne souder des fils que sur le CLK et le DIO, puis à alimenter le récepteur avec la broche 5v avec une source d'alimentation externe. Connectez - (Gnd) à la fois à la source d'alimentation et au dongle STLink.

    3. Désactivez la 'Readout Protection'. Pour ce faire, téléchargez le [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) et suivez cette [vidéo explicative rapide](https://youtu.be/SEYQ1HpRmk0). Ou alternativeusement sous linux vous pouvez utiliser [OpenOCD](../../software/open-ocd.md).

        Vidéo explicative :

        <figure markdown>
        <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/SEYQ1HpRmk0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
        </figure>

    4. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est actif depuis l'onglet horizontal.
        - Assurez-vous de sélectionner la version Released que vous voulez flasher dans votre récepteur.

        <br clear="right" />
    5. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `Jumper 900 MHz`

        - Device: 
            - `Jumper 900 Mini RX`

    6. Définissez la méthode de flashage sur `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
        </figure>

    7. Définissez les [options de firmware][firmware options] pour votre appareil.
        - Regulatory Domain (Obligatoire. Choisissez le domaine approprié pour l'endroit ou le pays où vous volez).
        - Binding Phrase (Optionnel, mais fortement recommandé. Notez cette phrase car elle devrait être la même sur vos autres appareils, sinon ils ne se binderont pas ou ne se synchroniseront pas).

    8. Cliquez sur le bouton ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
          
    9. Attendez que le processus se termine. Une barre verte de succès apparaîtra dans le ExpressLRS Configurator.

    10. La LED du récepteur devrait revenir au pattern de LED Slow Blinking après quelques secondes.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

    11. Rebranchez votre récepteur à votre contrôleur de vol. Connectez RX2 et TX2 (vous aurez besoin de souder sur les broches STM32 ; voir l'étape 2 ci-dessus) à un contrôleur de vol. Configurez votre contrôleur de vol selon le [Guide de Configuration FC][FC Configuration Guide].

=== "via Passthrough"

    !!! note "Note"
        Cette méthode ne peut être utilisée que pour METTRE À JOUR le firmware ExpressLRS sur un Jumper R9 mini.

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Assurez-vous d'avoir correctement effectué votre [Câblage du récepteur][Receiver Wiring] et que votre contrôleur de vol est [Configuré][Configured]. Aussi, assurez-vous que les [bootloaders][bootloaders] sont déjà flashés à votre récepteur R9 lorsque c'est applicable.

        !!! Warning Étape importante !
            Ceci est une étape importante qui garantit le succès de la mise à jour. Si vous ne l'avez pas fait, REVENEZ à ces pages.

        - Déconnectez et fermez votre application Configurator de FC (Betaflight Configurator, INAV Configurator, etc.).
        - Coupez puis rétablissez l'alimentation du contrôleur de vol.
            - Si vous avez branché une LiPo, débranchez-la.
            - Débranchez/rebranchez le câble USB de votre contrôleur de vol ou de votre ordinateur.
            - Si vous devez brancher une LiPo pour allumer votre récepteur, assurez-vous d'avoir un flux d'air soufflant sur votre Video Transmitter (VTX). Vous pouvez aussi le débrancher temporairement du contrôleur de vol.

    2. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est actif depuis l'onglet horizontal.
        - Assurez-vous de sélectionner la version Released que vous voulez flasher dans votre récepteur.

        <br clear="right" />
    3. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `Jumper 900 MHz`

        - Device: 
            - `Jumper 900 Mini RX`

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

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Receiver Wiring]: ../receivers/wiring-up.md
[Configured]: ../receivers/configuring-fc.md
[FC Configuration Guide]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
