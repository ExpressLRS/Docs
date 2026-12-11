---
template: main.html
description: ExpressLRS unterstützt PWM-Ausgang ohne die Notwendigkeit von Konvertern.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

ExpressLRS unterstützt jetzt direkten PWM-Ausgang von Empfängern. Diese Dokumentation bezieht sich nur auf Empfänger mit nativem PWM-Ausgang, nicht auf Empfänger, die an externe CRSF-zu-PWM-Konverter angeschlossen sind, wie den [CRServoF](https://github.com/CapnBry/CRServoF/) oder [Matek CRSF-PWM-C](http://www.mateksys.com/?portfolio=crsf-pwm).

## Kanal-Mapping und Failsafe {#channel-mapping-and-failsafe}
Das Standard-Kanal-Mapping ist durchgehend: CH1 vom TX geht zu PWM-Output 1, CH2 zu Output 2 usw. Um dies an ESP-basierten Empfängern zu ändern, lass den Empfänger in den WiFi-Modus gehen und verwende dann die WebUI, um das Mapping zu konfigurieren. Jeder Eingangskanal kann auf jeden Ausgangskanal gemappt werden, und derselbe Eingang kann für so viele Ausgänge verwendet werden wie gewünscht. AUX1/CH5 ist immer 1 Bit, daher willst du dieses Mapping wahrscheinlich auf einen Kanal mit höherer Auflösung ändern.

<figure markdown>
![Standard-PWM-Output-WebUI](../assets/images/web-pwmoutput.png)
<figcaption>PWM-Output-WebUI</figcaption>
</figure>

Failsafe-Werte werden ebenfalls über diese UI gesetzt, mit Werten, die von 988us bis 2012us reichen. Failsafe wird eintreten, wenn der Empfänger verbunden ist und die Link-Qualität (LQ) auf 0 fällt, oder 1 Sekunde vergangen ist, ohne dass ein gültiges Kanalpaket empfangen wurde, je nachdem, was zuerst eintritt. Beim Start werden keine Pulse generiert, bis sich ein Sender verbindet, was die ESC-Gasheberekalibrierung mit der Standardmethode "Gas geber hoch vor dem Verbinden" erlaubt. Der Standard-Failsafe-Wert ist 1500us für alle Kanäle außer Output 3, der standardmäßig 988us ist.

## Kanalauflösung {#channel-resolution}
PWM-Ausgang unterliegt weiterhin der Auflösung des ELRS-Protokolls, was bedeutet, dass es standardmäßig immer noch nur 4x Full-Resolution-Kanäle (10 Bit CH1-CH4) und 8x Schalterkanäle (CH5-CH12) gibt. Für die beste Auflösung auf den Schalterkanälen verwende `Switch Mode: Wide` und ein `TLM Ratio` von `1:8` bis `1:256` für 7-Bit-(128-Stellung)-Schalterkanalauflösung. Höhere TLM-Ratios (1:2 und 1:4) werden auf 6-Bit-(64-Stellung)-Auflösung reduziert. Bedenke, dass Schalterkanäle im Wide-Modus einer pro Paket gesendet werden, was 8 Pakete dauert, um alle 7 Kanäle zu senden (z. B. 150Hz-Modus 1:64 = 18,657Hz Updates auf CH6-CH12). AUX1/CH5 wird in jedem Paket in allen Schaltermodi gesendet, ist aber nur 1 Bit (2-Stellung). Siehe [Schalter-Konfigurationen](https://www.expresslrs.org/software/switch-config/) für weitere Informationen.

!!! hint "Full-Resolution-Schaltermodi"
	ELRS v3 unterstützt jetzt [Full-Res-Schaltermodi](https://www.expresslrs.org/software/switch-config/#full-resolution-switch-configuration-modes), die 8, 12 oder 16 Full-Resolution-(10-Bit)-Kanäle bei 100Hz (900MHz und 2,4GHz) oder 333Hz (nur 2,4GHz) bereitstellen. Für PWM-Empfänger mit mehr als 4 Kanälen wird empfohlen, einen der Full-Res-Modi für beste Leistung zu verwenden. 

## Unterstützte Ausgangsmodi {#supported-output-modes}
ELRS-Empfänger unterstützen die folgenden PWM-Ausgangsmodi:

* PWM-Ausgangsfrequenzen: 50Hz, 60Hz, 100Hz, 160Hz, 333Hz, 400Hz
* Normale Pulsbreite (988-2012us - Mitte 1500us), erweiterte Pulsbreite (885-2115us - Mitte 1500us) und auch halbe Pulsbreiten-Servos (494-1006us - Mitte 750us)
* 10kHz Duty Cycle 0-100% PWM (z. B. zum Ansteuern eines gebürsteten Motor-FET)

Zusätzlich zu diesem können Ausgänge auch gesetzt werden auf:

* Binär Ein/Aus (High/Low-Signalausgang)
* DSHOT300 (zum Ansteuern bürstenloser Motor-ESCs; nur ESP32-basierte Empfänger)


## Serielle Ausgabe {#serial-output}
PWM-Empfänger können auch jedes unterstützte [serielle Protokoll](https://www.expresslrs.org/software/serial-protocols/) ausgeben, wie CRSF oder SBUS. [Wähle das gewünschte Ausgabeprotokoll](https://www.expresslrs.org/software/serial-protocols/#receiver-protocol-selection) mit dem ELRS-Lua oder auf dem Model-Tab in der WebUI des Empfängers. 
Die Standard-Pins, die für die serielle Ausgabe verwendet werden, variieren je nach Empfänger. Wenn dein Empfänger einen dedizierten seriellen Port hat (z. B. RadioMaster ER6, ER8, ER8G(V)), wird die serielle Ausgabe über diesen Port erfolgen. Andernfalls [prüfe den Model-Tab](https://www.expresslrs.org/software/serial-protocols/#pwm-receiver-serial-pin-selection) in der WebUI des Empfängers, um zu sehen, welche Pins auf Serial TX und RX gemappt werden können (normalerweise Ch2 und Ch3). 

<figure markdown>
![RadioMaster ER6 serielle Ausgabe](../assets/images/ER6-serial.png)
<figcaption>JST-GH-Serieller-Port am RadioMaster ER6 PWM-Empfänger</figcaption>
</figure>

!!! warning "Erweitertes Output-Mapping"
	Fortgeschrittene Nutzer können serielle, I2C- und PWM-Ausgänge mit der hardware.html-Seite in der WebUI des Empfängers auf jeden verfügbaren Pin remappen. Bitte frage im [ELRS-Discord](https://discord.gg/dS6ReFY), wenn du Hilfe beim Konfigurieren eines nicht-Standard-Empfänger-Output-Mappings brauchst. 
