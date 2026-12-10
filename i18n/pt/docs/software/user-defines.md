---
template: main.html
description: User Defines são flags de firmware semelhantes às Firmware Options. Você pode usar estes defines com o Modo Manual no ExpressLRS Configurator.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

Com mais recursos sendo adicionados consistentemente, o [`./src/user_defines.txt`](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/user_defines.txt) ficou complicado 🤷‍♂️. Então nós o vamos decompor! 🔨

!!! info

    Esta é a lista completa dos User Defines atualmente suportados e ajudará você caso você pretenda compilar o firmware usando a [Toolchain](toolchain-install.md) ou o modo manual no ExpressLRS Configurator.

## Defines 101 {#defines-101}

- Se estes forem usados no Configurator Manual Mode ou user_defines.txt, o valor deve começar com `-D`. Exemplo: `NO_SYNC_ON_ARM` seria `-DNO_SYNC_ON_ARM`.
- Uma definição de usuário que começa com `#` está "comentada", ou seja, não está ativa.

## Frase de Bind {#binding-phrase}

```
MY_BINDING_PHRASE="default ExpressLRS binding phrase"
```
!!! Important
    Este passo é simples mas **importante**. Tanto o TX quanto o RX PRECISAM ter a mesma frase de bind ou o **ExpressLRS NÃO VAI FUNCIONAR**. Qualquer pessoa usando a mesma frase de bind que você poderá controlar o seu modelo, então seja único. Defina algo memorável, e limite a frases alfanuméricas conformando-se ao alfabeto latino<sup>*</sup>.

Receptores flasheados com builds de firmware que não têm frases de bind habilitadas suportarão e requerirão o método de binding tradicional. 📜 Para hardware ESP/ESP32, este valor também pode ser alterado através da WebUI.

