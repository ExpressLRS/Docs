---
template: main.html
description: ExpressLRS Bi-directional-MAVLink-Unterstützung
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note HINWEIS
    Das Aktivieren von MAVLink erzwingt die Verwendung des Hybrid- oder 16ch/2-Schaltermodus. Wide-Schaltermodus wird nicht unterstützt.
    Das Aktivieren von MAVLink erzwingt ein Telemetrie-Ratio von 1:2

## Überblick {#overview}

ExpressLRS bietet vollständige bidirektionale [MAVLink](https://mavlink.io/en/)-Unterstützung und ermöglicht damit sowohl den nativen MAVLink-Telemetrie-Downlink als auch den RC-Steuer-Uplink über einen einzelnen Funklink. Diese Integration erlaubt dir, ExpressLRS-Hardware als vollständigen Ersatz für traditionelle Telemetrie-Funkspreche zu verwenden und dabei die RC-Steuerungsfunktion zu erhalten.

<figure markdown>
![MAVLink-RC-Zusammenfassung](../assets/images/mavlink_rc_summary.png)
</figure>

### Wichtige Vorteile {#key-benefits}

- **Einzelner Funklink und UART** für sowohl RC-Steuerung als auch Telemetrie (kein separater Telemetrie-Funksprech nötig), und nur ein UART wird am Flugcontroller für sowohl RC als auch Telemetrie benötigt
- **Mehr Reichweite** als traditionelle Telemetrie-Funkspreche dank der LoRa-Modi
- **Stubborn Sender** ELRS verwendet sein stubborn-Telemetrie-Sendersystem für MAVLink-Nachrichten - dieses System wiederholt Pakete, die nicht geliefert wurden, und hält die MAVLink-Link-Qualität über größere Distanzen und/oder bei Interferenz hoch. Dies stellt eine zuverlässige Zustellung von MAVLink-Nachrichten sicher, auch in Situationen mit signifikantem Paketverlust
- **Vollständige Parameter-Bearbeitung** und Missionsplanung
- **Kompatibel mit allen großen GCS-Software** (Mission Planner, QGroundControl usw.)

## Hardware-Anforderungen {#hardware-requirements}

Um MAVLink zu verwenden, benötigst du nur einen ESP-basierten ELRS-Sender und einen ESP-basierten ELRS-Empfänger. Die Mehrheit der neueren ELRS-Hardware ist ESP-basiert und mit MAVLink kompatibel. Ein einfacher Weg zum Prüfen: Wenn der RX/TX WiFi hat, ist er ESP-basiert. STM32-basierte Hardware kann den MAVLink-Modus nicht unterstützen.

!!! note "HINWEIS: Leistung"
    **Empfehlung:** Verwende für MAVLink immer wenn möglich 2,4GHz- oder Dual-Band-fähige (LR1121) Hardware. Wenn du die ältere 900MHz-(SX127X)-Hardware verwenden musst, sei auf langsame Datenübertragungen gefasst.

!!! note "HINWEIS: Interne TX-Module"
    Wenn du ein internes TX-Modul verwendest (z. B. ein TX16S mit internem ELRS), musst du den TX Backpack verwenden, um dich per WiFi mit deiner GCS zu verbinden (ein USB-Kabel zwischen dem TX und dem PC ist bei internen Modulen keine Option). Siehe WiFi-Konnektivität unten.

## Flashen von ELRS für MAVLink {#flashing-elrs-for-mavlink}

Stelle sicher, dass dein Sendermodul, der eingebaute TX-Backpack (wenn du WiFi-Weiterleitung verwendest) und dein Empfänger auf dem neuesten Release-Stand sind:

- Für die Haupt-ELRS-Firmware folge dem [Firmware-Update-Leitfaden](https://www.expresslrs.org/quick-start/getting-started/) für detaillierte Anweisungen.
- Für den TX-Backpack folge dem [Transmitter-Backpack-Firmware-Leitfaden](https://www.expresslrs.org/hardware/backpack/backpack-tx-setup/) für detaillierte Anweisungen.

Die Mindestversionen für diese Funktion sind:
- Sender-/Empfänger-Firmware: `3.5.0`
- TX-Backpack-Firmware: `1.5.0`

## Konfigurieren von ELRS TX & RX für MAVLink {#configuring-elrs-tx-rx-for-mavlink}

1. Schalte sowohl den RX als auch den TX ein und stelle sicher, dass sie gebunden, verbunden und kommunizierend sind. Suche im ELRS-Lua-Script ein C in der oberen rechten Ecke des Bildschirms, was anzeigt, dass TX-Modul und Empfänger verbunden sind und kommunizieren.

1. Setze das Protokoll am RX-UART auf MAVLink.
    - Für ELRS v3 wähle im ELRS-Lua-Script, während TX und RX noch verbunden sind, `Other Devices`, wähle deinen Empfänger und setze das `serial protocol` auf `MAVLink`.
    - Für ELRS v4 kann dieser Schritt übersprungen werden. Das RX-Protokoll wird jetzt automatisch konfiguriert, wenn der TX-Modus auf MAVLink geändert wird.
   
1. Schalte deinen Empfänger aus, der Link-Modus kann nicht bei Verbindung geändert werden. Wähle im Hauptmenü die Option `Link Mode`. Ändere sie von `Normal` auf `MAVLink`. Dies konfiguriert das TX-Modul, MAVLink zu senden/empfangen.

1. Konfiguriere deine übliche Leistung, Paketrate usw. Das Telemetrie-Ratio wird auf 1:2 voreingestellt (und kann im MAVLink-Modus nicht geändert werden).

1. Schalte deinen Empfänger ein und überprüfe, dass er verbunden ist und mit dem Sender kommuniziert. Suche wie oben nach dem C oben rechts.

1. Verdrahte den RX mit einem freien UART an deinem Flugcontroller, der für TLM + RC geeignet ist. Ein DMA-fähiges UART wird empfohlen.

## Flugcontroller-Setup {#flight-controller-setup}

=== "ArduPilot"
    Für die folgenden Schritte wird eine UART-Verbindung, wenn sie erwähnt wird, als `SERIALx` geschrieben. Ersetze `x` durch die UART-Nummer, die du verwendest.

    1. Konfiguriere `SERIALx_PROTOCOL=2`, `SERIALx_BAUD=460` und `RSSI_TYPE=5`
    1. Konfiguriere alle `SRx_`- oder `MAVx_`-Parameter, die deinem Empfänger-Seriellen-Port entsprechen, auf `1`, außer `ADSB`, `PARAMS` und `RAW_CTRL`, die auf `0` bleiben sollen (sonst sieht yaapu nur ein paar Sensoren und die GCS kann sich vielleicht nicht verbinden) 
    1. Speichere die Parameter und starte den Flugcontroller neu

=== "PX4"
    Für die folgenden Schritte wird eine UART-Verbindung, wenn sie erwähnt wird, als `SER_TELx` geschrieben. Ersetze `x` durch die UART-Nummer, die du verwendest.

    1. Konfiguriere SER_TELx_BAUD auf `460800 8N1`
    1. Konfiguriere MAVLink mit MAV_0_CONFIG auf `TELEM2`
    1. Konfiguriere die MAVLink-Sendirate mit MAV_0_RATE auf `9600 B/s`
    1. Speichere die Parameter und starte den Flugcontroller neu

=== "INAV"
    Release-Versionen von INAV (ab Version 8) können MAVLink für Flugüberwachung verwenden. Da INAV jedoch hauptsächlich ein MSP-Flugcontroller ist, sollte keine vollständige Funktionalität und Konfiguration über MAVLink erwartet werden.

    Für die folgenden Schritte wird eine UART-Verbindung, wenn sie erwähnt wird, als `UARTx` geschrieben. Ersetze `x` durch die UART-Nummer, die du verwendest.

    1. Setze im Ports-Tab das UARTx `Telemetry Protocol` auf `MAVLink` und die Baudrate auf `460800`. Stelle sicher, dass `RX Serial` deaktiviert ist.
    1. Setze im Receiver-Tab den Receiver-Typ auf `SERIAL` und den `Serial Receiver Provider` auf `MAVLink`. Lasse inverted & half-duplex `disabled`.
    1. Gib in der CLI ```set mavlink_radio_type=ELRS``` ein, um die korrekten RSSI- und LQ-Werte auf INAVs OSD zu bekommen.
    1. Speichere und starte den Flugcontroller neu.

=== "Betaflight"

    Betaflight 2025.12.0-beta und später enthält verbesserte MAVLink-Unterstützung mit Software-Flusskontrolle (über die RADIO_STATUS-Nachricht). Du musst Betaflight 2025.12.0-beta oder später verwenden, damit MAVLink mit ELRS funktioniert.

    Für die folgenden Schritte wird eine UART-Verbindung, wenn sie erwähnt wird, als `UARTx` geschrieben. Ersetze `x` durch die UART-Nummer, die du verwendest.

    1. Stelle im Ports-Tab in der UARTx-Zeile sicher, dass `RX Serial` aktiviert ist, setze `Telemetry Output` auf `MAVLink` und die Baudrate auf `460800`.
    1. Setze im Receiver-Tab den Receiver-Typ auf `Serial (via UART)` und den `Serial Receiver Provider` auf `MAVLINK`.
    1. Speichere und starte den Flugcontroller neu.

## Handset-Setup {#handset-setup}

Sobald dein Flugcontroller und deine ExpressLRS-Hardware für MAVLink konfiguriert sind, solltest du die RC-Steuerung deines Modells von deinem Handset aus haben. Richte deine RC- und Schalterkanäle normal in den EdgeTX-Modellbildschirmen ein.

### Handset-Telemetrie {#handset-telemetry}

ELRS konvertiert die MAVLink-Telemetrie in das Standard-CRSF-Format, das von EdgeTX verstanden wird. Klicke auf der Telemetrie-Seite in EdgeTX auf "Discover new", um GPS, Batterie-Statistiken, Flugmodus usw. zu sehen.

Das Yaapu-Lua-Script funktioniert mit ELRS MAVLink in `v3.x.x` nicht, wird aber in `v4.x.x` unterstützt.

## Verbinden mit der Ground Control Station {#connecting-to-the-ground-control-station}

Du bist jetzt bereit, deine Ground-Control-Station-(GCS)-Software mit dem TX-Modul zu verbinden. ExpressLRS unterstützt zwei Verbindungsmethoden: **Seriell (USB)** und **WiFi (UDP)**. Wähle die Methode, die am besten zu deinem Setup passt.

### Übersicht der Verbindungsmethoden {#connection-methods-overview}

| Methode | Anwendungsfall | Vorteile | Nachteile |
|--------|----------|------|------|
| **Seriell (USB)** | Direkte kabelgebundene Verbindung | Zuverlässig und einfache Einrichtung, kein WiFi nötig, funktioniert überall | Erfordert USB-Kabel zwischen TX und PC, was die Mobilität einschränkt, funktioniert nicht mit internen Modulen (z. B. internes TX16S-Modul oder ähnliches) |
| **WiFi (UDP)** | Drahtlose Verbindung über TX Backpack | Kabellos, mobile GCS-Bedienung, funktioniert mit internen Modulen | Erfordert TX Backpack, mehr Einrichtung nötig, begrenzt durch WiFi-Reichweite |

### Serielle (USB-)Verbindung {#serial-usb-connection}

Die serielle Verbindung bietet einen direkten, zuverlässigen Link zwischen deiner GCS und dem TX-Modul über ein USB-Kabel. Dies ist die empfohlene Methode für die Ersteinrichtung, vorausgesetzt dein TX-Modul unterstützt sie (nicht geeignet für interne Module).

### Mission Planner Setup (seriell) {#mission-planner-setup-serial}

1. **Verbinde die Hardware**:
    - Verbinde dein TX-Modul per USB-Kabel mit deinem Computer
    - Stelle sicher, dass das TX-Modul eingeschaltet und an deinen Empfänger gebunden ist
    - Schalte dein Modell ein, damit TX und RX verbunden sind

1. **Konfiguriere die Verbindung**:
    - Starte Mission Planner
    - Klicke im Verbindungspanel oben rechts auf das Dropdown-Menü neben "Connect"
    - Wähle den COM-Port, der deinem TX-Modul entspricht

1. **Setze die Baudrate**:
    - Wähle `460800` aus dem Baudrate-Dropdown
    - Dies ist die feste Baudrate für ExpressLRS MAVLink

1. **Verbinde**:
    - Klicke auf die **Connect**-Schaltfläche
    - Mission Planner sollte sich verbinden und mit dem Empfang der Telemetrie beginnen
    - Das HUD sollte Flugdaten, GPS-Position, Batteriespannung usw. anzeigen

### QGroundControl Setup (seriell) {#qgroundcontrol-setup-serial}

Wenn du unter Windows bist, benötigt QGroundControl einen aktuellen Daily Build, um die für ExpressLRS-Hardware benötigten DTR-USB-Einstellungen zu unterstützen.

1. **Herunterladen und Installieren**:
    - Lade den neuesten Daily Build von [QGroundControl Daily Builds](https://docs.qgroundcontrol.com/master/en/qgc-user-guide/releases/daily_builds.html) herunter
    - Installiere und starte QGroundControl

1. **Deaktiviere Auto-Connect**:
    - Klicke oben links auf das **Q-Symbol** (Application Settings)
    - Wähle **Comm Links** in der Seitenleiste
    - **Schalte alle Auto-Connect-Schalter** oben auf der Seite aus
    - Dies verhindert, dass sich QGC mit den falschen USB-Einstellungen verbindet

1. **Erstelle eine neue Verbindung**:
    - Klicke unten auf dem Bildschirm auf die **Add**-Schaltfläche, um einen neuen Comm-Link zu erstellen
    - Gib ihm einen beschreibenden Namen wie "ExpressLRS TX Module"

1. **Konfiguriere den seriellen Link**:
    - Setze **Type** auf `Serial`
    - Verbinde dein TX-Modul per USB
    - Wähle deinen **COM-/Seriellen-Port** aus dem Dropdown:
        - **Windows**: COM-Port-Nummer (z. B. COM3, COM5)
        - **Linux**: `/dev/ttyUSB0` oder `/dev/ttyACM0`
        - **macOS**: `/dev/cu.usbserial-*`
    - Setze **Baud Rate** auf `460800`

1. **Konfiguriere DTR (kritischer Schritt)**:
    - Klicke auf **Advanced Settings**, um zusätzliche Optionen zu erweitern
    - Konfiguriere je nach deinem Betriebssystem:
        - **Windows**: ✅ Aktiviere die Checkbox `Force DTR Low`
        - **Linux**: ⬜ Lasse die Checkbox `Force DTR Low` **deaktiviert**
        - **macOS**: ⬜ Lasse die Checkbox `Force DTR Low` **deaktiviert**

    !!! danger "Windows-Nutzer: DTR muss Low sein"
        Unter Windows musst du "Force DTR Low" aktivieren, sonst schlägt die Verbindung fehl und dein TX-Modul startet neu / hängt sich auf. Dies liegt daran, wie Windows serielle Port-Steuersignale mit ESP32-Hardware behandelt. Diese Einstellung ist eine neuere Ergänzung in QGC, weshalb die Daily Builds vorgeschlagen werden.

1. **Speichern und Verbinden**:
    - Klicke auf **OK**, um den Comm-Link zu speichern
    - Wähle deinen neuen Comm-Link aus dem Dropdown
    - Klicke auf **Connect**
    - QGroundControl sollte sich verbinden und die Fahrzeugtelemetrie anzeigen

## WiFi-Konnektivität {#wifi-connectivity}

Für TX-Module, die einen eingebauten Backpack haben, können die MAVLink-Daten per WiFi an einen PC oder ein Tablet usw. gesendet/empfangen werden, auf dem die GCS-Software läuft. Dies bietet eine kabellose Lösung auf deinem Handset, da es die Notwendigkeit eines USB-Kabels zwischen dem TX und dem GCS-Gerät beseitigt.

### Ein Hinweis zu WiFi-Netzwerk-Modi {#a-note-on-wifi-network-modes}

Der Backpack unterstützt zwei WiFi-Modi:

- **Access-Point-(AP)-Modus**: Erstellt sein eigenes WiFi-Netzwerk mit der SSID `ExpressLRS TX Backpack XXXXXX`
    - Am besten für den Feldeinsatz, wo kein bestehendes WiFi-Netzwerk verfügbar ist
    - Begrenzte Reichweite (typischerweise 5-10m, je nach Umgebung)
    - Direkte WiFi-Verbindung zwischen GCS-Gerät und TX-Backpack

- **Home-WiFi-(STA)-Modus**: Verbindet sich mit deinem Heim-WiFi-Netzwerk
    - Am besten für Bench- und Inneneinsatz
    - Verwendet deine bestehende Heim-WiFi-Infrastruktur für erweiterte Reichweite
    - GCS und Backpack müssen im selben Netzwerk sein

### Einrichten der WiFi-Weiterleitung für MAVLink {#setup-wifi-forwarding-for-mavlink}

1. Stelle sicher, dass der TX-Backpack die Version `1.5.0` oder später laufen hat

1. Wähle im ELRS-Lua-Script `Backpack`, scrolle zur Option `Telemetry` und ändere den Wert auf `WiFi`

    !!! danger "Achtung!"
        Versetze den TX-Backpack NICHT manuell in den WiFi-Modus über `WiFi Connectivity -> Enable Backpack WiFi`. Er taucht aus einem Grund nicht in den obigen Schritten auf. 
        
        Wenn du im ELRS-Lua-Script `Telemetry` in den `WiFi`-Modus stellst, automatisch der Backpack:
        
        - startet den WiFi-Modus
        - konfiguriert den WiFi-Dienst für die MAVLink-Weiterleitung
        - richtet die UDP-Ports korrekt ein
        
        Manuelles WiFi-Aktivieren versetzt den Backpack in den Firmware-Update-Modus, nicht in den MAVLink-Modus!

1. Wenn du auf dem Backpack NICHT Home WiFi verwendest, wird ein neuer WiFi-Zugangspunkt zum Verbinden verfügbar sein:
    - SSID-Format: `ExpressLRS TX Backpack XXXXXX` (wobei `XXXXXX` ein Teil der UID deines Moduls ist)
    - WiFi-Passwort: `expresslrs`
    - Der Backpack verwendet im AP-Modus die IP `10.0.0.1`
    
    Andernfalls, wenn du auf dem Backpack Home WiFi verwendest, startet der Backpack automatisch WiFi und verbindet sich mit deinem Router.

1. Verbinde deinen PC oder Tablet mit dem WiFi-Netzwerk des Backpacks (oder demselben Heimnetzwerk)

1. Schalte das Modell ein, damit TX und RX einen aktiven Link haben

1. Stelle sicher, dass keine Firewall den UDP-Verkehr blockiert (z. B. Linux: deaktiviere `ufw`, Android: wähle "use network as is")

1. Konfiguriere deine GCS-Software:

### Mission Planner Setup (UDP) {#mission-planner-setup-udp}

1. **Verbinde dich mit dem Backpack-WiFi**:
    - Verbinde deinen Computer mit dem WiFi-Netzwerk des TX-Backpacks
    - SSID: `ExpressLRS TX Backpack XXXXXX` (wobei XXXXXX ein Teil deiner UID ist)
    - Passwort: `expresslrs`
    - Oder verbinde dich mit deinem Heimnetzwerk, wenn du den STA-Modus verwendest

1. **Konfiguriere die UDP-Verbindung**:
    - Starte Mission Planner
    - Klicke im Verbindungspanel oben rechts auf das Dropdown und wähle **UDP**
    - Klicke auf die **Connect**-Schaltfläche
    - Ein Dialogfeld erscheint, das nach der Port-Nummer fragt

1. **Setze den Port**:
    - Gib `14550` ein (den Standard-MAVLink-UDP-Port)
    - Click **OK**

### QGroundControl Setup (UDP) {#qgroundcontrol-setup-udp}

1. **Verbinde dich mit dem Backpack-WiFi**:
    - Verbinde dein Gerät mit dem WiFi-Netzwerk des TX-Backpacks
    - SSID: `ExpressLRS TX Backpack XXXXXX`
    - Passwort: `expresslrs`
    - Oder verbinde dich mit deinem Heimnetzwerk, wenn du den STA-Modus verwendest

1. **Aktiviere Auto-Connect**:
    - Öffne QGroundControl
    - Klicke auf das **Q-Symbol** (Application Settings)
    - Wähle **Comm Links**
    - Schalte den Auto-Connect-Schalter für UDP ein (er sollte standardmäßig an sein, außer du hast ihn deaktiviert)
    - QGroundControl sollte sich automatisch verbinden und Telemetrie empfangen, sobald dein Backpack sie zu senden beginnt

## Best Practices und Tipps {#best-practices-and-tips}

### Wählen der Paketraten {#choosing-packet-rates}

Für MAVLink liefern höhere Paketraten bessere Telemetrie-Datengeschwindigkeiten.

Vorgeschlagene Einstellungen:

- **2,4GHz**: Beste Geschwindigkeiten werden mit der F1000-Paketrate erreicht. Wir empfehlen, F1000 oder 333Hz Full für den anfänglichen Parameter-Download und alle Missions-Uploads zu verwenden. Wenn du flugbereit bist, wechsle zu 333Hz Full (oder 250Hz usw.) für größere Reichweite bei niedrigeren Datenraten.
- **Dual Band**: Beste Geschwindigkeiten werden mit der K1000-Paketrate erreicht. Wir empfehlen, K1000 für den anfänglichen Parameter-Download und alle Missions-Uploads zu verwenden. Wenn du flugbereit bist, wechsle zu 200Hz Full (wenn du ein 900MHz-Band willst) für größere Reichweite bei niedrigeren Datenraten. Alternativ wechsle zu 333Hz Full (wenn du ein 2,4GHz-Band willst).
- **Single Band 900MHz**: Legacy-900MHz-Paketraten werden NICHT empfohlen. Wenn du auf diese Raten/Hardware bestehst, schlagen wir vor, die maximale 200Hz-Paketrate zu verwenden.

### Durchsatz pro RF-Modus {#throughput-per-rf-mode}

Die Tabellen unten geben die geschätzte MAVLink-Datenkapazität für jede Paketrate, unter Verwendung der Paketratennamen, wie sie im ELRS-Lua-Script erscheinen. Höhere Raten und die *Full*-Modi (die das größere 13-Byte-Over-the-Air-Paket verwenden) tragen mehr MAVLink-Daten.

Die Spalte **Uplink (TX→RX)** geht davon aus, dass auch RC-Kanäle gesendet werden (der Normalfall), wo MAVLink den Uplink mit RC-Paketen teilt. Die Spalte **Uplink (no RC)** ist die höhere Rate, die verfügbar ist, wenn standalone ohne Handset/RC betrieben wird, so dass der volle Uplink für MAVLink verfügbar ist.

#### 2,4GHz {#24ghz}

| Paketrate | RX-Empfindlichkeit | OTA-Paket | Downlink (RX→TX) | Downlink (Gemini)[^gemini] | Uplink (TX→RX) | Uplink (ohne RC) | Chipsätze |
|-------------|:--------------:|:----------:|:----------------:|:--------------------------:|:--------------:|:--------------:|----------------|
| 50Hz        |   -115 dBm     |    8 B     |    ~110 B/s      |         ~225 B/s           |    ~60 B/s     |    ~120 B/s    | SX128x, LR1121 |
| 100Hz Full  |   -112 dBm     |   13 B     |    ~435 B/s      |         ~870 B/s           |   ~220 B/s     |    ~445 B/s    | SX128x, LR1121 |
| 150Hz       |   -112 dBm     |    8 B     |    ~350 B/s      |         ~700 B/s           |   ~180 B/s     |    ~360 B/s    | SX128x, LR1121 |
| 250Hz       |   -108 dBm     |    8 B     |    ~590 B/s      |        ~1175 B/s           |   ~300 B/s     |    ~595 B/s    | SX128x, LR1121 |
| 333Hz Full  |   -105 dBm     |   13 B     |   ~1470 B/s      |        ~2935 B/s           |   ~735 B/s     |   ~1475 B/s    | SX128x, LR1121 |
| 500Hz       |   -105 dBm     |    8 B     |   ~1185 B/s      |        ~2370 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x, LR1121 |
| F500        |   -104 dBm     |    8 B     |   ~1185 B/s      |        ~2370 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x         |
| F1000       |   -104 dBm     |    8 B     |   ~2375 B/s      |        ~4755 B/s           |  ~1190 B/s     |   ~2385 B/s    | SX128x         |
| D250        |   -104 dBm     |    8 B     |    ~595 B/s      |        ~1190 B/s           |   ~300 B/s     |    ~595 B/s    | SX128x         |
| D500        |   -104 dBm     |    8 B     |   ~1190 B/s      |        ~2375 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x         |
| K1000       |   -103 dBm     |    8 B     |   ~2375 B/s      |        ~4755 B/s           |  ~1190 B/s     |   ~2385 B/s    | LR1121         |
| DK500       |   -103 dBm     |    8 B     |   ~1190 B/s      |        ~2375 B/s           |   ~595 B/s     |   ~1190 B/s    | LR1121         |
| DK250       |   -103 dBm     |    8 B     |    ~595 B/s      |        ~1190 B/s           |   ~300 B/s     |    ~595 B/s    | LR1121         |

#### 900MHz {#900mhz}

| Paketrate | RX-Empfindlichkeit | OTA-Paket | Downlink (RX→TX) | Downlink (Gemini)[^gemini] | Uplink (TX→RX) | Uplink (ohne RC) | Chipsätze |
|-------------|:--------------:|:----------:|:----------------:|:--------------------------:|:--------------:|:--------------:|----------------|
| 25Hz        |   -123 dBm     |    8 B     |     ~50 B/s      |         ~105 B/s           |    ~30 B/s     |     ~60 B/s    | SX127x, LR1121 |
| 50Hz        |   -120 dBm     |    8 B     |    ~110 B/s      |         ~225 B/s           |    ~60 B/s     |    ~120 B/s    | SX127x, LR1121 |
| D50Hz       |   -112 dBm     |    8 B     |    ~115 B/s      |         ~235 B/s           |    ~60 B/s     |    ~120 B/s    | SX127x, LR1121 |
| 100Hz       |   -117 dBm     |    8 B     |    ~230 B/s      |         ~460 B/s           |   ~120 B/s     |    ~240 B/s    | SX127x, LR1121 |
| 100Hz Full  |   -112 dBm     |   13 B     |    ~435 B/s      |         ~870 B/s           |   ~220 B/s     |    ~445 B/s    | SX127x, LR1121 |
| 200Hz       |   -112 dBm     |    8 B     |    ~470 B/s      |         ~940 B/s           |   ~240 B/s     |    ~475 B/s    | SX127x, LR1121 |
| 200Hz Full  |   -111 dBm     |   13 B     |    ~880 B/s      |        ~1760 B/s           |   ~445 B/s     |    ~885 B/s    | LR1121         |
| 250Hz       |   -111 dBm     |    8 B     |    ~590 B/s      |        ~1175 B/s           |   ~300 B/s     |    ~595 B/s    | LR1121         |
| K1000 Full  |   -101 dBm     |   13 B     |   ~4420 B/s      |        ~8845 B/s           |  ~2215 B/s     |   ~4430 B/s    | LR1121         |

#### Dual-Band (LR1121) {#dual-band-lr1121}

Dual Band läuft immer mit Gemini (ein Funk pro Band), daher enthalten die Downlink-Zahlen unten bereits die Verdopplung.

| Paketrate | RX-Empfindlichkeit | OTA-Paket | Downlink (RX→TX) | Uplink (TX→RX) | Uplink (ohne RC) | Chipsätze |
|-------------|:--------------:|:----------:|:----------------:|:--------------:|:--------------:|----------------|
| 100Hz Full  |   -112 dBm     |   13 B     |    ~870 B/s      |   ~220 B/s     |    ~445 B/s    | LR1121 (dual)  |
| 150Hz       |   -112 dBm     |    8 B     |    ~700 B/s      |   ~180 B/s     |    ~360 B/s    | LR1121 (dual)  |

??? info "Wie diese Zahlen berechnet werden"
    Der MAVLink-Modus erzwingt ein 1:2-Telemetrie-Ratio, also die Hälfte aller Paket-Slots ist der Downlink (Telemetrie) und die Hälfte ist der Uplink. Auf dem Uplink wechseln sich MAVLink-Datenpakete mit RC-Kanalpaketen ab, und die Uplink-Daten werden nur auf Telemetrie-Paketen quittiert — also bekommt der Uplink etwa ein Viertel der Slots, während der Downlink die Hälfte bekommt.

    Pro Modus, mit effektiver Paketrate `F = 1e6 / (interval_us × numOfSends)`, OTA-Payload `P` = 5 Bytes (8-Byte-Paket) oder 10 Bytes (13-Byte-*Full*-Paket) und Telemetrie-Burst `B = TLMBurstMaxForRateRatio(1e6/interval_us, 2)`:

    ```
    U(P)  = 62 / ceil(64 / P)                     # 2-byte message header + partial-chunk framing
    P_dl  = ((P - 4) + B·P) / (B + 1)             # one LinkStats frame (4 B) per B data frames

    Downlink [B/s]       = (F / 2) · U(P) · (P_dl / P)
    Downlink (Gemini)    = 2 · Downlink        # two radios send different halves
    Uplink [B/s]         = (F / 4) · U(P)     # shared with RC channel packets
    Uplink (no RC) [B/s] = (F / 2) · U(P)     # standalone, full uplink available
    ```

    Die Quittung ist das einzelne `stubbornAck`-Bit, das im Header jedes Pakets transportiert wird (keine zusätzlichen Bytes).

[^gemini]: Downlink-Rate auf Dual-Funk-Hardware im **Gemini**-Modus (benötigt zwei Gleich-Band-Funks und den Gemini-Antennenmodus). Die zwei Funks senden unterschiedliche Hälften des Telemetriestroms anstelle von redundanten Kopien, was den Downlink verdoppelt. Der Uplink ist nicht betroffen. Dual-Band-Modi laufen immer mit Gemini, daher enthalten ihre Downlink-Zahlen dies bereits.

## Erweiterte Funktionen {#advanced-features}

### MAVLink-System-IDs (optional) {#mavlink-system-ids-optional}

MAVLink verwendet System-IDs (SysID), um verschiedene Geräte im Netzwerk zu identifizieren. ExpressLRS erlaubt dir, diese IDs an dein Setup anzupassen:

- **Source SysID**: Die System-ID, die der ExpressLRS-Empfänger verwendet, wenn er als GCS (Ground Control Station) agiert. Standard ist `255`, was die Standard-GCS-ID ist.
- **Target SysID**: Die System-ID deines Flugcontrollers/Fahrzeugs. Standard ist `1`, was die Standard-Fahrzeug-ID ist.

    !!! info "Wann du System-IDs ändern solltest"
        In den meisten Fällen funktionieren die Standardwerte (Source: 255, Target: 1) perfekt. Du musst sie vielleicht ändern, wenn:
        
        - Du mehrere Fahrzeuge im selben MAVLink-Netzwerk hast
        - Dein Flugcontroller eine nicht-Standard-System-ID verwendet
        - Du andere MAVLink-Geräte integrierst (Companion-Computer, Gimbals usw.)

**So konfigurerst du System-IDs:**

1. Setze den Empfänger in den MAVLink-Modus (wie oben beschrieben)
1. Schalte TX und RX ein, damit sie verbunden sind (dauerhafte LED am RX)
1. Öffne das ELRS-Lua-Script, navigiere zu `Other Devices` und wähle deinen Empfänger
1. Setze `Target SysID` passend zur System-ID deines Fahrzeugs (typischerweise `1`)
1. Setze `Source SysID` auf deine bevorzugte GCS-System-ID (typischerweise `255`)
1. Speichern und neu starten

Der Empfänger verwendet jetzt diese IDs für die gesamte MAVLink-Kommunikation und stellt so das korrekte Nachrichten-Routing in komplexen MAVLink-Netzwerken sicher.

### Standalone-Telemetrie-Funk-Modus {#standalone-telemetry-radio-mode}

ExpressLRS-TX-Module können als eigenständige Telemetrie-Funkspreche verwendet werden, ähnlich wie traditionelle SiK-Funkspreche, **ohne eine Verbindung zu einem Handset zu erfordern**. Dieser Modus ist nützlich für:

- Starre-Flügel-Long-Range-Flüge, wo du nur Telemetrie brauchst (separate RC-Steuerung)
- Bench-Tests und Konfiguration
- Autonomer Missionen, wo keine RC-Steuerung nötig ist

### So verwendest du den Standalone-Modus {#how-to-use-standalone-mode}

1. Bevor du das TX-Modul standalone verwendest, musst du die Paketrate, RF-Leistung usw. mit einem Handset und dem ELRS-Lua-Script einrichten. Du kannst auch die Option `Link Mode` auf `MAVLink` setzen, wenn du willst, obwohl dies nicht streng nötig ist, da der TX MAVLink erkennt und diese Einstellung automatisch ändert.

    !!! danger "WICHTIG!"
        Stelle sicher, dass du bei diesem Setup Model ID 0 in EdgeTX verwendest. ELRS verwendet die Einstellungen, die mit Model ID 0 verknüpft sind, wenn kein Handset angeschlossen ist.

1. Verbinde das TX-Modul per USB mit deinem Computer (kein Handset nötig)

1. Schalte dein Modell mit dem Empfänger ein

1. Konfiguriere deine GCS-Software (Mission Planner, QGroundControl usw.), damit sie den COM-Port des TX-Moduls mit `460800` Baud verwendet

1. Klicke in deiner GCS auf connect. Das TX-Modul wird MAVLink-Pakete von deiner GCS-Software **automatisch erkennen** und den Link starten

    - Das Modul überwacht die USB-Verbindung auf eingehenden MAVLink-Verkehr
    - Wenn MAVLink-Pakete erkannt werden, startet es automatisch den Funklink

1. Das Modul funktioniert jetzt als bidirektionaler Telemetrie-Funksprech und leitet MAVLink zwischen deiner GCS und dem Modell weiter

### TX-Backpack MAVLink-Statistiken {#tx-backpack-mavlink-statistics}

Wenn du WiFi-Weiterleitung durch den TX-Backpack verwendest, verfolgt der Backpack zusätzliche Statistiken und zeigt sie auf der Backpack-WebUI im MAVLink-Tab an (gehe zu `http://10.0.0.1` oder `http://elrs_txbp.local/`, wenn du Home WiFi verwendest).

- **Downlink-Pakete**: Anzahl der MAVLink-Nachrichten vom Modell zur GCS
- **Uplink-Pakete**: Anzahl der MAVLink-Nachrichten von der GCS zum Modell  
- **Verworfene Pakete**: Anzahl von Nachrichten mit Sequenznummern-Lücken (deutet auf RF-Link-Probleme hin)
- **Puffer-Überläufe**: Anzahl der Male, wie oft der 16-Nachrichten-Puffer sich gefüllt hat (deutet auf zu viel Telemetrie für die verfügbare Bandbreite hin)

Diese Statistiken helfen bei der Diagnose von Performance-Problemen.
