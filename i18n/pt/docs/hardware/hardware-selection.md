---
template: main.html
description: Qual Hardware ExpressLRS (ELRS) comprar? Qual é a diferença entre os Hardwares ExpressLRS?
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

O ExpressLRS tem a sorte de contar com muitas opções de transmissores e receptores disponíveis de uma variedade de fabricantes. Isto suscita a pergunta "qual é o melhor?" Não existe a melhor opção de hardware, apenas a que tem os recursos que você quer, pelo preço que você quer pagar, no tamanho que você precisa. O ExpressLRS não recomenda uma marca ou modelo específico, mas fornece as informações para ajudá-lo a selecionar o hardware ELRS certo para as suas necessidades. A página a seguir lista fabricantes e recursos a ter em mente na sua escolha de hardware.

!!! note Hardware Suportado
    A equipe ExpressLRS (ELRS) trabalha de perto com fabricantes de hardware para revisar e testar dispositivos. Um target específico é adicionado ao ELRS Configurator somente após este processo de validação estar completo.
	
    Se o hardware não está listado no Configurator, ele ou não atendeu aos requisitos do projeto ou o fabricante escolheu não colaborar com o projeto ELRS. Nestes casos, o suporte deve ser buscado diretamente do fabricante.
	
    Conclusão: Sempre verifique o ELRS Configurator para hardware suportado, e considere apoiar fabricantes que contribuem ativamente para o desenvolvimento open-source e o projeto ExpressLRS 💪

## Seleção de Receptor {#receiver-selection}
Esta seção existe para listar algumas funcionalidades comuns de receptores e vai dar alguns exemplos de receptores com estas funcionalidades.

Cada receptor é diferente, mas estas são as coisas recomendadas para procurar ao escolher um:

  * **Whoops / Toothpicks / Aeronaves leves:** O tamanho é provavelmente a funcionalidade mais importante, com um receptor leve e pequeno e uma antena embarcada sendo a melhor escolha.
  * **Quads de Corrida:** O tamanho é novamente o mais importante. Antenas cerâmicas podem ser menos facilmente danificadas, e o alcance reduzido de escondê-las dentro do frame é aceitável devido ao curto alcance de voo. Uma dipolo externa 2.4GHz ainda é bem fácil de encaixar e pode ser escondida para uma pequena melhoria sobre a cerâmica, mas vem com uma chance de Choppage.
  * **Quads de Freestyle:** O tamanho mínimo não é mais uma questão, então receptores de tamanho Nano são a melhor aposta aqui. Um LNA vai lhe dar uma recepção melhor atrás de obstáculos. Antenas externas são uma vantagem também, mas você precisa pesar o quanto a antena estará desobstruída versus ser cortada. A diversidade pode ser de grande benefício em cenários de alcance médio para prevenir que nulos de antena apontem para os transmissores e carbono ou concreto bloqueando uma antena.
  * **Long Range:** Com certeza você precisa de um LNA, uma antena externa, e um PA para estender o alcance de telemetria. Isto não quer dizer que estes são requeridos para long range, 5km é alcançável em um receptor de antena cerâmica sem LNA/PA a 250Hz/100mW com linha de visão clara. A diversidade pode ser útil para quads de alcance mais longo, para prevenir que carbono bloqueie antenas ou nulos de antena apontem para o transmissor em certas orientações de voo. Para aviões sem controladora de voo, receptores PWM vão funcionar muito bem. Para alcance absoluto máximo, 900MHz pode fazer mais mas 2.4GHz ainda pode fazer 50+km.

??? info "Frequência"

    O ExpressLRS oferece tanto sistemas de 2.4GHz quanto 900MHz, com cada um funcionando apenas com receptores e transmissores da mesma frequência. 2.4GHz é a frequência atualmente mais popular dada a sua legalidade, recursos e custo. Links de 2.4GHz oferecem as packet rates mais rápidas permitindo uma sensação mais "travada" ao pilotar e ainda oferecendo quantidades massivas de alcance. 900MHz é a frequência original de long range e ainda pode ser ótima para ambientes com alta poluição de wifi com penetração ligeiramente melhor.

    Para novos usuários, a menos que você planeje voar centenas de quilômetros ou em um ambiente de alto ruído, recomendamos hardware de 2.4GHz como:

      * Happymodel EP Series
      * Radiomaster RP Series
      * NamimnoRC Flash Series

    Se você tem um sistema R9 ou similar, ou planeja voar além de alcances razoáveis, alguns ótimos receptores de 900MHz incluem:

      * BetaFPV Nano900
      * Happymodel ES900RX
      * GEPRC Nano 900MHz

