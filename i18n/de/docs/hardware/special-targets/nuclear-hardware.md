---
template: main.html
description: Der Nuclear RX — ein ultrakompakter 2,4GHz-DIY-Empfänger mit 20x20-Montage.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

## Nuclear RX {#nuclear-rx}
### Überblick {#overview}

Der Nuclear RX ist so klein wie möglich konstruiert, verwendet dasselbe Software-Target wie der DIY Nano RX und wird von JLCPCB montiert. Er verwendet das 2400MHz-Band und die ExpressLRS-Firmware.

### Features {#features}
 
- 20x20-Stack-Montage mit abbrechbaren Laschen für kompakte Anwendungen  
- [SMD-Antenne](../smd-antenna.md)
- [WiFi-Aktualisierung](../../software/updating/wifi-updating.md)
- Bis zu 500Hz Paketrate  

<figure markdown>
![nuke rx](../../assets/images/IMG_0665.jpg){ width=50% class="center-img" }
</figure>

Wenn du deinen Nuclear RX bekommst, wird er wahrscheinlich die neueste Release-Firmware haben. Du musst ihn wahrscheinlich aktualisieren, damit er mit deinem TX funktioniert. Um zu aktualisieren, folge den Schritten auf der Seite [WiFi-Aktualisierung](../../software/updating/wifi-updating.md). Alternativ kannst du [Betaflight-Passthrough](../../software/updating/betaflight-passthrough.md) verwenden, sollte funktionieren, aber der Boot-Jumper muss gebrückt werden, während Strom an den RX gelegt wird.

Verwende beim Bauen eines der `DIY_2400_RX_ESP8285_SX1280_via_X`-Targets. Um `via_wifi` zu verwenden, versetze deinen RX in den Bind-Modus, verbinde deinen Computer mit dem RX-WiFi und drücke upload.

| LED | Status |
| --- | ------ |
| Langsames Blinken | Warten auf Verbindung  |
| Schnell Doppelblink | Bind-Modus  |
| Superschnelles Blinken | WiFi-Update-Modus  |
| Dauerhaft an | Verbunden  |

Wenn der RX aus irgendeinem Grund im Boot-Modus sein muss, brücke die Jumper, wie hier gezeigt:

<figure markdown>
![Boot-Pads](../../assets/images/Capture.png){ width="50%" class="center-img" }
</figure>

## Nuclear TX {#nuclear-tx}
### Überblick {#overview_1}

Der Nuclear TX ist so groß wie ein FrSky-Slim-Modul konstruiert und verwendet dasselbe Software-Target wie der DIY Slim TX. Er verwendet das 2400MHz-Band und die ExpressLRS-Firmware. Es gibt auch ein Gehäuse, das in eine vollständige JR-Modulbuchte passt, mit derselben PCB.

### Vor dem Flug {#before-flight}

Wenn du einen Nuclear TX bestellt hast, der nicht vollständig montiert war, sollten dir diese Schritte helfen, ihn fertigzustellen.

#### Ein Gehäuse drucken {#print-a-case}

Die neueste Version der Nuclear-TX-STL-Dateien kann [hier](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim/stl) gefunden werden. Drucke die Teile in der Ausrichtung auf dem Bild und verwende Support. Tree-Support in Cura funktioniert großartig. Bedenke, dass PLA schmelzen kann, wenn es in einem heißen Auto oder in direktem Sonnenlicht belassen wird.  

<figure markdown>
![NuclearTX-Gehäuse](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/printlayout.png){ width=50% }
</figure>

#### Zusammenbauen {#assemble}

Bastle es einfach zusammen, wie unten zu sehen. Löte die Drähte in der Reihenfolge auf dem Bild an den Pin-Header, dann schiebe ihn von außen hinein. Der Header sollte sich mit etwas Kraft eindrücken lassen. Füge etwas Kleber an der Innenseite hinzu, damit er nicht herausrutscht, wenn du ihn aus deinem Handset nimmst. Stecke das SMA-Pigtail in das Loch oben und schraube es fest. Verwende einen Schraubenschlüssel, um sicherzustellen, dass es sich nicht löst, wenn du deine Antenne aufschraubst. Stecke das U.FL in das Modul und führe es unten hindurch und schlaufe es an der Seite herum hoch.  

<figure markdown>
![NuclearTX-Zusammenbau](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/exploded.jpg){ width=50% }
</figure>

#### Firmware hochladen {#upload-firmware}

Wenn du deinen Nuclear RX bekommst, wird er wahrscheinlich die neueste Release-Firmware haben. Du musst ihn wahrscheinlich aktualisieren, damit er mit dem RX funktioniert, den du hast. Um zu aktualisieren, folge den Schritten auf der Seite [WiFi-Aktualisierung](../../software/updating/wifi-updating.md). Wenn dein Sendermodul jemals durch ein schlechtes Hochladen gebrickt wird, verbinde es mit einem seriellen Adapter, wie hier gezeigt. **STELLE SICHER, DASS DER ADAPTER AUF 3,3V EINGESTELLT IST; 5V WIRD DAS MODUL TÖTEN!** Verwende eine Pinzette oder Lot, um den Boot-Jumper zu brücken, während du das Modul einschaltest, um es in den Boot-Modus zu versetzen. Verwende das Target `DIY_2400_TX_ESP32_SX1280_E28_via_UART`.  

<figure markdown>
![NuclearTX-Firmware-Upload](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/ftdi.png){ width=50% }
</figure>

!!! note Hinweis
    Die Version der Platinen mit dem 6-Pad-Layout zum Programmieren hat TX und RX rückwärts benannt. Die tatsächliche Reihenfolge der Pins ist TX, RX, 3V3, GND, GND.
