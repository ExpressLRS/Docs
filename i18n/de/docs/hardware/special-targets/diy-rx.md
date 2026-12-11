---
template: main.html
description: Bauen benutzerdefinierter ESP-basierter ExpressLRS-Empfänger für 2,4GHz und 900MHz.
---
![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Benutzerdefinierte Hardware {#custom-hardware}

Möglicherweise einer der größten Vorteile der Verwendung von `ExpressLRS` ist benutzerdefinierte Hardware!

- 📶 [Benutzerdefinierter ESP-2,4-GHz-RX](#custom-esp-24-ghz-rx)
- 📡 [Benutzerdefinierter ESP-900-MHz-RX](#custom-esp-900-mhz-rx)
- ⚡ [Flashen ESP-basierter RX](#flashing-custom-rx)

### Benutzerdefinierter ESP-2,4-GHz-RX {#custom-esp-24-ghz-rx}

<figure markdown>
![20x20 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_20x20/v2.0/img/top.PNG){ width=40% }
<figcaption markdown>[20x20 RX](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_20x20)</figcaption>
</figure>

- 20x20-Footprint und verwendet 0805-Größen-SMD-Komponenten. Die SMD-Komponenten wurden auf der PCB auf eine lötkolbenfreundliche Weise positioniert. 🚸

<figure markdown>
![RX Nano](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_Nano/img/front.jpg){ width=40% }
<figcaption markdown>[ELRS Nano](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_Nano)</figcaption>
</figure>

- Der `ELRS Nano` RX ist 18mm x 11mm groß und hat die gleiche Belegung wie der `Crossfire Nano` RX. Das ermöglicht den direkten Anbau an kompatible Flugcontroller. ⚠️ Diese Platine verwendet 0402-SMD-Komponenten und erfordert dafür eine Heißluft-Station und wahrscheinlich ein Mikroskop. 🔬

### Benutzerdefinierter ESP-900-MHz-RX {#custom-esp-900-mhz-rx}

<figure markdown>
![900 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_Mini_v0.1/img/front.jpg){ width=25% }
![20x20 900 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_20x20_0805_SMD/img/populated_side_1.jpg){ width=25% }
![esp01F 900 RX](https://images-na.ssl-images-amazon.com/images/I/51BwxcbSjoL._AC_SL1440_.jpg?raw=true){ width=25% }
</figure>

* Verwendet den `ESP-01F` für WiFi und einen `RFM95` für unser Geschäft 🕴️
* Erfordert das Bestellen von PCBs aus Gerber-Dateien, einen Regler-Chip, ein paar Passives, einen `ESP-01F` und einen `RFM95` (915/868MHz)
* Mehrere RX-PCB-Designs [sind verfügbar](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) ✅
    * [`20x20 RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0603_SMD)
        * diskrete SMD-Antenne für Wifi und RF direkt auf die PCB gelötet
        * Target DIY_900_RX_ESP8285_SX127x_via_UART
    * [`20x20 RX 0805`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0805_SMD) - einfacher zu bauen wegen größerer SMD-Teile. PCB-Antenne für Wifi und `u.fl`-Stecker für RF
    * [`Mini RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_Mini_v1.1) - das kleinste Formfaktor, leichtestens Gewicht und niedrigste Kosten pro PCB
* Wenn du Hilfe beim Löten brauchst, sieh dir bitte [dieses Video](https://www.youtube.com/watch?v=fqHleZjTaH8) an

### Flashen des benutzerdefinierten RX {#flashing-custom-rx}

#### Bevor du startest {#before-you-start}

* Die Schritte für das Bauen sind in jedem einzelnen [`README.md`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) für den RX deiner Wahl
* Wenn du anstelle eines `ESP-01F` einen `ESP-12F` verwendest, wird empfohlen, [dieses Tutorial](https://github.com/ExpressLRS/ExpressLRS/wiki/ESP-Backpack-Addon#board-esp12f) zu befolgen, aber das passende RX-Target zu verwenden 🧑‍🏫

#### Lass es flashen {#get-it-flashed}

* Verbinde den seriellen Adapter mit `GND`, `TX`, `RX` und dem passenden `3V3` oder `5V`.
* Verbinde zusätzlich `IO0` mit `GND`, um den Bootloader zu aktivieren und das Flashen zu ermöglichen
* Eine ganze Menge serieller Adapter haben `TX` und `RX` vertauscht, falsch beschriftet oder beides 😸. Bitte überprüfe doppelt!
* Wähle schließlich das passende RX-Target, stelle sicher, dass deine User Defines korrekt sind, und drücke `Upload` in PlatformIO