??? info "Tipo de Antena"

    Antenas são de onde as ondas de rádio vêm e vão do receptor. O ExpressLRS oferece muitos tipos diferentes de antena, com dipolos e antenas cerâmicas (veja [Antenas SMD](../hardware/smd-antenna.md)) sendo os tipos mais comuns de antenas de receptor. Em termos de alcance: antena cerâmica < Mini Dipolo (estilo "Minimortal-T") < dipolo com manga < Dipolo de meia onda. Um diagrama das antenas e seus tamanhos para a banda de 2.4GHz é mostrado abaixo:

    <figure markdown>
      ![tipo de antena](../assets/images/hw-selection/antennas.png)
    </figure>

    A menos que notado de outra forma, a maioria dos receptores vai ter um conector U.FL/IPEX que suporta antenas externas. Alguns receptores com antenas cerâmicas são:

      * Happymodel EP2 
      * Radiomaster RP2
      * MatekSys R24-S

??? info "Diversidade"

    A diversidade melhora a recepção comparada a receptores padrão usando múltiplas antenas. Um receptor padrão tem uma única antena, enquanto a diversidade de antena usa duas antenas e um switch para rotear o sinal de uma ou da outra. A verdadeira diversidade vai além usando dois chips de rádio, cada um conectado a uma antena diferente, e escolhendo a que tem a recepção mais forte em qualquer momento dado. Isto fornece um nível de redundância que é particularmente benéfico para voo onde os nulos de antena podem apontar para o piloto (ex.: voo freestyle)

    <figure>
      ![diversidade](../assets/images/hw-selection/diversity.png)
    </figure>

    Alguns receptores com diversidade de antena incluem:
      
      * Radiomaster RP3
      * Namimno Flash Diversity
      * Matek R24-D

    Alguns receptores com verdadeira diversidade incluem:

      * Happymodel EP1 Dual
      * BetaFPV SuperD

??? info "PWM"

    PWM é usado para aeronaves que não têm controladoras de voo e permite controle direto de ESCs e Servos. Veja a página sobre [PWM](../hardware/pwm-receivers.md) para informações mais aprofundadas sobre o uso de PWM.

    Alguns receptores PWM incluem:

      * MatekSys R24-P6
      * Happymodel EPW6
      * Radiomaster ER5A/C

??? info "PA/LNA"

    Um Low Noise Amplifier (LNA) adiciona diretamente ao seu RSSI de entrada. Ganhos típicos estão na casa de +12dBm que serão observados no RSSI como 12dBm mais alto do que teria sido sem o LNA. Isto é porque o LNA amplifica o sinal de entrada vindo da antena antes de ir ao chip de RF, o que aumenta a sensibilidade do receptor incrementando o sinal de entrada. Um LNA também incrementa o ruído pela mesma quantidade, então o limite de sensibilidade provavelmente será mais baixo do que o valor cotado pelo Lua.

    Um Power Amplifier (PA) incrementa a força do sinal de saída e estende o alcance de telemetria de volta ao TX. Sem um PA, o output de potência é limitado pela potência máxima de output do próprio chip de RF (cerca de +13dBm 20mW). Ele funciona do mesmo jeito que aumentar o output de potência no módulo transmissor, porém não é ajustável. O output do receptor pode ser executado em níveis de potência ajustáveis dados os besoin de alcance. A maioria dos PAs é 20dBm/100mW, significando que a potência de transmissão de telemetria pode ser ajustada para 10, 25, 50 ou 100mW.

    Receptores com um PA/LNA vão ter um output de potência de telemetria listado em dBm ou mW

    Alguns receptores com um PA & LNA são os seguintes:
    
      * Radiomaster RP3 (100mW)
      * Skystars Nano SS24D (20dBm)
      * MatekSys R24-D (23dBm)
      * BetaFPV SuperD (20dBm)

