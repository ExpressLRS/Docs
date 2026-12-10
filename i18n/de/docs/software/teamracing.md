---
template: main.html
description: TeamRacing erlaubt die Auswahl zwischen mehreren verbundenen Modellen und versetzt alle nicht ausgewählten Modelle in den Failsafe.
---

<img src="https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png">

## Was ist Team Racing? {#what-is-team-racing}

Team Racing ist eine Empfänger-Funktion, die es erlaubt, mehrere Modelle gleichzeitig mit einem Sender zu verbinden. Jedes Modell ist einer anderen Schalterstellung zugewiesen und wählt dieses Modell zur Steuerung aus. Jedes nicht ausgewählte Modell wird failsafed und hat seine Telemetrie deaktiviert.

Der Zweck der Empfänger-Auswahl ist, es zu erlauben, ein abgestürztes Modell (das mitten im Rennen körperlich nicht erreichbar ist) zu deaktivieren und dem Piloten zu erlauben, die Kontrolle über ein anderes Modell mit demselben Controller zu übernehmen. In einem Standard-Setup, wenn der Pilot ein neues Modell einsteckt und scharfschaltet, werden beide Modelle reagieren und scharfschalten, was unglaublich unerwünscht ist. Dies würde bei einem Team-Race-Event wie MultiGP Mayhem verwendet.

### Formale Definition {#formal-definition}

Team Racing ist in diesem Kontext definiert als:

* 0 oder 1 aktive Sender mit einer eindeutigen Binding Phrase. "Ein Pilot, der seinen Sender bedient"
* Mehrere Empfänger, die an die Binding Phrase dieses Senders gebunden sind, alle gleichzeitig mit Strom versorgt.
* Der Pilot kann lenken, welcher Empfänger derzeit "aktiv" ist, einschließlich:
  * Senden von Kanaldaten und LinkStats-Informationen an den Flugcontroller
  * Übertragen von Telemetrie an den TX
  * Aktualisieren der Servo-Positionen

### Team Racing tut NICHT {#team-racing-does-not}

* Erlauben, dass mehrere Piloten (mehr als 1 aktiver Sender) ein Modell steuern. Es gibt nur eine Binding Phrase und die ExpressLRS-Regel ist ein aktiver Sender pro Binding Phrase.
* Unterstützen unterschiedlicher Paketraten / Schaltermodi pro Modell. Alle Modelle verwenden dieselben Paketparameter.
* Ermutigen, Piloten mehrere aktive Modelle gleichzeitig fliegen zu lassen, z. B. ein Modell starten und in den Autopiloten versetzen, dann zu einem zweiten Modell wechseln, um es zu jagen, indem das erste über den TeamRace-Schalter einfach in den Failsafe versetzt wird.
* VTX-Leistungseinstellungen beim Wechseln anpassen.

## Setup {#setup}

Zwei Konfigurationsparameter sind im Receiver-Lua vorhanden (ExpressLRS Lua -> "Other Devices" -> (Empfänger-Eintrag auswählen) -> Team Race). Siehe [ExpressLRS-Lua-Script](../quick-start/transmitters/lua-howto.md#team-race)

* Channel - Der Kanal, der geprüft wird, um das derzeit ausgewählte Modell zu bestimmen.
* Position - Welche Stellung des TeamRace-Kanals dieses Modell aktiviert.

Kein Flugcontroller-Setup ist nötig. Die Empfänger-Auswahl ist für den Flugcontroller völlig transparent-- die Kanäle werden aufhören, sich zu aktualisieren, und es sollte normal failsafen. **HINWEIS** Servos warten 1s, bevor sie zu den Failsafe-Positionen wechseln, was länger als normal sein kann (LQ auf 0 fallend ist normalerweise schneller als das 1s-Hard-Timeout).

Team Racing funktioniert im Hybrid- und Wide-Schaltermodus sowie in FullRes-Paketmodi. Wenn sich der Empfänger in einem TeamRace-Mismatch-Modus befindet, zeigt die LED das "Model Mismatch"-Blinkmuster / die Farbe an. Das Lua zeigt keinen Model Mismatch an, da die Telemetrie deaktiviert ist.

## VTX-Steuerung {#vtx-control}

Es wird derzeit keine VTX Admin / Control ausgeführt, wenn ein Modell abgewählt wird, da es viele Möglichkeiten gibt, wie ein Nutzer seinen VTX in den Pit-Modus bringen könnte: ExpressLRS VTX Admin Pit Switch, Betaflight PitMode-Modusschalter oder USER1/USER2/pinio_box-Stromabschaltung. Der Nutzer muss seine Methode weiterhin so konfigurieren, dass er den abgewählten VTX unter Verwendung des Team-Race-Kanals deaktiviert. Für CRSF-Modus-Serienausgabe garantiert ExpressLRS, dass mindestens ein Paket mit der richtigen abgewählten Kanalstellung an den Flugcontroller gesendet wird, um dies zu handhaben.
