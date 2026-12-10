---
template: main.html
description: Conheça a versão do firmware do seu módulo TX ExpressLRS.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Por que você precisa saber a versão do firmware? {#why-do-you-have-to-know-the-firmware-version}

Saber a versão do firmware do ExpressLRS que está atualmente nos seus dispositivos determinará se há necessidade de atualizar para uma versão mais nova ou se você pode simplesmente bindar seus dispositivos juntos sem atualizar. Para novatos no hobby, ou para aqueles começando agora com o ExpressLRS, pode ser um pouco assustador flashear um dispositivo novo.  

Ainda assim, é recomendado que você atualize seu equipamento para a versão de firmware mais recente para garantir que você tenha todas as correções de bugs e os recursos mais recentes.

## Versão do Firmware do Módulo Transmissor {#transmitter-module-firmware-version}
Há três métodos para determinar qual versão de firmware você atualmente tem no seu módulo transmissor

=== "via Lua Script"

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

    4. Role até o final da página e você deve ver a versão atual flasheada no seu módulo TX.
        - Mostra que ambos têm a versão de firmware 3.2.1 com o Git Hash 8dbbdb.

        <figure markdown>
        ![Informações de versão do ExpressLRS colorido](../../assets/images/LuaColor-version_info.jpg)
        <figcaption>Linha de versão do script Lua ExpressLRS em telas coloridas</figcaption>
        </figure>

        <figure markdown>
        ![Informações de versão do ExpressLRS P&B](../../assets/images/LuaBW-version_info.jpg)
        <figcaption>Linha de versão do script Lua ExpressLRS em telas monocromáticas</figcaption>
        </figure>

=== "via OLED Screen"

    Se o seu módulo TX externo for equipado com uma tela, a tela inicial deve mostrar os diferentes parâmetros atualmente configurados no módulo. Ela também mostrará a versão de firmware atual flasheada no módulo.

    <figure markdown>
    ![Informações de versão do ExpressLRS colorido](../../assets/images/OLED-version_info.jpg)
    <figcaption>Linha de versão da tela OLED</figcaption>
    </figure>

=== "via Web UI"

    1. Coloque o seu módulo no modo WiFi.

        === "using the ExpressLRS Lua Script" 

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
            5. Selecione `Enable WiFi` e pressione ++enter++.
            
                <figure markdown>
                ![Lua WiFi]
                </figure>
            
            6. A tela `WiFi Running` aparecerá. Seu módulo TX está agora no modo WiFi.
                - Se o script parou e está mostrando um erro de sintaxe (Syntax Error), não se preocupe. O módulo ainda está no modo WiFi. O erro de sintaxe pode ser porque você está usando um rádio mais antigo, um firmware EdgeTX/OpenTX mais antigo ou ambos. Também pode ser devido ao fato de o seu módulo TX estar em uma versão de firmware anterior e você estar usando um script Lua mais recente.

        === "using Auto WiFi mode"

            1. Com o seu módulo TX desconectado do compartimento de módulos do seu rádio, ligue-o através de uma fonte de alimentação externa (2S) ou conectando um cabo USB na sua porta USB.
            2. Deixe-o ligado por pelo menos 60s e o LED RGB mudará para um padrão de LED verde respirando, indicando que ele está agora no modo WiFi.
                - A configuração Auto WiFi On Interval controla quanto tempo o dispositivo vai esperar para iniciar o modo WiFi quando está ligado e não está recebendo pacotes CRSF válidos.
                - Módulos TX com tela OLED também mostrarão uma mensagem para indicar que estão no modo WiFi.

    2. Procure pelo ponto de acesso `ExpressLRS TX`.
        ![WiFi Hotspot]{ align=right }

        - Se o seu módulo TX foi previamente flasheado com o SSID e a senha do seu WiFi doméstico, e ele consegue conectar a essa rede WiFi, então o ponto de acesso não aparecerá.
        - `expresslrs` é a senha para este ponto de acesso.

        ??? question "Onde está o ponto de acesso? (clique/toque para expandir)"
            Se você não encontrar o ponto de acesso, certifique-se de que o dispositivo que você está usando é capaz de conectar a redes WiFi de 2.4GHz. Além disso, tente colocar os dispositivos mais próximos.
                
            Se você ainda não conseguir encontrar o ponto de acesso, é provável que você o tenha configurado com o seu SSID e senha de WiFi antes, e ele tenha se conectado à sua rede WiFi.

        <br clear="right" />

    3. Carregue a Web UI no seu navegador usando estes endereços:
        - http://10.0.0.1/ - Se você conectou ao ponto de acesso `ExpressLRS TX`
            
            !!! Note
                Este endereço IP também é frequentemente usado por alguns roteadores. Computadores com conexão ethernet aos seus roteadores vão encontrar que esta página não carrega a Web UI do ExpressLRS e em vez disso carrega os painéis de configuração do roteador ou do modem do seu provedor de internet.

                Recomendamos desconectar-se da rede primeiro ou tentar um dispositivo diferente, por exemplo, smartphone ou tablet.
        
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

    4. O banner da Web UI deve dizer a você a versão de firmware flasheada no seu módulo TX.

        <figure markdown>
        ![Banner da Web UI](../../assets/images/web-banner.png)
        <figcaption>O banner da Web UI do ExpressLRS </figcaption>
        </figure>

<hr />

Depois de determinar a versão de firmware que está atualmente flasheada no seu módulo transmissor, você pode agora decidir se quer continuar usando-o como está ou atualizar para a versão mais recente.

!!! Info "Esquema de versionamento"
    O esquema de versionamento de firmware do ExpressLRS é baseado no [esquema de versionamento semântico](https://semver.org/).

    Uma versão é definida ou formatada como "Major.Minor.Patch"

        - major = novo recurso principal e/ou mudanças incompatíveis
        - minor = recursos menores ou melhorias e/ou novos targets
        - patch = correções de bugs
    
    Aquele primeiro número na string de versão deve corresponder entre um módulo TX e um receptor.
    Exemplos:

    - um módulo TX com string de versão 3.1.2 sincronizará e funcionará com um receptor com versão de firmware 3.0.1
    - um módulo TX com string de versão 3.2.0 NÃO sincronizará nem fará bind com um receptor com versão de firmware 2.4.0


Para a versão de firmware mais recente do ExpressLRS, confira a [página de Releases no GitHub](https://github.com/ExpressLRS/ExpressLRS/releases)

## Eu Sei a Versão. E Agora? {#i-know-the-version-what-now}

=== "I have an old version"

    Veja a [próxima página](../transmitters/updating.md) para o procedimento típico de atualização ou expanda a seção `Updating Transmitters` do menu à esquerda como mostrado abaixo.

    <figure markdown>
    ![Menu Atualização de transmissores](../../assets/images/menusectionUpdatingTransmitters.png)
    </figure>

    Você também pode usar a barra de busca no topo desta página para procurar o guia específico de atualização/flash para o seu módulo TX.

=== "I have a recent one"

    Veja o [procedimento de bind](../binding.md) para sincronizar o seu módulo TX com o seu receptor.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw.png
[WiFi Hotspot]: ../../assets/images/WifiHotspotTX.png
