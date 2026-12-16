---
template: main.html
description: Flash-Anleitung für das NamimnoRC-Flash-2.4GHz-OLED-TX-Modul.
---

<figure markdown>
![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)
</figure>

## Flashen/Aktualisieren der Flash-OLED-Firmware {#flashingupdating-the-flash-oled-firmware}

!!! danger Hinweis
    Wenn du dein TX-Modul zum ersten Mal ab der Werksfirmware oder von einer älteren Firmware per WiFi auf ExpressLRS-3.x-Firmware flashst/aktualisierst, musst du es zuerst auf Version 2.5.2 flashen und dann mit der [Repartitioner](https://github.com/ExpressLRS/repartitioner)-Binärdatei [Datei](https://github.com/ExpressLRS/repartitioner/releases/download/1.0/repartitioner.bin) flashen (Rechtsklick, speichern unter/Datei speichern unter). Sollte es sich über Target Mismatch beschweren, klicke einfach auf `Flash Anyway`. Erst dann kannst du per WiFi auf 3.x-Firmware flashen.

    Joshua Bardwell hat ein Video darüber [hier](https://www.youtube.com/watch?v=2kcRi1cHejM).

    Ein Update auf 3.x über UART oder ETX Passthrough erfordert weder die 2.5.2-Firmware noch den Repartitioner.

=== "via WiFi"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_TX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "Achtung!"
            Diese Option ist nur möglich, wenn du dein TX-Modul zuvor nicht mit deinem Home WiFi SSID und Password geflasht oder konfiguriert hast oder wenn es sich nicht mit besagtem WiFi-Netzwerk verbinden kann, weil der router AUS ist oder nicht erreichbar.

        1. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
            ![Configurator Release]{ align=right }

            - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
            - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

            <br clear="right" />

        2. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

        3. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        4. Setze die [Firmware-Optionen](../firmware-options.md) für dein Gerät.
            - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
            - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
            - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
        5. Klicke auf die ++"Build"++-Schaltfläche.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Sobald der Build-Prozess fertig ist, sollte sich ein Temp-Ordner-Fenster mit deinen Firmware-Binärdateien öffnen.

            ![Temp TX]{ align=right }

            - Schließe diesen Temp-Ordner nicht, denn hier nimmst du deine Firmware in den späteren Schritten her. Wenn du planst, später dein Telefon oder Tablett zum Hochladen der Firmware-Datei zu verwenden, kopiere die Firmware-Datei auf dein Gerät.

            !!! tip HINWEIS
                Mit der Veröffentlichung von ExpressLRS 3.3.0 und ExpressLRS-Configurator 1.6.0 wird nur eine Datei angezeigt. Verwende die `firmware.bin`-Datei für die nächsten Schritte.

            <br clear="right" />
            
        7. Drücke die ++"SYS"++-Taste auf deinem Radio, um das Tools-Menü anzuzeigen, in dem du die Lua-Scripts findest.
            - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
            - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.

        8. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](../transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.

        9. Drücke ++enter++, um es zu laden.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, kehre zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite zurück und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
        10. Scrolle nach unten und wähle `WiFi Connectivity`, dann drücke ++enter++.
        11. Wähle `Enable WiFi` und drücke ++enter++.

            <figure markdown>
            ![Lua WiFi]
            </figure>

        12. Der `WiFi Running`-Bildschirm wird angezeigt. Dein TX-Modul befindet sich jetzt im WiFi-Modus.
            - Keine Sorge, wenn das Script stoppt und einen Syntax Error anzeigt. Das Modul ist immer noch im WiFi-Modus. Der Syntax Error könnte daran liegen, dass du ein älteres Radio, eine ältere EdgeTX/OpenTX-Firmware oder beides hast. Es könnte auch daran liegen, dass dein TX-Modul eine frühere Firmware-Version hat und du ein neueres Lua Script verwendest.

        13. Scanne mit einem WiFi-fähigen Gerät wie deinem Smartphone oder Laptop nach dem `ExpressLRS TX` Access Point. Verbinde dich mit diesem Access Point.

            ![WiFi Hotspot](../../assets/images/WifiHotspotTX.png){ align=right }

            - Wenn dein TX-Modul zuvor mit deinem Home WiFi SSID und Password geflasht wurde und es sich mit diesem WiFi-Netzwerk verbinden kann, wird der Access Point nicht angezeigt.
            - `expresslrs` ist das Password für diesen Access Point.

            ??? question "Wo ist der Access Point? (klicken/antippen zum Erweitern)"
                Wenn du den Access Point nicht finden kannst, stelle sicher, dass das Gerät, das du verwendest, fähig ist, sich mit 2.4GHz-WiFi-Netzwerken zu verbinden. Versuche außerdem, die Geräte näher zusammenzubringen.
                
                Wenn du den Access Point immer noch nicht finden kannst, hast du ihn wahrscheinlich zuvor mit deinem WiFi-SSID und Password gesetzt, und er hat sich mit deinem WiFi-Netzwerk verbunden.

            <br clear="right" />

        14. Öffne nach der Verbindung mit dem `ExpressLRS TX` Access Point ein Browser-Fenster, tippe die IP-Adresse `10.0.0.1` in die Adressleiste und drücke ++enter++. Die ExpressLRS-Web-UI wird geladen.
        15. Aktiviere den `Update`-Tab.

            <figure markdown>
            ![TX update tab]
            </figure>

            - Wenn dein TX-Modul noch eine frühere Firmware-Version hat, gibt es keinen Update-Tab, und stattdessen musst du nach unten scrollen, um den Firmware-Update-Abschnitt zu finden.

            <figure markdown>
            ![Old File Upload]
            </figure>

        16. Ziehe die Firmware-Datei aus dem Temp-Ordner in das File-Upload-Feld.
            - Du kannst auch die Browse- oder Choose-File-Schaltfläche verwenden und selbst nach der Datei suchen, besonders wenn du sie in einem früheren Schritt woanders hin kopiert/verschoben hast.
        17. Klicke auf die ++"Update"++-Schaltfläche, um die Aktualisierungsprozedur zu starten.
        18. Warte, bis die Firmware-Datei hochgeladen und in dein Gerät geflasht wurde. Es dauert nur ein bis zwei Minuten, und du wirst die Success-Popup-Nachricht sehen.

            <figure markdown>
            ![Success WiFi]
            </figure>

        19. Auf deinem Radio sollte der `WiFi Running`-Bildschirm verschwinden und zurück zum WiFi-Connectivity-Menü des ExpressLRS-Lua-Scripts kommen.
        20. Halte die ++"RTN"++-Taste lange gedrückt, um das ExpressLRS-Lua-Script zu verlassen. Lade es dann neu, um die ExpressLRS-Firmware-Version zu prüfen und zu verifizieren, dass dein TX-Modul aktualisiert wurde.

    === "Manual Upload via Local WiFi"

        !!! Info "Achtung!"
            Diese Option ist nur möglich, wenn du dein TX-Modul zuvor mit deinem Home WiFi SSID und Password geflasht oder konfiguriert hast und das Modul sich mit besagtem WiFi-Netzwerk verbinden kann.

        1. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
            ![Configurator Release]{ align=right }

            - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
            - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

            <br clear="right" />
        2. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

        3. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        4. Setze die [Firmware-Optionen](../firmware-options.md) für dein Gerät.
            - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
            - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
            - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
        5. Klicke auf die ++"Build"++-Schaltfläche.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Sobald der Build-Prozess fertig ist, sollte sich ein Temp-Ordner-Fenster mit deinen Firmware-Binärdateien öffnen.
            ![Temp TX]{ align=right }

            - Schließe diesen Temp-Ordner nicht, denn hier nimmst du deine Firmware in den späteren Schritten her. Wenn du planst, später dein Telefon oder Tablett zum Hochladen der Firmware-Datei zu verwenden, kopiere die Firmware-Datei auf dein Gerät.

            !!! tip HINWEIS
                Mit der Veröffentlichung von ExpressLRS 3.3.0 und ExpressLRS-Configurator 1.6.0 wird nur eine Datei angezeigt. Verwende die `firmware.bin`-Datei für die nächsten Schritte.

            <br clear="right" />
        7. Drücke die ++"SYS"++-Taste auf deinem Radio, um das Tools-Menü anzuzeigen, in dem du die Lua-Scripts findest.
            - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
            - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.

        8. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](../transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.

        9. Drücke ++enter++, um es zu laden.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, kehre zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite zurück und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
        10. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
        11. Wähle `Enable WiFi` und drücke ++enter++.
            
            <figure markdown>
            ![Lua WiFi]
            </figure>

        12. Der `WiFi Running`-Bildschirm wird angezeigt. Dein TX-Modul befindet sich jetzt im WiFi-Modus.
            - Keine Sorge, wenn das Script stoppt und einen Syntax Error anzeigt. Das Modul ist immer noch im WiFi-Modus. Der Syntax Error könnte daran liegen, dass du ein älteres Radio, eine ältere EdgeTX/OpenTX-Firmware oder beides hast. Es könnte auch daran liegen, dass dein TX-Modul eine frühere Firmware-Version hat und du ein neueres Lua Script verwendest.

        13. Wenn dein Modul jetzt im WiFi-Modus ist und es sich mit deinem lokalen WiFi-Netzwerk verbinden konnte, öffne ein Browser-Fenster auf einem beliebigen WiFi-fähigen Gerät, das ebenfalls mit demselben lokalen WiFi-Netzwerk verbunden ist. Tippe die Adresse http://elrs_tx.local in die Adressleiste deines Browsers. Die ExpressLRS-Web-UI sollte laden.
            - Wenn dein Browser diese Adresse nicht auflösen kann und die ExpressLRS-Web-UI nicht laden kann, bedeutet das, dass MDNS auf deinem Gerät oder Netzwerk nicht funktioniert.

            ??? tip "MDNS funktioniert nicht! (klicken/antippen zum Erweitern)"
                === "The `arp` Command"

                    1. Öffne ein Eingabeaufforderungsfenster auf deinem Computer.
                    2. Führe den Befehl `arp -a` aus, der alle Geräte im Netzwerk auflistet.
                    3. Verwende jede der als `Dynamic` markierten IP-Adressen als URL in deinem Browser, bis du zur ExpressLRS-Web-UI gelangst.

                === "Router DHCP List"
                    1. Logge dich in dein Router-Dashboard ein.
                    2. Prüfe die DHCP-Liste und suche das Gerät "elrs".
                    3. Notiere die IP-Adresse, die von deinem router gegeben wird.
                    4. Verwende diese IP-Adresse in deinem Browser als URL.

        14. Aktiviere den `Update`-Tab.

            <figure markdown>
            ![TX update tab]
            </figure>

            - Wenn dein TX-Modul noch eine frühere Firmware-Version hat, gibt es keinen Update-Tab, und stattdessen musst du nach unten scrollen, um den Firmware-Update-Abschnitt zu finden.

            <figure markdown>
            ![Old File Upload]
            </figure>

        15. Ziehe die Firmware-Datei aus dem Temp-Ordner in das File-Upload-Feld.
            - Du kannst auch die Browse- oder Choose-File-Schaltfläche verwenden und selbst nach der Datei suchen, besonders wenn du sie in einem früheren Schritt woanders hin kopiert/verschoben hast.
        16. Klicke auf die ++"Update"++-Schaltfläche, um die Aktualisierungsprozedur zu starten.
        17. Warte, bis die Firmware-Datei hochgeladen und in dein Gerät geflasht wurde. Es dauert nur ein bis zwei Minuten, und du wirst die Success-Popup-Nachricht sehen.

            <figure markdown>
            ![Success WiFi]
            </figure>

        18. Auf deinem Radio sollte der `WiFi Running`-Bildschirm verschwinden und zurück zum WiFi-Connectivity-Menü des ExpressLRS-Lua-Scripts kommen.
        19. Halte die ++"RTN"++-Taste lange gedrückt, um das ExpressLRS-Lua-Script zu verlassen. Lade es dann neu, um die ExpressLRS-Firmware-Version zu prüfen und zu verifizieren, dass dein TX-Modul aktualisiert wurde.

    === "Auto Upload"

        !!! Info "Achtung!"
            Diese Option ist nur möglich, wenn du dein TX-Modul zuvor mit deinem Home WiFi SSID und Password geflasht oder konfiguriert hast und das Modul sich mit besagtem WiFi-Netzwerk verbinden kann.
            
            MDNS muss ebenfalls funktionieren, damit dein Browser die Adresse http://elrs_tx.local auflösen und die ExpressLRS-Web-UI von besagter Adresse laden kann.

        1. Drücke die ++"SYS"++-Taste auf deinem Radio, um das Tools-Menü anzuzeigen, in dem du die Lua-Scripts findest.
            - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
            - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.

        2. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](../transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.

        3. Drücke ++enter++, um es zu laden.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, kehre zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite zurück und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
        4. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
        5. Wähle `Enable WiFi` und drücke ++enter++.
            
            <figure markdown>
            ![Lua WiFi]
            </figure>
            
        6. Der `WiFi Running`-Bildschirm wird angezeigt. Dein TX-Modul befindet sich jetzt im WiFi-Modus.
            - Keine Sorge, wenn das Script stoppt und einen Syntax Error anzeigt. Das Modul ist immer noch im WiFi-Modus. Der Syntax Error könnte daran liegen, dass du ein älteres Radio, eine ältere EdgeTX/OpenTX-Firmware oder beides hast. Es könnte auch daran liegen, dass dein TX-Modul eine frühere Firmware-Version hat und du ein neueres Lua Script verwendest.
        7. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
            ![Configurator Release]{ align=right }

            - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
            - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

            <br clear="right" />
        8. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

        9. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        10. Setze die [Firmware-Optionen](../firmware-options.md) für dein Gerät.
            - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
            - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
            - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
        11. Klicke auf die ++"Flash"++-Schaltfläche.

            <figure markdown>
            ![Flash]
            </figure>
        
        12. Warte, bis der Upload fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

            <figure markdown>
            ![WiFi Update Log](../../assets/images/WifiUpdateLog.png)
            </figure>

        13. Auf deinem Radio sollte der `WiFi Running`-Bildschirm verschwinden und zurück zum WiFi-Connectivity-Menü des ExpressLRS-Lua-Scripts kommen.
        14. Halte die ++"RTN"++-Taste lange gedrückt, um das ExpressLRS-Lua-Script zu verlassen. Lade es dann neu, um die ExpressLRS-Firmware-Version zu prüfen und zu verifizieren, dass dein TX-Modul aktualisiert wurde.

=== "via UART"

    <figure markdown>
    ![via UART](../../assets/images/Method_TX_UART.png)
    </figure>

    1. Verbinde dein TX-Modul über ein USB-Datenkabel mit deinem Computer. Am besten entfernst du es aus deinem Radio.

    2. Bestimme, ob dein TX-Modul korrekt als USB-SERIAL-CH340-Gerät erkannt wird.

        ![CP210x]{ align=right }

        - Windows-Nutzer können über den Geräte-Manager, Gerätegruppierung Ports, prüfen.
        - Treiber werden benötigt, wenn das TX-Modul nicht korrekt erkannt wird. Dies wird durch ein gelbes Vorsichtsdreieck :material-alert-outline: im Geräte-Manager angezeigt.
        - Du kannst die Treiber hier herunterladen: 
            - Windows-Nutzer werden die [CH340-Treiber](https://sparks.gogo.co.nz/assets/_site_/downloads/CH34x_Install_Windows_v3_4.zip) (Rechtsklick, Speichern unter) installiert brauchen (Entzippe den Inhalt der Datei; Führe den ausführbaren Installer aus), damit dies richtig funktioniert. 
            - Gehe für andere Betriebssysteme zu dieser [Seite](http://www.wch-ic.com/downloads/CH341SER_ZIP.html), um die von dir benötigten Treiber herunterzuladen.

        <br clear="right" />
    3. Dieses TX-Modul hat Schalter, um zu ändern, wie der USB-Port mit den verschiedenen Komponenten im Modul interagiert. Stelle sicher, dass er wie im Bild gesetzt ist. Dies ist die Standardposition und es ist nicht nötig, das Modul zu öffnen, außer du hast ihn vorher bewegt.

        <figure markdown>
        ![Uart Select Switch](../../assets/images/flash_backpack.png)
        </figure>

        !!! attention
            Die linke Position des Schalters ist zum Flashen des [Backpacks](../../hardware/backpack/backpack-tx-setup.md). Die rechte Position des Schalters ist zum Flashen des TX selbst. Die rechte Position ist die Standard, daher ist es nicht nötig, dein Modul zu öffnen, außer du musst deinen TX-Backpack unbricken!

    4. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

        <br clear="right" />
    5. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash OLED 2.4GHz TX`

    6. Setze die Flashing Method auf `UART`

        <figure markdown>
        ![via UART](../../assets/images/Method_TX_UART.png)
        </figure>

    7. Setze die [Firmware-Optionen](../firmware-options.md) für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
        - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
    8. Klicke auf die ++"Flash"++-Schaltfläche.

        <figure markdown>
        ![Flash]
        </figure>
        
    9. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.
    10. Ziehe dein Modul vom USB ab. 
    11. Verbinde dein TX-Modul erneut in die External-Modul-Bucht deines Radios.
    12. Prüfe mit dem ExpressLRS-Lua-Script aus dem Tools-Menü, ob die Firmware-Version aktualisiert wurde.

## Flashen/Aktualisieren der Flash-Non-OLED-Firmware {#flashingupdating-the-flash-non-oled-firmware}

!!! warning "ACHTUNG"
    ExpressLRS 4.x unterstützt STM32-basierte Hardware nicht mehr. Dies umfasst die Happymodel PP, ES915 Tx und Rx, frühe NamimnoRC Flash und Voyager, FrSky R9-, SIYI- und ImmersionRC-Hardware.

    Die begrenzten Rechenressourcen und Funktionslücken (WiFi, Bluetooth, Backpacks) der STM32-Plattform ergaben eine minderwertige Version von ExpressLRS, die für das Dev-Team eine unverhältnismäßige Wartungslast erforderte.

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
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash 2.4GHz TX`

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
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash 2.4GHz TX`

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
