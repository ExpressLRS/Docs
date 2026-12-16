---
template: main.html
description: Se você está tendo problemas com o seu FrSky X9D ou QX7 enquanto usa o ExpressLRS, dê uma olhada nesta página!
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

Por um bom tempo tivemos a impressão de que o rádio X9D(+) funcionava bem com as taxas de baud altas que o ExpressLRS necesita. Porém, alguns usuários reportam que não está funcionando como deveria com o ExpressLRS. Por exemplo:

- O script Lua do ExpressLRS só mostra `Loading...`
- O script Lua do ExpressLRS mostra comportamento instável, especialmente nas packet rates mais altas, mostrando valores diferentes de `0/[SELECTED PACKET RATE]`
- Notificação Constante de Telemetria Perdida/Telemetria Recuperada.

## Problema Potencial {#potential-problem}

É possível que o rádio X9D(+) também sofra de um circuito inversor lento que atrapalha os sinais de UART de 400000 baud.

Como você pode saber, para o Taranis QX7(S) você pode fazer o [Crossfire inverter mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/) ou selecionar uma taxa de baud mais baixa no menu Hardware (Página 6/7) do OpenTX para corrigir o problema.

## Solução de Problemas {#troubleshoot}

Bem, o veredito final ainda não saiu, mas o seguinte pode ajudar a resolver o problema:

- Faça um mod de hardware também no seu X9D(+) como você pode ler tudo sobre aqui no [PR# 59](https://github.com/EdgeTX/edgetx/pull/59) para EdgeTX. **Isto requer mudar o resistor de 10k `R82` para um resistor de 1k**.
- Baixe um firmware OneBit_Status usando [esta versão do OpenTX](https://heatermeter.com/dl/elrs/), baseado em OpenTX(2.3.12 ou 2.3.14) e habilite o Sample Mode `ONEBIT` (System Menu -> Hardware). O One Bit Sample Mode também está disponível no EdgeTX.

<figure markdown>
![Modo de amostragem normal](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/SampleMode_Normal.jpg){ width=45% }
<figcaption>Modo de amostragem: Normal</figcaption>
![Modo de amostragem One-Bit](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/SampleMode_OneBit.jpg){ width=45% }
<figcaption>Modo de amostragem: OneBit</figcaption>
</figure>

* Selecione `115200 baud` usando a versão do OpenTX acima. (O ExpressLRS vai trancar você fora da packet rate de 500Hz com 2.4GHz, mas qualquer packet rate abaixo disso deve estar estável agora.)

A coisa boa sobre o build do OpenTX acima é que ele também adiciona duas linhas `Sync` adicionais para mostrar o comportamento atual de OpenTX/UART.
Isto vai mostrar no seu Model Setup (Página 2/11) onde você seleciona o tipo de módulo externo (onde você selecionou CRSF para habilitar o ELRS):

<figure markdown>
![Linha Sync](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/Sync.jpg){ width=60% }
</figure>

- A primeira linha `Sync` mostra algo como `L00002R04000u`. `L` e `R` indicam os microssegundos de Lag e Rate.
    - O `L` é quanta compensação o OpenTX está tentando fazer para cravar a rate que você selecionou. (Quanto mais perto de 0, melhor)
    - O `R` é apenas a Packet Rate que você selecionou usando o script Lua do ExpressLRS.
- A segunda linha `Sync` mostra algo como `G11 C00 F00`. Isto significa `G` (pacotes bons), `C` (erro de CRC), `F` (erro de Framing). O objetivo é ter zero erros aqui. (Não esqueça de ligar o seu receptor para que um link seja estabelecido!)

**Se isto ajudou você de alguma forma (boa ou ruim) com o seu rádio X9D(+), nos avise no [discord do ExpressLRS](https://discord.gg/dS6ReFY)!**
