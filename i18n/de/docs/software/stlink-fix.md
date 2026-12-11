---
template: main.html
description: Behebung des veralteten STLink-Tools in PlatformIO zur Unterstützung STM32L-basierter Empfänger.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Überblick {#overview}

PlatformIO hat eine ältere Version von STLink. Sie kann nicht mit den STM32L-MCUs auf manchen RXs kommunizieren.  

### Betroffene Empfänger {#affected-receivers}

- (DIY) PP

Das Ersetzen der Inhalte des STLink-Ordners von PIO durch das aktuelle STLink erlaubt die Verwendung des Configurators mit diesen RXs.

**Gehe zu deinem STLink-Ordner**

- **Kopiere die Inhalte von "ST-Link Utility"**  
`C:\Program Files (x86)\STMicroelectronics\STM32 ST-LINK Utility\ST-LINK Utility`

![Ordnerdetails](../assets/images/stlink.jpg)

- **Füge die Dateien aus dem "st-link utility"-Ordner in den "stlink"-Ordner an deinem PIO-Benutzerort ein**  
`C:\Users\username\ .platformio\packages\tool-stm32duino`

![Zielordner](../assets/images/pio.jpg)