??? info "Tamanho"

    O mundo FPV chocou-se quando o ELRS lançou receptores que eram metade do tamanho dos receptores de tamanho "nano", incluindo a antena embarcada, e ainda tinham quilômetros de alcance a 250Hz/100mW. Um receptor pequeno pode caber em lugares apertados, mas lembre-se que esconder a antena cerâmica de um receptor minúsculo fundo dentro de um stack atrás de carbono reduz o seu desempenho, que já foi comprometido pela eliminação de amplificadores para torná-lo tão pequeno. Receptores ELRS maiores recuperam estes amplificadores oferecendo melhor recepção e alcance de telemetria ao custo de tamanho e peso. As classes de tamanho comuns são mostradas abaixo, mas há outros receptores com tamanhos ligeiramente diferentes:

    <figure>
      ![tamanho do receptor](../assets/images/hw-selection/sizes.png)
    </figure>

    Receptores de Tamanho PP (absolutamente menores, alcance mais baixo independentemente das antenas):

      * Happymodel EP/PP
      * Radiomaster RP
      * BetaFPV Lite

    Receptores de Tamanho Nano (tamanho médio, podem ter PA/LNA mas tendem a carecer de alguns recursos):

      * BetaFPV Nano
      * iFlight RX
      * Namimno Flash Diversity RX
      * Axisflying Thor RX
      * Namimno Flash RX

    Receptores Maiores (mais ricos em recursos mas também significativamente maiores)

      * Matek R24-D
      * Radiomaster RP3
      * BetaFPV SuperD

## Seleção de Transmissor {#transmitter-selection}
Esta seção lista algumas funcionalidades comuns de transmissores e alguns exemplos de transmissores com aquelas funcionalidades

Todos têm necessidades diferentes para um transmissor, mas as necessidades principais se resumem a tamanho, alcance e integração.

??? info "Transmissores Embarcados"

    Certos fabricantes fizeram handsets com módulos ELRS embarcados, que oferecem integração mais estreita com ELRS. Estes podem ser atualizados através do handset bem como geralmente via WiFi como é padrão.

    Alguns handsets com ELRS embarcado incluem:

      * RadioMaster TX16S ELRS
      * RadioMaster Zorro ELRS
      * BetaFPV Lite Radio 3 Pro ELRS
      * Jumper T-Pro
      * Jumper T-Lite v2

    Uma exceção notável a esta lista é o iFlight Commando, que, embora incluindo um TX embutido no handset, é simplesmente fiado como um módulo externo, e colocado dentro da carcaça. Ele suporta um módulo externo e notavelmente tem ambas as opções de 868/915MHz e 2.4GHz disponíveis

??? info "Frequência"

    O ExpressLRS oferece tanto sistemas de 2.4GHz quanto 900MHz, com cada um funcionando apenas com receptores e transmissores da mesma frequência. 2.4GHz é a frequência atualmente mais popular dada a sua legalidade, recursos e custo. Links de 2.4GHz oferecem as packet rates mais rápidas permitindo uma sensação mais "travada" ao pilotar e ainda oferecem quantidades massivas de alcance. 900MHz é a frequência original de long range e ainda pode ser ótima para ambientes com alta poluição de wifi com penetração ligeiramente melhor.

    Para novos usuários a menos que você planeje voar centenas de quilômetros ou em um ambiente de alto ruído recomendamos hardware de 2.4GHz como:

      * Axisflying Thor
      * RadioMaster Ranger
      * HappyModel ES24TX Pro
      * Namimno Flash

    Se você quer empurrar os limites do alcance, um sistema de 900MHz pode se adequar às suas necessidades. Alguns transmissores de 900MHz prontos incluem:

      * Namimno Voyager
      * Happymodel ES900TX
      * BetaFPV Micro 915/868MHz

??? info "Tamanho"

    A maioria dos módulos Transmissores ExpressLRS se encaixa em uma de duas classes - Micro e Nano. Há algumas exceções que se encaixam em múltiplas ou têm recursos interessantes que podem fazê-las funcionar melhor para as suas necessidades.
    
    Módulos Micro vão caber na baia JR de um transmissor padrão como um TX16s ou QX7, com alguns exemplos incluindo:

      * RadioMaster Ranger Micro
      * Namimno Flash
      * HappyModel ES24TX
    
    Módulos Nano vão caber em uma baia de módulo lite como aquela em um Zorro, T-Pro ou X-Lite com alguns exemplos incluindo:

      * HappyModel ES24TX Slim Pro
      * RadioMaster Ranger Nano
      * Jumper AION Nano
      * BetaFPV Nano

    Algumas exceções notáveis que podem caber em múltiplas baias de módulo ou muito específicas incluem:

      * HappyModel ES24TX Lite - Encaixa no Jumper T-Lite
      * Axisflying Thor - Tem um sistema de fio para poder plugar em qualquer rádio com output CRSF
      * Radiomaster Ranger - inclui montagens Micro & Nano e fiação para qualquer rádio compatível com CRSF

