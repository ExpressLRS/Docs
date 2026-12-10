---
template: main.html
description: O que é o Teste de Bancada? Como configurar o Aux1 para Armar? RSSI dBm e Qualidade de Link no OSD? Configurando a Telemetria do ExpressLRS? Você está no lugar certo!
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Antes de seu primeiro voo com o ExpressLRS, você pode querer fazer alguns ajustes na sua configuração para garantir uma experiência ExpressLRS divertida e livre de problemas!

## Modos {#modes}

Por padrão, o ExpressLRS usa bits limitados para as chaves AUX (1-bit para AUX1, e 3-4 bits para os outros canais AUX), o que resulta em resoluções muito grosseiras de até 8 ou 16 posições para o Betaflight/INAV nos canais AUX. Na maioria dos casos, isso é suficiente (especialmente em um multirotor), mas se você precisar de uma resolução mais fina, habilitar a opção de Switch Mode **Wide** expande a resolução de AUX2-AUX8 até 128 posições. Para mais informações, leia a [página de switch modes](../software/switch-config.md).

Uma coisa importante a ter em mente é que o Aux1 deve ser usado como sua chave de Arming, com LOW (~1000us) como `disarmed` e HIGH (~2000us) como `armed`. AUX1 é a chave de baixa latência, enviada com cada pacote, e só suporta operação on/off (2 posições). O ExpressLRS usa o AUX1 para determinar se o seu modelo está armado e esta é a maneira mais confiável de poder dizer ao seu modelo para desarmar. Se a sua chave de armamento estiver em outro canal aux, podem ser vários pacotes antes que essa chave seja transmitida, e não há garantia de que o Receptor vai receber esse pacote.

!!! warning "AVISO" 
    Por favor, certifique-se de que o seu **modo ARM está no canal AUX1, e o estado armado está definido como ~2000.**

<figure markdown>
![Modes](../assets/images/Modes.jpg)
</figure>

## RSSI e Qualidade de Link {#rssi-and-link-quality}

Para obter o RSSI e a Qualidade de Link exibidos no OSD, defina ambos **RSSI Channel** e **RSSI_ADC** como {==Disabled==}. Ambas as configurações podem ser encontradas na aba Receiver.

<figure markdown>
![Aba Conf](../assets/images/ConfigurationTab.png)
</figure>

<figure markdown>
![Config INAV](../assets/images/FC-rxconfig-INAV.png)
</figure>

Na aba OSD, use os elementos **Link Quality** e **RSSI dBm value** (não "RSSI Value"). O INAV colocou isto na seção `CRSF RX Statistics`.

<figure markdown>
![OSD](../assets/images/OSD.jpg)
</figure>

Se você deseja habilitar o aviso de RSSI dBm, você terá que alterar o nível do alarme usando `set osd_rssi_dbm_alarm = -100` no CLI. Um valor sensato é 5-10 mais alto do que a sensibilidade mostrada no ELRS.lua para a packet rate (ex.: 250Hz=-108, então -103 a -98 para o alarme).

Da mesma forma, se você quiser alterar o nível do Alarme de LQ, você pode usar o comando CLI `set osd_link_quality_alarm = x` com `x` como o seu nível de Alarme de LQ. `60` é um bom valor para começar.

Se você estiver usando DJI Goggles V1 ou V2 (não rootadas/não modificadas), você é obrigado a usar "RSSI Value" como o elemento do OSD. Portanto, você tem que decidir entre LQ ou RSSI, selecionando seja AUX11 (LQ) ou AUX12 (RSSI) como RSSI Channel na aba Receiver (veja as imagens acima).

Para sistemas de FPV digital com "Canvas Mode" ou suporte completo a OSD nativo via MSP DisplayPort (Walksnail Avatar, HDZero, DJI O3), você pode tratar a configuração como qualquer configuração de FPV analógica. Portanto, você NÃO tem que definir o RSSI Channel (deixe-o desativado).  

Mais informações sobre métricas de sinal podem ser encontradas neste ótimo [artigo sobre saúde de sinal](../info/signal-health.md).

## Teste de Bancada {#bench-test}

<figure markdown>
![Teste de Bancada ExpressLRS](../assets/images/BenchTest.jpg)
<figcaption>Teste de Bancada ExpressLRS</figcaption>
</figure>

Mostrado acima é um Teste de Bancada para determinar se você está obtendo um bom sinal do seu rádio. Isso visa lhe fornecer informações sobre se você deve verificar suas antenas (particularmente o Super 8 do R9) ou se você tem bom hardware em geral.  

- Defina o seu módulo ExpressLRS para o nível de potência mais baixo usando o script Lua. A packet rate não importa muito aqui.
- Coloque o seu rádio a 1m (3ft) do seu receptor e ligue-o. Certifique-se de que as antenas do receptor e do Módulo TX estejam orientadas da mesma forma. (Você pode querer desconectar o seu VTX/Air Unit temporariamente, colocar o VTX no pit mode, ou ter um ventilador soprando sobre ele).
- Usando o seu OSD ou a Telemetry Page do seu rádio, anote os dados de telemetria de RSSI dBm ou 1RSS.

