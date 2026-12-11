---
template: main.html
description: Flash-Anleitung für NamimnoRC-Flash-2.4GHz-Empfängervarianten (ESP und STM32).
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! danger Hinweis
    Wenn dies das erste Mal ist, dass du deinen Empfänger flashst/aktualisierst oder du ihn von einer früheren 2.x-Firmware über WiFi aktualisierst, stelle zuerst sicher, dass er Version 2.5.2 hat. Sobald 2.5.2 geflasht ist, kannst du ihn über WiFi auf 3.x aktualisieren.

    Wenn du ihn direkt auf 3.x flashst und während des WiFi-Flashens das Popup "Not Enough Space" erscheint, flashe den Empfänger zuerst auf 2.5.2 und dann auf 3.x.

    Wenn die Empfänger-Firmware bereits 3.x ist und du beim Flashen über WiFi trotzdem den Fehler "Not Enough Space" erhältst, stelle sicher, dass du die richtige Methode im Configurator auswählst (in diesem Fall via WiFi). Siehe die unten aufgeführten Schritte.

    Du kannst direkt auf 3.x über Passthrough oder über UART aktualisieren.

    Der Repartitioner ist nur für **TX**.

## Prüfe dein Target {#check-your-target}

Auf dem Markt gibt es mehr `ESP8285`-basierte Empfänger, da es eine massive Knappheit an `STM32`-Chips gibt. Diese unterstützen WiFi-Updates und lassen sich mit ein paar Tricks leicht unterscheiden. Der einfachste Weg ist, ob auf der Rückseite des RX (der Seite ohne die U.fl/SMD-Antenne) eine große weiße Komponente mit dem Label **RainSun** ist (siehe unten). Wenn sie nicht dort ist, hast du ein STM32-basiertes Target; wenn ja, hast du ein `_ESP_`-Target und kannst über WiFi aktualisieren!

<figure markdown>
![RainSun Antenna](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/antenna.jpg){ width=30% }
<figcaption>RainSun Antenna</figcaption>
</figure>

!!! Note
    Neuere Versionen des Empfängers haben auch die PCB-Wifi-Antenne und nicht die oben erwähnte RainSun-SMD-Antenne. Diese verwenden dasselbe ESP-basierte Target, nicht das STM-basierte Target.

## Verdrahten deines Empfängers {#wiring-up-your-receiver}

!!! attention Hinweis
    Es gibt Flugcontroller, die die RX-Pads auf `LOW` ziehen, was ESP-basierte Empfänger versehentlich in den `Bootloader Mode` versetzt. Eine fixe LED an diesen Empfängern, auch wenn das TX-Modul AUS ist, ist ein Zeichen, dass sie sich im Bootloader-Modus befinden. Wenn dies der Fall ist, verdrahte den Empfänger neu an einen anderen UART.

<figure markdown>
![NamimnoRC Flash](../../assets/images/Pinout-Flash.png){ width=80% }
<figcaption>Flash v1; ESP-based</figcaption>
![NamimnoRC Flash V2 SMD](../../assets/images/Namimno-Flash-RX-V2_S.png){ width=80% }
<figcaption>Flash V2 SMD; ESP-based</figcaption>
![NamimnoRC Flash V2 T](../../assets/images/Namimno-Flash-RX-V2_T.png){ width=80% }
<figcaption>Flash V2 T-Dipole; ESP-based</figcaption>
![NamimnoRC Flash V2 Diversity](../../assets/images/Namimno-Flash-RX-V2_D.png){ width=80% }
<figcaption>Flash V2 Diversity; ESP-based</figcaption>
</figure>

Die Bilder oben zeigen die Empfänger-Pinouts und ihre Verbindungen. Da wir es mit einer UART-Verbindung zu tun haben, geht RX am Empfänger an einen TX-Pad auf dem FC, und TX am Empfänger geht an einen uninvertierten RX-Pad auf dem FC.

Siehe die [Receiver Wiring]-Seite für eine eingehendere Anleitung und Troubleshooting-Prozeduren. Einige der folgenden Aktualisierungsprozeduren werden nicht durchlaufen, wenn dein Empfänger nicht richtig verdrahtet ist und sich nicht richtig verhält.

