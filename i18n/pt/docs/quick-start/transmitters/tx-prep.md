---
template: main.html
description: Prepare o seu handset para o ExpressLRS com este guia de configuração.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Módulos ExpressLRS Externos {#external-expresslrs-modules}

Insira ou conecte o seu módulo transmissor ExpressLRS externo no compartimento de módulos do seu rádio, certificando-se de que nenhum pino esteja dobrado ou faltando. Módulos ExpressLRS externos exigem três (3) pinos para funcionar: VCC/VBAT, GND e S.Port/Dados/Sinal.

<figure markdown>
![Pinout do bay externo Micro](../../assets/images/pinout-extmicro.jpg)
<figcaption>Pinout do bay externo Micro</figcaption>
</figure>

<figure markdown>
![Pinout do bay externo Nano](../../assets/images/pinout-extnano.jpg)
<figcaption>Pinout do bay externo Nano</figcaption>
</figure>

## Módulos ExpressLRS Internos {#internal-expresslrs-modules}

Certifique-se de que você realmente tem um módulo ExpressLRS interno no seu rádio novinho. Os handsets a seguir vêm em variantes ELRS (ExpressLRS) ou 4-em-1; alguns vêm com uma terceira (CC2500). Somente a variante ELRS funciona com o ExpressLRS. As outras não funcionarão, pois têm um hardware diferente incompatível com o ExpressLRS.

- RadioMaster TX16S Mark II (ELRS, 4-em-1 CC2500) - A variante ExpressLRS terá um adesivo ELRS na caixa.
- RadioMaster TX12 Mark II (ELRS, 4-em-1, CC2500) - A variante ExpressLRS terá um adesivo ELRS na caixa e um adesivo ELRS azul no compartimento de módulos JR.
- RadioMaster Zorro (ELRS, 4-em-1, CC2500) - A variante ExpressLRS terá um adesivo ELRS na caixa.
- RadioMaster Boxer (ELRS, 4-em-1, CC2500) - A variante ExpressLRS terá um adesivo ELRS na caixa e um adesivo ELRS azul dentro do compartimento da bateria.
- RadioMaster Pocket (ELRS, CC2500) - A variante ExpressLRS terá um adesivo ELRS na caixa e um adesivo ELRS azul dentro do rádio.
- RadioMaster MT12 (ELRS, 4-em-1) - A variante ExpressLRS terá um adesivo ELRS na caixa e um adesivo ELRS azul no compartimento da bateria.
- Jumper T-Lite V2 (ELRS, 4-em-1, CC2500)  
- Jumper T-Pro V1/V2 (ELRS, 4-em-1)
- BetaFPV Lite Radio 3 Pro (ELRS, CC2500) - Um adesivo com o código de barras na parte inferior da caixa deve dizer a você se é uma variante ELRS ou a variante CC2500.

<figure markdown>
![Marcação ELRS interna](../../assets/images/ELRS-variant-Box.jpg)
<figcaption>Exemplo de adesivo em handset/rádios RadioMaster</figcaption>
</figure>

A FlySky também está agora oferecendo handsets com um módulo interno compatível com ExpressLRS, como o PA01. Lotes iniciais do rádio vêm com firmware AFHDS3 e podem ser convertidos para ExpressLRS via [ferramenta online](https://firmwareswitcher.flyskytech.com/en) da FlySky na aba RF Firmware, ou simplesmente flasheando via ExpressLRS Configurator ou Web Flasher.

## Sistema Operacional do Rádio {#radio-operating-system}

O ExpressLRS **exige** CRSFShot ou Mixer Sync para garantir suporte total a taxas de pacotes altas. Você deve ter o [OpenTX 2.3.12](https://www.open-tx.org/2021/06/14/opentx-2.3.12) ou mais recente, ou o [EdgeTX 2.4.0](https://github.com/EdgeTX/edgetx/releases/tag/v2.4.0) ou mais recente; essas versões têm suporte total a CRSFShot/Mixer Sync.

!!! note "Atualização do EdgeTX 3.0"
    O EdgeTX 3.0 trará mudanças em como os rádios com tela colorida são navegados. Por favor, consulte o manual do usuário do EdgeTX para essas mudanças.

Para determinar a versão do sistema operacional do seu rádio, carregue a página Version do menu do sistema do seu rádio:

1. Pressione a tecla ++"SYS"++.
    - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
    - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.
2. Pressione a tecla ++"PAGE"++ até chegar à página Version.

<figure markdown>
![Tecla do sistema](../../assets/images/SystemKey.jpg)
<figcaption>Tecla do sistema; pressione brevemente para acessar o menu do sistema</figcaption>
</figure>

<figure markdown>
![Tecla de menu](../../assets/images/MenuKey.jpg)
<figcaption>Tecla de menu; pressione longamente para acessar o menu do sistema</figcaption>
</figure>

Se você tem uma versão mais antiga, por favor atualize primeiro o SO do seu rádio para pelo menos as versões mencionadas. Consulte o Procedimento de Atualização do Sistema Operacional do Rádio se você não souber como fazer isso.

O ExpressLRS recomenda fortemente o [EdgeTX](https://github.com/EdgeTX/edgetx/releases) para a melhor experiência e compatibilidade. O EdgeTX introduziu opções das quais handsets de rádio antigos e novos se beneficiam, como o One Bit Sample Mode (principalmente para rádios FrSky antigos como o X9D e o QX7) e Mega Bauds (baud rates maiores que 400K).

??? Tip "Procedimento de Atualização do EdgeTX Mais Simples (clique/toque para expandir)"
    1. Visite http://buddy.edgetx.org/.
    2. Selecione a versão do EdgeTX e o modelo do rádio que você quer atualizar na coluna do lado esquerdo.
    3. Clique no botão ++"Download .bin"++ na parte inferior da página.
    4. Salve o arquivo de firmware no cartão SD do seu rádio, dentro da pasta `Firmware`.
    5. Reinicie o rádio no modo DFU/Bootloader.
        - Comece desligando o seu rádio.
        - Pressione e segure os dois switches de trim horizontais e depois pressione o botão de energia. A tela deve acender. Solte os botões.
        - Alguns rádios têm um procedimento diferente, como o BetaFPV Lite Radio 3 Pro. Consulte o manual para os passos para colocá-lo neste modo DFU/Bootloader.
    6. Selecione `Write Firmware`.
    7. Navegue até o arquivo de firmware do EdgeTX que você acabou de baixar.
    8. Siga as instruções na tela.
    9. Quando a gravação estiver concluída, reinicie o rádio.
    10. Verifique a página Version do rádio para confirmar que você tem a versão de que precisa.

Confira [esta página](https://manual.edgetx.org/installing-and-updating-edgetx) para as instruções de instalação do EdgeTX se você está vindo do OpenTX ou atualizando de uma versão anterior do EdgeTX.

## Configurações do Rádio {#radio-settings}

### Baud Rate Serial {#serial-baud-rate}

A baud rate é a velocidade na qual (neste caso) o módulo transmissor e o handset de rádio se comunicam. Ela é medida em bits por segundo. Baud rates comuns incluem 115200bps (às vezes mostrado como 115K) e 400000bps (às vezes mostrado como 400K).

Uma baud rate mais rápida ou mais alta significa que o módulo e o rádio podem falar muito mais rápido, reduzindo ainda mais a latência de ponta a ponta do sistema. No entanto, nem todos os handsets ou módulos transmissores são capazes de baud rates mais altas, pois isso depende muito do hardware.

Dependendo do firmware que está rodando no seu handset, você pode alterar a configuração de baud rate para atender melhor ao seu conjunto.  

Para chegar à configuração de baud rate no seu rádio:

=== "EdgeTX, Internal Module"

    1. Pressione a tecla ++"SYS"++.  
        - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
        - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do sistema.
    2. Pressione a tecla ++"PAGE"++ até chegar à página Hardware.
    3. Role para baixo até chegar à configuração `Baudrate`.
    4. Pressione a tecla ++enter++.
    5. Use a roda de rolagem para alterar e selecionar a `Baudrate` que você quer usar.
    6. Pressione a tecla ++enter++ uma vez para aplicar as alterações.
    7. Reinicie o rádio (desligue-o e ligue-o novamente).

    <figure markdown>
    ![Baudrate](../../assets/images/txprep-clr-hardware.jpg)
    <figcaption>Configuração de Baudrate no EdgeTX para módulos ExpressLRS internos</figcaption>
    </figure>

=== "EdgeTX, External Module"

    1. Pressione a tecla ++"MDL"++.  
        - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar brevemente a tecla ++context-menu++ para acessar o menu do modelo.
        - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do modelo.
    2. Pressione a tecla ++"PAGE"++ até chegar à página Model Setup. Em rádios com tela colorida, isto não deve ser necessário.
    3. Role para baixo até chegar às configurações de External RF.
    4. Selecione a configuração `Baudrate`.
    5. Pressione a tecla ++enter++.
    6. Use a roda de rolagem para alterar e selecionar a `Baudrate` que você quer usar.
    7. Pressione a tecla ++enter++ uma vez para aplicar as alterações.
    8. Reinicie o rádio (desligue-o e ligue-o novamente).

    <figure markdown>
    ![ExternalRF colorido](../../assets/images/txprep-clr-externalRF.jpg)
    <figcaption>Configuração de Baudrate no EdgeTX para módulos ExpressLRS externos</figcaption>
    </figure>

=== "OpenTX"

    1. Pressione a tecla ++"SYS"++.  
        - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
        - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do sistema.
    2. Pressione a tecla ++"PAGE"++ até chegar à página Hardware.
    3. Role para baixo até chegar à configuração `Baudrate`.
        - Se você não vir esta configuração, isso significa que o seu rádio não suporta alterar a baud rate neste firmware e está travada em 400000.
    4. Pressione a tecla ++enter++.
    5. Use a roda de rolagem para alterar e selecionar a `Baudrate` que você quer usar.
    6. Pressione a tecla ++enter++ uma vez para aplicar as alterações.
    7. Reinicie o rádio (desligue-o e ligue-o novamente).

    <figure markdown>
    ![Baud Rate](https://fpvfrenzy.com/wp-content/uploads/2017/11/baud-rate.jpg)
    <figcaption>Configuração de Baudrate em rádios mais antigos</figcaption>
    </figure>

<hr />

#### Baud Rates Recomendadas {#recommended-baud-rates}

A baud rate mínima exigida depende da maior packet rate que você pretende rodar. A baud rate deve ser definida como:

- 400K (400000bps): para packet rates de 250Hz e menores. Esta configuração deve funcionar na maioria dos rádios e módulos TX.
- 921k (921000bps): para packet rates de 500Hz e menores.
- 1.87M (1870000bps): para packet rates F1000 e menores.

No entanto, há algumas exceções:

- O FrSky Taranis QX7 ACCST, o Horus X12S e o Horus X10S não conseguem rodar baud rate de 400K de forma confiável sem o [Crossfire Mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/).

- O FrSky Taranis X9D provou ser caprichoso mesmo com a baud rate padrão de 400K e se beneficiará da configuração One Bit Sample Mode e de um hardware mod. Veja [Solucionando problemas do X9D](../../hardware/x9d-troubleshooting.md) para mais detalhes.

Em outros rádios, você pode definir a baud rate acima de 400K, mas dependerá muito do módulo TX que você usará com ele.

#### Baud Rates Máximas Utilizáveis {#max-usable-baud-rates}

| Módulo TX Interno | Baud Rate Máxima | Notas |
| ---- | ---- | ---- |
| RadioMaster TX16S | 5.25M | |
| RadioMaster Zorro | 5.25M | |
| RadioMaster Boxer | 5.25M | |
| RadioMaster Pocket | 5.25M | |
| RadioMaster MT12 | 5.25M | |
| RadioMaster TX12 | 5.25M | |
| RadioMaster GX12 | 5.25M | Externo a 1.87M |
| RadioMaster TX15 | 5.25M | |
| RadioMaster TX16MK3 | 5.25M | |
| Jumper T-Lite V2 | 1.87M | Limitado pelo handset |
| Jumper T-Pro | 1.87M | Limitado pelo handset |
| Jumper T20 | 1.87M | Limitado pelo handset |
| Jumper T14 | 5.25M | |
| Jumper T15/Pro | 5.25M | |
| Jumper T12 Max | 5.25M | |
| BetaFPV Lite Radio 3 Pro | 1.87M | Limitado pelo handset |
| HelloRadio V16/R | 5.25M | |
| HelloRadio V14 | 5.25M | |
| HelloRadio V12 | 5.25M | |
| FlySky PA01 | 5.25M | |

| Módulo TX Externo | Baud Rate Máxima | Notas |
| ---- | ---- | ---- |
| Happymodel ES24TX (inc. slim, nano, etc) | 3.75M | |
| Happymodel ES24TX Pro/Slim Pro | 3.75M | |
| Happymodel ES900TX | 3.75M | |
| BetaFPV Micro & Nano (V1 & V2) | 3.75M| |
| BetaFPV SuperG | 3.75M | |
| RadioMaster Ranger (Micro & Nano included) | 3.75M | |
| RadioMaster Bandit (Micro & Nano included) | 3.75M | |
| RadioMaster Nomad | 3.75M | |
| Axisflying Thor | 3.75M | |
| EMAX Aeris OLED & Nano | 3.75M | |
| GEPRC LinkFlow | 3.75M | |
| BAYCK Dual-Band Gemini Micro & Nano | 3.75M | |
| BAYCK Dual-Band Nano | 3.75M | |
| Runcam Sirius | 3.75M | |
| NamimnoRC Flash/Voyager OLED | 3.75M | |
| Vantac Lite | 1.87M | |
| Jumper Aion Nano | 1.87M | |
| iFlight Command 8 | 3.75M | ligado como módulo externo |
| HGLRC Hermes | 3.75M | |
| HGLRC T ONE OLED | 3.75M | |
| Happymodel ES915/868TX | 1.87M | Baseado em STM; Não Mais Suportado a partir do ELRS 4.0 |
| NamimnoRC Flash/Voyager (no OLED) | 3.75M | Baseado em STM; Não Mais Suportado a partir do ELRS 4.0 |
| FrSky R9M/R9M Lite/R9M Lite Pro | 1.87M | Baseado em STM; Não Mais Suportado a partir do ELRS 4.0 |
| FrSky R9M 2018 (non-ACCESS) | 115K | [Hardware mod de resistor](../../hardware/inverter-mod.md) para 400K; <br />Baseado em STM; Não Mais Suportado a partir do ELRS 4.0 |
| QuadKopters JR & Slim | 3.75M | Baseado em STM; Não Mais Suportado a partir do ELRS 4.0 |
| SIYI FM30 | 1.87M | Baseado em STM; Não Mais Suportado a partir do ELRS 4.0 |
| ImmersionRC GHOST | 1.87M | Baseado em STM; Não Mais Suportado a partir do ELRS 4.0 |

!!! note "Nota"
    A baud rate máxima para módulos externos ainda dependerá das capacidades do handset.  

    Conforme mencionado acima, rádios mais antigos como o QX7 e o X9D(+) exigirão hardware mods e ajustes de software, como o modo de amostragem One Bit, para funcionar de forma confiável em baud rates mais altas. Recomendamos não ir acima de 400K nestes rádios. Defina-os mais altos por sua conta e risco.

    Rádios EdgeTX baseados em F4 serão limitados a baud rates de 3.75M para módulos externos. Rádios EdgeTX mais recentes baseados em H7 podem ser definidos para 5.25M para módulos externos, mas recomendamos usar 3.75M se você não souber qual MCU o seu rádio está usando.

??? question "Meu módulo TX não está nesta lista! (clique/toque para expandir)"
    Não fique chateado. Isso apenas significa que os mantenedores estão atrasados com as atualizações. Módulos TX mais recentes que estão sendo lançados são todos baseados em ESP agora. Se o seu módulo TX tem conectividade WiFi ou Bluetooth, então ele é baseado em ESP e, portanto, deve ser capaz de baud rate de 3.75M (dependendo do handset).

### ADC Filter {#adc-filter}

O filtro ADC é ativado por padrão no OpenTX e é conhecido por causar problemas com dados de comando RC. Isso pode resultar em respostas de comando RC "irregulares" em logs de black box, causadas por pacotes RC sequenciais que têm o mesmo valor de comando (que foram "suavizados" pelo filtro ADC). Recomendamos desativar o filtro ADC em [OpenTX/EdgeTX](https://www.youtube.com/watch?v=ESr2H_EZ89Q) para aplicações envolvendo uma controladora de voo que pode suavizar ou filtrar os dados do canal (como Betaflight, etc.).

Para verificar e alterar esta configuração, siga estes passos:

1. Pressione a tecla ++"SYS"++.
    - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
    - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do sistema.
2. Pressione a tecla ++"PAGE"++ até chegar à página Hardware.
3. Role para baixo até chegar à configuração `ADC Filter`.
4. Pressione a tecla ++enter++ para ativá-la ou desativá-la.

??? info "Configurações Por Modelo do EdgeTX 2.7.0 (e mais recentes) (clique/toque para expandir)"

    Com o EdgeTX 2.7 ou mais recente, você pode definir isto por modelo (Global, On, Off), pois isso é útil em modelos de asa fixa equipados com receptores PWM conectados a servos mais lentos.

    1. Pressione a tecla ++"MDL"++.
        - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar brevemente a tecla ++context-menu++ para acessar o menu do modelo.
        - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do modelo.
    2. Pressione a tecla ++"PAGE"++ até chegar à página Model Setup. Em rádios com tela colorida, isto não deve ser necessário.
    3. Role para baixo até chegar à configuração `ADC Filter`.
    4. Pressione a tecla ++enter++ uma vez.
    5. Use a roda de rolagem para selecionar entre Global(usa a configuração da página Hardware no menu do sistema), On ou Off.
    6. Pressione a tecla ++enter++ mais uma vez para defini-lo.

!!! note "Receptores PWM"
    Você **DEVE** ativar o `ADC Filter` nos modelos que você está usando com receptores PWM ExpressLRS (ou quaisquer receptores PWM) para ajudar a aliviar tremores das saídas de canal.

## Configuração do Modelo {#model-setup}

### Protocolo RF {#rf-protocol}

!!! Note
    Se você estiver usando um módulo ExpressLRS externo, certifique-se de que o módulo RF interno esteja **OFF**.

    Se o seu rádio tem um módulo ExpressLRS interno e você quer usá-lo em vez de um módulo externo, então defina o módulo RF externo como **OFF** e depois defina o módulo RF interno como protocolo **CRSF**.

O ExpressLRS usa o protocolo serial CRSF para se comunicar entre o transmissor e o módulo TX. Siga o procedimento a seguir para configurá-lo no modelo atualmente selecionado:

=== "External ExpressLRS Modules"

    1. Pressione a tecla ++"MDL"++.
        - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar brevemente a tecla ++context-menu++ para acessar o menu do modelo.
        - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do modelo.
    2. Pressione a tecla ++"PAGE"++ até chegar à página Model Setup. Em rádios com tela colorida, isto não deve ser necessário.
    3. Role para baixo até chegar às configurações de Internal RF. Defina isto como `Off`.
    3. Role para baixo até chegar às configurações de External RF.
    4. Defina o Mode como `CRSF`.
        - Você também pode alterar a configuração de baud rate neste ponto.
    5. (Opcional) Defina o Receiver ID para um número único.
    6. Pressione a tecla ++"RTN"++ ou saia do menu do modelo

    <figure markdown>
    ![ExternalRF P&B](../../assets/images/txprep-bw-externalRF.jpg)
    </figure>

    <figure markdown>
    ![ExternalRF colorido](../../assets/images/txprep-clr-externalRF.jpg)
    </figure>

=== "Internal ExpressLRS Modules"

    1. Pressione a tecla ++"MDL"++.
        - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar brevemente a tecla ++context-menu++ para acessar o menu do modelo.
        - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do modelo.
    2. Pressione a tecla ++"PAGE"++ até chegar à página Model Setup. Em rádios com tela colorida, isto não deve ser necessário.
    3. Role para baixo até chegar às configurações de Internal RF.
    4. Defina o Mode como `CRSF`.
    5. (Opcional) Defina o Receiver ID para um número único.
    6. Role para baixo até chegar às configurações de External RF. Defina isto como Off.
    7. Pressione a tecla ++"RTN"++ ou saia do menu do modelo

    ??? info "Sem a Opção de Modo CRSF? (clique/toque para expandir)"
        Se por algum motivo você não encontrar o protocolo CRSF sob os modos de Internal RF, defina o `Internal Module Type` como CRSF via a página `System Menu -> Hardware` do seu rádio.

        1. Pressione a tecla ++"SYS"++.  
            - Rádios sem uma tecla ++"SYS"++ dedicada precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
            - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do sistema.
        2. Pressione a tecla ++"PAGE"++ até chegar à página Hardware.
        3. Role para baixo até chegar às configurações de Internal RF.
        4. Defina o Type como `CRSF`.
            - Você também pode definir a Baudrate neste ponto.
        5. Pressione a tecla ++"RTN"++ ou saia do menu Hardware e volte a configurar o seu módulo RF interno.

    <figure markdown>
    ![InternalRF P&B](../../assets/images/txprep-bw-internalRF.jpg)
    </figure>

    <figure markdown>
    ![InternalRF colorido](../../assets/images/txprep-clr-internalRF.jpg)
    </figure>

!!! Note
    O iFlight Commando 8 NÃO está usando um módulo RF interno para as suas unidades ExpressLRS, diferentemente do RadioMaster Zorro, RadioMaster TX16S MK2/MK3, RadioMaster TX12 MK2, Jumper T-lite V2, Jumper T-pro ou do BetaFPV Lite Radio 3 Pro.

    Defina o módulo RF interno como Off e defina o módulo RF externo como protocolo CRSF, conforme qualquer módulo RF externo exige.

### Opções de Arming da Versão 4.0 {#version-40-arming-options}

A partir do ExpressLRS v4.0.0, um método de Arming adicional é introduzido.

!!! info "O que há de tão importante no Arming?"
    O ExpressLRS verifica uma posição de switch para determinar quais salvaguardas ou melhorias de desempenho ficarão ativas para prevenir desconexões, especialmente quando o receptor está em uma aeronave/veículo RC voando/em movimento. Veja [A Importância do Arming](../../software/switch-config.md#whats-so-important-with-arming) para uma explicação detalhada.

O método tradicional de Arming, usando o Canal 5 (Aux1) controlado pelo Canal 5 do mixer do EdgeTX, é o padrão e ainda é encorajado a ser usado pela maioria dos pilotos de FPV usando Betaflight, INAV ou Ardupilot (e seus respectivos derivados como Emuflight, Rotorflight, etc.), ainda mais quando usando modos não-Full Res. Isto porque você ainda é obrigado a ter um modo para armar usando um canal Aux. Isto agora será chamado de **Arm using CH5** e é definido pelo EdgeTX (2.11 ou mais recente) como padrão.

<figure markdown>
![Arming colorido](../../assets/images/armingSwitch01.png)
</figure>

Veja a [próxima seção](#switches-and-aux-channels) sobre como configurar os seus mixes de canal.

!!! Tip "Requisitos do **Arm using Switch**"
    Arm using Switch **exige** a versão 2.11 ou mais recente do EdgeTX e a versão 4.0 ou mais recente do ExpressLRS. Se você não encontrar a opção "Arm using", você precisa atualizar o seu firmware EdgeTX e/ou ExpressLRS.

O método alternativo de Arming, **Arm using switch**, é mais adequado para usuários que não estão familiarizados com o conceito de arming do lado do drone, ou principalmente aqueles usando receptores PWM. **Arm using Switch** é executado por fontes selecionadas pelo usuário, por exemplo, switches físicos ou lógicos, qualquer coisa que o EdgeTX ofereça como fonte. Funciona em todas as packet rates e modos de switch, com reações de canal variáveis, explicadas abaixo.  

Quando em modos Full Res, o Canal 5 se comportará como qualquer um dos outros canais proporcionais completos. Isto significa:

- Não há necessidade de remapear a Saída 5 com outras fontes de entrada de canal.
- Não há necessidade de pular a Saída 5 nos seus receptores PWM se você não souber como remapear saídas.
- Controle de ganho de estabilizador dependente de SBUS que exige o Canal 5 funcionará agora.
- Modos de voo que exigem o Canal 5 também funcionarão.

Quando não em modo Full Res, o Canal 5 se comportará como um switch de 2 posições, mas ele não usará o Mix configurado para o Canal 5 e em vez disso usará o switch de arming configurado como a fonte do canal.

!!! Note "Modos de Switch Hybrid e Wide"
    Com **Arm using Switch** selecionado, os valores mínimo e máximo para o Canal 5 ainda virão do switch que você selecionou para arming, e ainda funcionará como switch de 2 posições. Ele substituirá a configuração de mixes do Canal 5 do modelo.

!!! info "Comportamento do Canal 14"
    Para ajudar os receptores a determinar o estado armado, o Canal 14 recebe os valores de canal do switch configurado para arming nos modos de switch Hybrid, Wide e Full Res 8ch/12ch.

**Arm using Switch** pode ser ativado no menu de configuração de modelo RF Interno/Externo do EdgeTX alterando "Arm using" para "Switch".

<figure markdown>
![Arming](../../assets/images/v4Arming.png)
</figure>

#### Como configurar o switch do modo de Arming: {#how-to-set-up-arming-mode-switch}

1. Pressione a tecla ++"MDL"++.
    - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar brevemente a tecla ++context-menu++ para acessar o menu do modelo.
    - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do modelo.
2. Pressione a tecla ++"PAGE"++ até chegar à página Model Setup.
    - Em rádios com telas coloridas, esta deve ser a primeira página quando você ativa o menu do modelo.
    - Em rádios com telas monocromáticas, esta deve ser a segunda página ao ativar o menu do modelo.
3. Role para baixo até chegar às configurações de Internal ou External RF, dependendo de qual módulo você quer usar para este modelo.
    - Rádios com tela colorida fornecem páginas separadas para estas.
    - Em telas monocromáticas, as opções estão todas em uma página.  
4. Pressione brevemente o botão da roda de rolagem ou pressione a tecla ++enter++ e altere a configuração para "Switch". Esta opção não aparecerá para External RF a menos que um módulo ExpressLRS externo esteja sendo detectado pelo handset.
    <figure markdown>
    ![Arming colorido](../../assets/images/armingSwitch01.png)
    </figure>

    <figure markdown>
    ![Arming colorido](../../assets/images/armingSwitch02.png)
    </figure>

5. Pressione a tecla ++enter++ para aplicar a sua seleção.

    <figure markdown>
    ![Arming colorido](../../assets/images/armingSwitch03.png)
    </figure>

6. Selecione a próxima opção para definir o seu switch de arming.
6. Pressione a tecla ++enter++ e use a roda de rolagem para definir o seu novo switch de arming. Ele pode ser qualquer switch no rádio, um Logical Switch ou qualquer fonte. Você também pode acionar o switch físico no rádio para defini-lo.

    <figure markdown>
    ![Arming colorido](../../assets/images/armingSwitch04.png)
    </figure>

7. Pressione a tecla ++enter++ mais uma vez para definir o switch.
8. Pressione a tecla ++"RTN"++ quando terminar com o resto das suas alterações.

### Switches e Canais Aux {#switches-and-aux-channels}

Por padrão, um modelo novo não tem nenhum canal Aux configurado (canais Aux começam no Ch5, com os 4 primeiros canais atribuídos aos seus joysticks/gimbals). Se mover qualquer um dos switches no seu rádio não afeta os seus modos no Betaflight ou INAV, esta é uma das razões principais. Então vamos resolver isso!

1. Pressione a tecla ++"MDL"++.
    - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar brevemente a tecla ++context-menu++ para acessar o menu do modelo.
    - Consulte o manual do usuário do seu rádio sobre como chegar ao menu do modelo.
2. Pressione a tecla ++"PAGE"++ até chegar à página Mixes.
3. Role para baixo e selecione o canal que você quer configurar.
4. Pressione longamente ++enter++ e selecione Edit e pressione ++enter++ mais uma vez.
5. (Opcional) Você pode nomear este canal como quiser para lembrar você do seu propósito.
6. Selecione Source. Pressione a tecla ++enter++.
7. Ative ou acione o switch que você quer usar para este canal.  
    - Um exemplo seria para CH5, que pode ser o seu switch de arming; você quer escolher um switch de 2 posições.
8. Pressione a tecla ++enter++ mais uma vez para definir o switch.
9. Pressione a tecla ++"RTN"++ uma vez para sair do editor de channel mix.
10. Repita os passos 3-9 até que você tenha configurado todos os switches que você acha que vai precisar.

=== "Mono-Screen Radio"

    <figure markdown>
    ![mixes P&B](../../assets/images/txprep-bw-mixes.jpg)
    </figure>
    
    <figure markdown>
    ![mixesAux P&B](../../assets/images/txprep-bw-mixAux.jpg)
    </figure>

=== "Colored-Screen Radio"

    <figure markdown>
    ![mixes colorido](../../assets/images/txprep-clr-mixes.jpg)
    </figure>

    <figure markdown>
    ![mixesAux colorido](../../assets/images/txprep-clr-mixAux.jpg)
    </figure>

### Mixing de Canais {#channel-mixing}

Isto é importante para aqueles que usam receptores PWM e não estão usando controladoras de voo. Você vai querer configurar pelo menos um channel mix básico para a sua aplicação. Consulte a [documentação do EdgeTX](https://manual.edgetx.org/) para alguns mixes simples ou utilize o Model Wizard deles para configuração básica.

Depois de ter o seu receptor PWM sincronizado com o seu módulo TX ou rádio, revise o seu mix para confirmar que as suas superfícies de controle funcionam como devem e ajuste o seu mix conforme necessário, **ANTES** de tentar o seu primeiro voo.
