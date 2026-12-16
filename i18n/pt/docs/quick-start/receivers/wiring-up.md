---
template: main.html
description: Vamos conectar o seu Receptor ExpressLRS à sua controladora de voo.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! tip "Dica de ouro"
    As UARTs de Receptor sugeridas pelo fabricante, ou UARTs alocadas para Receptores, geralmente têm um resistor pull-down para ajudar com o SBUS (inversão do pad RX), o que resultará em LEDs FIXOS nos Receptores ExpressLRS baseados em ESP. É melhor evitar essas UARTs a menos que você conheça as suas UARTs.

!!! tip "Dica!"
    As FCs KISS podem rotular as suas UARTs de forma diferente. Você pode ter que conectar o pino RX em um pad RX, e o pino TX em um pad TX. Sempre verifique o guia/manual de fiação da sua FC.

## Introdução {#introduction}

Os Receptores ExpressLRS baseados em UART usam o Protocolo Serial CRSF para se comunicar com uma controladora de voo. Este protocolo usa dois pinos: um para os Sinais de Controle e o outro para os Sinais de Telemetria. Pense nisso como uma rodovia de duas pistas, sem tráfego no sentido oposto.

Aqui está um pinout típico de um Receptor ExpressLRS indicando a qual pads da controladora de voo cada pino deve ser conectado:

<figure markdown>
![Conexão HM2400](../../assets/images/EPWiring.png)
</figure>

O pino TX de um Receptor ExpressLRS envia ou transmite os Sinais de Controle que recebeu do Rádio para a controladora de voo. Enquanto isso, o pino RX de um Receptor ExpressLRS aceita ou recebe os Dados de Telemetria (como Tensão da Bateria, Consumo de Corrente, Coordenadas GPS e/ou Atitude da Aeronave) da controladora de voo para enviar de volta ao handset.

??? Tip "O que é uma UART? (clique/toque para expandir)"
    Uma UART é um par de pads RX e TX na controladora de voo. É comum referir-se a ela como as portas USB da sua controladora de voo onde você pode conectar diferentes periféricos, como um GPS ou um Receptor. Apenas um dispositivo pode ocupar uma UART e ela só pode fazer uma função.

    R3 e T3 pertencem à UART3; RX2 e TX2 pertencem à UART2. Os Fabricantes de controladoras de voo rotulam as suas UARTs de forma diferente. Alguns usam apenas "R" e "T" seguidos do número da UART. Outros usam "RX" e "TX" seguidos do número da UART.

    __UART__ é uma sigla para Universal Asynchronous Receiver/Transmitter

## Conectando um Receptor {#connecting-a-receiver}

Agora que você tem algumas informações básicas, conecte o seu receptor a qualquer UART livre na sua controladora de voo. Verifique no Manual de Fiação da sua controladora de voo quais UARTs você pode usar.

- O pad GND ou G deve ser conectado a qualquer pad de Terra na controladora de voo (FC)
- O pad VCC ou 5 deve ser conectado a qualquer pad 5v (ou 4v5) na controladora de voo (FC)
- O pad TX ou T deve ser conectado a um pad RX do mesmo número de UART onde o fio RX ou R está na controladora de voo (FC)
- O pad RX ou R deve ser conectado a um pad TX do mesmo número de UART onde o fio TX ou T está na controladora de voo (FC)

<figure markdown>
![Fiação Receptor-para-FC](../../assets/images/receiver-wiring-to-FC.png)
</figure>

Verifique se há curtos entre os pads e limpe o fluxo ou qualquer resíduo de solda se você mesmo soldou o receptor.

!!! warning "Não tão rápido!"
    NÃO encolha a manga térmica nem guarde o receptor ainda. Temos que fazer alguns testes preliminares primeiro!

Certifique-se de que não há curtos na sua fiação e ligue o receptor.