## Konfigurieren deines Flugcontrollers {#configuring-your-flight-controller}

Um deinen Flugcontroller richtig zu konfigurieren, gehe bitte durch die [Configure-FC-Seite](configuring-fc.md). Diese Einstellungen gelten für INAV, Betaflight und andere Flugcontroller-Software.

Der Ports-Tab sollte so eingerichtet sein, dass sich Serial RX auf dem UART befindet, an dem du den Empfänger gelötet hast.

Das Empfängerprotokoll ist `CRSF` mit `serialrx_inverted = off` und `serialrx_halfduplex = off`.

Die nächsten Schritte können nicht ordnungsgemäß fortfahren, und du wirst später Probleme haben, wenn eine davon anders gesetzt ist. Sobald du deine Flugcontroller-Software konfiguriert hast, schließe deren Configurator und ziehe das USB-Kabel vom FC oder deinem Computer ab und stecke es wieder an, um die Verbindung zu aktualisieren - so stellst du sicher, dass der Port nicht belegt ist.

Einige der folgenden Prozeduren werden nicht durchlaufen, insbesondere die via-Passthrough-Methode; oder dein Empfänger wird nicht voll funktionsfähig sein, wenn diese Einstellungen falsch sind.

## Aktualisieren deiner Empfänger-Firmware (ESP-basiert) {#updating-your-receiver-firmware-esp-based}

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough.png)
    </figure>

    1. Stelle sicher, dass du deine [Receiver Wiring] richtig erledigt hast und dass dein Flugcontroller [Configured] ist.

        !!! Warning "WICHTIGER SCHRITT!"
            Dies ist ein wichtiger Schritt und garantiert den Erfolg des Updates. Wenn du diese nicht erledigt hast, GEHE ZURÜCK zu diesen Seiten.

        - Trenne und schließe deine FC-Configurator-App (Betaflight Configurator, INAV Configurator usw.).
        - Mache einen Power-Cycle am Flugcontroller.
            - Wenn du eine LiPo angeschlossen hast, ziehe sie ab.
            - Ziehe das USB-Kabel vom Flugcontroller oder Computer ab und stecke es wieder an.
            - Schließe eine LiPo an, wenn dein Empfänger **nicht** mit nur angeschlossenem USB am Flugcontroller hochfährt. Stelle sicher, dass etwas Luftstrom über deinen Video-Sender (VTX) weht, um ihn kühl zu halten. Du kannst den VTX auch vorübergehend vom Flugcontroller trennen.

    2. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

        <br clear="right" />
    3. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device:
            - `NamimnoRC Flash ESP 2.4GHz RX`
            - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

    4. Setze die Flashing Method auf `BetaflightPassthrough`

        <figure markdown>
        ![via Passthrough](../../assets/images/Method_RX_Passthrough.png)
        </figure>

    5. Setze die [firmware options] für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
        - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
    6. Klicke auf die ++"Flash"++-Schaltfläche.

        <figure markdown>
        ![Flash]
        </figure>
        
    7. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    8. Die LED am Empfänger sollte nach ein paar Sekunden zum Langsam-Blink-LED-Muster zurückkehren.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>


