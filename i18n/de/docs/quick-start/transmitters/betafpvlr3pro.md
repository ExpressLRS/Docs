---
template: main.html
description: Flash-Anleitung für den internen 2.4GHz-Sender BetaFPV LR3 Pro.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

!!! danger Hinweis
    Wenn du dein TX-Modul zum ersten Mal ab der Werksfirmware oder von einer älteren Firmware per WiFi auf ExpressLRS-3.x-Firmware flashst/aktualisierst, musst du es zuerst auf Version 2.5.2 flashen und dann mit der [Repartitioner](https://github.com/ExpressLRS/repartitioner)-Binärdatei [Datei](https://github.com/ExpressLRS/repartitioner/releases/download/1.0/repartitioner.bin) flashen (Rechtsklick, speichern unter/Datei speichern unter). Sollte es sich über Target Mismatch beschweren, klicke einfach auf `Flash Anyway`. Erst dann kannst du per WiFi auf 3.x-Firmware flashen.

    Joshua Bardwell hat ein Video darüber [hier](https://www.youtube.com/watch?v=2kcRi1cHejM).

    Ein Update auf 3.x über UART oder ETX Passthrough erfordert weder die 2.5.2-Firmware noch den Repartitioner.

## Flashen/Aktualisieren der TX-Modul-Firmware {#flashingupdating-your-tx-module-firmware}

=== "via WiFi"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_intTX_WiFi.png)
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
                - `BETAFPV 2.4 GHz`

            - Device: 
                - `BETAFPV 2.4GHz LiteRadio 3 Pro`

        3. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_intTX_WiFi.png)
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
                - `BETAFPV 2.4 GHz`

            - Device: 
                - `BETAFPV 2.4GHz LiteRadio 3 Pro`

        3. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_intTX_WiFi.png)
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
        4. Scrolle nach unten und wähle `WiFi Connectivity`, dann drücke ++enter++.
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
                - `BETAFPV 2.4 GHz`

            - Device: 
                - `BETAFPV 2.4GHz LiteRadio 3 Pro`

        9. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_intTX_WiFi.png)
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


