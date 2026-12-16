---
template: main.html
description: O Nuclear RX — um receptor DIY 2.4GHz ultra-compacto com montagem 20x20.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

## Nuclear RX {#nuclear-rx}
### Visão Geral {#overview}

O Nuclear RX é projetado para ser o menor possível, usando o mesmo target de software que o DIY Nano RX, e montado pela JLCPCB. Ele usa a banda de 2400MHz e o firmware ExpressLRS.

### Recursos {#features}
 
- Montagem de stack 20x20 com abas destacáveis (podem ser separadas conforme necessário) para aplicações compactas    
- [Antena SMD](../smd-antenna.md)
- [Atualização WiFi](../../software/updating/wifi-updating.md)
- Até packet rate de 500Hz    

<figure markdown>
![nuke rx](../../assets/images/IMG_0665.jpg){ width=50% class="center-img" }
</figure>

Quando você recebe o seu Nuclear RX, ele provavelmente estará no firmware de lançamento mais recente. Você provavelmente vai ter que atualizá-lo para funcionar com o seu TX. Para atualizar, siga os passos na página de [Atualização WiFi](../../software/updating/wifi-updating.md). Como alternativa, você pode usar [betaflight passthrough](../../software/updating/betaflight-passthrough.md) que deve funcionar, mas o jumper de boot deve ser pontado enquanto aplica energia ao RX.

Ao construir, use um dos targets `DIY_2400_RX_ESP8285_SX1280_via_X`. Para usar `via_wifi`, coloque o seu RX no modo de binding, conecte o seu computador ao WiFi do RX, e clique em upload.

| LED | Status |
| --- | ------ |
| Piscando Lentamente | Aguardando Conexão  |
| Piscada Dupla Rápida | Modo de Binding  |
| Piscagem Super Rápida | Modo de Atualização WiFi  |
| Firme | Conectado  |

Se por algum motivo o RX precisar estar no modo de boot, pontes os jumpers como mostrado aqui:

<figure markdown>
![pads de boot](../../assets/images/Capture.png){ width="50%" class="center-img" }
</figure>

## Nuclear TX {#nuclear-tx}
### Visão Geral {#overview_1}

O Nuclear TX é projetado para ser do mesmo tamanho de um módulo slim da FrSky e usar o mesmo target de software que o DIY Slim TX. Ele usa a banda de 2400MHz e o firmware ExpressLRS. Há também uma carcaça que se encaixa em uma baia de módulo JR de tamanho completo com o mesmo PCB.

### Antes do Voo {#before-flight}

Se você encomendou um Nuclear TX que não estava totalmente montado, estes passos devem ajudar você a terminá-lo.

#### Imprima uma Carcaça {#print-a-case}

A versão mais recente dos arquivos STL do Nuclear TX pode ser encontrada [aqui](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim/stl). Imprima as peças na orientação na imagem e use suporte. O suporte em árvore no Cura funciona muito bem. Tenha em mente que PLA pode derreter se deixado em um carro quente ou sob luz solar direta.    

<figure markdown>
![carcaça do nucleartx](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/printlayout.png){ width=50% }
</figure>

#### Monte {#assemble}

Junte-o como visto abaixo. Solde os fios ao header de pinos na ordem na imagem, então deslize-o para dentro de fora. O header deve ser pressionado para dentro com um pouco de força. Adicione alguma cola no interior para mantê-lo de deslizar para fora quando você o remover do seu handset. Coloque o pigtail SMA no buraco no topo e parafuse-o. Use uma chave para ter certeza de que ele não solta quando você parafusa a sua antena. Plugue o U.FL no módulo e passe-o por baixo, e faça um laço subindo pela lateral.    

<figure markdown>
![montagem do nucleartx](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/exploded.jpg){ width=50% }
</figure>

#### Envie o Firmware {#upload-firmware}

Quando você recebe o seu Nuclear RX, ele provavelmente estará no firmware de lançamento mais recente. Você provavelmente vai ter que atualizá-lo para funcionar com o RX que você tem. Para atualizar, siga os passos na página de [Atualização WiFi](../../software/updating/wifi-updating.md). Se o seu módulo transmissor um dia ficar brickado por um envio ruim, conecte-o com um adaptador serial como mostrado aqui. **TENHA CERTEZA DE QUE O ADAPTADOR ESTÁ DEFINIDO PARA 3.3V; 5V VAI MATAR O MÓDULO!** Use pinças ou solda para pontar o jumper de boot enquanto você liga o módulo para colocá-lo no modo de boot. Use o target `DIY_2400_TX_ESP32_SX1280_E28_via_UART`.    

<figure markdown>
![upload de firmware do nuclearTX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/ftdi.png){ width=50% }
</figure>

!!! note "Nota"
    A versão das placas com o layout de 6-pad para programação tem o TX e o RX nomeados ao contrário. A ordem real dos pinos é TX, RX, 3V3, GND, GND.