=== "via UART"

    <figure markdown>
    ![via UART](../../assets/images/Method_RX_UART.png)
    </figure>

    1. Verbinde deinen Empfänger mit deinem UART-Adapter, wie im Bild unten gezeigt.

        <figure markdown>
        ![FTDI Wiring](../../assets/images/FTDIConn.png)
        </figure>

        - JA, du musst deinen Empfänger vom Flugcontroller trennen und ihn an einen UART-/FTDI-Adapter anschließen.

    2. Wenn dein Empfänger Boot-Pads anstelle eines Boot-Knopfs hat, löte die Boot-Pads zusammen oder verbinde sie mit Ground. Wenn dein Empfänger einen Boot-Knopf hat, finde ihn und drücke und halte ihn.

    3. Stecke deinen UART-Adapter in einen USB-Port an deinem Computer.
        - Die LED am Empfänger sollte fix aufleuchten. Wenn sie blinkt, wiederhole den vorherigen Schritt.
        - Sobald die LED am Empfänger fix leuchtet, lass die Taste am Empfänger wieder los, falls eine vorhanden ist.

        ??? Warning "Empfänger-LED bereits fix (klicken/antippen zum Erweitern)"
            Wenn die Empfänger-LED durch ein fehlgeschlagenes Update fix geworden ist und du über diese Methode neu flashst, musst du trotzdem den vorherigen Schritt tun: Den Empfänger manuell in den Bootloader-Modus versetzen. Dies stellt sicher, dass sich der Empfänger tatsächlich in einem Bootloader-Zustand befindet anstelle einer zufälligen Boot-Schleife.
        
    4. Bestimme, ob dein UART-Adapter korrekt als USB-zu-UART-Gerät erkannt wird.

        ![CP210x]{ align=right }

        - Windows-Nutzer können über den Geräte-Manager, Gerätegruppierung Ports, prüfen.
        - Treiber werden benötigt, wenn der UART-Adapter nicht korrekt erkannt wird. Dies wird durch ein gelbes Vorsichtsdreieck :material-alert-outline: im Geräte-Manager angezeigt.
        - Gängige USB-zu-UART-Adapter-Chips sind: [CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers?tab=downloads), [FTDI FT232](https://ftdichip.com/drivers/vcp-drivers/), [CH340](https://sparks.gogo.co.nz/ch340.html) und der [CH9102](https://sparks.gogo.co.nz/ch340.html) (Treiber-Download-Seiten verlinkt).

        <br clear="right" />

    5. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

        <br clear="right" />
    6. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device:
            - `NamimnoRC Flash ESP 2.4GHz RX`
            - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

    7. Setze die Flashing Method auf `UART`

        <figure markdown>
        ![via UART](../../assets/images/Method_RX_UART.png)
        </figure>

    8. Setze die [firmware options] für dein Gerät.
        - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
        - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
        - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
    9. Klicke auf die ++"Flash"++-Schaltfläche.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Warte, bis der Prozess fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

    11. Wenn dein Empfänger einen Boot-Pad anstelle eines Boot-Knopfs hat, trenne ihn unbedingt von Ground oder entferne die Lötzbrücke, die du in Schritt 2 gemacht hast.

    12. Die LED am Empfänger sollte nach ein paar Sekunden zum Langsam-Blink-LED-Muster zurückkehren.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>

=== "via WiFi"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_RX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "Achtung!"
            Diese Option ist nur möglich, wenn du deinen Empfänger zuvor nicht mit deinem Home WiFi SSID und Password geflasht oder konfiguriert hast oder er sich nicht mit besagtem WiFi-Netzwerk verbinden kann, weil der Router AUS ist oder nicht erreichbar.

        1. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
            ![Configurator Release]{ align=right }

            - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
            - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

            <br clear="right" />

        2. Wähle die Device Category und das Device target, die zu deiner Hardware passen.
            
            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        3. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Setze die [firmware options] für dein Gerät.
            - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
            - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
            - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
        5. Klicke auf die ++"Build"++-Schaltfläche.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Sobald der Build-Prozess fertig ist, sollte sich ein Temp-Ordner-Fenster mit deinen Firmware-Binärdateien öffnen.

            ![Temp RX]{ align=right }

            - Schließe diesen Temp-Ordner nicht, denn hier nimmst du deine Firmware in den späteren Schritten her. Wenn du planst, später dein Telefon oder Tablett zum Hochladen der Firmware-Datei zu verwenden, kopiere die Firmware-Datei auf dein Gerät.

            !!! tip HINWEIS
                Mit der Veröffentlichung von ExpressLRS 3.3.0 und ExpressLRS-Configurator 1.6.0 wird nur eine Datei angezeigt. Die Datei ist im gzip-Format (`firmware.bin.gz`). Verwende diese Datei so, wie sie ist, ohne sie zu entpacken oder zu entzippen.

            <br clear="right" />
            
        7. Versetze deinen Empfänger in den WiFi-Modus.

            === "using Auto WiFi mode"

                1. Schalte deinen Empfänger ein.
                            
                    - Wenn du eine LiPo anschließen musst, um deinen Empfänger einzuschalten:

                        - Stelle sicher, dass du die Verdrahtung aus dem [Receiver Wiring]-Schritt bereits geprüft hast.
                        - Stelle sicher, dass etwas Luftstrom über deinen Video-Sender (VTX) weht. Du kannst ihn auch vorübergehend vom Flugcontroller trennen.

                    - Wenn er bereits mit Strom versorgt und verbunden oder mit einem TX-Modul synchronisiert ist, schalte zuerst Radio und TX-Modul AUS und mache dann einen Power-Cycle (AUS, dann wieder EIN) am Empfänger.

                2. Lass es mindestens 60 Sekunden und die LED wechselt in ein Schnell-Blink-Muster oder ein Grünes-Atmen-LED-Muster (für Empfänger mit RGB-LED), was anzeigt, dass sie jetzt im WiFi-Modus ist.

                    - Die Auto-WiFi-On-Interval-Einstellung steuert, wie lange das Gerät wartet, um den WiFi-Modus zu starten, wenn es hochgefahren ist und keine gültigen CRSF-Pakete erhält.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    Diese Methode funktioniert nur, wenn dein Empfänger bereits mit deinem TX-Modul synchronisiert und gebunden ist.

                1. Drücke die ++"SYS"++-Taste auf deinem Radio.
                    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
                    - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.
                2. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.
                    - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](../transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.
                3. Drücke ++enter++, um es zu laden.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, kehre zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite zurück und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
                4. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
                5. Wähle `Enable RX WiFi` und drücke ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. Die Empfänger-LED wechselt in ein Schnell-Blink-Muster oder ein Grünes-Atmen-LED-Muster (für Empfänger mit RGB-LED), was anzeigt, dass sie jetzt im WiFi-Modus ist.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "Mein Empfänger hat eine fixe LED und geht nicht in den WiFi-Modus! (klicken/antippen zum Erweitern)"
                Gehe zurück zum [Receiver Wiring]-Schritt.
                
                Wenn du zuvor versucht hast, deinen Empfänger zu aktualisieren, besteht die Möglichkeit, dass er soft-bricked wurde. Gehe die [Unbricking]-Prozedur durch, um ihn wiederherzustellen.

        8. Scanne mit einem WiFi-fähigen Gerät wie deinem Smartphone oder Laptop nach dem `ExpressLRS RX` Access Point. Verbinde dich mit diesem Access Point.

            ![WiFi Hotspot](../../assets/images/WifiHotspot.png){ align=right }

            - Wenn dein Empfänger mit deinem Home WiFi SSID und Password geflasht oder konfiguriert ist und sich mit diesem WiFi-Netzwerk verbinden kann, wird der Access Point nicht angezeigt.
            - `expresslrs` ist das Password für diesen Access Point.

            ??? question "Wo ist der Access Point? (klicken/antippen zum Erweitern)"
                Wenn du den Access Point nicht finden kannst, stelle sicher, dass das Gerät, das du verwendest, fähig ist, sich mit 2.4GHz-WiFi-Netzwerken zu verbinden. Versuche außerdem, die Geräte näher zusammenzubringen.

                Wenn du den Access Point immer noch nicht finden kannst, hast du ihn wahrscheinlich zuvor mit deinem WiFi-SSID und Password gesetzt, und er hat sich mit deinem WiFi-Netzwerk verbunden.

            <br clear="right" />

        9. Öffne nach der Verbindung mit dem `ExpressLRS RX` Access Point ein Browser-Fenster und tippe die IP-Adresse `10.0.0.1` in die Adressleiste und drücke ++enter++. Die ExpressLRS-Web-UI wird geladen.
        10. Aktiviere den `Update`-Tab.

            <figure markdown>
            ![Web UI Banner]
            </figure>

            - Wenn dein Empfänger noch eine frühere Firmware-Version hat, gibt es keinen Update-Tab, und stattdessen musst du nach unten scrollen, um den Firmware-Update-Abschnitt zu finden.

            <figure markdown>
            ![Old File Upload]
            </figure>

        11. Ziehe die Firmware-Datei aus dem Temp-Ordner in das File-Upload-Feld.
            - Du kannst auch die Browse- oder Choose-File-Schaltfläche verwenden und selbst nach der Datei suchen, besonders wenn du sie in einem früheren Schritt woanders hin kopiert/verschoben hast.
        12. Klicke auf die ++"Update"++-Schaltfläche, um die Aktualisierungsprozedur zu starten.
        13. Warte, bis die Firmware-Datei hochgeladen und in dein Gerät geflasht wurde. Es dauert nur ein bis zwei Minuten, und du wirst die Success-Popup-Nachricht sehen.

            <figure markdown>
            ![Success WiFi]
            </figure>

        14. Die LED am Empfänger sollte nach ein paar Sekunden zum Langsam-Blink-LED-Muster zurückkehren.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Manual Upload via Local WiFi"

        !!! Info "Achtung!"
            Diese Option ist nur möglich, wenn du deinen Empfänger zuvor mit deinem Home WiFi SSID und Password geflasht oder konfiguriert hast und das Gerät sich mit besagtem WiFi-Netzwerk verbinden kann.

        1. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
            ![Configurator Release]{ align=right }

            - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
            - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

            <br clear="right" />
        2. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        3. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Setze die [firmware options] für dein Gerät.
            - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
            - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
            - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
        5. Klicke auf die ++"Build"++-Schaltfläche.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Sobald der Build-Prozess fertig ist, sollte sich ein Temp-Ordner-Fenster mit deinen Firmware-Binärdateien öffnen.
            ![Temp RX]{ align=right }

            - Schließe diesen Temp-Ordner nicht, denn hier nimmst du deine Firmware in den späteren Schritten her. Wenn du planst, später dein Telefon oder Tablett zum Hochladen der Firmware-Datei zu verwenden, kopiere die Firmware-Datei auf dein Gerät.

            !!! tip HINWEIS
                Mit der Veröffentlichung von ExpressLRS 3.3.0 und ExpressLRS-Configurator 1.6.0 wird nur eine Datei angezeigt. Die Datei ist im gzip-Format (`firmware.bin.gz`). Verwende diese Datei so, wie sie ist, ohne sie zu entpacken oder zu entzippen.

            <br clear="right" />

        7. Versetze deinen Empfänger in den WiFi-Modus.

            === "using Auto WiFi mode"

                1. Schalte deinen Empfänger ein.
                            
                    - Wenn du eine LiPo anschließen musst, um deinen Empfänger einzuschalten:

                        - Stelle sicher, dass du die Verdrahtung aus dem [Receiver Wiring]-Schritt bereits geprüft hast.
                        - Stelle sicher, dass etwas Luftstrom über deinen Video-Sender (VTX) weht. Du kannst ihn auch vorübergehend vom Flugcontroller trennen.

                    - Wenn er bereits mit Strom versorgt und verbunden oder mit einem TX-Modul synchronisiert ist, schalte zuerst Radio und TX-Modul AUS und mache dann einen Power-Cycle (AUS, dann wieder EIN) am Empfänger.

                2. Lass es mindestens 60 Sekunden und die LED wechselt in ein Schnell-Blink-Muster oder ein Grünes-Atmen-LED-Muster (für Empfänger mit RGB-LED), was anzeigt, dass sie jetzt im WiFi-Modus ist.

                    - Die Auto-WiFi-On-Interval-Einstellung steuert, wie lange das Gerät wartet, um den WiFi-Modus zu starten, wenn es hochgefahren ist und keine gültigen CRSF-Pakete erhält.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    Diese Methode funktioniert nur, wenn dein Empfänger bereits mit deinem TX-Modul synchronisiert und gebunden ist.

                1. Drücke die ++"SYS"++-Taste auf deinem Radio.
                    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
                    - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.
                2. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.
                    - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](../transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.
                3. Drücke ++enter++, um es zu laden.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, kehre zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite zurück und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
                4. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
                5. Wähle `Enable RX WiFi` und drücke ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. Die Empfänger-LED wechselt in ein Schnell-Blink-Muster oder ein Grünes-Atmen-LED-Muster (für Empfänger mit RGB-LED), was anzeigt, dass sie jetzt im WiFi-Modus ist.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "Mein Empfänger hat eine fixe LED und geht nicht in den WiFi-Modus! (klicken/antippen zum Erweitern)"
                Gehe zurück zum [Receiver Wiring]-Schritt.
                
                Wenn du zuvor versucht hast, deinen Empfänger zu aktualisieren, besteht die Möglichkeit, dass er soft-bricked wurde. Gehe die [Unbricking]-Prozedur durch, um ihn wiederherzustellen.

        8. Wenn dein Empfänger jetzt im WiFi-Modus ist und er sich mit deinem lokalen WiFi-Netzwerk verbinden konnte, öffne ein Browser-Fenster auf einem beliebigen WiFi-fähigen Gerät, das ebenfalls mit demselben lokalen WiFi-Netzwerk verbunden ist. Tippe die Adresse http://elrs_rx.local in die Adressleiste deines Browsers. Die ExpressLRS-Web-UI sollte laden.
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

        9. Aktiviere den `Update`-Tab.

            <figure markdown>
            ![Web UI Banner]
            </figure>

            - Wenn dein Empfänger noch eine frühere Firmware-Version hat, gibt es keinen Update-Tab, und stattdessen musst du nach unten scrollen, um den Firmware-Update-Abschnitt zu finden.

            <figure markdown>
            ![Old File Upload]
            </figure>

        10. Ziehe die Firmware-Datei aus dem Temp-Ordner in das File-Upload-Feld.
            - Du kannst auch die Browse- oder Choose-File-Schaltfläche verwenden und selbst nach der Datei suchen, besonders wenn du sie in einem früheren Schritt woanders hin kopiert/verschoben hast.
        11. Klicke auf die ++"Update"++-Schaltfläche, um die Aktualisierungsprozedur zu starten.
        12. Warte, bis die Firmware-Datei hochgeladen und in dein Gerät geflasht wurde. Es dauert nur ein bis zwei Minuten, und du wirst die Success-Popup-Nachricht sehen.

            <figure markdown>
            ![Success WiFi]
            </figure>

        13. Die LED am Empfänger sollte nach ein paar Sekunden zum Langsam-Blink-LED-Muster zurückkehren.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Auto Upload"

        !!! Info "Achtung!"
            Diese Option ist nur möglich, wenn du deinen Empfänger zuvor mit deinem Home WiFi SSID und Password geflasht oder konfiguriert hast und das Gerät sich mit besagtem WiFi-Netzwerk verbinden kann.
            
            MDNS muss ebenfalls funktionieren, damit dein Browser die Adresse http://elrs_rx.local auflösen und die ExpressLRS-Web-UI von besagter Adresse laden kann.

        1. Versetze deinen Empfänger in den WiFi-Modus.

            === "using Auto WiFi mode"

                1. Schalte deinen Empfänger ein.
                            
                    - Wenn du eine LiPo anschließen musst, um deinen Empfänger einzuschalten:

                        - Stelle sicher, dass du die Verdrahtung aus dem [Receiver Wiring]-Schritt bereits geprüft hast.
                        - Stelle sicher, dass etwas Luftstrom über deinen Video-Sender (VTX) weht. Du kannst ihn auch vorübergehend vom Flugcontroller trennen.

                    - Wenn er bereits mit Strom versorgt und verbunden oder mit einem TX-Modul synchronisiert ist, schalte zuerst Radio und TX-Modul AUS und mache dann einen Power-Cycle (AUS, dann wieder EIN) am Empfänger.

                2. Lass es mindestens 60 Sekunden und die LED wechselt in ein Schnell-Blink-Muster oder ein Grünes-Atmen-LED-Muster (für Empfänger mit RGB-LED), was anzeigt, dass sie jetzt im WiFi-Modus ist.

                    - Die Auto-WiFi-On-Interval-Einstellung steuert, wie lange das Gerät wartet, um den WiFi-Modus zu starten, wenn es hochgefahren ist und keine gültigen CRSF-Pakete erhält.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    Diese Methode funktioniert nur, wenn dein Empfänger bereits mit deinem TX-Modul synchronisiert und gebunden ist.

                1. Drücke die ++"SYS"++-Taste auf deinem Radio.
                    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
                    - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.
                2. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.
                    - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](../transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.
                3. Drücke ++enter++, um es zu laden.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, kehre zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite zurück und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
                4. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
                5. Wähle `Enable RX WiFi` und drücke ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. Die Empfänger-LED wechselt in ein Schnell-Blink-Muster oder ein Grünes-Atmen-LED-Muster (für Empfänger mit RGB-LED), was anzeigt, dass sie jetzt im WiFi-Modus ist.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "Mein Empfänger hat eine fixe LED und geht nicht in den WiFi-Modus! (klicken/antippen zum Erweitern)"
                Gehe zurück zum [Receiver Wiring]-Schritt.
                
                Wenn du zuvor versucht hast, deinen Empfänger zu aktualisieren, besteht die Möglichkeit, dass er soft-bricked wurde. Gehe die [Unbricking]-Prozedur durch, um ihn wiederherzustellen.

        2. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
            ![Configurator Release]{ align=right }

            - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
            - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

            <br clear="right" />
        3. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        4. Setze die Flashing Method auf `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        5. Setze die [firmware options] für dein Gerät.
            - Regulatory Domain (Pflicht. Wähle die Domain, die für den Ort oder das Land passt, in dem du fliegst).
            - Binding Phrase (Optional, aber dringend empfohlen. Notiere diese Phrase, da sie auf deinen anderen Geräten die gleiche sein sollte, sonst binden oder synchronisieren sie nicht).
            - Local WiFi Network Credentials (Optional. Werden beim nächsten Mal verwendet, wenn das Gerät in den WiFi-Modus geht).
        6. Klicke auf die ++"Flash"++-Schaltfläche.

            <figure markdown>
            ![Flash]
            </figure>
        
        7. Warte, bis der Upload fertig ist. Ein grüner Success-Balken wird im ExpressLRS-Configurator angezeigt.

            <figure markdown>
            ![Wifi Update Log](../../assets/images/WifiUpdateLog.png)
            </figure>

        8. Die LED am Empfänger sollte nach ein paar Sekunden zum Langsam-Blink-LED-Muster zurückkehren.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

## Aktualisieren deiner Empfänger-Firmware (STM-basiert) {#updating-your-receiver-firmware-stm-based}

!!! warning "Achtung"
    ExpressLRS 4.x unterstützt STM32-basierte Hardware nicht mehr. Dies umfasst die Happymodel PP, ES915 Tx und Rx, frühe NamimnoRC Flash und Voyager, FrSky R9-, SIYI- und ImmersionRC-Hardware.

    Die begrenzten Rechenressourcen und Funktionslücken (WiFi, Bluetooth, Backpacks) der STM32-Plattform ergaben eine minderwertige Version von ExpressLRS, die für das Dev-Team eine unverhältnismäßige Wartungslast erforderte.

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Stelle sicher, dass du deine [Receiver Wiring] richtig erledigt hast und dass dein Flugcontroller [Configured] ist.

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
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash STM 2.4GHz RX`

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

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Trenne den Empfänger von deinem Flugcontroller.

    2. Verdrahte den Empfänger an einen STLink-V2-Dongle. Finde die CLK-, DIO-, 3v3- und Gnd-Pads und verdrahte sie mit den entsprechenden Pins des Dongles.

    3. Starte den [ExpressLRS-Configurator](../installing-configurator.md) auf deinem Computer.
        ![Configurator Release]{ align=right }

        - Stelle sicher, dass `Official Releases` im horizontalen Tab aktiv ist.
        - Stelle sicher, dass du die Released-Version auswählst, die du in deinen Empfänger flashen willst.

        <br clear="right" />
    4. Wähle die Device Category und das Device target, die zu deiner Hardware passen.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash STM 2.4GHz RX`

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

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp RX]: ../../assets/images/build-temp-rx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[Web UI Banner]: ../../assets/images/web-update-rx.png
[Success WiFi]: ../../assets/images/receiverWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[Receiver Wiring]: ../receivers/wiring-up.md
[Unbricking]: ../unbricking.md
[Configured]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
