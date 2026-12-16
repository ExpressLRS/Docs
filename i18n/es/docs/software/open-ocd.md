---
template: main.html
description: Usar OpenOCD en Linux para desbloquear receptores basados en STLink para flashear.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Resumen {#overview}

Si estás usando Linux, entonces no puedes usar la utilidad ST-LINK de st.com. Pero afortunadamente, puedes lograr el mismo efecto con openocd en la línea de comandos de Linux. Este tutorial asume que tienes un STLink v2.

1. Instala openocd desde el repositorio de tu distribución. Para Debian/Ubuntu usa: `sudo apt-get install openocd`
2. Ejecuta el comando completo:

    a. Para R9mm/Mini `openocd -f interface/stlink-v2.cfg -f target/stm32f1x.cfg -c 'init; reset halt; stm32f1x unlock 0; reset run; shutdown'`

    b. Para Ghost Atto/Zepto `openocd -f interface/stlink-v2.cfg -f target/stm32f3x.cfg -c 'init; reset halt; stm32f3x unlock 0; flash protect 0 0 last off; reset halt; exit'`

3. Reinicia tu dispositivo para que surta efecto la desactivación de la protección de lectura.
4. Ahora puedes continuar con el flasheo de tu receptor. Esto puede funcionar en otros dispositivos o puede que no.