Este recurso pode, mas não deve, ser usado como um recurso de model match (para travar um transmissor específico único a um receptor específico único). Para esse uso, a [opção Model Match](model-config-match.md#model-match).

<small><sup>*</sup> Esta frase é hasheada com md5 e é incorporada ao binário que você vai flashear.</small>

## Domínio Regulatório {#regulatory-domain}

```
Regulatory_Domain_AU_915
Regulatory_Domain_EU_868
Regulatory_Domain_AU_433
Regulatory_Domain_EU_433
Regulatory_Domain_FCC_915
Regulatory_Domain_ISM_2400
```
Este é relativamente simples - habilite qualquer domínio regulatório em que você esteja. `EU 868` 🇪🇺 é conforme à frequência mas **não** é conforme LBT 👂. Todas as outras bandas são quase conformes 👿 mas podem não ser totalmente conformes para o seu domínio regulatório.

```
TLM_REPORT_INTERVAL_MS=240LU
```
O Módulo TX envia a telemetria LinkStats ao OpenTX frequentemente para deixar o handset saber que a conexão ainda está ativa e reduzir avisos de "Telemetry Lost". Reduzir este valor pode reduzir avisos causados por erros do handset em taxas de baud mais altas. Isto só afeta a conexão do Módulo TX ao handset e não faz nada com a conexão de telemetria do receptor. O valor padrão é **240LU**. Ao alterar este valor, sufixe o seu valor de millissegundos com **LU**. Por exemplo, para especificar uma taxa de atualização de LinkStats de 100ms, você tem que digitá-lo assim: **100LU**.

## Limite de Potência de Saída {#output-power-limit}

````
UNLOCK_HIGHER_POWER
````
Por padrão, a potência máxima do hardware é limitada ao que ele pode funcionar com segurança sem refrigeração extra. Alguns hardwares suportam aumentar a potência habilitando a opção a seguir. Verifique a página de [hardware suportado](../hardware/hardware-selection.md) para ver se isto está disponível e quais modificações de refrigeração podem ser feitas. Ao habilitar isto, você está arriscando dano permanente ao seu hardware, às vezes mesmo quando você adiciona refrigeração extra. Por exemplo, módulos R9M vão queimar sem refrigeração.

## Opções de Desempenho {#performance-options}

```
LOCK_ON_FIRST_CONNECTION
```
Travamento de Modo RF - Quando o RX está aguardando uma conexão, ele percorre todas as taxas disponíveis aguardando uma conexão em cada uma. Por padrão, o ExpressLRS voltará a este modo após uma desconexão (failsafe). Se `LOCK_ON_FIRST_CONNECTION` for usado, o ELRS não vai percorrer após uma desconexão, mas em vez disso, vai simplesmente ficar na whatever rate que a última conexão estava. Isto torna o restabelecimento da conexão rápido, porque o RX está sempre escutando na taxa correta. Isto é geralmente o que todos querem, mas há utilidade em poder alternar o TX para a taxa mais baixa para obter mais alcance para restabelecer um link com um modelo caído, o que não pode acontecer se o RX estiver travado na taxa anterior.

Ao percorrer as taxas, o RX começa com a packet rate mais rápida e trabalha para baixo até a mais lenta, e depois repete. Ele espera `PACKET_INTERVAL * PACKS_PER_HOP * HOP_COUNT * 1.1` em cada taxa. Exemplo: 4ms * 4 * 80 * 1.1 = 1.408s para 250Hz. A duração é estendida 10x se um pacote válido for recebido durante esse tempo. Mesmo com `LOCK_ON_FIRST_CONNECTION`, a taxa pode ser alterada mudando a taxa do TX usando o ELRS.lua enquanto conectado, ou fazendo um power cycle no RX.

```
FAN_MIN_RUNTIME=30
```
Para dispositivos TX com ventoinhas, FAN_MIN_RUNTIME mantém a ventoinha rodando mesmo depois que o nível de potência caiu abaixo do Fan Threshold configurado. Isto impede que a ventoinha ligue e desligue a cada poucos segundos se o nível de potência estiver constantemente mudando. O padrão é 30 segundos se não for definido; o valor pode ser 0-254. Há sempre um curto atraso antes que a ventoinha seja ativada, que não pode ser desabilitado.

## Opções de Compatibilidade {#compatibility-options}

```
UART_INVERTED
```
Isto **só funciona** com TXes baseados em `ESP32` (não vai funcionar com módulos sem inversão/não-inversão embutida), mas habilita compatibilidade com rádios que outputam CRSF invertido, como o FrSky QX7, TBS Tango 2, RadioMaster TX16S. Você quer manter isto habilitado na maioria dos casos. Se o seu rádio for um T8SG V2 ou você usar o firmware Deviation, desligue esta configuração.

```
RCVR_INVERT_TX
```
Isto **só funciona** com RXes baseados em `ESP8266/ESP8285`. Inverte o pino TX no código do receptor para permitir que um pino RX invertido na controladora de voo seja usado (geralmente rotulado como entrada SBUS ou RXI). Output CRSF invertido. O pino RX (telemetria) não é afetado. A atualização via_BetaflightPassthrough não vai funcionar, apenas via_Wifi. Note que apenas porque esta descrição inclui a palavra SBUS, não significa que o RX vai outputar SBUS. Ainda é um protocolo CRSF, apenas invertido, então o CRSF ainda deve ser o protocolo de receptor selecionado no software da controladora de voo.

```
RCVR_UART_BAUD=420000
```
Use uma taxa de baud personalizada no receptor em vez dos 420000 baud padrão. Isto é útil para uma FC KISS v1 (que roda a 400000) ou qualquer outra taxa baud esquisita, como 115200 para interfacear com um Arduino.

```
USE_R9MM_R9MINI_SBUS
```
**Isto não liga o protocolo SBUS**; ele simplesmente muda o pino usado para comunicação daqueles dois pinos laterais (A9 e A10) para usar o pino rotulado "SBUS" no RX, que é invertido. Isto é útil para `FCs F4` que só têm uma UART RX de entrada de receptor invertida. 🔼. Isto é só de uma via, então você perde o downlink de telemetria para o seu rádio, bem como o flashing passthrough. Habilitar isto liga o output do protocolo CRSF no pino `S.BUS` 🚌 do seu `R9MM/R9Mini`. `set serialrx_inverted = ON` também pode ser necessário dentro do Betaflight 🐝 para compatibilidade

## Opções de Rede {#network-options}

```
AUTO_WIFI_ON_INTERVAL=30
```
⚠️ Deve ser definido se você planeja atualizar o seu RX via WiFi sem usar um botão no RX ⚠️ Isto vai automaticamente ligar o WiFi 📶 para **qualquer módulo** que tenha um `ESP8285` nele se nenhuma conexão TX for estabelecida após N segundos da inicialização (o 30 é o tempo). Isto habilita enviar atualizações de firmware para o RX conectando-se à sua rede WiFi e visitando `http://10.0.0.1`.

```
HOME_WIFI_SSID
HOME_WIFI_PASSWORD
```

Estas opções definem o Acesso à Rede Doméstica para o seu hardware com WiFi. Com estas definidas, os dispositivos vão tentar conectar à sua Rede WiFi existente quando você clicar em "(WiFi) Update" no script Lua do ExpressLRS (para alguns Módulos TX) ou automaticamente após o seu tempo de intervalo definido. Depois que os dispositivos conectam ao seu WiFi doméstico, a página de Update pode ser acessada em qualquer lugar, de qualquer dispositivo na mesma rede. A página de atualização WiFi do Módulo TX pode ser alcançada usando o endereço http://elrs_tx.local, enquanto a página de atualização dos receptores pode ser alcançada via http://elrs_rx.local.

O modo WiFi vai primeiro tentar conectar à rede especificada antes de recorrer e criar uma nova rede WiFi. A Rede Doméstica também pode ser modificada a partir do site.

## Outras Opções {#other-options}

```
JUST_BEEP_ONCE
MY_STARTUP_MELODY="<music string>|<bpm>|<semitone offset>" -or-
MY_STARTUP_MELODY="<rtttl string>"
```
Para TXes como o R9M, isto define se o TX apita somente uma vez **versus** tocar uma música de inicialização. Atualmente, está definido para tocar a música de inicialização 🎼, mas se você não preferir isso, descomente isto para desligá-la. ✖️

Para todas as suas necessidades de customização, use `DMY_STARTUP_MELODY` para definir a sua própria melodia de inicialização usando a sintaxe BLHeli32 ou RTTTL. Para BLHeli32, os parâmetros `music string` e `bpm` são requeridos, enquanto `semitone offset` é opcional para transpor a melodia inteira para cima ou para baixo pela quantidade definida de semitons.

Por exemplo, melodias BLHeli32 estão disponíveis no [canal do youtube do Rox Wolf](https://www.youtube.com/playlist?list=PL_O0XT_1mZinetucKyuBUvkju8P7DEg-v), embora alguma experimentação possa ser necessária. :musical_note: Para escrever a sua própria melodia, **[isto (Sheet Music 101)](https://github.com/nseidle/AxelF_DoorBell/wiki/How-to-convert-sheet-music-into-an-Arduino-Sketch)** e **[isto (BLHeli Piano)](https://dra6n.github.io/blhelikeyboard.github.io/)** são recursos úteis.

O processo de build também suporta strings de ringtone formatadas RTTTL. Melodias RTTTL são delimitadas por dois-pontos `:` e começam com uma descrição, versus o estilo BLHeli com pipes `|`. ex.: `Mario:d=4,o=5,b=100:32p,16e6,16e6,16p,16e6,16p,16c6,16e6,16p,16g6,8p,16p,16g`

```
DISABLE_STARTUP_BEEP
```
Desabilita a sequência de bip na inicialização do TX, mas o TX ainda vai bipar quando a conexão CRSF é adquirida

```
DISABLE_ALL_BEEPS
```
Desabilita todos os bips do buzzer do TX em qualquer estado

```
USE_TX_BACKPACK
```
Habilita o código para falar com uma [backpack ESP8266](https://github.com/ExpressLRS/Backpack) conectada no Módulo TX, e parâmetros Lua associados. O target do dispositivo deve habilitar isto automaticamente para dispositivos que vêm com isto embutido, mas pode ser adicionado a qualquer dispositivo. A backpack TX permite integração sem fio com módulos VRX e espelhamento de telemetria planejado via WiFi.

## Opções de Debug {#debug-options}

```
DEBUG_LOG
```
Ligue mensagens de debug, enviadas à UART da TX Backpack se disponível ou senão direto pela UART CRSF principal (como no receptor).

```
DEBUG_LOG_VERBOSE
```
Use para ver logging de debug detalhado (coisas spammy)

```
DEBUG_RX_SCOREBOARD
```
Imprima uma letra para cada pacote recebido ou perdido (debugging de receptor)

```
DEBUG_CRSF_NO_OUTPUT
```
Não envie mensagens CRSF pela UART CRSF (somente receptor). Usado para ver apenas logging e não logging misturado com CRSF.

```
DEBUG_RCVR_LINKSTATS
```
Imprime uma linha de log para cada pacote de canal recebido no RX `ID,Antenna,RSSI,LQ,SNR,PWR,FHSS,TimingOffset`. O ID é gerado no lado TX e sobrescreve CH1-CH4 e incrementa uma vez para cada pacote de canal. Escreve diretamente no Serial, e não requer DEBUG_LOG. Flashe ambos TX & RX com isto habilitado para usá-lo se o ID for necessário.

```
DEBUG_FREQ_CORRECTION
```
Habilita o reporte de FreqCorrection de RF nas LinkStatistics de SNR do receptor; também diminui a packet rate no Team2.4 pelo tempo adicional necessário para incluir o cabeçalho do pacote / habilitar FreqCorrection. O valor atual de FreqCorrection será reportado em RSNR no LinkStats escalado de -127 a +127, onde 127 é o desvio máximo permitido. 200kHz para Team2.4, 100kHz para Team900. A potência dinâmica deve estar OFF, ou senão ele vai ajustar com base na FreqCorrection reportada no SNR. **Tanto o TX quanto o RX devem ter esta definição habilitada, caso contrário eles não farão bind.**

## user_defines Obsoletos {#obsolete-user_defines}

Veja [user_defines Obsoletos](obsolete-defines.md)
