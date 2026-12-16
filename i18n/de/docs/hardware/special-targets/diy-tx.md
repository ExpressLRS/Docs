---
template: main.html
description: Bauen benutzerdefinierter ESP-basierter ExpressLRS-Sendermodule für JR- und Lite-Buchten.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Benutzerdefinierte Hardware {#custom-hardware}

Möglicherweise einer der größten Vorteile der Verwendung von `ExpressLRS` ist benutzerdefinierte Hardware!

- 📶 [Benutzerdefinierter ESP-2,4-GHz-TX](#custom-esp-24-ghz-tx-for-jr-module-bay)
- 📡 [Benutzerdefinierter Super-Slim-ESP-2,4-GHz-TX](#custom-super-slim-esp-24-ghz-tx-for-lite-module-bay)
- ⚡ [Benutzerdefinierter 900-MHz-TX](#custom-900-mhz-tx-not-built-anymore)

### Benutzerdefinierter ESP-2,4-GHz-TX (für JR-Modulbuchte) {#custom-esp-24-ghz-tx-for-jr-module-bay}

Allen Infos zu diesem Thema findest du [hier](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280)

<figure markdown>
![benutzerdefinierter tx](../../assets/images/diytx0.jpg){ width=50% }
</figure>

### Benutzerdefinierter Super-Slim-ESP-2,4-GHz-TX (für Lite-Modulbuchte) {#custom-super-slim-esp-24-ghz-tx-for-lite-module-bay}

Der Super Slim ist eine Evolution des Slim. Er verwendet dieselbe Basis-Hardware wie der JR-Größe. Er ist dieselbe Größe wie ein R9M Lite und passt in alle Handsets mit einer Lite-Modulbuchte, wie die X-Lite, X9 Lite und Tango 2 (mit dem richtigen Adapter). Der Rest der Infos kann [hier](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim) gefunden werden

<figure markdown>
![benutzerdefinierter tx slim](../../assets/images/diytx1.jpg){ width=50% }
</figure>

### Benutzerdefinierter 900-MHz-TX (wird nicht mehr gebaut) {#custom-900-mhz-tx-not-built-anymore}

Am Anfang wurden 900-MHz-Sender manchmal DIY gebaut. Heute nicht. Wenn du einen hast, ist die max. Ausgangsleistung standardmäßig 100mW, aber mit `UNLOCK_HIGHER_POWER` kann sie auf 250mW erhöht werden.

## Firmware-Leitfaden für benutzerdefinierte Hardware {#custom-hardwares-firmware-guide}

[PlatformIO](https://platformio.org/) ist eine Voraussetzung für die Entwicklung benutzerdefinierter Hardware.

Die Hardware-Pinouts für ExpressLRS werden in [ExpressLRS/targets](https://github.com/ExpressLRS/targets/) aufbewahrt. Klone dieses Repo innerhalb `src/` deines [`ExpressLRS/ExpressLRS`](https://github.com/ExpressLRS/ExpressLRS)-Repos - oder, wenn du einen Build ausführst, passiert es automatisch.

In den Verzeichnissen `RX` und `TX` findest du die Pinouts und Konfigurationen für verschiedene Layouts, die als JSON-Dateien gespeichert sind.

In [`targets.json`](https://github.com/ExpressLRS/targets/blob/master/targets.json) sind alle möglichen Build-Targets für ExpressLRS aufgeführt.

Um auf die Konfiguration deines Targets zuzugreifen, musst du einen neuen Eintrag in die `targets.json`-Datei hinzufügen - kopiere den nächstgelegenen vorhandenen und ändere die Werte, damit sie zu deiner Hardware passen. Es ist kritisch, dass das `firmware`-Feld deinem Prozessor entspricht.

![](../../assets/images/targetsFirmwareSelection.png)

Wähle das passende Build-Target aus PlatformIO:

![](../../assets/images/platformioSetEnv.png)

Nachdem du einen Build ausgeführt hast, sollte dir ein Hardware-Konfigurationsselektor und deine neue Konfiguration begegnen!

![](../../assets/images/UnifiedConfigurationSelector.png)