??? info "Potência"

    A maioria dos Transmissores ELRS tem um teto de potência de 250mW ou 500mW, mas se você precisar ir um pouco mais longe, alguns poucos módulos de 1W existem (veja a [lei do inverso do quadrado](https://en.wikipedia.org/wiki/Inverse-square_law) para info sobre por que 1W não dobra o alcance sobre 500mW), empacotando aquele soco necessário para ir ainda mais longe. Estes transmissores incluem grandes dissipadores de calor, ventiladores e às vezes detecção de temperatura para resfriar os componentes de RF. Alguns destes transmissores de 1W são:

      * HappyModel ES24TX Pro
      * RadioMaster Ranger (Tamanho Completo, Micro e Nano todos são 1W)
      * Axisflying Thor
      * BetaFPV Micro TX 1W
      * RadioMaster Boxer
      * Jumper T-Pro Internal
      * NamimnoRC Flash (modelos OLED e não-OLED ambos)

??? info "Telas"

    Alguns transmissores incluem uma tela pequena que exibe informações úteis e é pareada com um pequeno joystick para mudar rapidamente configurações em movimento. Isto pode ser útil quando pareado com handsets executando firmware que não suporta scripts lua. Os dois tipos principais de telas são TFT e OLED:

    <figure>
      ![telas de tx](../assets/images/hw-selection//screens.png)
    </figure>

    O único transmissor com uma tela TFT no mercado no momento é o Axisflying Thor TX.

    Alguns transmissores com um OLED incluem:

      * Namimno Flash OLED
      * RadioMaster Ranger
      * BetaFPV Micro TX
      * Jumper AION Nano

??? info "Backpack"

    A maioria dos transmissores atuais vai incluir uma [backpack](../hardware/backpack/esp-backpack.md), que habilita comunicação com acessórios como um VRX permitindo integração mais estreita com o transmissor e o drone. Transmissores com uma backpack embarcada incluem:

      * HappyModel ES24TX Pro
      * HappyModel Slim Pro
      * NamimnoRC Flash
      * AxisFlying Thor
      * RadioMaster Zorro
      * BetaFPV Micro TX 1W

??? info "Antenas"

    Além de transmissores integrados ao handset, todos os Módulos TX ELRS suportam muitas antenas, então isto serve como um guia para tipos de antena e conectores.

    Módulos TX ELRS têm dois conectores, que são visualmente similares - SMA e RP-SMA
    <figure>
      ![SMA vs RP-SMA](../assets/images/hw-selection/sma.png)
    </figure>

    Estes conectores montam muitos tipos de antenas que têm diferentes tipos de padrões de radiação. A primeira figura retrata os tipos de antenas comumente vendidos com transmissores:
    <figure>
      ![antena de TX](../assets/images/hw-selection/antenna-tx.png)
    </figure>

    As antenas mais comuns vendidas além de dipolos simples são moxons e dipolos dobrados, que visualmente parecem similares, o que ajuda a distinguir os dois:
    <figure>
      ![moxon vs dipolo de TX](../assets/images/hw-selection/mox-v-dipole-pcb.png)
    </figure>

    Os padrões de radiação de um moxon e de um dipolo dobrado são retratados abaixo em uma vista isotrópica, lateral e superior
    <figure>
      ![padrão de radiação dipolo dobrado](../assets/images/hw-selection/mox-folded-radiation.png)
      ![padrão de radiação lateral dobrado](../assets/images/hw-selection/mox-folded-lateral.png)
      ![padrão de radiação superior dobrado](../assets/images/hw-selection/mox-folded-top.png)
    </figure>   


??? info "Recursos Bling"

    Certos transmissores têm "recursos bling" que são menos importantes do que as outras funcionalidades listadas. Alguns destes incluem LEDS RGB, Sensores de Temperatura e Sensores G.

    [LEDS RGB](../quick-start/led-status.md) são incluídos em muitos TX modernos, e também servem como um indicador de estado útil.

    Sensores de temperatura são úteis para transmissores de potência mais alta, para ligar o ventilador somente quando necessário em vez de executar constantemente enquanto transmite, o que reduz ruído. Atualmente o único transmissor com este recurso é o Axisflying Thor.

    Sensores G/Sensores de Movimento usam um acelerômetro linear de 3 eixos para detectar a orientação do transmissor e também podem usar bump para handoff de [empréstimo de modelo](../software/loan-model.md). Os transmissores que vêm com este recurso são o Axisflying Thor & RadioMaster Ranger
