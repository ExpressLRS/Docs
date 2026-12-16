---
template: main.html
description: Guia de flashing para os módulos TX de 900MHz baseados em STM32 FrSky R9M e R9M Lite Pro.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atenção"
    O ExpressLRS 4.x não suporta mais hardware baseado em STM32. Isso inclui o Happymodel PP, ES915 Tx e Rx, os primeiros NamimnoRC Flash e Voyager, hardware FrSky R9, SIYI e ImmersionRC.

    Os recursos de computação limitados da plataforma STM32 e as lacunas de recursos (WiFi, Bluetooth, Backpacks) resultaram em uma versão inferior do ExpressLRS que exigia uma carga de manutenção desproporcional para a equipe de desenvolvimento.

!!! warning
    O R9M Lite Pro **não pode** ser flasheado via OpenTX ou EdgeTX (método Stock_BL) e, portanto, requer um STLink v2 para flashear. Veja o guia [abaixo](#via-stlink)

## Flashing/Atualização do Firmware do Módulo TX {#flashingupdating-tx-module-firmware}

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    !!! info
        Este método requer OpenTX 2.3.12 ou mais recente; ou EdgeTX 2.4.0 ou mais recente.

    1. Baixe e salve [`r9m_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9m_elrs_bl.frk?raw=true)(14kb) no cartão SD do seu rádio, na pasta `/FIRMWARE`.

    2. Flashe o arquivo `r9m_elrs_bl.frk` no seu módulo TX:

        - Acesse o menu do sistema no seu rádio.  
            - Em rádios mais recentes, você pode pressionar a tecla ++"SYS"++ para abrir o menu do sistema
            - Em rádios mais antigos, ou rádios que só têm uma tecla de menu, pressione longamente a tecla ++context-menu++ para abrir o menu do sistema
        - Usando a(s) tecla(s) ++"Page"++, navegue até a página SD-HC Card.
        - Role para baixo e abra a pasta `FIRMWARE` onde você pode encontrar o arquivo **r9m_elrs_bl.frk**.
        - Flashe o arquivo frk segurando a tecla ++"Enter"++ e selecionando "Flash external module"

        !!! info "Para sua informação"
            Você só precisa flashear o Bootloader UMA VEZ. Depois que ele é flasheado no módulo, você **não** precisa reflasheá-lo em cada atualização.

        Guia em vídeo:
        <figure markdown>
        <iframe width="560" height="315" src="https://www.youtube.com/embed/DG3f-lnNlms" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
        </figure>

    3. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

        <br clear="right" />
    4. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `FrSky 900 MHz`

        - Device:
            - `FrSky R9M 900MHz TX`
            - `FrSky R9M Lite 900MHz TX`

    5. Defina o método de flashing como `Stock_BL`

        <figure markdown>
        ![via BL](../../assets/images/Method_TX_StockBL.png)
        </figure>

    6. Defina as [opções de firmware](../firmware-options.md) para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).

    7. Clique no botão ++"Build"++.

        <figure markdown>
        ![Build]
        </figure>
        
    8. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    9. Uma pasta Temp será aberta com o arquivo **firmware.elrs**. Copie e cole o arquivo firmware.elrs no cartão SD do seu rádio (de preferência na pasta `/FIRMWARE` para acesso fácil).

    10. No seu rádio, abra o menu do sistema.  

        - Em rádios mais recentes, você pode pressionar a tecla ++"SYS"++ para abrir o menu do sistema
        - Em rádios mais antigos, ou rádios que só têm uma tecla de menu, pressione longamente a tecla ++context-menu++ para abrir o menu do sistema

    11. Usando a(s) tecla(s) ++"Page"++, navegue até a página SD-HC Card, role para baixo e abra a pasta `FIRMWARE` onde você pode encontrar o arquivo **firmware.elrs**.

    12. Destaque o arquivo e pressione e segure o botão ++"Enter"++ e selecione "Flash External ELRS". Aguarde o firmware ser gravado.

        ??? tip "Sem Sync (clique/toque para expandir)"
            - Certifique-se de ter atualizado o firmware OpenTX/EdgeTX do seu rádio para uma versão mais recente
            - Certifique-se de que o modelo atual selecionado no rádio esteja configurado para uso com o ExpressLRS. Veja o guia [Radio Preparation].

    13. Com o [ExpressLRS Lua Script] na página Tools do menu do sistema, verifique se a versão do firmware foi atualizada.

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! warning "Aviso"
        Este método é **irreversível**. Você não conseguirá voltar ao firmware FrSky com este método. Você foi avisado!

    1. Desmonte cuidadosamente o seu módulo TX para acessar a placa principal.

    2. Conecte o seu dongle STLink V2 aos pads mostrados nas imagens abaixo:

        <figure markdown>
        ![STLink do R9M](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/FrSky%20R9M%20(2018%20model)%20st%20link%20connection.png)
        <figcaption>Conexão STLink do R9M</figcaption>
        </figure>

        <figure markdown>
        ![R9M Lite](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS/de61d9f59d5b606ccd5b92ceb5f666d33646c938/img/stlink_connection_r9m_lite.JPG)
        <figcaption>Conexão STLink do R9M Lite</figcaption>
        </figure>

        <figure markdown>
        ![R9M Lite Pro](../../assets/images/R9LitePro-STLINK.jpg)
        <figcaption>Conexão STLink do R9M Lite Pro</figcaption>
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
            - `FrSky 900 MHz`

        - Device:
            - `FrSky R9M 900MHz TX`
            - `FrSky R9M Lite 900MHz TX`
            - `FrSky R9M Lite Pro 900MHz TX`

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

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Radio Preparation]: tx-prep.md
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