=== "via ETX Passthrough"

    <figure markdown>
    ![via EdgeTX Passthrough](../../assets/images/Method_intTX_EdgeTXPassthrough.png)
    </figure>

    !!! info "Info"
        ETX Passthrough ist das Ergebnis der Zusammenarbeit zwischen RadioMaster, EdgeTX und ExpressLRS.

        Es ist nur auf Radios mit internen ExpressLRS-Modulen verfügbar.
    
    Stelle vor dem Start sicher, dass du die neueste EdgeTX-Firmware-Version auf deinem Radio hast. Siehe die EdgeTX-[Dokumentation](https://github.com/EdgeTX/edgetx.github.io/wiki/EdgeTX-Installation-Guide) bezüglich des Aktualisierungsprozesses.

    Aktualisiere das `BetaFPV Lite Radio 3 Pro` auf mindestens EdgeTX 2.8.0 (f6d140e) für volle EdgeTX-Unterstützung.

    !!! tip "Heißer Tipp"
        Aktualisiere die EdgeTX-Firmware auf dem Radio auf mindestens EdgeTX 2.8.0 (f6d140e, veröffentlicht am 27. Nov. 2022), um den Erfolg des Updates mit dieser Methode sicherzustellen. Die EdgeTX-Firmware, die mit diesem Radio kommt, ist eine Vorabversion.

    ??? Tip "Einfachste EdgeTX-Aktualisierungsprozedur (klicken/antippen zum Erweitern)"
        1. Besuche http://buddy.edgetx.org/.
        2. Wähle die EdgeTX-Version und das Radio-Modell, das du aktualisieren willst, aus der Spalte auf der linken Seite.
        3. Klicke auf die ++"Download .bin"++-Schaltfläche am unteren Rand der Seite.
        4. Speichere die Firmware-Datei auf der SD-Karte deines Radios, im Ordner `Firmware`.
        5. Starte das Radio in den DFU-/Bootloader-Modus neu.
            - Schalte dein Radio aus.
            - Halte die zwei horizontalen Trim-Schalter gedrückt und drücke dann die Power-Taste. Der Bildschirm sollte aufleuchten. Lasse die Tasten frei.
            - Einige Radios haben eine andere Prozedur, wie das BetaFPV Lite Radio 3 Pro. Siehe das Handbuch für die Schritte, um es in diesen DFU-/Bootloader-Modus zu bringen.
        6. Select `Write Firmware`.
        7. Navigiere zu der EdgeTX-Firmware-Datei, die du gerade heruntergeladen hast.
        8. Folge den Anweisungen auf dem Bildschirm.
        9. Sobald das Schreiben abgeschlossen ist, starte das Radio neu.
        10. Prüfe die Versions-Seite des Radios, um zu verifizieren, dass du die Version hast, die du brauchst.

    Stelle außerdem sicher, dass du ein internes ELRS-Modul an deinem Radio hast. Die folgenden Schritte gelten nur für Handsets mit ExpressLRS-spezifischen internen Modulen. Du findest einen Aufkleber an der Unterseite der Box, in der das Radio kam, mit dem Barcode sowie dem Stick-Modus und -Typ des Radios.

    Das aktuelle Modell auf dem Radio sollte das [Interne ExpressLRS-Modul](../transmitters/tx-prep.md#rf-protocol) verwenden. Teste dies, indem du das ExpressLRS-Lua-Script aus dem Tools-Menü lädst.

    <figure markdown>
    ![Lua Running]
    </figure>

    Es gibt noch eine weitere Einstellung, von der du sicherstellen willst, dass sie richtig gesetzt ist, bevor du fortfährst.

    1. Drücke die ++"SYS"++-Taste auf dem Radio.
        - Radios ohne eine dedizierte ++"SYS"++-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
        - Im Benutzerhandbuch deines Radios steht, wie du zum System-Menü gelangst.
    2. Drücke die ++"PAGE"++-Taste, bis du zur Hardware-Seite gelangst.
    3. Scrolle nach unten, bis du die Serial-Ports-Einstellungen siehst.
    4. Wähle oder markiere USB-VCP. Drücke ++enter++ und benutze das Scrollrad, um es auf den `CLI`-Modus zu setzen, wenn es auf eine andere Einstellung gesetzt ist. Drücke ++enter++ noch einmal, um die Änderungen zu bestätigen.
    5. Verlasse das Hardware-Menü, indem du die ++"RTN"++-Taste lange drückst.

    Folge nun den nächsten Schritten, um dein internes ExpressLRS-Modul zu aktualisieren:

    1. Verbinde dein eingeschaltetes Radio über ein USB-Datenkabel mit deinem Computer.

        <figure markdown>
        ![usb picture](../../assets/images/betafpv-ETXpassthrough.jpg)
        </figure>

    2. Scrolle auf deinem Radio nach unten und wähle `USB Serial(VCP)`, dann drücke die ++enter++-Taste. Lege dein Radio in der Zwischenzeit beiseite.

        <figure markdown>
        ![Debug option](../../assets/images/betafpv-VCP.jpg)
        </figure>

    3. Prüfe auf deinem Computer, ob dein Radio korrekt als {==STMicroelectronics Virtual COM Port==}-Gerät erkannt wird.

        !!! tip Wichtig
            Dies ist ein entscheidender Schritt und eine häufiger Fehlerpunkt. Achte darauf.

        Windows-Nutzer können den Geräte-Manager verwenden, um zu prüfen, ob das Radio korrekt erkannt wird.

        <figure markdown>
        ![Device Manager](../../assets/images/DeviceMngr.png)
        </figure>

        :material-alert-outline: Gelbe Vorsichtsdreiecke im Geräte-Manager oder jede Erwähnung von `<Radio Name> Serial Port` bedeutet, dass die Treiber nicht installiert sind.

        [Lade](https://www.st.com/en/development-tools/stsw-stm32102.html) zuerst das Treiberpaket herunter. Entzippe/entpacke den Inhalt des Pakets und führe die Installationsdatei aus (Doppelklick) (`VCP_V1.5.0_Setup_W7_x64_64bits.exe` für Windows-10/11-Nutzer).
        
        Prüfe erneut, ob das Radio jetzt korrekt erkannt wird, sobald die Treiber installiert sind. Möglicherweise musst du zuerst das USB-Kabel ab- und wieder anstecken oder sogar deinen Computer neu starten.

        Du musst dies normalerweise nur einmal tun.
    
    4. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in dein TX-Modul flashen willst.

        <br clear="right" />
    5. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `BETAFPV 2.4 GHz`

        - Device: 
            - `BETAFPV 2.4GHz LiteRadio 3 Pro`

    6. Setze die Flashing Method auf `EdgeTXPassthrough`

        <figure markdown>
        ![via EdgeTX Passthrough](../../assets/images/Method_intTX_EdgeTXPassthrough.png)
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
    10. Ziehe dein Radio vom USB ab.
    11. Prüfe mit dem [ExpressLRS Lua Script] aus dem Tools-Menü, ob die Firmware-Version aktualisiert wurde.

        <figure markdown>
        ![Lua Running](../../assets/images/betafpv-Lua.jpg)
        </figure>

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
