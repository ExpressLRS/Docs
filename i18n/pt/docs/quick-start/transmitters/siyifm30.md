---
template: main.html
description: Guia de flashing para o módulo TX SIYI FM30 baseado em STM32 via STLink.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atenção"
    O ExpressLRS 4.x não suporta mais hardware baseado em STM32. Isso inclui o Happymodel PP, ES915 Tx e Rx, os primeiros NamimnoRC Flash e Voyager, hardware FrSky R9, SIYI e ImmersionRC.

    Os recursos de computação limitados da plataforma STM32 e as lacunas de recursos (WiFi, Bluetooth, Backpacks) resultaram em uma versão inferior do ExpressLRS que exigia uma carga de manutenção desproporcional para a equipe de desenvolvimento.

## FM30 {#fm30}

### Flashear via STLink {#flashing-via-stlink}

- Target: `FM30_TX_via_STLINK`

!!! note
    A única maneira de flashear a série FM30 é usando STLINK. Felizmente, os pads deles são bastante generosos no TX e fáceis de conectar. Este é um processo de mão única, não há como voltar ao firmware de fábrica após o flashing.  

<figure markdown>
![TX sem fiação](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-4.JPG)
</figure>

* O módulo TX é aberto removendo os quatro parafusos nos cantos da caixa usando uma pequena chave phillips, depois dois parafusos adicionais para remover a placa de circuito uma vez dentro.
* Conecte fios a SWDIO, SWCLK, NRST e GND aos pontos do header mostrados em vermelho acima no TX. Conecte 5V ao pad VCC, não ao pad 3.3V!
* Conecte o outro lado a um programador STLINK
* Flashe usando o target `FM30_TX_via_STLINK`
* Após o procedimento de flashing, é seguro deixar o dispositivo STLINK conectado para testar se o firmware está operacional, mas desconecte a conexão USB antes de inserir o módulo no seu handset para teste.
* Certifique-se de que o seu handset tem o tipo de External Module definido como CRSF. Veja a seção geral de Troubleshooting para outras maneiras de determinar que o seu módulo foi flasheado e está pronto para voar.

### Atualizar via DFU {#updating-via-dfu}

- Target: `FM30_TX_via_DFU`

Atualizar o TX é muito mais fácil e pode ser feito via DFU sem precisar de um STLINK.

* Remova o módulo do seu handset. ⚠️ NÃO conecte o USB enquanto o módulo ainda estiver no handset. Não há proteção para impedir a conexão da alimentação do USB diretamente ao seu handset.
* Segure o botão rotulado "Bind" no TX FM30. Conecte o USB. Deve haver um dispositivo "ExpressLRS DFU bootloader" no Gerenciador de Dispositivos do Windows. Se não houver, os drivers STM32 DFU podem precisar ser instalados.
* Flashe usando o target `FM30_TX_via_DFU`
* Note que o processo **sempre reporta falha**, mas isso ocorre após o flashing, então verifique a mensagem "File downloaded successfully", não o que vem depois dela:
```
Download        [======================== ]  97%        46080 bytes
Download        [=========================] 100%        47340 bytes
Download done.
File downloaded successfully
Invalid DFU suffix signature
A valid DFU suffix will be required in a future dfu-util release!!!
Error during download get_status
*** [upload] Error 74
```

## FR Mini RX como TX {#fr-mini-rx-as-tx}

O RX tem os mesmos componentes de RF que o TX, tornando-o um possível candidato a um pequeno módulo TX de ~200mW. A fiação até o JR Module Bay requer apenas 3 pinos (os pinos JR começam de cima para baixo)

Pino do módulo JR | Pino do FR Mini | Descrição
|--|--|--|
| CPPM | None | |
| Heartbeat | None | |
| VMain | VIN | Use o pino VIN no header de pinos (pino do meio), 3.3-3.4V. Não conecte diretamente à tensão da bateria do handset — isso vai queimar o regulador de 3.3V mesmo com saída de 10mW. Use um conversor boost de 3.3V (para elevar a tensão de 1S fornecida pelo handset) ou um conversor buck de 3.3V (para reduzir a tensão de handset de 2S ou 3S). O LDO tem uma tensão de dropout muito pequena, então não há muito benefício em soldar diretamente ao pad VDD no header de programação. Espere consumo de corrente acima de 250mA na prática a 100mW. |
| GND | GND | Use o pino GND no header de pinos (pino mais externo) ou o pad GND no header de programação.
| SPORT | TX2 | Use o pad TX2 no receptor e remova o resistor pull-up de 4.7K. Sem remover o resistor, o módulo funcionará mais ou menos como transmissor, mas atualizações de firmware através do OpenTX falharão com NoSync

<figure markdown>
![Fiação do FR Mini RX como TX](../../assets/images/frmini-rx-as-tx-wiring.jpg)
</figure>

### Flashear via STLink {#flashing-via-stlink_1}

