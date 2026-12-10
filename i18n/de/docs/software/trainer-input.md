---
template: main.html
description: Empfangen von Kanaldaten von externen Quellen.
---

![Software-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Überblick {#overview}

Der ExpressLRS-TX-Backpack hat die Fähigkeit, Kanaldaten von externen Quellen/Backpacks zu empfangen, z. B. dem HDZero-VRX-Backpack.
Diese Kanaldaten können als Trainer-Eingänge an EdgeTX zurückgesendet werden, die dann in Ausgangskanäle gemixt werden können oder konfiguriert werden können,
um Kanäle direkt zu überschreiben, bevor sie an einen Empfänger gesendet werden.

## Anforderungen {#requirements}

- ExpressLRS V4 (minimal)
- TX-Backpack 1.5.2 oder später
- EdgeTX 2.11 oder später

## Handset-Setup {#handset-setup}

Gehe im ExpressLRS-Lua-Script zum Menüeintrag "> Backpack"

![Backpack-Menüeintrag](../assets/screenshots/backpack-menu.png)

Stelle sicher, dass der Backpack eingeschaltet ist

![Backpack aktiviert](../assets/screenshots/backpack-on.png)


Scrolle zu "HT Enable" herunter und setze dies auf "On"

![HT Enable](../assets/screenshots/ht-enable.png)

### Direakter Kanalausgang {#direct-channel-output}

Wie oben erwähnt kann ExpressLRS Kanäle direkt überschreiben, die an den Empfänger gesendet werden.
Stelle dies ein, indem du "HT Start Channel" auf einen Wert von "Aux1" bis "Aux10" einstellst.

![HT Start Aux6](../assets/screenshots/ht-aux6.png)

Als Beispiel: Wenn du AUX6 wählst, sind die Kanal-Overrides die Kanäle 10 aufwärts, abhängig
von der Anzahl der Kanäle, die über den Backpack gesendet werden. Die HDZero-Brille gibt 3 Kanäle für einen Pan/Tilt/Roll-
Kopftracker aus, also wenn "Aux6" für den "HT Start Channel" gewählt ist, werden die Kanäle 10, 11 und 12 überschreibt,
wenn sie an den Empfänger gesendet werden.

!!! note "HINWEIS"
    Es ist wichtig zu bedenken, dass du auch eine Paketrate und einen Schaltermodus wählen musst, die tatsächlich alle
    Kanäle, die du brauchst, an den Empfänger senden. Wenn du zum Beispiel "Aux6" auswählst, musst du entweder 12ch oder 16/2-
    Kanalmodi verwenden.

### EdgeTX-Trainer-Eingang {#edgetx-trainer-input}

Um die Kanalinformationen vom Backpack als Trainer-Port-Daten an EdgeTX zurückzugeben, setze "HT Start Channel" auf
"EdgeTX", wie im Screenshot unten.

![HT Start EdgeTX](../assets/screenshots/ht-edgetx.png)

Um die Trainer-Kanaldaten für EdgeTX in Mixen verfügbar zu machen, gehe zu "Model Setup" und wähle "Trainer" und setze
den Modus auf "Master/CRSF".

![Trainer](../assets/screenshots/trainer.png)
![Master CRSF](../assets/screenshots/master-crsf.png)

Sobald dies erledigt ist, kannst du zum Mixes-Tab gehen und die Quelle als Trainer-Eingang wie TR1, TR2 usw. setzen.

![Mixes](../assets/screenshots/mixes.png)

Mit all dem konfiguriert sollte Kanal 1, der über den Backpack kommt, auf Kanal 10 am Empfänger gemappt sein.

!!! note "HINWEIS"
    Noch einmal: Es ist wichtig zu bedenken, dass du auch eine Paketrate und einen Schaltermodus wählen musst, die tatsächlich alle
    Kanäle, die du brauchst, an den Empfänger senden. Wenn du zum Beispiel TR1 auf Kanal, TR2 auf Kanal 11 usw. mappt, dann
    musst du entweder 12ch oder 16/2-Kanalmodi verwenden.

## Beispielverwendung {#example-usage}

### HDZero-Goggle-Kopfnachführung {#hdzero-goggle-head-tracking}

Dies gilt für die HDZero Goggle, HDZero Goggle 2 und HDZero BoxPro+ (nicht die BoxPro, da sie keinen Backpack hat)

- Stelle sicher, dass der Brille-Backpack mit der neuesten Version der HDZero-VRX-Backpack-Firmware aktualisiert ist
  ![Backpack On](../assets/screenshots/hdzero-backpack-version.png)
- Gehe im Brillen-Menüsystem zum "ELRS"-Abschnitt und stelle sicher, dass der Backpack "On" ist
  ![Mixes](../assets/screenshots/hdzero-backpack-on.png)
- Stelle im "Head Tracker"-Menü sicher, dass "Tracking" auf "On" gesetzt ist
  ![Mixes](../assets/screenshots/hdzero-headtracker-on.png)

Das sollte alles sein, was nötig ist, um die Kopfnachführung mit der HDZero-Brille zu bekommen.

### Boost-Pedal {#boost-pedal}

Ein einfach zu bauendes drahtloses Pedal, das einen einzelnen Kanal high/low durch den ExpressLRS-Backpack senden kann.
Dies wird für die RPM-BOOST-Rennfunktionen der Street League und Underground Drone League oder einen Velocidrone-
Combat-Waffen-Trigger verwendet.

For weitere Details siehe Backpack-PR https://github.com/ExpressLRS/Backpack/pull/201.