- O melhor é ligar a controladora de voo com uma LiPo para garantir que o receptor funcionará normalmente em condições prontas para voo.
- É importante garantir que não há curtos na sua fiação ANTES de ligar o sistema.

Observe o LED do Receptor. Ele deve ter um destes comportamentos:

|| Indicação do LED | Status |
|---|---|---|
|![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)| Piscada lenta 500ms on/off | Aguardando conexão do transmissor |
|![LEDSEQ_BINDING](../../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)| Piscada dupla então pausa | O modo de bind está ativo |
|![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)| Piscagem rápida 25ms on/off | O modo WiFi foi iniciado. Inicia após 60s. |
|![CONNECTED](../../assets/images/LED_ON.gif)| Fixo aceso | O modo Bootloader está ativo |

Se o Receptor usa um LED RGB (e.g. Foxeer LNA, BetaFPV SuperD, Happymodel EP Dual), o seguinte pode ser observado:

| Indicação do LED | Status |
|---|---|
| Efeito de fade arco-íris | Iniciando |
| Piscada lenta 500ms on/off | Aguardando conexão do transmissor |
| Piscada dupla laranja então pausa | Modo de bind habilitado |
| Batimento cardíaco verde | O modo WiFi foi iniciado. Inicia após 60s  |

Se o LED do Receptor não acender de forma alguma, desconecte a energia rapidamente e verifique a sua fiação.

Se o seu receptor tem o LED RGB (e.g. Foxeer LNA, BetaFPV SuperD, Happymodel EP Dual), e o LED do receptor não está acendendo apesar de ter certeza de que ele está corretamente ligado, isto pode significar que o Receptor está no Modo Bootloader.

Se o LED do seu Receptor acende mas é apenas uma luz fixa, ele está no modo Bootloader como a tabela acima indica.

??? danger "Meu Receptor está no Modo Bootloader! (clique/toque para expandir)"

    Aqui estão as coisas que você pode fazer se o Receptor estiver no Modo Bootloader:

    1. Verifique se o botão de Boot no Receptor está sendo pressionado ou se está danificado.
        - Se o botão está sendo pressionado ou pinçado, remova a causa do pressionamento ou pinçamento. A manga térmica pode às vezes pressionar um botão no receptor.
        - Se o botão está danificado, remova o botão ou substitua o receptor por um melhor. Considere pedir uma substituição ao vendedor.

    2. Se o receptor não tem um botão de Boot e em vez disso tem um pad de Boot, verifique se o pad de Boot não está conectado a um pad de Terra.
        - Se o pad de Boot estiver conectado a um pad de Terra, desconecte ou remova a conexão.

    3. Desconecte os fios RX e TX do Receptor da controladora de voo. Reconecte a energia ao drone ou aeronave. Observe o LED no Receptor mais uma vez.
        - Se ele começar a Piscar Lentamente (Padrão de Piscada de 500ms), você precisará mover a fiação do receptor para uma UART diferente.
        - Se a outra UART estiver ocupada por outro periférico, desconecte-o e troque de lugar com o Receptor.
        - Se não houver outra UART completa, você pode tentar ligar um Resistor de Pull-up: Conecte um Resistor (valor de 300 Ohms a 1k Ohm; um valor mais baixo é mais eficaz) entre o pad RX desta UART e qualquer pad 5v ou 3.3v como mostrado abaixo:

        <figure markdown>
        ![Pull-up ExpressLRS](../../assets/images/pull-up.png)
        </figure>

    4. Se você estiver usando algum dos sistemas FPV Digitais como o DJI FPV Air Unit, Caddx Vista ou DJI O3 Air Unit, e você ligou ou conectou todos os seis fios à sua controladora de voo, você precisará remover o fio SBUS/DJI HDL.

Se o seu receptor está se comportando normalmente (i.e. não está no Modo Bootloader), então você pode desligar a sua aeronave e prosseguir para o próximo passo: [Configurando a sua controladora de voo](../receivers/configuring-fc.md)