No hardware de 900MHz, um valor de -20dBm ou algo parecido é uma boa indicação de que o seu hardware está em ordem de funcionamento. No hardware de 2.4GHz, em torno de -40dBm até -25dBm deve ser bom. Se você estiver obtendo números mais baixos do que estes (mais perto de 0 é mais alto e melhor), aqui estão algumas coisas que você pode verificar:

- A antena do módulo ExpressLRS pode estar solta. Em algumas caixas de módulo impressas em 3D, a impressão pode ser muito grossa na parte onde a extremidade RP-SMA/SMA do pigtail seria anexada; se for assim, aperte a porca na RP-SMA/SMA para dar mais espaço à antena para ser apertada.
- O pigtail da antena pode estar danificado ou não estar conectado corretamente à placa principal do módulo.
- Em receptores usando antenas SMD, espere valores mais baixos do que aqueles equipados com antenas de fio. Se o receptor com a antena SMD tem tubo termorretrátil, enclosed em um canopy de whoop, cercado por peças de carbono ou enterrado dentro de um avião/asinha fixa, espere um pouco mais de atenuação do sinal.
- A antena Super 8 da FrSky, com a qual a maioria dos R9Ms veio, é notória por ser defeituosa ou se degradar com apenas algumas semanas de uso. Substitua-a ou, como uma correção temporária, solda ao redor da junção onde o escudo do coaxial e o RP-SMA se encontram. Outro ponto de falha é a conexão do coaxial aos elementos ativos em si. Pareceria estar tudo bem, mas devido à torção da antena, a conexão pode ser interrompida.

<figure markdown>
![NãoSuper8](../assets/images/super8notsuper.jpg)
</figure>

<figure markdown>
![NãoSuper8 com certeza](../assets/images/super8notsuper2.jpg)
<figcaption>Pontos de falha comuns da Antena Super8</figcaption>
</figure>

- Verifique se não há componentes faltando nos seus receptores, como o filtro RF (pode ser encontrado perto da antena ou UFL). Também verifique se a antena SMD não está quebrada ou danificada e se ela está soldada corretamente.

<figure markdown>
![filtro faltando](../assets/images/missingfilter.png)
</figure>

- A maioria dos módulos DIY requer mover o resistor de 0 ohm no E28 do lado da antena de PCB em direção ao lado UFL. Uma ponte de solda também funcionará perfeitamente, mas certifique-se de que ela esteja nos pads corretos.
- Troque as antenas no receptor e/ou no Módulo TX; A maioria das antenas de receptor ExpressLRS usa conectores IPEX 1/UFL e, desde que a sintonia de frequência da antena seja apropriada para a frequência em que você está, ela deve funcionar. Você também pode usar antigas antenas de Roteador WiFi 2.4GHz para os seus módulos 2.4GHz, mas evite aquelas que são de banda dupla. Além disso, certifique-se de que o conector na antena seja o apropriado (RP-SMA nos módulos R9; SMA na maioria dos módulos ExpressLRS prontos)

## Preset de Link RC (SOMENTE BETAFLIGHT) {#rc-link-preset-betaflight-only}
Para controladoras de voo baseadas em Betaflight, há 'RC Link Presets' disponíveis que configuram o suavização de feedforward e as configurações de link associadas com base na sua packet rate e caso de uso.

!!! Warning
    Usar nenhum preset de link, ou usar o incorreto para a sua packet rate, pode resultar em ruído e jitter indesejados no feedforward, o que pode afetar o rastreamento de setpoint e, portanto, as características de voo.

Para instalar o 'RC Link Preset' correto, siga estes passos no **Betaflight Configurator**:

