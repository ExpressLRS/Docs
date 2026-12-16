---
template: main.html
description: Aktualisieren von ExpressLRS-Empfängern über Betaflight-Seriellen-Passthrough.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Allgemeine Anweisungen {#general-instructions}

Sobald du ELRS auf deine Empfänger geflasht hast, können sie bequem über die Passthrough-Funktion von Betaflight (und ähnlicher FC-FW) aktualisiert werden. Dies ist ein relativ einfacher Prozess.
  
1. Öffne VS Code oder den Configurator und bereite das Kompilieren und Hochladen vor.  
2. Schließe deinen FC an deinen Computer an, aber verbinde NICHT mit dem Betaflight-Configurator.  
3. Wähle `env:YOUR_RX_via_Betaflight_Passthrough` und klicke auf upload.  
4. Das war's!

## ESP-spezifische Anweisungen {#esp-specific-instructions}

Seit 1.0.0 können ESP-Empfänger über Passthrough aktualisiert werden, ohne die Boot-Taste zu verwenden, solange die Firmware nicht beschädigt ist. Wenn du es nicht zum Laufen bringst, ist deine Firmware möglicherweise beschädigt, in diesem Fall musst du die Telemetrie-Funktion in Betaflight vorübergehend ausschalten. Wenn es immer noch nicht funktioniert, könnte der Bootloader durcheinander sein, und die folgenden Schritte sollten funktionieren.

1. Öffne VS Code oder den Configurator und bereite das Kompilieren und Hochladen vor.  
2. Schließe deinen FC an deinen Computer an, aber verbinde NICHT mit dem Betaflight-Configurator und versorge den RX NICHT mit Strom. Wenn dein RX über USB mit Strom versorgt wird, löte das Stromdraht ab, damit du ihn manuell unabhängig vom Flugcontroller einschalten kannst.  
3. Halte die Boot-Taste des RX oder überbrücke den Boot-Jumper.  
4. Wähle `env:YOUR_RX_via_Betaflight_Passthrough` und klicke auf upload.  
5. Warte, bis die Kommandozeile `.....-----` anzeigt.  
6. Schließe eine Batterie an oder versorge den RX auf andere Weise mit Strom.

## Troubleshooting {#troubleshooting}

- Wenn das Flashen fehlschlägt (eine Erfolgsmeldung angezeigt wird, aber Fehler über der endgültigen Erfolgsausgabe erscheinen), prüfe, ob es den richtigen COM flasht. Manchmal erzeugt ein Ethernet-Adapter auf deinem Mainboard einen COM-Port, was das Script verwirrt und es versucht, auf diesen COM zu flashen. 
   
      - Eine möglicherweise functioning Lösung wäre, die Dateien `UARTUpload.py` und `BetaflightinitPassthrough.py` in `src/python` manuell zu bearbeiten.
      - Eine andere mögliche Lösung könnte das [Ändern des COM auf eine höhere Nummer](http://www.co2meters.com/Documentation/AppNotes/AN134-Change-COM-Ports.pdf) für die unnötigen COMs sein 

- Manchmal muss der Boot-Jumper oder die Boot-Taste verwendet werden, während der Empfänger mit Strom versorgt wird.

## ArduPilot-Anweisungen (Community-Beitrag, ungeprüft) {#ardupilot-instructions-community-contribution-untested}

- Verbinde den Autopiloten mit einem PC über ein USB-Kabel und verbinde dich mit einer Ground Station (d. h. Mission Planner, QGC usw.).
- Setze `SERIAL_PASSTIMO` auf eine Zeitdauer (in Sekunden), die dir genug Zeit gibt, dich mit der Konfigurationssoftware des Sensors zu verbinden. 30 bis 60 Sekunden sind eine gute Wahl
- Setze `SERIAL_PASS2` auf die Nummer des seriellen Ports, der mit dem Sensor verbunden ist. D. h. “2”, wenn der Sensor mit Telem2/Serial2 verbunden ist.
- Stelle sicher, dass du die Baudrate jedes Ports zweckmäßig mit dem Parameter `SERIALx_BAUD` einstellst. Die Raten können für jeden Port unterschiedlich sein. ArduPilot übernimmt das Puffern.
- Drücke die “Disconnect”-Schaltfläche auf der Ground Station, aber lass das USB-Kabel vom PC zum Autopiloten angeschlossen.
- Öffne die Konfigurationssoftware des Sensors und verbinde dich mit dem COM-Port des Autopiloten. Wenn alles gut geht, sollte die Konfigurationssoftware so funktionieren wie wenn der PC direkt mit dem Sensor verbunden ist
- Wenn die Konfiguration keine Verbindung herstellt, gibt es einige Dinge zum Ausprobieren:
- Manche Konfigurationssoftware erlaubt standardmäßig nicht, sich mit dem COM-Port des Autopiloten zu verbinden, hat aber möglicherweise eine Option, um alle verfügbaren COM-Ports anzuzeigen
- Wenn keine seriellen Nachrichten vom PC empfangen werden, läuft das Timeout ab und SERIAL_PASS2 kehrt zu -1 zurück

   Du kannst auch die [offiziellen ArduPilot-Dokumente](https://ardupilot.org/plane/docs/common-serial-passthrough.html) für seriellen Passthrough konsultieren.
