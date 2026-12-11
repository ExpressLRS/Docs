---
template: main.html
description: Como configurar, flashear, e atualizar a sua Backpack ExpressLRS de Óculos HDZero.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Flasheando a Backpack dos Óculos HDZero: {#flashing-the-hdzero-goggles-backpack}

Depois de construir o firmware de VRX, copie os seguintes 4 arquivos em uma pasta chamada `ELRS` na raiz do cartão SD:
- firmware.bin
- partitions.bin
- bootloader.bin
- boot_app0.bin

Insira o cartão SD nos óculos e inicialize os óculos como normal.

O primeiro passo é garantir que você tem a backpack habilitada na página `Connections` nos óculos.

![Connections](../../assets/images/hdzero/connections.png)

Role para baixo até a página `Firmware` e selecione a opção `Update ESP32`.

![Firmware](../../assets/images/hdzero/firmwarepage.png)

Os 4 arquivos de firmware serão flasheados na backpack ESP32, e você deve ver uma barra de progresso com o nome do arquivo atual sendo flasheado no início.

![Enviando](../../assets/images/hdzero/uploading.png)

Quando o envio tiver completado, a página vai exibir a versão (ou branch) do firmware da backpack que está instalada ao lado do botão de update.

![Completo](../../assets/images/hdzero/uploadcomplete.png)

## Iniciando o WiFi da Backpack {#starting-backpack-wifi}

Para iniciar o endpoint WiFi na backpack, navegue até a página `Connections` da UI dos óculos e selecione a opção `Start Backpack WiFi`. Se você configurou a sua backpack com as suas credenciais de WiFi doméstico, ela vai tentar conectar àquela e vai recorrer a criar um access point se não conseguir conectar, com o nome `ExpressLRS VRX Backpack` e senha `expresslrs`. A web UI vai estar disponível como `http://elrs_vrx` ou `http://elrs_vrx.local`.

## Fazendo Bind ao seu Transmissor {#binding-to-your-transmitter}

!!! info "Atenção"
    Já que os óculos têm um botão de bind na página `Connections` na UI, a opção de entrar no modo de binding fazendo power-cycling 3x para fazer bind foi desabilitada.

Se você entrou com a mesma frase de bind que no seu módulo TX e TX backpack ao construir o firmware da backpack dos óculos, o seu dispositivo vai conectar automaticamente. Você pode validar isto olhando o UID ao lado do botão `Start Backpack Binding` na página `Connections` na UI dos óculos.

Se você NÃO entrou com a sua frase de bind no ExpressLRS Configurator ao construir o firmware da sua backpack, você pode usar a opção `Start Backpack Binding` na página `Connections` na UI. Depois que você selecionar esta opção, os óculos vão esperar por uma mensagem de bind do seu transmissor. Para executar o bind do transmissor, carregue o Script Lua do ExpressLRS no seu handset de rádio e selecione a opção `[Bind]` lá. Quando a mensagem for enviada e os óculos tiverem recebido a mensagem de bind, eles devem exibir `Success` no lugar do texto do botão. Se eles não receberem uma mensagem de bind, eles vão fazer timeout após 2 minutos e exibir uma mensagem `Timeout`.

Você pode validar o binding navegando até a página `Connections` e verificando que o UID correto está exibido ao lado do botão `Start Backpack Binding`.
