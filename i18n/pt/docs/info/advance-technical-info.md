---
template: main.html
description: Referência de debug técnico para códigos de status Lua e defines de log de debug.
---

![Banner de info](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

Esta página cobre os aspectos mais técnicos para você depurar por conta própria.

## Status Lua {#lua-status}
No estado normal, o canto superior direito do Lua vai exibir `-` ou `C` para o status de conexão do RX. Em Aviso ou Aviso Crítico, o canto superior direito do Lua vai exibir um número para depurar. Como o título do Lua vai mostrar somente o aviso mais crítico atual apenas.

Convertendo o número no canto superior direito em bits, você pode decodificar os avisos em andamento.

| Bit | Status | Solução |
| ---- | -------------------------------- | ----------------------------------------------------------------- |
0 | Status de conexão do RX | conecte um RX com proporção de TLM diferente de ``Off`` |
1 | Status Reservado ||
2 | Aviso de Model Mismatch | defina ModelMatch como Off ou Selecione/Defina o Model ID correto |
3 | Status Armado | O Lua deve ser fechado para maximizar o Stick Command enviado |
4 | Aviso Reservado | |
5 | Não Enquanto Conectado | Não mude este parâmetro quando conectado a um RX |
6 | Aviso Crítico Reservado | |
7 | Aviso Crítico Reservado | |

## Log de DEBUG {#debug-logging}
| Defines | Description |
| -------------------------------- | ----------------------------------------------------------------- |
| `-DDEBUG_LOG` | Turn on debug messages, if disabled then all debugging options (starting with DEBUG_) are disabled |
| `-DDEBUG_LOG_VERBOSE` | Use DEBUG_LOG_VERBOSE instead (or both) to see verbose debug logging (spammy stuff) |
| `-DDEBUG_RX_SCOREBOARD` | Print a letter for each packet received or missed (RX debugging) |
| `-DDEBUG_CRSF_NO_OUTPUT` | Don't send RC messages over UART |
| `-DDEBUG_BF_LINK_STATS` | These debugging options send extra information to Betaflight in the LinkStatistics packet |
