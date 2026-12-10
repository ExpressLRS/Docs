---
template: main.html
description: Guia de flashing para as variantes do módulo TX Happymodel ES24TX 2.4GHz (Lite, Slim Pro, Pro).
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! note 
    Este guia se aplica a todos os seguintes módulos TX HappyModel: ES24TX, ES24TX Lite, ES24TX Iron Man, ES24TX Slim Pro e ES24TX Pro Micro. Qualquer módulo com "Pro" no nome usa o target `_Pro_Series`.

!!! danger "Aviso"
    Se você estiver flasheando/atualizando o seu módulo TX via WiFi pela primeira vez a partir do firmware de fábrica, ou de um firmware mais antigo, para o firmware ExpressLRS 3.x, você primeiro precisará flasheá-lo para a versão 2.5.2 e depois flasheá-lo com o [arquivo](https://github.com/ExpressLRS/repartitioner/releases/download/1.0/repartitioner.bin) binário [Repartitioner](https://github.com/ExpressLRS/repartitioner) (clique com o botão direito, salvar como/salvar arquivo como). Caso ele reclame de Target Mismatch, basta clicar em `Flash Anyway`. Só então você poderá flashear para o firmware 3.x via WiFi.

    Joshua Bardwell tem um vídeo sobre isso [aqui](https://www.youtube.com/watch?v=2kcRi1cHejM).

    Atualizar para 3.x via UART ou ETX Passthrough não requer o firmware 2.5.2 nem o Repartitioner.

## Flashing/Atualização do Firmware do seu Módulo TX {#flashingupdating-your-tx-module-firmware}

=== "via WiFi"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_TX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "Fique ligado!"
            Esta opção só é possível se você não flasheou nem configurou previamente o seu módulo TX com o SSID e a senha do seu WiFi doméstico, ou se ele não consegue conectar a essa rede WiFi porque o roteador está desligado ou inacessível.

        1. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
            ![Configurator Release]{ align=right }

            - Certifique-se de que `Official Releases` está ativo na aba horizontal.
            - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

            <br clear="right" />

        2. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

            - Device Category: 
                - `Happymodel 2.4 GHz`

            - Device:
                - `HappyModel ES24 2.4GHz TX` para ES24TX (non-Pro Micro), ES24TX Lite, ES24TX Slim
                - `HappyModel ES24 Pro 2.4GHz TX` para ES24TX Pro Micro
                - `HappyModel ES24 Slim Pro 2.4GHz TX` para ES24TX Slim Pro

        3. Defina o método de flashing como `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        4. Defina as [opções de firmware](../firmware-options.md) para o seu dispositivo.
            - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
            - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
            - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
        5. Clique no botão ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Quando o processo de Build terminar, uma janela da pasta Temp contendo seus binários de firmware deve aparecer.

            ![Temp TX]{ align=right }

            - Não feche esta pasta Temp, porque é daqui que você pegará o seu firmware nos passos posteriores. Se você planeja usar o seu telefone ou tablet para carregar o arquivo de firmware mais tarde, copie o arquivo de firmware para o seu dispositivo.

            !!! tip "ATENÇÃO"
                Com o lançamento do ExpressLRS 3.3.0 e do ExpressLRS Configurator 1.6.0, apenas um arquivo aparecerá. Use o arquivo `firmware.bin` para os próximos passos.

            <br clear="right" />
            
        7. Pressione a tecla ++"SYS"++ no seu rádio para exibir o menu Tools, onde você pode encontrar os scripts Lua.
            - Rádios mais antigos ou aqueles com apenas uma tecla de menu devem pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
            - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.

        8. Role para baixo e selecione o script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](../transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.

        9. Pressione ++enter++ para carregá-lo.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](../transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.
        10. Role para baixo e selecione `WiFi Connectivity` e pressione ++enter++.
        11. Selecione `Enable WiFi` e pressione ++enter++.

            <figure markdown>
            ![Lua WiFi]
            </figure>

        12. A tela `WiFi Running` aparecerá. Seu módulo TX está agora no modo WiFi.
            - Não se preocupe se o script parar e mostrar um erro de sintaxe (Syntax Error). O módulo ainda está no modo WiFi. O erro de sintaxe pode ser porque você está usando um rádio mais antigo, um firmware EdgeTX/OpenTX mais antigo, ou ambos. Também pode ser porque o seu módulo TX está em uma versão de firmware anterior e você está usando um script Lua mais recente.

        13. Usando um dispositivo com capacidade WiFi, como o seu smartphone ou laptop, procure pelo ponto de acesso `ExpressLRS TX`. Conecte-se a este ponto de acesso.

            ![Ponto de acesso WiFi](../../assets/images/WifiHotspotTX.png){ align=right }

            - Se o seu módulo TX foi previamente flasheado com o SSID e a senha do seu WiFi doméstico, e ele consegue conectar a essa rede WiFi, então o ponto de acesso não aparecerá.
            - `expresslrs` é a senha para este ponto de acesso.

            ??? question "Onde está o ponto de acesso? (clique/toque para expandir)"
                Se você não encontrar o ponto de acesso, certifique-se de que o dispositivo que você está usando é capaz de conectar a redes WiFi de 2.4GHz. Além disso, tente colocar os dispositivos mais próximos.
                
                Se você ainda não conseguir encontrar o ponto de acesso, é provável que você o tenha configurado com o seu SSID e senha de WiFi antes, e ele tenha se conectado à sua rede WiFi.

            <br clear="right" />

        14. Depois de conectar ao ponto de acesso `ExpressLRS TX`, abra uma janela do navegador, digite o endereço IP `10.0.0.1` na barra de endereços e pressione ++enter++. A Web UI do ExpressLRS será carregada.
        15. Ative a aba `Update`.

            <figure markdown>
            ![TX update tab]
            </figure>

            - Se o seu módulo TX ainda estiver em uma versão de firmware anterior, então não há aba Update; em vez disso, você precisará rolar para baixo para encontrar a seção Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        16. Arraste e solte o arquivo de firmware da pasta Temp no campo File Upload.
            - Você também pode usar o botão Browse ou Choose File e procurar pelo arquivo você mesmo, especialmente se você o copiou/moveu para outro lugar em um passo anterior.
        17. Clique no botão ++"Update"++ para iniciar o procedimento de atualização.
        18. Aguarde o arquivo de firmware ser carregado e flasheado no seu dispositivo. Só leva um ou dois minutos, e você verá a mensagem de sucesso.

            <figure markdown>
            ![Success WiFi]
            </figure>

        19. No seu rádio, a tela `WiFi Running` deve desaparecer e você deve voltar ao menu WiFi Connectivity do script Lua ExpressLRS.
        20. Pressione longamente a tecla ++"RTN"++ para sair do script Lua ExpressLRS. Depois recarregue-o para verificar a versão do firmware ExpressLRS e confirmar que o seu módulo TX foi atualizado.

    === "Manual Upload via Local WiFi"

        !!! Info "Fique ligado!"
            Esta opção só é possível se você flasheou ou configurou previamente o seu módulo TX com o SSID e a senha do seu WiFi doméstico e o módulo consegue conectar a essa rede WiFi.

        1. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
            ![Configurator Release]{ align=right }

            - Certifique-se de que `Official Releases` está ativo na aba horizontal.
            - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

            <br clear="right" />
        2. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

            - Device Category: 
                - `Happymodel 2.4 GHz`

            - Device:
                - `HappyModel ES24 2.4GHz TX` para ES24TX (non-Pro Micro), ES24TX Lite, ES24TX Slim
                - `HappyModel ES24 Pro 2.4GHz TX` para ES24TX Pro Micro
                - `HappyModel ES24 Slim Pro 2.4GHz TX` para ES24TX Slim Pro

        3. Defina o método de flashing como `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        4. Defina as [opções de firmware](../firmware-options.md) para o seu dispositivo.
            - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
            - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
            - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
        5. Clique no botão ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Quando o processo de Build terminar, uma janela da pasta Temp contendo seus binários de firmware deve aparecer.
            ![Temp TX]{ align=right }

            - Não feche esta pasta Temp, porque é daqui que você pegará o seu firmware nos passos posteriores. Se você planeja usar o seu telefone ou tablet para carregar o arquivo de firmware mais tarde, copie o arquivo de firmware para o seu dispositivo.

            !!! tip "ATENÇÃO"
                Com o lançamento do ExpressLRS 3.3.0 e do ExpressLRS Configurator 1.6.0, apenas um arquivo aparecerá. Use o arquivo `firmware.bin` para os próximos passos.

            <br clear="right" />
        7. Pressione a tecla ++"SYS"++ no seu rádio para exibir o menu Tools, onde você pode encontrar os scripts Lua.
            - Rádios mais antigos ou aqueles com apenas uma tecla de menu devem pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
            - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.

        8. Role para baixo e selecione o script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](../transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.

        9. Pressione ++enter++ para carregá-lo.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](../transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.
        10. Role para baixo e selecione `Wifi Connectivity` e pressione ++enter++.
        11. Selecione `Enable WiFi` e pressione ++enter++.
            
            <figure markdown>
            ![Lua WiFi]
            </figure>

        12. A tela `WiFi Running` aparecerá. Seu módulo TX está agora no modo WiFi.
            - Não se preocupe se o script parar e mostrar um erro de sintaxe (Syntax Error). O módulo ainda está no modo WiFi. O erro de sintaxe pode ser porque você está usando um rádio mais antigo, um firmware EdgeTX/OpenTX mais antigo, ou ambos. Também pode ser porque o seu módulo TX está em uma versão de firmware anterior e você está usando um script Lua mais recente.

        13. Com o seu módulo agora no modo WiFi e ele tendo conseguido conectar à sua rede WiFi local, abra uma janela do navegador em qualquer dispositivo com capacidade WiFi que também esteja conectado à mesma rede WiFi local. Digite o endereço http://elrs_tx.local na barra de endereços do seu navegador. A Web UI do ExpressLRS deve ser carregada.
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

        14. Ative a aba `Update`.

            <figure markdown>
            ![TX update tab]
            </figure>

            - Se o seu módulo TX ainda estiver em uma versão de firmware anterior, então não há aba Update; em vez disso, você precisará rolar para baixo para encontrar a seção Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        15. Arraste e solte o arquivo de firmware da pasta Temp no campo File Upload.
            - Você também pode usar o botão Browse ou Choose File e procurar pelo arquivo você mesmo, especialmente se você o copiou/moveu para outro lugar em um passo anterior.
        16. Clique no botão ++"Update"++ para iniciar o procedimento de atualização.
        17. Aguarde o arquivo de firmware ser carregado e flasheado no seu dispositivo. Só leva um ou dois minutos, e você verá a mensagem de sucesso.

            <figure markdown>
            ![Success WiFi]
            </figure>

        18. No seu rádio, a tela `WiFi Running` deve desaparecer e você deve voltar ao menu WiFi Connectivity do script Lua ExpressLRS.
        19. Pressione longamente a tecla ++"RTN"++ para sair do script Lua ExpressLRS. Depois recarregue-o para verificar a versão do firmware ExpressLRS e confirmar que o seu módulo TX foi atualizado.

    === "Auto Upload"

        !!! Info "Fique ligado!"
            Esta opção só é possível se você flasheou ou configurou previamente o seu módulo TX com o SSID e a senha do seu WiFi doméstico e o módulo consegue conectar a essa rede WiFi.
            
            O MDNS também deve estar funcionando para que o seu navegador possa resolver o endereço http://elrs_tx.local e carregar a Web UI do ExpressLRS a partir desse endereço.

        1. Pressione a tecla ++"SYS"++ no seu rádio para exibir o menu Tools, onde você pode encontrar os scripts Lua.
            - Rádios mais antigos ou aqueles com apenas uma tecla de menu devem pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
            - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.

        2. Role para baixo e selecione o script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Se o script não for encontrado em lugar nenhum, baixe-o [desta página](../transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu rádio.

        3. Pressione ++enter++ para carregá-lo.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Se o script ficar preso em uma tela "Loading...", volte à página [Radio Preparation](../transmitters/tx-prep.md) e certifique-se de ter configurado seu rádio corretamente para uso com o ExpressLRS.
        4. Role para baixo e selecione `Wifi Connectivity` e pressione ++enter++.
        5. Selecione `Enable WiFi` e pressione ++enter++.
            
            <figure markdown>
            ![Lua WiFi]
            </figure>
            
        6. A tela `WiFi Running` aparecerá. Seu módulo TX está agora no modo WiFi.
            - Não se preocupe se o script parar e mostrar um erro de sintaxe (Syntax Error). O módulo ainda está no modo WiFi. O erro de sintaxe pode ser porque você está usando um rádio mais antigo, um firmware EdgeTX/OpenTX mais antigo, ou ambos. Também pode ser porque o seu módulo TX está em uma versão de firmware anterior e você está usando um script Lua mais recente.
        7. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
            ![Configurator Release]{ align=right }

            - Certifique-se de que `Official Releases` está ativo na aba horizontal.
            - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

            <br clear="right" />
        8. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

            - Device Category: 
                - `Happymodel 2.4 GHz`

            - Device:
                - `HappyModel ES24 2.4GHz TX` para ES24TX (non-Pro Micro), ES24TX Lite, ES24TX Slim
                - `HappyModel ES24 Pro 2.4GHz TX` para ES24TX Pro Micro
                - `HappyModel ES24 Slim Pro 2.4GHz TX` para ES24TX Slim Pro

        9. Defina o método de flashing como `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        10. Defina as [opções de firmware](../firmware-options.md) para o seu dispositivo.
            - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
            - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
            - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
        11. Clique no botão ++"Flash"++.

            <figure markdown>
            ![Flash]
            </figure>
        
        12. Aguarde o carregamento terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

            <figure markdown>
            ![Log de atualização WiFi](../../assets/images/WifiUpdateLog.png)
            </figure>

        13. No seu rádio, a tela `WiFi Running` deve desaparecer e você deve voltar ao menu WiFi Connectivity do script Lua ExpressLRS.
        14. Pressione longamente a tecla ++"RTN"++ para sair do script Lua ExpressLRS. Depois recarregue-o para verificar a versão do firmware ExpressLRS e confirmar que o seu módulo TX foi atualizado.

=== "via UART"

    <figure markdown>
    ![via UART](../../assets/images/Method_TX_UART.png)
    </figure>

    1. Conecte o seu módulo TX ao seu computador via um cabo de dados USB. Melhor se você o remover do seu rádio.
        - Para esses módulos TX, você terá que remover a tampa frontal para acessar a porta USB e/ou os dipswitches/blocos de jumper.
    2. Verifique se o seu módulo TX está sendo detectado corretamente como um dispositivo USB-para-UART.

        ![CP210x]{ align=right }

        - Usuários de Windows podem verificar via Gerenciador de Dispositivos, no agrupamento de dispositivos Ports.
        - Drivers serão necessários se o módulo TX não estiver sendo detectado corretamente. Isso é indicado por um triângulo de advertência amarelo :material-alert-outline: no Gerenciador de Dispositivos.
        - Você pode baixar os drivers daqui: [Drivers CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers?tab=downloads)
            - Usuários de Windows devem baixar o pacote `CP210x Windows Drivers` para uma instalação mais fácil. Descompacte/extraia o conteúdo do pacote e execute o assistente de instalação.

        <br clear="right" />
    3. Esses módulos TX têm switches para alterar como a porta USB interage com os diferentes componentes no módulo. Certifique-se de defini-lo na posição para "Flashear o módulo TX via UART".

        <figure markdown>
        ![JumperFS](../../assets/images/jumper-es24Micro.png)
        <figcaption>ES24TX Full Size, Non Pro</figcaption>
        </figure>

        <figure markdown>
        ![JumperLite](../../assets/images/jumper-es24Lite.png)
        <figcaption>ES24TX Lite, for Jumper T-Lite</figcaption>
        </figure>

        <figure markdown>
        ![DipswitchSlim](../../assets/images/dipswitch-es24slim.png)
        <figcaption>ES24TX Slim, Iron Man</figcaption>
        </figure>

        <figure markdown>
        ![DipswitchSlimPro](../../assets/images/dipswitch-es24slimPro.png)
        <figcaption>ES24TX Slim Pro</figcaption>
        </figure>

        <figure markdown>
        ![DipswitchPro](../../assets/images/dipswitch-Pro.png)
        <figcaption>ES24TX Pro 1W</figcaption>
        </figure>

    4. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

        <br clear="right" />
    5. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `Happymodel 2.4 GHz`

        - Device:
            - `HappyModel ES24 2.4GHz TX` para ES24TX (non-Pro Micro), ES24TX Lite, ES24TX Slim
            - `HappyModel ES24 Pro 2.4GHz TX` para ES24TX Pro Micro
            - `HappyModel ES24 Slim Pro 2.4GHz TX` para ES24TX Slim Pro

    6. Defina o método de flashing como `UART`

        <figure markdown>
        ![via UART](../../assets/images/Method_TX_UART.png)
        </figure>

    7. Defina as [opções de firmware](../firmware-options.md) para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).
        - Credenciais da rede WiFi local (Opcional. Serão usadas da próxima vez que o dispositivo entrar no modo WiFi).
    8. Clique no botão ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    9. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.
    10. Desconecte o seu módulo do USB. Retorne qualquer dipswitch ou bloco de jumper à sua posição de "Normal Operation".
    11. Reanexe a tampa do módulo TX, certificando-se de que nenhum fio esteja sendo pinçado e que o pigtail da antena esteja conectado corretamente.
    12. Reconecte o seu módulo TX no compartimento de módulo externo do seu rádio.
    13. Usando o [ExpressLRS Lua Script] do menu Tools, verifique se a versão do firmware foi atualizada.

[Lua Script]: ../../assets/images/lua1.jpg
[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp TX]: ../../assets/images/build-temp-tx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[TX update tab]: ../../assets/images/web-update-tx.png
[Success WiFi]: ../../assets/images/txmoduleWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
