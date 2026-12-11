---
template: main.html
description: Glosario de términos, abreviaciones y conceptos técnicos de ExpressLRS.
---

![Banner de info](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

## Palabras técnicas con explicaciones {#technical-words-with-explanations}

Abajo puedes encontrar una lista de términos sobre los que puede que no estés seguro, así como algunas abreviaciones comunes:

- `BL`: Bootloader, carga el FW
- `CRSF`: TBS Crossfire, más específicamente en nuestro caso refiriéndose más a menudo al protocolo de comunicación entre TX y módulo TX, y RX y FC respectivamente
- `ESC`: Electronic Speed Controller
- `FC`: Flight Controller
- `FW`: Firmware
- `LQ`: Link Quality, porcentaje de paquetes esperados recibidos. Nuestro método preferido de medir la calidad del enlace de control
- `Lua`: Significa "Luna" en portugués. Como tal, Lua es la manera correcta de escribirlo y no todo en mayúsculas. El script Lua de ExpressLRS puede instalarse en una radio OpenTX, para alterar fácilmente parámetros del TX como Packet rate, Telemetry ratio y Output power. Pero también muestra si la radio (OpenTX) está comunicándose correctamente con el módulo. (p. ej. 0:50, 0:150, 0:200 y así sucesivamente.)
- `MCU`: Micro Controller Unit, generalmente denota un controlador de sistema embebido, en oposición a grandes CPUs (mainframes)
- `OSD`: On Screen Display, consulta [esta página para instrucciones de configuración en BF](../quick-start/pre-1stflight.md#rssi-and-link-quality)
- `OTA`: Actualiza tu dispositivo `Over The Air` (WiFi)
- `OTX`: OpenTX
- `RSSI`: Received Signal Strength Indicator, versión "arbitraria" escalada de `RSSI dBm` o LQ. [Salud de la señal: LQI y RSSI explicados](../info/signal-health.md)
- `RSSI dBm`: Medida de nivel de potencia medida en dBm. Básicamente, qué tan fuerte es la señal que se está recibiendo
- `S.Port`: SmartPort, a veces referido como `sport`. Protocolo de "telemetría" de FrSky. El `S.Port` también se usa para actualizar receptores FrSky.
- `DVDA`: Deja Vu Diversity Aid, también referido como D-mode. Este modo envía el mismo paquete múltiples veces consecutivas (2 veces para D-250 y 4 para D-500). Incrementa el LQ al costo de alcance y latencia. 
- `FLRC`: Fast Long Range Communication, también conocido como F-mode. Es un término que combina unas cuantas técnicas de procesamiento de señal (demodulación, corrección de errores de reenvío e intercalado) para habilitar tasas de datos altas. Esto resulta en menor latencia y alcance comparable (o menor).

Continuará.
