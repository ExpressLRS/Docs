---
template: main.html
description: Glossar der ExpressLRS-Begriffe, Abkürzungen und technischen Konzepte.
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

## Technische Wörter mit Erklärungen {#technical-words-with-explanations}

Unten findest du eine Liste von Begriffen, über die du dir möglicherweise nicht sicher bist, sowie ein paar gängige Abkürzungen:

- `BL`: Bootloader, lädt die FW
- `CRSF`: TBS Crossfire, genauer in unserem Fall meist bezogen auf das Kommunikationsprotokoll zwischen TX und TX-Modul bzw. RX und FC
- `ESC`: Electronic Speed Controller
- `FC`: Flugcontroller
- `FW`: Firmware
- `LQ`: Link Quality, Prozentsatz der erwarteten empfangenen Pakete. Unsere bevorzugte Methode, um die Qualität des Kontroll-Links zu messen
- `Lua`: Bedeutet "Mond" auf Portugiesisch. Daher ist Lua die richtige Schreibweise und nicht all uppercase. Das ExpressLRS-Lua-Script kann auf einem OpenTX-Radio installiert werden, um TX-Parameter wie Paketrate, Telemetrie-Ratio und Ausgangsleistung leicht zu ändern. Es zeigt auch an, ob das Radio (OpenTX) korrekt mit dem Modul kommuniziert. (z. B. 0:50, 0:150, 0:200 und so weiter.)
- `MCU`: Micro Controller Unit, bezeichnet allgemein einen eingebetteten Systemcontroller im Gegensatz zu big iron CPU
- `OSD`: On Screen Display, siehe [diese Seite für Anweisungen zur Einrichtung in BF](../quick-start/pre-1stflight.md#rssi-and-link-quality)
- `OTA`: Aktualisiere dein Gerät `Over The Air` (WiFi)
- `OTX`: OpenTX
- `RSSI`: Received Signal Strength Indicator, "willkürlich" skalierte Version von `RSSI dBm` oder LQ. [Signalqualität: LQI und RSSI erklärt](../info/signal-health.md)
- `RSSI dBm`: Messung der Leistungsstufe in dBm. Im Grunde, wie stark das empfangene Signal ist
- `S.Port`: SmartPort, manchmal als `sport` bezeichnet. FrSky-"Telemetrie"-Protokoll. Der `S.Port` wird auch zum Aktualisieren von FrSky-Empfängern verwendet.
- `DVDA`: Deja Vu Diversity Aid, auch als D-Modus bezeichnet. Dieser Modus sendet dasselbe Paket mehrfach hintereinander (2 Mal für D-250 und 4 Mal für D-500). Er erhöht die LQ auf Kosten von Reichweite und Latenz. 
- `FLRC`: Fast Long Range Communication, auch als F-Modus bekannt. Es ist ein Begriff, der ein paar Signalverarbeitungstechniken (Demodulation, Forwarding-Fehlerkorrektur und Interleaving) kombiniert, um hohe Datenraten zu ermöglichen. Dies ergibt niedrigere Latenz und vergleichbare (oder kürzere) Reichweite.

Wird fortgesetzt.
