---
template: main.html
description: O TeamRacing permite a seleção entre múltiplos modelos conectados, fazendo failsafe de todos os modelos não selecionados.
---

<img src="https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png">

## O que é Team Racing? {#what-is-team-racing}

Team Racing é um recurso de receptor que permite que múltiplos modelos sejam conectados a um transmissor ao mesmo tempo. Cada modelo é atribuído a uma posição de switch diferente e vai selecionar aquele modelo para controlar. Qualquer modelo não selecionado está em failsafe e vai ter a sua telemetria desabilitada.

O propósito da seleção de receptor é permitir que um modelo caído (que está fisicamente inalcançável no meio da corrida) seja desativado e permita que o piloto assuma o controle de outro modelo usando o mesmo controlador. Em uma configuração padrão, se o piloto plugasse um novo modelo e armasse, ambos os modelos iriam responder e armars, o que é incrivelmente indesejável. Isto seria usado em um evento de Team Race como o MultiGP Mayhem.

### Definição Formal {#formal-definition}

Team Racing é definido neste contexto como:

* 0 ou 1 transmissores ativos com uma frase de bind distinta. "Um piloto operando o seu transmissor"
* Múltiplos receptores em bind à frase de bind daquele transmissor, todos alimentados ao mesmo tempo.
* O piloto tem a habilidade de direcionar qual receptor está atualmente "ativo", incluindo:
  * Enviar dados de canais e informações de LinkStats à controladora de voo
  * Transmitir telemetria ao TX
  * Atualizar posições de servo

### Team Racing NÃO faz {#team-racing-does-not}

* Permitir que múltiplos pilotos (mais de 1 transmissor ativo) controlem um modelo. Há apenas uma frase de bind e a regra do ExpressLRS é um transmissor ativo por frase de bind.
* Suportar packet rates / switch modes diferentes por modelo. Todos os modelos usam os mesmos parâmetros de pacote.
* Incentivar pilotos a terem múltiplos modelos ativos voando de uma vez, ex.: lançando um modelo e colocando-o em autopilot, então mudando para um segundo modelo para persegui-lo efetivamente fazendo failsafe do primeiro via switch TeamRace.
* Ajustar as configurações de potência do VTX ao comutar.

## Configuração {#setup}

Dois parâmetros de configuração estão presentes no Lua do Recebedor (ExpressLRS Lua -> Other Devices -> (selecione o item do receptor) -> Team Race). Veja o [script Lua do ExpressLRS](../quick-start/transmitters/lua-howto.md#team-race)

* Channel - O canal que é verificado para determinar o modelo atualmente selecionado.
* Position - Qual posição do Canal TeamRace ativa este modelo.

Nenhuma configuração de controladora de voo é necessária. A seleção de receptor é completamente transparente para a controladora de voo -- os canais vão parar de atualizar e ele deve fazer failsafe como de costume. **NOTA** Os servos vão esperar 1s antes de comutar para as posições de failsafe, o que pode ser mais longo do que o normal (o LQ caindo para 0 é geralmente mais rápido que o timeout rígido de 1s).

Team Racing funciona no modo de switch Hybrid e Wide, bem como em modos de pacote FullRes. Quando o receptor está em um modo de TeamRace Mismatch, o LED vai mostrar o padrão de piscagem / cor de "Model Mismatch". O Lua não vai mostrar Model Mismatch, já que a telemetria vai estar desabilitada.

## Controle de VTX {#vtx-control}

Nenhum VTX Admin / Control é executado ao desmarcar um modelo neste momento, devido à variedade de jeitos que um usuário pode configurar o seu VTX para entrar no Pit Mode: Pit Switch do VTX Admin do ExpressLRS, switch de modo PitMode do Betaflight, ou corte de energia USER1/USER2/pinio_box. O usuário ainda deve configurar o seu método para desabilitar o VTX desmarcado usando o canal Team Race. Para output serial no modo CRSF, o ExpressLRS garante que pelo menos um pacote com a posição de canal desmarcado adequada será enviado à controladora de voo para lidar com isto.
