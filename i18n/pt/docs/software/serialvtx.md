---
template: main.html
description: Controle de VTX Serial
title: Serial VTX
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTA"
    SmartAudio/Tramp são protocolos vagamente definidos com casos extremos, más interpretações e implementações clone malfeitas. O ExpressLRS *não* pretende suportar a vasta maioria dos VTXes. O SmartAudio foi testado em um TBS Unify Pro32 HV, e o Tramp foi testado em um ImmersionRC Tramp HV, e ambos foram testados com o OpenVTX. Pode funcionar em outro hardware, mas não é garantido e mudanças não serão feitas para acomodar implementações quebradas.

!!! note "NOTA"
    O ESP32 é a única plataforma suportada para SmartAudio/Tramp neste momento; os RXes ESP8266 carecem da funcionalidade de UART necessária para fazer isto do jeito certo, e não são suportados.

## Descrição {#description}

O ExpressLRS agora tem suporte para controlar um transmissor de vídeo externo através dos protocolos SmartAudio/Tramp. Esta é uma funcionalidade poderosa para usuários PWM+FPV que não têm uma controladora de voo para gerenciar as suas configurações de VTX.

## Requisitos de Hardware {#hardware-requirements}

Usar controle de VTX serial requer pelo menos um pino TX de UART secundário atribuído no seu receptor baseado em ESP32, como o RadioMaster RP4TD ou o BetaFPV SuperP. Você pode precisar atribuir um pino como Serial TX usando a seção "Other devices" do script Lua, ou usando a [RX Web UI](../quick-start/webui.md) se um ainda não estiver configurado.

## Requisitos de Software {#software-requirements}

Garanta que tanto o seu módulo transmissor quanto o seu receptor estão atualizados com as versões de lançamento mais recentes; siga o [Guia de Atualização de Firmware](../quick-start/getting-started.md) para instruções detalhadas.

A versão mínima para usar este recurso é:
- Firmware do Receptor: `3.5.0`

## Configurando o controle de VTX serial (via Lua) {#setting-up-serial-vtx-control-via-lua}

1. Abra o script LUA do ExpressLRS, role até o final e selecione `Other Devices`, então selecione o seu receptor.

1. Selecione `Output Map`, e atribua um `Output Ch` disponível como `Serial2 TX`.

1. Selecione "BACK" para retornar ao menu principal do RX

1. Selecione `Protocol2` e defina-o para `SmartAudio` ou `Tramp`. Isto configura o RX para outputar SmartAudio ou Tramp no pino selecionado anteriormente.

1. Ligue o `Output Ch` selecionado ao pino SmartAudio ou Tramp do seu transmissor de vídeo

1. Selecione "BACK" para retornar ao menu principal do Lua

1. Você agora pode usar a função [VTX Administrator](../quick-start/transmitters/lua-howto.md#vtx-administrator) do ExpressLRS para controlar o seu VTX

## Detalhes de Implementação {#implementation-details}

O ExpressLRS não pretende suportar controle total de VTX, e especialmente não a funcionalidade de "VTX Table". Para este fim, aqui estão algumas das decisões de implementação que nós tomamos ao suportar SmartAudio/Tramp

### Bandas/Canais {#bandschannels}

Apenas as bandas A/B/E/F/R/L e os canais 1-8 são suportados. Frequências personalizadas, e VTXes não-5.8GHz não funcionam, e não estamos interessados em fazê-los funcionar.

### Bidirecionalidade {#bidirectionality}

Estes protocolos suportam métodos para confirmar as configurações no VTX e atualizá-las no dispositivo controlador (controladora de voo, RX). A nossa implementação é apenas de mão única.

### Níveis de potência do SmartAudio {#smartaudio-power-levels}

O SmartAudio tem 3 maneiras diferentes de especificar um nível de potência: um valor bruto de output DAC, um output de potência em dBm, ou um "power level" começando de 0. Nós escolhemos implementar a terceira opção.

Aqui está o resultado em um Unify Pro32 HV

| VTX Administrator "Pwr Lvl" | Potência de Saída em dBm | Potência de Saída em mW |
|-----------------------------|---------------------|--------------------|
| 1                           | 14                  | 25                 |
| 2                           | 23                  | 200                |
| 3                           | 27                  | 500                |
| 4                           | 29                  | 800                |

### Modo pit do SmartAudio {#smartaudio-pit-mode}

O SmartAudio mais uma vez tem 3 maneiras diferentes de fazer algo: o pit mode pode ser especificado como "in-range", "out-range", **ambos ao mesmo tempo**, e uma flag de rodando ou não (que está documentada ao contrário de como realmente funciona). É difícil determinar o jeito "certo" de entrar/sair do pitmode, e ele nunca se comportou como eu esperava nos testes. YMMV.

### Níveis de potência do Tramp {#tramp-power-levels}

O ImmersionRC Tramp toma uma abordagem completamente diferente para níveis de potência; simplesmente envie a potência de saída que você quer em mW. Infelizmente isto não corresponde à nossa abordagem de "Pwr Lvl" do VTX Administrator, então tivemos que determinar arbitrariamente alguns níveis de potência de saída. O hardware ImmersionRC só vai suportar os primeiros 5; os últimos 3 são opções "YMMV" para outros transmissores de vídeo que suportam o protocolo Tramp.

| VTX Administrator "Pwr Lvl" | Potência de Saída em mW                        |
|-----------------------------|-------------------------------------------|
| 1                           | 10                                        |
| 2                           | 25                                        |
| 3                           | 200                                       |
| 4                           | 400                                       |
| 5                           | 600                                       |
| 6                           | 1000 (não suportado pelo ImmersionRC Tramp) |
| 7                           | 1600 (não suportado pelo ImmersionRC Tramp) |
| 8                           | 3000 (não suportado pelo ImmersionRC Tramp) |