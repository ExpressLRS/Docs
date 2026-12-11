---
template: main.html
description: Arquivo de defines de firmware removidos ou substituídos com versões de remoção e substitutos.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note
    Esta página contém antigos user_defines.txt que foram removidos ou substituídos por novos defines.

Novos itens devem ser adicionados ao topo da lista, de modo que a última entrada aqui seja a mais antiga. A ordem de cada entrada deve ser `[code]definename[/code]` seguida pelo texto original da documentação, terminando com um parágrafo separado "**REMOVED** [version] [replacement or reason for removal]".

## Defines Obsoletos {#obsolete-defines}

```
USE_DIVERSITY
```
Habilita a diversidade de comutação de antena para RX que a suportam. Seguro deixar ativado para hardware que não tem diversidade, exceto para builds DIY que não popularam o switch RF.

{++**REMOVED** 3.0. A diversidade agora é uma opção de receptor, alterada via Lua para dispositivos que a suportam em hardware.++}

```
DYNPOWER_THRESH_UP=15
DYNPOWER_THRESH_DN=21
```
Altera os limiares de RSSI usados pelo algoritmo de Potência Dinâmica. Se a média móvel do RSSI estiver abaixo de `DYNPOWER_THRESH_UP` dBm do limite de sensibilidade, o algoritmo aumentará a saída de potência em um passo. Similarmente, se o RSSI estiver acima de `DYNPOWER_THRESH_DN` do limite de sensibilidade, a potência será diminuída em um passo.

{++**REMOVED** 3.0. O algoritmo de potência dinâmica usa SNR que é definido por taxa, então os limiares são mais complicados do que 2 defines.++}

```
NO_SYNC_ON_ARM
```
**no sync on arm** não transmite pacotes de sync enquanto armado. Isto é útil para corrida, pois há menos tempo & pacotes desperdiçados 🗑️ enviando pacotes de sync (um pacote a cada 5 segundos se conectado). **PORÉM** se você estiver fazendo long range sério ⛰️, mantenha isto desativado porque, no caso de um failsafe sustentado, o link não pode ser recuperado enquanto armado.

AUX1 é o canal que o ExpressLRS usa para detectar "ARMED", e este recurso presume que um **valor baixo da chave de armamento é desarmado, e um valor alto é armado**. O OpenTX pode inverter a sua chave se você preferir que ela seja mecanicamente invertida. É melhor não ativar no sync on arm quando você está configurando o ExpressLRS pela primeira vez, pois pode ser uma fonte de confusão.

{++**REMOVED** 3.0. Substituído pelo modo de telemetria "Race", que também desativa o envio de SYNC no arm.++}

```
FEATURE_OPENTX_SYNC
FEATURE_OPENTX_SYNC_AUTOTUNE
```

Estes recursos habilitam **menor latência** 🏃‍♂️ e **offset** do rádio OpenTX para o TX. O primeiro é menor latência, que deve ser mantido habilitado. O segundo é mais experimental e pode diminuir o offset do rádio ajustando-o para ficar o mais próximo possível de `0`, mas é experimental (mesmo na 1.0) e é melhor deixá-lo desativado.

