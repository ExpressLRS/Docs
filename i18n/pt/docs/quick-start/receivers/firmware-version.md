---
template: main.html
description: Conheça a Versão do Firmware do seu Receptor ExpressLRS.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Por que você precisa saber a Versão do Firmware? {#why-do-you-have-to-know-the-firmware-version}

Saber a Versão do Firmware ExpressLRS que está atualmente nos seus dispositivos determinará se há a necessidade de atualizar para uma versão mais nova ou se você pode simplesmente colocar seus dispositivos em bind juntos sem atualizar. Para novatos no hobby, ou para aqueles começando agora com o ExpressLRS, pode ser um pouco assustador flashear um dispositivo novo.

Ainda assim, é recomendado que você atualize o seu equipamento para a versão mais recente do firmware para garantir que você tenha todas as correções de bugs e os recursos mais recentes.

## Versão do Firmware do Receptor {#receiver-firmware-version}

=== "via Web UI"

    1. Coloque o seu Receptor no modo WiFi.

        === "using Auto WiFi mode"

            1. Ligue o seu Receptor.
                            
                - Se você terá que conectar uma LiPo para ligar o seu Receptor:

                    - certifique-se de que você já verificou a fiação do passo anterior.
                    - certifique-se de ter algum fluxo de ar soprando sobre o seu Video Transmitter (VTX). Você também pode desconectá-lo temporariamente da controladora de voo.

                - Se ele já está ligado e conectado ou em sync com um Módulo TX, desligue o Rádio e o Módulo TX primeiro e depois faça um power-cycle (Desligue, depois Ligue novamente) no Receptor.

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

    2. Procure pelo ponto de acesso `ExpressLRS RX`.
        ![WiFi Hotspot]{ align=right }

        - Se o seu Receptor foi previamente flasheado com o SSID e a senha do seu WiFi doméstico, e ele consegue conectar a essa rede WiFi, então o ponto de acesso não aparecerá.
        - `expresslrs` é a senha para este ponto de acesso.

        ??? question "Onde está o ponto de acesso? (clique/toque para expandir)"
            Se você não encontrar o ponto de acesso, certifique-se de que o dispositivo que você está usando é capaz de conectar a redes WiFi de 2.4GHz. Além disso, tente colocar os dispositivos mais próximos.
                
            Se você ainda não conseguir encontrar o ponto de acesso, é provável que você o tenha configurado com o seu SSID e senha de WiFi antes, e ele tenha se conectado à sua rede WiFi.

        <br clear="right" />

    3. Carregue a Web UI no seu navegador usando estes endereços:
        - http://10.0.0.1/ - Se você conectou ao ponto de acesso `ExpressLRS RX`
            
            !!! Note
                Este endereço IP também é frequentemente usado por alguns roteadores. Computadores com conexão ethernet aos seus roteadores vão encontrar que esta página não carrega a Web UI do ExpressLRS e em vez disso carrega os painéis de configuração do roteador ou do modem do seu provedor de internet.

                Recomendamos desconectar-se da rede primeiro ou tentar um dispositivo diferente, por exemplo, smartphone ou tablet.
        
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

    4. O Banner da Web UI deve informar a versão de firmware flasheada no seu Receptor.

        <figure markdown>
        ![Web UI Banner](../../assets/images/web-banner-rx.png)
        <figcaption>O Banner da Web UI do ExpressLRS </figcaption>
        </figure>

=== "via Lua Script"

    !!! Note
        Este método só funciona se o seu Receptor já estiver em sync e em bind com o seu Módulo TX.

    1. Pressione a tecla ++"SYS"++ no seu rádio.

        - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
        - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.

    2. Você está agora no menu Tools, onde os scripts Lua são encontrados. Role para baixo e selecione o script Lua `ExpressLRS`.

        - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](../transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.

    3. Pressione a tecla ++enter++ para ativar o script.

        <figure markdown >
        ![Lua Running]
        </figure> 

        - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](../transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.

    4. Role até o final da página e selecione `Other Devices`.

    5. Pressione a tecla ++enter++ para abrir a Pasta.

    6. Selecione o Dispositivo Receptor e pressione ++enter++ para consultar seus parâmetros.

    7. A imagem abaixo mostra a informação de Versão do Firmware do Receptor.
        - Mostra que o Receptor Happymodel EP tem a Versão de Firmware 3.2.1 com o Git Hash 8dbbdb.

        <figure markdown>
        ![Informações de versão do RX ExpressLRS (cor)](../../assets/images/LuaColor-RXversion_info.jpg)
        <figcaption>Linha de Versão do Receptor em Rádio com Tela Colorida</figcaption>
        </figure>

<hr />

Depois de determinar a versão de firmware que está atualmente flasheada no seu Receptor, você agora pode decidir se continua usando-a como está ou atualiza para a versão mais recente.

!!! Info "Esquema de versionamento"
    O esquema de versionamento de firmware do ExpressLRS é baseado no [esquema de versionamento semântico](https://semver.org/).

    Uma versão é definida ou formatada como "Major.Minor.Patch"

        - major = novo recurso principal e/ou mudanças incompatíveis
        - minor = recursos menores ou melhorias e/ou novos targets
        - patch = correções de bugs
    
    Aquele primeiro número na string de versão deve corresponder entre um módulo TX e um receptor.
    Exemplos:

    - um Receptor com string de versão 3.1.2 sincronizará e funcionará com um Módulo TX com versão de firmware 3.0.1
    - um Receptor com string de versão 3.2.0 NÃO sincronizará nem fará bind com um Módulo TX com versão de firmware 2.4.0


Para a versão de firmware mais recente do ExpressLRS, confira a [página de Releases no GitHub](https://github.com/ExpressLRS/ExpressLRS/releases)

## Eu Sei a Versão. E Agora? {#i-know-the-version-what-now}

=== "I have an old version"

    Veja a [próxima página](../receivers/updating.md) para o procedimento típico de atualização ou expanda a seção `Updating Receivers` do menu à esquerda mostrado abaixo.

    <figure markdown>
    ![Menu Updating Receivers](../../assets/images/menusectionUpdatingReceivers.png)
    </figure>

    Você também pode usar a Barra de Pesquisa no topo desta página para pesquisar pelo Guia de Atualização/Flashing específico para o seu Receptor.

=== "I have a recent one"

    Veja o [Procedimento de Binding](../binding.md) para sincronizar o seu Receptor com o seu Módulo TX.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[WiFi Hotspot]: ../../assets/images/WifiHotspot.png
