---
template: main.html
description: Guia de flashing para o receptor Jumper R9 Mini baseado em STM32 900MHz via STLink.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atenção"
    O ExpressLRS 4.x não suporta mais hardware baseado em STM32. Isso inclui o Happymodel PP, ES915 Tx e Rx, os primeiros NamimnoRC Flash e Voyager, hardware FrSky R9, SIYI e ImmersionRC.

    Os recursos de computação limitados da plataforma STM32 e as lacunas de recursos (WiFi, Bluetooth, Backpacks) resultaram em uma versão inferior do ExpressLRS que exigia uma carga de manutenção desproporcional para a equipe de desenvolvimento.

## Flashing/Atualização do Firmware do seu Receptor {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note "Nota"
        A única maneira de flashear o Jumper R9 Mini para o ExpressLRS pela primeira vez é usando o STLink. Este é um processo de mão única. Não há como voltar ao firmware de fábrica após o flashing.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Desconecte o Receptor da sua controladora de voo.

    2. Ligue o Receptor a um dongle STLink V2. Conecte `+ ao 3v3`, `- ao GND`, `C ao CLK` e `D ao DIO`.

        <figure markdown>
        ![Jumper R9 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/r900mini-rx/r900mini-side2-closeup.jpg){ style="display: block; margin-left: auto; margin-right: auto; width:70%;" }
        <figcaption>Jumper R9 Mini</figcaption>
        </figure>

        Como esses pinos são tão pequenos, uma opção é soldar fios apenas no CLK e no DIO e então alimentar o receptor pelo pino 5v com uma fonte de alimentação externa. Conecte - (Gnd) tanto à fonte de alimentação quanto ao dongle STLink.

    3. Desative o 'Readout Protection'. Para isso, baixe o [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) e siga este rápido [vídeo de como fazer](https://youtu.be/SEYQ1HpRmk0). Ou, alternativamente, no linux você pode usar o [OpenOCD](../../software/open-ocd.md).

        Vídeo de como fazer:

        <figure markdown>
        <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/SEYQ1HpRmk0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
        </figure>

    4. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

        <br clear="right" />
    5. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `Jumper 900 MHz`

        - Device: 
            - `Jumper 900 Mini RX`

    6. Defina o método de flashing como `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
        </figure>

    7. Defina as [firmware options] para o seu dispositivo.
        - Regulatory Domain (Obrigatório. Escolha o domínio adequado para o local ou país onde você está voando).
        - Binding Phrase (Opcional, mas altamente recomendada. Anote esta frase, pois ela deve ser a mesma nos seus outros dispositivos, caso contrário eles não farão bind nem sincronizarão).

    8. Clique no botão ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
          
    9. Aguarde o processo terminar. Uma barra verde de sucesso aparecerá no ExpressLRS Configurator.

    10. O LED no Receptor deve retornar ao padrão de LED de Piscagem Lenta depois de alguns segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

    11. Ligue o seu receptor novamente à sua controladora de voo. Conecte RX2 e TX2 (você vai precisar soldar nos pinos do STM32; veja o passo 2 acima) a uma controladora de voo. Configure a sua controladora de voo conforme o [FC Configuration Guide].

=== "via Passthrough"

    !!! note "Nota"
        Este método só pode ser usado para ATUALIZAR o firmware ExpressLRS em um Jumper R9 mini.

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Certifique-se de ter feito a sua [Ligação do receptor][Receiver Wiring] corretamente e que a sua controladora de voo está [Configured]. Além disso, certifique-se de que os [bootloaders] já estejam flasheados no seu receptor R9 quando aplicável.

        !!! Warning "Passo Importante!"
            Este é um passo importante e garante o sucesso da atualização. Se você não fez estes, VOLTE para essas páginas.

        - Desconecte e feche o seu app de Configuração da FC (Betaflight Configurator, INAV Configurator, etc).
        - Faça um power-cycle na controladora de voo.
            - Se você conectou uma LiPo, desconecte-a.
            - Desconecte e reconecte o cabo USB da sua controladora de voo ou do seu Computador.
            - Se você tiver que conectar uma LiPo para ligar o seu Receptor, certifique-se de ter algum fluxo de ar soprando sobre o seu Video Transmitter (VTX). Você também pode desconectá-lo temporariamente da controladora de voo.

    2. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

        <br clear="right" />
    3. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `Jumper 900 MHz`

        - Device: 
            - `Jumper 900 Mini RX`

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

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Receiver Wiring]: ../receivers/wiring-up.md
[Configured]: ../receivers/configuring-fc.md
[FC Configuration Guide]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
