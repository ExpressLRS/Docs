---
template: main.html
description: Para otimizar o desempenho do ExpressLRS, ele tem diferentes Modos de Switch explicados em detalhes aqui.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! warning "AVISO" 
    SE você estiver usando `Arm using CH5`, **coloque a sua chave de armamento em AUX1**, e defina-a como **~1000 é desarmado, ~2000 é armado**.

## Resumo dos Modos de Configuração de Switch {#summary-of-switch-configuration-modes}

Esta tabela resume os modos de configuração de switch, posições de switch de canal disponíveis e resoluções, taxa de atualização de canal, e packet rate como se aplica a cada canal ou canal auxiliar (Aux) da controladora de voo. Abaixo da tabela estão descrições para cada opção.

| Canal | Controladora <br/>de Voo | Híbrido | Amplo | Full Res <br/>8ch | Full Res <br/>16ch Rate/2 | Full Res <br/>12ch Misto |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1   | Sticks | **Normal<br/>Range** | **Normal<br/>Range** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 2   | Sticks | **Normal<br/>Range** | **Normal<br/>Range** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 3   | Sticks | **Normal<br/>Range** | **Normal<br/>Range** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 4   | Sticks | **Normal<br/>Range** | **Normal<br/>Range** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 5 | Aux 1 | **2-pos<br/>Arm** | **2-pos<br/>Arm** | **Limites <br/>Ext CRSF<br/>Arm*** | Limites<br/>Ext CRSF<sup>H</sup><br/>**Arm*** | Limites<br/>Ext CRSF<sup>H</sup><br/>**Arm*** |
| 6   | Aux 2 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 7   | Aux 3 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 8   | Aux 4 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 9   | Aux 5 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 10  | Aux 6 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 11  | Aux 7 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 12  | Aux 8 | *16-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 13  | Aux 9 | - | - | - | CRSF Ext<br/>Limits<sup>H</sup> | - |
| 14  | Aux 10 | **2-pos<br/>Arm*** | **2-pos<br/>Arm*** | **2-pos<br/>Arm*** | Limites<br/>Ext CRSF<sup>H</sup> | **2-pos<br/>Arm*** |
| 15  | Aux 11 | LQ% | LQ% | LQ% | CRSF Ext<br/>Limits<sup>H</sup> | LQ% |
| 16  | Aux 12 | RSSI% | RSSI% | RSSI% | CRSF Ext<br/>Limits<sup>H</sup> | RSSI% |
|  | Taxas de <br/>Pacote | 50 até <br/>F1000 | 50 até <br/>F1000 | Somente Full Res <br/> | Somente Full Res <br/> | Somente Full Res <br/> |

<small>* Alterações da v4.0, com a introdução dos novos métodos de arming</small>
 
### Posição de Switch / Resolução de Canal {#switch-position-channel-resolution}

| Rótulo | Descrição |
|:---:| --- |
| **Normal Range** | 10-bit ou 1024 posições mapeadas para PWM de 988us a 2012us (1 bit = 1us) |
| **CRSF Ext Limits** | 10-bit ou 1024 posições mapeadas para PWM de 885us a 2115us (1 bit = 1.23046875us) |
| **64-pos** | 6-bit que é bom para modos de voo, flaps, trem, etc. |
| **16-pos** | 4-bit que é bom para modos de voo, flaps, trem, etc. |
| **6-pos** | 3-bit que é bom para modos de voo, flaps, trem, etc. |
| **2-pos** | 1-bit para Arm, ~1000us é o estado **disarmed** e ~2000us é o estado **armed** (veja as explicações abaixo de por que o estado armado é muito importante para segurança e desempenho) |
| **LQ%** | Qualidade de Link % (RQly) expressa como um valor de 988us a 2012us |
| **RSSI%** | RSSI dBm % (1RSS/2RSS) expresso como um valor de 988us a 2012us |


!!! warning "AVISO" 
    SE você estiver usando `Arm using CH5`, **coloque a sua chave de armamento em AUX1**, e defina-a como **~1000 é desarmado, ~2000 é armado**.

!!! note "Saída PWM 5 do ExpressLRS 3.x"
    Se você estiver usando um receptor com saídas PWM e gostaria de usar a saída PWM 5 no receptor para um servo, trem, etc. Vá até a interface WiFi do receptor e mapeie qualquer um dos outros canais para a Saída PWM 5. O Canal do Mixer 5 ainda vai ser usado para armar o Módulo TX, e vai ser um canal de 2 posições.

    Não mais necessário a partir do ExpressLRS 4.x. Selecione um dos modos Full Res e o Canal 5 será um canal proporcional completo, como os outros.

