---
template: main.html
description: Flash-Anleitung für das ImmersionRC-Ghost-2.4GHz-STM32-basierte-TX-Modul über STLink.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "ACHTUNG"
    ExpressLRS 4.x unterstützt STM32-basierte Hardware nicht mehr. Dies umfasst die Happymodel PP, ES915 Tx und Rx, frühe NamimnoRC Flash und Voyager, FrSky R9-, SIYI- und ImmersionRC-Hardware.

    Die begrenzten Rechenressourcen und Funktionslücken (WiFi, Bluetooth, Backpacks) der STM32-Plattform ergaben eine minderwertige Version von ExpressLRS, die für das Dev-Team eine unverhältnismäßige Wartungslast erforderte.

## Flashen/Aktualisieren der TX-Modul-Firmware {#flashingupdating-tx-module-firmware}

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! warning WARNUNG
        Diese Methode ist eine **umkehrbare nicht**. Du kannst mit dieser Methode nicht zurück zur ImmersionRC-Ghost-Firmware. Du bist gewarnt!

    Video-Anleitung(10 Min):
    
    <figure markdown>
    <iframe width="560" height="315" src="https://www.youtube.com/embed/fHxx2Cc3Hz0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
    </figure>

    1. Demontage dein TX-Modul vorsichtig, um an die Hauptplatine zu gelangen.

    2. Verbinde deinen STLink-V2-Dongle mit den in den Bildern unten gezeigten Pads:

        - Verdrahte `3.3v`, `GND`, `CLK` und `DIO` mit ihren jeweiligen Pins an deinem Teil vom StLink. (Du kannst mit dem StLink Strom versorgen, aber im zweiten Bild wird das Radio verwendet, um das Modul mit Strom zu versorgen). 

        <figure markdown>
        ![STLink Wiring Guide](https://i.imgur.com/58wxHZe.png){ width=45% }
        ![STLink Radio-powered](https://i.imgur.com/vztruRj.png){ width=45% }
        </figure>

    3. Verbinde deinen STLink-V2-Dongle mit dem USB-Port deines Computers. Stelle sicher, dass er korrekt erkannt wird.

    4. Deaktiviere vor dem Flashen `'Readout Protection'`. Lade dazu die [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) herunter und folge diesem kurzen [How-to-Video](https://youtu.be/SEYQ1HpRmk0). Danach kannst du trennen (Target -> Disconnect) und die ST-Link Utility schließen.

    5. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

        <br clear="right" />
    6. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category:
            - `ImmersionRC 2.4 GHz`

        - Device:
            - `Ghost 2.4GHz TX`
            - `Ghost Lite 2.4GHz TX`

    7. Setze die Flashing Method auf `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_TX_STLink.png)
        </figure>

    8. Setze die [Firmware-Optionen](../firmware-options.md) für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).

    9. Klicke auf die ++"Flash"++-Schaltfläche.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    11. Trenne den STLink-V2-Dongle vom TX-Modul-PCB und baue das Modul wieder zusammen.
    12. Befestige dein TX-Modul erneut in deinem Radio und verifiziere mit dem [ExpressLRS Lua Script], ob die Firmware-Version aktualisiert wurde.

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    !!! info
        Diese Methode erfordert OpenTX 2.3.12 oder neuer; oder EdgeTX 2.4.0 oder neuer.

        Diese Methode kann nur verwendet werden, um die Firmware auf einem bereits konvertierten Ghost-Modul zu AKTUALISIEREN

    1. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

        <br clear="right" />
    2. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category:
            - `ImmersionRC 2.4 GHz`

        - Device:
            - `Ghost 2.4GHz TX`
            - `Ghost Lite 2.4GHz TX`

    3. Setze die Flashing Method auf `Stock_BL`

        <figure markdown>
        ![via BL](../../assets/images/Method_TX_StockBL.png)
        </figure>

    4. Setze die [Firmware-Optionen](../firmware-options.md) für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).

    5. Klicke auf die ++"Build"++-Schaltfläche.

        <figure markdown>
        ![Build]
        </figure>
        
    6. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    7. Es öffnet sich ein Temp-Ordner mit der Datei **firmware.elrs**. Kopiere die firmware.elrs-Datei auf die SD-Karte deines Radios (vorzugsweise in den Ordner `/FIRMWARE` für einfachen Zugriff).

    8. Öffne auf deinem Radio das System-Menü.

        - Auf neueren Radios kannst du die ++"SYS"++-Taste drücken, um das System-Menü zu öffnen
        - Auf älteren Radios oder Radios, die nur eine Menü-Taste haben, halte die ++context-menu++-Taste lange gedrückt, um das System-Menü zu öffnen

    9. Navigiere mit der/den ++"Page"++-Taste(n) zur SD-HC-Card-Seite, scrolle nach unten und öffne den Ordner `FIRMWARE`, wo du die Datei **firmware.elrs** findest.

    10. Markiere die Datei und halte die ++"Enter"++-Taste gedrückt und wähle "Flash External ELRS". Warte, bis die Firmware geschrieben wurde.

        ??? tip "Kein Sync (klicken/antippen zum Erweitern)"
            - Stelle sicher, dass du die OpenTX/EdgeTX-Firmware deines Radios auf eine neuere Version aktualisiert hast
            - Stelle sicher, dass das aktuell auf dem Radio gewählte Modell für die ExpressLRS-Nutzung eingerichtet ist. Siehe die [Radio Preparation]-Anleitung.

    11. Verifiziere mit dem [ExpressLRS Lua Script] auf der Tools-Seite, ob die Firmware-Version aktualisiert wurde.

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Radio Preparation]: tx-prep.md
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
