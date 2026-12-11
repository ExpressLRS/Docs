---
template: main.html
description: Solución a la herramienta STLink desactualizada en PlatformIO para admitir receptores basados en STM32L.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Resumen {#overview}

PlatformIO tiene una versión más antigua de STLink. No logra comunicarse con los MCUs STM32L de algunos RX.  

### Receptores afectados {#affected-receivers}

- (DIY) PP

Reemplazar el contenido de la carpeta STLink de PlatformIO por la versión actual de STLink permitirá usar el Configurator con estos RX.

**Ve a tu carpeta STLink**

- **Copia el contenido de "ST-Link Utility"**  
`C:\Program Files (x86)\STMicroelectronics\STM32 ST-LINK Utility\ST-LINK Utility`

![Detalles de la carpeta](../assets/images/stlink.jpg)

- **Pega los archivos de la carpeta "st-link utility" en la carpeta "stlink" de la ubicación de PIO de tu usuario**  
`C:\Users\username\ .platformio\packages\tool-stm32duino`

![Carpeta de destino](../assets/images/pio.jpg)

