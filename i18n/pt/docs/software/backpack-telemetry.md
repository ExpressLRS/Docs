---
template: main.html
description: A Backpack do ExpressLRS pode encaminhar dados de telemetria a sistemas de terceiros via ESPNOW.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Introdução {#introduction}
A versão 3.4+ do ELRS introduz uma nova opção na seção Backpack do script LUA do ELRS chamada "Telemetry." Este recurso permite que um Transmissor ELRS equipado com Backpack encaminhe quadros de telemetria CRSF a qualquer par que seja capaz de receber mensagens ESPNOW. Estes quadros podem ser consumidos por quaisquer receptores Backpack que estejam em bind com a sua frase de bind.

<figure markdown>
![Integração Sentinel](../assets/images/backpack-telemetry.png)
<figcaption>Integração Sentinel</figcaption>
</figure>

Esta capacidade é particularmente útil para dispositivos como o Sentinel Antenna Tracker, que pode se inscrever em pacotes de telemetria ESPNOW e ler dados de GPS do feed de telemetria. Veja [a página do produto Sentinel](https://www.virtualpilot.co.uk/)

## Pré-requisitos {#prerequisites}
- Transmissor e receptor ELRS com o firmware mais recente.
- Receptor com capacidade de Backpack (ex.: no Sentinel Antenna Tracker).
- Script LUA do ELRS configurado no seu transmissor.

## Configurando o Recurso de Telemetria da Backpack {#setting-up-the-backpack-telemetry-feature}

### Passo 1: Atualize o Firmware {#step-1-update-firmware}
Garanta que tanto o seu transmissor quanto o receptor estão rodando o firmware mais recente. Siga o [guia de atualização de firmware](https://www.expresslrs.org/quick-start/getting-started/) para instruções detalhadas. Este recurso está disponível na v3.4.0 em diante.

### Passo 2: Habilite a Telemetria da Backpack no Script LUA do ELRS {#step-2-enable-backpack-telemetry-in-elrs-lua-script}
1. **Acesse o Script LUA:**
      - Ligue o seu transmissor e navegue até o menu System.
      - Execute o script LUA do ELRS.

2. **Navegue até a Seção Backpack:**
      - Role para encontrar a seção "Backpack" dentro do script LUA.
      - Selecione a opção "Telemetry".

3. **Habilite a Telemetria da Backpack:**
      - Defina a opção "Telemetry" para `ESPNOW`.
      - Saia do script.

      **NOTA:** A telemetria da Backpack é transmitida na banda WiFi de 2.4G, via ESPNOW (isto deve ter um impacto muito limitado em quaisquer sinais LoRa, pois é modulado via OFDM como um hotspot WiFi normal). Cada mensagem de telemetria que o seu transmissor recebe da aeronave será retransmitida via ESPNOW. Você pode querer desabilitar a Telemetria da Backpack para reduzir a sua pegada no piso de ruído de RF quando você não a estiver usando, especialmente se você estiver em algo como um dia de corrida, onde frequentemente há contenção no espectro de RF. Para desabilitar a Telemetria da Backpack:

      - Execute o script LUA do ELRS.
      - Role para encontrar a seção "Backpack" dentro do script LUA.
      - Selecione a opção "Telemetry".
      - Defina a opção "Telemetry" para `Off`.
      - Saia do script.

### Passo 3: Faça Bind dos Receptores Backpack {#step-3-bind-backpack-receivers}
Garanta que os seus receptores Backpack (ex.: aquele no Sentinel Antenna Tracker) estão em bind usando a sua frase de bind. Isto permite que eles recebam dados de telemetria enviados via ESPNOW. Veja [o guia de configuração ELRS do Sentinel](https://github.com/aat-sentinel/Documentation/blob/main/Sentinel%20AAT%20lite%20User%20Guide%20-%20ELRS%20setup.pdf)

## Usando o Recurso de Telemetria com o Sentinel Antenna Tracker {#using-the-telemetry-feature-with-sentinel-antenna-tracker}

### Configuração do Sentinel {#sentinel-configuration}
O Sentinel Antenna Tracker inclui um receptor com capacidade de Backpack ESP12 que pode consumir quadros de telemetria ESPNOW. Garanta que o tracker está corretamente configurado para se inscrever em pacotes de telemetria ESPNOW. Veja [o guia de configuração ELRS do Sentinel](https://github.com/aat-sentinel/Documentation/blob/main/Sentinel%20AAT%20lite%20User%20Guide%20-%20ELRS%20setup.pdf)

### Visualizando Dados de Telemetria {#viewing-telemetry-data}
Depois de configurado, ligue a sua aeronave equipada com GPS e estabeleça o link entre o seu Transmissor e Receptor ELRS. Garanta que a telemetria de GPS está sendo recebida no seu Handset (vá até o menu Model no EdgeTX, e inspecione a página Telemetry para garantir que você está obtendo coordenadas de GPS). O Sentinel Antenna Tracker vai ser capaz de ler dados de GPS e outra informação de telemetria do feed de telemetria fornecido pelo transmissor ELRS.

## Casos de Uso Avançados {#advanced-use-cases}
Este novo recurso de telemetria pode ser expandido para várias aplicações, ex.:

- Monitoramento de dados de voo em tempo real.
- Integração com outros dispositivos compatíveis com ESP Backpack.

Qualquer microcontrolador baseado em ESP da Espressif, como o ESP32 ou ESP8266 (e muitas variantes), é capaz de receber quadros ESPNOW. Um firmware personalizado pode ser escrito para decodificar a telemetria CRSF e consumi-la na sua própria solução personalizada. Veja [este guia de ESPNOW](https://randomnerdtutorials.com/esp-now-esp32-arduino-ide/) para um exemplo de desenvolvimento usando ESPNOW.

## Solução de Problemas {#troubleshooting}
Se você encontrar problemas:

- **Sem Dados de Telemetria:** Garanta que a opção "Telemetry" está definida como `ESPNOW` na seção Backpack do script LUA e que o firmware está atualizado. Também verifique se a sua Proporção de Telemetria está definida para um valor que seja capaz de fornecer pacotes de telemetria frequentes. Como regra geral, uma proporção em algum lugar entre 1:2 e cerca de 1:16 (dependendo da sua packet rate) vai bastar. Veja [Packet Rate e Proporção de Telemetria](https://www.expresslrs.org/quick-start/transmitters/lua-howto/#packet-rate-and-telemetry-ratio) e [Telemetria](https://www.expresslrs.org/quick-start/pre-1stflight/#telemetry)

- **Problemas de Binding:** Verifique se a frase de bind está corretamente definida e corresponde entre a Backpack no seu transmissor e o receptor Sentinel.

- **Interferência:** O recurso de Telemetria da Backpack usa um link ponto a ponto baseado em WiFi para encaminhar telemetria. O tracker Sentinel (ou outro tipo de receptor Backpack) deve estar dentro de 10m do transmissor ELRS (idealmente 5m ou menos) para um bom sinal WiFi. Alguns transmissores ELRS têm antenas WiFi de Backpack melhores do que outros, então os seus resultados podem variar dependendo do seu hardware. Se você estiver experimentando quedas no link entre o ELRS e o tracker Sentinel (ou outro tipo de receptor Backpack), tente mover os dois mais perto, ou mova-se para uma área com menos ruído de WiFi.
