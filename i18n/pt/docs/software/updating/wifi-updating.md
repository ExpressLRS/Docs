---
template: main.html
description: Atualizando dispositivos ExpressLRS via WiFi usando métodos hotspot, rede doméstica ou atualização automática.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Métodos de Flashing {#flashing-methods}

**Com o lançamento da v2.0.0, haverá um total de 3 métodos diferentes para flashear os seus dispositivos via WiFi**

### Método 1: Hotspot {#method-1-hotspot}

**Build** o seu arquivo de firmware, seja via o ExpressLRS Configurator ou PlatformIO. O ExpressLRS Configurator abrirá uma pasta para você onde o arquivo de firmware correto foi criado e deve ser nomeado como `<target name>-<version>.bin` (ex.: para o Happymodel ES24TX, o arquivo será `HappyModel_ES24TX_2400_TX-2.0.0.bin`). Enquanto isso, o PlatformIO deve criar o arquivo dentro da pasta `\src\.pio\build\<target name>\`.

Coloque o seu dispositivo no modo WiFi Updating. Para módulos TX, isto é realizado usando o Script Lua do ExpressLRS. Selecione `WiFi Connectivity` seguido de `Enable WiFi` no script e ele deve entrar no modo WiFi. Para receptores, ligue o receptor e aguarde até que o tempo de `AUTO_WIFI_ON_INTERVAL` tenha decorrido ou segure o botão de boot por 5 segundos (continue segurando além do 'binding mode' em 1.5 segundos). Depois que o receptor entrar no modo WiFi, o LED no receptor vai piscar rápido (LED de cor única) ou pulsar verde/amarelo (LED RGB). Note que em alguns receptores, o botão de boot está ausente ou tem um propósito diferente depois que o receptor inicializou. Veja o manual do usuário do receptor.

Conecte-se ao hotspot que o dispositivo criou. Para módulos TX, este hotspot deve aparecer como **ExpressLRS TX**, enquanto para receptores, o hotspot terá um nome como **ExpressLRS RX**. Eles têm a mesma senha: `expresslrs`.  

??? Warning "Atualizando em Telefones (clique/toque para expandir)"
    Caso o seu computador não tenha capacidades WiFi, você pode usar também um smartphone com capacidade WiFi. A maioria dos telefones mostrará uma notificação depois de uma conexão bem-sucedida. Isto é porque o telefone não reconhece uma conexão com a internet. É recomendado reconhecer esta notificação porque o telefone pode desconectar novamente.

    No iOS, a WiFi Update Page pode abrir imediatamente. Você pode fechá-la via o botão "Cancel" no canto superior direito e escolher "Use without internet"

    <figure markdown>
    ![Reconhecimento iOS](../../assets/images/WifiHotspotIosAcknowledge.jpg)
    </figure>

    No Android, você pode ver uma notificação. Clique na notificação para abrir a WiFi Update Page e depois clique nos três pontos no canto superior direito e escolha "Use this network as is".
    
    <figure markdown>
    ![Reconhecimento android](../../assets/images/WifiHotspotAndroidAcknowledge.jpg)
    </figure>

    Agora continue com o guia abaixo.

!!! Note
    Os receptores, devido aos seus respectivos tamanhos, não têm antenas WiFi robustas e você vai ter que trazê-los mais perto do dispositivo do qual você está conectando. A janela que abre pode ser facilmente fechada.

<figure markdown>
![Hotspot ExpressLRS RX](../../assets/images/WifiHotspot.png)
</figure>

<figure markdown>
![Hotspot ExpressLRS TX](../../assets/images/WifiHotspotTX.png)
</figure>

Navegue o seu navegador para `http://10.0.0.1/` e a WiFi Update Page deve aparecer.

Usando o botão `Choose File`, navegue até a pasta onde o arquivo de Firmware está. Você também pode arrastar e soltar o arquivo da janela da pasta para o campo Choose File.

<figure markdown>
![Atualização de Firmware Web](../../assets/images/web-firmwareupdate.png)
</figure>

Clique no botão `Update` adjacente ao campo Upload, e o processo de Update deve começar. Uma barra de progresso será mostrada para mostrar o status do Update.

<figure markdown>
![Progresso de Atualização Web](../../assets/images/web-firmwareupdateProgress.png)
</figure>

Depois que o processo de Update completa, um Popup deve mostrar o resultado do Update. Normalmente, ele mostrará a Mensagem de Sucesso. Caso contrário, alguma informação será mostrada para a razão da falha, como um arquivo de firmware errado, firmware antigo ou um formato de arquivo de firmware errado.

<figure markdown>
![Sucesso de Atualização Web](../../assets/images/web-firmwareupdateSuccess.png)
</figure>

**NÃO** desconecte/desligue o dispositivo ainda. Para Módulos TX, aguarde o Script Lua retornar à sua Tela Principal, indicando que o Módulo TX reiniciou. Para receptores, aguarde até que o LED tenha começado a piscar novamente, ou você pode até esperar ele ativar o Modo WiFi novamente por precaução.

Além disso, usando esta mesma página de Wifi Update, você também pode configurar o receptor para conectar à sua Rede Wifi local, em preparação para os outros métodos (melhores).

<figure markdown>
![Entrar na Rede Web](../../assets/images/web-joinnetwork.png)
</figure>

### Método 2: Rede Doméstica {#method-2-home-network}

Este método só vai funcionar se o dispositivo foi configurado para conectar à Rede Wifi local, seja via a seção Join Network no Hotspot, ou ele está flasheado com um firmware com as opções de SSID e Senha da Rede WiFi Doméstica definidas.

**Build** o seu arquivo de firmware, seja via o ExpressLRS Configurator ou PlatformIO. O ExpressLRS Configurator abrirá uma pasta para você onde o arquivo de firmware correto foi criado e deve ser nomeado como `<target name>-<version>.bin` (ex.: para o Happymodel ES24TX, o arquivo será `HappyModel_ES24TX_2400_TX-2.0.0.bin`). Enquanto isso, o PlatformIO deve criar o arquivo dentro da pasta `\src\.pio\build\<target name>\`.

Coloque o seu dispositivo no modo WiFi Updating. Para módulos TX, isto é realizado usando o Script Lua do ExpressLRS. Simplesmente selecione `WiFi Update` no script e ele deve conectar à sua Rede WiFi. Para receptores, ligue o receptor e aguarde até que o tempo de `AUTO_WIFI_ON_INTERVAL` tenha decorrido e o LED no receptor esteja piscando rápido.

Usando o seu navegador, navegue até a página Wifi Update. Para Módulos TX, esta deve ser `http://elrs_tx.local`, enquanto para receptores, a URL deve ser `http://elrs_rx.local`.

Usando o botão `Choose File`, navegue até a pasta onde o arquivo de Firmware está. Você também pode arrastar e soltar o arquivo da janela da pasta para o campo Choose File.

<figure markdown>
![Atualização de Firmware Web](../../assets/images/web-firmwareupdate.png)
</figure>

Clique no botão `Update` adjacente ao campo Upload, e o processo de Update deve começar. Uma barra de progresso será mostrada para mostrar o status do Update.

<figure markdown>
![Progresso de Atualização Web](../../assets/images/web-firmwareupdateProgress.png)
</figure>

Depois que o processo de Update completa, um Popup deve mostrar o resultado do Update. Normalmente, ele mostrará a Mensagem de Sucesso. Caso contrário, alguma informação será mostrada para a razão da falha, como um arquivo de firmware errado, firmware antigo ou um formato de arquivo de firmware errado.

<figure markdown>
![Sucesso de Atualização Web](../../assets/images/web-firmwareupdateSuccess.png)
</figure>

**NÃO** desconecte/desligue o dispositivo ainda. Para Módulos TX, aguarde o Script Lua retornar à sua Tela Principal, indicando que o Módulo TX reiniciou. Para receptores, aguarde até que o LED tenha começado a piscar novamente, ou você pode até esperar ele ativar o Modo WiFi novamente por precaução.

### Método 3: Build e Flash {#method-3-build-and-flash}

Este método só vai funcionar se o dispositivo foi configurado para conectar à Rede Wifi local, seja via a seção Join Network no Hotspot, ou ele está flasheado com um firmware com as opções de SSID e Senha da Rede WiFi Doméstica definidas.

Coloque o seu dispositivo no modo WiFi Updating. Para módulos TX, isto é realizado usando o Script Lua do ExpressLRS. Simplesmente selecione `WiFi Update` no script e ele deve iniciar o Update Hotspot. Para receptores, ligue o receptor e aguarde até que o tempo de `AUTO_WIFI_ON_INTERVAL` tenha decorrido e o LED no receptor esteja piscando rápido.  

Defina os seus User Defines ou Firmware Options. Certifique-se de que você selecionou o Target correto.

Com o PlatformIO, selecione **Upload** com o Wifi Target. Com o ExpressLRS Configurator, clique em **Build and Flash**. Aguarde o Compile terminar e você deve ver uma seção do log como a imagem abaixo:

<figure markdown>
![Log de Atualização WiFi](../../assets/images/WifiUpdateLog.png)
</figure>

**NÃO** desconecte/desligue o dispositivo ainda. Para Módulos TX, aguarde o Script Lua retornar à sua Tela Principal, indicando que o Módulo TX reiniciou. Para receptores, aguarde até que o LED tenha começado a piscar novamente, ou você pode até esperar ele ativar o Modo WiFi novamente por precaução.
