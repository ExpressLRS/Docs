---
template: main.html
description: Guia de flashing para o módulo TX NamimnoRC Voyager 900MHz baseado em STM32.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atenção"
    O ExpressLRS 4.x não suporta mais hardware baseado em STM32. Isso inclui o Happymodel PP, ES915 Tx e Rx, os primeiros NamimnoRC Flash e Voyager, hardware FrSky R9, SIYI e ImmersionRC.

    Os recursos de computação limitados da plataforma STM32 e as lacunas de recursos (WiFi, Bluetooth, Backpacks) resultaram em uma versão inferior do ExpressLRS que exigia uma carga de manutenção desproporcional para a equipe de desenvolvimento.

## Flashing/Atualização do Firmware do Módulo TX {#flashingupdating-the-tx-module-firmware}

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    1. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

        <br clear="right" />
    2. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `NamimnoRC 900 MHz`

        - Device: 
            - `NamimnoRC Voyager 900MHz TX`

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

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! attention 
        Use este método somente se o firmware tiver sido corrompido.

    1. Desmonte o seu módulo TX para acessar a placa principal.

        <figure markdown>
            ![NamimnoRC Voyager Backside](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnoback.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

        <figure markdown>
            ![NamimnoRC Voyager cable](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/cable.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

    2. Conecte o seu dongle STLink V2 aos pads mostrados na imagem abaixo.

        <figure markdown>
        ![NamimnoRC Pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnopinout.png){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

    3. Conecte o seu dongle STLink V2 à porta USB do seu computador. Certifique-se de que ele esteja sendo detectado corretamente.

    4. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu módulo TX.

        <br clear="right" />
    5. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `NamimnoRC 900 MHz`

        - Device: 
            - `NamimnoRC Voyager 900MHz TX`

    6. Defina o método de flashing como `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_TX_STLink.png)
        </figure>

    7. Defina as [opções de firmware](../firmware-options.md) para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).

    8. Clique no botão ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    9. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    10. Desconecte o dongle STLink V2 do PCB do módulo TX e remontar o módulo.
    11. Reconecte o seu módulo TX no seu rádio e, usando o [ExpressLRS Lua Script], verifique se a versão do firmware foi atualizada.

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
