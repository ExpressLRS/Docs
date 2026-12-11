---
template: main.html
description: Utiliser OpenOCD sur Linux pour déverrouiller les récepteurs basés STLink pour le flashage.
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Aperçu {#overview}

Si vous utilisez Linux alors vous ne pouvez pas utiliser l'utilitaire ST-LINK de st.com. Mais heureusement, vous pouvez atteindre le même effet avec openocd sur la ligne de commande Linux. Ce tutoriel suppose que vous avez un STLink v2.

1. Installez openocd depuis le dépôt de votre distro. Pour Debian/Ubuntu utilisez : `sudo apt-get install openocd`
2. Émettez la commande complète :

    a. Pour R9mm/Mini `openocd -f interface/stlink-v2.cfg -f target/stm32f1x.cfg -c 'init; reset halt; stm32f1x unlock 0; reset run; shutdown'`

    b. Pour Ghost Atto/Zepto `openocd -f interface/stlink-v2.cfg -f target/stm32f3x.cfg -c 'init; reset halt; stm32f3x unlock 0; flash protect 0 0 last off; reset halt; exit'`

3. Redémarrez votre appareil pour que la désactivation de la protection de lecture prenne effet.
4. Maintenant vous pouvez procéder au flashage de votre récepteur. Ceci peut fonctionner sur d'autres appareils ou peut-être pas.
