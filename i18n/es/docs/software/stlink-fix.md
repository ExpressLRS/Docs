---
template: main.html
description: Solución a la herramienta STLink desactualizada en PlatformIO para admitir receptores basados en STM32L.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Resumen {#overview}

PlatformIO tiene una versión más antigua de STLink. No es capaz de comunicarse con los MCU STM32L en algunos RX.  

### Receptores afectados {#affected-receivers}

- (DIY) PP

Sustituir el contenido de la carpeta STLink de PIO con el STLink actual permitirá usar el configurador con estos RX.

**Ve a tu carpeta STLink**

- **Copia el contenido de "ST-Link Utility"**  
`C:\Program Files (x86)\STMicroelectronics\STM32 ST-LINK Utility\ST-LINK Utility`

![Detalles de la carpeta](../assets/images/stlink.jpg)

- **Pega los archivos de la carpeta "st-link utility" en la carpeta "stlink" de la ubicación de PIO de tu usuario**  
`C:\Users\username\ .platformio\packages\tool-stm32duino`

![Carpeta de destino](../assets/images/pio.jpg)

