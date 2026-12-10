---
template: main.html
description: Flash-Anleitung für FrSky R9M- und R9M-Lite-Pro-STM32-basierte 900MHz-TX-Module.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "ACHTUNG"
    ExpressLRS 4.x unterstützt STM32-basierte Hardware nicht mehr. Dies umfasst die Happymodel PP, ES915 Tx und Rx, frühe NamimnoRC Flash und Voyager, FrSky R9-, SIYI- und ImmersionRC-Hardware.

    Die begrenzten Rechenressourcen und Funktionslücken (WiFi, Bluetooth, Backpacks) der STM32-Plattform ergaben eine minderwertige Version von ExpressLRS, die für das Dev-Team eine unverhältnismäßige Wartungslast erforderte.

!!! warning
    Der R9M Lite Pro **kann nicht** über OpenTX oder EdgeTX (Stock_BL-Methode) geflasht werden und erfordert daher einen STLink v2 zum Flashen. Siehe die Anleitung [unten](#via-stlink)

## Flashen/Aktualisieren der TX-Modul-Firmware {#flashingupdating-tx-module-firmware}

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    !!! info
        Diese Methode erfordert OpenTX 2.3.12 oder neuer; oder EdgeTX 2.4.0 oder neuer.

    1. Lade [`r9m_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9m_elrs_bl.frk?raw=true)(14kb) herunter und speichere sie auf der SD-Karte deines Radios im Ordner `/FIRMWARE`.

    2. Flashe `r9m_elrs_bl.frk` auf dein TX-Modul:

        - Greife auf deinem Radio auf das System-Menü zu. 
            - Auf neueren Radios kannst du die ++"SYS"++-Taste drücken, um das System-Menü zu öffnen
            - Auf älteren Radios oder Radios, die nur eine Menü-Taste haben, halte die ++context-menu++-Taste lange gedrückt, um das System-Menü zu öffnen
        - Navigiere mit der/den ++"Page"++-Taste(n) zur SD-HC-Card-Seite.
        - Scrolle nach unten und öffne den Ordner `FIRMWARE`, wo du die Datei **r9m_elrs_bl.frk** findest.
        - Flashe die frk-Datei, indem du die ++"Enter"++-Taste hältst und "Flash external module" auswählst

        !!! info Zur Info
            Du musst den Bootloader nur EINMAL flashen. Nachdem er in das Modul geflasht ist, musst du ihn bei jedem Update NICHT neu flashen.

        Video Guide:
        <figure markdown>
        <iframe width="560" height="315" src="https://www.youtube.com/embed/DG3f-lnNlms" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
        </figure>

    3. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

        <br clear="right" />
    4. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `FrSky 900 MHz`

        - Device:
            - `FrSky R9M 900MHz TX`
            - `FrSky R9M Lite 900MHz TX`

    5. Setze die Flashing Method auf `Stock_BL`

        <figure markdown>
        ![via BL](../../assets/images/Method_TX_StockBL.png)
        </figure>

    6. Setze die [Firmware-Optionen](../firmware-options.md) für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).

    7. Klicke auf die ++"Build"++-Schaltfläche.

        <figure markdown>
        ![Build]
        </figure>
        
    8. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    9. Es öffnet sich ein Temp-Ordner mit der Datei **firmware.elrs**. Kopiere die firmware.elrs-Datei auf die SD-Karte deines Radios (vorzugsweise in den Ordner `/FIRMWARE` für einfachen Zugriff).

    10. Öffne auf deinem Radio das System-Menü. 

        - Auf neueren Radios kannst du die ++"SYS"++-Taste drücken, um das System-Menü zu öffnen
        - Auf älteren Radios oder Radios, die nur eine Menü-Taste haben, halte die ++context-menu++-Taste lange gedrückt, um das System-Menü zu öffnen

    11. Navigiere mit der/den ++"Page"++-Taste(n) zur SD-HC-Card-Seite, scrolle nach unten und öffne den Ordner `FIRMWARE`, wo du die Datei **firmware.elrs** findest.

    12. Markiere die Datei und halte die ++"Enter"++-Taste gedrückt und wähle "Flash External ELRS". Warte, bis die Firmware geschrieben wurde.

        ??? tip "Kein Sync (klicken/antippen zum Erweitern)"
            - Stelle sicher, dass du die OpenTX/EdgeTX-Firmware deines Radios auf eine neuere Version aktualisiert hast
            - Stelle sicher, dass das aktuell auf dem Radio gewählte Modell für die ExpressLRS-Nutzung eingerichtet ist. Siehe die [Radio Preparation]-Anleitung.

    13. Verifiziere mit dem [ExpressLRS Lua Script] auf der Tools-Seite des System-Menüs, ob die Firmware-Version aktualisiert wurde.

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! warning WARNUNG
        Diese Methode ist eine **umkehrbare nicht**. Du kannst mit dieser Methode nicht zurück zur FrSky-Firmware. Du bist gewarnt!

    1. Demontage dein TX-Modul vorsichtig, um an die Hauptplatine zu gelangen.

    2. Verbinde deinen STLink-V2-Dongle mit den in den Bildern unten gezeigten Pads:

        <figure markdown>
        ![R9M-stlink](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/FrSky%20R9M%20(2018%20model)%20st%20link%20connection.png)
        <figcaption>R9M STLink Connection</figcaption>
        </figure>

        <figure markdown>
        ![R9M Lite](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS/de61d9f59d5b606ccd5b92ceb5f666d33646c938/img/stlink_connection_r9m_lite.JPG)
        <figcaption>R9M Lite STLink Connection</figcaption>
        </figure>

        <figure markdown>
        ![R9M Lite Pro](../../assets/images/R9LitePro-STLINK.jpg)
        <figcaption>R9M Lite Pro STLink Connection</figcaption>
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
            - `FrSky 900 MHz`

        - Device:
            - `FrSky R9M 900MHz TX`
            - `FrSky R9M Lite 900MHz TX`
            - `FrSky R9M Lite Pro 900MHz TX`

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

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Radio Preparation]: tx-prep.md
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
