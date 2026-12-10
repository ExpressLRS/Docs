---
template: main.html
description: O ExpressLRS Gemini é um Sistema de Canal Duplo 2.4GHz e/ou 900MHz.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## O que é o Gemini? {#what-is-gemini}

Gemini é um modo de transmissão de canal duplo 2.4GHz e/ou 900MHz (e potencialmente outras frequências de banda baixa) que aproveita hardware de verdadeira diversidade para maximizar o LQ.

Há Gemini de banda única; que usa hardware de diversidade para transmitir em múltiplos canais dentro da mesma banda (2.4GHz ou 900MHz), e há também o Gemini Xrossband (Crossband; ou seja, banda dupla) que é capaz de transmitir nas bandas de 2.4GHz e 900MHz simultaneamente usando dois transceptores LR1121.

No Modo Gemini de banda única, um Módulo TX transmite simultaneamente um pacote em duas frequências 40MHz separadas para usuários de 2.4GHz e ~10MHz separadas para usuários de 900MHz. A separação de pacote usada é metade do domínio de frequência selecionado e vai variar um pouco.

No Modo GemX de banda dupla (ex.: X150 ou X100 Full Res), um Módulo TX transmite um pacote em SubGHz (900MHz) via Antena 1 e em 2.4GHz via Antena 2.  

Um Recebedor de verdadeira diversidade é usado para receber ambos os pacotes simultaneamente.

Transmitir em 2 frequências separadas fornece melhor evitação e/ou mitigação de interferência, de forma similar à forma como o DVDA faz enviando pacotes repetidos sequencialmente em frequências diferentes. Isto significa que o Recebedor tem uma chance aumentada de receber o pacote. Isto resulta em um LQ muito mais alto e estável.

## Configuração {#setup}

**Via Lua, defina os Modos de Antena do seu TX E RX para Gemini.**

Use o [Model Config Matching](model-config-match.md) para definir o modo de antena correto baseado no Model ativo no rádio.
ex.: use o Model 5 para receptores de antena única, o Model 6 para receptores com capacidade Gemini.

## Vídeo Introdutório e Testes {#introductory-video-and-testing}

<figure markdown>
<iframe width="640" height="390" src="https://www.youtube.com/embed/VcC50cX3a7E?si=qao7AO_M5Ykbn2jI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</figure>

## E Quanto a Usar o Gemini com DVDA? {#what-about-using-gemini-with-dvda}

Gemini dobra a redundância dos modos DVDA.  Por exemplo, D500 envia 2 pacotes repetidos em 2 frequências diferentes. Ao usar D500 com um TX Gemini você agora terá 4 pacotes enviados em 4 frequências diferentes.

Ao usar D250 que envia 4 pacotes repetidos em 3 frequências.  Com Gemini você agora terá 8 pacotes repetidos em 6 frequências diferentes.

## Quais São os Benefícios? {#what-are-the-benefits}

### Freestylers {#freestylers}

Voando em ambientes urbanos com muito ruído de RF? Gemini vai ajudar a desviar a interferência e manter um link forte.

### Pilotos de Corrida {#racers}

Voando em eventos com 6 a 8 racers no ar, além de quantos handsets sabem quantos ligados nas pits, pode fazer o seu precioso link levar um tombo.  Gemini é uma escolha óbvia para estes ambientes quando cada pacote conta.

### Amantes de Telemetria {#lovers-of-telemetry}

Um TX Gemini tem a vantagem de não apenas enviar pacotes simultâneos, mas também receber pacotes simultâneos.  Ou quando usado no modo de antena única (ou modo de switch), ambas as antenas vão escutar pelo mesmo pacote TLM, da mesma forma que um RX de diversidade escuta por pacotes RC. Então o seu link TLM se torna mais forte com menos pacotes perdidos, mesmo quando não usado no modo Gemini e com receptores de antena única.

### Usuários de AirPort e MAVLink {#airport-and-mavlink-users}

Para links de dados, um único pacote perdido pode significar mais de 1 pacote perdido. Se um único pacote é perdido, isto significa que o resto dos dados que foram recebidos para aquele pacote MAVLink agora está desperdiçado. Como o pacote MAVLink pode ter sido dividido em múltiplos pacotes OTA e não estará completo. O único pacote perdido pode se transformar em 10 pacotes perdidos. Gemini vai ajudar a garantir que você obtenha a maior taxa de pacote MAVLink possível!

### Gemini vai Aumentar o Meu Alcance? {#will-gemini-increase-my-range}

Não. A sensibilidade de pacote permanece a mesma para o Modo RF (ou Packet Rate) usado.  Gemini vai ajudar a manter um LQ mais alto até o ponto de failsafe.  Contudo, o failsafe ainda vai acontecer aproximadamente na mesma distância, ex.: a lua.

## Comparação com Outros Modos de Antena {#comparison-with-other-antenna-modes}

<figure markdown>
![Info Gemini](../assets/images/gemini-sunjun.png)
</figure>

## Gemini Xrossband {#gemini-xrossband}

O Gemini Xrossband ou GemX é capaz de transmitir nas bandas de 2.4GHz e 900MHz simultaneamente. Ele está disponível para dispositivos ExpressLRS com 2 chipsets de RF LR1121. Nos modos X (X100 Full Res ou X150), um circuito de RF (tipicamente designado como Antena 1) opera em SubGHz (principalmente 900MHz) e o outro (tipicamente designado como Antena 2) opera em 2.4GHz. Nos modos X, a opção Antenna Mode vai estar travada em `Gemini` já que você precisa de ambos os caminhos de RF funcionando simultaneamente.  

Um receptor com capacidade GemX será necessário para este modo, e qualquer receptor de banda única não vai obter um sync.

## Há Comutação de Antena com o Gemini? A Antena 1 do Recebedor pode falar com a Antena 2 do TX se eles estiverem na mesma polarização durante um voo? {#is-there-antenna-switching-with-gemini-can-antenna-1-of-receiver-talk-with-antenna-2-of-tx-if-they-are-in-the-same-polarization-during-a-flight}

Sim, há comutação de antena.

## O Que Acontece se Eu Usar um TX Gemini, no Modo Gemini, com um Recebedor de Antena Única? {#what-happens-if-i-use-a-gemini-tx-in-gemini-mode-with-a-single-antenna-receiver}

O TX Gemini vai funcionar como projetado, no Modo Gemini. O Recebedor só vai obter o sinal do TX com o qual ele sincronizou. O outro TX ainda vai transmitir inutilmente na outra frequência.

No ExpressLRS 4.0, isto é gerenciado automaticamente pelo Módulo TX, mudando o modo dependendo do Recebedor em sync.

## O Que Acontece se Eu Usar um TX Gemini, no Modo Gemini, com Recebedores de Diversidade sem Capacidade Gemini? {#what-happens-if-i-use-a-gemini-tx-in-gemini-mode-with-gemini-incapable-diversity-receivers}

Como acima, com as antenas do Recebedor obtendo sync apenas de um TX. Recomendamos definir o TX para Modos não-Gemini.

## Como um RX Gemini se Comporta quando Pareado com um TX não-Gemini? {#how-does-a-gemini-rx-behave-when-paired-with-a-non-gemini-tx}

O Recebedor ainda vai escutar em ambas as Antenas, mas só vai obter sync em uma. Ambos os RX vão enviar Telemetria, mas apenas uma delas vai ser usada.
