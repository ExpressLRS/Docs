---
template: main.html
description: O ExpressLRS pode ser configurado como um link de dados serial transparente bi-direcional, pelo ar.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTA"
    Com a adição do suporte a [MAVLink](mavlink.md) no ELRS 3.5, não é mais recomendado usar o Airport para telemetria MAVLink. Por favor, veja a página [MAVLink](mavlink.md) para mais informações.
	
## Descrição {#description}

O AirPort fornece uma opção de firmware que permite que você transforme um par normal de transmissor e receptor ExpressLRS em um link de dados serial transparente bi-direcional, pelo ar.
Um Módulo TX pode conectar via USB a um laptop, e módulos RX (ou aqueles flasheados usando RX-as-TX) podem conectar a uma UART livre no seu dispositivo, como de costume. Isto permite um link de dados serial sem fio entre TX e RX, como se estivessem conectados diretamente via serial. Note que devido ao tamanho do pacote e aos parâmetros sensíveis de modulação LoRa usados pelo ELRS, a [taxa de dados](#data-rate-vs-baud-rate) é relativamente lenta. Além disso, como o protocolo não tem conhecimento dos dados sendo transportados, não há ACK ou retransmissão, o que pode resultar em pacotes perdidos.

!!! warning "Aviso"
    A opção AirPort completamente substitui o link RC, e o reutiliza como um link de dados. Se você pretende reter o controle RC via ELRS, você vai precisar executar 2x TXs e 2x RXs no solo e no ar, respectivamente. Um par TX+RX envia os dados do seu link RC normal, exatamente como faz agora, e o outro par TX+RX envia os dados seriais.

## Hardware Necessário {#required-hardware}

<figure markdown>
![Hardware do AirPort](../assets/images/airport-hardware.png)
<figcaption>Hardware do AirPort</figcaption>
</figure>

* **Módulo TX ExpressLRS**: Um Módulo TX externo dedicado é necessário para o link de dados. O TX idealmente deve ter uma porta USB externa para facilitar a conexão a um computador (assumindo que um computador seja o endpoint desejado para o link de dados). Também é favorável usar um módulo com uma tela e um botão de 5 vias, o que torna a seleção de packet rate e potência mais fácil. O TX deve usar um microcontrolador baseado em ESP (para acesso à WebUI).
* **RX ExpressLRS**: Qualquer receptor ExpressLRS baseado em ESP é compatível com o AirPort (tecnicamente receptores baseados em STM também podem funcionar, mas será mais difícil de configurar e portanto não é coberto neste guia). Receptores com output de potência de telemetria mais alto (ou seja, 100mW de potência de telemetria) fornecerão melhores resultados.

!!! tip "Banda de frequência"  
      Se você planeja usar dois links ELRS simultâneos na aeronave (um para RC e um para telemetria), é ALTAMENTE recomendado usar frequências diferentes para cada link. Por exemplo, você verá bons resultados com RC em 2.4GHz e AirPort em 900MHz. O alcance será severamente reduzido se tanto RC quanto AirPort estiverem na mesma banda de frequência.

## Taxa de Dados versus Taxa de Baud {#data-rate-vs-baud-rate}

O AirPort usa um buffer de 64 bytes para enfileirar bytes que ele recebe da FC ou GCS, antes de enviá-los pelo ar. Se o buffer transbordar, todos os 64 bytes são descartados. Por esta razão, é MUITO importante selecionar uma taxa de baud serial que limite o fluxo de bytes seriais para corresponder à taxa de dados máxima over-the-air (OTA).

A taxa de dados OTA é determinada pela packet rate selecionada. Uma packet rate mais rápida resultará em uma taxa de dados mais alta à custa do alcance. A tabela abaixo mostra a taxa de baud que você deve usar ao configurar o recurso AirPort.

| Packet Rate | Taxa de Dados OTA Máxima (bytes/s) | Taxa de Baud a Selecionar |
|---|---|---|
| 25Hz | 62 | 600 |
| 50Hz | 125 | 1200 |
| 100Hz | 250 | 2400 |
| 100Hz Full Res | 500 | 4800 |
| 150Hz | 375 | 2400 |
| 200Hz | 500 | 4800 |
| 200Hz Full Res | 1000 | 9600 |
| 250Hz | 625 | 4800 |
| 333Hz Full Res | 1665 | 14400 ou 9600 |
| 500Hz | 1250 | 9600 |
| 1000Hz | 2500 | 19200 |
| 1000Hz Full Res | 5000 | 38400 |

Uma boa baseline é:

  * 100Hz Full Res em 4800 baud para 868/915MHz
  * 333Hz Full Res em 14400 ou 9600 baud para 2.4GHz

## Configurando o AirPort {#configuring-airport}

!!! warning "Aviso"
    Depois que o AirPort é habilitado, não haverá maneira de acessar as configurações do RX a partir do script Lua. Antes de habilitar a opção AirPort, é recomendado que você faça bind do TX e RX normalmente, e (usando o Lua) defina o output de potência de telemetria do RX para máximo. Se você já tem o AirPort habilitado, e precisa mudar a potência do RX, você vai precisar desabilitar a caixa de seleção AirPort fazendo o reverso dos passos abaixo, mudar a potência usando o Lua, e então reabilitar o AirPort.

!!! warning "Frases de bind"
    Use uma frase de bind que seja diferente daquela que você está usando para o seu link RC se você pretende executar RC + AirPort em paralelo, de QUALQUER maneira.


=== "TX Modules"

      1. Flashe o Módulo TX com a versão de lançamento mais recente do ELRS (o AirPort está disponível na `v3.3.0` em diante).  

      2. Habilite o WiFi no módulo TX. Isto pode ser habilitado inserindo o TX em um handset, e no script Lua selecionar `WiFi Connectivity` -> `Enable WiFi`. O WiFi também pode ser habilitado via tela + 5 vias se o seu TX tiver uma (enquanto alimentado via USB).

      3. Usando um computador ou dispositivo móvel, conecte-se ao WiFi do TX usando o seu método preferido (hotspot ou WiFi doméstico).

      4. Abra a WebUI (`10.0.0.1` para hotspot, ou `http://elrs_tx.local` para WiFi doméstico) em um navegador.

      5. Na WebUI do ELRS, marque a caixa de seleção `Use as AirPort Serial device`.

      6. No campo `AirPort UART baud`, digite a sua taxa de baud desejada. IMPORTANTE: Preste muita atenção na seção "Data rate vs Baud rate" acima ao escolher o seu baud. Um bom padrão é `9600` baud para 2.4GHz e `4800`` baud para 868/900MHz.

      7. Clique em `SAVE & REBOOT`.

=== "RXes"

      1. Flashe o RX com a versão de lançamento mais recente do ELRS (o AirPort está disponível na `v3.3.0` em diante).  

      2. Habilite o WiFi no RX. Isto pode ser habilitado ligando o RX com nenhum TX ligado e aguardando o timeout do WiFi.

      3. Usando um computador ou dispositivo móvel, conecte-se ao WiFi do RX usando o seu método preferido (hotspot ou WiFi doméstico).

      4. Abra a WebUI (`10.0.0.1` para hotspot, ou `http://elrs_rx.local` para WiFi doméstico) em um navegador.

      5. Na WebUI do ELRS, marque a caixa de seleção `Use as AirPort Serial device`.

      6. No campo `UART baud`, digite a sua taxa de baud desejada. IMPORTANTE: Preste muita atenção na seção "Data rate vs Baud rate" acima ao escolher o seu baud. Um bom padrão é `9600` baud para 2.4GHz e `4800`` baud para 868/900MHz.

      7. Clique em `SAVE & REBOOT`.

### (Opcional) Verificações de Operação Pré-Instalação {#optional-pre-installation-operation-checks}

Depois que você habilitou a configuração AirPort tanto no TX quanto no RX, eles devem estar prontos para enviar dados seriais bi-direcionais. Se você tiver um FTDI (adaptador USB para serial) à mão, você pode confirmar que o link está funcionando como esperado antes de instalá-lo em uma aeronave.

1. Usando um cabo USB adequado, conecte o seu módulo TX a um computador.
2. Abra um cliente de terminal serial, como o PuTTY, e conecte-se à porta COM do seu módulo TX usando a taxa de baud que você escolheu na seção acima.
3. Conecte o seu FTDI ao seu computador, e conecte o RX ao FTDI
4. Abra uma segunda instância do PuTTY, e conecte-se à porta COM do seu FTDI usando a taxa de baud que você escolheu na seção acima.
5. Digite caracteres em cada janela do PuTTY, e confirme que você pode vê-los na sessão de terminal oposta (ou seja, digitar no PuTTY do TX deve resultar nos mesmos caracteres aparecendo na janela do PuTTY do RX). Se você vir comunicações, tudo está funcionando.

## Instalação {#installation}

Conecte o RX a uma UART sobressalente na sua controladora de voo, como de costume:

<figure markdown>
![Fiação do Receptor AirPort](../assets/images/betaFPVrx2400.png)
<figcaption>Exemplo de Fiação do Receptor AirPort</figcaption>
</figure>

Usando a ferramenta Configurator apropriada para o firmware da sua FC, configure a sua UART selecionada com o seu protocolo de telemetria desejado. Por exemplo, se estiver usando o AirPort para MAVLink no ArduPilot, você definiria:

* `SERIALN_BAUD` para o baud que você digitou na seção acima,
* `SERIALN_OPTIONS` para `0`,
* `SERIALN_PROTOCOL` para `1` ou `2` (para MAVLink v1 ou MAVLink v2).

Conecte o TX a um computador via USB, abra o programa que você pretende ver a telemetria, e então conecte-se à porta COM do seu módulo TX no baud que você digitou acima. Por exemplo, se estiver usando o AirPort para MAVLink no ArduPilot, você abriria o Mission Planner / QGC etc. e selecionaria a porta COM do TX, digitaria o baud, e então clicaria em Connect.
