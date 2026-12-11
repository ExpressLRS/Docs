---
template: main.html
description: Guide de flashage des récepteurs STM32 ImmersionRC Ghost Atto et Zepto 2.4GHz via STLink.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

## Flasher/mettre à jour le firmware de votre récepteur {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note "Note"
        La seule façon de flasher le Ghost Atto/Zepto vers ExpressLRS pour la première fois est d'utiliser STLink. Ceci est un processus à sens unique. Il n'y a pas de retour possible vers le firmware d'usine après le flashage.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Déconnectez le récepteur de votre contrôleur de vol.

    2. Câblez le récepteur sur un dongle STLink V2. Trouvez les pads CLK, DIO, 3v3 et Gnd et connectez-les aux broches correspondantes du dongle.

        <figure markdown>
        ![ghost atto](../../assets/images/GHST_ATTO_V1.1_PINOUT.png)
        <figcaption>IMRC Ghost</figcaption>
        </figure>

    3. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

        <br clear="right" />
    4. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `ImmersionRC 2.4 GHz`

        - Device: 
            - `Ghost Atto 2.4GHz RX`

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

=== "via Passthrough"

    !!! note "Note"
        Cette méthode ne peut être utilisée que pour METTRE À JOUR le firmware ExpressLRS sur un Ghost Atto/Zepto.

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Assurez-vous d'avoir correctement effectué votre [Câblage du récepteur][Receiver Wiring] et que votre contrôleur de vol est [Configuré][Configured]. Aussi, assurez-vous que les [bootloaders][bootloaders] sont déjà flashés à votre récepteur R9 lorsque c'est applicable.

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
            - `ImmersionRC 2.4 GHz`

        - Device: 
            - `Ghost Atto 2.4GHz RX`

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
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
