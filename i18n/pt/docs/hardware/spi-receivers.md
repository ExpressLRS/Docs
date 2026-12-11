---
template: main.html
description: Controladoras de voo All-in-one foram lançadas com receptores ExpressLRS usando conexão SPI.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

!!! note "Modos de RF Suportados"
    Receptores SPI **NÃO** suportam os Modos D(D250, D500), F(F500, F1000) e Full Res(100Hz Full Res, 333Hz Full Res) (Packet Rates) e portanto não farão bind ou sync com um Módulo TX em nenhum destes modos.

    Você deve usar uma destas packet rates com um receptor SPI: 50Hz, 150Hz, 250Hz, 500Hz.
	
	**Atualização** Betaflight 4.5.1 e mais novos agora suportam os modos FLRC (F500,F1000) para receptores SPI. F1000 *não* é recomendado para FCs com MCUs F411.  

Alguns tipos de controladoras de voo e AIOs foram lançados com receptores ExpressLRS embarcados usando SPI em vez de uma UART regular. Isto significa que você pode construir um whoop ou rig de long range nano mais compacto e leve sem a necessidade de um receptor externo. Mais destas controladoras de voo estão chegando às lojas.

Porque o código ExpressLRS é "embutido" no firmware da controladora de voo em vez de usar um segundo microcontrolador, estas não podem ser atualizadas da mesma forma que receptores externos baseados em UART são atualizados.  

!!! info "NOTA"
    Você não pode usar o ExpressLRS Configurator para atualizar estas FCs. Você deve atualizar o software da controladora de voo, ex.: Betaflight.