### Taxa de Atualização de Canal versus Packet Rate {#channel-update-rate-versus-packet-rate}

| Rótulo | Descrição |
|:---:| --- |
| **Em Negrito** | Este canal será incluído em cada pacote na packet rate selecionada (Então uma Packet Rate de 150Hz = Taxa de Atualização de Canal de 150Hz) |
| H <br/> Meia Taxa | Metade dos canais é incluída em cada pacote - Taxa/2 (Então uma Packet Rate de 100Hz cortada ao meio = Taxa de Atualização de Canal de 50Hz) |
| RR <br/> Round Robin | Estes canais esperam a sua vez de serem enviados em um pacote (Então uma Packet Rate de 150Hz envia um canal a cada 7º pacote = Taxa de Atualização de Canal de 22Hz) |
| 50 até<br/>F1000 | Os modos de switch **Híbrido** e **Amplo** só estão disponíveis em packet rates de 50Hz, 150Hz, 250Hz, 500Hz, D250Hz, D500Hz, F500Hz e F1000Hz |
| 100&333<br/>Somente | Os modos de switch de **Resolução Completa** (**8ch**, **16ch Rate/2**, **12ch Misto**) só estão disponíveis em packet rates de 100Hz Full e 333Hz Full |
 
## Descrição Detalhada dos Modos de Configuração de Switch {#detailed-description-of-switch-configuration-modes}

!!! note
    O modo de configuração de switch só pode ser alterado quando um receptor não está conectado ao transmissor e quando o transmissor não está armado. O modo é alterado usando a Configuração Lua no EdgeTX / OpenTX ou usando botões, joystick, tela, etc. no próprio transmissor.  

O ExpressLRS tem algumas opções de como os switches são transmitidos; Híbrido, Amplo, Full Res 8ch, Full Res 16ch Rate/2, Full Res 12ch Misto.

### Modos de Configuração de Switch Híbrido e Amplo {#hybrid-and-wide-switch-configuration-modes}

Estes dois modos de switch só estão disponíveis quando packet rates de 50Hz, 150Hz, 250Hz, 500Hz, D250Hz, D500Hz, F500Hz e F1000Hz são selecionadas.

As entradas de stick (Chan 1-4) são enviadas com cada pacote na resolução de alcance normal de 10-bit ou 1024 posições mapeadas para um PWM de 988us a 2012us (1 bit = 1us) que corresponde a -100% e 100% no EdgeTX / OpenTX.

<figure markdown>
![Alcance Normal](../assets/images/channelrange-normal.png)
</figure>

O primeiro switch (Chan 5 / AUX 1) é enviado com cada pacote. **COLOQUE O SEU SWITCH DE ARM NESTE CANAL / AUX 1**. Ele é usado para habilitar salvaguardas e configurações de desempenho no software e no hardware. Veja o FAQ abaixo. Este switch é de 1-bit / 2 posições e é mapeado para um PWM de **~1000us para desarmado e ~2000us para armado**.

Para os 7 switches restantes (Chan 6 até 12 /  AUX 2 até AUX 8), apenas um switch é enviado com cada pacote e é rodado em cada pacote (Round Robin).

No modo **Híbrido**, AUX2-AUX7 / Chan6-11 são de 3-bit e podem ser usados como switches de 2 posições, 3 posições ou 6 posições ou botões seletor. Estes são mapeados para um PWM de 1000us a 2000us.

|Switch 2-pos<br/> |Switch 3-pos<br/> |Switch 6-pos<br/> | PWM de Entrada<br/> Aprox. do Canal (us) | Saída do<br/> Canal (us) | Modo ArduPilot
|:--: | :--: | :--: | :--: | :--: | --
|1|1|1|988 | 1000 | Modo1 (posição para cima para 2-pos / 3-pos)
|||2|1192 | 1275 | Modo2
|||3|1398 | 1425 | Modo3
||2|-|1500 | 1500 | Modo4 (posição central em 3-pos)
|||4|1602 | 1575 | Modo4
|||5|1807 | 1725 | Modo5
|2|3|6|2012 | 2000 | Modo6 (posição para baixo para 2-pos / 3-pos)

No modo **Híbrido**, AUX8 / Chan12 é de 4-bit / 16 posições e é mapeado para a tabela PWM abaixo. São necessários 7 pacotes para enviar o conjunto completo de switches antes de voltar ao AUX2. Você pode empilhar todos os seus modos aqui, estilo Bardwell, ou obter alguma ação de pan de câmera de baixa resolução (180 graus / 16 = ~11 graus por posição, o que não é terrível). Cabeças matemáticas astutas podem notar que não há "posição central" (1500us) em um switch de 16 posições, então usar o AUX8 com um switch de 3 posições significa que vai sair como 1533 na controladora de voo.

