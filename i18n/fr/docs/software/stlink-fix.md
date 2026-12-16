---
template: main.html
description: Correction de l'outil STLink obsolète dans PlatformIO pour supporter les récepteurs basés STM32L.
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Aperçu {#overview}

PlatformIO a une version plus ancienne de STLink. Il ne parvient pas à communiquer avec les MCUs STM32L de certains RX.  

### Récepteurs affectés {#affected-receivers}

- (DIY) PP

Remplacer le contenu du dossier STLink de PIO par la version actuelle du STLink permettra d'utiliser le configurateur avec ces RX.

**Allez à votre dossier STLink**

- **Copiez le contenu de "ST-Link Utility"**  
`C:\Program Files (x86)\STMicroelectronics\STM32 ST-LINK Utility\ST-LINK Utility`

![Détails du dossier](../assets/images/stlink.jpg)

- **Collez les fichiers du dossier "st-link utility" dans le dossier "stlink" de votre emplacement utilisateur PIO**  
`C:\Users\username\ .platformio\packages\tool-stm32duino`

![Dossier de destination](../assets/images/pio.jpg)

