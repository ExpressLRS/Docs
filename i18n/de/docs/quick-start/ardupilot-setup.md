---
template: main.html
description: ExpressLRS kann mit ArduPilot verwendet werden! Diese Anleitung deckt die richtigen ArduPilot-Parameter für dich ab.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## ArduPilot-Serielles Setup {#ardupilot-serial-setup}

Die ArduPilot-Firmware muss 4.1 oder höher sein, um das CRSF-Protokoll auszuführen.
Wie bei jedem seriellen Empfänger musst du die TX/RX-Pads an einem UART auf deinem Flugcontroller anschließen und dann Serial RX im entsprechenden UART in ArduPilot aktivieren.
In Mission Planner musst du zu ```config tab -> parameter tree``` gehen
```
SERIALx_PROTOCOL = 23 (RCIN)
RSSI_TYPE = 3 (ReceiverProtocol)
```
Unsere Paketrate unterscheidet sich von der ArduPilot-CRSF-Paketrate, und ArduPilot wird weiterhin die Abweichung melden, aber neuerdings gibt es eine Option, die Meldung zu unterdrücken. Derzeit stellt ArduPilot eine Möglichkeit bereit, diese Benachrichtigung mit dem folgenden Parameter zu unterdrücken. (Dies hat keine Auswirkungen auf den RC-Link oder den Telemetrie-Link.)
```
RC_OPTIONS turn on Bit 9th which is  "Suppress CRSF mode/rate message for ELRS systems".
```
Ein weiteres Bit, das du auf RC_Options aktivieren solltest, ist die Verwendung der 420K-Baudrate. ExpressLRS-Empfänger verwenden 420K-Baudrate, um mit Flugcontrollern zu kommunizieren.

<figure markdown>
![RC_Options-Bitmaske](../assets/images/ArduRCOPTIONS.png)
</figure>

Sobald du den obigen Parameter gesetzt hast, mache einen Power-Cycle am Flugcontroller, indem du Batterie und USB trennst und wieder anschließt. ArduPilot sollte automatisch mit ELRS laufen, aber wenn es fehlschlägt, setze das 9. Bit des Parameters ``RC_PROTOCOL`` auf 1 (CRSF-Option)
 und setze den anderen Parameter wie unten:
```
SERIALx_PROTOCOL = 23 (RCIN)
SERIALx_BAUD = 115
RSSI_TYPE = 3 (ReceiverProtocol)
```

## ArduPilot-Flugmodi {#ardupilot-flight-modes}
Der Standard-Flugmodus-Kanal von ArduPilot ist Kanal 8, aber der ELRS-8-Stellung-Kanal liegt auf Kanal 12 (im Hybrid-Schaltermodus). Du musst dein Handset so einstellen, dass es Kanal 12 als Flugmodi verwendet, und den ArduPilot-Parameter setzen:
```
FLTMODE_CH=12
```
Wenn du den Wide-Schaltermodus verwendest (nur in ELRS V2 und höher verfügbar), kannst du jeden Kanal für deine 8-Flugmodauswahl verwenden (außer Kanal 15, was LQ ist, und Kanal 16, was RSSI ist).
## ArduPilot RSSI und Link-Qualität {#ardupilot-rssi-and-link-quality}
Um RSSI und LQ im OSD (in %) angezeigt zu bekommen, setze:
```
RSSI_TYPE = 3 (ReceiverProtocol)
```

und gehe zu deinem OSD-Tab und platziere dein RSSI- und LQ-Element, wo du sie haben willst.

Wenn du eine Verzögerung oder Latenz in der Steuerung spürst, prüfe die RX-Verbindung zum Flugcontroller.
Auf manchen Flugcontrollern musst du einen voll-DMA-unterstützten Eingangspin verwenden.

Viel Spaß beim Fliegen! :airplane:
