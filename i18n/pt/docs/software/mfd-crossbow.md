---
template: main.html
description: Integração da Backpack do ExpressLRS com o MFD Crossbow AAT.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Introdução {#introduction}
O ExpressLRS fornece uma integração com os antenna trackers MFD [Crossbow](https://myflydream.com/trackers-c-1/crossbow-tracker-p-1) e [mini Crossbow](https://myflydream.com/trackers-c-1/mini-crossbow-p-4), que encaminha sem fio a telemetria de um Módulo TX ELRS para o Crossbow com o objetivo de rastrear a aeronave.

![Integração Crossbow](../assets/images/crossbow-bokeh.jpg)

### Como funciona? {#how-does-it-work}
Para encaminhar os dados de telemetria (que o TX está recebendo da aeronave) para o MFD Crossbow, nós aproveitamos a funcionalidade "Backpack" que é embutida em muitos módulos transmissores ELRS. A Backpack permite que um Módulo TX ELRS se comunique com dispositivos próximos usando [ESP-NOW](https://www.espressif.com/en/solutions/low-power-solutions/esp-now), que é um protocolo WiFi ponto a ponto.

Ao flashear o firmware `MFD Crossbow Antenna Tracker Backpack` em um receptor, ele agora vai escutar por pacotes de telemetria ESP-NOW, e encaminhá-los como MAVLink (via UART) para o Crossbow.

Quando o firmware ELRS principal recebe a telemetria da aeronave, ele a envia ao dispositivo TX-Backpack embarcado, que então a transmite via ESP-NOW para quaisquer receptores Backpack que estejam flasheados com a sua frase de bind. O receptor no Crossbow recebe estes pacotes, e é capaz de rastrear a aeronave.

### Do que Eu Preciso? {#what-do-i-need}
- Um módulo transmissor ELRS com TX-Backpack interna.
- Um receptor com capacidade de Backpack - isto pode ser um receptor ExpressLRS baseado em ESP, ou para melhor desempenho de WiFi, você também pode usar uma placa dev ESP32, etc.
- Um tracker MFD Crossbow (mini ou tamanho completo)
- Script LUA ELRS instalado no seu handset
- Uma aeronave equipada com GPS com um receptor ELRS

### O Que Eu Vou Precisar Fazer para Configurar Isto? {#what-will-i-need-to-do-to-set-this-up}

Para seguir este guia, você vai precisar:

- Atualizar o firmware no seu TX e na sua TX-Backpack (dependendo da sua versão atual)
- Flashear um receptor ELRS, ou uma placa dev baseada em ESP como um receptor Backpack
- Fiar o receptor ao Crossbow
- Configurar o Crossbow para o protocolo MAVLink
- Configurar o ELRS via LUA para encaminhamento de telemetria na Backpack

## Passo 1: Flashear o Firmware {#step-1-flash-firmware}

### Firmware do Transmissor {#transmitter-firmware}
Garanta que tanto o seu módulo transmissor quanto a Backpack embutida estão atualizados com as versões de lançamento mais recentes:

- Para o firmware principal do ELRS, siga o [Guia de Atualização de Firmware](https://www.expresslrs.org/quick-start/getting-started/) para instruções detalhadas.
- Para a TX-Backpack, siga o [Guia de Firmware da Transmitter Backpack](https://www.expresslrs.org/hardware/backpack/backpack-tx-setup/) para instruções detalhadas.

As versões mínimas para usar este recurso são:

- Firmware principal do TX: `3.5.0`
- Firmware da TX Backpack: `1.5.0`

### Selecione um Receptor Backpack {#select-a-backpack-receiver}
Selecione um receptor Backpack para usar no Crossbow.
A maioria dos receptores ExpressLRS vai funcionar para isto (receptores STM32 não podem ser usados pois eles não têm WiFi).

Ao selecionar um receptor para esta integração, a qualidade da **antena WiFi** (não deve ser confundida com a antena ELRS) no receptor é importante se você quiser um alcance decente (mais de 5 metros). Alguns receptores ELRS têm uma antena de chip para o WiFi embarcado, o que ajuda.

O melhor receptor para alcance de WiFi é uma placa dev ESP32:

<figure markdown>
![ESP32DevBoard](../assets/images/esp32-dev-board.png)
<figcaption>Placa Dev ESP32</figcaption>
</figure>

Estas podem ser encontradas na Amazon por um preço baixo, e têm um alcance de WiFi muito melhor do que um receptor ELRS padrão.

Depois que você escolher um receptor para usar, você precisa determinar o tipo de MCU que ele usa:

- ESP8285 / ESP8266
- ESP32
- ESP32C3
- ESP32S3

Se você estiver usando um receptor ELRS, você pode procurar isto (para hardware suportado) no arquivo [targets.json](https://github.com/ExpressLRS/targets/blob/master/targets.json). Clique no link [targets.json](https://github.com/ExpressLRS/targets/blob/master/targets.json), e então procure pelo seu receptor (ex.: `RadioMaster RP1`) e anote o `platform` que ele usa:

<figure markdown>
![Plataforma do RP1](../assets/images/find-platform.png)
<figcaption>Platform for the RadioMaster RP1</figcaption>
</figure>

Se você estiver usando uma placa dev ESP32, verifique o anúncio para ver se ela é um `ESP32`, um `ESP32C3` ou um `ESP32S3`.

### Flasheando o Receptor Backpack {#flash-the-backpack-receiver}
- Abra o ExpressLRS Configurator e selecione `Backpack` na barra de menu à esquerda.
- Selecione a versão de Release da Backpack `1.5.0` ou mais nova do menu suspenso `Releases`.
- Selecione `MFD Crossbow Antenna Tracker Backpack` embaixo de `Device category`
- Selecione `Generic ESPxxxx Receiver` (onde "ESPxxxx" é a plataforma para o seu tipo de receptor) no menu suspenso `Device`
- Digite a sua Frase de Bind e o SSID e a Senha do seu WiFi Doméstico (Opcional).
- Escolha o seu `Flashing Method` baseado no seu hardware (escolha das opções abaixo):

### Flasheando via USB/UART {#flashing-via-usbuart}

Use este método se você tiver um FTDI (conversor de USB para serial), ou se você estiver usando uma placa dev ESP32 conectada ao PC via cabo USB.

- Garanta que você tem os drivers instalados para o seu FTDI, e que o dispositivo aparece como uma porta COM no Device Manager quando plugado.
- Conecte o receptor ao FTDI:

<figure markdown>
![Conexão FTDI](../assets/images/FTDIConn.png)
<figcaption>Fiação do FTDI ao receptor</figcaption>
</figure>

- Segure o botão BOOT no receptor / placa dev, ou temporariamente ponte os pads BOOT se o receptor usar pads em vez disso (ex.: com pinças) enquanto você pluga o USB / FTDI no PC.
- No Configurator, selecione a opção `UART` embaixo de `Flashing Method`.
- Garanta que você completou os passos na seção "Flasheando o Receptor Backpack" acima, então clique em `Flash` no ExpressLRS Configurator.
- Aguarde o processo completar e você deve ver a notificação verde `Success`.

### Flasheando via WiFi {#flashing-via-wifi}

Se você estiver flasheando um receptor ExpressLRS, você pode escolher usar WiFi para flashear o firmware da Backpack.

- Ligue o receptor (com nenhum transmissor ativo), e aguarde ele entrar no modo WiFi (LED piscando rápido).
- Se você NÃO estiver usando WiFi Doméstico, conecte-se ao ponto de acesso WiFi `ExpressLRS RX` (a senha é `expresslrs`) e navegue no seu navegador para http://10.0.0.1/?force=true **OBSERVE O ?force=true EXTRA NA url**
- Se você ESTIVER usando WiFi Doméstico, navegue no seu navegador para http://elrs_rx.local/?force=true **OBSERVE O ?force=true EXTRA NA url**
- No Configurator, selecione a opção `WIFI` embaixo de `Flashing Method`.
- Garanta que você completou os passos na seção "Flasheando o Receptor Backpack" acima, então clique em `Build` no ExpressLRS Configurator.
- Pegue o `firmware.bin.gz` construído (NÃO o extraia) e arraste-e-solte-o na seção File Upload da página web. Se você estiver usando um dispositivo baseado em ESP32, o nome do arquivo pode ser `firmware.bin`. Arraste-e-solte-o na seção File Upload da página web.
- Clique em `Update`. Aguarde um pouco (~10s) pelo "Update Success! Rebooting...". O AP deve desaparecer e desconectar automaticamente.

<figure markdown>
![WiFi ESP](../assets/images/backpackwifiESP.png)
<figcaption>WiFi ESP</figcaption>
</figure>

## Passo 2: Fie o Receptor ao Crossbow {#step-2-wire-the-receiver-to-the-crossbow}
O receptor se comunica via UART com o Crossbow, usando o protocolo MAVLink a 115200 baud.
Nós precisamos fiar o pad `tx` no receptor a um dos pinos `rx` no Crossbow:

<figure markdown>
![Diagrama de Fiação do Crossbow](../assets/images/rx-to-crossbow-wiring-diagram-v2.png)
<figcaption>Diagrama de Fiação do Crossbow</figcaption>
</figure>

O Crossbow mini pode se comunicar via MAVLink em `RX3` ou `RX1`, dependendo de qual porta você quer usar:

<figure markdown>
![Portas do Crossbow](../assets/images/crossbow-mini-plug.png)
<figcaption>Portas do Crossbow</figcaption>
</figure>

Se você usar a L-Port no mini, você também obtém uma fonte de +5V e GND para o receptor:

<figure markdown>
![Fiação RX do Crossbow](../assets/images/rx-to-crossbow-wiring.jpg)
<figcaption>Exemplo de Fiação RX do Crossbow</figcaption>
</figure>

## Passo 3: Configure o Crossbow para MAVLink {#step-3-configure-the-crossbow-for-mavlink}
Referencie o respectivo manual do usuário para o seu modelo de Crossbow com o objetivo de mudar a UART para o protocolo MAVLink, a uma taxa de baud de 115200.

Por exemplo, no Crossbow mini, assumindo que você está usando a L-Port:

- Pressione e segure o botão esquerdo para entrar no menu
- Pressione e segure o botão esquerdo até você chegar em `L-Baudrate` e pressione pressionado o botão direito para entrar
- Pressione e segure o botão esquerdo até `115200` estar destacado, e pressione pressionado o botão direito para confirmar
- Pressione e segure o botão esquerdo até `Exit` estar destacado, e pressione pressionado o botão direito para sair
- Pressione e segure o botão esquerdo até você chegar em `Protocol` e pressione pressionado o botão direito para entrar
- Pressione e segure o botão esquerdo até `L:<protocol>` estar destacado, e pressione pressionado o botão direito até ele ler `L:MAVLink`
- Pressione e segure o botão esquerdo até `Exit` estar destacado, e pressione pressionado o botão direito para sair. Faça o mesmo de novo para sair do menu principal.

## Passo 4: Habilite a Telemetria da Backpack no Script LUA do ELRS {#step-4-enable-backpack-telemetry-in-elrs-lua-script}
1. **Acesse o Script LUA:**
      - Ligue o seu transmissor e navegue até o menu System.
      - Execute o script LUA do ELRS.

2. **Navegue até a Seção Backpack:**
      - Role para encontrar a seção "Backpack" dentro do script LUA.
      - Selecione a opção "Telemetry".

3. **Habilite a Telemetria da Backpack:**
      - Defina a opção "Telemetry" para `ESPNOW`.
      - Saia do script.
      - O seu Módulo TX agora está configurado para transmitir telemetria para o receptor Backpack.

      **NOTA:** A telemetria da Backpack é transmitida na banda WiFi de 2.4G, via ESPNOW (isto deve ter um impacto muito limitado em quaisquer sinais LoRa, pois é modulado via OFDM como um hotspot WiFi normal). Cada mensagem de telemetria que o seu transmissor recebe da aeronave será retransmitida via ESPNOW. Você pode querer desabilitar a Telemetria da Backpack para reduzir a sua pegada no piso de ruído de RF quando você não a estiver usando, especialmente se você estiver em algo como um dia de corrida, onde frequentemente há contenção no espectro de RF. Desabilitar a Telemetria da Backpack vai fazer a integração com o Crossbow parar de funcionar.
      
      Para desabilitar a Telemetria da Backpack (faça isto somente se você NÃO estiver usando a integração com o Crossbow):

      - Execute o script LUA do ELRS.
      - Role para encontrar a seção `Backpack` dentro do script LUA.
      - Selecione a opção "Telemetry".
      - Defina a opção "Telemetry" para `Off`.
      - Saia do script.

## Passo 5: Defina a Proporção de Telemetria {#step-5-set-the-telemetry-ratio}
O Crossbow requer atualizações frequentes de coordenadas de GPS com o objetivo de rastrear a aeronave, e para manter o link.

A recomendação é usar uma proporção de telemetria de:

- `1:2` ou `1:4` se você estiver usando uma packet rate baixa como 50Hz ou 100Hz
- `1:2` a `1:8` se você estiver usando uma packet rate mais alta como 250Hz ou acima

Para mudar a proporção de telemetria:

- Execute o script LUA do ELRS.
- Role para encontrar a opção `Telem Ratio`.
- Selecione a proporção como acima.
- Saia do script.

## Confirmando a Operação {#confirming-operation}
Depois de configurado, ligue a sua aeronave equipada com GPS e estabeleça o link entre o seu Transmissor e Receptor ELRS.
Garanta que a telemetria de GPS está sendo recebida no seu handset (vá até o menu `Model` no EdgeTX, e inspecione a página Telemetry para garantir que você está obtendo coordenadas de GPS).

A tela de status do Crossbow agora deve estar mostrando `DLink:100%` e `GPS:` deve refletir o número de satélites adquiridos. Depois que `GPS:` for maior que 6, pressione o botão direito para definir home, conforme o manual do usuário.

## Solução de Problemas {#troubleshooting}
Se você encontrar problemas:

- **Sem Dados de Telemetria / DLink:0%:** Garanta que a opção "Telemetry" está definida como `ESPNOW` na seção Backpack do script LUA e que o firmware está atualizado. Também verifique se a sua Proporção de Telemetria está definida para um valor que seja capaz de fornecer pacotes de telemetria frequentes. Como regra geral, uma proporção em algum lugar entre 1:2 e cerca de 1:16 (dependendo da sua packet rate) vai bastar. Como um passo de solução de problemas, tente 1:2 para garantir que o tracker está obtendo atualizações regulares. Para mais info, veja [Packet Rate e Proporção de Telemetria](https://www.expresslrs.org/quick-start/transmitters/lua-howto/#packet-rate-and-telemetry-ratio) e [Telemetria](https://www.expresslrs.org/quick-start/pre-1stflight/#telemetry)

- **Problemas de Binding:** Verifique se a frase de bind está corretamente definida e corresponde entre a Backpack no seu transmissor e o receptor Backpack. Isto também deve corresponder à frase de bind que você usa para receptores ELRS regulares.

- **Interferência / Alcance Ruim:** O recurso de Telemetria da Backpack usa um link ponto a ponto baseado em WiFi para encaminhar telemetria. O receptor Backpack deve estar dentro de 10m do transmissor ELRS (idealmente 5m ou menos se estiver usando um receptor ELRS) para um bom sinal WiFi. Alguns transmissores e receptores ELRS têm antenas WiFi de Backpack melhores do que outros, então os seus resultados podem variar dependendo do seu hardware. Se você estiver experimentando quedas no link entre o ELRS e o tracker, tente mover os dois mais perto, ou considere usar uma placa dev ESP32 como o receptor.
