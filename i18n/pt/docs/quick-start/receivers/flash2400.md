---
template: main.html
description: Guia de flashing para as variantes do receptor NamimnoRC Flash 2.4GHz (ESP e STM32).
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! danger "Aviso"
    Se esta é a primeira vez que você está flasheando/atualizando o seu receptor ou se você o está atualizando a partir de um firmware 2.x anterior via WiFi, primeiro certifique-se de que ele tem a versão 2.5.2. Depois que ele tiver o 2.5.2 flasheado, você poderá atualizá-lo para 3.x via WiFi.

    Se você o estiver flasheando direto para 3.x e estiver recebendo o pop-up "Not Enough Space" durante o flashing via WiFi, flashe o receptor para 2.5.2 primeiro, e depois flashe-o para 3.x.

    Se o firmware do receptor já for 3.x, e você ainda estiver recebendo o erro "Not Enough Space" ao flashear via WiFi, certifique-se de estar selecionando o método correto no Configurator (via WiFi, neste caso). Veja os passos detalhados abaixo.

    Você pode atualizar direto para 3.x via Passthrough ou via UART.

    O Repartitioner é somente para **TX**.

## Verifique o seu Target {#check-your-target}

Existem mais RX baseados em `ESP8285` no mercado devido à enorme escassez de chips `STM32`. Estes suportam atualização via WiFi, e podem ser facilmente distinguidos com alguns truques. A maneira mais simples de saber é se na parte traseira do RX (o lado sem a antena U.fl/SMD) há um grande componente branco com a etiqueta **RainSun** (mostrado abaixo). Se ele não estiver lá, você tem um target baseado em STM32; se estiver, você tem um target `_ESP_`, e pode atualizar usando Wifi!

<figure markdown>
![RainSun Antenna](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/antenna.jpg){ width=30% }
<figcaption>RainSun Antenna</figcaption>
</figure>

!!! Note
    As novas versões do receptor também têm a Antena Wifi de PCB, e não têm a Antena SMD RainSun mencionada acima. Estas usarão uma antena de PCB, que funcionará melhor se você a mantiver reta em vez de dobrá-la.

## Ligando o seu receptor {#wiring-up-your-receiver}

!!! attention "Nota"
    Existem controladoras de voo que puxam os pads RX para `LOW`, o que colocará os receptores baseados em ESP no `Bootloader Mode` sem intenção. Uma luz de LED fixa nesses receptores mesmo com o módulo TX desligado é um sinal de que eles estão no Bootloader Mode. Se este for o caso, ligue o receptor novamente para uma UART diferente.

<figure markdown>
![NamimnoRC Flash](../../assets/images/Pinout-Flash.png){ width=80% }
<figcaption>Flash v1; baseado em ESP</figcaption>
![NamimnoRC Flash V2 SMD](../../assets/images/Namimno-Flash-RX-V2_S.png){ width=80% }
<figcaption>Flash V2 SMD; baseado em ESP</figcaption>
![NamimnoRC Flash V2 T](../../assets/images/Namimno-Flash-RX-V2_T.png){ width=80% }
<figcaption>Flash V2 T-Dipole; baseado em ESP</figcaption>
![NamimnoRC Flash V2 Diversity](../../assets/images/Namimno-Flash-RX-V2_D.png){ width=80% }
<figcaption>Flash V2 Diversity; baseado em ESP</figcaption>
</figure>

As imagens acima mostram os pinouts do receptor e suas conexões. Como estamos lidando com uma conexão UART, o RX no receptor vai para um pad TX na FC, e o TX no receptor vai para um pad RX não invertido na FC.

Veja a página [Ligação do receptor][Receiver Wiring] para um guia mais aprofundado e procedimentos de solução de problemas. Alguns dos procedimentos de atualização abaixo não funcionarão se o seu receptor não estiver corretamente ligado e se comportando corretamente.

## Configurando a sua controladora de voo {#configuring-your-flight-controller}

