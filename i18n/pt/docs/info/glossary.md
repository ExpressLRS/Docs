---
template: main.html
description: Glossário de termos, abreviações, e conceitos técnicos do ExpressLRS.
---

![Banner de info](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

## Palavras Técnicas com Explicações {#technical-words-with-explanations}

Abaixo você pode encontrar uma lista de termos dos quais você pode não ter certeza, bem como algumas abreviações comuns:

- `BL`: Bootloader, carrega o FW
- `CRSF`: TBS Crossfire, mais especificamente em nosso caso geralmente se referindo ao protocolo de comunicação entre TX e módulo TX e RX e FC, respectivamente
- `ESC`: Electronic Speed Controller
- `FC`: Controladora de Voo
- `FW`: Firmware
- `LQ`: Link Quality, porcentagem de pacotes esperados recebidos. Nosso método preferido de medir a qualidade do link de controle
- `Lua`: Em português, "lua" quer dizer "moon". Por isso, "Lua" é a forma correta de escrever — e não tudo em maiúsculas. O script Lua do ExpressLRS pode ser instalado em um rádio OpenTX, para facilmente alterar parâmetros do TX como Packet rate, Proporção de Telemetria e Potência de Output. Mas também mostra se o rádio (OpenTX) está se comunicando corretamente com o módulo. (ex.: 0:50, 0:150, 0:200 e assim por diante.)
- `MCU`: Micro Controller Unit, geralmente denota um controlador de sistema embarcado, em oposição a grandes CPUs (mainframes)
- `OSD`: On Screen Display, referencie [esta página para instruções de configuração no BF](../quick-start/pre-1stflight.md#rssi-and-link-quality)
- `OTA`: Atualize o seu dispositivo `Over The Air` (WiFi)
- `OTX`: OpenTX
- `RSSI`: Received Signal Strength Indicator, versão "arbitrariamente" escalada de `RSSI dBm` ou LQ. [Signal Health: LQI e RSSI Explicados](../info/signal-health.md)
- `RSSI dBm`: Medida de nível de potência medida em dBm. Basicamente, quão forte o sinal sendo recebido está
- `S.Port`: SmartPort, às vezes referido como `sport`. Protocolo de "telemetria" da FrSky. O `S.Port` também é usado para atualizar receptores FrSky.
- `DVDA`: Deja Vu Diversity Aid, também referido como modo D. Este modo envia o mesmo pacote múltiplas vezes consecutivas (2 vezes para D-250 e 4 para D-500). Ele aumenta o LQ ao custo de alcance e latência.  
- `FLRC`: Fast Long Range Communication, também conhecido como modo F. É um termo que combina algumas técnicas de processamento de sinal (demodulação, correção de erro de encaminhamento e interleaving) para habilitar taxas de dados altas. Isto resulta em menor latência e alcance comparável (ou menor).

A continuar.
