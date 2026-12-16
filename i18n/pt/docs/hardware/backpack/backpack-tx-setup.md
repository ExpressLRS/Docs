---
template: main.html
description: Como configurar, flashear, e atualizar a sua TX Backpack ExpressLRS.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Guia de Firmware da Transmitter Backpack {#transmitter-backpack-firmware-guide}

<figure markdown>
![Configurator da Backpack](../../assets/images/backpackconf.png)
<figcaption>Configurator da Backpack</figcaption>
</figure>

A maioria dos módulos ExpressLRS baseados em ESP vem com a TX Backpack. Uma "TX Backpack" se refere a um microcontrolador adicional com WiFi dentro do módulo TX, que pode se comunicar sem fio com "receptores Backpack". Isto permite que o TX se comunique com outros dispositivos como os seus Óculos (para mudar o canal do VRX), timers de corrida, trackers de antena, estações de controle terrestre, etc.

### Configuração {#setup}

- Abra o ExpressLRS Configurator e selecione `Backpack` na barra de menu à esquerda.
- Selecione a versão mais recente de Release da Backpack do menu suspenso `Releases`.
- Selecione o target do seu dispositivo. Se há um target que corresponde ao seu hardware, use-o. Se você não conseguir encontrar um target que corresponda ao seu módulo TX, use os targets `Generic backpack for any TX module`.
- Digite a sua frase de bind e o SSID e a Senha do seu WiFi Doméstico (Opcional).
- Escolha o seu `Flashing Method` baseado no seu hardware (escolha das opções abaixo):

### Flasheando via USB/UART (para módulos TX mais antigos com switches DIP / pinos jumper) {#flashing-via-usbuart-for-older-tx-modules-with-dip-switches-jumper-pins}

Aplica-se a: Módulos TX mais antigos que têm switches DIP ou pinos jumper, ex.: `módulos TX Happymodel`. Os módulos transmissores recentes não requerem qualquer preparação prévia antes de flashear o firmware da TX-Backpack. Se o seu módulo TX não tem nenhum switch DIP ou pino jumper, você pode pular este passo, e prosseguir para flashear via Passthrough ou WiFi.

Para módulos TX mais antigos como os Módulos TX Happymodel, você vai precisar mover os jumpers ou switches DIP para a posição correta antes de flashear o firmware. Por favor, veja a seção de Flasheando USB/UART do seu Módulo TX específico para a posição do jumper ou switch DIP.

- [Jumpers do ES24TX](../../quick-start/transmitters/es24tx.md#via-uart)
- [Jumpers do ES900TX](../../quick-start/transmitters/es900tx.md#via-uart)

Você precisa ativar o jumper ou switch DIP de `Backpack Flashing` (par do meio). Abrir a carcaça do módulo vai ser necessário também para acessar os Botões nos módulos. Tenha certeza de que o seu computador reconhece o seu módulo TX como um `USB to UART Bridge`. Os drivers do Windows estão linkados nos Guias de Flasheando.

Para os Módulos TX NamimnoRC Flash e Voyager sem uma tela OLED (Gen 1 baseado em STM), garanta que você é capaz de acessar a página de Web Update da Backpack (veja [Guia de Flasheando](../../quick-start/transmitters/flash2400.md)) via WiFi.

Para os módulos TX Happymodel, conecte-se ao seu computador via USB. Como declarado acima, o módulo deve ser detectado como um `USB to UART Bridge` e os jumpers/switches DIP estão definidos na posição correta (pinos/switches do meio devem estar On).

**Dança de Botões:** Alguns botões precisam ser pressionados no módulo enquanto o firmware está compilando. Pressione e Segure o botão `GPI0` então o botão `RST` (GPIO ainda pressionado) então solte o botão `RST` e então o botão `GPIO`.

<figure markdown>
![Botões do Módulo](../../assets/images/backpackbuttons.jpg)
<figcaption>Botões do Módulo</figcaption>
</figure>

- No Configurator, selecione a opção `UART` embaixo de `Flashing Method`.
- Garanta que você completou os passos na seção de Configuração acima, então clique em `Flash` no ExpressLRS Configurator.
- Aguarde o processo completar e você deve ver a notificação verde `Success`.
- Desplugue o USB e mude a posição dos jumpers/switches DIP para a `Normal Operation` (referencie a página do Guia de Flasheando do módulo para a posição correta).
- Coloque a tampa de volta no módulo e anexe-o à sua baia de módulo.

### Flasheando via Passthrough {#flashing-via-passthrough}

Aplica-se a: Módulos TX mais novos que NÃO têm switches DIP / pinos jumper, ex.: `Série Radiomaster Ranger`

- Plugue um Cabo de Dados USB no módulo TX.
- No Configurator, selecione a opção `Passthrough` embaixo de `Flashing Method`.
- Garanta que você completou os passos na seção de Configuração acima, então clique em `Flash` no ExpressLRS Configurator.
- Aguarde o processo completar e você deve ver a notificação verde `Success`.

### Flasheando via WiFi {#flashing-via-wifi}

Aplica-se a: Todos os módulos TX que têm uma Backpack (este método assume que o firmware da Backpack foi flasheado no passado e está funcional).

- Usando o script Lua do ExpressLRS, navegue até `WiFi Connectivity` e selecione `Enable Backpack WiFi`.
- O script Lua vai mostrar brevemente `Sending`, então retornar ao menu WiFi.
- O Access Point WiFi da Backpack (ou WiFi Doméstico, se você habilitou ele) vai ativar.

!!! info "WiFi Doméstico"
    Com o SSID e a Senha da sua Rede Doméstica definidos, quando você ativar o modo WiFi via o script Lua (`WiFi Connectivity` -> `Enabled Backpack WiFi`), a Backpack vai tentar conectar à sua Rede WiFi Doméstica. Uma vez conectada, você pode acessar a página de Web Update via http://elrs_txbp.local/ e enviar o seu firmware lá.

- Se você NÃO estiver usando WiFi Doméstico, conecte-se ao ponto de acesso WiFi `ExpressLRS TX Backpack` (a senha é `expresslrs`) e navegue no seu navegador para http://10.0.0.1/.
- Se você ESTIVER usando WiFi Doméstico, navegue no seu navegador para http://elrs_txbp.local/.
- No Configurator, selecione a opção `WIFI` embaixo de `Flashing Method`.
- Garanta que você completou os passos na seção de Configuração acima, então clique em `Flash` no ExpressLRS Configurator.
- Aguarde o processo completar e você deve ver a notificação verde `Success`.

- Como alternativa, você pode construir o arquivo de firmware, então arrastá-lo para a WebUI. Para fazer isto, garanta que você completou os passos na seção de Configuração acima, então clique em `Build` no ExpressLRS Configurator.
- Pegue o `firmware.bin.gz` construído (NÃO o extraia) e arraste-e-solte-o na seção File Upload da página web. Se você estiver usando uma Backpack baseada em ESP32, o nome do arquivo pode ser `firmware.bin`. Arraste-e-solte-o na seção File Upload da página web.
- Clique em `Update`. Aguarde um pouco (~10s) pelo "Update Success! Rebooting...". O AP deve desaparecer e desconectar automaticamente.

<figure markdown>
![WiFi ESP](../../assets/images/backpackwifiESP.png)
<figcaption>WiFi ESP</figcaption>
</figure>

### Flasheando via WiFi (Módulos TX NamimnoRC Gen1 mais antigos) {#flashing-via-wifi-older-namimnorc-gen1-tx-modules}

Para os Módulos TX NamimnoRC de Primeira Geração (Sem OLED), você vai ter que primeiro `Build` o firmware da Backpack. Uma vez construído, pegue o arquivo `backpack.bin` da pasta que o ExpressLRS Configurator abriu. Abra a URL http://elrs_tx.local no seu navegador e role para baixo até onde a seção **WiFi Backpack Firmware Update** está (mostrada na imagem abaixo). Se a página não estiver carregando, garanta que você seguiu o guia de Flasheando WiFi para estes módulos (veja [Guia de Flasheando](../../quick-start/transmitters/flash2400.md#via-wifi)).

<figure markdown>
![Backpack WiFi](../../assets/images/backpackwifi.png)
<figcaption>Backpack WiFi</figcaption>
</figure>

Aguarde um pouco (~10s) depois que a mensagem "Update Success! Rebooting..." aparecer antes de você fazer power cycle no módulo. A sua TX Backpack agora deve estar pronta.

### Flasheando via ETX Passthrough {#flashing-via-etx-passthrough}

Aplica-se a: Módulos TX ExpressLRS internos, ex.: `RadioMaster Zorro TX Backpack`, `RadioMaster TX16S Backpack`, etc.

!!! info "Para sua informação"
    Este método é o resultado do esforço colaborativo entre EdgeTX, RadioMaster, e ExpressLRS.

- Com o seu handset ligado, conecte um cabo de dados USB à porta de dados USB do Rádio.
- Selecione `USB Serial(Debug)` ou `USB Serial(VCP)` na janela de opções que aparece.

<figure markdown>
![imagem usb](../../assets/images/tx-internalUSBPlugged.jpg)
</figure>

<figure markdown>
![opção Debug](../../assets/images/tx-internalSerialDebug.jpg)
</figure>

- No Configurator, selecione a opção `EdgeTXPassthrough` embaixo de `Flashing Method`.
- Garanta que você completou os passos na seção de Configuração acima, então clique em `Flash` no ExpressLRS Configurator.
- Aguarde o processo completar e você deve ver a notificação verde `Success`.
- Desplugue o USB do handset e está feito!

## Como Verificar se Você Atualizou o Firmware da TX Backpack? {#how-to-check-you-have-updated-the-tx-backpack-firmware}

Tenha certeza de que você definiu os jumpers ou switches DIP nos seus módulos (se requerido, ex.: os Módulos TX Happymodel) para a posição `Normal Operation` (referencie o topo desta página). Isto permite que o chip ESP32 principal converse com o chip da Backpack. A Backpack NÃO vai funcionar propriamente se os switches DIP ou pinos jumper não estiverem na posição `Normal Operation`.

!!! info "Atenção"
    Mude a posição dos switches DIP ou pinos jumper para `Normal Operation` se requerido para o seu módulo (ex.: módulos TX Happymodel).

Navegue até a pasta `WiFi Connectivity` do script Lua do ExpressLRS e selecione `Enable Backpack WiFi`. Escaneie por Access Points, e **ExpressLRS TX Backpack** deve aparecer. Conecte-se a ele e aponte o seu navegador para http://10.0.0.1/.

Se você definiu o SSID e a Senha da sua Rede Doméstica, aponte o seu navegador para http://elrs_txbp.local/.

O banner principal vai lhe mostrar que tipo de dispositivo ele é e a versão de firmware que está flasheada nele.

## Configure a sua VRX Backpack {#setup-your-vrx-backpack}

Prossiga para a seção [Configuração da VRX Backpack](backpack-vrx-setup.md) para configurar a sua VRX Backpack, se desejado.

## Operação {#operation}

A seção [Uso da Backpack](esp-backpack.md#backpack-usage) fornece mais detalhes sobre a Operação da Backpack ExpressLRS, incluindo Binding, Códigos de Estado do LED, e mais.