A compatibilidade de receptores SPI com ExpressLRS v3.x *requer* que sua controladora de voo seja flasheada com [Betaflight 4.4.0](https://github.com/betaflight/betaflight/releases/tag/4.4.0) ou mais novo. Se você está executando [Betaflight 4.3.0](https://github.com/betaflight/betaflight/releases/tag/4.3.0) ou [Betaflight 4.3.1](https://github.com/betaflight/betaflight/releases/tag/4.3.1), seu receptor só vai funcionar com ExpressLRS v2.x. Por favor, atualize para Betaflight 4.4 ou mais novo para compatibilidade com ExpressLRS v3.x.  


Em preparação para a atualização, você deve salvar uma cópia do seu dump `diff all`. Simplesmente vá até a aba CLI do Betaflight Configurator e execute o comando `diff all` então pressione enter. Um monte de texto vai aparecer na tela. Na parte de baixo da página, clique no botão **Save to File** e navegue até a pasta onde você quer que o arquivo seja salvo. Finalmente clique em `Save` depois de tomar nota da pasta e nome do arquivo de texto. Você vai precisar navegar até este arquivo mais tarde, além disso se você já customizou as suas configurações na controladora de voo, como rates, PID tune, OSD.

Usando o [Betaflight Configurator](https://github.com/betaflight/betaflight-configurator/releases) mais recente, navegue até `Firmware Flasher` e selecione o [lançamento mais recente do Betaflight](https://github.com/betaflight/betaflight/releases/). Dependendo da sua placa AIO, o target vai diferir. Targets de Betaflight para FCs com receptores SPI geralmente terminam em `SX1280`. Exemplos:

* Happymodel AIO: `CRAZYBEEF4SX1280`
* BetaFPV AIO: `BETAFPVF4SX1280`

Se o modelo da sua controladora de voo não está na lista acima, consulte o fabricante da sua controladora de voo para detalhes.

!!! info "NOTA"
    O Happymodel Mobula6 900MHz AIO com a FC CrazyF4 ELRS (Target: CRAZYBEEF4DX) não usa um receptor ExpressLRS SPI. Verifique a página para [ES915RX](../quick-start/receivers/hmes900.md#updating-your-receiver-firmware-es915rxes868rx) em vez disso.
    
    Da mesma forma, a [v2.0 BetaFPV F4 1S 5A](https://betafpv.com/collections/brushless-flight-controller/products/f4-1s-5a-aio-brushless-flight-controller-elrs-2-4g) vem com um Receptor ExpressLRS baseado em UART embarcado e não usa a implementação ExpressLRS SPI. Use o target de Device `BETAFPV AIO 2400 RX`.

Se você estiver usando Windows e o flashear falhar em iniciar, você pode precisar corrigir os drivers usando uma ferramenta como o [ImpulseRC Driver Fixer](https://github.com/ImpulseRC/ImpulseRC_Driver_Fixer). Estas ferramentas e outros drivers também estão linkados na aba Welcome do Betaflight Configurator.

<figure markdown>
![configurações BF](../assets/images/BetaflightConfiguratorTools.png)
</figure>

Depois de flasheado, você vai precisar conectar e restaurar as configurações do `diff all` que você salvou. Vá até a aba CLI do Betaflight Configurator e pressione o botão Load From File. Selecione o arquivo `diff all` que você fez previamente e pressione execute. Se houve algum erro, você vai precisar digitar manualmente o comando `save` e pressionar enter. O Betaflight Configurator deve desconectar. Depois de reconectar, revise as suas configurações do Betaflight (por exemplo o Receiver Type e Protocol na aba Receiver; ele deve estar definido como `SPI Receiver`, com Provider como `ExpressLRS`).

A partir do Betaflight 4.4 (com versão 10.9.0 do Betaflight Configurator ou mais nova), a sua frase de bind do ExpressLRS pode ser definida diretamente na aba do receptor no Betaflight Configurator.

<figure markdown>
![configurações BF](../assets/images/SPIReceiverSetupBF4.4.png)
</figure>
Configuração adequada da aba Receiver do Betaflight para Receptores SPI ExpressLRS. O Receiver Mode (1) deve estar definido como SPI RX. O SPI Bus Receiver Provider (2) deve estar definido como EXPRESSLRS. Digite a sua frase de bind na caixa (3) e ela será convertida em bytes de UID (4) e salva na sua configuração do Betaflight. Você também pode aproveitar esta oportunidade para habilitar Telemetria (5) se desejado, e ter certeza de que RSSI_ADC (6) e RSSI Channel (7) estão desabilitados como mostrado.  

## Procedimentos de Binding Alternativos {#alternate-binding-procedures}

Há duas maneiras de fazer bind do receptor, como mostrado abaixo

### Binding por Botão {#button-binding}

Coloque o receptor no modo de bind usando qualquer um destes procedimentos:

- Botão "Bind" no Betaflight Configurator, Página Receiver (se não puder ser encontrado, atualize o firmware do Betaflight).
- Usando o CLI, digite `bind_rx` e pressione enter uma vez.
- Pressione o botão de bind na controladora de voo.
- Usando o CLI, digite `set expresslrs_uid = 0`, pressione enter uma vez, então salve e reinicie

Depois que o receptor SPI estiver no Modo Bind (indicado por dois piscadas imediatas seguidas de uma curta pausa), execute o [script Lua do ExpressLRS](../quick-start/transmitters/lua-howto.md) no seu handset e pressione a opção `Bind`. O RX e o TX devem agora estar em bind (indicado por um LED FIRME na controladora de voo).

**Por favor, respeite a ordem, RX primeiro, TX segundo.**

Tutorial em Vídeo (obrigado a @JyeSmith):

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/U2sxqx2oT4k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

### Frase de bind via CLI {#binding-phrase-via-cli}

A frase de bind é hasheada em 6 bytes representados como números. Estes 6 bytes são referidos como os bytes de UID.  
Os bytes de UID são digitados no CLI do Betaflight para binding. Por favor, [veja abaixo](#setting-binding-phrase) para instruções.  

!!! info "NOTA"
    Ao construir via ExpressLRS Configurator ou via VS Code, anote os bytes de UID do log de build. Você também pode usar o [gerador abaixo](#uid-byte-generator) para recuperar os seus bytes de UID da sua frase de bind.

<figure markdown>
![String UID](../assets/images/UIDsource.png)
</figure>

#### Gerador de Bytes de UID {#uid-byte-generator}

Frase de bind:

<div class="bp-wrapper">
  <input class="md-input bp-input" type="text" placeholder="expresslrs" />
</div>

!!! info "Não está atualizando?"
    Se os campos abaixo não atualizarem enquanto você digita a sua frase de bind acima, atualize ou recarregue esta página no seu navegador.

Bytes de UID
```
```

### Model ID {#model-id}

A fim de definir ou recuperar o Model ID atual através do Betaflight você precisa usar o CLI:
- Definir novo Model ID: `set expresslrs_model_id = N`
- Obter Model ID atual: `get expresslrs_model_id`

#### Definindo a frase de bind {#setting-binding-phrase}
Vá até o CLI do Betaflight e digite os seguintes comandos.
```
```

<script type="text/javascript" src="//unpkg.com/crypto-js@4.1.1/crypto-js.js"></script>
<script type="text/javascript">
  window.addEventListener("load", (event) => {
    initBindingPhraseGen();
  });
</script>

Como mostrado acima, o Betaflight Configurator 10.9.0 também suporta digitar a frase de bind diretamente na aba Receiver. Ele vai gerar os bytes de UID para você. Clicar em `Save and Reboot` vai salvar a frase de bind na configuração da controladora de voo.

!!! note "Modos de RF Suportados"
    Receptores SPI **NÃO** suportam os Modos D(D250, D500), F(F500, F1000) e Full Res(100Hz Full Res, 333Hz Full Res) (Packet Rates) e portanto não farão bind ou sync com um Módulo TX em nenhum destes modos.

## Agradecimentos {#acknowledgments}

A implementação ExpressLRS SPI não teria sido possível sem o trabalho e os enormes esforços dos seguintes desenvolvedores:

- Paweł Stefanski ([@phobos-](https://github.com/phobos-))
- Dominic Clifton ([@hydra](https://github.com/hydra))
- Hans Christian Olaussen ([@klutvott123](https://github.com/klutvott123))
- Steve Evans ([@SteveCEvans](https://github.com/SteveCEvans))
- ctzsnooze ([@ctzsnooze](https://github.com/ctzsnooze))
