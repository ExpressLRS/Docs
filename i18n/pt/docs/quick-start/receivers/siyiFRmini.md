---
template: main.html
description: Guia de flashing para o receptor SIYI FR Mini baseado em STM32 via STLink.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atenção"
    O ExpressLRS 4.x não suporta mais hardware baseado em STM32. Isso inclui o Happymodel PP, ES915 Tx e Rx, os primeiros NamimnoRC Flash e Voyager, hardware FrSky R9, SIYI e ImmersionRC.

    Os recursos de computação limitados da plataforma STM32 e as lacunas de recursos (WiFi, Bluetooth, Backpacks) resultaram em uma versão inferior do ExpressLRS que exigia uma carga de manutenção desproporcional para a equipe de desenvolvimento.

!!! note "Nota"
    Isto só é garantido que funcione na v3.0 do receptor.

## Flashing/Atualização do Firmware do seu Receptor {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note "Nota"
        A única maneira de flashear o FR Mini para o ExpressLRS pela primeira vez é usando o STLink. Este é um processo de mão única, não há como voltar ao firmware de fábrica após o flashing.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Desconecte o Receptor da sua controladora de voo.

    2. Ligue o Receptor a um dongle STLink V2. Encontre os pads CLK, DIO, RST, 3v3(VDD) e Gnd e ligue-os aos pinos correspondentes do dongle.

        !!! warning "AVISO"
            VDD é 3.3v SOMENTE! Não conecte 5v aqui! :fire:

        <figure markdown>
        ![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-12.JPG)
        </figure>

        <figure markdown>
        ![stlink](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-13.JPG)
        <figcaption>Siyi FR Mini</figcaption>
        </figure>

    3. Inicie o [ExpressLRS Configurator](../installing-configurator.md) no seu computador.
        ![Configurator Release]{ align=right }

        - Certifique-se de que `Official Releases` está ativo na aba horizontal.
        - Certifique-se de selecionar a versão lançada que você quer flashear no seu Receptor.

        <br clear="right" />
    4. Selecione a Categoria de Dispositivo e o target de dispositivo correspondentes ao seu hardware.

        - Device Category: 
            - `SIYI 2.4 GHz`

        - Device: 
            - `SIYI FM30 Mini 2.4GHz RX`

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

        | controladora de voo | Receptor FR Mini |
        |---|---|
        | 5V | VDD |
        | GND | GND |
        | RX | TX2 |
        | TX | RX2 |

        <figure markdown>
        ![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-16.JPG)
        </figure>

        <figure markdown>
        ![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-17.JPG)
        </figure>

    Obrigado a [@JupaCreations](http://www.jupacreations.com/) pela contribuição.

=== "via Passthrough"

    !!! note "Nota"
        Este método só pode ser usado para ATUALIZAR o firmware ExpressLRS em um FRmini.

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Certifique-se de ter feito a sua [Ligação do receptor][Receiver Wiring] corretamente e que a sua controladora de voo está [Configured]. Além disso, certifique-se de que os [bootloaders] já estejam flasheados no seu receptor R9 quando aplicável.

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
            - `SIYI 2.4 GHz`

        - Device: 
            - `SIYI FM30 Mini 2.4GHz RX`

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
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
