---
template: main.html
description: Construindo receptores ExpressLRS personalizados baseados em ESP para 2.4GHz e 900MHz.
---
![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Hardware Personalizado {#custom-hardware}

Possivelmente um dos maiores benefícios de usar o `ExpressLRS` é hardware personalizado!

- 📶 [RX ESP 2.4 GHz Personalizado](#custom-esp-24-ghz-rx)
- 📡 [RX ESP 900 MHz Personalizado](#custom-esp-900-mhz-rx)
- ⚡ [Flasheando RX Baseado em ESP](#flashing-custom-rx)

### RX ESP 2.4 GHz Personalizado {#custom-esp-24-ghz-rx}

<figure markdown>
![RX 20x20](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_20x20/v2.0/img/top.PNG){ width=40% }
<figcaption markdown>[RX 20x20](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_20x20)</figcaption>
</figure>

- Footprint 20x20 e usa componentes SMD de tamanho 0805. Os componentes SMD foram posicionados no PCB de uma maneira amigável ao ferro de solda. 🚸

<figure markdown>
![RX Nano](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_Nano/img/front.jpg){ width=40% }
<figcaption markdown>[ELRS Nano](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_Nano)</figcaption>
</figure>

- O RX `ELRS Nano` é 18mm x 11mm e usa o mesmo pinout que o RX `Crossfire Nano`. Isto permite montagem direta em controladoras de voo compatíveis. ⚠️ Este PCB usa componentes SMD 0402 e vai requerer uma estação de retrabalho de ar quente e provavelmente um microscópio. 🔬

### RX ESP 900 MHz Personalizado {#custom-esp-900-mhz-rx}

<figure markdown>
![900 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_Mini_v0.1/img/front.jpg){ width=25% }
![20x20 900 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_20x20_0805_SMD/img/populated_side_1.jpg){ width=25% }
![esp01F 900 RX](https://images-na.ssl-images-amazon.com/images/I/51BwxcbSjoL._AC_SL1440_.jpg?raw=true){ width=25% }
</figure>

* Usa o `ESP-01F` para WiFi e um `RFM95` para o nosso negócio 🕴️
* Requer encomendar PCBs a partir de arquivos Gerber, um chip regulador, alguns passivos, um `ESP-01F` e um `RFM95` (915/868MHz)
* Múltiplos designs de PCB de RX [estão disponíveis](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) ✅
    * [`20x20 RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0603_SMD)
        * antena SMD discreta para Wifi e RF soldadas diretamente ao PCB
        * Target DIY_900_RX_ESP8285_SX127x_via_UART
    * [`20x20 RX 0805`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0805_SMD) - mais fácil de construir devido a peças SMD maiores. Antena de PCB para Wifi e conector `u.fl` para RF
    * [`Mini RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_Mini_v1.1) - o menor form factor, peso mais leve e custo mais baixo por PCB
* Se você precisa de ajuda para soldar, por favor dê uma olhada [neste vídeo](https://www.youtube.com/watch?v=fqHleZjTaH8)

### Flasheando o RX Personalizado {#flashing-custom-rx}

#### Antes de Começar {#before-you-start}

* Os passos para construir estão em cada individual [`README.md`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) para o RX da sua escolha
* Se você estiver usando um `ESP-12F` em vez do `ESP-01F` é recomendado seguir [este tutorial](https://github.com/ExpressLRS/ExpressLRS/wiki/ESP-Backpack-Addon#board-esp12f) mas use o target de RX apropriado 🧑‍🏫

#### Pegue-o Flasheado {#get-it-flashed}

* Conecte o adaptador serial ao `GND`, `TX`, `RX`, e ao `3V3` ou `5V` apropriado.
* Adicionalmente, conecte `IO0` ao `GND` para ativar o bootloader e habilitar o flasheando
* Bastante adaptadores seriais têm `TX` e `RX` trocados, mal rotulados, ou ambos 😸. Por favor, verifique duas vezes!
* Finalmente, selecione o target de RX apropriado, garanta que os seus user defines estão corretos, e pressione `Upload` no PlatformIO