Para configurar a sua controladora de voo corretamente, por favor, passe pela [página Configure FC](configuring-fc.md). Estas configurações se aplicam ao INAV, Betaflight e outros softwares de controladora de voo.

A aba Ports deve ser configurada de modo que o Serial RX esteja na UART onde você soldou o receptor.

O protocolo do Receptor é `CRSF` com `serialrx_inverted = off` e `serialrx_halfduplex = off`.

Os próximos passos não poderão prosseguir corretamente e você terá problemas mais tarde se algum destes estiver definido de forma diferente. Depois de configurar o software da sua controladora de voo, feche o seu Configurator e desconecte e reconecte o cabo USB da FC ou do seu computador para atualizar a conexão, e você terá a certeza de que a porta não está ocupada.

Alguns dos procedimentos a seguir não funcionarão, especialmente o método via Passthrough; ou o seu receptor não estará totalmente funcional, se estas configurações estiverem incorretas.

## Atualização do Firmware do seu Receptor (baseado em ESP) {#updating-your-receiver-firmware-esp-based}

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough.png)
    </figure>

    1. Certifique-se de ter feito a sua [Ligação do receptor][Receiver Wiring] corretamente e que a sua controladora de voo está [Configured].

        !!! Warning "Passo Importante!"
            Este é um passo importante e garante o sucesso da atualização. Se você não fez estes, VOLTE para essas páginas.

        - Desconecte e feche o seu app de Configuração da FC (Betaflight Configurator, INAV Configurator, etc).
        - Faça um power-cycle na controladora de voo.
            - Se você conectou uma LiPo, desconecte-a.
            - Desconecte e reconecte o cabo USB da sua controladora de voo ou do seu Computador.
            - Conecte uma LiPo se o seu receptor **não** ligar apenas com o USB conectado na controladora de voo. Certifique-se de ter algum fluxo de ar soprando sobre o seu Video Transmitter (VTX) para mantê-lo frio. Você também pode desconectar temporariamente o VTX da controladora de voo.

    2. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

        <br clear="right" />
    3. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device:
            - `NamimnoRC Flash ESP 2.4GHz RX`
            - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

    4. Defina o método de flashing como `BetaflightPassthrough`

        <figure markdown>
        ![via Passthrough](../../assets/images/Method_RX_Passthrough.png)
        </figure>

    5. Defina as [firmware options] para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
        - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
    6. Clique no botão ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    7. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    8. O LED no Receptor deve retornar ao padrão de LED de Piscagem Lenta depois de alguns segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>


