---
template: main.html
description: Referencia de debug técnico para códigos de estado de LUA y defines de logging de debug.
---

![Banner de info](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

Esta página explica el lado más técnico para depurar las cosas tú mismo.

## Estado de LUA {#lua-status}
En estado normal, la esquina superior derecha del LUA mostrará `-` o `C` para el estado de conexión del RX. En Aviso o Aviso Crítico, la esquina superior derecha del LUA mostrará un número para debug. Ya que el título del LUA solo mostrará el aviso más crítico actual solamente.

Convirtiendo el número en la esquina superior derecha a bits, puedes decodificar los avisos en curso.

| Bit | Estado | Solución |
| ---- | -------------------------------- | ----------------------------------------------------------------- |
0 | Estado de conexión del RX | conecta un RX con TLM ratio distinto de ``Off`` |
1 | Reserved Status ||
2 | Aviso de Model Mismatch | establece ModelMatch en Off o Selecciona/Establece el Model ID correcto |
3 | Estado Armed | El LUA debería estar cerrado para maximizar el Stick Command enviado |
4 | Reserved Warning | |
5 | "Not While Connected" | No cambies este parámetro cuando estés conectado a un RX |
6 | Aviso crítico reservado | |
7 | Aviso crítico reservado | |

## Logging DEBUG {#debug-logging}
| Defines | Descripción |
| -------------------------------- | ----------------------------------------------------------------- |
| `-DDEBUG_LOG` | Activa los mensajes de debug, si está deshabilitado entonces todas las opciones de debug (empezando con DEBUG_) están deshabilitadas |
| `-DDEBUG_LOG_VERBOSE` | Usa DEBUG_LOG_VERBOSE en su lugar (o ambos) para ver logging de debug verboso (cosas spammy) |
| `-DDEBUG_RX_SCOREBOARD` | Imprime una letra por cada paquete recibido o perdido (debug de RX) |
| `-DDEBUG_CRSF_NO_OUTPUT` | No envíes mensajes RC sobre UART |
| `-DDEBUG_BF_LINK_STATS` | Estas opciones de debug envían información extra a Betaflight en el paquete LinkStatistics |
