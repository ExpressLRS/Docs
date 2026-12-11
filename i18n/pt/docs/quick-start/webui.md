---
template: main.html
description: A Web UI do ExpressLRS é parte essencial do ecossistema ExpressLRS. Atualizações via WiFi e configurações podem ser feitas através dela.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Como chegar à Web UI {#how-to-get-to-the-web-ui}
=== "Receivers"
   
    1. Coloque seu receptor no modo WiFi.

        === "Auto WiFi On"

            1. Certifique-se de que seu rádio com o módulo TX esteja desligado.

            2. Reinicie a alimentação do seu receptor (desligue e ligue novamente). O LED do receptor deve piscar lentamente como mostrado abaixo.  
        
                <figure markdown>
                ![RX aguardando](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
                </figure>

                ??? warning "O LED do receptor não está piscando! (clique/toque para expandir)"
                    Se ele tiver uma luz de LED sólida, pode estar no modo bootloader se você acabou de fazer a ligação. [Refaça a ligação](../quick-start/receivers/wiring-up.md) do seu receptor para uma UART diferente. Se você já tentou atualizá-lo antes, ele pode estar soft-brickado. Siga o procedimento de [Unbricking](../quick-start/unbricking.md) para colocá-lo de volta em condição normal de funcionamento.

            3. Aguarde cerca de 60 segundos ou até que o LED do receptor pisque rapidamente ou alterne entre verde e amarelo, indicando que ele está agora no modo WiFi.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Receptor baseado em ESP8285 com LED monocromático</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Receptor baseado em ESP32 com LED RGB</figcaption>
                </figure>


        === "via Lua Script"
            1. Certifique-se de que o receptor e o módulo TX estejam sincronizados e com bind feito. Os indicadores de RSSI na tela inicial do seu rádio devem estar visíveis e o LED do receptor deve estar sólido como mostrado.

                <figure markdown>
                ![RX com bind](../assets/images/LED_ON.gif)
                </figure>

            2. Pressione a tecla ++"SYS"++ no seu rádio.
                - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
                - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.
            3. Você está agora no menu Tools, onde os scripts Lua são encontrados. Role para baixo e selecione o script Lua `ExpressLRS`.

                <figure markdown>
                ![Lua Script]
                </figure>

                - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](./transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.
            4. Pressione ++enter++ para carregá-lo.

                <figure markdown >
                ![Lua Running]
                </figure> 

                - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](./transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.
                - deve haver um C no canto superior direito do script Lua indicando que o módulo TX e o receptor estão conectados.
            5. Role para baixo e selecione `Wifi Connectivity` e pressione ++enter++.
            6. Selecione `Enable RX WiFi` e pressione ++enter++.

                <figure markdown>
                ![Lua WiFi RX]
                </figure>

            7. A tela `WiFi Running` aparecerá brevemente. Seu receptor está agora no modo WiFi, indicado pelo LED piscando rapidamente.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Receptor baseado em ESP8285 com LED monocromático</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Receptor baseado em ESP32 com LED RGB</figcaption>
                </figure>

                !!! info "Nota"
                    É normal que o receptor se desconecte do módulo TX quando ele está no modo WiFi. Você ouvirá seu rádio anunciar "Telemetry Lost" se você tiver o pacote de sons no cartão SD do seu rádio.


        === "via Button"
            1. Se o seu receptor for equipado com um botão de boot, você pode usá-lo para colocar o receptor no modo WiFi.  
                - Localize o botão de boot no seu receptor:

            	<figure markdown>
            	![betafpv SuperD](../assets/images/BetaFPVSuperD.png)
            	<figcaption>Exemplo de receptor com botão de boot</figcaption>
            	</figure>
			
            2. Pressione e segure o botão de boot no receptor por 5 segundos. O LED deve começar a piscar rapidamente, indicando que o receptor está no modo WiFi.

                <figure markdown>
                ![RX WiFi](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Receptor baseado em ESP8285 com LED monocromático</figcaption>
                </figure>

                <figure markdown>
                ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Receptor baseado em ESP32 com LED RGB</figcaption>
                </figure>
				
    4. Procure pelo ponto de acesso `ExpressLRS RX`.  
        ![Ponto de acesso WiFi](../assets/images/WifiHotspot.png){ align=right }

        - Se o seu receptor foi previamente flasheado com o SSID e a senha do seu WiFi doméstico, e ele consegue conectar a essa rede WiFi, então o ponto de acesso não aparecerá.
        - `expresslrs` é a senha para este ponto de acesso.

        <br clear="right" />

    3. Carregue a Web UI no seu navegador usando estes endereços:
        - http://10.0.0.1/ - Se você conectou ao ponto de acesso `ExpressLRS RX`

            !!! Note
                Este endereço IP também é frequentemente usado por alguns roteadores. Computadores com conexão ethernet aos seus roteadores vão encontrar que esta página não carrega a Web UI do ExpressLRS e em vez disso carrega os painéis de configuração do roteador ou do modem do seu provedor de internet.

                Recomendamos desconectar-se da rede primeiro ou tentar um dispositivo diferente, por exemplo, smartphone ou tablet.

            !!! Note
                Em alguns dispositivos, uma solicitação de login de rede pode aparecer. Clicar nisso frequentemente mostrará uma versão incompleta da webui que não se comportará como esperado. Por favor, navegue até http://10.0.0.1/ manualmente no seu navegador.

        - http://elrs_rx.local - Se você definiu previamente o SSID e a senha do seu WiFi doméstico no seu receptor quando o flasheou.

            !!! Note
                Se o seu navegador não conseguir resolver este endereço, é provável que o MDNS não esteja configurado e funcionando no seu computador ou rede.

            ??? tip "Use o endereço IP em vez disso! (clique/toque para expandir)"
                === "The `arp` Command"

                    1. Abra uma janela do Prompt de Comando no seu computador.
                    2. Execute o comando `arp -a`, que listará todos os dispositivos na rede.
                    3. Tente cada um dos endereços IP marcados como `Dynamic` como uma URL no seu navegador até chegar à Web UI do ExpressLRS.

                === "Router DHCP List"
                    1. Faça login no painel do seu roteador.
                    2. Verifique a lista DHCP e procure pelo dispositivo "elrs".
                    3. Anote o endereço IP fornecido pelo seu roteador.
                    4. Use este endereço IP no seu navegador como a URL.
    
=== "TX Modules"

    1. Coloque o seu módulo no modo wifi.

        === "via ExpressLRS Lua Script" 

            1. Pressione a tecla ++"SYS"++ no seu rádio.
                - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
                - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.
            2. Você está agora no menu Tools, onde os scripts Lua são encontrados. Role para baixo e selecione o script Lua `ExpressLRS`.

                <figure markdown>
                ![Lua Script]
                </figure>

                - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](./transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.
            3. Pressione ++enter++ para carregá-lo.

                <figure markdown >
                ![Lua Running]
                </figure> 

                - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](./transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.
            4. Role para baixo e selecione `Wifi Connectivity` e pressione ++enter++.
            5. Selecione `Enable WiFi` e pressione ++enter++.

                <figure markdown>
                ![Lua WiFi]
                </figure>

            6. A tela `WiFi Running` aparecerá. Seu módulo TX está agora no modo WiFi.
                - Se o script parou e está mostrando um erro de sintaxe (Syntax Error), não se preocupe. O módulo ainda está no modo WiFi. O erro de sintaxe pode ser porque você está usando um rádio mais antigo, um firmware EdgeTX/OpenTX mais antigo ou ambos. Também pode ser devido ao fato de o seu módulo TX estar em uma versão de firmware anterior e você estar usando um script Lua mais recente.

        === "External Module detached from Radio"

            1. Com o seu módulo TX desconectado do compartimento de módulos do seu rádio, ligue-o através de uma fonte de alimentação externa (2S) ou conectando um cabo USB na sua porta USB.
            2. Deixe-o ligado por 60s e o LED RGB mudará para um padrão de LED verde respirando, indicando que ele está agora no modo WiFi.
                - Módulos TX com tela OLED também mostrarão uma mensagem referente ao modo WiFi.

    2. Procure pelo ponto de acesso `ExpressLRS TX`.  
        ![Ponto de acesso WiFi](../assets/images/WifiHotspotTX.png){ align=right }

        - Se o seu módulo TX foi previamente flasheado com o SSID e a senha do seu WiFi doméstico, e ele consegue conectar a essa rede WiFi, então o ponto de acesso não aparecerá.
        - `expresslrs` é a senha para este ponto de acesso.

        <br clear="right" />

    3. Carregue a Web UI no seu navegador usando estes endereços:
        - http://10.0.0.1/ - Se você conectou ao ponto de acesso `ExpressLRS TX`

            !!! Note
                Este endereço IP também é frequentemente usado por alguns roteadores. Computadores com conexão ethernet aos seus roteadores vão encontrar que esta página não carrega a Web UI do ExpressLRS e em vez disso carrega os painéis de configuração do roteador ou do modem do seu provedor de internet.

                Recomendamos desconectar-se da rede primeiro ou tentar um dispositivo diferente, por exemplo, smartphone ou tablet.

            !!! Note
                Em alguns dispositivos, uma solicitação de login de rede pode aparecer. Clicar nisso frequentemente mostrará uma versão incompleta da webui que não se comportará como esperado. Por favor, navegue até http://10.0.0.1/ manualmente no seu navegador.

        - http://elrs_tx.local - Se você definiu previamente o SSID e a senha do seu WiFi doméstico no seu módulo TX quando o flasheou.

            !!! Note
                Se o seu navegador não conseguir resolver este endereço, é provável que o MDNS não esteja configurado e funcionando no seu computador ou rede.

            ??? tip "Use o endereço IP em vez disso! (clique/toque para expandir)"
                === "The `arp` Command"

                    1. Abra uma janela do Prompt de Comando no seu computador.
                    2. Execute o comando `arp -a`, que listará todos os dispositivos na rede.
                    3. Tente cada um dos endereços IP marcados como `Dynamic` como uma URL no seu navegador até chegar à Web UI do ExpressLRS.

                === "Router DHCP List"
                    1. Faça login no painel do seu roteador.
                    2. Verifique a lista DHCP e procure pelo dispositivo "elrs".
                    3. Anote o endereço IP fornecido pelo seu roteador.
                    4. Use este endereço IP no seu navegador como a URL.

## A Web UI do ExpressLRS Explicada {#the-expresslrs-web-ui-explained}

A Web UI do ExpressLRS é parte essencial do ecossistema ExpressLRS. Nas versões anteriores do projeto, o seu uso principal é para atualizar o firmware do ExpressLRS e para logging ou debugging (em hardware selecionado).

O ExpressLRS 3.0 expandiu ainda mais as capacidades da Web UI do ExpressLRS. Os usuários são capazes de alterar parâmetros de firmware, incluindo a Binding Phrase, o protocolo do receptor, o Regulatory Domain (em dispositivos 900MHz) e mais.

O ExpressLRS 4.0 melhora isso com um novo layout que permite mostrar mais seções ou páginas aos usuários, incluindo a página Hardware Layout, anteriormente oculta.

=== "ExpressLRS 4.0+ Web UI"
    ## ExpressLRS 4.0 Web UI {#expresslrs-40-web-ui}

    O ExpressLRS 4.0 trouxe mudanças em como a Web UI do ExpressLRS é apresentada, junto com algumas atualizações de qualidade de vida. O layout mudou, favorecendo um menu de navegação vertical para mostrar muito mais, incluindo acesso a páginas e opções anteriormente "ocultas".

    ### Aba Information {#information-tab}
    Esta aba mostrará as informações básicas sobre o dispositivo, incluindo nome do hardware, versão do firmware, hash de commit do GitHub, chip de rádio, Regulatory Domain, Binding UID e quaisquer opções que foram alteradas das configurações padrão ou flasheadas.

    <figure markdown>
    ![Aba Information](../assets/images/webui/information.png)
    </figure>

    ### Aba Binding {#binding-tab}

    Use esta aba para atualizar a Binding Phrase ou o UID no seu dispositivo ExpressLRS. Dispositivos com a mesma Binding Phrase, e consequentemente, o mesmo UID são bindados juntos e devem conectar e sincronizar quando ligados.

    Receptores tradicionalmente bindados receberão os quatro últimos números do UID do TX, e aparecerão nesta aba também.

    Por padrão, o MAC do hardware é usado para determinar o UID.

    <figure markdown>
    ![Aba Binding do RX](../assets/images/webui/bindingRX.png)
    <figcaption>Aba Binding da Web UI do receptor</figcaption>
    </figure>

    <figure markdown>
    ![Aba Binding do TX](../assets/images/webui/bindingTX.png)
    <figcaption>Aba Binding da Web UI do módulo TX</figcaption>
    </figure>

    ### Aba Options {#options-tab}

    Esta aba hospeda todas as Opções de Runtime para o dispositivo. Opções de Runtime são configurações que você definiu durante o flash do firmware. Quaisquer alterações feitas nesta aba serão substituídas pelas configurações flasheadas no dispositivo.

    <figure markdown>
    ![Aba Options do RX](../assets/images/webui/optionsRX.png)
    <figcaption>Aba Options da Web UI do receptor</figcaption>
    </figure>

    <figure markdown>
    ![Aba Options do TX](../assets/images/webui/optionsTX.png)
    <figcaption>Aba Options da Web UI do módulo TX</figcaption>
    </figure>

    ### Aba Connections {#connections-tab}

    Esta aba permite que os usuários alterem os parâmetros de cada pino de saída PWM e/ou os reatribuam a uma função diferente. Veja [Receptores PWM](../hardware/pwm-receivers.md) e [Protocolos seriais](../software/serial-protocols.md) para mais informações. Esta aba só aparece para receptores com saídas PWM disponíveis.

    <figure markdown>
    ![Aba Connections](../assets/images/webui/connections.png)
    </figure>

    ### Aba Serial {#serial-tab}

    Esta aba permite que os usuários alterem o protocolo serial e a baudrate de um receptor baseado em UART, ou de um receptor PWM configurado com pinos definidos para saída serial. Veja [Protocolos seriais](../software/serial-protocols.md) para mais informações.

    <figure markdown>
    ![Aba Serial](../assets/images/webui/serial.png)
    </figure>

    ### Aba Buttons {#buttons-tab}

    Esta aba permite que você altere como os botões de Mode em módulos TX externos selecionados funcionarão. Você também pode alterar a cor do LED para cada um dos botões em módulos com iluminação separada para os botões (como o RadioMaster Bandit ou Ranger).

    <figure markdown>
    ![Aba Buttons](../assets/images/webui/buttons.png)
    </figure>

    As ações que podem ser executadas são:

    - None (o botão não faz nada; útil se o usuário só quiser uma única ação no botão)
    - Increase Power (incrementa a saída de potência em um degrau, ou seja, 25 -> 50mW, 50 -> 100mW etc.)
    - Go to VTX Band Menu (salta diretamente para o menu no display TFT/OLED, se presente)
    - Go to VTX Channel Menu (salta diretamente para o menu no display TFT/OLED, se presente)
    - Send VTX Settings (envia as configurações atuais de admin do VTX para a FC/Backpack)
    - Start WiFi (inicia imediatamente o modo WiFi)
    - Enter Binding Mode (diz ao TX para começar a enviar mensagens de bind)

    ### Aba Import/Export {#importexport-tab}

    Esta aba permite que você exporte ou importe a configuração por modelo do módulo TX. Veja [Correspondência de configuração de modelo](../software/model-config-match.md).

    <figure markdown>
    ![Aba Import/Export](../assets/images/webui/import-export.png)
    </figure>

    ### Aba WiFi {#wifi-tab}

    Esta aba permite que você altere a conectividade de rede WiFi do dispositivo e como ele se comportará quando estiver no modo WiFi.

    <figure markdown>
    ![Aba WiFi](../assets/images/webui/wifi.png)
    </figure>

    ### Aba Update {#update-tab}

    A aba Update é onde você pode carregar o arquivo de firmware que o ExpressLRS Configurator ou o ExpressLRS Web Flasher preparou para você.

    <figure markdown>
    ![Aba Update](../assets/images/webui/update.png)
    </figure>

    ### Hardware Layout {#hardware-layout}

    Esta aba é apenas para usuários avançados. Ela contém as atribuições de pinos do hardware, as instruções de gerenciamento de alimentação e as definições de capacidade do hardware. Não edite nenhuma das configurações aqui a menos que você saiba o que está fazendo ou tenha sido instruído a fazê-lo.

    !!! warning "Aviso"
        NÃO edite as configurações aqui se você não sabe para que elas servem ou quais implicações elas trazem para o seu hardware. Definir o nível de potência máxima para 2W não fará com que o seu receptor sem PA funcione a 2W. Pode parecer que ele está em 2W, mas ele não funcionará a 2W.

    <figure markdown>
    ![Aba Layout de Hardware](../assets/images/webui/hardware.png)
    </figure>

    ### Continuous Wave {#continuous-wave}

    Esta aba é apenas para usuários avançados. Ela permite que um usuário coloque o chip RF em um modo onde ele transmite uma onda contínua na frequência central para a qual o módulo foi feito. Pode ajudar a determinar se há um deslocamento de frequência ou desvio da frequência ideal. Veja [Erro de frequência de cristal](../hardware/crystal-frequency-error.md).

    <figure markdown>
    ![Onda contínua](../assets/images/webui/continuouswave.png)
    </figure>

    ### LR1121 Firmware {#lr1121-firmware}

    Esta aba é apenas para usuários avançados. Ela permite que um usuário faça o flash manual do chip RF Semtech LR1121 usado em hardware de banda dupla. O ExpressLRS também pode fazer isso automaticamente quando necessário.

    !!! warning "Aviso"
        NÃO faça o flash do chipset RF LR1121 sem pesquisa prévia ou conhecimento. Flashear um firmware errado ou incompatível tornará seu dispositivo inutilizável e pode exigir um novo flash via conexão serial ou o reenvio do firmware correto do chipset RF.

    <figure markdown>
    ![Firmware LR1121](../assets/images/webui/lr1121fw.png)
    </figure>

=== "ExpressLRS 3.0+ Web UI"
    ## ExpressLRS 3.0 Web UI {#expresslrs-30-web-ui}

    ### O banner {#the-banner}

    <figure markdown>
        ![Banner da Web UI](../assets/images/web-banner.png)
        <figcaption>O banner da Web UI do ExpressLRS </figcaption>
    </figure>

    ### A aba Options {#the-options-tab}

    Esta aba permite que os usuários alterem as opções de firmware sem reflashear seus dispositivos. Ela também permite a importação e exportação da configuração de um dispositivo para outro, útil para configurar equipamentos de backup.

    Opções comuns tanto a receptores quanto a módulos TX:

    - Binding Phrase: Digite sua Binding Phrase aqui se quiser atualizá-la a partir da configuração de fábrica ou de uma configuração anterior flasheada.

        !!! abstract "Ela está em branco!"
            Este campo não armazena a Binding Phrase em texto simples. Se você a vir em branco como mostrado, não se preocupe. O campo seguinte, UID, tem a informação.

    - UID: Conforme você digita sua Binding Phrase no campo acima, este campo somente leitura será atualizado com a tradução do UID. É isto que realmente é salvo no seu dispositivo.

    - Regulatory Domain: Isto só se aplica ao sistema de 900MHz. Este campo permite que os usuários alterem o Regulatory Domain do seu dispositivo.

        !!! abstract "E quanto ao 2.4GHz?"
            A configuração de Regulatory Domain EU_CE é uma opção de tempo de compilação e o código LBT precisa ser incluído nela para funcionar corretamente.
    
    - Intervalo de WiFi "Auto On" (em segundos): Este campo permite que você altere quão rapidamente o WiFi é ativado automaticamente quando o dispositivo é ligado e não está recebendo um sinal CRSF válido (para módulos TX) ou pacotes de sync (para receptores).

    === "Receiver Options"

        <figure markdown>
            ![Banner da Web UI](../assets/images/web-options-rx.png)
            <figcaption>Aba de opções do receptor ExpressLRS</figcaption>
        </figure>

        - UART Baud: A baud rate na qual o receptor enviará e receberá sinais da controladora de voo ou de outro dispositivo conectado serialmente. Em circunstâncias normais, esta configuração deve ser deixada na baud rate padrão de 420000.
        - Exceção: Se você estiver rodando o firmware KISS/Kiss Ultra, defina a baud rate UART do receptor como 400000, pois o KISS usa esta baud rate para CRSF.

        - Invert TX Pin: Esta configuração também deve ser deixada desativada ou desmarcada em circunstâncias normais. Ela inverte o sinal CRSF que sai do pino TX do receptor.
        - Receptores que serão conectados a um pad SBUS em controladoras de voo sem pads RX extras não invertidos devem ativar esta configuração. Além disso, o comando `set serialrx_inverted = on` será necessário na configuração da controladora de voo.

        - Lock on First Connection: Esta configuração acelera a reconexão de um receptor e módulo TX se você nunca alterar o seu RF Mode/Packet Rate.

    === "TX Module Options"

        <figure markdown>
            ![Banner da Web UI](../assets/images/web-options-tx.png)
            <figcaption>Aba de opções do módulo TX ExpressLRS</figcaption>
        </figure>

        - TLM Report Interval: Esta configuração controla a frequência com que os pacotes de telemetria são enviados de volta ao rádio. 240LU é a configuração padrão e já é rápida para EdgeTX ou OpenTX.

        - UART Inverted: Mantenha isto ativado ou marcado se você estiver usando o seu módulo TX em um rádio OpenTX ou EdgeTX. Os pinos S.Port nos compartimentos de módulo externo são pinos bidirecionais invertidos.

        - Fan Runtime (em segundos): Esta configuração controla por quanto tempo o ventilador no módulo TX continuará girando mesmo após a potência de transmissão atual do módulo já estar menor que a configuração Fan Threshold do script Lua.

    ### A aba WiFi {#the-wifi-tab}

    <figure markdown>
    ![Banner da Web UI](../assets/images/web-homenetwork.png)
    <figcaption>Aba WiFi da Web UI do ExpressLRS</figcaption>
    </figure>

    ### A aba Model {#the-model-tab}

    <figure markdown>
    ![Banner da Web UI](../assets/images/web-rxmodel.png)
    <figcaption>Aba Model da Web UI do receptor ExpressLRS</figcaption>
    </figure>

    <figure markdown>
    ![Banner da Web UI](../assets/images/web-pwmoutput.png)
    <figcaption>Configurações de saída da Web UI do receptor PWM ExpressLRS</figcaption>
    </figure>

    ### A aba Buttons {#the-buttons-tab}

    Esta seção está disponível para módulos TX externos com dois botões de Mode:

    - the RadioMaster Ranger
    - the RadioMaster Bandit
    - the RadioMaster Nomad
    - the BetaFPV Super G

    <figure markdown>
    ![Banner da Web UI](../assets/images/web-buttonsTX.png)
    <figcaption>Aba Buttons do módulo TX ExpressLRS</figcaption>
    </figure>

    As ações que podem ser executadas são:

    - None (o botão não faz nada; útil se o usuário só quiser uma única ação no botão)
    - Increase Power (incrementa a saída de potência em um degrau, ou seja, 25 -> 50mW, 50 -> 100mW etc.)
    - Go to VTX Band Menu (salta diretamente para o menu no display TFT/OLED, se presente)
    - Go to VTX Channel Menu (salta diretamente para o menu no display TFT/OLED, se presente)
    - Send VTX Settings (envia as configurações atuais de admin do VTX para a FC/Backpack)
    - Start WiFi (inicia imediatamente o modo WiFi)
    - Enter Binding Mode (diz ao TX para começar a enviar mensagens de bind)

    ### A aba Update {#the-update-tab}

    === "Receiver Update Tab"
        <figure markdown>
        ![Banner da Web UI](../assets/images/web-update-rx.png)
        <figcaption>Aba Update do receptor ExpressLRS</figcaption>
        </figure>

    === "TX Module Update Tab"
        <figure markdown>
        ![Banner da Web UI](../assets/images/web-update-tx.png)
        <figcaption>Aba Update do módulo TX ExpressLRS</figcaption>
        </figure>

[Lua Script]: ../assets/images/lua1.jpg
[Lua Running]: ../assets/images/lua/config-bw.png
[Lua WiFi]: ../assets/images/lua/wifi-bw.png
[Lua WiFi RX]: ../assets/images/lua/wifi-bw-rx.png
