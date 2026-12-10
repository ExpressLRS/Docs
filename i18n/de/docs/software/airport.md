---
template: main.html
description: ExpressLRS kann als bidirektionale transparente serielle Datenverbindung über die Luft konfiguriert werden.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note HINWEIS
    Mit der Hinzunahme von [MAVLink](mavlink.md)-Unterstützung in ELRS 3.5 wird nicht mehr empfohlen, Airport für MAVLink-Telemetrie zu verwenden. Bitte siehe die [MAVLink](mavlink.md)-Seite für mehr Infos.
	
## Beschreibung {#description}

AirPort bietet eine Firmware-Option, mit der du ein normales ExpressLRS-Sender-Empfänger-Paar in eine bidirektionale transparente serielle Datenverbindung über die Luft verwandeln kannst.
Ein TX-Modul kann sich per USB mit einem Laptop verbinden, und RX-Module (oder jene, die mit RX-as-TX geflasht wurden) können sich wie üblich mit einem freien UART an deinem Gerät verbinden. Dies ermöglicht eine drahtlose serielle Datenverbindung zwischen TX und RX, als wären sie direkt über seriell verbunden. Beachte, dass die [Datenrate](#data-rate-vs-baud-rate) aufgrund der Paketgröße und der empfindlichen LoRa-Modulationsparameter, die ELRS verwendet, relativ langsam ist. Außerdem hat das Protokoll keine Kenntnis der transportierten Daten, daher gibt es kein ACK oder Retransmission, was zu verworfenen Paketen führen kann.

!!! warning WARNUNG
    Die AirPort-Option ersetzt den RC-Link vollständig und zweckentfremdet ihn als Datenverbindung. Wenn du die RC-Steuerung über ELRS beibehalten möchtest, musst du am Boden und in der Luft jeweils 2x TX und 2x RX betreiben. Ein TX+RX-Paar sendet deine normalen RC-Link-Daten, genau wie jetzt, und das andere TX+RX-Paar sendet die seriellen Daten.

## Erforderliche Hardware {#required-hardware}

<figure markdown>
![Airport-Hardware](../assets/images/airport-hardware.png)
<figcaption>Airport-Hardware</figcaption>
</figure>

* **ExpressLRS-TX-Modul**: Für die Datenverbindung ist ein dediziertes externes TX-Modul erforderlich. Das TX sollte idealerweise einen externen USB-Port haben, damit es leicht an einen Computer angeschlossen werden kann (vorausgesetzt, ein Computer ist der gewünschte Endpunkt der Datenverbindung). Es ist auch günstig, ein Modul mit einem Bildschirm und einer 5-Wege-Taste zu verwenden, was die Auswahl von Paketrate und Leistung erleichtert. Das TX sollte einen ESP-basierten Mikrocontroller verwenden (für den Zugriff auf die WebUI).
* **ExpressLRS-RX**: Jeder ExpressLRS-ESP-basierte Empfänger ist mit AirPort kompatibel (technisch können STM-basierte Empfänger ebenfalls funktionieren, aber es ist schwerer einzurichten und wird daher in diesem Leitfaden nicht behandelt. Empfänger mit höherer Telemetrie-Leistungsausgabe (d. h. 100mW Telemetrieleistung) liefern bessere Ergebnisse.

!!! tip "Frequenzband" 
      Wenn du vor hast, zwei ELRS-Links nebeneinander auf dem Modell zu verwenden (einen für RC und einen für Telemetrie), ist es SEHR empfehlenswert, für jeden Link andere Frequenzen zu verwenden. Zum Beispiel erzielst du gute Ergebnisse mit RC auf 2,4GHz und AirPort auf 900MHz. Die Reichweite wird stark reduziert, wenn sich RC und AirPort im gleichen Frequenzband befinden.

## Datenrate gegenüber Baudrate {#data-rate-vs-baud-rate}

AirPort verwendet einen 64-Byte-Puffer, um die Bytes zu Warteschlangen stellen, die es vom FC oder von der GCS erhält, bevor sie über die Luft gesendet werden. Wenn der Puffer überläuft, werden alle 64 Bytes verworfen. Aus diesem Grund ist es SEHR wichtig, eine serielle Baudrate auszuwählen, die den Fluss der seriellen Bytes begrenzt, damit er der maximalen Over-the-Air-(OTA)-Datenrate entspricht.

Die OTA-Datenrate wird durch die gewählte Paketrate bestimmt. Eine schnellere Paketrate ergibt eine höhere Datenrate auf Kosten der Reichweite. Die Tabelle unten zeigt die Baudrate, die du bei der Konfiguration der AirPort-Funktion verwenden solltest.

| Paketrate | Maximale OTA-Datenrate (Bytes/s) | Auszuwählende Baudrate |
|---|---|---|
| 25Hz | 62 | 600 |
| 50Hz | 125 | 1200 |
| 100Hz | 250 | 2400 |
| 100Hz Full Res | 500 | 4800 |
| 150Hz | 375 | 2400 |
| 200Hz | 500 | 4800 |
| 200Hz Full Res | 1000 | 9600 |
| 250Hz | 625 | 4800 |
| 333Hz Full Res | 1665 | 14400 oder 9600 |
| 500Hz | 1250 | 9600 |
| 1000Hz | 2500 | 19200 |
| 1000Hz Full Res | 5000 | 38400 |

Eine gute Basis ist:

  * 100Hz Full Res bei 4800 Baud für 868/915MHz
  * 333Hz Full Res bei 14400 oder 9600 Baud für 2,4GHz

## Konfigurieren von AirPort {#configuring-airport}

!!! warning WARNUNG
    Sobald AirPort aktiviert ist, gibt es keine Möglichkeit, auf die RX-Einstellungen aus dem LUA-Script zuzugreifen. Bevor du die AirPort-Option aktivierst, wird empfohlen, TX und RX normal zu binden und (mit dem LUA) die Telemetrie-Leistungsausgabe des RX auf maximum zu setzen. Wenn du AirPort bereits aktiviert hast und die RX-Leistung ändern musst, musst du die AirPort-Checkbox deaktivieren, indem du die umgekehrten Schritte der unten stehenden ausführst, die Leistung mit LUA änderst und dann AirPort wieder aktivierst.

!!! warning "Binding Phrasen"
    Verwende eine Binding Phrase, die sich von der unterscheidet, die du für deinen RC-Link verwendest, wenn du RC + AirPort irgendwie nebeneinander betreiben möchtest.


=== "TX Modules"

      1. Flash das TX-Modul mit der neuesten ELRS-Release-Version (AirPort ist seit `v3.3.0` verfügbar). 

      2. Aktiviere WiFi auf dem TX-Modul. Dies kann aktiviert werden, indem du das TX in ein Handset einsteckst und im LUA-Script `WiFi Connectivity` -> `Enable WiFi` wählst. WiFi kann auch über den Bildschirm + 5-Wege-Taste aktiviert werden, wenn dein TX eine hat (während es über USB mit Strom versorgt wird).

      3. Verbinde dich mit einem Computer oder Mobilgerät mit dem TX-WiFi, unter Verwendung deiner bevorzugten Methode (Hotspot oder Home-WiFi).

      4. Öffne die WebUI (`10.0.0.1` für Hotspot oder `http://elrs_tx.local` für Home-WiFi) in einem Browser.

      5. Aktiviere in der ELRS-WebUI die Checkbox `Use as AirPort Serial device`.

      6. Gib im Feld `AirPort UART baud` deine gewünschte Baudrate ein. WICHTIG: Achte beim Wählen deiner Baudrate genau auf den Abschnitt "Datenrate gegenüber Baudrate" oben. Ein guter Standard ist `9600` Baud für 2,4GHz und `4800`` Baud für 868/900MHz.

      7. Klicke auf `SAVE & REBOOT`.

=== "RXes"

      1. Flash den RX mit der neuesten ELRS-Release-Version (AirPort ist seit `v3.3.0` verfügbar). 

      2. Aktiviere WiFi auf dem RX. Dies kann aktiviert werden, indem du den RX einschaltest, ohne dass ein TX eingeschaltet ist, und auf das WiFi-Timeout wartest.

      3. Verbinde dich mit einem Computer oder Mobilgerät mit dem RX-WiFi, unter Verwendung deiner bevorzugten Methode (Hotspot oder Home-WiFi).

      4. Öffne die WebUI (`10.0.0.1` für Hotspot oder `http://elrs_rx.local` für Home-WiFi) in einem Browser.

      5. Aktiviere in der ELRS-WebUI die Checkbox `Use as AirPort Serial device`.

      6. Gib im Feld `UART baud` deine gewünschte Baudrate ein. WICHTIG: Achte beim Wählen deiner Baudrate genau auf den Abschnitt "Datenrate gegenüber Baudrate" oben. Ein guter Standard ist `9600` Baud für 2,4GHz und `4800`` Baud für 868/900MHz.

      7. Klicke auf `SAVE & REBOOT`.

### (Optional) Betriebsprüfungen vor der Installation {#optional-pre-installation-operation-checks}

Sobald du die AirPort-Einstellung auf beiden, TX und RX, aktiviert hast, sollten sie bereit sein, bidirektionale serielle Daten zu senden. Wenn du eine FTDI (USB-zu-seriell-Adapter) zur Hand hast, kannst du bestätigen, dass der Link wie erwartet funktioniert, bevor du ihn in einem Modell installierst.

1. Verbinde dein TX-Modul mit einem geeigneten USB-Kabel mit einem Computer.
2. Öffne einen seriellen Terminal-Client, wie z. B. PuTTY, und verbinde dich mit dem COM-Port deines TX-Moduls mit der Baudrate, die du im obigen Abschnitt gewählt hast.
3. Verbinde deine FTDI mit deinem Computer und schließe den RX an der FTDI an
4. Öffne eine zweite Instanz von PuTTY und verbinde dich mit dem COM-Port deiner FTDI mit der Baudrate, die du im obigen Abschnitt gewählt hast.
5. Tippe Zeichen in jedes PuTTY-Fenster und bestätige, dass du sie in der gegenüberliegenden Terminal-Sitzung sehen kannst (d. h. wenn du in das TX-PuTTY tippst, sollten dieselben Zeichen im RX-PuTTY-Fenster erscheinen). Wenn du Kommunikation siehst, funktioniert alles.

## Installation {#installation}

Verbinde den RX wie üblich mit einem freien UART an deinem Flugcontroller:

<figure markdown>
![AirPort-Empfänger-Verdrahtung](../assets/images/betaFPVrx2400.png)
<figcaption>Beispielhafte AirPort-Empfänger-Verdrahtung</figcaption>
</figure>

Konfiguriere deinen gewählten UART mit dem gewünschten Telemetrie-Protokoll mithilfe des passenden Configurator-Tools für deine FC-Firmware. Wenn du zum Beispiel AirPort für MAVLink in ArduPilot verwendest, würdest du setzen:

* `SERIALN_BAUD` auf die Baudrate, die du im obigen Abschnitt eingegeben hast,
* `SERIALN_OPTIONS` auf `0`,
* `SERIALN_PROTOCOL` auf `1` oder `2` (für MAVLink v1 oder MAVLink v2).

Verbinde den TX per USB mit einem Computer, öffne das Programm, in dem du die Telemetrie anzeigen möchtest, und verbinde dich dann mit dem COM-Port deines TX-Moduls mit der oben eingegebenen Baudrate. Wenn du zum Beispiel AirPort für MAVLink in ArduPilot verwendest, öffnest du Mission Planner / QGC usw., wählst den TX-COM-Port aus, gibst die Baudrate ein und klickst dann auf Connect.
