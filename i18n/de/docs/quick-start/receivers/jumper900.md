---
template: main.html
description: Flash-Anleitung für den Jumper-R9-Mini-STM32-basierten 900MHz-Empfänger über STLink.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Achtung"
    ExpressLRS 4.x unterstützt STM32-basierte Hardware nicht mehr. Dies umfasst die Happymodel PP, ES915 Tx und Rx, frühe NamimnoRC Flash und Voyager, FrSky R9-, SIYI- und ImmersionRC-Hardware.

    Die begrenzten Rechenressourcen und Funktionslücken (WiFi, Bluetooth, Backpacks) der STM32-Plattform ergaben eine minderwertige Version von ExpressLRS, die für das Dev-Team eine unverhältnismäßige Wartungslast erforderte.

## Flashen/Aktualisieren deiner Empfänger-Firmware {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note Hinweis
        Die einzige Möglichkeit, den Jumper R9 Mini zum ersten Mal mit ExpressLRS zu flashen, ist die Verwendung von STLink. Dies ist ein Ein-Weg-Prozess. Nach dem Flashen gibt es keine Rückkehr zur Werks-Firmware.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Trenne den Empfänger von deinem Flugcontroller.

    2. Verdrahte den Empfänger an einen STLink-V2-Dongle. Verbinde `+ mit 3v3`, `- mit GND`, `C mit CLK` und `D mit DIO`.

        <figure markdown>
        ![Jumper R9 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/r900mini-rx/r900mini-side2-closeup.jpg){ style="display: block; margin-left: auto; margin-right: auto; width:70%;" }
        <figcaption>Jumper R9 Mini</figcaption>
        </figure>

        Da diese Pins so klein sind, besteht eine Option darin, nur Drähte an CLK und DIO zu löten und den Empfänger dann über den 5v-Pin mit einer externen Stromquelle zu versorgen. Verbinde - (Gnd) sowohl mit der Stromquelle als auch mit dem STLink-Dongle.

    3. Deaktiviere "Readout Protection". Lade dafür das [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) herunter und folge diesem kurzen [How-to-Video](https://youtu.be/SEYQ1HpRmk0). Alternativ kannst du unter Linux [OpenOCD](../../software/open-ocd.md) verwenden.

        How-to-Video:

        <figure markdown>
        <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/SEYQ1HpRmk0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
        </figure>

    4. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

        <br clear="right" />
    5. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `Jumper 900 MHz`

        - Device: 
            - `Jumper 900 Mini RX`

    6. Setze die Flashing Method auf `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
        </figure>

    7. Setze die [firmware options] für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).

    8. Klicke auf die ++"Flash"++-Schaltfläche.

        <figure markdown>
        ![Flash]
        </figure>
          
    9. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    10. Die LED am Empfänger sollte nach ein paar Sekunden zum Langsam-Blink-LED-Muster zurückkehren.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

    11. Verdrahte deinen Empfänger erneut an deinen Flugcontroller. Verbinde RX2 und TX2 (du musst auf die STM32-Pins löten; siehe Schritt 2 oben) an einen Flugcontroller. Konfiguriere deinen Flugcontroller gemäß der [FC Configuration Guide].

=== "via Passthrough"

    !!! note Hinweis
        Diese Methode kann nur verwendet werden, um die ExpressLRS-Firmware auf einem Jumper R9 Mini zu AKTUALISIEREN.

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Stelle sicher, dass du deine [Receiver Wiring] richtig erledigt hast und dass dein Flugcontroller [Configured] ist. Stelle außerdem sicher, dass die [Bootloaders] - falls zutreffend - bereits in deinen R9-Empfänger geflasht sind.

        !!! Warning "WICHTIGER SCHRITT!"
            Dies ist ein wichtiger Schritt und garantiert den Erfolg des Updates. Wenn du diese nicht erledigt hast, GEHE ZURÜCK zu diesen Seiten.

        - Trenne und schließe deine FC-Configurator-App (Betaflight Configurator, INAV Configurator usw.).
        - Mache einen Power-Cycle am Flugcontroller.
            - Wenn du eine LiPo angeschlossen hast, ziehe sie ab.
            - Ziehe das USB-Kabel vom Flugcontroller oder Computer ab und stecke es wieder an.
            - Wenn du eine LiPo anschließen musst, um deinen Empfänger einzuschalten, stelle sicher, dass etwas Luftstrom über deinen Video-Sender (VTX) weht. Du kannst ihn auch vorübergehend vom Flugcontroller trennen.

    2. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

        <br clear="right" />
    3. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `Jumper 900 MHz`

        - Device: 
            - `Jumper 900 Mini RX`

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
[FC Configuration Guide]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
