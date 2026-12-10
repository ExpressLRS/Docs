---
template: main.html
description: Receba dados de canal de fontes externas.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Visão Geral {#overview}

A TX backpack do ExpressLRS tem a habilidade de receber dados de canal de fontes/backpacks externas, ex.: a backpack HDZero VRX.
Estes dados de canal podem ser enviados de volta ao EdgeTX como entradas de treinador, que então podem ser misturados em canais de saída ou podem ser configurados
para sobrescrever canais diretamente antes de serem enviados a um receptor.

## Requisitos {#requirements}

- ExpressLRS V4 (mínimo)
- TX Backpack 1.5.2 ou posterior
- EdgeTX 2.11 ou posterior

## Configuração do Handset {#handset-setup}

No script Lua do ExpressLRS, vá até a entrada de menu "> Backpack"

![Entrada de menu da Backpack](../assets/screenshots/backpack-menu.png)

Garanta que a Backpack está ligada

![Backpack habilitada](../assets/screenshots/backpack-on.png)


Role para baixo até "HT Enable" e defina isto como "On"

![HT Enable](../assets/screenshots/ht-enable.png)

### Output Direto de Canal {#direct-channel-output}

Como mencionado acima, o ExpressLRS pode sobrescrever canais diretamente sendo enviados ao receptor.
Para conseguir isto, defina o "HT Start Channel" para um valor de "Aux1" a "Aux10".

![HT Start Aux6](../assets/screenshots/ht-aux6.png)

Como exemplo, se você escolher AUX6, então as sobrescritas de canal serão os canais 10 em diante, dependendo
do número de canais enviados via backpack. Os óculos HDZero outputam 3 canais para um rastreador de cabeça Pan/Tilt/Roll
então se "Aux6" for selecionado para o "HT Start Channel", os canais 10, 11 e 12 serão sobrescritos quando
enviados ao receptor.

!!! note "NOTA"
    É importante lembrar que você também deve selecionar uma packet rate e um modo de switch que realmente enviem todos os
    canais que você precisa ao receptor. ex.: se você está selecionando "Aux6", então você vai precisar estar usando os modos de canal de 12ch ou 16/2
    ou 12ch.

### Entrada de Treinador do EdgeTX {#edgetx-trainer-input}

Para passar a informação de canal da backpack de volta ao EdgeTX como dados de porta de treinador, defina o "HT Start Channel" para
"EdgeTX" como na screenshot abaixo.

![HT Start EdgeTX](../assets/screenshots/ht-edgetx.png)

Para tornar os dados de canal de treinador disponíveis ao EdgeTX para uso em mixes, vá até "Model Setup" e selecione "Trainer" e defina
o Mode como "Master/CRSF".

![Trainer](../assets/screenshots/trainer.png)
![Master CRSF](../assets/screenshots/master-crsf.png)

Depois que isto for feito, você pode ir até a aba Mixes e definir a fonte como uma entrada de treinador como TR1, TR2 etc.

![Mixes](../assets/screenshots/mixes.png)

Com tudo isto configurado, o canal 1 vindo através da backpack deve ser mapeado para o canal 10 no receptor.

!!! note "NOTA"
    Novamente, é importante lembrar que você também deve selecionar uma packet rate e um modo de switch que realmente enviem
    todos os canais que você precisa ao receptor. ex.: se você está mapeando TR1 para o canal, TR2 para o canal 11 etc., então você
    vai precisar estar usando os modos de canal de 12ch ou 16/2.

## Uso de Exemplo {#example-usage}

### Rastreamento de cabeça dos Óculos HDZero {#hdzero-goggle-head-tracking}

Isto se aplica aos Óculos HDZero, HDZero Goggle 2 e HDZero BoxPro+ (não o BoxPro, pois ele não tem a backpack)

- Certifique-se de que a backpack dos óculos está atualizada com a versão mais recente do firmware da backpack HDZero VRX
  ![Backpack Ligada](../assets/screenshots/hdzero-backpack-version.png)
- No sistema de menu dos óculos, vá até a seção "ELRS" e garanta que a Backpack está "On"
  ![Mixes](../assets/screenshots/hdzero-backpack-on.png)
- No menu "Head Tracker", garanta que "Tracking" está definido como "On"
  ![Mixes](../assets/screenshots/hdzero-headtracker-on.png)

Isto deve ser tudo o que é necessário para obter o rastreamento de cabeça com os óculos HDZero.

### Pedal de Boost {#boost-pedal}

Um pedal sem fio fácil de construir que pode enviar um único canal alto/baixo através da backpack ExpressLRS.
Isto é usado para os recursos de corrida RPM BOOST da Street League e Underground Drone League, ou um gatilho de armas
Combat do Velocidrone.

Para mais detalhes, veja o PR da backpack https://github.com/ExpressLRS/Backpack/pull/201.
