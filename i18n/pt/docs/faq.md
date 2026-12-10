---
template: main.html
description: Nós respondemos as perguntas mais comumente feitas aqui.
hide:
  - navigation
---

![FAQ-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/faq.png)

## <span class="custom-heading" data-id="1">Por que ExpressLRS?</span> {#why-expresslrs}

??? faq "Por que ExpressLRS?"
    ExpressLRS é um protocolo de controle de rádio de alto desempenho, open-source, construído do zero para ser um sistema extremamente rápido (<strong>E</strong>xpress), extremamente sensível (<strong>L</strong>ong <strong>R</strong>ange) <strong>S</strong>ystem. O ELRS usa transceptores Semtech `SX12xx` ou `LR1121` e um protocolo over-the-air (OTA) leve e altamente otimizado para fornecer desempenho superior comparado a links RC legacy. Embora o ExpressLRS tenha começado com DIY e hardware reutilizado, um grande número de fabricantes agora está produzindo transmissores e receptores de alta qualidade e baixo custo para facilitar para qualquer pessoa começar!
## <span class="custom-heading" data-id="2">Como o ExpressLRS se compara a outros sistemas?</span> {#how-does-expresslrs-compare-to-other-systems}

??? faq "Como o ExpressLRS se compara a outros sistemas?"
    O ExpressLRS é capaz de packet rates extremamente altas (até 1000 Hz) e sensibilidade extrema (alcances bem além de 100+ km foram alcançados com hardware de 2.4 GHz), tornando-o extremamente competitivo com qualquer sistema comercialmente disponível. E como o ExpressLRS é open-source, ele também custa muito menos do que outros sistemas!
## <span class="custom-heading" data-id="3">Qual versão do OpenTX/EdgeTX eu preciso e por que devo atualizar?</span> {#which-opentxedgetx-version-do-i-need-and-why-should-i-update}

