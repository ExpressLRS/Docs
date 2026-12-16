---
template: main.html
description: Lerne die Empfänger-Firmware-Version deines ExpressLRS-Empfängers kennen.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Warum musst du die Firmware-Version kennen? {#why-do-you-have-to-know-the-firmware-version}

Die ExpressLRS-Firmware-Version, die sich derzeit in deinen Geräten befindet, bestimmt, ob du auf eine neuere Version aktualisieren musst oder ob du deine Geräte einfach ohne Aktualisierung binden kannst. Für Neulinge im Hobby oder für jene, die gerade erst mit ExpressLRS anfangen, kann es etwas einschüchternd sein, ein neues Gerät zu flashen.

Es wird weiterhin empfohlen, deine Ausrüstung auf die neueste Firmware-Version zu aktualisieren, um sicherzustellen, dass du alle Fehlerbehebungen und die neuesten Funktionen hast.

## Empfänger-Firmware-Version {#receiver-firmware-version}

=== "via Web UI"

    1. Versetze deinen Empfänger in den WiFi-Modus.

        === "using Auto WiFi mode"

            1. Schalte deinen Empfänger ein. 
                            
                - Wenn du eine LiPo anschließen musst, um deinen Empfänger einzuschalten:

                    - Stelle sicher, dass du die Verdrahtung aus dem vorherigen Schritt bereits geprüft hast.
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

                - Wenn das Script auf einem "Loading..."-Bildschirm hängen bleibt, gehe zurück zur [Radio-Vorbereitung](../transmitters/tx-prep.md)-Seite und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.
            4. Scrolle nach unten und wähle `Wifi Connectivity`, dann drücke ++enter++.
            5. Wähle `Enable RX WiFi` und drücke ++enter++.
            
                <figure markdown>
                ![Lua WiFi]
                </figure>
            
            6. Die Empfänger-LED wechselt in ein Schnell-Blink-Muster oder ein Grünes-Atmen-LED-Muster (für Empfänger mit RGB-LED), was anzeigt, dass sie jetzt im WiFi-Modus ist.

                <figure markdown>
                ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                </figure>

    2. Scanne nach dem `ExpressLRS RX` Access Point. 
        ![WiFi Hotspot]{ align=right }

        - Wenn dein Empfänger zuvor mit deinem Home WiFi SSID und Password geflasht wurde und er sich mit diesem WiFi-Netzwerk verbinden kann, wird der Access Point nicht angezeigt.
        - `expresslrs` ist das Password für diesen Access Point.

        ??? question "Wo ist der Access Point? (klicken/antippen zum Erweitern)"
            Wenn du den Access Point nicht finden kannst, stelle sicher, dass das Gerät, das du verwendest, fähig ist, sich mit 2.4GHz-WiFi-Netzwerken zu verbinden. Versuche außerdem, die Geräte näher zusammenzubringen.
                
            Wenn du den Access Point immer noch nicht finden kannst, hast du ihn wahrscheinlich zuvor mit deinem WiFi-SSID und Password gesetzt, und er hat sich mit deinem WiFi-Netzwerk verbunden.

        <br clear="right" />

    3. Lade die Web UI in deinem Browser mit diesen Adressen:
        - http://10.0.0.1/ - Wenn du dich mit dem `ExpressLRS RX` Access Point verbunden hast
            
            !!! Note
                Diese IP-Adresse wird auch oft von einigen Routern verwendet. Computer mit einer Ethernet-Verbindung zu ihren Routern werden feststellen, dass diese Seite die ExpressLRS-Web-UI nicht lädt und stattdessen das Konfigurations-Dashboard ihres Routers oder ISP-Modems lädt.

                Wir empfehlen, zuerst vom Netzwerk zu trennen oder stattdessen ein anderes Gerät zu versuchen, z. B. Smartphone oder Tablet.
        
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

    4. Das Banner der Web-UI sollte dir die Firmware-Version anzeigen, die in deinen Empfänger geflasht ist.

        <figure markdown>
        ![Web UI Banner](../../assets/images/web-banner-rx.png)
        <figcaption>Das ExpressLRS-Web-UI-Banner </figcaption>
        </figure>

=== "via Lua Script"

    !!! Note
        Diese Methode funktioniert nur, wenn dein Empfänger bereits mit deinem TX-Modul synchronisiert und gebunden ist.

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

    4. Scrolle bis zum Ende der Seite und wähle `Other Devices`.

    5. Drücke die ++enter++-Taste, um den Ordner zu öffnen.

    6. Wähle das Empfänger-Gerät und drücke ++enter++, um seine Parameter abzufragen.

    7. Das Bild unten zeigt die Info zur Empfänger-Firmware-Version.
        - Zeigt, dass der Happymodel-EP-Empfänger die Firmware-Version 3.2.1 mit dem Git-Hash 8dbbdb hat.

        <figure markdown>
        ![ExpressLRS RX Version Info Color](../../assets/images/LuaColor-RXversion_info.jpg)
        <figcaption>Versionszeile des Empfängers auf Radio mit Farbdisplay</figcaption>
        </figure>

<hr />

Sobald du die Firmware-Version bestimmt hast, die derzeit in deinen Empfänger geflasht ist, kannst du nun entscheiden, ob du sie beibehalten oder auf die neueste Version aktualisieren willst.

!!! Info "Versionierungsschema"
    Das ExpressLRS-Firmware-Versionierungsschema basiert auf dem [semantischen Versionierungsschema](https://semver.org/).

    Eine Version ist definiert oder formatiert als "Major.Minor.Patch"

        - major = großes neues Feature und/oder inkompatible Änderungen
        - minor = kleine Funktionen oder Verbesserungen und/oder neue Targets
        - patch = Fehlerbehebungen
    
    Diese erste Zahl in der Versions-Zeichenfolge sollte zwischen einem TX-Modul und einem Empfänger übereinstimmen.
    Examples:

    - ein Empfänger mit der Versions-Zeichenfolge 3.1.2 wird sich mit einem TX-Modul mit Firmware-Version 3.0.1 synchronisieren und funktionieren
    - ein Empfänger mit der Versions-Zeichenfolge 3.2.0 wird sich NICHT mit einem TX-Modul mit Firmware-Version 2.4.0 synchronisieren oder binden


Für die neueste ExpressLRS-Firmware-Version prüfe die [Releases-Seite auf GitHub](https://github.com/ExpressLRS/ExpressLRS/releases)

## Ich kenne die Version. Was jetzt? {#i-know-the-version-what-now}

=== "I have an old version"

    Siehe die [nächste Seite](../receivers/updating.md) für die typische Aktualisierungsprozedur oder erweitere den Abschnitt `Updating Receivers` des Menüs auf der linken Seite, wie unten zu sehen.

    <figure markdown>
    ![Menu Updating Receivers](../../assets/images/menusectionUpdatingReceivers.png)
    </figure>

    Du kannst auch die Suchleiste oben auf dieser Seite benutzen, um die spezifische Aktualisierungs-/Flash-Anleitung für deinen Empfänger zu suchen.

=== "I have a recent one"

    Siehe die [Binding-Prozedur](../binding.md), um deinen Empfänger mit deinem TX-Modul zu synchronisieren.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[WiFi Hotspot]: ../../assets/images/WifiHotspot.png
