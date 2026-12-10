---
template: main.html
description: Flash-Anleitung für ImmersionRC-Ghost-Atto- und Zepto-2.4GHz-STM32-Empfänger über STLink.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Achtung"
    ExpressLRS 4.x unterstützt STM32-basierte Hardware nicht mehr. Dies umfasst die Happymodel PP, ES915 Tx und Rx, frühe NamimnoRC Flash und Voyager, FrSky R9-, SIYI- und ImmersionRC-Hardware.

    Die begrenzten Rechenressourcen und Funktionslücken (WiFi, Bluetooth, Backpacks) der STM32-Plattform ergaben eine minderwertige Version von ExpressLRS, die für das Dev-Team eine unverhältnismäßige Wartungslast erforderte.

## Flashen/Aktualisieren deiner Empfänger-Firmware {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note Hinweis
        Die einzige Möglichkeit, das Ghost Atto/Zepto zum ersten Mal mit ExpressLRS zu flashen, ist die Verwendung von STLink. Dies ist ein Ein-Weg-Prozess. Nach dem Flashen gibt es keine Rückkehr zur Werks-Firmware.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Trenne den Empfänger von deinem Flugcontroller.

    2. Verdrahte den Empfänger an einen STLink-V2-Dongle. Finde die CLK-, DIO-, 3v3- und Gnd-Pads und verdrahte sie mit den entsprechenden Pins des Dongles.

        <figure markdown>
        ![ghost atto](../../assets/images/GHST_ATTO_V1.1_PINOUT.png)
        <figcaption>IMRC Ghost</figcaption>
        </figure>

    3. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

        <br clear="right" />
    4. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `ImmersionRC 2.4 GHz`

        - Device: 
            - `Ghost Atto 2.4GHz RX`

    5. Setze die Flashing Method auf `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
        </figure>

    6. Setze die [firmware options] für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).

    7. Klicke auf die ++"Flash"++-Schaltfläche.

        <figure markdown>
        ![Flash]
        </figure>
          
    8. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    9. Die LED am Empfänger sollte nach ein paar Sekunden zum Langsam-Blink-LED-Muster zurückkehren.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

    10. Verdrahte deinen Empfänger erneut an deinen Flugcontroller.

=== "via Passthrough"

    !!! note Hinweis
        Diese Methode kann nur verwendet werden, um die ExpressLRS-Firmware auf einem Ghost Atto/Zepto zu AKTUALISIEREN.

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Stelle sicher, dass du deine [Receiver Wiring] richtig erledigt hast und dass dein Flugcontroller [Configured] ist. Stelle außerdem sicher, dass die [bootloaders] - falls zutreffend - bereits in deinen R9-Empfänger geflasht sind.

        !!! Warning "WICHTIGER SCHRITT!"
            Dies ist ein wichtiger Schritt und garantiert den Erfolg des Updates. Wenn du diese nicht erledigt hast, GEHE ZURÜCK zu diesen Seiten.

        - Trenne und schließe deine FC-Configurator-App (Betaflight Configurator, INAV Configurator usw.).
        - Wenn dein Empfänger mit nur angeschlossenem USB am Flugcontroller hochfährt, ziehe es ab. Drücke und halte den Boot-Knopf am Empfänger (nicht am FC) und schließe dann das USB an. Lass die Taste los, sobald die LED fix wird.
        - Wenn dein Empfänger nur mit einer an den Flugcontroller angeschlossenen LiPo hochfährt, ziehe sie ab. Ziehe dann das USB-Kabel vom Flugcontroller ab und stecke es wieder an. Schließe die LiPo noch nicht wieder an.

    2. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

        <br clear="right" />
    3. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `ImmersionRC 2.4 GHz`

        - Device: 
            - `Ghost Atto 2.4GHz RX`

    4. Setze die Flashing Method auf `BetaflightPassthrough`

        <figure markdown>
        ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
        </figure>

    5. Setze die [firmware options] für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).

    6. Klicke auf die ++"Flash"++-Schaltfläche.

        <figure markdown>
        ![Flash]
        </figure>
    
    7. Warte, bis die `Retry...`-Zeilen im Build-Log erscheinen. Schließe die LiPo an, um den Empfänger einzuschalten, falls er nur mit einer LiPo hochfährt.

        - Die `Retry...`-Zeilen werden nicht angezeigt, wenn dein Empfänger bereits im Bootloader-Modus ist und über USB mit Strom versorgt wird.
        
    8. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    9. Die LED am Empfänger sollte nach ein paar Sekunden zum Langsam-Blink-LED-Muster zurückkehren.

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