??? faq "Qual versão do OpenTX/EdgeTX eu preciso e por que devo atualizar?"
    O ExpressLRS requer [OpenTX 2.3.12](https://www.open-tx.org/downloads.html#Releases23-ref) ou mais novo, pois ele depende do CRSFShot (também chamado de mixer sync) para funcionar propriamente. Porém, como o OpenTX não está mais sendo mantido, é fortemente recomendado que você atualize para o [EdgeTX](https://github.com/EdgeTX/edgetx) a fim de aproveitar as mais recentes melhorias de desempenho e correções de bugs.  
	
	Clique [aqui](quick-start/transmitters/tx-prep.md) para ler mais sobre os requisitos de firmware de rádio e configuração.

## <span class="custom-heading" data-id="4">Como eu flasheio/atualizo meu receptor/módulo?</span> {#how-do-i-flashupdate-my-receivermodule}

??? faq "Como eu flasheio/atualizo meu receptor/módulo?"
    Veja [Primeiros Passos](quick-start/getting-started.md) para um guia de Configuração Rápida e instruções detalhadas sobre flasheando, recursos, hardware, e solução de problemas.

## <span class="custom-heading" data-id="5">O Receptor x vai funcionar com o Módulo TX y do Fabricante z?</span> {#will-x-receiver-work-with-y-tx-module-from-z-manufacturer}

??? faq "O Receptor x vai funcionar com o Módulo TX y do Fabricante z?"
    Qualquer Receptor e Módulo TX da mesma Banda (ex.: 2.4 GHz ou 900 MHz) vai funcionar junto. Por exemplo, um receptor de 900 MHz da BetaFPV vai funcionar com um módulo TX de 900 MHz da HappyModel. Da mesma forma, qualquer receptor de 2.4 GHz vai funcionar com quaisquer Módulos TX de 2.4 GHz, de qualquer fabricante (incluindo os DIY). Isto assume claro que o hardware está funcionando propriamente, flasheado com a mesma versão principal do ELRS (ex.: 3.x), e está usando a mesma frase de bind e opções de configuração (ex.: Regulatory Domain).

## <span class="custom-heading" data-id="6">Qual é a diferença entre os diferentes receptores de 2.4 GHz (PP, EP1/RP1, EP2/RP2, EP1 Dual, RP3, RP4TD, TCXO)?</span> {#whats-the-difference-between-the-different-24-ghz-receivers-pp-ep1rp1-ep2rp2-ep1-dual-rp3-rp4td-tcxo}

??? faq "Qual é a diferença entre os diferentes receptores de 2.4 GHz (PP, EP1/RP1, EP2/RP2, EP1 Dual, RP3, RP4TD, TCXO)?"
    Receptores ELRS iniciais como o HappyModel PP usavam um MCU STM32, enquanto os designs posteriores EP1/EP2/etc usam MCUs ESP. Todos oferecem atualizações de firmware via UART ou Betaflight Passthrough, mas o hardware baseado em ESP também suporta atualização de firmware e configuração via WiFi. Os receptores EP1/RP1 usam antenas u.fl (externas), enquanto os receptores EP2/RP2 usam antenas cerâmicas embarcadas. Receptores como o RP3 e R24D têm duas antenas para diversidade de antena, enquanto receptores como o EP1 Dual, RP4TD, e SuperD adicionam um segundo caminho de RF paralelo para fornecer diversidade completa de receptor.  
	
	  Veja [aqui](software/gemini.md#comparison-with-other-antenna-modes) para mais sobre diferentes configurações de antena.  

## <span class="custom-heading" data-id="7">O que é requerido para alcançar uma taxa de atualização de 1000 Hz em 2.4 GHz?</span> {#what-is-required-to-achieve-a-1000-hz-update-rate-on-24-ghz}

??? faq "O que é requerido para alcançar uma packet rate de 1000 Hz em 2.4 GHz?"
    A fim de alcançar a packet rate mais rápida, o seu rádio deve estar executando um [firmware](quick-start/transmitters/tx-prep.md#radio-operating-system) suportado, definido para uma [taxa de baud de hardware](quick-start/transmitters/tx-prep.md#serial-baud-rate) mínima de 921000, e estar conectado a um receptor ELRS serial (receptores SPI não suportam os modos FLRC requeridos). Também tenha absoluta certeza de que o [filtro ADC](quick-start/transmitters/tx-prep.md#adc-filter) está desabilitado no seu rádio, e de que você aplicou o [Preset](https://betaflight.com/docs/wiki/configurator/presets-tab) de RC Link apropriado no Betaflight.  

    Você pode usar o lua do ELRS para verificar a sua packet rate atual e garantir que o sync de mixer do rádio está funcionando propriamente. Veja [Usando o Script Lua](quick-start/transmitters/lua-howto.md) para mais detalhes.

## <span class="custom-heading" data-id="8">Quantos canais o ELRS suporta?</span> {#how-many-channels-does-elrs-support}

??? faq "Quantos canais o ELRS suporta?"
    O ELRS suporta até 16 canais*. Os canais 1-4 são sempre enviados em resolução completa (10-bit). A resolução e a taxa de atualização dos canais restantes podem ser configuradas da seguinte forma, baseado nos seus requisitos:

      * 4x canais de resolução completa (10-bit) para os sticks (CH1-4) com ou:
        * **Modo HYBRID** 1x canal de 2 posições, AUX1 (CH5; Deve ser usado para Armar), 6x 2/3/6 posições (AUX2-7) e 1x 16 posições (AUX8), OU
        * **Modo WIDE** 1x canal de 2 posições, AUX1 (CH5; Deve ser usado para Armar), 7x canais de 64 ou 128 posições (AUX2-8). Disponível via o Script Lua desde a 2.0.
      * 8x resolução completa (10-bit, ext-limits) com 1x canal de 2 posições, AUX1
      * 16x resolução completa (10-bit, ext-limits, tudo em meia taxa) com 1x canal de 2 posições, AUX1
      * 12x resolução completa (10-bit, ext-limits) com 1x canal de 2 posições, AUX1, os canais AUX2-9 rodam em meia taxa.
        
      Veja [Modos de Switch](software/switch-config.md) para mais detalhes sobre os modos de switch e como eles funcionam.

## <span class="custom-heading" data-id="9">A minha frase de bind é um segredo?</span> {#is-my-binding-phrase-a-secret}

??? faq "A minha frase de bind é um segredo?"
    Não, assim como em qual canal o seu VTX está não é um segredo. Se todos mantivessem o canal do seu VTX em segredo, as chances de você mandars alguém para fora do céu acidentalmente são altas. A frase de bind *não* é usada para segurança, ela é usada para prevenir colisões. Especificamente, a frase de bind é hasheada e usada para semear o gerador de número aleatório que determina o padrão de frequency hopping. Assim, cada frase de bind resulta em um padrão de hopping único, minimizando a probabilidade de colisões com outros usuários.  Para fornecer a melhor chance de não interferir com outros pilotos e eles não interferirem com você, tenha certeza de que você não está usando a mesma frase de bind bobó que outra pessoa. Expresse o seu estilo com uma frase de bind hilária ou ousada.

## <span class="custom-heading" data-id="10">O que RQly, TQLY, RSSI x2, SNR x2 significam?</span> {#what-does-rqly-tqly-rssi-x2-snr-x2-mean}

??? faq "O que RQly, TQLY, RSSI x2, SNR x2 significam?"

    | Ponto de Dados| Descrição   |   Intervalo | Info |
    |------|-----------------------------------------|---|---|
    | RQly | Uplink - qualidade de link (pacotes válidos)                |  0 - 100  | O número de pacotes bem-sucedidos dos últimos 100 do TX. TX → RX |
    | 1RSS | Uplink - força de sinal recebido antena 1 (RSSI)   | -128 - 0  | RSSI dBm da primeira antena conforme reportado pelo RX. Os valores variam dependendo do modo, qualidade da antena, potência de output e distância. TX → RX |
    | 2RSS | Uplink - força de sinal recebido antena 2 (RSSI)   |           | RSSI dBm da segunda antena, para receptores de diversidade.  TX → RX |
    | ANT  | Antena ativa do RX                                    | 0 - 1     | Antena receptora ativa para RX de diversidade.  |
    | RSNR | Uplink - relação sinal-ruído                       |           | SNR reportado pelo RX. O valor varia principalmente pelo chip de rádio e fica mais baixo com a distância (uma vez que o agc atinge o seu limite). TX → RX |
    | RFMD | Uplink - packet rate                                 | 0 - 7     | [Índices de Modo de RF](info/signal-health.md#rf-mode-indexes-rfmd) |
    | TPWR | Uplink - potência de transmissão                          |           | 50mW reportado como 0, já que CRSF/OpenTX não têm esta opção |
    | TQly | Downlink - qualidade de link (pacotes válidos)              |  0 - 100  | Um indicador de LQ de pacotes de telemetria recebidos pelo TX. RX → TX |
    | TRSS | Downlink - força de sinal recebido (RSSI)           |           | RSSI dBm dos pacotes de telemetria recebidos pelo TX. RX → TX |
    | TSNR | Downlink - relação sinal-ruído                     |           | SNR reportado pelo TX para os pacotes de telemetria. RX → TX |

    Veja a página de [Saúde de Sinal](info/signal-health.md) para mais info sobre interpretar estatísticas de link.  

Se você tem outras perguntas ou preocupações, ou talvez precise de mais ajuda que não está coberta por este Guia, vá até o nosso Canal no Discord ou Grupo no Facebook!

<span style="padding-left:15%; display:inline; text-align:center">[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }</span>
<span style="padding-left:15%; display:inline; text-align:center">[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }</span>

<script src="../assets/javascripts/admonition-enhancement.js"></script>
