---
template: main.html
description: Aqui está um guia simples do ExpressLRS Lua Script explicando as diferentes opções.
---

![Banner de configuração](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Instalando o Lua Script {#installing-the-lua-script}

Baixe o [ExpressLRS Lua Script](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/lua/elrs.lua?raw=true) (você pode simplesmente clicar com o botão direito, salvar como) no cartão SD do seu rádio, na pasta `Scripts/Tools`.

!!! note "ExpressLRS 4.0"
    Começando com o ExpressLRS 4.0, o ExpressLRS Lua Script voltará a usar apenas o `elrs.lua` e não estará mais vinculado a uma versão de firmware específica.

<figure markdown>
![Pasta Lua](../../assets/images/LuaFolder.jpg)
</figure>

## Executando o Lua Script {#running-the-lua-script}

Acesse o script navegando até o menu do sistema do seu rádio.

!!! note "Atualização do EdgeTX 3.0"
    O EdgeTX 3.0 trará mudanças em como rádios com tela colorida são navegados. Por favor, consulte o manual do usuário do EdgeTX para essas mudanças.

1. Pressione a tecla ++"SYS"++ no seu rádio.
    - Rádios mais antigos ou aqueles com apenas uma tecla de menu precisarão pressionar longamente a tecla ++context-menu++ para acessar o menu do sistema.
    - Consulte o manual do usuário do seu rádio sobre como acessar o menu do sistema.
2. Você está agora no menu Tools onde os scripts Lua podem ser encontrados. Role para baixo e selecione o script Lua `ExpressLRS`.
        
     Veja como ele parece no menu Tools (telas P&B e coloridas):

    <figure markdown>
    ![Lua Script P&B](../../assets/images/lua1.jpg)
    </figure>

    <figure markdown>
    ![Lua Script Colorido](../../assets/images/lua2.jpg)
    </figure>

3. Pressione ++enter++ para carregá-lo.

??? failure "Preso em `Loading...` (clique/toque para expandir)"
    Volte ao [Guia de Radio Preparation](tx-prep.md) e certifique-se de que o modelo atual está configurado para uso com o ExpressLRS.

    Além disso, defina a Baudrate RF Interna ou Externa para um valor mais alto se o script ainda não carregar após a configuração adequada do seu modelo.    
    
    As of 3.3.0:

    - Taxas de pacote de 333Hz ou mais rápidas requerem Baudrate >400K para módulos ELRS externos.
    - 250Hz é a taxa de pacote mais rápida que você pode usar com Baudrate de 400K em módulos externos.
    - O melhor é ficar com a baudrate mais rápida que o seu rádio pode lidar. Veja a tabela [Baud Rate](tx-prep.md#serial-baud-rate).

## Entendendo e Usando o Lua Script {#understanding-and-using-the-lua-script}

### O Cabeçalho {#the-header}

A primeira linha, "Header", irá mostrar algumas informações sobre o seu link ExpressLRS.    

<figure markdown>
![Cabeçalho Lua](../../assets/images/lua/lua-header.jpg)
</figure>

**Module Identifier**

:   Mostra o nome do Módulo Transmissor ou Dispositivo atualmente ativo.

**Packet Counter**

:   Mostra o número de pacotes ruins e bons que o Módulo TX recebe do Rádio. O segundo conjunto de números deve corresponder à sua Packet Rate selecionada. por exemplo, se você definiu sua Packet Rate como 500Hz, o Packet Counter deve mostrar 0/500, o que significa que você não está recebendo Pacotes Ruins ( 0 Pacotes Ruins ) e está recebendo apenas Bons Pacotes ( 500 Bons Pacotes ). Qualquer pequena flutuação é normal e geralmente volta a 100% Bons Pacotes, especialmente quando você muda uma configuração e ela é gravada na memória.    

:   Caso o indicador comece a mostrar pacotes ruins, e os pacotes bons caiam, não é uma boa situação. Certifique-se de que o seu módulo não está superaquecendo e que ele ainda está tendo uma boa conexão com o rádio. Isso é mais perigoso quando você está armado e voando vários quilômetros/milhas adiante, pois isto pode significar um Failsafe súbito.

**Connection Indicator**

:   Mostra o status atual do link RC. Quando não conectado a nenhum receptor, ele mostrará um traço (`-`); enquanto um `C` aparece quando em bind e conectado.

A mensagem `Model Mismatch` também aparecerá para indicar que você está conectado a um receptor, mas o modelo selecionado no seu rádio está incorreto. Veja a página [Model Match](../../software/model-config-match.md) para mais informações sobre o Model Matching.

<figure markdown>
![Lua Model Mismatch](../../assets/images/lua/lua-mismatch.jpg)
</figure>

A mensagem `Armed` aparecerá se você tiver o Switch de Arming ativo (High, ~2000us). Isto serve para avisar os usuários que mudar parâmetros pode resultar em um desync ou desconexão com um receptor, resultando em um FAILSAFE.

Se você não pretendia ter o seu sistema Armado e pronto para voar, certifique-se de alternar este switch para a posição Disarmed (Low, ~1000us). Atualize as configurações do seu CH5 no rádio para que a saída deste switch esteja correta (Low = desarmado; High = armado). Veja [Switch Configs](../../software/switch-config.md).

<figure markdown>
![Lua Armed](../../assets/images/lua/lua-armed.jpg)
</figure>

!!! warning "AVISO"
	Não mude parâmetros enquanto ARMADO. Quando um parâmetro é mudado, o módulo entra no modo Parameter Commit, interrompendo o loop normal. Isto pode resultar em um desync em algumas combinações de hardware, o que resultaria em um FAILSAFE.

### Linha de Versão {#version-line}

A Linha de Versão, encontrada perto do final do Lua Script, indica a versão de firmware flasheada no Dispositivo. Isto está presente tanto em Módulos TX quanto em Receptores.

<figure markdown>
![Versão Lua Colorida](../../assets/images/lua/lua-other.png)
</figure>

<figure markdown>
![Versão Lua P&B](../../assets/images/lua/lua-version-bw.jpg)
</figure>

<figure markdown>
![Versão Lua Receptor](../../assets/images/lua/lua-otherRX-gemini.png)
</figure>

A partir destes exemplos:

* `3.3.0` - O Número de Versão numérico, na forma `Major.Minor.Patch`.
    - Veja o [esquema de versionamento semântico](https://semver.org/) para as origens destes números.

* `ISM2G4` - O Regulatory Domain definido no Dispositivo. Os Regulatory Domains de TX e RX devem corresponder.

* `ae9df3` - O hash de commit do Git para a versão ou branch.

### Títulos de Pasta {#folder-titles}

Itens com `>` antes do nome são uma pasta que, quando selecionada, mostra outro nível de customização. `TX Power`, `VTX Administrator`, `Wifi Connectivity` são exemplos destes itens.

Estes itens agora mostrarão o que está atualmente definido para os itens dentro deles. Um exemplo seria no `TX Power`, que mostrará a Power atual definida, e se a Dynamic Power está habilitada, ele mostrará a Max Power atual definida, seguida do indicador `Dyn`.

### Banda de RF {#rf-band}

Esta opção só está disponível para módulos RF capazes de operação de Banda Dupla.

As seguintes opções estarão disponíveis:

- X-Band

    * Gemini X-Band (Crossband) ou modo GemX; Operação simultânea nas bandas de 900MHz e 2.4GHz. Disponível apenas para módulos com chips RF LR1121 duplos, como o Nomad, o módulo interno GX12 GemX, os módulos externos Bayck Dual-Band Gemini, etc. Só sincronizará ou conectará com receptores com capacidade GemX, como o XR4, DBR4, GEPRC Gemini Xrossband, Bayck Dual Band, etc.

- 2.4GHz

- 900MHz

### Packet Rate e Telemetry Ratio {#packet-rate-and-telemetry-ratio}

<figure markdown>
![Lua Colorido Completo](../../assets/images/lua/lua-color-full.jpg)
</figure>

<figure markdown>
![Lua P&B Completo](../../assets/images/lua/lua-bw-full.jpg)
</figure>

Estas são mostradas como `Packet Rate` e `Telem Ratio` no script Lua, o que permite mudar os seus parâmetros de performance.    

* `Packet Rate` define a velocidade com que os pacotes de dados são enviados, taxas mais altas enviam pacotes mais frequentemente e têm menor latência.

	As seguintes opções estão disponíveis para `2.4GHz`:

	- `50Hz, 150Hz, 250Hz & 500Hz`: Opções baseadas em Lora. Mais alto significa menor latência à custa da sensibilidade. Desde a v1.0.
	- `F500 & F1000`: FLRC puro para a menor latência, alcance reduzido comparado ao LoRa, 500Hz e 1000Hz. [Detalhes](https://github.com/ExpressLRS/ExpressLRS/pull/1277)
	- `D250 & D500`: Modos de transmissão FLRC redundantes.  `D` significa `Déjà Vu`, 250Hz e 500Hz. Latência mais alta, jitter de pacote reduzido e LQ mais alta. Mesmo alcance dos outros modos FLRC. [Detalhes](https://github.com/ExpressLRS/ExpressLRS/pull/1527)
	- `100Hz Full & 333Hz Full`: Lora de 10 bits de Resolução Total com opções de 8ch/12ch/16 Switch Mode. [Detalhes](https://github.com/ExpressLRS/ExpressLRS/pull/1572)
  - `K1000` :new: : Os modos K para 2.4GHz são FSK+FEC (Forward Error Correction, aka pacotes auto-corrigíveis) e só estão disponíveis no hardware LR1121. Os modos K são muito semelhantes ao FLRC em suas propriedades over-the-air e projetados para ambientes de alto ruído, como eventos de corrida. [Detalhes FSK](https://github.com/ExpressLRS/ExpressLRS/pull/2789) [Detalhes FEC](https://github.com/ExpressLRS/ExpressLRS/pull/2832)
  - `DK250 & DK500` :new: : Estes modos oferecem a mesma redundância dos modos D mas com modos K (FSK+FEC).
	
	As seguintes opções estão disponíveis para `900MHz`:

	- `25Hz, 50Hz, 100Hz & 200Hz`: Opções baseadas em LoRa. Mais alto significa menor latência à custa da sensibilidade. Desde a v1.0.
	- `100Hz Full`: Lora de 10 bits de Resolução Total com opções de 8ch/12ch/16 Switch Mode. [Detalhes](https://github.com/ExpressLRS/ExpressLRS/pull/1572)
  - `D50Hz`: Modo de transmissão redundante baseado em Lora via DVDA. [Detalhes](https://github.com/ExpressLRS/ExpressLRS/pull/2089)
  - `250Hz`: Disponível apenas para Dispositivos GemX. [Detalhes](https://github.com/ExpressLRS/ExpressLRS/pull/2540)
  - `200Hz Full` :new: : Disponível apenas para Dispositivos GemX. [Detalhes](https://github.com/ExpressLRS/ExpressLRS/pull/2540)
  - `K1000 Full` :new: : Os modos K para SubGHz são FSK e só estão disponíveis no hardware LR1121. Este modo é projetado para o maior throughput de dados ao usar protocolos como MAVLink. [Detalhes](https://github.com/ExpressLRS/ExpressLRS/pull/2789)

    As seguintes opções estão disponíveis para `GemX`:

    - `X150Hz`:new: : Modo crossband, combinando 900MHz e 2.4GHz no Modo Gemini.
    - `X100Hz Full` :new: : Modo crossband, combinando 900MHz e 2.4GHz no Modo Gemini, Resolução Total com opções de 8ch/12ch/16 Switch Mode

    !!! info "GemX é um recurso do 3.4.0"
        O Gemini Crossband (GemX) está disponível em hardware selecionado, requerendo o chip RF LR1121. O GemX é um recurso do ExpressLRS 3.4.0. [Detalhes aqui.](https://github.com/ExpressLRS/ExpressLRS/pull/2540)

	O número seguindo a taxa entre parênteses (por exemplo, -105dBm para 500Hz) é o Limite de Sensibilidade para a taxa, o menor valor de dBm de RSSI onde os pacotes ainda serão recebidos. Veja [Signal Health](../../info/signal-health.md) para mais informações sobre o limite de sensibilidade.

!!! warning "AVISO"
	Nunca mude a packet rate enquanto voa, pois isto **FORÇA UMA DESCONEXÃO** entre o TX e o RX.    

* `Telem Ratio` define a ratio de telemetria, ou quanto da packet rate é usada para enviar telemetria. As opções, em ordem de taxa de telemetria crescente, são: `Off, 1:128, 1:64, 1:32, 1:16, 1:8, 1:4, 1:2`. Uma Telem Ratio de 1:64 significa que um em cada 64 pacotes é usado para dados de telemetria.
	- A v3.0 vem com as opções `Std` e `Race`. `Std` muda a ratio dependendo da Packet Rate, e `Race` é igual ao Std, mas desabilitará a telemetria e o sync enquanto Armado.

	Para informações sobre a configuração de telemetria, veja [First Flight: Telemetry](../pre-1stflight.md#telemetry) e [Telemetry Bandwidth](../../info/telem-bandwidth.md).

### Modo de Switch {#switch-mode}

A configuração Switch Mode controla como os canais AUX1-AUX8 são enviados ao receptor (os 4 canais principais são sempre de 10 bits). As opções são `Hybrid & Wide`. O modo **Hybrid** é 6x de 2, 3 ou 6 posições + 1x de 16 posições, e **Wide** é 7x de 64 ou 128 posições. Para detalhes sobre as diferenças, veja a documentação [Switch Configs](../../software/switch-config.md).

Nos modos de resolução total, o parâmetro Switch Mode seleciona o número de canais a serem usados. [Modos de Switch de Resolução Total](../../software/switch-config.md#full-resolution-switch-configuration-modes)    

!!! hint "Dica de ouro"
	O Switch Mode só pode ser mudado quando não estiver conectado a um receptor. O canto superior direito do script Lua mostrará um `-` se você não estiver conectado.

### Modo de Antena {#antenna-mode}

Esta opção está disponível apenas para Módulos TX com capacidade Gemini. Veja a [Página Gemini](../../software/gemini.md) para mais detalhes.

Opções Disponíveis:

- `Gemini`

    * Transmitir em duas antenas TX simultaneamente em frequências diferentes, 40MHz de distância (para 2.4GHz) ou ~10MHz de distância (para 900MHz).

- `Ant 1/Ant 2`

    * Transmitir apenas em uma antena.

- `Switch`

    * Alternar entre as duas Antenas. Veja o [PR 2002](https://github.com/ExpressLRS/ExpressLRS/pull/2002) para mais detalhes.

!!! warning "AVISO"
	Ao usar um TX Gemini com um receptor não-Gemini, você deve definir o TX no modo Switch ou Antena Única (Ant1/Ant2).

    O motivo é que, como o receptor só recebe o sinal do TX com o qual ele sincronizou, o outro TX emitirá sinais inutilmente na outra frequência e aumentará tanto o piso de ruído quanto o consumo de energia.

    Começando com o ExpressLRS 4.0:
    
    - X-Band ou Modos X (X150 ou X100 Full Res) travarão isto em `Gemini`, já que ambos os caminhos RF serão usados nesses modos.
    - Se um receptor em bind/conectado/sincronizado não for capaz do modo Gemini (receptores de Antena Única ou de Diversidade de Antena), o Antenna Mode será definido como `Switch`.

### Modo de Link {#link-mode}

Introduzido na 3.5.0, o `Link Mode` muda o protocolo e a função principal do módulo TX.

* `Normal` - Esta é a configuração padrão. O módulo TX simplesmente envia os comandos do handset do rádio, e recebe a telemetria do receptor e a envia ao handset.  

* `MAVLink` - Esta opção habilita o downlink de Telemetria MAVLink nativa e o uplink de Controle de Rádio, fazendo com que o módulo TX e o handset do rádio sejam um intermediário entre um GCS e uma aeronave com capacidade MAVLink. Veja a página [MAVLink](../../software/mavlink.md) para mais detalhes.

### Model Match {#model-match}

O ExpressLRS suporta múltiplos perfis de configuração, e o perfil de configuração é selecionado definindo a propriedade "Receiver ID" no Model Setup -> Internal/External RF -> Receiver (number) do handset.

<figure markdown>
![Configuração de Modelo](../../assets/images/modelcfg.jpg)
</figure>

O Model Match é usado para evitar selecionar acidentalmente o modelo errado no handset e voar com um handset ou uma configuração ELRS inesperada. Definir isto como `On` enquanto um receptor está conectado fará com que esse receptor conecte somente com o Receiver ID atual. Defini-lo como `Off` permitirá uma conexão com qualquer receptor em bind (incluindo aqueles usando uma Bind Phrase). Ambos os lados da conexão devem concordar com sua configuração de Model Match. Para uma explicação detalhada de como isto restringe conexões, veja [Model Match](../../software/model-config-match.md).

O Receiver ID do modelo ativo é mostrado após o valor da opção.

### Potência de TX {#tx-power}

<figure markdown>
![Configurações de Potência Coloridas](../../assets/images/lua/pwrrm.png)
</figure>

<figure markdown>
![Configurações de Potência P&B](../../assets/images/lua/power-bw.png)
</figure>

A pasta `TX Power` é onde você pode mudar as configurações de Potência de Transmissão do seu Módulo TX. Pressione ++enter++ uma vez para acessar as configurações e pressione a tecla ++"RTN"++ para voltar à página anterior.

* `Max Power` define o nível de potência máximo no qual o seu TX transmitirá. Selecionar um nível de potência mais alto ou mais baixo do que o seu TX suporta reverterá para o nível suportado mais próximo. As opções são `10, 25, 50, 100, 250, 500, 1000 & 2000` mW. Se a Dynamic Power estiver definida como `Off`, este é o nível de potência que o seu TX usa sempre.  

* `Dynamic` habilita o recurso de Dynamic Power. `Off` significa que o TX transmitirá na Max Power o tempo todo. `Dyn` significa que o TX irá _reduzir_ dinamicamente a potência para economizar energia quando a potência máxima não for necessária. As opções `AUX9, AUX10, AUX11, AUX12` indicam que o TX pode ser mudado da potência máxima para a potência dinâmica mudando a posição de um switch. onde switch HIGH (>1500us) = potência dinâmica, switch LOW (<1500us) = potência máxima. Para mais informações, [Dynamic Transmit Power](../../software/dynamic-transmit-power.md) oferece uma análise mais profunda do algoritmo e do uso.

* `Fan Thresh` define o nível de potência no qual o Fan deve ativar, por exemplo, se definido para 100mW, então o fan deve acelerar se você definir `Max Power` para 100mW com `Dynamic` definido como OFF após um pequeno atraso. O fan continuará rodando por algum tempo mesmo após o nível de potência cair abaixo do limiar. Nem todos os módulos têm um header de Fan que se beneficie da configuração. O limiar de fan padrão é 250mW.

### VTX Administrator {#vtx-administrator}

<figure markdown>
![Configurações VTX](../../assets/images/lua/vtxrm.png)
</figure>

<figure markdown>
![Configurações VTX P&B](../../assets/images/lua/vtx-bw.png)
</figure>

O VTX Administrator permite mudar as suas configurações de VTX diretamente do seu rádio, e ter essas configurações de VTX aplicadas a qualquer receptor ao qual você se conectar. As configurações de VTX são enviadas toda vez que uma nova conexão é adquirida, ou quando `[Send VTX]` é pressionado.

!!! hint "Dica de ouro"
    O VTX Administrator enviará as configurações atuais de VTX para a controladora de voo toda vez que o módulo TX detectar uma conexão com o RX. Isto significa que ele as reenviará após perda/recuperação de telemetria. Então se você usou qualquer outro método para mudar o nível de potência do VTX (i.e. OSD), ele será sobrescrito se você perder/recuperar a telemetria em voo.

* `Band` define a banda do VTX, as opções são `Off, A, B, E, F, R & L`, as bandas analógicas FPV padrão. `Off` significa que o VTX Administrator não ajustará nenhuma configuração de VTX.

* `Channel` define o canal do VTX, as opções são `1, 2, 3, 4, 5, 6, 7 & 8` que são os canais padrão nas bandas acima.

* `Pwr Lvl` define a potência do VTX por índice, as opções são `-, 1, 2, 3, 4, 5, 6, 7, & 8` que são os níveis de potência que o seu VTX pode fazer. Consulte as configurações da tabela do seu VTX na controladora de voo para os níveis de potência exatos. Por exemplo, um VTX pode ter 1 = 25mW, 2 = 100mW, 3 = 200mW, 4 = 500mW.

* `Pitmode` as opções são `On & Off` que permitem alternar rapidamente para o pit mode ou para fora dele

* Finalmente, pressionar o botão `[Send VTX]` envia as configurações configuradas ao receptor e em seguida ao VTX. Essas configurações também são enviadas toda vez que uma conexão é estabelecida.

### Conectividade WiFi {#wifi-connectivity}

<figure markdown>
![Configurações de WiFi Connectivity](../../assets/images/lua/wifirm.png)
</figure>

<figure markdown>
![Configurações de WiFi Connectivity P&B](../../assets/images/lua/wifi-bw.png)
</figure>

Esta seção contém todas as funções relacionadas ao WiFi.

* `Enable WiFi` ativará o modo WiFi do módulo TX para atualização via WiFi (se o Módulo TX tiver Capacidades WiFi). Visite [esta página](../../software/updating/wifi-updating.md) para instruções sobre como o processo de atualização funciona.

* `Enable RX WiFi` colocará o receptor em bind e conectado no modo WiFi para facilitar a atualização via WiFi (se o receptor tiver capacidades WiFi).

* `Enable Backpack WiFi` colocará o TX Backpack no modo WiFi (disponível apenas para módulos TX com backpacks conectados e atualizados para o novo firmware [Backpack](https://github.com/ExpressLRS/Backpack)).

* `Enable VRX WiFi` colocará o [Backpack](https://github.com/ExpressLRS/Backpack) VRX que está em bind e conectado ao TX Backpack embarcado no modo WiFi para facilitar a atualização via WiFi.

### Opções de Backpack {#backpack-options}

Os parâmetros nesta pasta permitem que você mude os parâmetros relacionados ao Backpack.

<figure markdown>
![Backpack Colorido](../../assets/images/lua/backpack-color.png)
</figure>

<figure markdown>
![Backpack P&B](../../assets/images/lua/backpack-bw.png)
</figure>

* `Backpack` - Liga ou desliga a função Backpack.
* `DVR Rec` - Define qual Canal Aux e qual posição de canal irá disparar a Gravação DVR nos óculos. Só possível em Óculos FPV com integração de VRX Backpack.
* `DVR Srt Delay` - Quão rápido o DVR deve começar a Gravar upon ativação do switch Aux?
* `DVR Stp Delay` - Quão rápido o DVR deve parar de Gravar upon desativação do switch Aux?
* `HT Enable` - Liga ou desliga o Headtracking. Disponível apenas em alguns Óculos FPV com integração de VRX Backpack.
* `HT Start Channel` - Canal Inicial para enviar as posições de Head Tracking.
* `Telemetry` - Permite que o Backpack Envie os frames de Telemetria via ESPNOW. Veja [Backpack Telemetry](../../software/backpack-telemetry.md)
* `Version` - A versão do Firmware do Backpack flasheada no TX Backpack.

Para mais informações, veja o [Guia do Backpack](../../hardware/backpack/esp-backpack.md).

### Bind {#bind}

!!! info "Fique Ligado!"
    Este comando só funcionará em receptores que já estejam no `Bind Mode` (indicado pelo padrão de LED de dois piscadas). Receptores (com versão 3.3.2 e anteriores) flasheados ou configurados com uma frase de bind NÃO entrarão neste Bind Mode, e assim este comando não fará nada.

    Dispositivos com a mesma frase de bind e versões de firmware compatíveis devem sincronizar/fazer bind automaticamente ao ligar.

<figure markdown>
![Bind](../../assets/images/lua/bindrm.png)
</figure>

<figure markdown>
![Bind P&B](./../../assets/images/lua/bind-bw.png)
</figure>

Pressionar o botão `[Bind]` ativa o modo de bind para o bind tradicional. Isto não faz nada para usuários que configuraram uma frase de bind e não é necessário. Para mais informações, confira esta página sobre [binding](../binding.md).

### BLE Joystick (Somente TXs ESP32) {#ble-joystick-esp32-txes-only}

<figure markdown>
![BLE Joystick](../../assets/images/lua/blerm.png)
</figure>

<figure markdown>
![BLE Joystick P&B](../../assets/images/lua/blejoystick-bw.png)
</figure>

Pressionar a seleção `[BLE Joystick]` ativa o modo BluetoothLE Joystick, que permite conexão a simuladores através do bluetooth do seu computador. Reinicie ou mude de modelos para sair deste modo.

## Outros Dispositivos {#other-devices}

A pasta "Other Devices", se presente, permite mudar a configuração de outros dispositivos conectados, como o receptor atual. Ela também é usada para voltar às opções do Módulo TX.

<figure markdown>
![Outros Dispositivos](../../assets/images/lua/lua-other.png)
</figure>

<figure markdown>
![Outros Dispositivos](../../assets/images/lua/lua-otherRX.png)
</figure>

## Opções de Receptor {#receiver-options}

<figure markdown>
![Receptor Único](../../assets/images/lua/lua-otherRX-single.png)
</figure>

Se o receptor conectado for um receptor PWM, você também terá opções para definir o Output Mapping e a Failsafe Position. Pressionar o controle `Output Mapping` abrirá o sub-menu de mapeamento de saída.

<figure markdown>
![Receptor Diversidade](../../assets/images/lua/lua-otherRX-diversity.png)
</figure>

<figure markdown>
![Output Mapping](../../assets/images/lua/lua-otherRX-mapping.png)
</figure>

Os controles aqui são similares ao que você vê na aba Connections na [Web UI](../webui.md#connections-tab). Então,

* `Output Ch` - seleciona o canal PWM real que você está gerenciando. Quando você muda este valor, as outras entradas serão mudadas para os valores atuais configurados no receptor para aquele canal e você pode visualizá-los ou mudá-los.
* `Input Ch` - seleciona qual canal over-the-air rotear para a saída selecionada. Por exemplo, se você estiver usando o ARM do Canal 5 tradicional mas não quiser perder o uso da Saída PWM 5, você pode mapear o canal de entrada 6 para o canal de saída 5.
* `Output Mode` - seleciona a taxa de quadros de saída. 50Hz é o padrão mas alguns servos permitem 100Hz ou outros valores. Você também pode selecionar outros protocolos, como Serial (se o receptor suportar saída Serial naquele canal, DSHOT, etc.)
* `Invert` - seleciona se deve inverter a saída.

Pressionar o botão `[Set Failsafe Pos]` abrirá o menu de configuração de failsafe. Isto permite definir as posições para as quais os canais PWM serão movidos se o receptor perder o sinal. Note que, diferente na Web UI, você só pode definir os valores de failsafe para as posições atuais dos canais.

<figure markdown>
![Failsafe](../../assets/images/lua/lua-otherRX-failsafe.png)
</figure>

Se você estiver usando uma versão do ExpressLRS anterior à 4.0, você também verá um campo `Rx Mode` que permitirá selecionar o modo de diversidade do receptor. Na 4.0, isto é negociado entre o módulo transmissor e o receptor e, portanto, o campo está ausente.

<figure markdown>
![Receptor Gemini](../../assets/images/lua/lua-otherRX-gemini.png)
</figure>

### Protocolo {#protocol}

A configuração `Protocol` controla a saída do receptor conectado. As seguintes opções estão disponíveis:

* `CRSF` - A Saída de Protocolo CRSF regular. Recomendada para a maioria das aplicações.
* `Inverted CRSF` - O Protocolo CRSF invertido para uso em controladoras de voo que não têm outras UARTs disponíveis e a única opção é conectar o pino TX do receptor em um pad SBUS (RX Invertido). Esta é a antiga opção `Invert TX Pin`.
* `SBUS` - Permite que o receptor produza o sinal SBUS para uso com dispositivos que não suportam o protocolo CRSF, como Estabilizadores, Controladores de Helicóptero, etc.
* `Inverted SBUS` - Como o acima, mas invertido.
* `SUMD` - Permite que o receptor produza o sinal Graupner HoTT SUMD para uso com dispositivos que não suportam o protocolo CRSF, como Estabilizadores, Controladores de Helicóptero, etc.
* `DJI RS2 Pro` - Usado principalmente para os Gimbals RS2 Pro
* `DisplayPort` - Para controlar (principalmente) unidades DJI Air para tirá-las do modo de Baixa Potência. Novo no ExpressLRS 4.0.
* `HoTT Telemetry` - Permite usar sensores de telemetria compatíveis com Graupner HoTT (Graupner e de terceiros)
* `MAVLINK` - Introduzido no ExpressLRS 3.5.0, permite que o receptor produza MAVLink nativo em uma controladora de voo. Veja a página [MAVLink](../../software/mavlink.md) para mais detalhes.

Para mais informações, veja [Protocolos Seriais do Receptor](../../software/serial-protocols.md)

### Protocolo 2 {#protocol-2}

A configuração `Protocol 2` está disponível apenas para receptores baseados em ESP32. Isto inclui os de Diversidade Real, como o RP4TD, Super D, Super P e EP Dual. Estes receptores têm uma segunda UART que pode ser usada para o mesmo propósito da UART principal. Note que nem todos os receptores baseados em ESP32 têm os pads ou pinos de UART extras expostos para uso fácil.

Ele tem as mesmas opções da configuração acima, com estas adicionais:

* `Tramp` - Se você quiser controlar um VTX usando o protocolo Tramp diretamente através do VTX Admin do ExpressLRS Lua Script.
* `SmartAudio` - Se você quiser controlar um VTX usando o protocolo SmartAudio diretamente através do VTX Admin do ExpressLRS Lua Script.
* `Off` - Definido quando a UART auxiliar não está em uso.

Esta configuração está disponível no ExpressLRS 3.5.0 em diante. Veja o [PR 2605](https://github.com/ExpressLRS/ExpressLRS/pull/2605) para mais detalhes.

### Failsafe do SBUS {#sbus-failsafe}

O `SBUS Failsafe` é usado para definir o comportamento de um receptor usando o protocolo SBUS para saída. As seguintes opções estão disponíveis:

* `No Pulses` - Quando um failsafe ocorre, o receptor parará de enviar qualquer mensagem.
* `Last Pos` - Quando um failsafe ocorre, o receptor continuará enviando as últimas posições de canal que ele recebeu junto com o bit de Failsafe.

### Modo de Antena {#antenna-mode_1}

A configuração `Antenna Mode` está disponível apenas para Receptores com Diversidade de Antena. Estas opções estão disponíveis:

* `Diversity` - Ambas as Antenas estarão ativas. O receptor mudará para a antena com melhor RSSI.
* `Ant1/Ant2` - Apenas uma antena estará habilitada (para tanto a recepção de comandos RC quanto o envio de Telemetria).

### Modo de Receptor {#receiver-mode}

A configuração `Receiver Mode` está disponível apenas para receptores de Diversidade Real. Estas opções estão disponíveis:

* `Gemini` - Receber em duas antenas RX simultaneamente em frequências diferentes, 40MHz de distância (para 2.4GHz) ou ~10MHz de distância (para 900MHz). Melhor usado quando você tem um Módulo TX com capacidade Gemini.
* `Diversity` - Ambas as Antenas estarão ativas. O receptor mudará para a antena com melhor RSSI.

No ExpressLRS 4.x esta opção foi removida e o Antenna Mode do receptor é gerenciado pela configuração do módulo TX e pelas capacidades do receptor durante o sync.

### Potência de Tlm {#tlm-power}

A configuração `Telemetry Power` é usada para ajustar a potência de transmissão de telemetria do receptor. Esta opção está disponível apenas em receptores com um Amplificador de Potência.

A configuração `MatchTX` mudará automaticamente a potência de saída de telemetria para corresponder ao que o transmissor relata estar usando. No modo MatchTX, o receptor inicializará na potência de saída padrão (geralmente potência máxima) até que uma atualização de potência seja recebida do transmissor, o que só está disponível no Wide Switch Mode ou em qualquer modo FullRes.

### Taxa de Inicialização {#init-rate}

Removido no ExpressLRS 3.4, veja [Init Rate](../../info/init-rate.md). A configuração `Initialization Rate` controla a packet rate com a qual o receptor começará a procurar pelo Sync Packet. Ao inicializar, o receptor ouvirá o Sync Packet começando pelo Modo RF ou Packet Rate mais rápido, descendo até o mais lento, e depois cicla, até que finalmente sincronize e faça bind. Definir este parâmetro próximo ou igual à Packet Rate que você definiu para o módulo TX permitirá que o receptor Faça Bind ou Conecte muito mais rápido.

### Team Race {#team-race}

O Team Racing permite a seleção entre múltiplos modelos conectados, ativando o failsafe de todos os modelos não selecionados. Veja [Team Racing](../../software/teamracing.md)

* `Channel` (padrão CH11 / AUX7) Canal TeamRace - O canal que é verificado no receptor para determinar o modelo atualmente selecionado. Não tem efeito se a TeamRace Position estiver definida como Disabled.
* `Position` (padrão Disabled) Posição TeamRace - Qual posição do Canal TeamRace ativa este modelo. Switches de 6 posições são suportados (1-6) assim como Low/Mid/High para usar um switch de 2 ou 3 posições.

### Loan Model/Return Model {#loan-modelreturn-model}

Estes comandos permitem ao usuário Emprestar/Devolver o modelo. Para mais informações, veja o guia [Loan Model](../../software/loan-model.md).

Isto está obsoleto e foi removido no ExpressLRS 3.4.0 em favor dos novos Procedimentos de Bind. Veja a página [binding](../binding.md) para detalhes ou a seção **Bind Storage** abaixo.

### Output Mapping {#output-mapping}

<figure markdown>
![Receptor Gemini](../../assets/images/lua/lua-otherRX-pwm.png)
</figure>

Esta pasta está disponível apenas para receptores PWM. Isto permitirá aos usuários definir opções para cada um dos pinos de saída dos seus receptores PWM.

* `Output Ch` - Selecione o Canal ou Pino no receptor PWM para mudar as configurações.
* `Input Ch` - Selecione qual Canal na sua Mix de Rádio enviará sua saída para o Canal PWM do Receptor.
* `Output Mode` - Selecione a taxa de comandos para o Pino de Saída. O melhor é defini-lo para a taxa de atualização do servo ou dispositivo.
* `Invert` - Defina esta opção como On ou Off para alternar a direção para o Canal de Saída.

Para mais informações, veja a página [Receptores PWM](../../hardware/pwm-receivers.md).

### Armazenamento de Bind {#bind-storage}

* `Persistent` - A informação de bind é mantida entre ciclos de energia.  
* `Volatile` - A informação de bind é esquecida após um ciclo de energia.

Esta opção está disponível no ExpressLRS 3.4.0 e mais novo. Veja os detalhes [aqui](https://github.com/ExpressLRS/ExpressLRS/pull/2542).

* `Returnable` - Introduzido no ExpressLRS 3.5.0. É usado para permitir que modelos sejam emprestados com segurança de uma frota se desbindados OTA. Uma frase de bind deve ser definida para isto funcionar corretamente. veja o [PR 2744](https://github.com/ExpressLRS/ExpressLRS/pull/2744) para detalhes.

### Comando do Modo de Bind {#enter-bind-mode-command}

Isto colocará o receptor no Bind Mode. Funciona mesmo se o receptor já foi flasheado com uma frase de bind ou já está em bind tradicional.

Este comando está disponível no ExpressLRS 3.4.0 e mais novo. Veja os detalhes [aqui](https://github.com/ExpressLRS/ExpressLRS/pull/2542).

### Model ID {#model-id}

Esta linha mostra o Model ID atualmente definido para o receptor quando o Model Matching está habilitado. Este número deve corresponder ao Receiver ID definido com o modelo ativo atual no handset do rádio, caso contrário, haverá Model Mismatch! Veja [Model Match](../../software/model-config-match.md) para mais detalhes.

## Recomendações {#recommendations}

* Para corrida onde performance máxima é indispensável, os modos `500Hz` ou mais rápidos, com o modo de Telemetria `Race`, são ideais. O Switch Mode `Hybrid` também é bom aqui.

* Para freestyle e voo geral diário, você pode usar os modos `250Hz` ou mais rápidos, com o modo de Telemetria `Std`. O Switch Mode não importa tanto aqui. Selecione o que for apropriado para as suas configurações de Flight Mode.

* Para asas fixas, recomendamos usar `100Hz Full Res`, junto com `Std` ou a Telemetry Ratio de sua escolha. O Switch Mode dependerá grandemente de quantos canais de resolução total você pretende usar.

* Para aplicações de Long Range, veja a página [Long Range Records](../../info/long-range.md) e experimente as configurações que os pilotos usaram para alcançar o alcance. Não há garantia de que você alcançará o mesmo alcance que eles, devido a vários fatores como Ruído RF em sua área, sua localização e posição e a orientação da antena na sua aeronave e nos módulos transmissores. Observe as leis e regulamentos locais.

## Solução de Problemas do Lua Script {#troubleshooting-the-lua-script}

### <span class="custom-heading" data-id="1">O ExpressLRS Lua Script está preso em `Loading...`</span> {#expresslrs-lua-script-is-stuck-at-loading}

??? Note "O ExpressLRS Lua Script está preso em `Loading...`"
    Volte ao [Guia de Radio Setup](tx-prep.md) e certifique-se de que o seu rádio está preparado para o ExpressLRS. Verifique se o módulo ExpressLRS TX está habilitado — caso contrário o script não pode ser carregado.

    Além disso, certifique-se de que o seu módulo foi flasheado com o firmware v3.0. Lua V3 para módulos flasheados com V3.0, Lua V2 para módulos flasheados com v2.x (incluindo alguns módulos novos de fábrica).

    Para módulos ExpressLRS recém-adquiridos, o flashing via USB é o método de atualização recomendado.

### <span class="custom-heading" data-id="2">Eu não consigo mudar o Switch Mode!</span> {#i-cannot-change-the-switch-mode}

??? Note "Eu não consigo mudar o Switch Mode!"
    Mudar o modo de switch requer que o módulo TX e o Receptor não estejam conectados um ao outro (sem C no canto superior direito do Lua Script). Desligue o receptor primeiro, mude o Switch Mode a partir do script Lua, depois ligue o receptor. O Switch Mode deve então ser aplicado.

### <span class="custom-heading" data-id="3">Eu não consigo mudar minha Packet Rate para F1000!</span> {#i-cannot-change-my-packet-rate-to-f1000}

??? Note "Eu não consigo mudar minha Packet Rate para F1000!"
    O F1000 requer taxas de baud mais altas que 400K. Primeiro atualize a configuração de baud rate no menu Model Setup ou no menu do sistema -> Hardware, reinicie o seu rádio para garantir que a configuração de baud rate foi aplicada e então mude a Packet Rate.

    Note que nem todo handset é capaz de taxas de baud mais altas que 400K. Veja o [Guia de Radio Setup](tx-prep.md) para os detalhes.

### <span class="custom-heading" data-id="4">Eu não consigo mudar para Taxas de Resolução Total!</span> {#i-cannot-change-to-full-resolution-rates}

??? Note "Eu não consigo mudar para Taxas de Resolução Total!"
    Como as Taxas de Resolução Total exigem Modos de Switch completamente diferentes, você precisa primeiro desconectar o Receptor e o módulo TX um do outro, como você faria para mudar o Switch Mode. Desligue o receptor, mude a Packet Rate para os modos de Resolução Total, selecione o seu esquema de Switch Mode e então ligue o receptor ou a aeronave.

### <span class="custom-heading" data-id="5">O VTX Admin não está funcionando mas eu consigo mudar os canais do VTX via menu OSD.</span> {#vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu}

??? Note "O VTX Admin não está funcionando mas eu consigo mudar os canais do VTX via menu OSD."
    Como o VTX Admin depende do MSP que por sua vez depende da Telemetria, certifique-se de que você tem a Telemetria habilitada na sua Configuração da controladora de voo e de que você está recebendo mais de 10 Sensores de Telemetria no seu rádio (página Model Setup -> Telemetry; Delete e Discover New sensors para atualizar a lista de sensores.)
    Além disso, certifique-se de que a Telem Ratio não está Off.

### <span class="custom-heading" data-id="6">Não há C no canto superior direito, e eu não estou recebendo Telemetria no meu rádio!</span> {#there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio}

??? Note "Não há C no canto superior direito, e eu não estou recebendo Telemetria no meu rádio!"

    Certifique-se de que a Telem Ratio não está definida como `Off`.
    Defina-a como `Std`, ou qualquer outro valor que não seja `Off`.

### <span class="custom-heading" data-id="7">Na v1.x, eu posso escolher 2W no Lua, mas eu não consigo mais fazer isso. O que houve?</span> {#on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives}

??? Note "Na v1.x, eu posso escolher 2W no Lua, mas eu não consigo mais fazer isso. O que houve?"
    Isto significa que o seu módulo não pode ir tão alto ou tão baixo. Os níveis de potência que você pode selecionar no novo script Lua são baseados nos níveis de potência que o seu módulo suporta.
    Isto também se aplica a outras opções como `Enable Backpack WiFi` ou `BLE Joystick`. Se o seu módulo não suporta nenhum destes recursos, ele não aparecerá no Lua Script.

<script src="../../../assets/javascripts/admonition-enhancement.js"></script>
