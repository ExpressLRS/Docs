---
template: main.html
description: Saiba o que seus valores de LQ e RSSI dBm significam. Previna um failsafe sabendo quando voltar!
---

![Banner de info](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

RSSI se tornou um termo em parte genérico para quão bom é um sinal, e cada fabricante pode ter sua própria escala, com a maioria concordando que "100" é o melhor, menos que isso é ruim, e esperando ter RXLOSS em ???. Esta é uma explicação das métricas de sinal fornecidas pelo ExpressLRS e como entender seus valores.

## Dois Tipos de Saúde de Sinal {#two-types-of-signal-health}

Há dois tipos principais de informação de sinal disponíveis do ExpressLRS: RSSI e LQI

* RSSI - Received Signal Strength Indicator, este valor indica quão **alto** 🎺 a recepção está. O RSSI deve estar acima do nível de sensibilidade para ser compreendido. As unidades são dBm e começam em 0 e descem à medida que o volume fica mais baixo (limite rígido de -130dBm).
* LQI - Link Quality Indicator, este valor indica quanta da conversa está sendo compreendida e em última análise tudo o que importa. As unidades são porcentagem, com 100% sendo cada pacote sendo recebido, e 0% significa que nenhum pacote está sendo recebido.

Considere que você está tendo uma conversa em um quarto silencioso. Seu interlocutor fala alto o suficiente para você ouvir, então o RSSI da voz dele está acima da sensibilidade dos seus ouvidos. Você vai compreender a conversa porque está ouvindo cada palavra. Isto é um LQI de 100%-- você está recebendo 100% das palavras. Agora imagine que alguém sopra uma buzina de ar bem no meio de uma frase. O RSSI ainda está no mesmo nível, você ainda ouve o que conseguiu distinguir no mesmo volume, você perdeu uma palavra então o LQI está mais baixo. Quanto mais perto o volume da conversa estiver do nível de ruído de fundo no quarto, maior a chance de você perder uma palavra devido a ela se misturar com o ruído de fundo e baixar o seu LQI. Lembre-se, o LQI é tudo o que importa. Seu parceiro pode gritar o quanto quiser mas se você pode ouvir cada palavra de qualquer forma, o volume não importa, você sempre ouviu cada palavra.

## De Qual Eu Cuido? {#which-do-i-care-about}

Ambos na verdade. O LQI é o mais importante porque você não pode voar se não estiver recebendo pacotes. O RSSI é importante porque ele lhe diz quão perto você está do receptor de rádio não conseguir receber pacotes de todo. Eu diria que se você tem apenas um, escolha o LQI, porque isto lhe diz qual porcentagem de pacotes está passando e você pode tomar a decisão se não for suficiente. O que você não consegue dizer somente do LQI é quando aquele número vai cair de um penhasco, e isto pode acontecer *extremamente* rápido porque você atinge o limite de sensibilidade do RSSI.

## Limite de Sensibilidade do RSSI {#rssi-sensitivity-limit}

Este é o valor de RSSI teórico mais baixo que pode ser distinguido pelo receptor de rádio. Ele é exibido ao lado da packet rate no script ELRS.lua, já que diferentes packet rates e bandas de frequência têm diferentes limites de sensibilidade. Taxas mais baixas são mais sensíveis, -123dBm para 25Hz 915MHz até -105dBm para 500Hz 2400MHz. Isto lhe dá o limite que você sabe que não pode voar abaixo.

Um valor de aviso sensato é 5-10dBm mais alto que o limite de sensibilidade mostrado nos [Índices de Modo de RF](#rf-mode-indexes-rfmd) (ex.: 250Hz=-108dBm, então -103dBm a -98dBm para o alarme).

## Canal RSSI {#rssi-channel}

RSSI e LQI já estão incluídos no protocolo usado para se comunicar com a controladora de voo, então o "Canal RSSI" na aba Receiver deve ser definido como Desabilitado. RSSI_ADC / "Analog RSSI input" na aba Configuration também deve ser desabilitado.

## Campos de OSD de RSSI Disponíveis {#available-rssi-osd-fields}

* **RSSI dBm** - Esta é a verdadeira valor de RSSI de que falamos aqui, e está disponível no Betaflight após 4.1 (?) e iNav após 2.6 (?)
* **Link Quality** - Isto é o LQI discutido aqui, e tem os mesmos requisitos de versão. Betaflight e iNav (opção LQ TYPE2) também adicionam o Modo de RF a isto, ex.: `7:100` significa modo 7 = 250Hz e LQI de 100%.
* **RSSI Value** - Ou às vezes apenas **RSSI**. Esta é a antiga unidade indefinida de valor de Força de Sinal da qual todos estão acostumados sem ideia de qual valor é bom ou qual valor é ruim demais. Qual valor você realmente verá aqui varia, mesmo no ExpressLRS, e é coberto na seção [campo de OSD RSSI Value](#rssi-value-osd-field). Não é recomendado usar este campo a menos que você tenha que (ex.: DJI).

## Campo de OSD RSSI Value {#rssi-value-osd-field}

O que aparece no campo RSSI Value é baseado no que está selecionado como o Canal RSSI já que o ExpressLRS também envia LQI e RSSI como canais (AUX11/ch15 e AUX12/ch16 respectivamente). É melhor usar os campos de OSD de dBm ou LQ em vez deste se você puder. Usuários de DJI são forçados a usar este devido a ele ser o único campo suportado pelo OSD deles. Mudanças no Canal RSSI no Betaflight requerem uma reinicialização para ter efeito.

* Desabilitado é definido como o campo "RSSI Channel" no Betaflight - Exibe o RSSI dBm escalado como uma porcentagem de -130dBm a 0dBm. Não recomendado já que qual porcentagem de 130 é o Limite de Sensibilidade para a sua taxa selecionada? Matemática!
* AUX11/ch15 é definido como o "Canal RSSI" - Simplesmente LQI embora o valor possa estar ligeiramente errado devido a arredondamento.
* AUX12/ch16 é definido como o "Canal RSSI" - Exibe o RSSI dBm escalado como uma porcentagem do Limite de Sensibilidade atual a -50dBm e é um indicador decente de quanta alcance resta antes do penhasco do LQI (0 aqui = Limite de Sensibilidade).

No iNav, o RSSI Value no OSD é chamado de RSSI (Signal Strength), e vai sempre exibir 0. Para mostrar um LQI (filtrado pelo iNav) naquele campo, defina o rssi_source para protocol usando o CLI com `set rssi_source = PROTOCOL`.

## Índices de Modo de RF (RFMD) {#rf-mode-indexes-rfmd}
Os OSDs reportam a packet rate usando um índice em vez da taxa real, seja como `RATE:LQ%` ou com a taxa no dígito das centenas como `799` onde 7 é a RATE e 99 é o LQ%. Os handsets exibem a taxa usando o item de telemetria RFMD.

![OSD RFMD](../assets/images/OSD_RFMD.png)

=== "ExpressLRS 4.x"
    | RFMD | Band | Lua | Packet Rate | Sensitivity <br/>Limit |
    |--|--|--|--|--|
    | 0 | 900 | 25Hz | 25Hz LoRa | -123dBm |
    | 1 | 900 | 50Hz | 50Hz LoRa | -120dBm |
    | 2 | 900 | 100Hz | 100Hz LoRa | -117dBm |
    | 3 | 900 | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa | -112dBm |
    | 5 | 900 | 200Hz | 200Hz LoRa | -112dBm |
    | 6 | 900 | 200Hz Full | 200Hz 8ch/12ch/16ch LoRa | -111dBm |
    | 7 | 900 | 250Hz | 250Hz LoRa | -111dBm |
    | 10 | 900 | D50 | 50Hz DVDA LoRa  | -112dBm |
    | 11 | 900 | K1000 Full | 1000Hz 8ch/12ch/16ch FSK | -101dBm |
    | 21 | 2.4 | 50Hz | 50Hz LoRa | -115dBm |
    | 23 | 2.4 | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa | -112dBm |
    | 24 | 2.4 | 150Hz | 150Hz LoRa | -112dBm |
    | 27 | 2.4 | 250Hz | 250Hz LoRa | -108dBm |
    | 28 | 2.4 | 333Hz Full | 333Hz 8ch/12ch/16ch LoRa | -105dBm |
    | 29 | 2.4 | 500Hz | 500Hz LoRa | -105dBm |
    | 30 | 2.4 | D250 | 250Hz DVDA FLRC | -104dBm |
    | 31 | 2.4 | D500 | 500Hz DVDA FLRC | -104dBm |
    | 32 | 2.4 | F500 | 500Hz FLRC | -104dBm |
    | 33 | 2.4 | F1000 | 1000Hz FLRC | -104dBm |
    | 34 | 2.4 | DK250 | 250Hz DVDA FSK | -103dBm |
    | 35 | 2.4 | DK500 | 500Hz DVDA FSK | -103dBm |
    | 36 | 2.4 | K1000 | 1000Hz FSK | -103dBm |
    | 100 | X-Band | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa Dual Band | -112dBm |
    | 101 | X-Band | 150Hz | 150Hz LoRa Dual Band | -112dBm |

=== "ExpressLRS 3.x"
    | RFMD | Lua | Packet Rate | Sensitivity <br/>Limit | TX Duration <br/>(us) | TX Interval <br/>(us) |
    |:---:|:---:|:---:|---:|---:|---:|
    | 19 | K1000 Full | 1000Hz | -101dBm | 658 | 1000 |
    | 16 | DK500 | 500Hz | -101dBm | 690 | 1000 |
    | 14 | D50 | 50Hz | -112dBm | 4640.0 | 5000 |
    | 13 | F1000 | 1000Hz | -104dBm | 388.8 | 1000 |
    | 12 | F500 | 500Hz | -104dBm | 388.8 | 2000 |
    | 11 | D500 | 500Hz | -104dBm | 388.8 | 1000 |
    | 10 | D250 | 250Hz | -104dBm | 388.8 | 1000 |
    | 9 | 500Hz | 500Hz | -105dBm | 1507.4 | 2000 |
    | 8 | 333Hz Full | 333Hz | -105dBm | 2374.4 | 3003 |
    | 7 | 250Hz | 250Hz | -108dBm | 3330.0 | 4000 |
    | 6 | 200Hz | 200Hz | -112dBm | 4640.0 | 5000 |
    | 5 | 150Hz | 150Hz | -112dBm | 5891.9 | 6666 |
    | 4 | 100Hz Full | 100Hz | -112dBm | 6690.0 (900) /<br />7605.9 (2.4) | 10000 |
    | 3 | 100Hz | 100Hz | -117dBm | 9280.0 | 10000 |
    | 2 | 50Hz | 50Hz | -120dBm (900) /<br /> -115dBm (2.4) | 19580 (900) /<br /> 10798 (2.4) | 20000 |
    | 1 | 25Hz | 25Hz | -123dBm | 30980 | 40000 |

## E Quanto ao SNR? {#what-about-snr}
SNR significa Signal to Noise ratio e compara o RSSI dBm com o nível de ruído de fundo de RF e está em unidades dB (não dBm), mais alto é melhor. Note que ele compara o nível de ruído de fundo e não o Limite de Sensibilidade. O valor reportado muda bastante de pacote para pacote e quais valores são bons dependem de qual packet rate está sendo usada. O chip de RF só pode aproximar o nível de ruído e só registra um valor tão alto acima do piso de ruído levando este valor a ser cortado. Adicione a isto, a modulação LoRa na verdade pode receber dados abaixo do piso de ruído até certo grau.

* Todos os modos FLRC (F1000, F500, D500, D250) sempre reportam 0 para SNR.
* O TBS Crossfire _eu acredito_ reporta `SNR * 4`-- os valores deles podem ser muito mais altos.

O ExpressLRS usa um SNR médio para controlar a potência dinâmica, com os seguintes valores baixo/alto. O SNR mais baixo possível em que um pacote ainda pode ser recebido é 5-10dB mais baixo que o limite "Raise Power".

### Team2.4 {#team24}
| Packet Rate | SNR "Raise Power" (ruim) | SNR "Lower Power" (bom) |
|--|--|--|
| 500Hz | 5.0dB | 9.5dB |
| 333Hz Full | 5.0dB | 9.5dB |
| 250Hz | 3.0dB | 8.5dB |
| 150Hz | 0.0dB | 8.5dB |
| 100Hz Full | 0.0dB | 8.5dB |
| 50Hz | -1.0dB | 6.5dB |

### Team900 {#team900}
| Packet Rate | SNR "Raise Power" (ruim) | SNR "Lower Power" (bom) |
|--|--|--|
| 200Hz | 1.0dB | 3.0dB |
| 100Hz Full | 1.0dB | 3.0dB |
| 100Hz | 1.0dB | 2.5dB |
| 50Hz | 1.0dB | 1.5dB |
| D50 | 1.0dB | 3.0dB |
| 25Hz | -3.0dB | 0.5dB |

## Quão Longe Eu Posso Ir em X mW? {#how-far-can-i-go-on-x-mw}

Muito longe? Esta pergunta é geralmente usada no lugar da pergunta real "Eu vou obter um bom sinal onde eu voo?" que é impossível de responder.

O ExpressLRS 2.4GHz pode ir mais de 40km a 250Hz 100mW em antenas omnidirecionais com LQI excelente, ou ele pode ir 400m com um LQI menos estelar. De longe o maior fator em determinar o alcance máximo é a linha de visão direta. Bloquear a linha de visão reduz o RSSI dBm. Algumas árvores ou um prédio não vão impedir você de voar devido à excelente sensibilidade do ExpressLRS mesmo quando a linha de visão não está disponível, mas o alcance é reduzido um pouco para cada objeto físico entre você e o receptor. Pilotar a partir de uma posição elevada pode eliminar alguns obstáculos do solo e fornecer um impulso mensurável no alcance.

O segundo maior fator é a interferência. A interferência é o atropelamento dos nossos pacotes por fontes externas, como WiFi em 2.4GHz ou outras transmissões ISM em 868/915MHz, e é vista como uma queda no LQI muito antes do limite de sensibilidade. Aumentar o output de potência do TX geralmente não é a solução que você esperaria, onde cada duplicação no output de potência pode somente adicionar 10% ao alcance utilizável devido à interferência.

## #Team868/#Team915 ou #Team2.4 {#team868team915-or-team24}

Infelizmente, há um equívoco sobre o alcance de 2.4GHz graças a outros protocolos de rádio no mercado. O ExpressLRS usa LoRa, que teve alguns resultados incríveis em 2.4GHz. Novamente, 40km em 100mW 250Hz em 2.4GHz. A vantagem do 2.4GHz é que as antenas são 2.5x menores que as antenas de 915MHz, e há mais espectro para o ExpressLRS pular por nele, abrindo o ar para mais pilotos de uma vez. 868/915MHz tem penetração aumentada de fato e é o rei supremo do voo de long range, mas a diferença de penetração pode não ser tão grande quanto você pensa. A alta sensibilidade dos receptores ExpressLRS permite que eles voem em lugares que você não sonharia em voar com receptores 2.4GHz baseados em FSK como FrSky ACCST/ACCESS, FlySky AFHDS2A, Spektrum DMX, ou Redpine.

## Ruído de RF {#rf-noise}

Nós todos já ouvimos as histórias de pilotos de corrida ligando o seu módulo completo TBS crossfire a 2W e fazendo as pessoas fazerem failsafe durante uma corrida. Isto acontece porque a banda de 868/915MHz tem largura de banda limitada. A solução para isto é usar um modo de baixa potência durante corridas, para que você não mande ninguém para fora do céu. 2.4GHz não tem este problema. A Flite Test tem um recorde mundial de ter [179 aviões RC](https://www.guinnessworldrecords.com/world-records/most-rc-model-aircraft-airborne-simultaneously#:~:text=The%20most%20RC%20model%20aircraft,USA%2C%20on%2016%20July%202016) no céu usando 2.4 GHz.

O LoRa de 2.4GHz também pode lidar muito bem com ruído de WiFi. [Estudos](https://link.springer.com/article/10.1007/s11235-020-00658-w) foram conduzidos com a coexistência das bandas de WiFi e LoRa.

868/915 não precisa se preocupar com sinal de WiFi mas ele precisa se preocupar com torres de celular e outro ruído de RF. Você está lutando contra termostatos, sistemas de incêndio, sistemas de alarme de roubo e qualquer outro dispositivo rodando naquela banda.
