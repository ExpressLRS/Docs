---
template: main.html
description: Correction de l'outil STLink obsolète dans PlatformIO pour supporter les récepteurs basés STM32L.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Aperçu {#overview}

PlatformIO a une version plus ancienne de STLink. Il est incapable de communiquer avec les MCUs STM32L sur certains RXs.  

### Récepteurs affectés {#affected-receivers}

- (DIY) PP

Échanger le contenu du dossier STLink de PIO avec le STLink actuel permettra d'utiliser le configurateur avec ces RXs.

**Allez à votre dossier STLink**

- **Copiez le contenu de "ST-Link Utility"**  
`C:\Program Files (x86)\STMicroelectronics\STM32 ST-LINK Utility\ST-LINK Utility`

![Folder details](../assets/images/stlink.jpg)

- **Collez les fichiers du dossier "st-link utility" dans le dossier "stlink" de votre emplacement utilisateur PIO**  
`C:\Users\username\ .platformio\packages\tool-stm32duino`

![Destination Folder](../assets/images/pio.jpg)

