---
template: main.html
description: Protocolo serial de receptor para receptores PWM e seriais convencionais.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Descrição {#description}

Receptores ExpressLRS podem se comunicar usando uma variedade de protocolos seriais:

- CRSF (Crossfire) + Invertido
- SBUS + Invertido
- SUMD
- DJI RS2 Pro (SBUS Modificado com limites pré-configurados)
- Telemetria HoTT
- Tramp
- SmartAudio

## Seleção de Protocolo de Receptor {#receiver-protocol-selection}

!!! note "Nota"
    Para receptores R9MM e R9-Mini, os protocolos `SBUS`, `DJI RS2 Pro` e `CRSF Inverted` serão enviados no pad SBUS (A2).
    Esta é uma limitação de hardware destes receptores, pois eles não têm inversores controláveis por software.

Em um receptor baseado em serial ou um receptor PWM com pinos de saída configurados para comunicação serial (como mostrado abaixo), o protocolo usado para comunicação serial pode ser selecionado na WebUI do receptor na seção `Serial Protocol`.

<figure markdown>
![Protocolos Seriais PWM](../assets/images/pwm-serial-protocol.png)
</figure>

Como alternativa, no script Lua, entre em `> Other Devices` e mude o valor do campo `Protocol`.

<figure markdown>
![Seleção de Protocolo Lua](../assets/screenshots/receiver-protocol.png)
</figure>

## Seleção de Pino Serial de Receptor PWM {#pwm-receiver-serial-pin-selection}

Um receptor PWM também pode ser configurado para comunicar via serial em dois de seus pinos. Os pinos exatos vão variar dependendo do receptor. Isto pode ser configurado na WebUI do receptor ou no script Lua do receptor.

!!! note "Nota"
    Nem todos os pinos suportam comunicação serial. Apenas os pinos que suportam serial terão a opção no menu suspenso `Mode` na WebUI ou no campo `Output Mode` no script Lua.

### WebUI {#webui}

Inicie a WebUI no receptor e vá até a aba `Model`. A partir daí você vai poder selecionar `Serial TX` ou `Serial RX` em um pino de saída que suporte comunicação serial.

<figure markdown>
![seleção de protocolo webui](../assets/images/receiver-serial.png)
</figure>

Depois que você configurar os pinos de saída para permitir Comunicações Serial, uma nova seção, `Serial Protocol`, vai lhe ser apresentada, abaixo da seção `PWM Output`. Nesta seção você pode escolher o protocolo serial que você deseja usar.

### Script Lua {#lua-script}

Quando conectado ao receptor com o transmissor, entre no script Lua do ExpressLRS e selecione `> Other Devices` e então selecione
`> Output Mapping`. Nesta tela, selecione o canal/pino de saída que suporta serial (seja Serial TX ou RX) e defina-o como o modo de saída. Configurar um habilita automaticamente o outro pino correspondente para comunicações seriais.

<figure markdown>
![mapeamento de saída serial](../assets/screenshots/receiver-serial.png)
</figure>

## Segunda Interface Serial em Receptores não-PWM e PWM ESP32 {#second-serial-interface-on-esp32-non-pwm-and-pwm-receivers}

Começando com a versão de firmware 3.5, uma interface serial adicional (Serial2) pode ser atribuída em qualquer Featured PWM Output ou pinos expostos de alguns receptores não-PWM para executar qualquer um dos protocolos seriais disponíveis. Ambas as interfaces seriais podem ser usadas simultaneamente. Isto habilita configurações como executar uma unidade de estabilização de asa CRSF e telemetria HoTT, Tramp ou SmartAudio ao mesmo tempo. O Serial2 também pode ser usado para simplificar a fiação, ex.: de uma conexão SBUS em receptores que têm a primeira interface serial em conectores separados (ex.: receptores RM com conectores JST).

### Atribuindo Serial2 TX versus Serial2 RX e Serial2 TX {#assigning-serial2-tx-vs-serial2-rx-and-serial2-tx}

A maioria dos protocolos seriais suportados é unidirecional (apenas enviando dados) ou é bidirecional (enviando e recebendo dados) em um único fio (half duplex). Para estes protocolos, só é necessário atribuir um pino TX. Protocolos seriais verdadeiros (full duplex) requerem a atribuição de RX e TX. A lista a seguir mostra os requisitos de configuração para os protocolos suportados:

- CRSF e MAVLINK: requerem Serial2 TX e adicionalmente Serial2 RX se o dispositivo retorna dados (ex.: telemetria)  
- todos os outros: requerem apenas Serial2 TX

### Configurando o Serial2 em receptores PWM ESP32 {#configuring-serial2-on-esp32-pwm-receivers}

O Serial2 é melhor configurado usando a WebUI, mas também pode ser configurado usando o script Lua.

Abra a WebUI como descrito na seção "How to get to the Web UI" e role para baixo até a tabela PWM Output. Qualquer PWM Output com a tag de recurso Serial2 azul pode ser usado para atribuir Serial2 TX ou Serial2 RX.  

<figure markdown>
![Flags de Recurso](../assets/images/Serial2-1.png)
</figure>

Atribua Serial2 TX. Se necessário para o protocolo serial que você pretende executar, atribua também Serial2 RX. Neste exemplo, nós queremos executar um protocolo que só requer Serial2 TX (veja a seção acima). Escolha Serial2 TX usando a lista suspensa Mode no PWM Output desejado.

<figure markdown>
![Seleção de Modo](../assets/images/Serial2-2.png)
</figure>

Role um pouco mais para baixo. Uma nova linha chamada Serial2 protocol agora está disponível para escolher o protocolo desejado.

<figure markdown>
![Protocolo Serial2](../assets/images/Serial2-3.png)
</figure>

Salve a configuração usando o botão SAVE na parte de baixo da página.

Reinicie o receptor e conecte o seu dispositivo serial ao PWM Output configurado.

### Configurando o Serial2 em receptores não-PWM ESP32 {#configuring-serial2-on-esp32-non-pwm-receivers}

Alguns receptores não-PWM, como o RadioMaster RP4TD, têm pinos sobressalentes expostos. Os pinos são configurados para Serial2 por padrão. Para seleção de protocolo Serial2, use o script Lua do ELRS e siga a seção Protocol 2 de [Other Devices](https://www.expresslrs.org/quick-start/transmitters/lua-howto/?h=2+protocol#other-devices).

<figure markdown>
![Receptor não-PWM](../assets/images/Serial2-4.png)
</figure>

## Notas SBUS {#sbus-notes}

Se o seu hardware tem suporte ao protocolo CRSF, use o protocolo CRSF. A maioria dos firmwares de controladora de voo tem suporte ao protocolo CRSF.

O SBUS foi adicionado para hardware legacy que não suporta CRSF ou estabilizadores de voo que requerem entrada SBUS. O protocolo só tem pacotes de controle e não tem Telemetria de controladora de voo. Diferentes fabricantes usando SBUS como seu protocolo de controle usam seus próprios Protocolos de Telemetria.

## Notas SUMD {#sumd-notes}

SUMD é o protocolo de barramento Graupner HoTT usado para transmitir dados de múltiplos canais sobre uma única linha serial. Ele transporta até 16 canais de resolução completa a uma taxa de 100Hz e é principalmente usado para fornecer dados de canal digitais a Sistemas de Controle Flybarless para helicópteros e controladoras de voo mais antigas.

Como já afirmado muitas vezes neste manual, o ExpressLRS espera que AUX1 (canal 5) controle o estado de armamento. Isto pode levar a um conflito usando protocolos seriais como SUMD em conjunto com dispositivos tendo atribuições de canal fixas. Para contornar o problema, o SUMD implementa um remapeamento de canal trocando os canais 5 e 8 em sua saída serial:

<figure markdown>
![sumd](../assets/images/sumd1.png)
</figure>

Isto abre a possibilidade de atribuir uma ordem de canais de saída linear para os canais 1 a 7 usando uma configuração de mixer OpenTX/EdgeTX apropriada.

Exemplo: controlador flybarless Microbeast sem governor de RPM. (Siga o manual do Microbeast para configurar o modo de receptor de linha única.)

Ordem de canal esperada pelo Microbeast para SRXL/SUMD:

<figure markdown>
![ordem de canal sumd](../assets/images/sumd2.png)
</figure>

Configuração de mixer OpenTX/EdgeTX necessária para satisfazer a ordem de canal esperada pelo Microbeast:

<figure markdown>
![mixer sumd](../assets/images/sumd3.png)
</figure>

## Notas DJI RS2 Pro {#dji-rs2-pro-notes}

Aqui estão algumas coisas a ter em mente ao usar este Modo de Receptor:

- O TX ELRS deve ser definido para 100Hz Full, e Switch Mode para 8ch.
- Os Canais 1, 2, 4 são Pan, Tilt, Roll
- Aux1/CH5 não é usado mas deve ser definido como uma chave de armamento e deixado na posição desarmada (Low).
- Aux2/CH6 deve ser um switch de 3 posições. Da posição central do switch para alto/baixo, Rec start/stop ou fotos podem ser capturadas.
- Aux3/CH7 deve ser um switch de 3 posições. Cada uma das 3 posições corresponde aos Modos 1, 2 ou 3.
- Aux4/CH8 deve ser um switch de 3 posições. Da posição central do switch para alto/baixo, Selfie ou Recenter pode ser ativado.
- Rec, fotos, recenter e selfies são feitos alternando o switch da posição central para alto/baixo, e de volta ao centro em um movimento rápido de 0.4s. Com um pouco de magia de ETX e mixer, estas funções podem ser melhoradas e mapeadas para botões etc.
- Os Outputs ETX para os canais devem ser de -100 a 100.

Para mais informações, por favor, veja o [PR 2140](https://github.com/ExpressLRS/ExpressLRS/pull/2140)

## Notas de Telemetria HoTT {#hott-telemetry-notes}

O Protocolo Serial de Telemetria HoTT permite conectar múltiplos dispositivos de Telemetria Graupner HoTT e pretende suportar a crescente comunidade de entusiastas de ELRS voando modelos de asa fixa ou helicóptero, fornecendo acesso a dispositivos de telemetria externos disponíveis comercialmente sem o uso de controladoras de voo ou hubs de dados DIY.

Um caso de uso típico para um modelo elétrico de asa fixa poderia usar o canivete suíço elétrico SM Unisens-E para fazer downlink de dados de bateria de voo como voltagem, corrente, capacidade consumida e dados de voo como altitude, velocidade vertical, enquanto um piloto de planador elétrico poderia escolher um ESC de Telemetria YGE ou Graupner para fazer downlink de dados de bateria de voo e um GPS/Vario para fazer downlink de dados de voo como posição de GPS, velocidade de GPS, altitude de GPS (MSL) junto com velocidade vertical barométrica e altitude barométrica.

Configuração de exemplo de Telemetria HoTT - GPS/Vario e Módulo de Voltagem conectados a um receptor RadioMaster ER6:

<figure markdown>
![Configuração de exemplo de Telemetria HoTT - GPS/Vario e Módulo de Voltagem conectados ao ER6](../assets/images/HoTT-TLM-P1.png)
</figure>

Receptores testados:

Plataforma ESP8285

- BetaFPV Nano RX 2.4 GHz
- Happymodel EPW6

Plataforma ESP32

- BetaFPV SuperD 900MHz
- BetaFPV SuperP 14ch
- RM ER6 (variantes G e V também)
- RM ER8 (variantes G e V também)

Dispositivos de Telemetria HoTT testados (OEM e de terceiros):

- Graupner 33600 GPS/Vario
- Graupner 336001 Vario
- Graupner 33631 Módulo de Voltagem
- Graupner S3046 ESC +T50 (todos os outros ESCs +T também vão funcionar)
- SM GPSLogger 3
- SM Unisens-E
- SM Microvario (com suporte TEK)
- YGE 35LVT. ESC (todos os outros ESCs de Telemetria YGE também vão funcionar)
- VSpeak Vario Pro
- X-Vario 2
- VSpeak turbine telemetry (requisito mínimo: firmware ExpressLRS V4, firmware EdgeTX 2.11.0)

O protocolo de Telemetria HoTT roda em um barramento half duplex de fio único com capacidade multi-dispositivo e requer um mestre de barramento para orquestrar a comunicação entre o mestre de barramento e os dispositivos conectados. O receptor ELRS atua como o mestre de barramento comunicando com os dispositivos. O mestre de barramento recebe dados selecionados de Telemetria HoTT para serem encaminhados ao downlink de telemetria over-the-air baseado no protocolo CRSF ELRS. A lista de sensores de telemetria adicionais fornecidos mostra os sensores de telemetria disponíveis para EdgeTX dependendo dos dispositivos de Telemetria HoTT conectados ao barramento de Telemetria HoTT:

- Altitude barométrica (AGL)
- Velocidade vertical barométrica (Vario)
- Latitude GPS
- Longitude GPS
- Velocidade no solo GPS
- Rumo GPS
- Altitude GPS (MSL)
- Número de satélites GPS
- Distância GPS - possível se adicionada como sensor calculado do EdgeTX
- Distância percorrida GPS - possível com script Lua
- Voltagem da bateria
- Corrente da bateria
- Capacidade da bateria
- Bateria restante
- Sensores adicionais de Temp, Volt e RPM dependendo dos dispositivos de Telemetria HoTT conectados

Sensores de telemetria de turbina ESC VSpeak suportados:

- ESC ASpd Airspeed 1 = 1km/h (somente se o ECU fornecer)
- ESC VOLT0 ECU 1 = 0.1V
- ESC VOLT1 Pump voltage/PWM 1 = 0.1V ou 100PWM dependendo do ECU
- ESC RPM0 RPM	1 = 10 RPM
- ESC RPM2 Fuel in ml 1 = 1ml
- ESC RPM3 Fuel flow in ml/min 1 = 1ml/min
- ESC TEMP2 EGT 1 = 10C
- ESC TEMP5 Throttle 1 = 1%
- ESC TEMP6 Status índice da tabela de status específico do ECU

Requisitos para usar a Telemetria HoTT:

- A porta Serial deve estar habilitada. A porta Serial é habilitada por padrão em alguns receptores, ex.: receptores RadioMaster ER6x/ER8x. Em outros receptores, a porta Serial deve ser habilitada usando a WebUI ou o script Lua, veja a seção acima WebUI e Lua Script.
- O Serial Protocol deve ser definido para HoTT Telemetry, veja a seção acima WebUI e Lua Script.
- Em alguns receptores, cabos adaptadores são necessários.

Cabos adaptadores

Se um cabo adaptador é necessário depende da plataforma na qual o receptor é baseado (ESP8285 ou ESP32) e da forma como a porta serial é projetada no receptor específico. A RadioMaster usa um conector JST dedicado; em outros receptores, incluindo o BetaFPV SuperP, um ou dois dos conectores de servo PWM são usados.

Receptores baseados em ESP32 com Serial em conectores de servo PWM dedicados, como o BetaFPV SuperP 14ch:

- Nenhum cabo adaptador é necessário. Os sensores HoTT podem ser conectados diretamente ao conector de servo PWM de qualquer um dos pinos PWM configurados para Serial2 TX (veja a seção acima).

Receptores baseados em ESP32 com Serial no conector JST.

- O RadioMaster ER6x/ER8x precisa de um adaptador JST para JR. O pigtail JST que a RadioMaster incluiu no pacote pode ser usado.
- Caveat: o SuperP 14ch também tem um conector JST mas ele não pode ser usado como uma porta Serial; veja a primeira categoria ESP32.
- Como alternativa, use qualquer um dos pinos PWM configurados para Serial2 (veja a seção 2 acima).

<figure markdown>
![RM ER6 e ER8](../assets/images/HoTT-TLM-P5.png)
</figure>
<figure markdown>
![Cabo adaptador sem diodo](../assets/images/HoTT-TLM-P7.png)
</figure>

Receptores baseados em ESP8285:

- Requerem um diodo Schottky entre Serial RX e Serial TX:    

<figure markdown>
![Cabo adaptador](../assets/images/HoTT-TLM-P2.png)
</figure>

Realização de exemplo de um cabo adaptador com diodo para receptores não-PWM ESP8285, como o BetaFPV Nano RX:

<figure markdown>
![Realização do cabo adaptador](../assets/images/HoTT-TLM-P3.png)
</figure>

Configuração de exemplo de cabo adaptador para receptores PWM ESP8285, como o Happymodel EPW6:

<figure markdown>
![SuperP 2](../assets/images/HoTT-TLM-P6.png)
</figure>
