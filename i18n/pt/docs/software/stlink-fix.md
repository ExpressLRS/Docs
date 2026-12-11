---
template: main.html
description: Corrigindo a ferramenta STLink desatualizada no PlatformIO para suportar receptores baseados em STM32L.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Visão Geral {#overview}

O PlatformIO tem uma versão mais antiga do STLink. Ele é incapaz de se comunicar com os MCUs STM32L em alguns RXs.    

### Receptores Afetados {#affected-receivers}

- (DIY) PP

Trocar o conteúdo da pasta STLink do PIO pelo STLink atual permitirá usar o configurador com estes RXs.

**Vá até a sua pasta STLink**

- **Copie o conteúdo de "ST-Link Utility"**    
`C:\Program Files (x86)\STMicroelectronics\STM32 ST-LINK Utility\ST-LINK Utility`

![Detalhes da Pasta](../assets/images/stlink.jpg)

- **Cole os arquivos da pasta "st-link utility" na pasta "stlink" na sua localização de usuário do PIO**    
`C:\Users\username\ .platformio\packages\tool-stm32duino`

![Pasta de Destino](../assets/images/pio.jpg)

