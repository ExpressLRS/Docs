---
template: main.html
description: Preso na sua configuração do ExpressLRS? Deixe-nos ajudar você com isso! Aqui estão algumas dicas de solução de problemas para te desimpedir.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Solução de Problemas Geral {#general-troubleshooting}
    
### <span class="custom-heading" data-id="1">Meu RX e TX estão em bind, mas a FC não está respondendo às entradas, e eu só consigo ver 10 Sensores de Telemetria</span> {#my-rx-and-tx-are-bound-but-fc-is-not-responding-to-inputs-and-i-can-only-see-10-telemetry-sensors}

??? Note "Meu RX e TX estão em bind, mas a FC não está respondendo às entradas, e eu só consigo ver 10 Sensores de Telemetria"
    Verifique se você ligou o receptor corretamente e que os fios RX e TX não estão trocados.
    
    Além disso, verifique se você tem a configuração de SerialRX correta. Você pode querer revisitar a página [FC Preparation](receivers/configuring-fc.md#serial-rx-setup) para a configuração da controladora de voo.
    
    Além disso, certifique-se de que a UART onde você conectou o receptor não tem inversão e está no modo full duplex. Você também pode tentar uma UART diferente.

### <span class="custom-heading" data-id="2">Meu RX e TX estão em bind, e estou obtendo mais de 10 Sensores de Telemetria no meu Rádio, mas não estou obtendo entradas de stick</span> {#my-rx-and-tx-are-bound-and-im-getting-more-than-10-telemetry-sensors-on-my-radio-but-im-not-getting-stick-inputs}

??? Note "Meu RX e TX estão em bind, e estou obtendo mais de 10 Sensores de Telemetria no meu Rádio, mas não estou obtendo entradas de stick"
    Isto é devido a um [model mismatch](../software/model-config-match.md) entre o receptor e o Módulo TX. O LED no receptor terá 3 piscadas curtas e depois uma pausa de 1s indicando a incompatibilidade.
    
    Para "corrigir" isto, você pode querer ligar o Model Matching. Por favor, veja [Model Matching](../software/model-config-match.md) para mais notas.
    
    Outra coisa a verificar é se você habilitou a opção **RCVR_INVERT_TX** para o firmware do seu receptor. Esta opção é destinada a FCs que não têm outras UARTs disponíveis (ex.: AIOs) além de um pad SBUS. Veja esta seção para mais detalhes: [Output Inverting](firmware-options.md#output-inverting).
    
    Para os receptores R9mm/mini, certifique-se de que você não habilitou **USE_R9MM_R9MINI_SBUS** na sua opção de firmware. Veja [Output Inverting](firmware-options.md#output-inverting) para o que esta opção faz.

### <span class="custom-heading" data-id="3">Meu RX e TX estão em bind, e estou obtendo entradas de stick, mas só consigo obter 10 Sensores de Telemetria</span> {#my-rx-and-tx-are-bound-and-im-getting-stick-inputs-but-i-can-only-get-10-telemetry-sensors}

??? Note "Meu RX e TX estão em bind, e estou obtendo entradas de stick, mas só consigo obter 10 Sensores de Telemetria"
    Verifique se você tem o Recurso de Telemetria habilitado na sua Configuração de FC.

    Além disso, verifique se o pad RX do receptor está conectado corretamente a um pad TX na FC na mesma UART que o fio TX do receptor.

    Além disso, certifique-se de que você deletou e redescobriu os sensores. É bom aumentar a TLM Ratio para que a aquisição dos sensores seja mais rápida.

    Isto também pode significar que você terá que atualizar o Firmware da sua FC para uma versão mais recente que suporta pelo menos o protocolo CRSFv2.

### <span class="custom-heading" data-id="4">Eu acho que o meu Receptor e Transmissor estão em bind, pois o LED no Receptor está firme. Mas eu não tenho entradas de stick ou RSSI no rádio.</span> {#i-think-my-receiver-and-transmitter-are-bound-as-the-led-on-the-receiver-is-solid-but-i-do-not-have-stick-inputs-or-rssi-on-the-radio}

??? Note "Eu acho que o meu Receptor e Transmissor estão em bind, pois o LED no Receptor está firme. Mas eu não tenho entradas de stick ou RSSI no rádio."
    Você não está em bind. O seu Receptor provavelmente está no modo bootloader.

    * Certifique-se de que você desbridou os pads de boot se você flasheou via passthrough.

    * Desligue o seu Rádio e se o LED ainda estiver firme, mas os pads de boot não estiverem bridged, a UART onde o receptor está está colocando-o no modo bootloader sem intenção. Isto é causado primariamente por resistor de pull-down no pad RX para auxiliar na inversão da linha SBUS. Para verificar se é o caso com a UART, desconecte os fios RX e TX da UART da FC, e ele deve começar a piscar lentamente e então após o intervalo definido (20s - 30s por padrão), ele piscará rápido indicando que está no WiFi Mode. Para "corrigir" o problema, você tem duas opções:

        - Mova o receptor para outra UART livre.
        - Se não houver outra UART, ligue um resistor com um valor entre 300 Ohm e 1k Ohm entre um pad de 3.3v e o pad RX da FC (onde o TX do receptor está conectado).

    * Se, contudo, apesar de dessoldar os fios TX e RX, o LED ainda estiver firme, você provavelmente tem um receptor soft-bricked devido a um flashing WiFi malsucedido como resultado de não deixar o receptor reiniciar normalmente. Siga o [procedimento de unbricking](../quick-start/unbricking.md) para recuperar o receptor.

### <span class="custom-heading" data-id="5">O meu OSD está mostrando LQ 0:0 e RSSI dBm em -130 dBm, mas eu tenho entradas de stick e mais de 10 Sensores de Telemetria</span> {#my-osd-is-showing-lq-00-and-rssi-dbm-at-130-dbm-but-i-have-stick-inputs-and-more-than-10-telemetry-sensors}

??? Note "O meu OSD está mostrando LQ 0:0 e RSSI dBm em -130 dBm, mas eu tenho entradas de stick e mais de 10 Sensores de Telemetria"
    Verifique se você tem o RSSI Channel definido como Aux11 ou Aux12. Se tiver, defina-o como disabled.

    Se ainda não estiver corrigido com isso, verifique se você tem o RSSI ADC habilitado. Se tiver, defina-o como disabled.

### <span class="custom-heading" data-id="6">O meu OSD está mostrando LQ 3:1 às vezes LQ 3:9</span> {#my-osd-is-showing-lq-31-sometimes-lq-39}

??? Note "O meu OSD está mostrando LQ 3:1 às vezes LQ 3:9"
    Mova o seu elemento de LQ do OSD ao redor, pois ele pode estar sendo obstruído por outro elemento ou está muito à direita da pré-visualização.

### <span class="custom-heading" data-id="7">Eu estou obtendo Telemetry Lost/Recovered e está ficando irritante</span> {#i-am-getting-telemetry-lostrecovered-and-is-getting-annoying}

??? Note "Eu estou obtendo Telemetry Lost/Recovered e está ficando irritante"
    Há um punhado de razões pelas quais isto está ocorrendo, e se você tem um handset/rádio mais novo, não deveria acontecer de todo a menos que você esteja voando muito longe usando um receptor sem amplificador para o seu sinal de Telemetria (ex.: os receptores EP).

    - Você está em um X9D(+) ou um QX7 com chips de inversor de qualidade inferior. Veja [esta página](../hardware/x9d-troubleshooting.md) sobre como remediar isto.
    - Você está em uma versão inicial do Happymodel Slim Pro. Veja [esta publicação do FB](https://www.facebook.com/groups/636441730280366/permalink/835603713697499/) para a correção do fabricante.
    - Você está usando um ACCST R9M de 2018, enquanto também está usando um Rádio com taxa de Baud de 400k ou superior. Você vai ter que diminuir a taxa de Baud no seu rádio para 115200 (QX7) ou fazer o mod de Resistor no módulo conforme descrito [aqui](../hardware/inverter-mod.md).
    - O seu módulo está ficando solto dentro da sua caixa, mais comum nos primeiros lotes do Happymodel ES24TX (caixa impressa em 3D branca; embora a preta seja apenas marginalmente melhor tendo 4 pontos de parafuso em vez de 2). Ou você tem que imprimir a sua caixa (procure "expresslrs" no Thingiverse) ou encontrar uma maneira de apertar ou ajustar a caixa com a placa do módulo.
    - Verifique o pino S.Port e a conexão no seu módulo e no compartimento do módulo, e certifique-se de que eles têm uma conexão física sólida. Nos módulos DIY, particularmente o módulo de tamanho completo, o furo/via redondo para o pino chato do conector Molex pode não estar obtendo uma boa conexão devido a solda fria, ou solda insuficiente.


### <span class="custom-heading" data-id="8">Eu preciso plugar a minha FC uma segunda/terceira vez antes de obter um bind. O LED no receptor está fraco quando eu o ligo</span> {#i-need-to-plug-my-fc-a-secondthird-time-before-i-get-a-bind-the-led-on-the-receiver-is-dim-when-i-power-it-up}

??? Note "Eu preciso plugar a minha FC uma segunda/terceira vez antes de obter um bind. O LED no receptor está fraco quando eu o ligo"
    Atualize para o firmware mais recente assim que possível. Um lote de receptores HM chegou ao mercado com Reguladores de Tensão (marcados SDG) que eram insuficientes e não eram capazes de lidar com a maior demanda de corrente durante a inicialização. Para saber mais sobre este problema e a correção, por favor, confira este [PR](https://github.com/ExpressLRS/ExpressLRS/pull/928).

### <span class="custom-heading" data-id="9">O meu Log do Blackbox tem stepping na trace do RC</span> {#my-blackbox-log-has-stepping-on-the-rc-trace}

??? Note "O meu Log do Blackbox tem stepping na trace do RC"
    Certifique-se de que você desabilitou o ADC Filter nas configurações de Hardware do seu Rádio.

## Solução de Problemas do Script Lua {#troubleshooting-the-lua-script}

### <span class="custom-heading" data-id="10">O Script Lua do ExpressLRS está travado em `Loading...`</span> {#expresslrs-lua-script-is-stuck-at-loading}

??? Note "O ExpressLRS Lua Script está preso em `Loading...`"
    Volte ao [Guia de Configuração do Rádio](transmitters/tx-prep.md) e certifique-se de que o seu rádio está preparado para o ExpressLRS.

    Além disso, certifique-se de que o seu módulo foi flasheado com o firmware v3.0. Lua V3 para módulos flasheados com V3.0, Lua V2 para módulos flasheados com v2.x (incluindo alguns módulos recém-saídos de fábrica).

    Para módulos ExpressLRS recém-adquiridos, o flashing via USB é o método de atualização recomendado.

### <span class="custom-heading" data-id="11">O Lua do Betaflight está travado em `Initializing`</span> {#betaflight-lua-is-stuck-at-initializing}

??? Note "O Lua do Betaflight está travado em `Initializing`"
    Aumente a TLM Ratio via script Lua do ExpressLRS para valores como 1:4 ou até mesmo 1:2 e tente novamente o script Lua do Betaflight.

    Além disso, você tem que certificar-se de que está obtendo mais de dez (10) Sensores de Telemetria antes de iniciar o script.

    Veja a [Seção MSP](pre-1stflight.md#msp) para mais informações.

### <span class="custom-heading" data-id="12">Eu não consigo alterar o Switch Mode!</span> {#i-cannot-change-the-switch-mode}

??? Note "Eu não consigo mudar o Switch Mode!"
    Alterar o modo de switch requer que o Módulo TX e o Receptor não estejam conectados um ao outro (sem C no canto superior direito do Script Lua). Desligue o receptor primeiro, altere o Switch Mode a partir do script Lua, e então ligue o receptor. O Switch Mode deve então ser aplicado.

### <span class="custom-heading" data-id="13">Eu não consigo alterar a minha Packet Rate para F1000!</span> {#i-cannot-change-my-packet-rate-to-f1000}

??? Note "Eu não consigo mudar minha Packet Rate para F1000!"
    F1000 requer taxas de baud superiores a 400K. Primeiro atualize a sua configuração de taxa de baud seja no menu Model Setup ou no System Menu -> Hardware, reinicie o seu rádio para garantir que a configuração de taxa de baud foi aplicada e então altere a Packet Rate.

    Note que nem todo handset é capaz de taxas de baud superiores a 400K. Veja o [Guia de Configuração do Rádio](transmitters/tx-prep.md) para os detalhes.

### <span class="custom-heading" data-id="14">Eu não consigo alterar para as Full Resolution Rates!</span> {#i-cannot-change-to-full-resolution-rates}

??? Note "Eu não consigo mudar para Taxas de Resolução Total!"
    Como as Full Resolution Rates exigem Modos de Switch completamente diferentes, você precisa primeiro desconectar o Receptor e o Módulo TX um do outro, da mesma forma que você alteraria os Modos de Switch. Desligue o receptor, altere a Packet Rate para os modos de Full Resolution, selecione o seu esquema de Switch Mode e então ligue o receptor ou a aeronave.

### <span class="custom-heading" data-id="15">O VTX Admin não está funcionando, mas eu consigo alterar os canais de VTX via OSD Menu.</span> {#vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu}

??? Note "O VTX Admin não está funcionando mas eu consigo mudar os canais do VTX via menu OSD."
    Como o VTX Admin depende do MSP que então depende da Telemetria, garanta que você tem a Telemetria habilitada na sua Configuração de FC e que você está obtendo mais de 10 Sensores de Telemetria no seu Rádio (página Model Setup -> Telemetry; Delete e Discover New sensors para atualizar a lista de sensores.)
    Além disso, certifique-se de que a Telem Ratio não está Off.

### <span class="custom-heading" data-id="16">Não há C no canto superior direito, e eu não estou obtendo Telemetria no meu rádio!</span> {#there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio}

??? Note "Não há C no canto superior direito, e eu não estou recebendo Telemetria no meu rádio!"

    Certifique-se de que a Telem Ratio não está definida como `Off`.
    Defina-a como `Std`, ou para qualquer outro valor que não seja `Off`.

### <span class="custom-heading" data-id="17">Na v1.x, eu posso escolher 2W no Lua, mas eu não posso mais fazer isso. O que se passa?</span> {#on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives}

??? Note "Na v1.x, eu posso escolher 2W no Lua, mas eu não consigo mais fazer isso. O que houve?"
    Isto significa que o seu módulo não pode ir tão alto ou tão baixo. Os níveis de potência que você pode selecionar no novo script Lua são baseados nos níveis de potência que o seu módulo suporta.
    Isto também se aplica a outras opções como `Enable Backpack WiFi` ou `BLE Joystick`. Se o seu módulo não suporta nenhum destes recursos, ele não vai aparecer no Script Lua.

## Flashing/Atualização {#flashingupdating}

!!! Attention
    O Guia de Flashing e Atualização de hardware individual pode ser encontrado usando o menu na barra lateral esquerda. Você também pode usar a Barra de Pesquisa no topo da página para chegar ao Guia de Flashing do seu dispositivo mais rápido.

### <span class="custom-heading" data-id="18">Configuração de serial RX inválida detectada</span> {#invalid-serial-rx-configuration-detected}

??? Note "Configuração de serial RX inválida detectada"
    Isto é frequentemente causado por um protocolo Serial RX incorreto (deveria ser CRSF), ou `serialrx_inverted = on` (deveria ser off) ou `serialrx_halfduplex=on` (deveria ser off). A seção **Passthrough Init** do log mostrará qual configuração deve ser corrigida. Veja o [Guia de Preparação de FC](receivers/configuring-fc.md) para as configurações corretas.

### <span class="custom-heading" data-id="19">RX Serial não encontrado !!</span> {#rx-serial-not-found}

??? Note "RX Serial não encontrado !!"
    Certifique-se de que o seu Serial RX na aba Ports do configurador de Firmware da sua FC está definido para a UART correta. Veja o [Guia de Preparação de FC](receivers/configuring-fc.md) para as configurações corretas.

### <span class="custom-heading" data-id="20">CLI Indisponível</span> {#no-cli-available}

??? Note "CLI Indisponível"
    Esta mensagem pode ser vista no Log do ExpressLRS Configurator enquanto usa o método Passthrough e pode ser causada por uma Porta COM ocupada. Certifique-se de que quaisquer outras Apps de Configurator foram fechados e desconecte e reconecte a sua FC ao USB. Você também pode querer usar uma porta USB ou cabo diferente.

    Isto também pode significar que a FC não pode ser detectada pelo script. Isto também pode ser devido à FC estar no modo DFU, o que, para o flashing passthrough, não é necessário.

    Alguns apps estão rodando em segundo plano que podem causar isto. Um deles é o Cura Slicer. Se há tais apps, feche-os primeiro antes de tentar outro Build e Flash.  

    Desconecte e reconecte o USB da FC antes de outra tentativa.

### <span class="custom-heading" data-id="21">10 Retries mas sem Success</span> {#10-retries-but-no-success}

??? Note "10 Retries mas sem Success"
    Isto pode ser devido a várias coisas:

    - Bootloader incorreto está flasheado ou não está flasheado corretamente. Isto acontece principalmente nos receptores R9. Vá confira o [Guia de Flashing de Bootloader](receivers/r9.md#bootloaders).
    - Fiação incorreta. Certifique-se de que o RX no Receptor está conectado a um pad TX na FC e o TX no Receptor está conectado a um pad RX na FC. Além disso, certifique-se de que o receptor está obtendo tensão suficiente (mín 4v5) da FC ou da fonte de tensão. O guia de fiação está [aqui](receivers/wiring-up.md)
    - O Receptor está OFF. Verifique se o LED no receptor está aceso, indicando que ele está energizado e em um estado de funcionamento.
    - A UART tem inversão de hardware. Certifique-se de que a UART à qual você conectou o receptor não é uma UART SBUS que geralmente tem inversão de hardware (mais comum entre as controladoras de voo F4). Há controladoras de voo que requerem que você ponha uma ponte em um par de pads para habilitar ou desabilitar a inversão de Hardware de um pad RX. Você pode simplesmente tentar uma UART diferente.
    - O LED no receptor está FIRME, enquanto o rádio está desligado, o que só pode significar que o pad RX na FC está sendo puxado para LOW, colocando o receptor baseado em ESP (EPs, ES900RX, etc.) no modo Bootloader sem intenção, o que vai impedir operações normais de passthrough. Sinta-se livre para tentar uma UART diferente.

### <span class="custom-heading" data-id="22">Falha ao conectar ao ESP8266: Tempo esgotado aguardando o cabeçalho do pacote.</span> {#failed-to-connect-to-esp8266-timed-out-waiting-for-packet-header}

??? Note "Falha ao conectar ao ESP8266: Tempo esgotado aguardando o cabeçalho do pacote."
    Isto pode ser devido a várias coisas:

    - O Receptor está ligado incorretamente. Por favor, verifique se os fios RX e TX não estão trocados e conectados RX a RX e TX a TX na FC. Revisite o Guia de Fiação do Receptor [aqui](receivers/wiring-up.md).
    - Os pads "boot" do receptor não estão bridged (ou o botão não foi pressionado e segurado durante a ligagem) para o flashing passthrough. Isto é requerido para o flashing Passthrough se o receptor está recém-saído do pacote e tem uma versão de firmware anterior a 1.0.0-RC6.
    - A UART do receptor está colocando-o no modo Bootloader e está interferindo com o flashing passthrough. Mova-o para outra UART.

    Você também pode tentar a atualização via UART usando um Adaptador FTDI (ou uma Ponte USB para UART).

    Por favor, veja o Guia de Flashing para o seu receptor específico usando a Barra Lateral à Esquerda.

### <span class="custom-heading" data-id="23">Eu atualizei via WiFi mas agora o receptor não funciona e tem LED FIRME</span> {#i-updated-via-wifi-but-now-the-receiver-wont-work-and-has-solid-led}

??? Note "Eu atualizei via WiFi mas agora o receptor não funciona e tem LED FIRME"
    Isto é um sinal de que o flashing WiFi não foi concluído corretamente devido a um power-cycle prematuro. Para corrigir isto, você vai ter que bridgear os pads de boot (veja [aqui](receivers/wiring-up.md)) e reflashear usando o método Passthrough (opção **Telemetry** no Betaflight/iNav definida como `OFF`. Isto é importante!) ou usando um adaptador FTDI.

    Este vídeo mostra os passos, embora usando um ambiente de desenvolvimento VSCode, mas o ExpressLRS Configurator funcionará perfeitamente.  

    <iframe width="560" height="315" src="https://www.youtube.com/embed/SShMaLnqZr8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

    Para garantir que o flashing WiFi seja finalizado corretamente, **aguarde até que o LED no receptor pisca lentamente** (indicando que ele está procurando um bind de TX) antes de tirar a energia.

Se você tiver outras perguntas ou preocupações, ou talvez precise de mais ajuda que não é coberta por este Guia, vá até o nosso Canal do Discord ou Grupo do Facebook!

<span style="padding-left:10%; display:inline; text-align:center">[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }</span>
<span style="padding-left:10%; display:inline; text-align:center">[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }</span>

<script src="../../assets/javascripts/admonition-enhancement.js"></script>
