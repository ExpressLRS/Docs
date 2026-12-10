---
template: main.html
description: Eine kurze Anleitung, wie man einen Widerstand für den R9M-ACCST-Inverter-Mod hinzufügt.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

## Überblick {#overview}

- Um von der höheren Bitrate von 400 Kilobit pro Sekunde mit `OpenTX`/`EdgeTX` zu profitieren, musst du einen **Pull-up-Widerstand am Inverter** des seriellen Ports auf dem R9M 2018 hinzufügen 🗻🆙
- Dringend empfohlen für alle, die höhere als standardmäßige Paketraten mit `ExpressLRS` suchen 🔮

## Identifikation {#identification}

⚠️ Dies ist nur für die 2018-Version des Moduls erforderlich, die ein `ACCST`-Logo auf dem Gehäuse hat 🔍

## Modifikation {#modification}

Einfach - verbinde einen **300Ω bis 1000Ω-Widerstand** zwischen dem `3.3V`- und dem Inverter-Pin, wie auf dem Bild gezeigt 👧

<figure markdown>
![Widerstands-Mod](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/FrSky%20R9M%20(2018%20model)%20resistor%20mod.png)
</figure>

## Sender-Hinweise {#transmitter-notes}

Einige Radios/Sender erfordern je nach Baudrate, die du verwenden willst oder verwenden kannst, den Inverter-/[Crossfire-Mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/). 

| Radio | Baudrate | Inverter-/Crossfire-Mod | R9M-ACCST-MOD | Sonstige Hinweise |
|---|---|---|---|---|
| X9D | 400000 | Nicht erforderlich | Erforderlich | Siehe [Troubleshooting](./x9d-troubleshooting.md) |
| X10S Express | 400000 | Nicht erforderlich | Erforderlich | - |
| X10S | 400000 | Erforderlich. [Modding-Anleitung.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_for_FrSKY_Horus_X10S) | Erforderlich | - |
| X12 | 400000 | Erforderlich. [Modding-Anleitung.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_fuer_FrSKY_Horus_X12) | Erforderlich | - |
| QX7 | 400000 | Erforderlich. [Modding-Anleitung.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_for_FrSKY_Taranis_QX7) | Erforderlich | Siehe [Troubleshooting](./x9d-troubleshooting.md) |
| QX7 | 115200 | Nicht erforderlich | Nicht erforderlich | Max. unterstützte Paketrate ist 200Hz |
| Andere | 400000+ | Nicht erforderlich | Erforderlich | TX16S, TX12, T16/T18 usw. |

`ACCESS`-Radios brauchen den Inverter-/Crossfire-Mod nicht.
