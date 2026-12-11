---
template: main.html
description: Serielles Empfängerprotokoll für PWM- und normale serielle Empfänger.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Beschreibung {#description}

ExpressLRS-Empfänger können mit einer Vielzahl von seriellen Protokollen kommunizieren:

- CRSF (Crossfire) + invertiert
- SBUS + invertiert
- SUMD
- DJI RS2 Pro (modifiziertes SBUS mit vorkonfigurierten Grenzwerten)
- HoTT Telemetry
- Tramp
- SmartAudio

## Empfänger-Protokollauswahl {#receiver-protocol-selection}

!!! note Hinweis
    Bei R9MM- und R9-Mini-Empfängern werden die Protokolle `SBUS`, `DJI RS2 Pro` und `CRSF Inverted` auf dem SBUS-(A2)-Pad ausgegeben.
    Dies ist eine Hardware-Beschränkung dieser Empfänger, da sie keine softwarekontrollierbaren Inverter haben.

Bei einem seriellen Empfänger oder einem PWM-Empfänger mit für serielle Kommunikation konfigurierten Ausgangspins (wie unten zu sehen) kann das für die serielle Kommunikation verwendete Protokoll in der Empfänger-WebUI im Abschnitt `Serial Protocol` ausgewählt werden.

<figure markdown>
![PWM-serielle Protokolle](../assets/images/pwm-serial-protocol.png)
</figure>

Alternativ gibst du im Lua-Script `> Other Devices` ein und änderst den Wert des `Protocol`-Felds.

<figure markdown>
![Lua-Protokollauswahl](../assets/screenshots/receiver-protocol.png)
</figure>

## Serielle Pin-Auswahl bei PWM-Empfängern {#pwm-receiver-serial-pin-selection}

Ein PWM-Empfänger kann auch konfiguriert werden, um über zwei seiner Pins seriell zu kommunizieren. Die genauen Pins variieren je nach Empfänger. Dies kann entweder in der Empfänger-WebUI oder im Empfänger-Lua-Script konfiguriert werden.

!!! note Hinweis
    Nicht alle Pins unterstützen serielle Kommunikation. Nur die Pins, die seriell unterstützen, haben die Option im `Mode`-Dropdown in der WebUI oder im `Output Mode`-Feld im Lua-Script.

### WebUI {#webui}

Starte die WebUI am Empfänger und gehe zum `Model`-Tab. Von dort kannst du `Serial TX` oder `Serial RX` auf einem Ausgangspin auswählen, der serielle Kommunikation unterstützt.

<figure markdown>
![WebUI-Protokollauswahl](../assets/images/receiver-serial.png)
</figure>

Sobald du die Ausgangspins konfiguriert hast, um serielle Kommunikation zu erlauben, wird dir ein neuer Abschnitt `Serial Protocol` unterhalb des Abschnitts `PWM Output` angezeigt. In diesem Abschnitt kannst du das serielle Protokoll wählen, das du verwenden möchtest.

### Lua-Script {#lua-script}

Wenn du mit dem Sender mit dem Empfänger verbunden bist, öffne das ExpressLRS-Lua-Script und wähle `> Other Devices`, dann wähle
`> Output Mapping`. Wähle auf diesem Bildschirm den Ausgangskanal/-Pin, der seriell unterstützt (entweder Serial TX oder RX), und setze dies als Ausgangsmodus. Das Setzen eines aktiviert automatisch den anderen passenden Pin für serielle Kommunikation.

<figure markdown>
![Output-Mapping-seriell](../assets/screenshots/receiver-serial.png)
</figure>

## Zweite serielle Schnittstelle an ESP32-Non-PWM- und PWM-Empfängern {#second-serial-interface-on-esp32-non-pwm-and-pwm-receivers}

Ab der Firmware-Version 3.5 kann an jedem mit diesem versehenen PWM-Output oder an freiliegenden Pins einiger Non-PWM-Empfänger zusätzlich eine serielle Schnittstelle (Serial2) zugewiesen werden, um eines der verfügbaren seriellen Protokolle zu betreiben. Beide seriellen Schnittstellen können gleichzeitig verwendet werden. Dies ermöglicht Setups wie das gleichzeitige Betreiben einer CRSF-Flügelstabilisierungseinheit und HoTT-Telemetrie, Tramp oder SmartAudio. Serial2 kann auch verwendet werden, um die Verdrahtung von z. B. einer SBUS-Verbindung an Receivern zu vereinfachen, die die erste serielle Schnittstelle auf separaten Steckern haben (z. B. RM-Empfänger mit JST-Steckern).

### Zuweisen von Serial2 TX im Vergleich zu Serial2 RX und Serial2 TX {#assigning-serial2-tx-vs-serial2-rx-and-serial2-tx}

Die meisten unterstützten seriellen Protokolle sind unidirektional (nur Daten senden) oder bidirektional (Daten senden und empfangen) auf einem einzelnen Draht (half duplex). Für diese Protokolle ist es nur erforderlich, einen TX-Pin zuzuweisen. Echte (full duplex) serielle Protokolle erfordern die Zuweisung von RX und TX. Die folgende Liste zeigt die Konfigurationsanforderungen für die unterstützten Protokolle:

- CRSF und MAVLINK: erfordern Serial2 TX und zusätzlich Serial2 RX, wenn das Gerät Daten zurückgibt (z. B. Telemetrie) 
- alle anderen: erfordern nur Serial2 TX

### Konfigurieren von Serial2 an ESP32-PWM-Empfängern {#configuring-serial2-on-esp32-pwm-receivers}

Serial2 wird am besten über die WebUI konfiguriert, kann aber auch über das LUA-Script konfiguriert werden.

Öffne die WebUI wie im Abschnitt "So gelangst du zur Web UI" beschrieben und scrolle zur PWM-Output-Tabelle herab. Jeder PWM-Output mit dem blauen Serial2-Feature-Tag kann verwendet werden, um Serial2 TX oder Serial2 RX zuzuweisen. 

<figure markdown>
![Feature-Flags](../assets/images/Serial2-1.png)
</figure>

Weise Serial2 TX zu. Wenn es für das serielle Protokoll, das du betreiben willst, erforderlich ist, weise auch Serial2 RX zu. In diesem Beispiel wollen wir ein Protokoll betreiben, das nur Serial2 TX erfordert (siehe Abschnitt oben). Wähle Serial2 TX über die Mode-Dropdown-Liste auf dem gewünschten PWM-Output.

<figure markdown>
![Modusauswahl](../assets/images/Serial2-2.png)
</figure>

Scrolle etwas weiter nach unten. Eine neue Zeile namens Serial2 protocol ist jetzt verfügbar, um das gewünschte Protokoll zu wählen.

<figure markdown>
![Serial2-Protokoll](../assets/images/Serial2-3.png)
</figure>

Speichere die Konfiguration mit der SAVE-Schaltfläche am unteren Ende der Seite.

Starte den Empfänger neu und verbinde dein serielles Gerät mit dem konfigurierten PWM-Output.

### Konfigurieren von Serial2 an ESP32-Non-PWM-Empfängern {#configuring-serial2-on-esp32-non-pwm-receivers}

Einige Nicht-PWM-Empfänger wie der RadioMaster RP4TD haben freie Pins freiliegend. Die Pins sind standardmäßig für Serial2 konfiguriert. Für die Serial2-Protokollauswahl verwende das ELRS-LUA-Script und folge dem Protocol-2-Abschnitt von [`Other Devices`](https://www.expresslrs.org/quick-start/transmitters/lua-howto/?h=2+protocol#other-devices).

<figure markdown>
![Non-PWM-Empfänger](../assets/images/Serial2-4.png)
</figure>

## SBUS-Hinweise {#sbus-notes}

Wenn deine Hardware CRSF-Protokollunterstützung hat, verwende das CRSF-Protokoll. Die meisten Flugcontroller-Firmware haben CRSF-Protokollunterstützung.

SBUS wurde für ältere Hardware hinzugefügt, die CRSF nicht unterstützt, oder für Flugstabilisierer, die SBUS-Eingang erfordern. Das Protokoll hat nur Kontrollpakete und keine Flugcontroller-Telemetrie. Verschiedene Hersteller, die SBUS als Steuerungsprotokoll verwenden, verwenden ihre eigenen Telemetrie-Protokolle.

## SUMD-Hinweise {#sumd-notes}

SUMD ist das Graupner-HoTT-Busprotokoll, das verwendet wird, um Mehrkanal-Daten über eine einzelne serielle Linie zu übertragen. Es überträgt bis zu 16 Full-Res-Kanäle mit einer Rate von 100Hz und wird hauptsächlich verwendet, um digitale Kanaldaten an Flybarless-Regelsysteme für Helikopter und ältere Flugcontroller zu liefern.

Wie schon oft in diesem Handbuch erwähnt, erwartet ExpressLRS, dass AUX1 (Kanal 5) den Arm-Zustand steuert. Dies kann zu einem Konflikt führen, wenn serielle Protokolle wie SUMD in Verbindung mit Geräten mit festen Kanalzuweisungen verwendet werden. Um das Problem zu umgehen, implementiert SUMD ein Kanal-Remapping, indem es die Kanäle 5 und 8 in seiner seriellen Ausgabe vertauscht:

<figure markdown>
![sumd](../assets/images/sumd1.png)
</figure>

Dies eröffnet die Möglichkeit, eine lineare Ausgangskanalfolge für die Kanäle 1 bis 7 mit einem geeigneten OpenTX/EdgeTX-Mixer-Setup zuzuweisen.

Beispiel: Microbeast-Flybarless-Controller ohne RPM-Governor. (Folge dem Microbeast-Handbuch, um den Single-Line-Empfängermodus einzurichten.)

Microbeast erwartete Kanalfolge für SRXL/SUMD:

<figure markdown>
![sumd-Kanalfolge](../assets/images/sumd2.png)
</figure>

Erforderliches OpenTX/EdgeTX-Mixer-Setup, um die von Microbeast erwartete Kanalfolge zu erfüllen:

<figure markdown>
![sumd-Mixer](../assets/images/sumd3.png)
</figure>

## DJI RS2 Pro-Hinweise {#dji-rs2-pro-notes}

Hier sind ein paar Dinge, auf die du dich einstellen solltest, wenn du diesen Empfängermodus verwendest:

- Der ELRS-TX sollte auf 100Hz Full und der Schaltermodus auf 8ch gesetzt sein.
- Die Kanäle 1, 2, 4 sind Pan, Tilt, Roll
- Aux1/CH5 wird nicht verwendet, sollte aber als Arming-Schalter gesetzt und in der ungescharfgeschalteten Stellung (Low) belassen werden.
- Aux2/CH6 sollte ein 3-Stellung-Schalter sein. Von der Mittelstellung des Schalters zu high/low kann Rec Start/Stopp oder Fotos aufgenommen werden.
- Aux3/CH7 sollte ein 3-Stellung-Schalter sein. Jede der 3 Stellungen entspricht den Modi 1, 2 oder 3.
- Aux4/CH8 sollte ein 3-Stellung-Schalter sein. Von der Mittelstellung des Schalters zu high/low können Selfie oder Recenter aktiviert werden.
- Rec, Fotos, Recenter und Selfies werden durch Umschalten des Schalters von der Mittelstellung zu high/low und zurück in die Mitte in einer schnellen 0,4s-Bewegung erledigt. Mit etwas ETX- und Mixer-Magie können diese Funktionen verbessert und auf Tasten usw. gemappt werden.
- ETX-Outputs für die Kanäle sollten -100 bis 100 sein.

For weitere Informationen siehe bitte [PR 2140](https://github.com/ExpressLRS/ExpressLRS/pull/2140)

## HoTT-Telemetrie-Hinweise {#hott-telemetry-notes}

Das HoTT-Telemetrie-Serielle-Protokoll erlaubt, mehrere Graupner-HoTT-Telemetrie-Geräte anzuschließen, und soll die wachsende Community von ELRS-Enthusiasten unterstützen, die Starre-Flügel- oder Helikopter-Modelle fliegen, indem es Zugriff auf kommerziell verfügbare externe Telemetrie-Geräte ohne Verwendung von Flugcontrollern oder DIY-Daten-Hubs bietet.

Ein typischer Anwendungsfall für ein elektrisches Starre-Flügel-Modell könnte das elektrische Schweizer-Messer SM Unisens-E verwenden, um Flugbatteriedaten wie Spannung, Strom, verbrauchte Kapazität und Flugdaten wie Höhe, vertikale Geschwindigkeit herunterzuladen, während ein Elektro-Segelflugpilot einen YGE- oder Graupner-Telemetrie-ESC wählen könnte, um Flugbatteriedaten herunterzuladen, und ein GPS/Vario, um Flugdaten wie GPS-Position, GPS-Geschwindigkeit, GPS-(MSL)-Höhe zusammen mit barometrischer vertikaler Geschwindigkeit und barometrischer Höhe herunterzuladen.

HoTT-Telemetrie-Beispielsetup - GPS/Vario und Spannungsmodul an einen RadioMaster-ER6-Empfänger angeschlossen:

<figure markdown>
![HoTT-Telemetrie-Beispielsetup - GPS/Vario und Spannungsmodul an ER6 angeschlossen](../assets/images/HoTT-TLM-P1.png)
</figure>

Getestete Empfänger:

ESP8285 platform

- BetaFPV Nano RX 2.4 GHz
- Happymodel EPW6

ESP32 platform

- BetaFPV SuperD 900MHz
- BetaFPV SuperP 14ch
- RM ER6 (G and V variants too)
- RM ER8 (G and V variants too)

Getestete HoTT-Telemetrie-Geräte (OEM und 3rd Party):

- Graupner 33600 GPS/Vario
- Graupner 336001 Vario
- Graupner 33631 Voltage Module
- Graupner S3046 ESC +T50 (all other +T ESCs will work too)
- SM GPSLogger 3
- SM Unisens-E
- SM Microvario (with TEK support)
- YGE 35LVT. ESC (all other YGE Telemetry ESCs will work too)
- VSpeak Vario Pro
- X-Vario 2
- VSpeak turbine telemetry (minimum requirement ExpressLRS firmware V4, EdgeTX firmware 2.11.0)

Das HoTT-Telemetrie-Protokoll läuft auf einem multi-device-fähigen Single-Wire-Half-Duplex-Bus und erfordert einen Bus-Master, um die Kommunikation zwischen dem Bus-Master und den angeschlossenen Geräten zu orchestrieren. Der ELRS-Empfänger agiert als Bus-Master, der mit den Geräten kommuniziert. Der Bus-Master empfängt ausgewählte HoTT-Telemetrie-Daten, die an den ELRS-CRSF-Protokoll-basierten Over-the-Air-Telemetrie-Downlink weitergeleitet werden. Die Liste der bereitgestellten zusätzlichen Telemetrie-Sensoren zeigt die für EdgeTX verfügbaren Telemetrie-Sensoren, abhängig von den HoTT-Telemetrie-Geräten, die am HoTT-Telemetrie-Bus angeschlossen sind:

- Baro-Höhe (AGL)
- Baro-Vertikalgeschwindigkeit (Vario)
- GPS-Breitengrad
- GPS-Längengrad
- GPS-Bodengeschwindigkeit
- GPS-Kurs
- GPS-Höhe (MSL)
- GPS-Anzahl der Satelliten
- GPS-Distanz - möglich, wenn als EdgeTX-berechneter Sensor hinzugefügt
- GPS-zurückgelegte Distanz - möglich mit LUA-Script
- Batterie-Spannung
- Batterie-Strom
- Batterie-Kapazität
- Batterie-Restbestand
- zusätzliche Temp-, Volt- und RPM-Sensoren abhängig von angeschlossenen HoTT-Telemetrie-Geräten

Unterstützte VSpeak-ESC-Turbinen-Telemetrie-Sensoren:

- ESC ASpd Airspeed 1 = 1km/h (only if ECU provides)
- ESC VOLT0 ECU 1 = 0.1V
- ESC VOLT1 Pump voltage/PWM 1 = 0.1V or 100PWM depending on ECU
- ESC RPM0 RPM	1 = 10 RPM
- ESC RPM2 Fuel in ml 1 = 1ml
- ESC RPM3 Fuel flow in ml/min 1 = 1ml/min
- ESC TEMP2 EGT 1 = 10C
- ESC TEMP5 Throttle 1 = 1%
- ESC TEMP6 Status ECU specific status table index

Anforderungen für die Verwendung von HoTT-Telemetrie:

- Der serielle Port muss aktiviert sein. Der serielle Port ist bei einigen Receivern standardmäßig aktiviert, z. B. RadioMaster ER6x/ER8x-Empfänger. Bei anderen Receivern muss der serielle Port über die WebUI oder das LUA-Script aktiviert werden, siehe Abschnitt WebUI und Lua-Script oben.
- Das serielle Protokoll muss auf HoTT Telemetry gesetzt sein, siehe Abschnitt WebUI und Lua-Script oben.
- Bei manchen Receivern sind Adapterkabel erforderlich.

Adapterkabel

Ob ein Adapterkabel erforderlich ist, hängt von der Plattform ab, auf der der Empfänger basiert (ESP8285 oder ESP32), und von der Art, wie der serielle Port am spezifischen Receiver designt ist. RadioMaster verwendet einen dedizierten JST-Stecker, bei anderen Receivern, einschließlich des BetaFPV SuperP, werden ein oder zwei der PWM-Servo-Stecker verwendet.

ESP32-basierte Empfänger mit serieller Schnittstelle auf dedizierten PWM-Servo-Steckern wie der BetaFPV SuperP 14ch:

- Kein Adapterkabel erforderlich. HoTT-Sensoren können direkt am PWM-Servo-Stecker eines beliebigen der für Serial2 TX konfigurierten PWM-Pins angeschlossen werden (siehe Abschnitt oben).

ESP32-basierte Empfänger mit serieller Schnittstelle auf dem JST-Stecker.

- RadioMaster ER6x/ER8x benötigen einen JST-zu-JR-Adapter. Das im Paket enthaltene JST-Pigtail von RadioMaster kann verwendet werden.
- Achtung: Der SuperP 14ch hat ebenfalls einen JST-Stecker, aber dieser kann nicht als serieller Port verwendet werden, siehe die erste ESP32-Kategorie.
- Alternativ verwende einen beliebigen der für Serial2 konfigurierten PWM-Pins (siehe Abschnitt 2 oben).

<figure markdown>
![RM ER6 und ER8](../assets/images/HoTT-TLM-P5.png)
</figure>
<figure markdown>
![Adapterkabel ohne Diode](../assets/images/HoTT-TLM-P7.png)
</figure>

ESP8285-basierte Receiver:

- Erfordern eine Schottky-Diode zwischen Serial RX und Serial TX:  

<figure markdown>
![Adapterkabel](../assets/images/HoTT-TLM-P2.png)
</figure>

Beispielhafte Realisierung eines Adapterkabels mit Diode für ESP8285-Non-PWM-Receiver wie den BetaFPV Nano RX:

<figure markdown>
![Adapterkabel-Realisierung](../assets/images/HoTT-TLM-P3.png)
</figure>

Beispielhaftes Adapterkabel-Setup für ESP8285-PWM-Receiver wie den Happymodel EPW6:

<figure markdown>
![SuperP 2](../assets/images/HoTT-TLM-P6.png)
</figure>
