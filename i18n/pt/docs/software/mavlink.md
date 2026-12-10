---
template: main.html
description: Suporte MAVLink Bi-direcional do ExpressLRS
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTA"
    Habilitar o MAVLink força o uso do modo de switch Hybrid ou 16ch/2. O modo de switch Wide não é suportado.
    Habilitar o MAVLink força uma proporção de telemetria de 1:2

## Visão Geral {#overview}

O ExpressLRS fornece suporte completo e bi-direcional a [MAVLink](https://mavlink.io/en/), habilitando tanto o downlink de telemetria MAVLink nativo **quanto** o uplink de controle RC sobre um único link de rádio. Esta integração permite que você use hardware ExpressLRS como uma substituição completa para rádios de telemetria tradicionais, mantendo a funcionalidade de controle RC.

<figure markdown>
![Resumo Mavlink-RC](../assets/images/mavlink_rc_summary.png)
</figure>

### Benefícios Principais {#key-benefits}

- **Link de rádio único e UART** para controle RC e telemetria (nenhum rádio de telemetria separado necessário), e apenas uma UART é necessária na controladora de voo para tanto RC quanto telemetria
- **Melhor alcance** do que rádios de telemetria tradicionais graças aos modos LoRa
- **Remetente teimoso**: ELRS usa o seu sistema de remetente de telemetria teimoso para mensagens MAVLink - este sistema repete pacotes que não foram entregues, mantendo a qualidade de link MAVLink alta em distâncias maiores e/ou com interferência. Isto garante a entrega confiável de mensagens MAVLink, mesmo em situações onde há perda significativa de pacotes
- **Edição completa de parâmetros** e suporte a planejamento de missão
- **Compatível com todo o principal software de GCS** (Mission Planner, QGroundControl, etc.)

## Requisitos de Hardware {#hardware-requirements}

Para começar a usar o MAVLink, você só precisa de um transmissor ELRS baseado em ESP, e um receptor ELRS baseado em ESP. A maioria do hardware ELRS recente é baseada em ESP, e vai ser compatível com MAVLink. Um jeito fácil de verificar é: se o RX/TX tem WiFi, então ele é baseado em ESP. Hardware baseado em STM32 não pode suportar executar o modo MAVLink.

!!! note "NOTA: Desempenho"
    **Recomendação:** Use hardware 2.4GHz ou com capacidade de banda dupla (LR1121) para MAVLink sempre que possível. Se você tiver que usar o hardware 900MHz (SX127X) mais antigo, prepare-se para transferências de dados lentas.

!!! note "NOTA: Módulos TX Internos"
    Se você estiver usando um Módulo TX interno (ex.: um TX16S com ELRS interno), você vai ser obrigado a usar a TX Backpack para conectar ao seu GCS via WiFi (cabo USB entre o TX e o PC não é uma opção para módulos internos). Veja Conectividade WiFi abaixo.

## Flasheando o ELRS para MAVLink {#flashing-elrs-for-mavlink}

Garanta que tanto o seu módulo transmissor, a TX-Backpack embutida (se você estiver usando encaminhamento WiFi), quanto o seu receptor estão atualizados com as versões de lançamento mais recentes:

- Para o firmware principal do ELRS, siga o [Guia de Atualização de Firmware](https://www.expresslrs.org/quick-start/getting-started/) para instruções detalhadas.
- Para a TX-Backpack, siga o [Guia de Firmware da Transmitter Backpack](https://www.expresslrs.org/hardware/backpack/backpack-tx-setup/) para instruções detalhadas.

As versões mínimas para usar este recurso são:
- Firmware do transmissor / receptor: `3.5.0`
- Firmware da TX Backpack: `1.5.0`

## Configurando o TX & RX ELRS para MAVLink {#configuring-elrs-tx-rx-for-mavlink}

1. Ligue tanto o RX quanto o TX, e garanta que eles estão em bind, conectados e se comunicando. No script Lua do ELRS, procure por um C no canto superior direito da tela, o que indica que o Módulo TX e o receptor estão conectados e se comunicando.

1. Defina o protocolo na UART do RX para MAVLink.
    - Para ELRS v3, com o TX e o RX ainda conectados, no script Lua do ELRS, selecione `Other Devices`, selecione o seu receptor, e defina o `serial protocol` para `MAVLink`.
    - Para ELRS v4, este passo pode ser pulado. O protocolo do RX agora é configurado automaticamente ao mudar o modo do TX para MAVLink.
   
1. Desligue o seu receptor; o modo de link não pode ser mudado quando conectado. No menu principal, selecione a opção `Link Mode`. Mude-a de `Normal` para `MAVLink`. Isto configura o Módulo TX para enviar / receber MAVLink.

1. Configure a sua potência habitual, packet rate, etc. A proporção de telemetria vai ser predefinida para 1:2 (e não pode ser mudada enquanto no modo MAVLink).

1. Ligue o seu receptor e verifique se ele está conectado e se comunicando com o transmissor. Como acima, procure pelo C no canto superior direito.

1. Ligue o RX a uma UART livre na sua controladora de voo que seja adequada para TLM + RC. Uma UART com capacidade DMA é recomendada.

## Configuração da controladora de voo {#flight-controller-setup}

=== "ArduPilot"
    Para os passos abaixo, quando uma conexão UART é mencionada, ela vai ser escrita como `SERIALx`. Substitua `x` pelo número da UART que você está usando.

    1. Configure `SERIALx_PROTOCOL=2`, `SERIALx_BAUD=460`, e `RSSI_TYPE=5`
    1. Configure todos os parâmetros `SRx_` ou `MAVx_` correspondentes à porta serial do seu receptor para serem `1`, exceto `ADSB`, `PARAMS`, e `RAW_CTRL` que devem ficar em `0` (caso contrário o yaapu verá apenas alguns sensores e o GCS pode não conseguir conectar)  
    1. Salve os parâmetros e reinicie a controladora de voo

=== "PX4"
    Para os passos abaixo, quando uma conexão UART é mencionada, ela vai ser escrita como `SER_TELx`. Substitua `x` pelo número da UART que você está usando.

    1. Configure SER_TELx_BAUD para `460800 8N1`
    1. Configure o MAVLink com MAV_0_CONFIG para `TELEM2`
    1. Configure a taxa de envio MAVLink com MAV_0_RATE para `9600 B/s`
    1. Salve os parâmetros e reinicie a controladora de voo

=== "INAV"
    Versões lançadas do INAV (da versão 8 em diante) podem usar MAVLink para monitoramento de voo. contudo, dado que o INAV é primariamente uma controladora de voo MSP, funcionalidade e configuração completas via MAVLink não devem ser esperadas.

    Para os passos abaixo, quando uma conexão UART é mencionada, ela vai ser escrita como `UARTx`. Substitua `x` pelo número da UART que você está usando.

    1. Na aba Ports, defina o `Telemetry Protocol` da UARTx para `MAVLink`, e a taxa de baud para `460800`. Tenha certeza de que `RX Serial` está desabilitado.
    1. Na aba Receiver, defina o Receiver type para `SERIAL` e o `Serial Receiver Provider` para `MAVLink`. Deixe inverted & half-duplex `disabled`.
    1. No CLI, digite ```set mavlink_radio_type=ELRS``` para obter os valores corretos de RSSI e LQ no OSD do INAV.
    1. Salve e reinicie a controladora de voo.

=== "Betaflight"

    O Betaflight 2025.12.0-beta e posterior inclui suporte melhorado a MAVLink com controle de fluxo de software (via a mensagem RADIO_STATUS). Você DEVE usar o Betaflight 2025.12.0-beta ou posterior para o MAVLink funcionar com o ELRS.

    Para os passos abaixo, quando uma conexão UART é mencionada, ela vai ser escrita como `UARTx`. Substitua `x` pelo número da UART que você está usando.

    1. Na aba Ports, na linha UARTx, tenha certeza de que `RX Serial` está habilitado, defina o `Telemetry Output` para `MAVLink`, e a taxa de baud para `460800`.
    1. Na aba Receiver, defina o Receiver type para `Serial (via UART)` e o `Serial Receiver Provider` para `MAVLINK`.
    1. Salve e reinicie a controladora de voo.

## Configuração do Handset {#handset-setup}

Depois que a sua controladora de voo e o hardware ExpressLRS forem configurados para MAVLink, você deve ter controle RC da sua aeronave a partir do seu handset. Configure o seu RC e os canais de switch como de costume nas telas de modelo do EdgeTX.

### Telemetria do Handset {#handset-telemetry}

O ELRS converte a telemetria MAVLink para o formato CRSF padrão, que é compreendido pelo EdgeTX. Na página Telemetry no EdgeTX, clique em "Discover new" para ver GPS, estatísticas de bateria, modo de voo, etc.

O script Lua Yaapu não funciona com o ELRS MAVLink na `v3.x.x` mas é suportado na `v4.x.x`.

## Conectando à Ground Control Station {#connecting-to-the-ground-control-station}

Você agora está pronto para conectar o seu software de Ground Control Station (GCS) ao Módulo TX. O ExpressLRS suporta dois métodos de conexão: **Serial (USB)** e **WiFi (UDP)**. Escolha o método que melhor se adequa à sua configuração.

### Visão Geral dos Métodos de Conexão {#connection-methods-overview}

| Método | Caso de Uso | Prós | Contras |
|--------|----------|------|------|
| **Serial (USB)** | Conexão com fio direta | Confiável e fácil de configurar, sem WiFi necessário, funciona em qualquer lugar | Requer cabo USB entre o TX e o PC, o que limita a mobilidade; Não funciona com módulos internos (ex.: módulo TX16S interno ou similar) |
| **WiFi (UDP)** | Conexão sem fio via TX Backpack | Sem cabos, operação de GCS móvel, funciona com módulos internos | Requer TX Backpack, mais configuração necessária, limitado pelo alcance do WiFi |

### Conexão Serial (USB) {#serial-usb-connection}

A conexão serial fornece um link direto e confiável entre o seu GCS e o Módulo TX via cabo USB. Este é o método recomendado para configuração inicial, assumindo que o seu Módulo TX o suporta (não adequado para módulos internos).

### Configuração do Mission Planner (Serial) {#mission-planner-setup-serial}

1. **Conecte o Hardware**:
    - Conecte o seu Módulo TX ao seu computador via cabo USB
    - Garanta que o Módulo TX está ligado e em bind ao seu receptor
    - Ligue a sua aeronave para que o TX e o RX estejam ligados

1. **Configure a Conexão**:
    - Inicie o Mission Planner
    - No painel de conexão no canto superior direito, clique no menu suspenso ao lado de "Connect"
    - Selecione a porta COM correspondente ao seu Módulo TX

1. **Defina a Taxa de Baud**:
    - Selecione `460800` do menu suspenso de taxa de baud
    - Esta é a taxa de baud fixa para o MAVLink do ExpressLRS

1. **Conecte**:
    - Clique no botão **Connect**
    - O Mission Planner deve conectar e começar a receber telemetria
    - O HUD deve exibir dados de voo, posição de GPS, voltagem da bateria, etc.

### Configuração do QGroundControl (Serial) {#qgroundcontrol-setup-serial}

Se você estiver no Windows, o QGroundControl requer um build diário recente para suportar as configurações USB DTR necessárias para hardware ExpressLRS.

1. **Baixe e Instale**:
    - Baixe o build diário mais recente de [QGroundControl Daily Builds](https://docs.qgroundcontrol.com/master/en/qgc-user-guide/releases/daily_builds.html)
    - Instale e inicie o QGroundControl

1. **Desabilite o Auto-Connect**:
    - Clique no **ícone Q** (Application Settings) no canto superior esquerdo
    - Selecione **Comm Links** na barra lateral
    - **Desligue todos os toggles de auto-connect** no topo da página
    - Isto previne que o QGC conecte com as configurações USB erradas

1. **Crie uma Nova Conexão**:
    - Clique no botão **Add** (parte de baixo da tela) para criar um novo comm link
    - Dê a ele um nome descritivo como "ExpressLRS TX Module"

1. **Configure o Link Serial**:
    - Defina o **Type** para `Serial`
    - Conecte o seu Módulo TX via USB
    - Selecione a sua **porta COM/Serial** do menu suspenso:
        - **Windows**: número da porta COM (ex.: COM3, COM5)
        - **Linux**: `/dev/ttyUSB0` ou `/dev/ttyACM0`
        - **macOS**: `/dev/cu.usbserial-*`
    - Defina o **Baud Rate** para `460800`

1. **Configure o DTR (Passo Crítico)**:
    - Clique em **Advanced Settings** para expandir opções adicionais
    - Configure baseado no seu sistema operacional:
        - **Windows**: ✅ Marque a caixa de seleção `Force DTR Low`
        - **Linux**: ⬜ Deixe a caixa de seleção `Force DTR Low` **desmarcada**
        - **macOS**: ⬜ Deixe a caixa de seleção `Force DTR Low` **desmarcada**

    !!! danger "Usuários Windows: O DTR DEVE Estar Baixo"
        No Windows, você **deve** habilitar "Force DTR Low" ou a conexão vai falhar e o seu Módulo TX vai reiniciar / travar. Isto é devido à forma como o Windows lida com os sinais de controle de porta serial com hardware ESP32. Esta configuração é uma adição recente ao QGC, razão pela qual os builds diários são sugeridos.

1. **Salve e Conecte**:
    - Clique em **OK** para salvar o comm link
    - Selecione o seu novo comm link do menu suspenso
    - Clique em **Connect**
    - O QGroundControl deve conectar e exibir a telemetria do veículo

## Conectividade WiFi {#wifi-connectivity}

Para Módulos TX que têm uma Backpack na placa, os dados MAVLink podem ser enviados / recebidos via WiFi a um PC ou tablet etc. que esteja rodando o software de GCS. Isto fornece uma solução sem cabos no seu handset, pois remove a necessidade de um cabo USB entre o TX e o dispositivo GCS.

### Uma Nota sobre os Modos de Rede WiFi {#a-note-on-wifi-network-modes}

A Backpack suporta dois modos WiFi:

- **Modo Access Point (AP)**: Cria a sua própria rede WiFi com SSID `ExpressLRS TX Backpack XXXXXX`
    - Melhor para uso em campo onde nenhuma rede WiFi existente está disponível
    - Alcance limitado (tipicamente 5-10m dependendo do ambiente)
    - Conexão WiFi direta entre o dispositivo GCS e a TX Backpack

- **Modo WiFi Doméstico (STA)**: Conecta à sua rede WiFi doméstica
    - Melhor para uso em bancada e indoor
    - Usa a sua infraestrutura WiFi doméstica existente para alcance estendido
    - O GCS e a Backpack devem estar na mesma rede

### Configurando o Encaminhamento WiFi para MAVLink {#setup-wifi-forwarding-for-mavlink}

1. Garanta que a TX Backpack está rodando a versão `1.5.0` ou posterior

1. No script Lua do ELRS, selecione `Backpack`, role até a opção `Telemetry`, e mude o valor para `WiFi`

    !!! danger "Atenção!"
        NÃO coloque manualmente a TX Backpack no modo WiFi via `WiFi Connectivity -> Enable Backpack WiFi`. Não está nos passos acima por uma razão.  
        
        Quando você define `Telemetry` para o modo `WiFi` no script Lua do ELRS, a Backpack automaticamente:
        
        - Inicia o modo WiFi
        - Configura o serviço WiFi para encaminhamento MAVLink
        - Configura as portas UDP corretamente
        
        Habilitar o WiFi manualmente coloca a Backpack no modo de atualização de firmware, não no modo MAVLink!

1. Se você NÃO estiver usando WiFi Doméstico na Backpack, um novo ponto de acesso WiFi vai estar disponível para conectar:
    - Formato de SSID: `ExpressLRS TX Backpack XXXXXX` (onde `XXXXXX` é parte do UID do seu módulo)
    - Senha WiFi: `expresslrs`
    - A Backpack vai usar o IP `10.0.0.1` no modo AP
    
    Alternativamente, se você ESTIVER usando WiFi Doméstico na Backpack, a Backpack vai iniciar o WiFi automaticamente e conectar ao seu roteador.

1. Conecte o seu PC ou tablet à rede WiFi da Backpack (ou à mesma rede doméstica)

1. Ligue a aeronave para que o TX e o RX tenham um link ativo

1. Tenha certeza de que nenhum firewall está bloqueando tráfego UDP (ex.: Linux: desabilite `ufw`, Android: selecione "use network as is")

1. Configure o seu software de GCS:

### Configuração do Mission Planner (UDP) {#mission-planner-setup-udp}

1. **Conecte ao WiFi da Backpack**:
    - Conecte o seu computador à rede WiFi da TX Backpack
    - SSID: `ExpressLRS TX Backpack XXXXXX` (onde XXXXXX é parte do seu UID)
    - Senha: `expresslrs`
    - Ou conecte à sua rede doméstica se estiver usando o modo STA

1. **Configure a Conexão UDP**:
    - Inicie o Mission Planner
    - No painel de conexão no canto superior direito, clique no menu suspenso e selecione **UDP**
    - Clique no botão **Connect**
    - Uma caixa de diálogo vai aparecer pedindo o número da porta

1. **Defina a Porta**:
    - Digite `14550` (a porta UDP padrão do MAVLink)
    - Clique em **OK**

### Configuração do QGroundControl (UDP) {#qgroundcontrol-setup-udp}

1. **Conecte ao WiFi da Backpack**:
    - Conecte o seu dispositivo à rede WiFi da TX Backpack
    - SSID: `ExpressLRS TX Backpack XXXXXX`
    - Senha: `expresslrs`
    - Ou conecte à sua rede doméstica se estiver usando o modo STA

1. **Habilite o Auto-Connect**:
    - Abra o QGroundControl
    - Clique no **ícone Q** (Application Settings)
    - Selecione **Comm Links**
    - Ligue o toggle de auto-connect para UDP (ele deve estar ligado por padrão a menos que você o tenha desabilitado)
    - O QGroundControl deve conectar automaticamente e receber telemetria assim que a sua Backpack começar a enviá-la

## Práticas Recomendadas e Dicas {#best-practices-and-tips}

### Escolhendo as Packet Rates {#choosing-packet-rates}

Para MAVLink, packet rates mais altas fornecem melhores velocidades de dados de telemetria.

Configurações sugeridas:

- **2.4GHz**: As melhores velocidades serão alcançadas com a packet rate F1000. Recomendamos que você use F1000 ou 333Hz Full para o download inicial de parâmetros e quaisquer uploads de missão. Quando você estiver pronto para voar, mude para 333Hz Full (ou 250Hz etc.) para alcance mais longo com taxas de dados mais lentas.
- **Banda Dupla**: As melhores velocidades serão alcançadas com a packet rate K1000. Recomendamos que você use K1000 para o download inicial de parâmetros e quaisquer uploads de missão. Quando você estiver pronto para voar, mude para 200Hz Full (se você quiser uma banda de 900MHz) para alcance mais longo com taxas de dados mais lentas. Alternativamente, mude para 333Hz Full (se você quiser uma banda de 2.4GHz).
- **Banda única 900MHz**: As packet rates legacy de 900MHz NÃO são recomendadas. Se você insistir em usar estas taxas / hardware, sugerimos que você use a packet rate máxima de 200Hz.

### Throughput por Modo RF {#throughput-per-rf-mode}

As tabelas abaixo dão a capacidade estimada de dados MAVLink para cada packet rate, usando os nomes de packet rate como eles aparecem no script Lua do ELRS. Taxas mais altas e os modos *Full* (que usam o pacote over-the-air maior de 13 bytes) transportam mais dados MAVLink.

A coluna **Uplink (TX→RX)** assume que os canais RC também estão sendo enviados (o caso normal), onde o MAVLink compartilha o uplink com os pacotes RC. A coluna **Uplink (no RC)** é a taxa mais alta disponível quando executando standalone sem handset/RC, de modo que o uplink completo está disponível para o MAVLink.

#### 2.4GHz {#24ghz}

| Packet Rate | RX Sensitivity | OTA Packet | Downlink (RX→TX) | Downlink (Gemini)[^gemini] | Uplink (TX→RX) | Uplink (no RC) | Chip sets      |
|-------------|:--------------:|:----------:|:----------------:|:--------------------------:|:--------------:|:--------------:|----------------|
| 50Hz        |   -115 dBm     |    8 B     |    ~110 B/s      |         ~225 B/s           |    ~60 B/s     |    ~120 B/s    | SX128x, LR1121 |
| 100Hz Full  |   -112 dBm     |   13 B     |    ~435 B/s      |         ~870 B/s           |   ~220 B/s     |    ~445 B/s    | SX128x, LR1121 |
| 150Hz       |   -112 dBm     |    8 B     |    ~350 B/s      |         ~700 B/s           |   ~180 B/s     |    ~360 B/s    | SX128x, LR1121 |
| 250Hz       |   -108 dBm     |    8 B     |    ~590 B/s      |        ~1175 B/s           |   ~300 B/s     |    ~595 B/s    | SX128x, LR1121 |
| 333Hz Full  |   -105 dBm     |   13 B     |   ~1470 B/s      |        ~2935 B/s           |   ~735 B/s     |   ~1475 B/s    | SX128x, LR1121 |
| 500Hz       |   -105 dBm     |    8 B     |   ~1185 B/s      |        ~2370 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x, LR1121 |
| F500        |   -104 dBm     |    8 B     |   ~1185 B/s      |        ~2370 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x         |
| F1000       |   -104 dBm     |    8 B     |   ~2375 B/s      |        ~4755 B/s           |  ~1190 B/s     |   ~2385 B/s    | SX128x         |
| D250        |   -104 dBm     |    8 B     |    ~595 B/s      |        ~1190 B/s           |   ~300 B/s     |    ~595 B/s    | SX128x         |
| D500        |   -104 dBm     |    8 B     |   ~1190 B/s      |        ~2375 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x         |
| K1000       |   -103 dBm     |    8 B     |   ~2375 B/s      |        ~4755 B/s           |  ~1190 B/s     |   ~2385 B/s    | LR1121         |
| DK500       |   -103 dBm     |    8 B     |   ~1190 B/s      |        ~2375 B/s           |   ~595 B/s     |   ~1190 B/s    | LR1121         |
| DK250       |   -103 dBm     |    8 B     |    ~595 B/s      |        ~1190 B/s           |   ~300 B/s     |    ~595 B/s    | LR1121         |

#### 900MHz {#900mhz}

| Packet Rate | RX Sensitivity | OTA Packet | Downlink (RX→TX) | Downlink (Gemini)[^gemini] | Uplink (TX→RX) | Uplink (no RC) | Chip sets      |
|-------------|:--------------:|:----------:|:----------------:|:--------------------------:|:--------------:|:--------------:|----------------|
| 25Hz        |   -123 dBm     |    8 B     |     ~50 B/s      |         ~105 B/s           |    ~30 B/s     |     ~60 B/s    | SX127x, LR1121 |
| 50Hz        |   -120 dBm     |    8 B     |    ~110 B/s      |         ~225 B/s           |    ~60 B/s     |    ~120 B/s    | SX127x, LR1121 |
| D50Hz       |   -112 dBm     |    8 B     |    ~115 B/s      |         ~235 B/s           |    ~60 B/s     |    ~120 B/s    | SX127x, LR1121 |
| 100Hz       |   -117 dBm     |    8 B     |    ~230 B/s      |         ~460 B/s           |   ~120 B/s     |    ~240 B/s    | SX127x, LR1121 |
| 100Hz Full  |   -112 dBm     |   13 B     |    ~435 B/s      |         ~870 B/s           |   ~220 B/s     |    ~445 B/s    | SX127x, LR1121 |
| 200Hz       |   -112 dBm     |    8 B     |    ~470 B/s      |         ~940 B/s           |   ~240 B/s     |    ~475 B/s    | SX127x, LR1121 |
| 200Hz Full  |   -111 dBm     |   13 B     |    ~880 B/s      |        ~1760 B/s           |   ~445 B/s     |    ~885 B/s    | LR1121         |
| 250Hz       |   -111 dBm     |    8 B     |    ~590 B/s      |        ~1175 B/s           |   ~300 B/s     |    ~595 B/s    | LR1121         |
| K1000 Full  |   -101 dBm     |   13 B     |   ~4420 B/s      |        ~8845 B/s           |  ~2215 B/s     |   ~4430 B/s    | LR1121         |

#### Banda Dupla (LR1121) {#dual-band-lr1121}

A banda dupla sempre executa Gemini (um rádio por banda), então os números de downlink abaixo já incluem a duplicação.

| Packet Rate | RX Sensitivity | OTA Packet | Downlink (RX→TX) | Uplink (TX→RX) | Uplink (no RC) | Chip sets      |
|-------------|:--------------:|:----------:|:----------------:|:--------------:|:--------------:|----------------|
| 100Hz Full  |   -112 dBm     |   13 B     |    ~870 B/s      |   ~220 B/s     |    ~445 B/s    | LR1121 (dual)  |
| 150Hz       |   -112 dBm     |    8 B     |    ~700 B/s      |   ~180 B/s     |    ~360 B/s    | LR1121 (dual)  |

??? info "Como estes números são calculados"
    O modo MAVLink força uma proporção de telemetria de 1:2, então metade de todos os slots de pacote são o downlink (telemetria) e metade é o uplink. No uplink, os pacotes de dados MAVLink alternam com os pacotes de canais RC, e os dados de uplink só são confirmados nos pacotes de telemetria — então o uplink recebe aproximadamente um quarto dos slots enquanto o downlink recebe metade.

    Por modo, com a packet rate efetiva `F = 1e6 / (interval_us × numOfSends)`, payload OTA `P` = 5 bytes (pacote de 8 bytes) ou 10 bytes (pacote *Full* de 13 bytes), e burst de telemetria `B = TLMBurstMaxForRateRatio(1e6/interval_us, 2)`:

    ```
    U(P)  = 62 / ceil(64 / P)                     # 2-byte message header + partial-chunk framing
    P_dl  = ((P - 4) + B·P) / (B + 1)             # one LinkStats frame (4 B) per B data frames

    Downlink [B/s]       = (F / 2) · U(P) · (P_dl / P)
    Downlink (Gemini)    = 2 · Downlink        # two radios send different halves
    Uplink [B/s]         = (F / 4) · U(P)     # shared with RC channel packets
    Uplink (no RC) [B/s] = (F / 2) · U(P)     # standalone, full uplink available
    ```

    A confirmação é o único bit `stubbornAck` transportado no cabeçalho de cada pacote (sem bytes extras).

[^gemini]: Taxa de downlink em hardware de rádio duplo executando o modo **Gemini** (requer dois rádios da mesma banda e o modo de antena Gemini). Os dois rádios enviam metades diferentes do fluxo de telemetria em vez de cópias redundantes, dobrando o downlink. O uplink não é afetado. Os modos de banda dupla sempre executam Gemini, então os seus números de downlink já incluem isto.

## Recursos Avançados {#advanced-features}

### IDs de Sistema MAVLink (Opcional) {#mavlink-system-ids-optional}

O MAVLink usa IDs de Sistema (SysID) para identificar diferentes dispositivos na rede. O ExpressLRS permite que você configure estes IDs para corresponder à sua configuração:

- **Source SysID**: O ID de Sistema que o receptor ExpressLRS usa quando atuando como um GCS (Ground Control Station). O padrão é `255`, que é o ID de GCS padrão.
- **Target SysID**: O ID de Sistema da sua controladora de voo/veículo. O padrão é `1`, que é o ID de veículo padrão.

    !!! info "Quando Mudar os IDs de Sistema"
        Na maioria dos casos, os valores padrão (Source: 255, Target: 1) funcionam perfeitamente. Você pode precisar mudar estes se:
        
        - Você tem múltiplos veículos na mesma rede MAVLink
        - A sua controladora de voo usa um ID de Sistema não padrão
        - Você está integrando com outros dispositivos MAVLink (computadores companheiros, gimbals, etc.)

**Para configurar os IDs de Sistema:**

1. Defina o receptor para o modo MAVLink (como descrito acima)
1. Ligue o TX e o RX para que eles estejam ligados (LED firme no RX)
1. Abra o script Lua do ELRS, navegue até `Other Devices` e selecione o seu receptor
1. Defina o `Target SysID` para corresponder ao ID de Sistema do seu veículo (tipicamente `1`)
1. Defina o `Source SysID` para o seu ID de Sistema de GCS preferido (tipicamente `255`)
1. Salve e reinicie

O receptor agora vai usar estes IDs para toda a comunicação MAVLink, garantindo o roteamento adequado de mensagens em redes MAVLink complexas.

### Modo de Rádio de Telemetria Standalone {#standalone-telemetry-radio-mode}

Módulos TX ExpressLRS podem ser usados como rádios de telemetria standalone, similares aos rádios SiK tradicionais, **sem requerer uma conexão a um handset**. Este modo é útil para:

- Voos de longo alcance de asa fixa onde você só precisa de telemetria (controle RC separado)
- Testes de bancada e configuração
- Missões autônomas onde o controle RC não é necessário

### Como Usar o Modo Standalone {#how-to-use-standalone-mode}

1. Antes de usar o Módulo TX standalone, você vai precisar configurar a packet rate, potência de RF, etc. usando um handset e o script Lua do ELRS. Você também pode definir a opção `Link Mode` para `MAVLink` se quiser, embora isto não seja estritamente necessário, pois o TX vai detectar o MAVLink e mudar esta configuração automaticamente.

    !!! danger "IMPORTANTE!"
        Tenha certeza de que você está usando o Model ID 0 no EdgeTX quando você fizer esta configuração. O ELRS usa as configurações que estão associadas ao Model ID 0 quando nenhum handset está conectado.

1. Conecte o Módulo TX ao seu computador via USB (nenhum handset necessário)

1. Ligue a sua aeronave com o receptor

1. Configure o seu software de GCS (Mission Planner, QGroundControl, etc.) para usar a porta COM do Módulo TX a `460800` baud

1. Clique em connect no seu GCS. O Módulo TX vai **detectar automaticamente** os pacotes MAVLink do seu software de GCS e iniciar o link

    - O módulo monitora a conexão USB em busca de tráfego MAVLink entrante
    - Quando os pacotes MAVLink são detectados, ele inicia automaticamente o link de rádio

1. O módulo agora funciona como um rádio de telemetria bi-direcional, encaminhando MAVLink entre o seu GCS e a aeronave

### Estatísticas MAVLink da TX Backpack {#tx-backpack-mavlink-statistics}

Ao usar o encaminhamento WiFi através da TX Backpack, a Backpack rastreia estatísticas adicionais e as exibe na WebUI da Backpack, na aba MAVLink (vá para `http://10.0.0.1`, ou `http://elrs_txbp.local/` se estiver usando WiFi doméstico).

- **Pacotes de downlink**: Contagem de mensagens MAVLink da aeronave ao GCS
- **Pacotes de uplink**: Contagem de mensagens MAVLink do GCS à aeronave    
- **Pacotes descartados**: Número de mensagens com lacunas de número de sequência (indica problemas no link de RF)
- **Estouros de buffer**: Número de vezes que o buffer de 16 mensagens encheu (indica telemetria demais para a largura de banda disponível)

Estas estatísticas ajudam a diagnosticar problemas de desempenho.