- Target: `FM30_RX_MINI_AS_TX_via_STLINK`

!!! note
    A única maneira de flashear o FR Mini é usando STLINK. Este é um processo de mão única, não há como voltar ao firmware de fábrica após o flashing.  
    
O procedimento de flashing é similar ao flashing do módulo TX FM30 listado acima, mas usando estes pads no receptor. Use o target `FM30_RX_MINI_AS_TX_via_STLINK` para o flashing inicial.

<figure markdown>
![Pads do FR Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-12.JPG)
</figure>

### Atualizar via UART {#updating-via-uart}

- Target: `FM30_RX_MINI_AS_TX_via_UART`

As atualizações são feitas através da ferramenta de flashing de firmware embutida do OpenTX.

* Compile o firmware usando o Configurator e selecionando o target `FM30_RX_MINI_AS_TX_via_UART`. O processo de build gerará um arquivo `firmware.elrs`.
* Copie este arquivo para o diretório `FIRMWARE/` do handset no cartão SD.
* Flashe o firmware no módulo usando o OpenTX
* Segure o botão MENU/SYS no handset para abrir o menu do sistema
* Pressione PAGE para navegar até o navegador do cartão SD
* Role para baixo até o diretório FIRMWARE e pressione ENTER
* Encontre `firmware.elrs` e pressione longamente a tecla ENTER para abrir o menu de contexto
* Selecione `Flash Ext. ELRS` do menu

## Solução de Problemas de Flashing {#troubleshooting-flashing}

### <span class="custom-heading" data-id="1">Não é possível conectar ao dispositivo de destino</span> {#unable-to-connect-to-the-target-device}

??? Note "Não é possível conectar ao dispositivo de destino (clique/toque para expandir)"
    Se o flash falhar com "Unable to connect to target device" (não "No STLINK found!"), é provável que o seu clone de STLINK não tenha a linha RST conectada, mas você pode acionar o reset necessário manualmente com um pouco mais de esforço. O motivo de isso ser necessário é que a SIYI desativou o "Software Reset" para proteger o binário do firmware deles de roubo.

    * Verifique a sua fiação
    * Certifique-se de que a placa do TX está ligando (os LEDs acendem)
    * Use o [STM32CubeProgrammer](https://www.st.com/content/st_com/en/products/development-tools/software-development-tools/stm32-software-development-tools/stm32-programmers/stm32cubeprog.html) ou o [STLINK GUI](https://www.st.com/en/development-tools/stsw-link004.html) para conectar; veja o próximo passo.
    * Antes de pressionar CONNECT. Curto-circuite a linha RST do TX para GND. Pressione CONNECT e rapidamente remova o fio do pad GND.
    * Se funcionar, o GUI dirá que a placa está protegida contra leitura (readout protected) e que ela deve ser desativada. Faça isso.

### <span class="custom-heading" data-id="2">Erro ao executar o flash loader</span> {#flash-loader-run-error}

??? Note "Erro ao executar o flash loader (clique/toque para expandir)"
    Antes que tanto o TX quanto o RX possam ser flasheados usando o utilitário `st-flash` usado pelo PlatformIO no Linux, o chip STM32 deve ter o seu "Readout Protection" (RDP) desativado, o que foi definido pela SIYI na fábrica para tornar a nossa vida mais difícil. O utilitário de flashing do Windows geralmente desativa isso automaticamente, mas o utilitário Linux não. Se você não desativar a proteção de leitura, você obterá este erro críptico ao flashear:
    ```
    2021-07-06T21:08:42 ERROR flash_loader.c: flash loader run error
    2021-07-06T21:08:42 ERROR common.c: stlink_flash_loader_run(0x8000000) failed! == -1
    stlink_fwrite_flash() == -1
    ```
    A única maneira que eu conheço de desativar o RDP é usar o STM32CubeProgrammer para Linux, ou usar uma VM/máquina Windows para usar o GUI / CLI do ST-LINK.exe para limpar o RDP.

    <figure markdown>
    ![Passos do STM32CubeProgrammer](../../assets/images/stm32cubesteps.png)
    </figure>

    * Clique no botão "Connect" para conectar ao dispositivo ST-LINK. Você provavelmente obterá um erro pop-up **Error: Data read failed**. Isso é normal. Se ele disser que não consegue conectar ou que nenhum dispositivo está presente, você terá que descobrir isso primeiro.
    * Clique no botão "OB" à esquerda.
    * Expanda a seção "Read Out Protection".
    * Select RDP = "AA"
    * Clique no botão "Apply" na parte inferior.
    * Você deve receber uma mensagem indicando "Option bytes successfully programmed". Se assim for, está pronto. Clique em "Disconnect" no topo e faça o flash do PlatformIO agora. Você também pode flashear diretamente deste GUI se tiver os binários e souber os endereços de destino deles.

<script src="../../../assets/javascripts/admonition-enhancement.js"></script>
