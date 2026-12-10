---
template: main.html
description: O ExpressLRS pode ser usado com ArduPilot! Este guia o cobre com os parâmetros corretos do ArduPilot.
---

![Banner de configuração](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Configuração Serial do ArduPilot {#ardupilot-serial-setup}

O Firmware ArduPilot deve ser 4.1 ou superior para executar o protocolo CRSF.
Assim como com qualquer receptor serial, você precisa anexar os pads TX/RX a uma UART na sua controladora de voo e então habilitar Serial RX na UART correspondente no ArduPilot.
No mission planner, você vai precisar ir até a ```config tab -> parameter tree```
```
SERIALx_PROTOCOL = 23 (RCIN)
RSSI_TYPE = 3 (ReceiverProtocol)
```
Nossa packet rate é diferente da packet rate CRSF do ArduPilot, e o ArduPilot vai continuar relatando a incompatibilidade, mas recentemente eles têm uma opção para suprimir o relatório. Atualmente o ArduPilot fornece uma maneira de suprimir esta notificação com o parâmetro abaixo. (isto não causará nenhum efeito no link RC ou no Link de telemetria.)
```
RC_OPTIONS turn on Bit 9th which is  "Suppress CRSF mode/rate message for ELRS systems".
```
Outro bit que você deve habilitar no RC_Options é o uso da taxa de baud de 420K. Receptores ExpressLRS usam Baudrate de 420K para falar com controladoras de voo.

<figure markdown>
![Máscara de Bits RC_Options](../assets/images/ArduRCOPTIONS.png)
</figure>

Depois que você definir o parâmetro acima, faça um power-cycle na controladora de voo desconectando e reconectando sua bateria e USB. O ArduPilot deve executar automaticamente com ELRS, mas se falhar, defina o 9º bit do parâmetro ``RC_PROTOCOL`` como 1 (opção CRSF)
 e defina o outro parâmetro como abaixo:
```
SERIALx_PROTOCOL = 23 (RCIN)
SERIALx_BAUD = 115
RSSI_TYPE = 3 (ReceiverProtocol)
```

## Modos de Voo do ArduPilot {#ardupilot-flight-modes}
O canal de modos de voo padrão do ArduPilot é o canal 8, mas o canal de 8 posições do ELRS está no canal 12 (no modo de switch híbrido). Você vai precisar configurar o seu handset para usar o canal 12 como modos de voo e definir o parâmetro do ArduPilot:
```
FLTMODE_CH=12
```
se você estiver usando o modo Wide Switch (disponível apenas no ELRS V2 e acima), você pode usar qualquer canal para a sua seleção de 8 modos de voo (além do canal 15 que é LQ e do canal 16 que é RSSI).
## RSSI e Qualidade de Link do ArduPilot {#ardupilot-rssi-and-link-quality}
Para obter RSSI e LQ mostrados no OSD (em %), defina:
```
RSSI_TYPE = 3 (ReceiverProtocol)
```

e vá até a sua aba OSD, e coloque o seu elemento RSSI e LQ onde você quer que eles estejam.

Se você sentir algum atraso ou lag no controle, verifique a conexão do RX com a controladora de voo.
Em algumas controladoras de voo você tem que usar um pino de entrada com suporte completo a DMA.

Voo Feliz! :airplane:
