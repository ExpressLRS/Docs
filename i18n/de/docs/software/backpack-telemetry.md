---
template: main.html
description: Der ExpressLRS-Backpack kann Telemetrie-Daten via ESPNOW an Drittsysteme weiterleiten.
---

![Software-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Einleitung {#introduction}
Version 3.4+ von ELRS führt eine neue Option im Backpack-Abschnitt des ELRS-LUA-Scripts namens "Telemetry" ein. Diese Funktion erlaubt einem mit Backpack ausgestatteten ELRS-Sender, CRSF-Telemetrie-Frames an jeden Peer weiterzuleiten, der ESPNOW-Nachrichten empfangen kann. Diese Frames können von beliebigen Backpack-Empfängern konsumiert werden, die mit deiner Binding Phrase gebunden sind.

<figure markdown>
![Sentinel-Integration](../assets/images/backpack-telemetry.png)
<figcaption>Sentinel-Integration</figcaption>
</figure>

Diese Fähigkeit ist besonders nützlich für Geräte wie den Sentinel Antenna Tracker, der ESPNOW-Telemetrie-Pakete abonnieren und GPS-Daten aus dem Telemetrie-Feed lesen kann. Siehe [die Sentinel-Produktseite](https://www.virtualpilot.co.uk/)

## Voraussetzungen {#prerequisites}
- ELRS-Sender und Empfänger mit der neuesten Firmware.
- Backpack-fähiger Empfänger (z. B. im Sentinel Antenna Tracker).
- Konfiguriertes ELRS-LUA-Script auf deinem Sender.

## Einrichten der Backpack-Telemetrie-Funktion {#setting-up-the-backpack-telemetry-feature}

### Schritt 1: Firmware aktualisieren {#step-1-update-firmware}
Stelle sicher, dass dein Sender und Empfänger die neueste Firmware laufen haben. Folge dem [Firmware-Update-Leitfaden](https://www.expresslrs.org/quick-start/getting-started/) für detaillierte Anweisungen. Diese Funktion ist seit v3.4.0 verfügbar.

### Schritt 2: Aktiviere Backpack-Telemetrie im ELRS-LUA-Script {#step-2-enable-backpack-telemetry-in-elrs-lua-script}
1. **Auf das LUA-Script zugreifen:**
      - Schalte deinen Sender ein und navigiere zum System-Menü.
      - Führe das ELRS-LUA-Script aus.

2. **Navigiere zum Backpack-Abschnitt:**
      - Scrolle, um den "Backpack"-Abschnitt im LUA-Script zu finden.
      - Wähle die Option "Telemetry".

3. **Aktiviere Backpack-Telemetrie:**
      - Setze die Option "Telemetry" auf `ESPNOW`.
      - Verlasse das Script.

      **HINWEIS:** Backpack-Telemetrie wird über das 2,4G-WiFi-Band via ESPNOW übertragen (dies sollte eine sehr begrenzte Auswirkung auf alle LoRa-Signale haben, da sie wie ein normaler WiFi-Hotspot über OFDM moduliert wird). Jede Telemetrie-Nachricht, die dein Sender vom Modell empfängt, wird via ESPNOW erneut übertragen. Möglicherweise willst du die Backpack-Telemetrie deaktivieren, um deinen Fußabdruck auf dem RF-Rauschboden zu reduzieren, wenn du sie nicht verwendest, besonders wenn du bei etwas wie einem Renntag bist, wo oft Wettbewerb um das RF-Spektrum herrscht. Um die Backpack-Telemetrie zu deaktivieren:

      - Führe das ELRS-LUA-Script aus.
      - Scrolle, um den "Backpack"-Abschnitt im LUA-Script zu finden.
      - Wähle die Option "Telemetry".
      - Setze die Option "Telemetry" auf `Off`.
      - Verlasse das Script.

### Schritt 3: Verbinde Backpack-Empfänger {#step-3-bind-backpack-receivers}
Stelle sicher, dass deine Backpack-Empfänger (z. B. der im Sentinel Antenna Tracker) mit deiner Binding Phrase gebunden sind. Dies erlaubt ihnen, Telemetrie-Daten zu empfangen, die via ESPNOW gesendet werden. Siehe [den Sentinel-ELRS-Setup-Leitfaden](https://github.com/aat-sentinel/Documentation/blob/main/Sentinel%20AAT%20lite%20User%20Guide%20-%20ELRS%20setup.pdf)

## Verwenden der Telemetrie-Funktion mit dem Sentinel-Antennen-Tracker {#using-the-telemetry-feature-with-sentinel-antenna-tracker}

### Sentinel-Konfiguration {#sentinel-configuration}
Der Sentinel Antenna Tracker enthält einen ESP12-Backpack-fähigen Empfänger, der ESPNOW-Telemetrie-Frames konsumieren kann. Stelle sicher, dass der Tracker richtig konfiguriert ist, um ESPNOW-Telemetrie-Pakete zu abonnieren. Siehe [den Sentinel-ELRS-Setup-Leitfaden](https://github.com/aat-sentinel/Documentation/blob/main/Sentinel%20AAT%20lite%20User%20Guide%20-%20ELRS%20setup.pdf)

### Anzeigen der Telemetrie-Daten {#viewing-telemetry-data}
Sobald konfiguriert, schalte dein GPS-ausgestattetes Modell ein und stelle den Link zwischen deinem ELRS-Sender und Empfänger her. Stelle sicher, dass GPS-Telemetrie auf deinem Handset empfangen wird (gehe zum Modell-Menü in EdgeTX und prüfe die Telemetrie-Seite, um sicherzustellen, dass du GPS-Koordinaten bekommst). Der Sentinel Antenna Tracker kann GPS-Daten und andere Telemetrie-Informationen aus dem vom ELRS-Sender bereitgestellten Telemetrie-Feed lesen.

## Erweiterte Anwendungsfälle {#advanced-use-cases}
Diese neue Telemetrie-Funktion kann für verschiedene Anwendungen erweitert werden, z. B.:

- Echtzeit-Flugdatenüberwachung.
- Integration mit anderen ESP-Backpack-kompatiblen Geräten.

Jeder Espressif-ESP-basierte Mikrocontroller, wie der ESP32 oder ESP8266 (und viele Varianten), ist fähig, ESPNOW-Frames zu empfangen. Es könnte benutzerdefinierte Firmware geschrieben werden, um die CRSF-Telemetrie zu dekodieren und sie in deiner eigenen benutzerdefinierten Lösung zu konsumieren. Siehe [diesen ESPNOW-Leitfaden](https://randomnerdtutorials.com/esp-now-esp32-arduino-ide/) für ein Beispiel der Entwicklung mit ESPNOW.

## Troubleshooting {#troubleshooting}
Wenn du auf Probleme stoßt:

- **Keine Telemetrie-Daten:** Stelle sicher, dass die Option "Telemetry" im Backpack-Abschnitt des LUA-Scripts auf `ESPNOW` gesetzt ist und dass die Firmware auf dem neuesten Stand ist. Prüfe auch, dass dein Telemetrie-Ratio auf einen Wert gesetzt ist, der häufige Telemetrie-Pakete bereitstellen kann. Als Faustregel genügt ein Ratio irgendwo zwischen 1:2 und etwa 1:16 (je nach deiner Paketrate). Siehe [Paketrate und Telemetrie-Ratio](https://www.expresslrs.org/quick-start/transmitters/lua-howto/#packet-rate-and-telemetry-ratio) und [Telemetrie](https://www.expresslrs.org/quick-start/pre-1stflight/#telemetry)

- **Binding-Probleme:** Überprüfe, dass die Binding Phrase korrekt gesetzt ist und zwischen dem Backpack an deinem Sender und dem Sentinel-Empfänger übereinstimmt.

- **Interferenz:** Die Backpack-Telemetrie-Funktion verwendet einen Punkt-zu-Punkt-Link auf WiFi-Basis, um Telemetrie weiterzuleiten. Der Sentinel-Tracker (oder andere Backpack-Empfängertypen) sollte innerhalb von 10m vom ELRS-Sender sein (idealerweise 5m oder weniger) für ein gutes WiFi-Signal. Manche ELRS-Sender haben bessere Backpack-WiFi-Antennen als andere, daher kann deine Erfahrung je nach Hardware unterschiedlich sein. Wenn du Aussetzer im Link zwischen ELRS und dem Sentinel-Tracker (oder anderen Backpack-Empfängertypen) erlebst, versuche, die beiden näher zusammenzubringen, oder wechsle in eine Gegend mit weniger WiFi-Rauschen.