| Switch Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| PWM de Entrada<br/> Aprox. do Canal&nbsp;(us) | 988 | 1056 | 1125 | 1193 | 1261 | 1329 | 1398 | 1466 | 1534 | 1602 | 1671 | 1739 | 1807 | 1875 | 1944 | 2012 |  
| PWM de Saída do&nbsp;Canal&nbsp;(us) | 1000 | 1066 | 1133 | 1200 | 1266 | 1333 | 1400 | 1467 | 1533 | 1600 | 1666 | 1733 | 1800 | 1866 | 1933 | 2000 |

No modo **Amplo**, AUX2-AUX8 / Chan6-12 são de 6-bit / 64 posições. São necessários 8 pacotes para enviar o conjunto completo de switches antes de voltar ao AUX2 (um a mais que o **Híbrido**). O **Amplo** usa o 8º slot para transmitir dados extras ao receptor, incluindo a potência atual do transmissor. Note que no ExpressLRS 3.x, o modo de switch Amplo é de 64 posições para proporções de telemetria 1:2 e 1:4, mas de 128 posições para todas as outras proporções de telemetria.

Se você estiver usando ArduPilot no modo **Amplo**, você vai ver que as saídas de canal não se alinham muito bem com o intervalo de saída padrão de -100% (988us) a +100% (2012us) no EdgeTX / OpenTX ao usar um seletor de 6 posições como entrada. Tanto as duas primeiras quanto as duas últimas posições são agrupadas no Modo 1 e Modo 6, respectivamente. Para obter os 6 modos completos do ArduPilot, vá até a página Outputs na configuração do modelo no OpenTX e defina o min / max para os canais como -75% / +75%.

### Modos de Configuração de Switch de Resolução Completa :new: {#full-resolution-switch-configuration-modes}

Estes modos de switch vêm em três variantes, baseadas no número de canais de saída que você gostaria e só estão disponíveis em packet rates de 100Hz Full e 333Hz Full.

=== "Version 4.0 Changes"
    1. **8ch** - Os Canais 1 a 8 são enviados de 10-bit, na Packet Rate selecionada.

    2. **16ch Rate/2** - Todos os Canais são enviados de 10-bit mas em meia taxa.

    3. **12ch Misto** - Os Canais 1 a 4 são enviados de 10-bit na Packet Rate selecionada. Os Canais 5 a 12 são então enviados de 10-bit mas em meia taxa.

=== "Version 3.x"
    1. **8ch** - Os Canais 1 a 4 e os Canais 6 a 9 são enviados de 10-bit, na Packet Rate selecionada, junto com o Canal 5 (AUX1) em 1-bit (2 posições) para Arming.

    2. **16ch Rate/2** - Todos os Canais são enviados de 10-bit mas em meia taxa.

    3. **12ch Misto** - Os Canais 1 a 4 são enviados de 10-bit com o Canal 5 (AUX1) em 1-bit (2 posições) para Arming na Packet Rate selecionada. Os Canais 6 a 13 são então enviados de 10-bit mas em meia taxa.

Todos estes de 10-bit ou 1024 posições são mapeados para PWM de 885us a 2115us (1 bit = 1.23046875us) no que é chamado de **"Limites Estendidos CRSF"**

<figure markdown>
![Limites Estendidos CRSF](../assets/images/channelrange-crsf.png)
</figure>

## FAQ {#faq}

### <span class="custom-heading" data-id="1">O que é tão importante com o Arming?</span> {#whats-so-important-with-arming}

??? Note "O que é tão importante com o Arming?"

    **SEGURANÇA**

    O seu transmissor e receptor agem de forma diferente quando "armados" e quando "desarmados". Quando desarmados, o transmissor e o receptor são livres para ajustar a sua comunicação a fim de tornar as operações de configuração Lua e outras mais responsivas. Quando "disarmed", tudo vai parecer estar funcionando devidamente mas nenhuma das salvaguardas vai estar no lugar e o desempenho não será o que você espera.  

    !!! warning inline end "Sem Salvaguardas"
        Sem estas salvaguardas, estas ações podem interromper a transmissão OTA causando desconexões e, em última instância, failsafe.

    Quando `Armed`, estas salvaguardas são aplicadas:

    - Todas as entradas "Button" em módulos TX externos são desabilitadas
    - Todos os "Joystick" (botões de 5 vias) em módulos TX externos são desabilitados
    - O Bump to Share é desabilitado
    - O VTX Admin é desabilitado
    - A mudança de canal do VTX integrado é desabilitada

    **DESEMPENHO**

    Quando `Armed`, estes recursos de desempenho são ativados:

    - A Potência Dinâmica é totalmente habilitada
        - Perder um Pacote de Telemetria vai empurrar a Potência de Transmissão para Máximo
        - Desconexão súbita ou Failsafe vai empurrar a Potência de Transmissão para Máximo
    - O modo de telemetria de corrida desliga a telemetria
        - Todos os pacotes são então dedicados a pacotes de controle.
    - Alguns controles de ventilador baseados em temperatura são habilitados
        - Disponível em módulos TX selecionados

