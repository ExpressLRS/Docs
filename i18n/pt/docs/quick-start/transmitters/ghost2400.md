---
template: main.html
description: Guia de flashing para o módulo TX ImmersionRC Ghost 2.4GHz baseado em STM32 via STLink.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atenção"
    O ExpressLRS 4.x não suporta mais hardware baseado em STM32. Isso inclui o Happymodel PP, ES915 Tx e Rx, os primeiros NamimnoRC Flash e Voyager, hardware FrSky R9, SIYI e ImmersionRC.

    Os recursos de computação limitados da plataforma STM32 e as lacunas de recursos (WiFi, Bluetooth, Backpacks) resultaram em uma versão inferior do ExpressLRS que exigia uma carga de manutenção desproporcional para a equipe de desenvolvimento.

## Flashing/Atualização do Firmware do Módulo TX {#flashingupdating-tx-module-firmware}

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! warning "Aviso"
        Este método é **irreversível**. Você não conseguirá voltar ao firmware ImmersionRC Ghost com este método. Você foi avisado!

    Guia em vídeo (10 min):
    
    <figure markdown>
    <iframe width="560" height="315" src="https://www.youtube.com/embed/fHxx2Cc3Hz0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
    </figure>

    1. Desmonte cuidadosamente o seu módulo TX para acessar a placa principal.

    2. Conecte o seu dongle STLink V2 aos pads mostrados nas imagens abaixo:

        - Ligue `3.3v`, `GND`, `CLK` e `DIO` aos seus respectivos pinos na sua peça a partir do StLink. (Você pode alimentar com o StLink, mas na segunda imagem o rádio é usado para alimentar o módulo).  

        <figure markdown>
        ![Guia de fiação do STLink](https://i.imgur.com/58wxHZe.png){ width=45% }
        ![STLink alimentado pelo rádio](https://i.imgur.com/vztruRj.png){ width=45% }
        </figure>

    3. Conecte o seu dongle STLink V2 à porta USB do seu computador. Certifique-se de que ele esteja sendo detectado corretamente.

    4. Antes do flashing, desative o `'Readout Protection'`. Para isso, baixe o [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) e siga este rápido [vídeo de como fazer](https://youtu.be/SEYQ1HpRmk0). Depois disso, você pode desconectar (Target -> Disconnect) e fechar o ST-Link Utility.

    5. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

        <br clear="right" />
    6. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category:
            - `ImmersionRC 2.4 GHz`

        - Device:
            - `Ghost 2.4GHz TX`
            - `Ghost Lite 2.4GHz TX`

    7. Defina o método de flashing como `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_TX_STLink.png)
        </figure>

    8. Defina as [opções de firmware](../firmware-options.md) para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).

    9. Clique no botão ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    11. Desconecte o dongle STLink V2 do PCB do módulo TX e remontar o módulo.
    12. Reconecte o seu módulo TX no seu rádio e, usando o [ExpressLRS Lua Script], verifique se a versão do firmware foi atualizada.

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    !!! info
        Este método requer OpenTX 2.3.12 ou mais recente; ou EdgeTX 2.4.0 ou mais recente.

        Este método só pode ser usado para ATUALIZAR o firmware em um módulo Ghost já convertido

    1. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

        <br clear="right" />
    2. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category:
            - `ImmersionRC 2.4 GHz`

        - Device:
            - `Ghost 2.4GHz TX`
            - `Ghost Lite 2.4GHz TX`

    3. Defina o método de flashing como `Stock_BL`

        <figure markdown>
        ![via BL](../../assets/images/Method_TX_StockBL.png)
        </figure>

    4. Defina as [opções de firmware](../firmware-options.md) para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).

    5. Clique no botão ++"Build"++.

        <figure markdown>
        ![Build]
        </figure>
        
    6. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    7. Uma pasta Temp será aberta com o arquivo **firmware.elrs**. Copie e cole o arquivo firmware.elrs no cartão SD do seu rádio (de preferência na pasta `/FIRMWARE` para acesso fácil).

    8. No seu rádio, abra o menu do sistema.  

        - Em rádios mais recentes, você pode pressionar a tecla ++"SYS"++ para abrir o menu do sistema
        - Em rádios mais antigos, ou rádios que só têm uma tecla de menu, pressione longamente a tecla ++context-menu++ para abrir o menu do sistema

    9. Usando a(s) tecla(s) ++"Page"++, navegue até a página SD-HC Card, role para baixo e abra a pasta `FIRMWARE` onde você pode encontrar o arquivo **firmware.elrs**.

    10. Destaque o arquivo e pressione e segure o botão ++"Enter"++ e selecione "Flash External ELRS". Aguarde o firmware ser gravado.

        ??? tip "Sem Sync (clique/toque para expandir)"
            - Certifique-se de ter atualizado o firmware OpenTX/EdgeTX do seu rádio para uma versão mais recente
            - Certifique-se de que o modelo atual selecionado no rádio esteja configurado para uso com o ExpressLRS. Veja o guia [Radio Preparation].

    11. Com o [ExpressLRS Lua Script] na página Tools, verifique se a versão do firmware foi atualizada.

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Radio Preparation]: tx-prep.md
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
