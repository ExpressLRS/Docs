---
template: main.html
description: Guide de flashage du récepteur SIYI FR Mini basé STM32 via STLink.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

!!! note "Note"
    Ceci n'est garanti fonctionner que sur la v3.0 du récepteur.

## Flasher/mettre à jour le firmware de votre récepteur {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note "Note"
        La seule façon de flasher le FR Mini vers ExpressLRS pour la première fois est d'utiliser STLink. Ceci est un processus à sens unique, il n'y a pas de retour possible vers le firmware d'origine après le flashage.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Déconnectez le récepteur de votre contrôleur de vol.

    2. Câblez le récepteur sur un dongle STLink V2. Trouvez les pads CLK, DIO, RST, 3v3(VDD) et Gnd et connectez-les aux broches correspondantes du dongle.

        !!! warning AVIS
            VDD est 3.3v UNIQUEMENT ! Ne connectez pas le 5v ici ! :fire:

        <figure markdown>
        ![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-12.JPG)
        </figure>

        <figure markdown>
        ![stlink](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-13.JPG)
        <figcaption>Siyi FR Mini</figcaption>
        </figure>

    3. Lancez le [ExpressLRS Configurator](../installing-configurator.md) sur votre ordinateur.
        ![Configurator Release]{ align=right }

        - Assurez-vous que `Official Releases` est sélectionné dans l'onglet horizontal.
        - Assurez-vous de sélectionner la version que vous souhaitez flasher dans votre récepteur.

        <br clear="right" />
    4. Sélectionnez la catégorie d'appareil et le target d'appareil correspondant à votre matériel.

        - Device Category: 
            - `SIYI 2.4 GHz`

        - Device: 
            - `SIYI FM30 Mini 2.4GHz RX`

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

        | Contrôleur de vol | Récepteur FR Mini |
        |---|---|
        | 5V | VDD |
        | GND | GND |
        | RX | TX2 |
        | TX | RX2 |

        <figure markdown>
        ![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-16.JPG)
        </figure>

        <figure markdown>
        ![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-17.JPG)
        </figure>

    Merci à [@JupaCreations](http://www.jupacreations.com/) d'avoir contribué.

=== "via Passthrough"

    !!! note "Note"
        Cette méthode ne peut être utilisée que pour METTRE À JOUR le firmware ExpressLRS sur un FRmini.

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
            - `SIYI 2.4 GHz`

        - Device: 
            - `SIYI FM30 Mini 2.4GHz RX`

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