=== "via UART"

    <figure markdown>
    ![via UART](../../assets/images/Method_RX_UART.png)
    </figure>

    1. Conecte o seu Receptor ao seu Adaptador UART como mostrado na imagem abaixo.

        <figure markdown>
        ![Ligação FTDI](../../assets/images/FTDIConn.png)
        </figure>

        - SIM, você precisará desconectar o seu Receptor da sua controladora de voo e conectá-lo a um Adaptador UART/FTDI.

    2. Se o seu Receptor tem Pads de Boot em vez de um Botão de Boot, solde os Pads de Boot juntos ou conecte-os ao Terra. Se o seu Receptor tem um Botão de Boot, localize-o e pressione-o e segure-o.

    3. Conecte o seu Adaptador UART em uma porta USB do seu Computador.
        - O LED no Receptor deve acender Firme. Se ele estiver Piscando, repita o passo anterior.
        - Depois que o LED no Receptor acender Firme, solte/despressione o botão no receptor se ele tiver um.

        ??? Warning "O LED do Receptor já está Firme (clique/toque para expandir)"
            Se o LED do Receptor se tornou Firme a partir de uma atualização malsucedida, e você está reflasheando por este método, você ainda precisa fazer o passo anterior: colocar manualmente o receptor no Bootloader Mode. Isto garante que o Receptor está de fato em um estado de Bootloader em vez de algum loop de boot aleatório.
        
    4. Determine se o seu Adaptador UART está sendo detectado corretamente como um dispositivo USB-para-UART.

        ![CP210x]{ align=right }

        - Usuários de Windows podem verificar via Gerenciador de Dispositivos, no agrupamento de dispositivos Ports.
        - Drivers serão necessários se o Adaptador UART não estiver sendo detectado corretamente. Isto é indicado por um Triângulo de Advertência Amarelo :material-alert-outline: no Gerenciador de Dispositivos.
        - Chips de Adaptador USB-para-UART comuns incluem: [CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers?tab=downloads), [FTDI FT232](https://ftdichip.com/drivers/vcp-drivers/), [CH340](https://sparks.gogo.co.nz/ch340.html) e o [CH9102](https://sparks.gogo.co.nz/ch340.html) (páginas de download de drivers vinculadas).

        <br clear="right" />

    5. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

        <br clear="right" />
    6. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device:
            - `NamimnoRC Flash ESP 2.4GHz RX`
            - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

    7. Defina o método de flashing como `UART`

        <figure markdown>
        ![via UART](../../assets/images/Method_RX_UART.png)
        </figure>

    8. Defina as [firmware options] para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
        - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
    9. Clique no botão ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    11. Se o seu receptor tem um pad de boot em vez de um botão de boot, certifique-se de desconectá-lo do terra ou remova a ponte de solda que você fez no passo 2.

    12. O LED no Receptor deve retornar ao padrão de LED de Piscagem Lenta depois de alguns segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>

=== "via WiFi"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_RX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "Fique ligado!"
            Esta opção só é possível se você não flasheou nem configurou previamente o seu Receptor com o SSID e a senha do seu WiFi doméstico, ou se ele não consegue conectar a essa rede WiFi porque o roteador está desligado ou inacessível.

        1. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
            ![Configurator Release]{ align=right }

            - Certifique-se de que `Official Releases` está ativo na aba horizontal.
            - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

            <br clear="right" />

        2. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.
            
            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        3. Defina o método de flashing como `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Defina as [firmware options] para o seu dispositivo.
            - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
            - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
            - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
        5. Clique no botão ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Quando o processo de Build terminar, uma janela da pasta Temp contendo seus binários de firmware deve aparecer.

            ![Temp RX]{ align=right }

            - Não feche esta pasta Temp, porque é daqui que você pegará o seu firmware nos passos posteriores. Se você planeja usar o seu telefone ou tablet para carregar o arquivo de firmware mais tarde, copie o arquivo de firmware para o seu dispositivo.

            !!! tip "ATENÇÃO"
                Com o lançamento do ExpressLRS 3.3.0 e do ExpressLRS Configurator 1.6.0, apenas um arquivo aparecerá. O arquivo estará no formato gzip (`firmware.bin.gz`). Use este arquivo como está, sem extrair ou descompactar.

            <br clear="right" />
            
        7. Coloque o seu Receptor no modo WiFi.

            === "using Auto WiFi mode"

                1. Ligue o seu Receptor.
                            
                    - Se você terá que conectar uma LiPo para ligar o seu Receptor:

                        - certifique-se de que você já verificou a fiação do passo [Ligação do receptor][Receiver Wiring].
                        - certifique-se de ter algum fluxo de ar soprando sobre o seu Video Transmitter (VTX). Você também pode desconectá-lo temporariamente da controladora de voo.

                    - Se ele já está ligado e conectado ou em sync com um Módulo TX, desligue o Rádio e o Módulo TX primeiro, depois faça um power-cycle (Desligue, depois Ligue novamente) no Receptor.

                2. Deixe-o por pelo menos 60s e o LED se transformará em um padrão de Piscagem Rápida ou em um padrão de LED Verde Respirando (para Receptores usando um LED RGB) indicando que ele está agora no Modo WiFi.

                    - A configuração Auto WiFi On Interval controla quanto tempo o dispositivo esperará para iniciar o Modo WiFi quando ele está ligado e não está recebendo pacotes CRSF válidos.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    Este método só funciona se o seu Receptor já estiver em sync e em bind com o seu Módulo TX.

                1. Pressione a tecla ++"SYS"++ no seu rádio.
                    - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
                    - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.
                2. Você está agora no menu Tools, onde os scripts Lua são encontrados. Role para baixo e selecione o script Lua `ExpressLRS`.
                    - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](../transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.
                3. Pressione ++enter++ para carregá-lo.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](../transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.
                4. Role para baixo e selecione `Wifi Connectivity` e pressione ++enter++.
                5. Selecione `Enable RX WiFi` e pressione ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. O LED do Receptor se transformará em um padrão de Piscagem Rápida ou em um padrão de LED Verde Respirando (para Receptores usando um LED RGB) indicando que ele está agora no Modo WiFi.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "Meu Receptor tem LED Firme e não entra no Modo WiFi! (clique/toque para expandir)"
                Volte ao passo [Ligação do receptor][Receiver Wiring].
                
                Se você tentou atualizar o seu receptor previamente, há a possibilidade de ele ter sido soft-bricked. Passe pelo procedimento [Unbricking] para recuperá-lo.

        8. Usando um dispositivo com WiFi, como o seu smartphone ou laptop, procure pelo ponto de acesso `ExpressLRS RX`. Conecte-se a este ponto de acesso.

            ![WiFi Hotspot](../../assets/images/WifiHotspot.png){ align=right }

            - Se o seu Receptor foi flasheado ou configurado com o SSID e a senha do seu WiFi doméstico, e consegue conectar a essa rede WiFi, então o ponto de acesso não aparecerá.
            - `expresslrs` é a senha para este ponto de acesso.

            ??? question "Onde está o ponto de acesso? (clique/toque para expandir)"
                Se você não encontrar o ponto de acesso, certifique-se de que o dispositivo que você está usando é capaz de conectar a redes WiFi de 2.4GHz. Além disso, tente colocar os dispositivos mais próximos.

                Se você ainda não conseguir encontrar o ponto de acesso, é provável que você o tenha configurado com o seu SSID e senha de WiFi antes, e ele tenha se conectado à sua rede WiFi.

            <br clear="right" />

        9. Depois de conectar ao ponto de acesso `ExpressLRS RX`, abra uma janela do navegador, digite o endereço IP `10.0.0.1` na barra de endereços e pressione ++enter++. A Web UI do ExpressLRS será carregada.
        10. Ative a aba `Update`.

            <figure markdown>
            ![Web UI Banner]
            </figure>

            - Se o seu Receptor ainda estiver em uma versão de firmware anterior, então não há aba Update; em vez disso, você precisará rolar para baixo para encontrar a seção Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        11. Arraste e solte o arquivo de firmware da pasta Temp no campo File Upload.
            - Você também pode usar o botão Browse ou Choose File e procurar pelo arquivo você mesmo, especialmente se você o copiou/moveu para outro lugar em um passo anterior.
        12. Clique no botão ++"Update"++ para iniciar o procedimento de atualização.
        13. Aguarde o arquivo de firmware ser carregado e flasheado no seu dispositivo. Só leva um ou dois minutos, e você verá a mensagem de sucesso.

            <figure markdown>
            ![Success WiFi]
            </figure>

        14. O LED no Receptor deve retornar ao padrão de LED de Piscagem Lenta depois de alguns segundos.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Manual Upload via Local WiFi"

        !!! Info "Fique ligado!"
            Esta opção só é possível se você flasheou ou configurou previamente o seu Receptor com o SSID e a senha do seu WiFi doméstico e o dispositivo consegue conectar a essa rede WiFi.

        1. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
            ![Configurator Release]{ align=right }

            - Certifique-se de que `Official Releases` está ativo na aba horizontal.
            - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

            <br clear="right" />
        2. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        3. Defina o método de flashing como `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Defina as [firmware options] para o seu dispositivo.
            - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
            - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
            - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
        5. Clique no botão ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Quando o processo de Build terminar, uma janela da pasta Temp deve aparecer contendo os seus binários de firmware.
            ![Temp RX]{ align=right }

            - Não feche esta pasta Temp, porque é daqui que você pegará o seu firmware nos passos posteriores. Se você planeja usar o seu telefone ou tablet para carregar o arquivo de firmware mais tarde, copie o arquivo de firmware para o seu dispositivo.

            !!! tip "ATENÇÃO"
                Com o lançamento do ExpressLRS 3.3.0 e do ExpressLRS Configurator 1.6.0, apenas um arquivo aparecerá. O arquivo estará no formato gzip (`firmware.bin.gz`). Use este arquivo como está, sem extrair ou descompactar.

            <br clear="right" />

        7. Coloque o seu Receptor no modo WiFi.

            === "using Auto WiFi mode"

                1. Ligue o seu Receptor.
                            
                    - Se você terá que conectar uma LiPo para ligar o seu Receptor:

                        - certifique-se de que você já verificou a fiação do passo [Ligação do receptor][Receiver Wiring].
                        - certifique-se de ter algum fluxo de ar soprando sobre o seu Video Transmitter (VTX). Você também pode desconectá-lo temporariamente da controladora de voo.

                    - Se ele já está ligado e conectado ou em sync com um Módulo TX, desligue o Rádio e o Módulo TX primeiro, depois faça um power-cycle (Desligue, depois Ligue novamente) no Receptor.

                2. Deixe-o por pelo menos 60s e o LED se transformará em um padrão de Piscagem Rápida ou em um padrão de LED Verde Respirando (para Receptores usando um LED RGB) indicando que ele está agora no Modo WiFi.

                    - A configuração Auto WiFi On Interval controla quanto tempo o dispositivo esperará para iniciar o Modo WiFi quando ele está ligado e não está recebendo pacotes CRSF válidos.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    Este método só funciona se o seu Receptor já estiver em sync e em bind com o seu Módulo TX.

                1. Pressione a tecla ++"SYS"++ no seu rádio.
                    - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
                    - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.
                2. Você está agora no menu Tools, onde os scripts Lua são encontrados. Role para baixo e selecione o script Lua `ExpressLRS`.
                    - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](../transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.
                3. Pressione ++enter++ para carregá-lo.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](../transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.
                4. Role para baixo e selecione `Wifi Connectivity` e pressione ++enter++.
                5. Selecione `Enable RX WiFi` e pressione ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. O LED do Receptor se transformará em um padrão de Piscagem Rápida ou em um padrão de LED Verde Respirando (para Receptores usando um LED RGB) indicando que ele está agora no Modo WiFi.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "Meu Receptor tem LED Firme e não entra no Modo WiFi! (clique/toque para expandir)"
                Volte ao passo [Ligação do receptor][Receiver Wiring].
                
                Se você tentou atualizar o seu receptor previamente, há a possibilidade de ele ter sido soft-bricked. Passe pelo procedimento [Unbricking] para recuperá-lo.

        8. Com o seu receptor agora no Modo WiFi e ele ter conseguido conectar à sua rede WiFi local, abra uma janela do navegador em qualquer dispositivo com WiFi que também esteja conectado à mesma rede WiFi local. Digite o endereço http://elrs_rx.local na barra de endereços do seu navegador. A Web UI do ExpressLRS deve ser carregada.
            - Se o seu navegador não conseguir resolver este endereço e não conseguir carregar a Web UI do ExpressLRS, isto significa que o MDNS não está funcionando no seu dispositivo ou rede.

            ??? tip "O MDNS não está funcionando! (clique/toque para expandir)"
                === "The `arp` Command"

                    1. Abra uma janela do Prompt de Comando no seu computador.
                    2. Execute o comando `arp -a`, que listará todos os dispositivos na rede.
                    3. Use cada um dos endereços IP marcados como `Dynamic` como uma URL no seu navegador até chegar à Web UI do ExpressLRS.

                === "Router DHCP List"
                    1. Faça login no painel do seu roteador.
                    2. Verifique a lista DHCP e procure pelo dispositivo "elrs".
                    3. Anote o endereço IP fornecido pelo seu roteador.
                    4. Use este endereço IP no seu navegador como a URL.

        9. Ative a aba `Update`.

            <figure markdown>
            ![Web UI Banner]
            </figure>

            - Se o seu Receptor ainda estiver em uma versão de firmware anterior, então não há aba Update; em vez disso, você precisará rolar para baixo para encontrar a seção Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        10. Arraste e solte o arquivo de firmware da pasta Temp no campo File Upload.
            - Você também pode usar o botão Browse ou Choose File e procurar pelo arquivo você mesmo, especialmente se você o copiou/moveu para outro lugar em um passo anterior.
        11. Clique no botão ++"Update"++ para iniciar o procedimento de atualização.
        12. Aguarde o arquivo de firmware ser carregado e flasheado no seu dispositivo. Só leva um ou dois minutos, e você verá a mensagem de sucesso.

            <figure markdown>
            ![Success WiFi]
            </figure>

        13. O LED no Receptor deve retornar ao padrão de LED de Piscagem Lenta depois de alguns segundos.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Auto Upload"

        !!! Info "Fique ligado!"
            Esta opção só é possível se você flasheou ou configurou previamente o seu Receptor com o SSID e a senha do seu WiFi doméstico e o dispositivo consegue conectar a essa rede WiFi.
            
            O MDNS também deve estar funcionando para que o seu navegador possa resolver o endereço http://elrs_rx.local e carregar a Web UI do ExpressLRS a partir desse endereço.

        1. Coloque o seu Receptor no modo WiFi.

            === "using Auto WiFi mode"

                1. Ligue o seu Receptor.
                            
                    - Se você terá que conectar uma LiPo para ligar o seu Receptor:

                        - certifique-se de que você já verificou a fiação do passo [Ligação do receptor][Receiver Wiring].
                        - certifique-se de ter algum fluxo de ar soprando sobre o seu Video Transmitter (VTX). Você também pode desconectá-lo temporariamente da controladora de voo.

                    - Se ele já está ligado e conectado ou em sync com um Módulo TX, desligue o Rádio e o Módulo TX primeiro, depois faça um power-cycle (Desligue, depois Ligue novamente) no Receptor.

                2. Deixe-o por pelo menos 60s e o LED se transformará em um padrão de Piscagem Rápida ou em um padrão de LED Verde Respirando (para Receptores usando um LED RGB) indicando que ele está agora no Modo WiFi.

                    - A configuração Auto WiFi On Interval controla quanto tempo o dispositivo esperará para iniciar o Modo WiFi quando ele está ligado e não está recebendo pacotes CRSF válidos.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    Este método só funciona se o seu Receptor já estiver em sync e em bind com o seu Módulo TX.

                1. Pressione a tecla ++"SYS"++ no seu rádio.
                    - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
                    - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.
                2. Você está agora no menu Tools, onde os scripts Lua são encontrados. Role para baixo e selecione o script Lua `ExpressLRS`.
                    - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](../transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.
                3. Pressione ++enter++ para carregá-lo.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](../transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.
                4. Role para baixo e selecione `Wifi Connectivity` e pressione ++enter++.
                5. Selecione `Enable RX WiFi` e pressione ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. O LED do Receptor se transformará em um padrão de Piscagem Rápida ou em um padrão de LED Verde Respirando (para Receptores usando um LED RGB) indicando que ele está agora no Modo WiFi.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "Meu Receptor tem LED Firme e não entra no Modo WiFi! (clique/toque para expandir)"
                Volte ao passo [Ligação do receptor][Receiver Wiring].
                
                Se você tentou atualizar o seu receptor previamente, há a possibilidade de ele ter sido soft-bricked. Passe pelo procedimento [Unbricking] para recuperá-lo.

        2. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
            ![Configurator Release]{ align=right }

            - Certifique-se de que `Official Releases` está ativo na aba horizontal.
            - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

            <br clear="right" />
        3. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        4. Defina o método de flashing como `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        5. Defina as [firmware options] para o seu dispositivo.
            - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
            - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
            - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
        6. Clique no botão ++"Flash"++.

            <figure markdown>
            ![Flash]
            </figure>
        
        7. Aguarde o carregamento terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

            <figure markdown>
            ![Log de atualização WiFi](../../assets/images/WifiUpdateLog.png)
            </figure>

        8. O LED no Receptor deve retornar ao padrão de LED de Piscagem Lenta depois de alguns segundos.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

## Atualização do Firmware do seu Receptor (baseado em STM) {#updating-your-receiver-firmware-stm-based}

!!! warning "Atenção"
    O ExpressLRS 4.x não suporta mais hardware baseado em STM32. Isso inclui o Happymodel PP, ES915 Tx e Rx, os primeiros NamimnoRC Flash e Voyager, hardware FrSky R9, SIYI e ImmersionRC.

    Os recursos de computação limitados da plataforma STM32 e as lacunas de recursos (WiFi, Bluetooth, Backpacks) resultaram em uma versão inferior do ExpressLRS que exigia uma carga de manutenção desproporcional para a equipe de desenvolvimento.

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Certifique-se de ter feito a sua [Ligação do receptor][Receiver Wiring] corretamente e que a sua controladora de voo está [Configured].

        !!! Warning "Passo Importante!"
            Este é um passo importante e garante o sucesso da atualização. Se você não fez estes, VOLTE para essas páginas.

        - Desconecte e feche o seu app de Configuração da FC (Betaflight Configurator, INAV Configurator, etc).
        - Se o seu receptor liga apenas com o USB conectado à sua controladora de voo, desconecte-o. Pressione e segure o botão de boot no receptor (não na FC) e depois conecte o USB. Solte o botão logo após o LED ficar firme.
        - Se o seu receptor só liga com uma LiPo conectada à sua controladora de voo, desconecte-a. Depois desconecte e reconecte o cabo USB da sua controladora de voo. Não reconecte a LiPo ainda.

    2. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

        <br clear="right" />
    3. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash STM 2.4GHz RX`

    4. Defina o método de flashing como `BetaflightPassthrough`

        <figure markdown>
        ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
        </figure>

    5. Defina as [firmware options] para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).

    6. Clique no botão ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
    
    7. Aguarde as linhas `Retry...` aparecerem no Build Log. Conecte a LiPo para ligar o Receptor se ele só liga com uma LiPo conectada.

        - As linhas `Retry...` não aparecerão se o seu receptor já estiver no modo bootloader e for ligado pelo USB.
        
    8. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    9. O LED no Receptor deve retornar ao padrão de LED de Piscagem Lenta depois de alguns segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Desconecte o Receptor da sua controladora de voo.

    2. Ligue o Receptor a um dongle STLink V2. Encontre os pads CLK, DIO, 3v3 e Gnd e ligue-os aos pinos correspondentes do dongle.

    3. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

        <br clear="right" />
    4. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash STM 2.4GHz RX`

    5. Defina o método de flashing como `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
        </figure>

    6. Defina as [firmware options] para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).

    7. Clique no botão ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
          
    8. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    9. O LED no Receptor deve retornar ao padrão de LED de Piscagem Lenta depois de alguns segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

    10. Ligue o seu receptor novamente à sua controladora de voo.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp RX]: ../../assets/images/build-temp-rx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[Web UI Banner]: ../../assets/images/web-update-rx.png
[Success WiFi]: ../../assets/images/receiverWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[Receiver Wiring]: ../receivers/wiring-up.md
[Unbricking]: ../unbricking.md
[Configured]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
