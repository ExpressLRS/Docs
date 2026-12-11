---
template: main.html
description: Lerne die Firmware-Version deines ExpressLRS-TX-Moduls kennen.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Warum musst du die Firmware-Version kennen? {#why-do-you-have-to-know-the-firmware-version}

Die ExpressLRS-Firmware-Version, die sich derzeit in deinen Geräten befindet, bestimmt, ob du auf eine neuere Version aktualisieren musst oder ob du deine Geräte einfach ohne Aktualisierung binden kannst. Für Neulinge im Hobby oder für jene, die gerade erst mit ExpressLRS anfangen, kann es etwas einschüchternd sein, ein neues Gerät zu flashen. 

Es wird weiterhin empfohlen, deine Ausrüstung auf die neueste Firmware-Version zu aktualisieren, um sicherzustellen, dass du alle Fehlerbehebungen und die neuesten Funktionen hast.

## Firmware-Version des Sender-Moduls {#transmitter-module-firmware-version}
Es gibt drei Methoden, um herauszufinden, welche Firmware-Version sich derzeit auf deinem Sender-Modul befindet

=== "via Lua Script"

    1. Drücke die ++"SYS"++-Taste auf deinem Radio.

        - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
        - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.

    2. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.

        - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](../transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.

    3. Drücke die ++enter++-Taste, um das Script zu aktivieren.

        <figure markdown >
        ![Lua Running]
        </figure> 

        - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, gehe zurück zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.

    4. Scrolle bis zum Ende der Seite und du solltest die Aktuelle Version sehen, die in dein TX-Modul geflasht ist.
        - Zeigt beide mit Firmware-Version 3.2.1 und dem Git-Hash 8dbbdb.

        <figure markdown>
        ![ExpressLRS Versionsinfo Farbe](../../assets/images/LuaColor-version_info.jpg)
        <figcaption>Versionszeile des ExpressLRS-Lua-Scripts auf Farbbildschirmen</figcaption>
        </figure>

        <figure markdown>
        ![ExpressLRS Versionsinfo S/W](../../assets/images/LuaBW-version_info.jpg)
        <figcaption>Versionszeile des ExpressLRS-Lua-Scripts auf Monochrombildschirmen</figcaption>
        </figure>

=== "via OLED Screen"

    Wenn dein externes TX-Modul mit einem Bildschirm ausgestattet ist, sollte der Startbildschirm die verschiedenen aktuell auf dem Modul konfigurierten Parameter zeigen. Er zeigt auch die aktuelle Firmware-Version, die in das Modul geflasht ist.

    <figure markdown>
    ![ExpressLRS Versionsinfo Farbe](../../assets/images/OLED-version_info.jpg)
    <figcaption>OLED-Bildschirm Versionszeile</figcaption>
    </figure>

=== "via Web UI"

    1. Versetze dein Modul in den WiFi-Modus.

        === "using the ExpressLRS Lua Script" 

            1. Drücke die ++"SYS"++-Taste auf deinem Radio.
                - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
                - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.
            2. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.
                - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](../transmitters/lua-howto.md) herunter und speichere es in deinem Scripts/Tools/-Ordner auf der Radio-SD-Karte.
            3. Drücke ++enter++, um es zu laden.
            
                <figure markdown >
                ![Lua Running]
                </figure> 

                - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, gehe zurück zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
            4. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
            5. Wähle `Enable WiFi` und drücke ++enter++.
            
                <figure markdown>
                ![Lua WiFi]
                </figure>
            
            6. Der `WiFi Running`-Bildschirm wird angezeigt. Dein TX-Modul befindet sich jetzt im WiFi-Modus.
                - Wenn das Script gestoppt hat und einen Syntax Error anzeigt, keine Sorge. Das Modul ist immer noch im WiFi-Modus. Der Syntax Error könnte daran liegen, dass du ein älteres Radio, eine ältere EdgeTX/OpenTX-Firmware oder beides hast. Es könnte auch daran liegen, dass dein TX-Modul eine frühere Firmware-Version hat und du ein neueres Lua Script verwendest.

        === "using Auto WiFi mode"

            1. Trenne dein TX-Modul von der Radio-Modulbay und versorge es entweder über eine externe Stromquelle (2S) oder indem du ein USB-Kabel in seinen USB-Port steckst.
            2. Lass es mindestens 60 Sekunden und die RGB-LED wechselt in ein Grünes-Atmen-LED-Muster, was anzeigt, dass es jetzt im WiFi-Modus ist.
                - Die Auto-WiFi-On-Interval-Einstellung steuert, wie lange das Gerät wartet, um den WiFi-Modus zu starten, wenn es hochgefahren ist und keine gültigen CRSF-Pakete erhält.
                - TX-Modulle mit einem OLED-Bildschirm zeigen ebenfalls eine Nachricht an, um anzuzeigen, dass sie im WiFi-Modus sind.

    2. Scanne nach dem `ExpressLRS TX` Access Point.
        ![WiFi Hotspot]{ align=right }

        - Wenn dein TX-Modul zuvor mit deinem Home WiFi SSID und Password geflasht wurde und es sich mit diesem WiFi-Netzwerk verbinden kann, wird der Access Point nicht angezeigt.
        - `expresslrs` ist das Password für diesen Access Point.

        ??? question "Wo ist der Access Point? (klicken/antippen zum Erweitern)"
            Wenn du den Access Point nicht finden kannst, stelle sicher, dass das Gerät, das du verwendest, fähig ist, sich mit 2.4GHz-WiFi-Netzwerken zu verbinden. Versuche außerdem, die Geräte näher zusammenzubringen.
                
            Wenn du den Access Point immer noch nicht finden kannst, hast du ihn wahrscheinlich zuvor mit deinem WiFi-SSID und Password gesetzt, und er hat sich mit deinem WiFi-Netzwerk verbunden.

        <br clear="right" />

    3. Lade die Web UI in deinem Browser mit diesen Adressen:
        - http://10.0.0.1/ - Wenn du dich mit dem `ExpressLRS TX` Access Point verbunden hast
            
            !!! Note
                Diese IP-Adresse wird auch oft von einigen Routern verwendet. Computer mit einer Ethernet-Verbindung zu ihren Routern werden feststellen, dass diese Seite die ExpressLRS-Web-UI nicht lädt und stattdessen das Konfigurations-Dashboard ihres Routers oder ISP-Modems lädt.

                Wir empfehlen, zuerst vom Netzwerk zu trennen oder stattdessen ein anderes Gerät zu versuchen, z. B. Smartphone oder Tablet.
        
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

    4. Das Banner der Web-UI sollte dir die Firmware-Version anzeigen, die in dein TX-Modul geflasht ist.

        <figure markdown>
        ![Web-UI-Banner](../../assets/images/web-banner.png)
        <figcaption>Das ExpressLRS-Web-UI-Banner </figcaption>
        </figure>

