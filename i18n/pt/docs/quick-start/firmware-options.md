---
template: main.html
description: Configure seus dispositivos ExpressLRS como julgar adequado! Personalize seus Receptores e Módulos Transmissores conforme suas necessidades com as Opções de Firmware.
---

![Banner de configuração](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

Esta página visa explicar apenas as opções principais no ExpressLRS Configurator que você pode precisar para sua configuração inicial. Para uma descrição completa de **todas** as opções disponíveis, veja a [página de User Defines](../software/user-defines.md).

Algumas dessas opções estão presentes tanto nos Targets de TX quanto de RX. É importante que essas opções correspondam tanto no módulo TX quanto no receptor para que eles façam bind. `team2400` e `team900` também compartilham algumas opções, e algumas opções são exclusivas dessa faixa de frequência. Abaixo estão as opções comuns disponíveis nos TXes `team2400` e `team900`, respectivamente.

<figure markdown>
![Opções TX 2400](../assets/images/ConfigurationOptions2400tx.png)
</figure>

<figure markdown>
![Opções TX 900](../assets/images/ConfigurationOptions900tx.png)
</figure>

## Domínios Regulatórios {#regulatory-domains}
```
Regulatory_Domain_AU_915
Regulatory_Domain_EU_868
Regulatory_Domain_IN_866
Regulatory_Domain_FCC_915

Regulatory_Domain_ISM_2400
Regulatory_Domain_EU_CE_2400
```
Esta é relativamente simples — ative o domínio regulatório em que você está para selecionar a faixa de frequência a ser usada.

Os domínios regulatórios da EU agora são compatíveis com LBT!

## Binding Phrase {#binding-phrase}

Digitar uma binding phrase permite pular o passo de binding com seus receptores — você quer isso definido. Qualquer transmissor usando a mesma binding phrase conectará a qualquer receptor com a mesma binding phrase, então seja único. Limite a frases alfanuméricas conformes ao alfabeto latino. Receptores flasheados com builds de firmware que não têm binding phrase habilitado exigirão bind com o [método de bind tradicional](binding.md).

## Opções de Rede {#network-options}

```
HOME_WIFI_SSID
HOME_WIFI_PASSWORD
```
Defina essas opções para fazer com que o modo "WiFi Update" tente conectar a uma rede WiFi existente usando essas credenciais. Configure-as com as definições de WiFi do local onde você fará o flash do seu firmware, para poupar o passo de trocar de rede WiFi no seu computador ou telefone durante o processo de flash. Se o dispositivo não conseguir conectar a essa rede, ele criará sua própria rede.

## Outras Opções {#other-options}

```
UNLOCK_HIGHER_POWER 
```
Habilita potência de saída mais alta para dispositivos que a suportam, mas pode possivelmente derreter a si mesmo para entregá-la. Não habilite sem antes atualizar sua configuração de refrigeração ou verificar que o dispositivo não esteja superaquecendo quando operando na potência escolhida.

```
UART_INVERTED
```
Isso **só funciona** com TXes baseados em ESP32. **Quase todos os handsets** exigem `UART_INVERTED` ativado, como o FrSky QX7, TBS Tango 2 e RadioMaster TX16S. Para T8SG V2 ou firmware Deviation, desative essa configuração.

## Opções Somente para Receptores {#receiver-only-options}

<figure markdown>
![Opções RX 2400](../assets/images/ConfigurationOptions2400rx.png)
</figure>

<figure markdown>
![Opções RX 900](../assets/images/ConfigurationOptions900rx.png)
</figure>

!!! attention "Nota"
    A configuração dos Receptores deve corresponder à configuração do Módulo Transmissor para que Sync/Binding aconteça entre os dispositivos.

A maioria das opções listadas acima para os Módulos Transmissores também se aplica aos Receptores. As seguintes são opções específicas de receptores que você pode precisar.

### Inversão de Saída {#output-inverting}

```
RCVR_INVERT_TX
```
Se você estiver usando uma controladora de voo que **somente** tem um pad RXI / SBUS (RX invertido), ative essa opção para inverter a saída CRSF do receptor e poder usar esse pad. Isso não converte a saída para SBUS, é CRSF invertido, então CRSF ainda deve ser o protocolo de receptor selecionado no software da controladora de voo. Somente receptores baseados em ESP.

```
USE_R9MM_R9MINI_SBUS
```
Apenas no R9MM/R9Mini, isso muda o pino usado para sair CRSF do receptor dos dois pinos laterais (A9 e A10) para o pino rotulado "SBUS" no RX, que é invertido. Semelhante a `RCVR_INVERT_TX`, isso não converte a saída para o protocolo SBUS, então CRSF ainda deve ser o protocolo de receptor selecionado no software da controladora de voo.

## Devo desligar/ligar isso? {#should-i-turn-these-offon}

```
NO_SYNC_ON_ARM
```
Pacotes de Sync são um pacote a cada 5 segundos quando armado. Deixe desativado a menos que esteja rodando com telemetry ratio Off, porque você não conseguirá reconectar após um failsafe enquanto armado se isso estiver ativado.

```
LOCK_ON_FIRST_CONNECTION
```
Mantém o receptor no último packet rate em que estava se ele entrar em failsafe, em vez de tentar todos os packet rates para reconectar. Deve ser deixado ativado.

## Lista Completa {#full-list}

Para uma lista completa de User Defines, vá para a [página de User Defines](../software/user-defines.md).

**Pronto! É hora de flashear o firmware no seu transmissor**
