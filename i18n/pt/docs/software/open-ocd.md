---
template: main.html
description: Usando o OpenOCD no Linux para desbloquear receptores baseados em STLink para flashing.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Visão Geral {#overview}

Se você está usando Linux, então você não pode usar a utilidade ST-LINK do st.com. Mas felizmente, você pode alcançar o mesmo efeito com o openocd na linha de comando do Linux. Este tutorial presume que você tem um STLink v2.

1. Instale o openocd do repositório da sua distro. Para Debian/Ubuntu use: `sudo apt-get install openocd`
2. Emita o comando completo:

    a. Para R9mm/Mini `openocd -f interface/stlink-v2.cfg -f target/stm32f1x.cfg -c 'init; reset halt; stm32f1x unlock 0; reset run; shutdown'`

    b. Para Ghost Atto/Zepto `openocd -f interface/stlink-v2.cfg -f target/stm32f3x.cfg -c 'init; reset halt; stm32f3x unlock 0; flash protect 0 0 last off; reset halt; exit'`

3. Reinicie o seu dispositivo para que a proteção de leitura desativada possa ter efeito.
4. Agora você pode prosseguir com o flashing do seu receptor. Isto pode funcionar em outros dispositivos ou pode não funcionar.
