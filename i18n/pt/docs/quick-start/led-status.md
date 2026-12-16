---
template: main.html
description: Os LEDs tanto dos receptores quanto dos módulos transmisores ExpressLRS são uma ferramenta de diagnóstico muito útil para determinar o status atual do dispositivo.
---

![Banner de configuração](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Status do LED do receptor/transmissor {#receivertransmitter-led-status}

O ExpressLRS usa o LED para comunicar o status do transmissor/receptor.

As condições e o status do LED são as seguintes:

=== "Receiver Single Color LED"
    |                                                                                         | Indicação do LED                | Status                                                             |
    |-----------------------------------------------------------------------------------------|---------------------------------|-------------------------------------------------------------------|
    | ![CONNECTED](../assets/images/LED_ON.gif)                                               | Aceso fixo                      | Conectado a um transmissor, ou modo bootloader ativado             |
    | ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)                     | Dois piscadas e pausa           | Modo de bind ativado                                               |
    | ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)                  | Piscada lenta 500ms ligado/desligado | Aguardando conexão do transmissor                             |
    | ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif) | Três piscadas e pausa           | Conectado ao transmissor, mas com configuração de model match divergente |
    | ![LEDSEQ_RADIO_FAILED](../assets/images/LEDSEQ_RADIO_FAILED_20_100.gif)                 | Piscada média 100ms ligado/desligado | Chip de rádio não detectado                                  |
    | ![LEDSEQ_WIFI_UPDATE](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)                      | Piscada rápida 25ms ligado/desligado | Modo WiFi ativado                                            |

=== "Receiver RGB LED"
    |                                                                                     | Indicação do LED               | Status                                                             |
    |-------------------------------------------------------------------------------------|--------------------------------|-------------------------------------------------------------------|
    | ![LEDRGB_STARTUP](../assets/images/LEDSEQRGB_STARTUP.gif)                           | Efeito de fade arco-íris       | Iniciando                                                          |
    | ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)                   | Batimento cardíaco verde       | Modo de atualização web ativado                                    |
    | ![LEDRGB_WAITING_FOR_CONNECTION](../assets/images/LEDSEQRGB_WAITING_TO_CONNECT.gif) | Piscada lenta 500ms ligado/desligado | Aguardando conexão do transmissor                             |
    | ![LEDRGB_RADIO_FAILED](../assets/images/LEDSEQRGB_RADIO_FAILED.gif)                 | Vermelho piscando 100ms ligado/desligado | Chip de rádio não detectado                               |
    | ![LEDRGB_BINDING_ENABLED](../assets/images/LEDSEQRGB_BINDING.gif)                   | Laranja, duas piscadas e pausa | Modo de bind ativado                                               |
    | ![LEDRGB_MODEL_MISMATCH](../assets/images/LEDSEQRGB_MODEL_MISMATCH.gif)             | Laranja, três piscadas e pausa | Conectado ao transmissor, mas com configuração de model match divergente |
    | ![LEDRGB_CONNECTED](../assets/images/LED_RGB_ON.png)                                | Cor única acesa                | Conectado a um transmissor; a cor indica a packet rate             |
    | ![BOOTLOADER_OR_OFF](../assets/images/LED_RGB_OFF.png)                              | Sem luz                        | Desligado ou no modo bootloader                                    |

    | Cor do LED   | Packet rate 2.4GHz (Hz) | Packet rate 915/868MHz (Hz) |
    |--------------|-------------------------|-----------------------------|
    | Vermelho     | F1000                   | 200                         |
    | Amarelo      | F500                    |                             |
    | Amarelo-esverdeado | D500               | 100 Full                    |
    | Verde        | D250                    | 100                         |
    | Ciano        | 333 Full                |                             |
    | Azul-claro   | 500                     | 50                          |
    | Azul         | 250                     | 25                          |
    | Azul-roxo    | 150                     |                             |
    | Roxo         | 100 Full                | D50                         |
    | Magenta      | 50                      |                             |
    
=== "Transmitter RGB LED"
    | Indicação do LED              | Status                                                  |
    |-------------------------------|--------------------------------------------------------|
    | Efeito de fade arco-íris      | Iniciando                                               |
    | Batimento cardíaco verde      | Modo de atualização web ativado                         |
    | Batimento cardíaco azul       | Joystick Bluetooth ativado                              |
    | Vermelho piscando 100ms ligado/desligado | Chip de rádio não detectado                   |
    | Um flash laranja por segundo  | Nenhuma conexão com o handset                           |
    | Cor única acesa               | Conectado ao receptor; a cor indica a packet rate       |
    | Cor única em fade             | Sem conexão com o receptor; a cor indica a packet rate  |

    | Cor do LED   | Packet rate 2.4GHz (Hz) | Packet rate 915/868MHz (Hz) |
    |--------------|-------------------------|-----------------------------|
    | Vermelho     | F1000                   | 200                         |
    | Amarelo      | F500                    |                             |
    | Amarelo-esverdeado | D500               | 100 Full                    |
    | Verde        | D250                    | 100                         |
    | Ciano        | 333 Full                |                             |
    | Azul-claro   | 500                     | 50                          |
    | Azul         | 250                     | 25                          |
    | Azul-roxo    | 150                     |                             |
    | Roxo         | 100 Full                | D50                         |
    | Magenta      | 50                      |                             |