Ambos requerem [OpenTX `2.3.12`](https://www.open-tx.org/) ou superior. Para instalá-lo, você vai ter que usar a aplicação OpenTX companion.

Usuários de rádio Deviation, como aqueles com o T8SG v2/v3, devem desativar este recurso.

Você também pode usar o [EdgeTX](https://github.com/EdgeTX/edgetx).

{++**REMOVED** Depois da 2.2.0. Os pacotes de sync eram sempre enviados independentemente se isto estava habilitado, mas o offset de sync estaria errado se não estivesse definido.++}

```
USE_ESP8266_BACKPACK
```
Isto habilita a comunicação com o **[ESP Backpack](../hardware/backpack/esp-backpack.md)** para atualizações over-the-air (`env:FrSky_TX_R9M_via_WiFi`) 🖥️ e debugging via WebSocket 🔍. Descomentado por padrão, não precisa ser alterado.

{++**REMOVED** Desenvolvimento 2.0. Substituído por USE_TX_BACKPACK.++}

```
#-DHYBRID_SWITCHES_8
```
Altera como os canais AUX são enviados pelo ar. A opção padrão é o Modo Normal com 8x switches de 2 posições de baixa latência. Habilitar `HYBRID_SWITCHES_8` altera isto para 1x 2-pos + 6x 7-pos + 1x 16-pos, com apenas o de 2 posições sendo de baixa latência. No Modo Normal, todos os switches são enviados com cada pacote; no Modo Híbrido, apenas AUX1 é enviado com cada pacote e os outros são rodados. Note: O modo de switch DEVE corresponder entre o RX e o TX. Uma explicação detalhada das diferenças entre as duas opções pode ser encontrada em [Switch Modes](switch-config.md), mas
  1. Se apenas switches de duas posições são necessários, e eles devem ser atualizados o mais rápido possível: Modo Normal
  2. Quase todos: Modo Híbrido (Coloque ARM em AUX1)

{++**REMOVED** Desenvolvimento 2.0, todos os modos de switch estão disponíveis via configuração Lua. HYBRID_SWITCHES_8 é sempre habilitado/disponível.++}

```
#-DENABLE_TELEMETRY
```
Habilita suporte avançado de telemetria. Esta opção deve ser habilitada tanto no **TX** quanto no **RX**. As seguintes mensagens de telemetria são suportadas:

* GPS
* BATTERY_SENSOR
* ATTITUDE
* DEVICE_INFO
* FLIGHT_MODE
* MSP_RESP

!!! note
    Aumente a taxa de telemetria com o script Lua do ExpressLRS. Aumente a taxa até que os avisos de sensor perdido desapareçam. É normal configurá-lo até 1:16 com taxa de atualização de 200 Hz.

!!! note
    Ele deve ser habilitado junto com **HYBRID_SWITCHES_8**.

{++**REMOVED** Desenvolvimento 2.0, ENABLE_TELEMETRY é sempre habilitado. A Telemetria Avançada só será enviada se mensagens de telemetria forem recebidas da FC.++}

```
-DUSE_500HZ
```
Isto habilita o modo de 500Hz para RXs e TXs de 2.4 GHz. O inconveniente é que você tem que abrir mão do modo de 25Hz para adicionar o modo de 500Hz. Requer [OpenTX 2.3.12 ou Mais Novo](https://www.open-tx.org/2021/06/14/opentx-2.3.12), [EdgeTX](https://github.com/EdgeTX/edgetx) ou um firmware de Rádio que tenha CRSFShot ou Mixer Sync.

{++**REMOVED** 1.0.0-RC9, esta opção agora está sempre habilitada e, por sua vez, 25Hz foi abandonado/removido.++}

```
-DUSE_UART2
```
Isto habilita a integração com o **[módulo pro-diversity FENIX rx5805](https://github.com/JyeSmith/FENIX-rx5808-pro-diversity)** de Jye

{++**REMOVED** Em algum lugar do ciclo 1.0.0-RC. Recurso removido.++}

```
-DFAST_SYNC
```
Uma opção que adiciona syncing inicial mais rápido, alterando por quanto tempo o receptor espera por uma conexão em cada modo enquanto não está conectado. Esta opção agora é o padrão, mas desativá-la pode ajudar a sincronizar em packet rates mais baixas (50Hz e abaixo).

{++**REMOVED** 1.0.0-RC2 sync inicial substituído por uma espera de período FHSS completo++}

````
#-DR9M_UNLOCK_HIGHER_POWER
````
{++**REMOVED** 1.0.0-RC1 substituído por `-DUNLOCK_HIGHER_POWER` genérico++}

```
#-DARM_CHANNEL=AUX1
```
Se você estiver usando um canal diferente do padrão você **precisa** editar 🔥 (ou você pode não conseguir ganhar sync com segurança - o padrão está listado em `#DARM_CHANNEL` como AUX1 que é o Canal 5).

NB Este recurso presume que um valor baixo da chave de armamento é desarmado, e um valor alto é armado. Se você tiver a chave de armamento invertida, não vai funcionar corretamente e o link não será estabelecido. Por esta razão, pode ser melhor não ativar no sync on arm quando você está configurando o ExpressLRS pela primeira vez, pois pode ser uma fonte de confusão.

{++**REMOVED** 1.0.0-RC1 AUX1 agora é **sempre** a chave de armamento, não mais configurável++}

```
#-DLOCK_ON_50HZ
```
`LOCK_ON_50HZ` trava o RX no modo `50Hz` desde a inicialização. (Só recomendado para long range, e parcialmente redundante com o recurso anterior.) Mesclado no [Pull 143](https://github.com/ExpressLRS/ExpressLRS/pull/143)

{++**REMOVED** 1.0.0-RC1 não sei por que isto foi removido++}

```
-DAUTO_WIFI_ON_BOOT
```
{++**REMOVED** 1.0.0-RC1 substituído por `-DAUTO_WIFI_ON_INTERVAL=X`++}
