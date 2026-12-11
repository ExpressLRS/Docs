---
template: main.html
description: Como conectar, configurar, flashear, e atualizar a sua VRX Backpack de Óculos ExpressLRS.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Métodos de Flasheando para o Dispositivo Backpack: {#flashing-methods-for-backpack-device}

Antes de ligar a sua VRX Backpack ao seu Módulo VRX, você PRIMEIRO deve flashear o firmware da VRX Backpack, seja via WiFi ou UART/FTDI.

Boas candidatas de VRX Backpack são os receptores EP1 ou EP2 da Happymodel pois estes têm Pads de Boot em vez de Botões de Boot. O Pad de Boot vai ser reutilizado para o sinal de SPI Clock do módulo VRX.

O firmware de VRX que você vai flashear no seu Dispositivo Backpack vai depender de qual módulo VRX você quer conectá-lo. Se você não flashear o firmware correto, ele não vai funcionar propriamente.

### Flasheando via WiFi (Receptores ExpressLRS Baseados em ESP) {#flashing-via-wifi-esp-based-expresslrs-receivers}

Ligue o seu dispositivo de VRX Backpack selecionado (conecte os pads 5v e GND a qualquer fonte de energia 5v). Deixe ele entrar no modo de Web Update WiFi (LED piscando rápido) e carregue a página de Web Update WiFi. Na barra de Endereço do seu navegador, adicione `?force=true` para garantir que ele vai aceitar o firmware da VRX Backpack. A URL resultante deve ler `http://10.0.0.1/?force=true` (se você conectou via Access Point) ou `http://elrs_rx.local/?force=true` (se o seu dispositivo conectou à sua rede WiFi local).

!!! note "Nota"
    O `?force=true` não é necessário para receptores baseados em ESP com firmware de fábrica. Ele é somente requerido se você flasheou o receptor previamente e quer reutilizá-lo como uma VRX Backpack.

Vá até a seção de Assets do [Release da Backpack](https://github.com/ExpressLRS/Backpack/releases) no GitHub, baixe o `Download` do binário adequado para o seu módulo VRX. Envie este binário no dispositivo VRX usando a página de Web Update. Aguarde (~30s) até que o LED no dispositivo VRX tenha acendido de novo.

Como alternativa, você pode usar o ExpressLRS Configurator para criar os seus binários para você. **Build** o seu binário, com a `frase de bind` definida (Opcional) bem como o SSID e a Senha da Rede Doméstica (Opcional; disponível a partir da 0.2.0). Envie o binário resultante na página de Web Update WiFi conforme descrito acima.

### Flasheando via UART/FTDI {#flashing-via-uartftdi}

!!! note "Nota"
    Este método é melhor usado para as VRX Backpacks DIY ESP01F, pois estes dispositivos não têm nenhum firmware da fábrica.  

Conecte o seu pino RX do FTDI no pad TX do seu Dispositivo VRX, e o pino TX do FTDI no pad RX do Dispositivo VRX; então os pads 5V e GND. O Pad de Boot precisa ser pontado com o pad Terra. Conecte o seu FTDI, com o dispositivo VRX conectado, em uma porta USB livre (o LED do Dispositivo VRX deve acender FIRME). Usando o ExpressLRS Configurator, selecione o seu módulo VRX, selecione o método `via UART` e defina a sua `frase de bind` (Opcional) e o SSID e a Senha da Rede Doméstica (Opcional; Disponível a partir da 0.2.0). Clique em **Build and Flash** e a compilação e o flasheando devem começar. Se feito certo, a barra de Success deve aparecer e a sua VRX Backpack agora deve estar pronta para ser fiada no seu Módulo VRX selecionado.

### Flasheando o TBS Fusion pela Primeira Vez {#flashing-tbs-fusion-for-the-first-time}

Você vai precisar de um dongle FTDI (Ponte USB para UART) para flashear o firmware da VRX Backpack no seu módulo TBS Fusion pela primeira vez. Você também vai ter que seguir o [Guia de Unbricking do Módulo WiFi](https://team-blacksheep.freshdesk.com/support/solutions/articles/4000153255-tbs-cloud-unbrick-the-wifi-module?fbclid=IwAR0LlQEbzJ0kd7iG-W6yli3Ng90PlYGFLlkun7lFB5pcNIfGGNFvYFUuY5Q) do TBS Fusion mas em vez de enviar o arquivo de Firmware WiFi da TBS, você vai enviar o Firmware da VRX Backpack que o ExpressLRS Configurator compilou de **Build**.

Quaisquer atualizações de firmware subsequentes podem ser feitas via WiFi.

## Começando com a 0.2.0, Você Também Pode Atualizar via o seu WiFi Doméstico {#starting-with-020-you-can-also-update-via-your-home-wifi}

Com o SSID e a Senha da sua Rede Doméstica definidos, quando você ativar o modo WiFi via o script Lua (`WiFi Connectivity` -> `Enabled VRX WiFi`), a Backpack vai tentar conectar à sua Rede WiFi Doméstica. Uma vez conectada, você pode acessar a página de Web Update via http://elrs_vrx.local/ e enviar o seu firmware lá.

O ExpressLRS Configurator também vai detectar o dispositivo depois que ele tiver sido conectado. Ele vai ser listado na seção "Device List", e você pode pressionar `SELECT`, para que o target correto seja automaticamente selecionado para o **Build**.

Como alternativa, você também pode **Build and Flash** via o Configurator através do WiFi sem ter que acessar a página de Web Update (assim como qualquer receptor ExpressLRS baseado em ESP).

## Configuração do Módulo VRX Antes de Fiar Tudo {#vrx-module-setup-before-wiring-it-all-up}

**IMPORTANTE:** Você vai precisar definir o seu módulo VRX para a banda e o canal mais alto que ele pode ir, geralmente Race 8 (5917MHz) antes de ligar qualquer VRX Backpack. Isto é para garantir que a VRX Backpack saiba "onde ela está" nos canais selecionáveis.

## Conectando a VRX Backpack ao seu Módulo VRX {#connecting-the-vrx-backpack-to-your-vrx-module}

Módulos VRX atualmente suportados incluem:

* ImmersionRC Rapidfire  
* SkyZone SteadyView
* Módulo RX5808 Genérico
* FENIX Module
* Shark Byte RX5.1 HDZero Module

As VRX Backpacks se comunicam com estes módulos via SPI, e requerem 3 linhas de sinal: `CLK`, `DATA`, `CS`. Adicionalmente, dependendo da sua VRX Backpack, eles vão precisar de `5v` (Receptor ExpressLRS baseado em ESP) ou `3.3v` (módulo ESP01F) e claro a linha `GND`.

<figure markdown>
![backpack EP](../../assets/images/backpackEP.png)
</figure>

<figure markdown>
![Fiado](https://github.com/ExpressLRS/Backpack/raw/master/img/ep1-install-rapidfire/EP1-wired-boot0.JPG)
</figure>

Para o Módulo ESP01F, você vai ter que conseguir um regulador de voltagem como um `AMS1117` (Regulador de Voltagem Low Drop-out de 1A) que vai baixar a voltagem de 5V do módulo VRX para o `3.3v` necessário.

<figure markdown>
![Fiação do ESP01f](https://github.com/ExpressLRS/Backpack/raw/master/img/esp-wiring-diagram.jpg)
</figure>

<figure markdown>
![Tudo Fiado](https://github.com/ExpressLRS/Backpack/raw/master/img/heat-shrink.jpg)
</figure>

### Conexão da Backpack Rapidfire {#rapidfire-backpack-connection}

Siga o guia de fiação abaixo para o módulo Rapidfire. Tenha certeza de que o módulo VRX está definido para R8 (5917) para isto funcionar propriamente.

<figure markdown>
![Conexão Rapidfire](https://github.com/ExpressLRS/Backpack/raw/master/img/rf-wiring0diagram.jpg)
</figure>

<figure markdown>
![Backpack Rapidfire](https://github.com/ExpressLRS/Backpack/raw/master/img/esp-on-rf.jpg)
</figure>

A VRX Backpack se encaixa firmemente na baia do módulo. Nenhum mod adicional é necessário.

<figure markdown>
![Rapidfire na Baia](https://github.com/ExpressLRS/Backpack/raw/master/img/installed.jpg)
</figure>

<figure markdown>
![Rapidfire Coberto](https://github.com/ExpressLRS/Backpack/raw/master/img/front-cover.jpg)
</figure>

### Conexão da Backpack SteadyView {#steadyview-backpack-connection}

Você vai precisar dessoldar 3 pinos do módulo, ou cortá-los.  

Siga a fiação mostrada na imagem abaixo:

<figure markdown>
![Fiação Steadyview](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Wiring.jpg)
</figure>

* O fio azul é o pino CLK (Pino 1; conectado ao pad de Boot, se usando um Receptor ExpressLRS).
* O fio verde é o pino DATA (Pino 2; conectado ao pad RX, se usando um Receptor ExpressLRS).
* O fio amarelo é o pino CS (Pino 3; conectado ao pad TX, se usando um Receptor ExpressLRS).

Os fios de alimentação são conectados da seguinte forma:

* O fio preto é GND e conectado ao Pino 7 do módulo VRX.
* O fio vermelho é a alimentação de 5V e é conectado ao último Pino do módulo (Pino 9).

<figure markdown>
![Arrumando-o](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Assembled.jpg)
</figure>

<figure markdown>
![Coberto](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Lid-On.jpg)
</figure>

### Conexão do Módulo Shark Byte RX5.1 HDZero {#shark-byte-rx51-hdzero-module-connection}

O VRX tem uma UART de fácil acesso na placa principal, que é acessada removendo os 4 parafusos que seguram a placa traseira.
Use o suporte dos óculos para puxar a placa traseira da carcaça.

Solde a sua backpack VRX como mostrado abaixo:

<figure markdown>
![Diagrama de fiação RX5.1 - GND-GND, TX-RX, RX-TX, 5V da borda interna do regulador de voltagem "N"](../../assets/images/RX5.1-Backpack-wiring.jpg)
</figure>

É improvável que você consiga fechar a placa traseira com o módulo da backpack entre a placa e a placa principal. Há duas soluções:

* Passe os fios para fora das saídas de resfriamento e monte-os externamente
* Monte a backpack no patch frontal, passando os fios através do suporte dos óculos como mostrado abaixo:

<figure markdown>
![Módulo backpack RX5.1 localizado atrás dos patches frontais](../../assets/images/RX5.1-Backpack-patch-mounting.jpg)
</figure>

### Conexão RX5808 Genérica {#generic-rx5808-connection}

Tenha certeza de que o seu RX5808 está rodando no modo SPI. Então fie-o como mostrado abaixo:
<figure markdown>
![Fiação RX5808 genérica](../../assets/images/GenericRX5808.jpg)
</figure>

## Como Verificar se Você Atualizou o Firmware da VRX Backpack? {#how-to-check-you-have-updated-the-vrx-backpack-firmware}

Navegue até a pasta `WiFi Connectivity` do script Lua do ExpressLRS v3 e selecione `Enable VRX WiFi`.
O LED vai começar a piscar rapidamente.
Escaneie por Access Points e **ExpressLRS VRX Backpack** deve aparecer. Conecte-se a ele e aponte o seu navegador para http://10.0.0.1/.

Se você definiu o SSID e a Senha da sua Rede Doméstica, aponte o seu navegador para http://elrs_vrx.local/.

O banner principal vai lhe mostrar que tipo de dispositivo ele é e a versão de firmware que está flasheada nele.

## Configure a sua TX Backpack {#setup-your-tx-backpack}

Prossiga para a seção [Configuração da TX Backpack](backpack-tx-setup.md) para configurar a sua TX Backpack.

## Operação {#operation}

A seção [Uso da Backpack](esp-backpack.md#backpack-usage) fornece mais detalhes sobre a Operação da Backpack ExpressLRS, incluindo Binding, Códigos de Estado do LED, e mais.
