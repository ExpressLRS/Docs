---
template: main.html
description: Flash-Anleitung für das NamimnoRC-Voyager-900MHz-STM32-basierte-TX-Modul.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "ACHTUNG"
    ExpressLRS 4.x unterstützt STM32-basierte Hardware nicht mehr. Dies umfasst die Happymodel PP, ES915 Tx und Rx, frühe NamimnoRC Flash und Voyager, FrSky R9-, SIYI- und ImmersionRC-Hardware.

    Die begrenzten Rechenressourcen und Funktionslücken (WiFi, Bluetooth, Backpacks) der STM32-Plattform ergaben eine minderwertige Version von ExpressLRS, die für das Dev-Team eine unverhältnismäßige Wartungslast erforderte.

## Flashen/Aktualisieren der TX-Modul-Firmware {#flashingupdating-the-tx-module-firmware}

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    1. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

        <br clear="right" />
    2. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `NamimnoRC 900 MHz`

        - Device: 
            - `NamimnoRC Voyager 900MHz TX`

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

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! attention 
        Verwende diese Methode nur, wenn die Firmware beschädigt wurde.

    1. Demontage dein TX-Modul, um an die Hauptplatine zu gelangen.

        <figure markdown>
            ![NamimnoRC Voyager Backside](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnoback.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

        <figure markdown>
            ![NamimnoRC Voyager cable](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/cable.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

    2. Verbinde deinen STLink-V2-Dongle mit den im Bild unten gezeigten Pads.

        <figure markdown>
        ![NamimnoRC Pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnopinout.png){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

    3. Verbinde deinen STLink-V2-Dongle mit dem USB-Port deines Computers. Stelle sicher, dass er korrekt erkannt wird.

    4. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

        <br clear="right" />
    5. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `NamimnoRC 900 MHz`

        - Device: 
            - `NamimnoRC Voyager 900MHz TX`

    6. Setze die Flashing Method auf `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_TX_STLink.png)
        </figure>

    7. Setze die [Firmware-Optionen](../firmware-options.md) für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).

    8. Klicke auf die ++"Flash"++-Schaltfläche.

        <figure markdown>
        ![Flash]
        </figure>
        
    9. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    10. Trenne den STLink-V2-Dongle vom TX-Modul-PCB und baue das Modul wieder zusammen.
    11. Befestige dein TX-Modul erneut in deinem Radio und verifiziere mit dem [ExpressLRS Lua Script], ob die Firmware-Version aktualisiert wurde.

[Lua Script]: ../../assets/images/lua1.jpg
[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp TX]: ../../assets/images/build-temp-tx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[TX update tab]: ../../assets/images/web-update-tx.png
[Success WiFi]: ../../assets/images/txmoduleWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
