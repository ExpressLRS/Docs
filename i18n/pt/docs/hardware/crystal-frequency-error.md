---
template: main.html
description: Um guia curto para controlar o erro de frequência do Oscilador de Cristal dentro da quantidade tolerável.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Princípio {#principle}

Os módulos TX e RX ExpressLRS geram sinais de RF baseados em uma fonte de clock externa, como um oscilador de cristal (XO). Por exemplo, um módulo ExpressLRS 2.4GHz tem um chip transceptor de RF SX1280/1281 com um XO de 52 MHz. Teoricamente, o XO é desejado ser exatamente 52 MHz para gerar um sinal de RF de 2.4GHz preciso. Porém, um XO do mundo real tem desvio por várias razões, como erro de fabricação e temperatura ambiente.

Os módulos TX e RX do mundo real desviam da frequência de referência, dependendo da qualidade do XO usado e do design do circuito. Apesar disso, se a diferença de frequência estiver dentro de um certo limiar, eles podem se comunicar entre si (`pares funcionando #1 e #2` na imagem). Porém, o último par TX/RX com mau funcionamento não vai se comunicar. No ELRS 2.4GHz@500Hz, o limiar é cerca de 190 kHz.

<figure markdown>
![incompatibilidade de frequência TX/RX](https://user-images.githubusercontent.com/12195507/155923027-7eda810e-d874-432e-ac87-7833870f50f9.png)
</figure>

Este problema pode afetar tanto unidades de 2.4GHz quanto 900MHz. Para compensar isto, os módulos de 900MHz fazem correção de frequência online, que sintoniza a frequência do RX automaticamente para a unidade TX uma vez conectada. Mesmo neste caso, se o erro de frequência TX/RX for grande demais para fazer qualquer conexão,  a correção de frequência não vai ajudar. Os módulos de 2.4GHz são mais vulneráveis ao erro de frequência porque eles não podem fazer correção de frequência devido a alguns problemas técnicos, o que tem riscos de queda de conexão devido à deriva de frequência da mudança de temperatura da unidade.

### Recomendação aos Fabricantes de Hardware ELRS {#recommendation-to-elrs-hardware-manufacturers}

 - Para SX1280/1281, **USE XO DE 52 MHZ CLASSIFICADO COM TOLERÂNCIA DE 10 PPM, CAPACITÂNCIA DE CARGA DE 10 PF.**
 - Não adicione capacitores de carga extras desnecessários. Se você adicionar os caps extras para o ajuste fino de frequência, por favor **VERIFIQUE A PRECISÃO DE FREQUÊNCIA COM SEU PRODUTO FINAL** (para cada novo lote). O procedimento detalhado é descrito neste documento.

### A Solução Ultimate -- TCXO {#the-ultimate-solution-tcxo}
TCXO (Temperature Compensated Crystal Oscillator) é um tipo especial de oscilador de cristal, que equipa um circuito de compensação de temperatura dentro do pacote. Infelizmente, o TCXO não pode ser uma substituição drop-in para um XO normal, pois requer circuitaria adicional e precisa de um redesign do módulo. Por favor, referencie o design de referência do SX1280 (parte 15.2, Application Design with optional TCXO) para aplicar.

A vantagem do TCXO sobre um XO normal é sua precisão e estabilidade de frequência. Normalmente, a tolerância de frequência de um TCXO é <2 ppm, enquanto o erro de um XO *bom* é limitado a cerca de 10 ppm. Embora um XO bom seja totalmente bom para operações ELRS (ele pode tolerar até 50 ppm de erros relativos), um TCXO pode ser uma bala de prata para eliminar o problema de offset de frequência completamente.

## Medição de Erro de Frequência {#frequency-error-measurement}

Até agora, nós estabelecemos duas maneiras de medir o erro de frequência do XO:  

- Absoluta  
- Relativa

### Medindo Erro Absoluto de XO (não para todos) {#measuring-absolute-xo-error-not-for-everyone}

!!! note "Nota"
    Este procedimento requer um instrumento especial, o que não é esperado de um usuário regular de ELRS.

A branch `master` atual do ELRS (após PR #1785) equipa um modo de tom de teste. Depois de flashear uma unidade TX/RX com a branch `master`, entre no modo de atualização WiFi, e acesse `http://10.0.0.1/cw.html` que deve parecer com a figura abaixo:

<figure markdown>
![Uma página WebUI para modo de teste de onda contínua](https://user-images.githubusercontent.com/512740/185773219-9e2488d1-f889-4b93-b616-5060e1a14020.png){ width=90% }
</figure>

Ao clicar no botão `START CONTINUOUS WAVE`, a unidade vai gerar uma onda contínua a 2440 MHz. Ao medir a frequência de output com um analisador de espectro (ex., HackRF SDR), você pode determinar como o XO desvia da frequência de referência (2440 MHz). Dentro de 20 ppm (=~50 kHz) de erro absoluto sobre toda a temperatura de operação de trabalho (de -20 a 85 graus C) é esperado para uma unidade boa. Até 40 ppm de erro (=~100 kHz) é aceitável.

Cuidado: não use o modo Onda Contínua por períodos mais longos de tempo para evitar aquecimento excessivo da unidade de RF.

### Medindo Erro Relativo de XO entre um Par TX-RX {#measuring-relative-xo-error-between-a-tx-rx-pair}

Você vai precisar usar o "Manual mode" no configurador para habilitar um modo de debug especial. Adicionalmente a esta flag de modo de debug, você deve adicionar quaisquer outros user defines de que precisar para conectar seu TX/RX (verifique a [seção de user defines](https://www.expresslrs.org/3.0/software/user-defines/)).

Por exemplo, isto pode parecer com isto (o que é seguro apenas copiar-e-colar em geral):

<figure markdown>
![configurator manual_mode com freq_correction](https://user-images.githubusercontent.com/12195507/186746505-208589a7-9aae-479f-99c8-014d0514cdf7.png)
<figcaption>Modo Manual do Configurator</figcaption>
</figure>

```
-DMY_BINDING_PHRASE="frequency_test"
-DRegulatory_Domain_ISM_2400
-DLOCK_ON_FIRST_CONNECTION
-DUART_INVERTED
-DAUTO_WIFI_ON_INTERVAL=60
-DDEBUG_FREQ_CORRECTION
```

#### Procedimento {#procedure}

 - Usando o configurador e user defines, inclua o define `-DDEBUG_FREQ_CORRECTION` para os builds de **TANTO TX QUANTO RX** de qualquer versão do ELRS passada da v3.0.0 (i.e. V3.0.0 RC2)
 - Depois de carregar o novo firmware em ambos TX e RX, vá até a tela de telemetria nas configurações do seu modelo no lado do TX. Anote o valor "RSNR". Esta é a diferença relativa entre os clocks do seu TX e RX.
 - *Quanto mais perto deste valor estiver de 0, melhor!*. Negativo significa que o clock do RX é mais lento que o TX, e positivo significa que ele é mais rápido.
 - +/- 20 ticks (~30 kHz de offset) é quase perfeito. +/-60 ticks (~95 kHz) ainda provavelmente vai estar completamente bom, embora não ideal. +/-70 ticks e além é marginal e pode estar bom, mas você deve ter cuidado.
 - O par TX-RX pode se comunicar até cerca de 110 ticks (~170 kHz). Porém, porque você vai querer alguma margem de segurança, NÃO USE as engrenagens com +/-90 ticks de erro.

#### Medindo Ticks {#measuring-ticks}

O valor de tick que apareceu no campo RSNR é um valor escalado do offset de frequência, e aqui está a fórmula de conversão:

> $Freq_{kHz} = Tick \times 1.575$

Por exemplo, se você obteve o valor de tick de 30, o offset de frequência entre o seu TX e RX é $30 \times 1.575 = +47.25_{kHz}$, e isto significa que o seu receptor está gerando frequência 47.25 kHz mais alta do que o seu TX.

#### Medindo Erro Absoluto {#measuring-absolute-error}

Quando uma unidade no par medido usa TCXO com boa tolerância de erro (desejavelmente <1 ppm) como fonte de clock do SX1280, os ticks medidos vão representar o erro absoluto da unidade contraparte.

## Amostras de Medição de Erro TX/RX ELRS {#elrs-txrx-error-measurement-samples}

Nós medimos o desvio de frequência de módulos RX de vários fabricantes e amostras, usando o método absoluto mencionado acima. No gráfico, 0 é a frequência de referência, e a quantidade de desvio de frequência é mostrada como as barras. Mais perto de zero é melhor. Mais de 200 kHz de desvio é considerado *fora de tolerância*.  
Por favor note que eles são apenas algumas amostras adquiridas pelos devs, que podem não representar todos os lotes do produto.

<figure markdown>
![Um gráfico de barras de erros de frequência de vários módulos TX e RX](https://user-images.githubusercontent.com/12195507/163925580-58e2366f-e2ff-4cf5-aa56-9feb324f1086.png)
</figure>

Há alguns pontos interessantes no gráfico.

1 As três amostras da JHEMCU desviaram significativamente mais que outros fabricantes. Um módulo TX na frequência de referência não vai fazer bind ao `JHEMCU #3 (barras amarelas)`. Também, um módulo TX com um leve desvio de frequência positivo não vai fazer bind ao `JHEMCU #1 e #2` também.
2 A temperatura ambiente muda a frequência de operação de um módulo. No gráfico, `Jumper Aion RX (barras azuis)` e `JHEMCU #3 (barras amarelas)` foram resfriadas e aquecidas, e suas frequências de operação mudaram em torno de +- 50 kHz.
3 Alguns fabricantes adicionaram capacitores de carga extras ao XO, o que baixou suas frequências de operação. Neste gráfico, os módulos Matek (barras rosa e verde) e Jumper (barras azuis) foram enviados com os caps de carga extras. Removê-los deslocou a frequência para o lado mais alto.
4 Os erros de frequência gerais tendem a se deslocar para o lado negativo. Isto pode ser causado pelo uso de XO projetado para carga de 8pF, enquanto a capacitância de carga interna do SX1280 é 10 pF.

Para concluir, o erro de frequência do XO é ineliminável. Porém, um design de circuito cuidadoso e peças de boa qualidade podem controlar o erro dentro da quantidade tolerável.

Só para notar, nós tivemos alguns casos de incompatibilidade como segue:

 * As unidades SP24S e EP24S da **JHEMCU** (que são rebadgeadas e vendidas como **Flywoo, HiYounger** também) têm reportado frequentemente não conseguir fazer bind. (Suas unidades testadas aqui também são ruins)
 * Alguns casos foram reportados de unidades **Matek R24-D, R24-S**, e **Jumper Aion RX Mini** que não conseguiam fazer bind com alguns TXes (ex., HappyModel ES24TX Pro). Remover os caps adicionais ao redor do XO de 52 MHz resolveu o problema.

<figure markdown>
![A posição de dois caps a serem removidos](https://user-images.githubusercontent.com/45789971/148380518-4cf323d7-7741-4081-83c8-5e438a97b62d.png)
<figcaption>Caps a serem removidos</figcaption>
![jumper_aion_caps](https://user-images.githubusercontent.com/12195507/157823663-4f2f8982-0b6d-4626-b4c6-15ba4c24ffed.png)
<figcaption>Caps do Jumper Aion</figcaption>
![flywoo_caps](../assets/images/SimoneFrascarelli.jpg){ width=40% }
<figcaption>Caps do Flywoo</figcaption>
</figure>

### Vídeo Como-Fazer {#how-to-video}

Você também pode seguir o vídeo abaixo que ajuda a corrigir o Erro de Frequência de RX ELRS removendo caps extras.

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/gLLw2dC4Vt8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## Reconhecimento {#acknowledgment}

A documentação do erro de Oscilador de Cristal não teria sido possível sem o trabalho e o enorme esforço de [@SunjunKim](https://github.com/SunjunKim)
