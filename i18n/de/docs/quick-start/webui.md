---
template: main.html
description: Die ExpressLRS-Web-UI ist ein wesentlicher Bestandteil des ExpressLRS-Ökosystems. WiFi-Updates und Konfiguration können darüber erledigt werden.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## So gelangst du zur Web UI {#how-to-get-to-the-web-ui}
=== "Receivers"
   
    1. Versetze deinen Empfänger in den WiFi-Modus.

        === "Auto WiFi On"

            1. Stelle sicher, dass dein Radio mit deinem TX-Modul AUS ist.

            2. Mache einen Power-Cycle an deinem Empfänger (schalte es AUS und dann wieder EIN). Die Empfänger-LED sollte langsam blinken, wie unten gezeigt. 
        
                <figure markdown>
                ![RX wartet](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
                </figure>

                ??? warning "Empfänger-LED blinkt nicht! (klicken/antippen zum Erweitern)"
                    Wenn es eine fixe LED hat, befindet es sich möglicherweise im Bootloader-Modus, wenn du es gerade erst verdrahtet hast. [Verdrahte](../quick-start/receivers/wiring-up.md) deinen Empfänger an einem anderen UART neu. Wenn du versucht hast, es vorher zu aktualisieren, könnte es soft-bricked sein. Folge der [Unbricking](../quick-start/unbricking.md)-Prozedur, um es wieder in einen normalen Zustand zu versetzen.

            3. Warte etwa 60 Sekunden oder bis die Empfänger-LED schnell blinkt oder abwechselnd grün oder gelb blinkt, was anzeigt, dass sie jetzt im WiFi-Modus ist.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>ESP8285-basierter Empfänger mit einfarbiger LED</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>ESP32-basierter Empfänger mit RGB-LED</figcaption>
                </figure>


        === "via Lua Script"
            1. Stelle sicher, dass Empfänger und TX-Modul synchronisiert und gebunden sind. Die RSSI-Anzeigen auf deinem Radio-Bildschirm sollten sichtbar sein und die Empfänger-LED sollte fix sein, wie gezeigt.

                <figure markdown>
                ![RX gebunden](../assets/images/LED_ON.gif)
                </figure>

            2. Drücke die ++"SYS"++-Taste auf deinem Radio.
                - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
                - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.
            3. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.

                <figure markdown>
                ![Lua Script]
                </figure>

                - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](./transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.
            4. Drücke ++enter++, um es zu laden.

                <figure markdown >
                ![Lua Running]
                </figure> 

                - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, gehe zurück zur [Radio-Vorbereitung](./transmitters/tx-prep.md)-Seite und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
                - Es sollte ein C in der oberen rechten Ecke des Lua Script sein, was anzeigt, dass TX-Modul und Empfänger verbunden sind.
            5. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
            6. Wähle `Enable RX WiFi` und drücke ++enter++.

                <figure markdown>
                ![Lua WiFi RX]
                </figure>

            7. Der `WiFi Running`-Bildschirm wird kurz angezeigt. Dein Empfänger befindet sich jetzt im WiFi-Modus, was durch die schnell blinkende LED angezeigt wird.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>ESP8285-basierter Empfänger mit einfarbiger LED</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>ESP32-basierter Empfänger mit RGB-LED</figcaption>
                </figure>

                !!! info Hinweis
                    Es ist normal, dass der Empfänger vom TX-Modul getrennt wird, sobald er im WiFi-Modus ist. Du wirst dein Radio "Telemetry Lost" ankündigen hören, wenn du das Sound-Pack auf deiner Radio-SD-Karte hast.


        === "via Button"
            1. Wenn dein Empfänger mit einem Boot-Knopf ausgestattet ist, kannst du diesen benutzen, um den Empfänger in den WiFi-Modus zu versetzen. 
                - Finde den Boot-Knopf an deinem Empfänger:

            	<figure markdown>
            	![betafpv SuperD](../assets/images/BetaFPVSuperD.png)
            	<figcaption>Beispiel-Empfänger mit Boot-Knopf</figcaption>
            	</figure>
			
            2. Drücke und halte den Boot-Knopf am Empfänger für 5 Sekunden. Die LED sollte schnell zu blinken beginnen, was anzeigt, dass der Empfänger im WiFi-Modus ist.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>ESP8285-basierter Empfänger mit einfarbiger LED</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>ESP32-basierter Empfänger mit RGB-LED</figcaption>
                </figure>
				
    4. Scanne nach dem `ExpressLRS RX` Access Point. 
        ![WiFi-Hotspot](../assets/images/WifiHotspot.png){ align=right }

        - Wenn dein Empfänger zuvor mit deinem Home WiFi SSID und Password geflasht wurde und er sich mit diesem WiFi-Netzwerk verbinden kann, wird der Access Point nicht angezeigt.
        - `expresslrs` ist das Password für diesen Access Point.

        <br clear="right" />

    3. Lade die Web UI in deinem Browser mit diesen Adressen:
        - http://10.0.0.1/ - Wenn du dich mit dem `ExpressLRS RX` Access Point verbunden hast

            !!! Note
                Diese IP-Adresse wird auch oft von einigen Routern verwendet. Computer mit einer Ethernet-Verbindung zu ihren Routern werden feststellen, dass diese Seite die ExpressLRS-Web-UI nicht lädt und stattdessen das Konfigurations-Dashboard ihres Routers oder ISP-Modems lädt.

                Wir empfehlen, zuerst vom Netzwerk zu trennen oder stattdessen ein anderes Gerät zu versuchen, z. B. Smartphone oder Tablet.

            !!! Note
                Auf einigen Geräten könnte eine Netzwerk-Anmelde-Prompt erscheinen. Daraufzuklicken zeigt oft eine unvollständige Version der Web-UI, die sich nicht wie erwartet verhält. Bitte navigiere stattdessen manuell zu http://10.0.0.1/ in deinem Browser.

        - http://elrs_rx.local - Wenn du zuvor beim Flashen deinen Home WiFi SSID und Password in deinem Empfänger gesetzt hast.

            !!! Note
                Wenn dein Browser diese Adresse nicht auflösen kann, ist MDNS wahrscheinlich auf deinem Computer oder Netzwerk nicht eingerichtet und funktioniert nicht.

            ??? tip "Statt dessen die IP-Adresse verwenden! (klicken/antippen zum Erweitern)"
                === "The `arp` Command"

                    1. Öffne ein Eingabeaufforderungsfenster auf deinem Computer.
                    2. Führe den Befehl `arp -a` aus, der alle Geräte im Netzwerk auflistet.
                    3. Probiere jede der als `Dynamic` markierten IP-Adressen als URL in deinem Browser, bis du zur ExpressLRS-Web-UI gelangst.

                === "Router DHCP List"
                    1. Logge dich in dein Router-Dashboard ein.
                    2. Prüfe die DHCP-Liste und suche das Gerät "elrs".
                    3. Notiere die IP-Adresse, die von deinem router gegeben wird.
                    4. Verwende diese IP-Adresse in deinem Browser als URL.
    
=== "TX Modules"

    1. Versetze dein Modul in den WiFi-Modus.

        === "via ExpressLRS Lua Script" 

            1. Drücke die ++"SYS"++-Taste auf deinem Radio.
                - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
                - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.
            2. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.

                <figure markdown>
                ![Lua Script]
                </figure>

                - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](./transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.
            3. Drücke ++enter++, um es zu laden.

                <figure markdown >
                ![Lua Running]
                </figure> 

                - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, gehe zurück zur [Radio-Vorbereitung](./transmitters/tx-prep.md)-Seite und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
            4. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
            5. Wähle `Enable WiFi` und drücke ++enter++.

                <figure markdown>
                ![Lua WiFi]
                </figure>

            6. Der `WiFi Running`-Bildschirm wird angezeigt. Dein TX-Modul befindet sich jetzt im WiFi-Modus.
                - Wenn das Script gestoppt hat und einen Syntax Error anzeigt, keine Sorge. Das Modul ist immer noch im WiFi-Modus. Der Syntax Error könnte daran liegen, dass du ein älteres Radio, eine ältere EdgeTX/OpenTX-Firmware oder beides hast. Es könnte auch daran liegen, dass dein TX-Modul eine frühere Firmware-Version hat und du ein neueres Lua Script verwendest.

        === "External Module detached from Radio"

            1. Trenne dein TX-Modul von der Radio-Modulbay und versorge es entweder über eine externe Stromquelle (2S) oder indem du ein USB-Kabel in seinen USB-Port steckst.
            2. Lass es 60 Sekunden und die RGB-LED wechselt in ein Grünes-Atmen-LED-Muster, was anzeigt, dass es jetzt im WiFi-Modus ist.
                - TX-Modulle mit einem OLED-Bildschirm zeigen ebenfalls eine Nachricht bezüglich des WiFi-Modus.

    2. Scanne nach dem `ExpressLRS TX` Access Point. 
        ![WiFi-Hotspot](../assets/images/WifiHotspotTX.png){ align=right }

        - Wenn dein TX-Modul zuvor mit deinem Home WiFi SSID und Password geflasht wurde und es sich mit diesem WiFi-Netzwerk verbinden kann, wird der Access Point nicht angezeigt.
        - `expresslrs` ist das Password für diesen Access Point.

        <br clear="right" />

    3. Lade die Web UI in deinem Browser mit diesen Adressen:
        - http://10.0.0.1/ - Wenn du dich mit dem `ExpressLRS TX` Access Point verbunden hast

            !!! Note
                Diese IP-Adresse wird auch oft von einigen Routern verwendet. Computer mit einer Ethernet-Verbindung zu ihren Routern werden feststellen, dass diese Seite die ExpressLRS-Web-UI nicht lädt und stattdessen das Konfigurations-Dashboard ihres Routers oder ISP-Modems lädt.

                Wir empfehlen, zuerst vom Netzwerk zu trennen oder stattdessen ein anderes Gerät zu versuchen, z. B. Smartphone oder Tablet.

            !!! Note
                Auf einigen Geräten könnte eine Netzwerk-Anmelde-Prompt erscheinen. Daraufzuklicken zeigt oft eine unvollständige Version der Web-UI, die sich nicht wie erwartet verhält. Bitte navigiere stattdessen manuell zu http://10.0.0.1/ in deinem Browser.

        - http://elrs_tx.local - Wenn du zuvor beim Flashen deinen Home WiFi SSID und Password in deinem TX-Modul gesetzt hast.

            !!! Note
                Wenn dein Browser diese Adresse nicht auflösen kann, ist MDNS wahrscheinlich auf deinem Computer oder Netzwerk nicht eingerichtet und funktioniert nicht.

            ??? tip "Statt dessen die IP-Adresse verwenden! (klicken/antippen zum Erweitern)"
                === "The `arp` Command"

                    1. Öffne ein Eingabeaufforderungsfenster auf deinem Computer.
                    2. Führe den Befehl `arp -a` aus, der alle Geräte im Netzwerk auflistet.
                    3. Probiere jede der als `Dynamic` markierten IP-Adressen als URL in deinem Browser, bis du zur ExpressLRS-Web-UI gelangst.

                === "Router DHCP List"
                    1. Logge dich in dein Router-Dashboard ein.
                    2. Prüfe die DHCP-Liste und suche das Gerät "elrs".
                    3. Notiere die IP-Adresse, die von deinem router gegeben wird.
                    4. Verwende diese IP-Adresse in deinem Browser als URL.

## Die ExpressLRS-Web-UI erklärt {#the-expresslrs-web-ui-explained}

Die ExpressLRS-Web-UI ist ein wesentlicher Bestandteil des ExpressLRS-Ökosystems. In früheren Projektversionen besteht ihre Hauptnutzung darin, die ExpressLRS-Firmware zu aktualisieren und Logging oder Debugging (bei ausgewählter Hardware) zu erledigen.

ExpressLRS 3.0 hat die Fähigkeiten der ExpressLRS-Web-UI weiter erweitert. Nutzer können Firmware-Parameter ändern, einschließlich der Binding-Phrase, des Empfängerprotokolls, der Regulatory Domain (auf 900MHz-Geräten) und mehr.

ExpressLRS 4.0 verbessert dies mit einem neuen Layout, das es erlaubt, dem Nutzer mehr Abschnitte oder Seiten zu zeigen, einschließlich der zuvor verborgenen Hardware-Layout-Seite.

=== "ExpressLRS 4.0+ Web UI"
    ## ExpressLRS 4.0 Web UI {#expresslrs-40-web-ui}

    ExpressLRS 4.0 brachte Änderungen daran, wie die ExpressLRS-Web-UI präsentiert wird, zusammen mit einigen QOL-Updates. Das Layout hat sich geändert und zieht ein vertikales Navigationsmenü vor, um viel mehr zu zeigen, einschließlich des Zugriffs auf zuvor "versteckte" Seiten und Optionen.

    ### Information-Tab {#information-tab}
    Dieser Tab zeigt die grundlegenden Informationen über das Gerät, einschließlich Hardware-Name, Firmware-Version, GitHub-Commit-Hash, Radio-Chip, Regulatory Domain, Binding-UID und allen Optionen, die von den Standard- oder geflashten Einstellungen geändert wurden.

    <figure markdown>
    ![Information-Tab](../assets/images/webui/information.png)
    </figure>

    ### Binding-Tab {#binding-tab}

    Benutze diesen Tab, um die Binding-Phrase oder UID auf deinem ExpressLRS-Gerät zu aktualisieren. Geräte mit der gleichen Binding-Phrase und folglich der gleichen UID sind zusammen gebunden und sollten sich beim Hochfahren verbinden und synchronisieren.

    Traditionell gebundene Empfänger erhalten die letzten vier UID-Zahlen vom TX und werden ebenfalls in diesem Tab angezeigt.

    Standardmäßig wird die MAC der Hardware zur Bestimmung der UID verwendet.

    <figure markdown>
    ![RX Binding-Tab](../assets/images/webui/bindingRX.png)
    <figcaption>Binding-Tab der Empfänger-Web-UI</figcaption>
    </figure>

    <figure markdown>
    ![TX Binding-Tab](../assets/images/webui/bindingTX.png)
    <figcaption>Binding-Tab des TX-Modul-Web-UI</figcaption>
    </figure>

    ### Options-Tab {#options-tab}

    Dieser Tab beherbergt alle Runtime-Optionen für das Gerät. Runtime-Optionen sind Einstellungen, die du während des Firmware-Flashens gesetzt hast. Alle Änderungen, die in diesem Tab gemacht werden, werden von den in das Gerät geflashten Einstellungen überschrieben.

    <figure markdown>
    ![RX Options-Tab](../assets/images/webui/optionsRX.png)
    <figcaption>Options-Tab der Empfänger-Web-UI</figcaption>
    </figure>

    <figure markdown>
    ![TX Options-Tab](../assets/images/webui/optionsTX.png)
    <figcaption>Options-Tab des TX-Modul-Web-UI</figcaption>
    </figure>

    ### Connections-Tab {#connections-tab}

    Dieser Tab erlaubt es Nutzern, die Parameter jedes PWM-Output-Pins zu ändern und/oder sie einer anderen Funktion zuzuweisen. Siehe [PWM-Empfänger](../hardware/pwm-receivers.md) und [Serielle Protokolle](../software/serial-protocols.md) für mehr Informationen. Dieser Tab wird nur für Empfänger mit verfügbaren PWM-Ausgängen angezeigt.

    <figure markdown>
    ![Connections-Tab](../assets/images/webui/connections.png)
    </figure>

    ### Serial-Tab {#serial-tab}

    Dieser Tab erlaubt es Nutzern, das serielle Protokoll und die Baudrate eines UART-basierten Empfängers oder eines PWM-Empfängers zu ändern, der mit für den seriellen Ausgang gesetzten Pins konfiguriert ist. Siehe [Serielle Protokolle](../software/serial-protocols.md) für mehr Informationen.

    <figure markdown>
    ![Connections-Tab](../assets/images/webui/serial.png)
    </figure>

    ### Buttons-Tab {#buttons-tab}

    Dieser Tab erlaubt dir zu ändern, wie die Mode-Tasten an ausgewählten externen TX-Modulen arbeiten. Du kannst auch die LED-Farbe für jede der Tasten an Modulen mit separater Beleuchtung der Tasten ändern (wie beim RadioMaster Bandit oder Ranger).

    <figure markdown>
    ![Buttons-Tab](../assets/images/webui/buttons.png)
    </figure>

    Die Aktionen, die ausgeführt werden können, sind:

    - None (die Taste tut nichts; nützlich, wenn ein Nutzer nur eine einzelne Aktion auf der Taste möchte)
    - Increase Power (erhöht die Leistungsausgabe um eine Stufe, d. h. 25 -> 50mW, 50 -> 100mW usw.)
    - Go to VTX Band Menu (springt direkt zum Menü auf dem TFT/OLED-Display, falls vorhanden)
    - Go to VTX Channel Menu (springt direkt zum Menü auf dem TFT/OLED-Display, falls vorhanden)
    - Send VTX Settings (sendet die aktuellen VTX-Admin-Einstellungen an den FC/Backpack)
    - Start WiFi (startet sofort den WiFi-Modus)
    - Enter Binding Mode (teilt dem TX mit, Bind-Nachrichten zu senden)

    ### Import/Export-Tab {#importexport-tab}

    Dieser Tab erlaubt dir, die TX-Modul-Konfiguration pro Modell zu exportieren oder zu importieren. Siehe [Model Config Matching](../software/model-config-match.md).

    <figure markdown>
    ![Import/Export-Tab](../assets/images/webui/import-export.png)
    </figure>

    ### WiFi-Tab {#wifi-tab}

    Dieser Tab lässt dich die WiFi-Netzwerkverbindung des Geräts und ihr Verhalten im WiFi-Modus ändern.

    <figure markdown>
    ![WiFi-Tab](../assets/images/webui/wifi.png)
    </figure>

    ### Update-Tab {#update-tab}

    Der Update-Tab ist wo du die Firmware-Datei hochladen kannst, die der ExpressLRS-Configurator oder der ExpressLRS-Web-Flasher für dich vorbereitet hat.

    <figure markdown>
    ![Update-Tab](../assets/images/webui/update.png)
    </figure>

    ### Hardware Layout {#hardware-layout}

    Dieser Tab ist nur für fortgeschrittene Nutzer. Er enthält die Hardware-Pin-Zuweisungen, Anweisungen zur Stromverwaltung und Hardware-Fähigkeits-Definitionen. Editiere keine der Einstellungen hier, außer du weißt, was du tust, oder du wurdest angewiesen, es zu tun.

    !!! warning WARNUNG
        Editiere die Einstellungen hier NICHT, wenn du nicht weißt, wofür sie sind oder welche Auswirkungen sie auf deine Hardware haben. Das Max-Power-Level auf 2W zu setzen, wird deinen Nicht-PA-Empfänger nicht dazu bringen, mit 2W zu arbeiten. Es könnte so aussehen, als wäre er in 2W, aber er wird nicht mit 2W arbeiten.

    <figure markdown>
    ![HW-Layout-Tab](../assets/images/webui/hardware.png)
    </figure>

    ### Continuous Wave {#continuous-wave}

    Dieser Tab ist nur für fortgeschrittene Nutzer. Er erlaubt es einem Nutzer, den RF-Chip in einen Modus zu versetzen, in dem er eine kontinuierliche Welle auf der Mittenfrequenz sendet, wofür das Modul gemacht ist. Es kann helfen festzustellen, ob eine Frequenzverschiebung oder Abweichung von der idealen Frequenz vorliegt. Siehe [Kristall-Frequenzfehler](../hardware/crystal-frequency-error.md).

    <figure markdown>
    ![Kont. Welle](../assets/images/webui/continuouswave.png)
    </figure>

    ### LR1121 Firmware {#lr1121-firmware}

    Dieser Tab ist nur für fortgeschrittene Nutzer. Er erlaubt es einem Nutzer, den auf Dual-Band-Hardware verwendeten Semtech-LR1121-RF-Chip manuell zu flashen. ExpressLRS kann dies auch automatisch bei Bedarf tun.

    !!! warning WARNUNG
        Flashe den LR1121-RF-Chipsatz NICHT ohne vorherige Recherche oder Wissen. Das Flashen der falschen oder inkompatiblen Firmware macht dein Gerät unbrauchbar und erfordert möglicherweise ein erneutes Flashen über eine serielle Verbindung oder das abermalige Hochladen der richtigen RF-Chipsatz-Firmware.

    <figure markdown>
    ![LR1121 Fw](../assets/images/webui/lr1121fw.png)
    </figure>

=== "ExpressLRS 3.0+ Web UI"
    ## ExpressLRS 3.0 Web UI {#expresslrs-30-web-ui}

    ### Das Banner {#the-banner}

    <figure markdown>
        ![Web-UI-Banner](../assets/images/web-banner.png)
        <figcaption>Das ExpressLRS-Web-UI-Banner </figcaption>
    </figure>

    ### Der Options-Tab {#the-options-tab}

    Dieser Tab erlaubt es Nutzern, Firmware-Optionen zu ändern, ohne ihre Geräte neu zu flashen. Er erlaubt auch den Import und Export der Konfiguration von einem Gerät zum anderen, nützlich für das Einrichten von Backup-Ausrüstung.

    Optionen, die sowohl für Empfänger als auch TX-Module gemeinsam sind:

    - Binding Phrase: Tippe hier deine Binding-Phrase ein, wenn du sie entweder von der Werkseinstellung oder von einer früher geflashten Einstellung aus aktualisieren willst.

        !!! abstract "Sie ist leer!"
            Dieses Feld speichert die Binding-Phrase nicht im Klartext. Wenn du es wie gezeigt leer siehst, keine Sorge. Das nächste Feld, UID, hat die Information.

    - UID: Während du deine Binding-Phrase in das Feld oben tippst, wird dieses schreibgeschütztes Feld mit der UID-Übersetzung aktualisiert. Dies ist das, was tatsächlich in deinem Gerät gespeichert wird.

    - Regulatory Domain: Dies gilt nur für das 900MHz-System. Dieses Feld erlaubt es Nutzern, die Regulatory Domain für ihr Gerät zu ändern.

        !!! abstract "Was ist mit 2.4GHz?"
            Die EU_CE-Regulatory-Domain-Einstellung ist eine Compile-Time-Option und der LBT-Code muss eingebacken sein, damit sie richtig funktioniert.
    
    - WiFi "Auto On" Interval (in Sekunden): Dieses Feld erlaubt dir zu ändern, wie schnell WiFi automatisch aktiviert wird, wenn das Gerät hochgefahren wird und es kein gültiges CRSF-Signal (für TX-Module) oder Sync-Pakete (für Empfänger) erhält.

    === "Receiver Options"

        <figure markdown>
            ![Web-UI-Banner](../assets/images/web-options-rx.png)
            <figcaption>ExpressLRS Empfänger Options-Tab</figcaption>
        </figure>

        - UART Baud: Die Baudrate, mit der der Empfänger Signale an einen Flugcontroller oder andere seriell verbundene Geräte sendet und von ihnen empfängt. Unter normalen Umständen sollte diese Einstellung bei den standardmäßigen 420000 Baud bleiben.
        - Ausnahme: Wenn du KISS/Kiss-Ultra-Firmware ausführst, setze die UART-Baudrate des Empfängers auf 400000, da KISS diese Baudrate für CRSF verwendet.

        - Invert TX Pin: Diese Einstellung sollte unter normalen Umständen ebenfalls deaktiviert oder ungecheckt bleiben. Sie invertiert das CRSF-Signal, das aus dem TX-Pin des Empfängers kommt.
        - Empfänger, die an einen SBUS-Pad auf Flugcontrollern ohne zusätzliche uninvertierte RX-Pads angeschlossen werden, sollten diese Einstellung aktivieren. Zusätzlich wird in der Flugcontroller-Konfiguration der Befehl `set serialrx_inverted = on` benötigt.

        - Lock on First Connection: Diese Einstellung beschleunigt die Wiederverbindung eines Empfängers und TX-Moduls, wenn du deine RF-Mode/Paketrate nie änderst.

    === "TX Module Options"

        <figure markdown>
            ![Web-UI-Banner](../assets/images/web-options-tx.png)
            <figcaption>ExpressLRS TX-Modul Options-Tab</figcaption>
        </figure>

        - TLM Report Interval: Diese Einstellung steuert, wie oft Telemetrie-Pakete an das Radio zurückgesendet werden. 240LU ist die Standardeinstellung und ist für EdgeTX oder OpenTX bereits schnell.

        - UART Inverted: Lasse dies aktiviert oder gecheckt, wenn du dein TX-Modul an einem OpenTX- oder EdgeTX-Radio verwendest. Die S.Port-Pins in externen Modulbuchten sind invertierte bidirektionale Pins.

        - Fan Runtime (in Sekunden): Diese Einstellung steuert, wie lange der Lüfter am TX-Modul weiterspinnt, auch nachdem die aktuelle Sendeleistung des Moduls bereits Lower als die Fan-Threshold-Lua-Script-Einstellung ist.

    ### Der WiFi-Tab {#the-wifi-tab}

    <figure markdown>
    ![Web-UI-Banner](../assets/images/web-homenetwork.png)
    <figcaption>ExpressLRS Web-UI WiFi-Tab</figcaption>
    </figure>

    ### Der Model-Tab {#the-model-tab}

    <figure markdown>
    ![Web-UI-Banner](../assets/images/web-rxmodel.png)
    <figcaption>Model-Tab der ExpressLRS-Empfänger-Web-UI</figcaption>
    </figure>

    <figure markdown>
    ![Web-UI-Banner](../assets/images/web-pwmoutput.png)
    <figcaption>Output-Einstellungen der ExpressLRS-PWM-Empfänger-Web-UI</figcaption>
    </figure>

    ### Der Buttons-Tab {#the-buttons-tab}

    Dieser Abschnitt ist für externe TX-Module mit zwei Mode-Tasten verfügbar:

    - the RadioMaster Ranger
    - the RadioMaster Bandit
    - the RadioMaster Nomad
    - the BetaFPV Super G

    <figure markdown>
    ![Web-UI-Banner](../assets/images/web-buttonsTX.png)
    <figcaption>Buttons-Tab des ExpressLRS-TX-Moduls</figcaption>
    </figure>

    Die Aktionen, die ausgeführt werden können, sind:

    - None (die Taste tut nichts; nützlich, wenn ein Nutzer nur eine einzelne Aktion auf der Taste möchte)
    - Increase Power (erhöht die Leistungsausgabe um eine Stufe, d. h. 25 -> 50mW, 50 -> 100mW usw.)
    - Go to VTX Band Menu (springt direkt zum Menü auf dem TFT/OLED-Display, falls vorhanden)
    - Go to VTX Channel Menu (springt direkt zum Menü auf dem TFT/OLED-Display, falls vorhanden)
    - Send VTX Settings (sendet die aktuellen VTX-Admin-Einstellungen an den FC/Backpack)
    - Start WiFi (startet sofort den WiFi-Modus)
    - Enter Binding Mode (teilt dem TX mit, Bind-Nachrichten zu senden)

    ### Der Update-Tab {#the-update-tab}

    === "Receiver Update Tab"
        <figure markdown>
        ![Web-UI-Banner](../assets/images/web-update-rx.png)
        <figcaption>ExpressLRS Empfänger Update-Tab</figcaption>
        </figure>

    === "TX Module Update Tab"
        <figure markdown>
        ![Web-UI-Banner](../assets/images/web-update-tx.png)
        <figcaption>ExpressLRS TX-Modul Update-Tab</figcaption>
        </figure>

[Lua Script]: ../assets/images/lua1.jpg
[Lua Running]: ../assets/images/lua/config-bw.png
[Lua WiFi]: ../assets/images/lua/wifi-bw.png
[Lua WiFi RX]: ../assets/images/lua/wifi-bw-rx.png
