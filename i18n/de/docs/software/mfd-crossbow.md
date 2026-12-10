---
template: main.html
description: ExpressLRS-Backpack-Integration mit dem MFD Crossbow AAT.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Einleitung {#introduction}
ExpressLRS bietet eine Integration mit den MFD-[Crossbow](https://myflydream.com/trackers-c-1/crossbow-tracker-p-1)- und [mini Crossbow](https://myflydream.com/trackers-c-1/mini-crossbow-p-4)-Antennentrackern, die die Telemetrie von einem ELRS-TX-Modul drahtlos an den Crossbow weiterleiten, um das Modell zu verfolgen.

![Crossbow-Integration](../assets/images/crossbow-bokeh.jpg)

### Wie funktioniert es? {#how-does-it-work}
Um die Telemetrie-Daten (die der TX vom Modell empfängt) an den MFD Crossbow weiterzuleiten, haben wir die "Backpack"-Funktionalität genutzt, die in vielen ELRS-Sendern eingebaut ist. Der Backpack erlaubt einem ELRS-TX-Modul, mit Geräten in der Nähe über [ESP-NOW](https://www.espressif.com/en/solutions/low-power-solutions/esp-now) zu kommunizieren, ein Peer-to-Peer-Protokoll auf WiFi-Basis.

Durch das Flashen der `MFD Crossbow Antenna Tracker Backpack`-Firmware auf einen Empfänger lauscht dieser jetzt auf ESP-NOW-Telemetrie-Pakete und leitet sie als MAVLink (via UART) an den Crossbow weiter.

Wenn die Haupt-ELRS-Firmware die Telemetrie vom Modell empfängt, sendet sie sie an die eingebaute TX-Backpack-Einheit, die sie dann via ESP-NOW an alle Backpack-Empfänger broadcastet, die mit deiner Binding Phrase geflasht sind. Der Empfänger am Crossbow empfängt diese Pakete und kann das Modell verfolgen.

### Was brauche ich? {#what-do-i-need}
- Ein ELRS-Sendermodul mit internem TX-Backpack.
- Ein Backpack-fähiger Empfänger - dies kann ein ESP-basierter ExpressLRS-Empfänger sein, oder für bessere WiFi-Leistung kannst du auch ein ESP32-Dev-Board usw. verwenden.
- Ein MFD Crossbow-Tracker (mini oder volle Größe)
- ELRS-LUA-Script, installiert auf deinem Handset
- Ein GPS-ausgestattetes Modell mit einem ELRS-Empfänger

### Was muss ich alles einrichten, um dies zum Laufen zu bringen? {#what-will-i-need-to-do-to-set-this-up}

Um diesen Leitfaden durchzugehen, musst du:

- Die Firmware auf deinem TX und TX-Backpack aktualisieren (je nach deiner aktuellen Version)
- Einen ELRS-Empfänger oder ein ESP-basiertes Dev-Board als Backpack-Empfänger flashen
- Den Empfänger mit dem Crossbow verdrahten
- Den Crossbow für das MAVLink-Protokoll einrichten
- ELRS via LUA für die Telemetrie-Weiterleitung auf dem Backpack einrichten

## Schritt 1: Firmware flashen {#step-1-flash-firmware}

### Sender-Firmware {#transmitter-firmware}
Stelle sicher, dass dein Sendermodul und der eingebaute Backpack auf dem neuesten Release-Stand sind:

- Für die Haupt-ELRS-Firmware folge dem [Firmware-Update-Leitfaden](https://www.expresslrs.org/quick-start/getting-started/) für detaillierte Anweisungen.
- Für den TX-Backpack folge dem [Transmitter-Backpack-Firmware-Leitfaden](https://www.expresslrs.org/hardware/backpack/backpack-tx-setup/) für detaillierte Anweisungen.

Die Mindestversionen für diese Funktion sind:

- Haupt-TX-Firmware: `3.5.0`
- TX-Backpack-Firmware: `1.5.0`

### Wähle einen Backpack-Empfänger {#select-a-backpack-receiver}
Wähle einen Backpack-Empfänger, um ihn am Crossbow zu verwenden.
Die meisten ExpressLRS-Empfänger funktionieren dafür (STM32-Empfänger können nicht verwendet werden, da sie kein WiFi haben).

Bei der Auswahl eines Empfängers für diese Integration ist die Qualität der **WiFi-Antenne** (nicht zu verwechseln mit der ELRS-Antenne) am Empfänger wichtig, wenn du eine anständige Reichweite (mehr als 5 Meter) willst. Manche ELRS-Empfänger haben eine Chip-Antenne für das eingebaute WiFi, was hilft.

Der beste Empfänger für WiFi-Reichweite ist ein ESP32-Dev-Board:

<figure markdown>
![ESP32DevBoard](../assets/images/esp32-dev-board.png)
<figcaption>ESP32-Dev-Board</figcaption>
</figure>

Diese gibt es günstig auf Amazon, und sie haben viel bessere WiFi-Reichweite als ein Standard-ELRS-Empfänger.

Sobald du einen Empfänger zum Verwenden gewählt hast, musst du den MCU-Typ bestimmen, den er verwendet:

- ESP8285 / ESP8266
- ESP32
- ESP32C3
- ESP32S3

Wenn du einen ELRS-Empfänger verwendest, kannst du das (für unterstützte Hardware) in der [targets.json](https://github.com/ExpressLRS/targets/blob/master/targets.json)-Datei nachschlagen. Klicke auf den [targets.json](https://github.com/ExpressLRS/targets/blob/master/targets.json)-Link und suche dann nach deinem Empfänger (z. B. `RadioMaster RP1`) und notiere die `platform`, die er verwendet:

<figure markdown>
![RP1Plattform](../assets/images/find-platform.png)
<figcaption>Plattform für den RadioMaster RP1</figcaption>
</figure>

Wenn du ein ESP32-Dev-Board verwendest, prüfe die Auflistung, ob es ein `ESP32`, ein `ESP32C3` oder ein `ESP32S3` ist.

### Flashe den Backpack-Empfänger {#flash-the-backpack-receiver}
- Öffne den ExpressLRS-Configurator und wähle `Backpack` in der linken Menüleiste.
- Wähle die Backpack-Release-Version `1.5.0` oder neuer aus dem `Releases`-Dropdown.
- Wähle unter `Device category` `MFD Crossbow Antenna Tracker Backpack`
- Wähle im `Device`-Dropdown `Generic ESPxxxx Receiver` (wobei "ESPxxxx" die Plattform für deinen Empfänger-Typ ist)
- Gib deine Binding Phrase und deine Home-WiFi-SSID und -Passwort ein (optional).
- Wähle deine `Flashing Method` basierend auf deiner Hardware (wähle aus den Optionen unten):

### Flashen via USB/UART {#flashing-via-usbuart}

Verwende diese Methode, wenn du einen FTDI (USB-zu-seriell-Konverter) hast oder wenn du ein ESP32-Dev-Board verwendest, das per USB-Kabel mit dem PC verbunden ist.

- Stelle sicher, dass die Treiber für deinen FTDI installiert sind und das Gerät beim Einstecken als COM-Port im Device Manager erscheint.
- Verbinde den Empfänger mit dem FTDI:

<figure markdown>
![FTDI-Verbindung](../assets/images/FTDIConn.png)
<figcaption>Verdrahtung von FTDI zu Empfänger</figcaption>
</figure>

- Halte die BOOT-Taste am Empfänger / Dev-Board gedrückt oder überbrücke vorübergehend die BOOT-Pads, falls der Empfänger statt Tasten Pads verwendet (z. B. mit einer Pinzette), während du das USB / FTDI in den PC steckst.
- Wähle im Configurator die Option `UART` unter `Flashing Method`.
- Stelle sicher, dass du die Schritte im Abschnitt "Flash the Backpack Receiver" oben abgeschlossen hast, und klicke dann auf `Flash` im ExpressLRS-Configurator.
- Warte, bis der Prozess abgeschlossen ist, und du solltest die grüne `Success`-Benachrichtigung sehen.

### Flashen via WiFi {#flashing-via-wifi}

Wenn du einen ExpressLRS-Empfänger flashst, kannst du dich entscheiden, WiFi zum Flashen der Backpack-Firmware zu verwenden.

- Schalte den Empfänger ein (ohne aktiven Sender) und warte, bis er in den WiFi-Modus eintritt (schnell blinkende LED).
- Wenn du NICHT Home WiFi verwendest, verbinde dich mit dem `ExpressLRS RX`-WiFi-Zugangspunkt (Passwort ist `expresslrs`) und navigiere deinen Browser zu http://10.0.0.1/?force=true **BEACHTE DAS ZUSÄTZLICHE ?force=true IN DER url**
- Wenn du Home WiFi verwendest, navigiere deinen Browser zu http://elrs_rx.local/?force=true **BEACHTE DAS ZUSÄTZLICHE ?force=true IN DER url**
- Wähle im Configurator die Option `WIFI` unter `Flashing Method`.
- Stelle sicher, dass du die Schritte im Abschnitt "Flash the Backpack Receiver" oben abgeschlossen hast, und klicke dann auf `Build` im ExpressLRS-Configurator.
- Nimm die gebaute `firmware.bin.gz` (nicht entpacken) und ziehe sie per Drag-and-drop in den File-Upload-Abschnitt der Webseite. Wenn du ein ESP32-basiertes Gerät verwendest, kann der Dateiname `firmware.bin` sein. Ziehe sie per Drag-and-drop in den File-Upload-Abschnitt der Webseite.
- Klicke auf `Update`. Warte kurz (~10s) auf "Update Success! Rebooting...". Der AP sollte automatisch verschwinden und die Verbindung trennen.

<figure markdown>
![WiFi ESP](../assets/images/backpackwifiESP.png)
<figcaption>WiFi ESP</figcaption>
</figure>

## Schritt 2: Verdrahte den Empfänger mit dem Crossbow {#step-2-wire-the-receiver-to-the-crossbow}
Der Empfänger kommuniziert via UART mit dem Crossbow und verwendet das MAVLink-Protokoll mit 115200 Baud.
Wir müssen den `tx`-Pad am Empfänger mit einem der `rx`-Pins am Crossbow verdrahten:

<figure markdown>
![Crossbow-Verdrahtungsdiagramm](../assets/images/rx-to-crossbow-wiring-diagram-v2.png)
<figcaption>Crossbow-Verdrahtungsdiagramm</figcaption>
</figure>

Der Crossbow mini kann via MAVLink auf `RX3` oder `RX1` kommunizieren, je nachdem, welchen Port du verwenden möchtest:

<figure markdown>
![Crossbow-Ports](../assets/images/crossbow-mini-plug.png)
<figcaption>Crossbow-Ports</figcaption>
</figure>

Wenn du den L-Port am mini verwendest, bekommst du auch eine +5V- und GND-Quelle für den Empfänger:

<figure markdown>
![Crossbow-RX-Verdrahtung](../assets/images/rx-to-crossbow-wiring.jpg)
<figcaption>Beispielhafte Crossbow-RX-Verdrahtung</figcaption>
</figure>

## Schritt 3: Konfiguriere den Crossbow für MAVLink {#step-3-configure-the-crossbow-for-mavlink}
Siehe das jeweilige Benutzerhandbuch für dein Crossbow-Modell, um den UART auf das MAVLink-Protokoll mit einer Baudrate von 115200 zu ändern.

Wenn du zum Beispiel den Crossbow mini verwendest und davon ausgehst, dass du den L-Port verwendest:

- Drücke die linke Taste lang, um in das Menü zu gehen
- Drücke kurz die linke Taste, bis du bei `L-Baudrate` bist, und drücke kurz die rechte Taste, um einzutreten
- Drücke kurz die linke Taste, bis `115200` hervorgehoben ist, und drücke kurz die rechte Taste, um zu bestätigen
- Drücke kurz die linke Taste, bis `Exit` hervorgehoben ist, und drücke kurz die rechte Taste, um zu verlassen
- Drücke kurz die linke Taste, bis du bei `Protocol` bist, und drücke kurz die rechte Taste, um einzutreten
- Drücke kurz die linke Taste, bis `L:<protocol>` hervorgehoben ist, und drücke kurz die rechte Taste, bis sie `L:MAVLink` anzeigt
- Drücke kurz die linke Taste, bis `Exit` hervorgehoben ist, und drücke kurz die rechte Taste, um zu verlassen. Mache dasselbe erneut, um das Hauptmenü zu verlassen.

## Schritt 4: Aktiviere Backpack-Telemetrie im ELRS-LUA-Script {#step-4-enable-backpack-telemetry-in-elrs-lua-script}
1. **Auf das LUA-Script zugreifen:**
      - Schalte deinen Sender ein und navigiere zum System-Menü.
      - Führe das ELRS-LUA-Script aus.

2. **Navigiere zum Backpack-Abschnitt:**
      - Scrolle, um den "Backpack"-Abschnitt im LUA-Script zu finden.
      - Wähle die Option "Telemetry".

3. **Aktiviere Backpack-Telemetrie:**
      - Setze die Option "Telemetry" auf `ESPNOW`.
      - Verlasse das Script.
      - Dein TX-Modul ist jetzt konfiguriert, um Telemetrie an den Backpack-Empfänger zu broadcasten.

      **HINWEIS:** Backpack-Telemetrie wird über das 2,4G-WiFi-Band via ESPNOW übertragen (dies sollte eine sehr begrenzte Auswirkung auf alle LoRa-Signale haben, da sie wie ein normaler WiFi-Hotspot über OFDM moduliert wird). Jede Telemetrie-Nachricht, die dein Sender vom Modell empfängt, wird via ESPNOW erneut übertragen. Möglicherweise willst du die Backpack-Telemetrie deaktivieren, um deinen Fußabdruck auf dem RF-Rauschboden zu reduzieren, wenn du sie nicht verwendest, besonders wenn du bei etwas wie einem Renntag bist, wo oft Wettbewerb um das RF-Spektrum herrscht. Das Deaktivieren der Backpack-Telemetrie führt dazu, dass die Crossbow-Integration aufhört zu funktionieren.
      
      Um die Backpack-Telemetrie zu deaktivieren (mache dies nur, wenn du die Crossbow-Integration NICHT verwendest):

      - Führe das ELRS-LUA-Script aus.
      - Scrolle, um den `Backpack`-Abschnitt im LUA-Script zu finden.
      - Wähle die Option "Telemetry".
      - Setze die Option "Telemetry" auf `Off`.
      - Verlasse das Script.

## Schritt 5: Setze das Telemetrie-Ratio {#step-5-set-the-telemetry-ratio}
Der Crossbow benötigt häufige GPS-Koordinaten-Aktualisierungen, um das Modell zu verfolgen und den Link aufrechtzuerhalten.

Die Empfehlung ist, ein Telemetrie-Ratio von zu verwenden:

- `1:2` oder `1:4`, wenn du eine niedrige Paketrate wie 50Hz oder 100Hz verwendest
- `1:2` bis `1:8`, wenn du eine höhere Paketrate wie 250Hz oder darüber verwendest

Um das Telemetrie-Ratio zu ändern:

- Führe das ELRS-LUA-Script aus.
- Scrolle, um die Option `Telem Ratio` zu finden.
- Wähle das Ratio wie oben.
- Verlasse das Script.

## Bestätigen der Funktion {#confirming-operation}
Sobald konfiguriert, schalte dein GPS-ausgestattetes Modell ein und stelle den Link zwischen deinem ELRS-Sender und Empfänger her.
Stelle sicher, dass GPS-Telemetrie auf deinem Handset empfangen wird (gehe zum `Model`-Menü in EdgeTX und prüfe die Telemetrie-Seite, um sicherzustellen, dass du GPS-Koordinaten bekommst).

Der Crossbow-Statusbildschirm sollte jetzt `DLink:100%` anzeigen und `GPS:` sollte die Anzahl der erworbenen Satelliten widerspiegeln. Sobald `GPS:` größer als 6 ist, drücke die rechte Taste, um Heim zu setzen, gemäß dem Benutzerhandbuch.

## Troubleshooting {#troubleshooting}
Wenn du auf Probleme stoßt:

- **Keine Telemetrie-Daten / DLink:0%:** Stelle sicher, dass die Option "Telemetry" im Backpack-Abschnitt des LUA-Scripts auf `ESPNOW` gesetzt ist und dass die Firmware auf dem neuesten Stand ist. Prüfe auch, dass dein Telemetrie-Ratio auf einen Wert gesetzt ist, der häufige Telemetrie-Pakete bereitstellen kann. Als Faustregel genügt ein Ratio irgendwo zwischen 1:2 und etwa 1:16 (je nach deiner Paketrate). Als Troubleshooting-Schritt versuche 1:2, um zu garantieren, dass der Tracker regelmäßige Aktualisierungen bekommt. Für mehr Infos siehe [Paketrate und Telemetrie-Ratio](https://www.expresslrs.org/quick-start/transmitters/lua-howto/#packet-rate-and-telemetry-ratio) und [Telemetrie](https://www.expresslrs.org/quick-start/pre-1stflight/#telemetry)

- **Binding-Probleme:** Überprüfe, dass die Binding Phrase korrekt gesetzt ist und zwischen dem Backpack an deinem Sender und dem Backpack-Empfänger übereinstimmt. Dies sollte auch mit der Binding Phrase übereinstimmen, die du für normale ELRS-Empfänger verwendest.

- **Interferenz / Schlechte Reichweite:** Die Backpack-Telemetrie-Funktion verwendet einen Punkt-zu-Punkt-Link auf WiFi-Basis, um Telemetrie weiterzuleiten. Der Backpack-Empfänger sollte innerhalb von 10m vom ELRS-Sender sein (ideal 5m oder weniger, wenn ein ELRS-Empfänger verwendet wird) für ein gutes WiFi-Signal. Manche ELRS-Sender und -Empfänger haben bessere Backpack-WiFi-Antennen als andere, daher kann deine Erfahrung je nach Hardware unterschiedlich sein. Wenn du Aussetzer im Link zwischen ELRS und dem Tracker erlebst, versuche, die beiden näher zusammenzubringen, oder erwäge, ein ESP32-Dev-Board als Empfänger zu verwenden.
