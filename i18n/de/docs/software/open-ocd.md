---
template: main.html
description: Verwendung von OpenOCD unter Linux, um STLink-basierte Empfänger zum Flashen freizuschalten.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Überblick {#overview}

Wenn du Linux verwendest, kannst du das ST-LINK-Utility von st.com nicht verwenden. Aber glücklicherweise kannst du dieselbe Wirkung mit openocd in der Linux-Befehlszeile erzielen. Dieses Tutorial geht davon aus, dass du einen STLink v2 hast.

1. Installiere openocd aus dem Repository deiner Distribution. Für Debian/Ubuntu verwende: `sudo apt-get install openocd`
2. Gib den vollständigen Befehl ein:

    a. Für R9mm/Mini `openocd -f interface/stlink-v2.cfg -f target/stm32f1x.cfg -c 'init; reset halt; stm32f1x unlock 0; reset run; shutdown'`

    b. Für Ghost Atto/Zepto `openocd -f interface/stlink-v2.cfg -f target/stm32f3x.cfg -c 'init; reset halt; stm32f3x unlock 0; flash protect 0 0 last off; reset halt; exit'`

3. Starte dein Gerät neu, damit die deaktivierte Readout-Protection wirksam werden kann.
4. Jetzt kannst du mit dem Flashen deines Empfängers fortfahren. Dies funktioniert möglicherweise auf anderen Geräten oder auch nicht.