1. Selecione a aba **Preset**
1. Na aba de presets, selecione **Save Backup** e salve um backup em um local seguro antes de aplicar qualquer preset.
1. Pesquise por 'ExpressLRS' e selecione o Link Preset que corresponde à sua [Packet Rate](transmitters/lua-howto.md#packet-rate-and-telemetry-ratio). Se nenhuma correspondência direta estiver disponível, escolha o preset mais próximo abaixo da sua packet rate.

    ![Início dos Presets](../assets/images/preset_home.png)

1. Leia as opções selecionando a lista suspensa. NOTE: Estas são todas opcionais; se nenhuma delas se aplica às suas circunstâncias, está OK deixar tudo desmarcado.

1. Selecione 'Pick' para preparar o preset:

    ![Pick dos Presets](../assets/images/preset_pick.png)
    
1. Selecione **Save and Reboot** para aplicar o preset:

    ![Salvar Presets](../assets/images/preset_save.png)

## Blackbox {#blackbox}

O Blackbox é conveniente para avaliar o desempenho do link de RF para um voo. Configure o seu BB no modo de debug `RC_SMOOTHING_RATE`, que capturará a taxa em que o Betaflight está recebendo Pacotes RC do RX.

## Telemetria {#telemetry}

O RX transmite um subconjunto da telemetria que ele recebe da controladora de voo. Desabilitar certas mensagens só funciona se o firmware da controladora de voo suportar isso. Para o Betaflight, isto é possível com as configurações CLI telemetry_disabled_*:

```
# Disable Attitude telemetry item
set telemetry_disabled_pitch = ON
set telemetry_disabled_roll = ON
set telemetry_disabled_heading = ON
# Disable Battery telemetry item
set telemetry_disabled_voltage = ON
set telemetry_disabled_current = ON
set telemetry_disabled_fuel = ON
# Disable GPS telemetry item
set telemetry_disabled_altitude = ON
set telemetry_disabled_lat_long = ON
set telemetry_disabled_ground_speed = ON
set telemetry_disabled_heading = ON
# Disable Flight Mode telemetry item (BF >4.2.9)
set telemetry_disabled_mode = ON 
```

Como as mensagens de telemetria são enviadas com baixa prioridade, pode levar algum tempo para transmitir os dados. A taxa de telemetria no script de configurações Lua controla com que frequência uma mensagem de telemetria deve ser enviada. Então uma proporção de 1:2 significa que cada segunda mensagem é uma mensagem de telemetria, então os dados de telemetria são transferidos muito rápido. Uma proporção de 1:64 significa que apenas uma de 64 mensagens é uma mensagem de telemetria e, portanto, a transferência acontece muito mais devagar.

A taxa de atualização também impacta a velocidade de transferência. 50 Hz é mais lento comparado a 200 Hz. Então se você precisa de uma taxa de atualização de telemetria rápida, escolha uma taxa de atualização alta, e uma proporção que favoreça mensagens de telemetria, ex.: 200 Hz e 1:16 geralmente funciona bem. Para informações detalhadas sobre largura de banda de telemetria em diferentes taxas e proporções, veja [esta página sobre largura de banda de telemetria](../info/telem-bandwidth.md).

Para finalizar a configuração da telemetria, abra a página de telemetria no seu transmissor e selecione "Discover new sensors" e aguarde a lista preencher.  

!!! hint "* Indicação"
    Note que há um sinal * para cada linha. Esta estrela indica que este sensor de telemetria acabou de ser atualizado.    

!!! hint "[ ] Indicação"
    Se você vir uma linha que não muda, e o nome da linha estiver entre colchetes, isto significa que este sensor não foi atualizado por algum tempo.

Os primeiros valores (incluindo RSSI e qualidade de link) devem sempre ser atualizados (estrelas piscando). Se isto não acontecer múltiplas vezes por segundo, o transmissor emitirá um "telemetry warning". Para prevenir este aviso, use a configuração TLM_REPORT_INTERVAL_MS.

Deveria parecer com isto (e se não parecer, há algo errado com a sua configuração):

<figure markdown>
![Velocidade de atualização dos dados de link](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/link.gif)
</figure>

Os valores restantes são atualizados a uma taxa diferente (dependendo da taxa de atualização e da proporção de telemetria). Então se você usar 50 Hz e 1:64 vai acontecer devagar, e a atualização leva múltiplos segundos para cada sensor:

<figure markdown>
![Taxa de atualização lenta](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/slow.gif)
</figure>

Se você usar 200Hz e proporção de Tlm 1:2 as estrelas nem vão piscar porque a atualização acontece tão rápido:

<figure markdown>
![Taxa de atualização rápida](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/fast.gif)
</figure>

## MSP {#msp}

Para configurar o Betaflight a partir do seu transmissor, é possível usar os scripts lua do Betaflight. Se você estiver com problemas, certifique-se de estar executando o [betaflight lua nightly](https://github.com/betaflight/betaflight-tx-lua-scripts-nightlies/releases) mais recente.  
Isto requer o recurso de telemetria habilitado para RX+TX. Se a página de telemetria do seu rádio não mostrar atualizações regulares para todos os sensores, o script LUA não vai funcionar.

Para obter uma UI responsiva, configure o ExpressLRS para transferência rápida de dados. Use algo como `200Hz/500Hz` com proporção de Tlm `1:2` e uma taxa de baud serial de pelo menos `400000`. O download inicial das tabelas de VTX demora um pouco - mas é armazenado em cache depois disso.  

Se você receber uma mensagem "retrying" enquanto salva alterações, significa que o script Lua não recebeu uma resposta rápido o suficiente. Mas a alteração geralmente ainda passa, então tente recarregar a página para verificar se a alteração foi salva. Com as configurações recomendadas isto não acontece, mas com configurações mais lentas, pode acontecer.

## MAVLINK {#mavlink}

Veja o guia de configuração do [MAVLink](../software/mavlink.md) para mais informações.

**Pronto. Voe!**