<hr />

Sobald du die Firmware-Version bestimmt hast, die derzeit in dein Sender-Modul geflasht ist, kannst du nun entscheiden, ob du sie beibehalten oder auf die neueste Version aktualisieren willst.

!!! Info "Versionierungsschema"
    Das ExpressLRS-Firmware-Versionierungsschema basiert auf dem [semantischen Versionierungsschema](https://semver.org/).

    Eine Version ist definiert oder formatiert als "Major.Minor.Patch"

        - major = großes neues Feature und/oder inkompatible Änderungen
        - minor = kleine Funktionen oder Verbesserungen und/oder neue Targets
        - patch = Fehlerbehebungen
    
    Diese erste Zahl in der Versions-Zeichenfolge sollte zwischen einem TX-Modul und einem Empfänger übereinstimmen.
    Examples:

    - ein TX-Modul mit der Versions-Zeichenfolge 3.1.2 wird sich mit einem Empfänger mit Firmware-Version 3.0.1 synchronisieren und funktionieren
    - ein TX-Modul mit der Versions-Zeichenfolge 3.2.0 wird sich NICHT mit einem Empfänger mit Firmware-Version 2.4.0 synchronisieren oder binden


Für die neueste ExpressLRS-Firmware-Version prüfe die [Releases-Seite auf GitHub](https://github.com/ExpressLRS/ExpressLRS/releases)

## Ich kenne die Version. Was jetzt? {#i-know-the-version-what-now}

=== "I have an old version"

    Siehe die [nächste Seite](../transmitters/updating.md) für die typische Aktualisierungsprozedur oder erweitere den Abschnitt `Updating Transmitters` des Menüs auf der linken Seite, wie unten zu sehen.

    <figure markdown>
    ![Menü Updating Transmitters](../../assets/images/menusectionUpdatingTransmitters.png)
    </figure>

    Du kannst auch die Suchleiste oben auf dieser Seite benutzen, um die spezifische Aktualisierungs-/Flash-Anleitung für dein TX-Modul zu suchen.

=== "I have a recent one"

    Siehe die [Binding-Prozedur](../binding.md), um dein TX-Modul mit deinem Empfänger zu synchronisieren.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw.png
[WiFi Hotspot]: ../../assets/images/WifiHotspotTX.png