### <span class="custom-heading" data-id="2">Por que você continua dizendo "*put arm on AUX1*"?</span> {#why-do-you-keep-saying-put-arm-on-aux1}

??? Note "Por que você continua dizendo \"*put arm on AUX1*\"?"
    Por razões de segurança e desempenho.

    AUX1 é enviado com cada pacote que sai, esta é a maneira mais confiável de poder dizer ao seu modelo para desarmar. Se a sua chave de armamento estiver em outro canal aux, podem ser vários pacotes antes que essa chave seja transmitida, e não há garantia de que o RX vai realmente receber esse pacote. Há uma chance não trivial de o seu modelo **poder nunca desarmar** se a qualidade de link estiver baixa e aconteça justamente de o pacote contendo a chave de armamento ser perdido toda vez. Forçar a chave de armamento em cada pacote no AUX1 significa que se **qualquer** pacote for recebido pelo ExpressLRS, ele vai desarmar o seu modelo, não apenas uma chance de menos de 1 em 7.

    Isto também protege contra desarmes intencionais causados por um pacote corrompido alterando o valor da chave de armamento para desarmado. O Betaflight requer que 4x comandos "disarm" sejam recebidos antes de desarmar para se proteger desta possibilidade. Com arm no AUX1, um único pacote corrompido não pode desarmar o seu modelo. Com arm em AUX2-8, o único valor de switch corrompido será enviado 6 vezes antes que o valor seja atualizado, mas a controladora de voo já teria desarmado nesse ponto.

    Por favor, use Aux 1 / Chan 5 com ~1000us como o estado **desarmado** e ~2000us como o estado **armado**.

### <span class="custom-heading" data-id="3">Eu uso um switch de 3-pos para arm, este software é inutilizável?</span> {#i-use-a-3-pos-switch-for-arm-this-software-is-unusable}

??? Note "Eu uso um switch de 3-pos para arm, este software é inutilizável?"
    Boa notícia, você ainda pode usar um switch de 3 posições para arm! Contudo, você vai precisar ajustar as configurações de entrada do modelo / mixer para o AUX1 no EdgeTX / OpenTX para remapear o switch para ser um switch de 2 posições / on-off. Se o seu switch de arm de 3 posições também tivesse uma segunda função, como habilitar o Blackbox, simplesmente use um dos outros canais para enviar o mesmo switch em um segundo canal usando as configurações de entrada do modelo / mixer do EdgeTX / OpenTX.

### <span class="custom-heading" data-id="4">E o modo de switch de um bit "Normal"?</span> {#what-about-normal-one-bit-switch-mode}

??? Note "E o modo de switch de um bit "Normal"?"
    Na versão 1.0 do ExpressLRS, também havia um modo de switch chamado "Normal" onde havia oito switches de 1 posição enviados em cada pacote. Este modo foi removido na versão 2.0 devido à sua impopularidade e o espaço de flash foi usado para outros recursos. Por favor, use os modos Híbrido ou Amplo e todas as packet rates de alto desempenho.

### <span class="custom-heading" data-id="5">Toda vez que eu mudo o modo de switch no Lua, ele muda de volta! O meu transmissor está quebrado?</span> {#every-time-i-change-switch-mode-in-lua-it-changes-back-is-my-transmitter-broken}

??? Note "Toda vez que eu mudo o modo de switch no Lua, ele muda de volta! O meu transmissor está quebrado?"
    Se o Lua carrega, então você sabe que ele está se comunicando com o seu transmissor. Contudo, o modo de switch só pode ser alterado quando um receptor não está conectado, e faz parecer como se as alterações não estivessem sendo salvas. Isto é feito para garantir a consistência entre a interpretação do RX e do TX dos dados de switch que estão sendo ativamente transmitidos. Isto é uma salvaguarda. Desligue o seu receptor, aguarde pelo aviso "Telemetry Lost", e a mudança de modo de switch vai pegar / salvar. O receptor vai falar com o transmitido quando ele for ligado para fazer handshake nas novas configurações.

<script src="../../assets/javascripts/admonition-enhancement.js"></script>
