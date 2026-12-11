---
template: main.html
description: A Backpack do ExpressLRS abre novas possibilidades, como ajuste hands-off dos seus Óculos FPV.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## O que é uma Backpack? {#what-is-a-backpack}

Uma Backpack é um dispositivo adicional que facilita a comunicação sem fio entre um módulo ExpressLRS e outro dispositivo (ex.: um Receptor de Vídeo nos seus óculos) usando o protocolo ESPnow.

<figure markdown>
![Comms da Backpack](https://github.com/ExpressLRS/Backpack/raw/master/img/flow-diagram-backpack.jpg)
<figcaption>Comunicação entre um módulo ExpressLRS e um Receptor de Vídeo</figcaption>
</figure>

## Cenário de Uso {#usage-scenario}

Você está se preparando para voar com outros, e o seu canal de vídeo favorito já está em uso. Você é pedido para usar R2 porque é o livre. Usando o [script Lua do ExpressLRS](../../quick-start/transmitters/lua-howto.md#vtx-administrator), você muda a configuração para R2 (isto enquanto a sua aeronave ainda está desligada). Você liga os seus óculos equipados com uma VRX Backpack. Então pluga a sua aeronave. Com o estabelecimento da conexão, o VTX e o VRX são automaticamente definidos para R2. Você agora está pronto para voar. Sem mexer em canais no OSD ou nos seus óculos.

### OK, Eu Comprei. Do Que Eu Preciso Para Fazer Isto Funcionar? {#okay-im-sold-what-do-i-need-to-get-this-working}

Você já tem a maioria do hardware necessário. A maioria dos módulos ExpressLRS baseados em ESP vem com a TX Backpack. Para a VRX Backpack, você pode reutilizar qualquer receptor ExpressLRS baseado em ESP (recomendados são os receptores EP1/EP2 pois eles têm pads de boot, em vez de botões de boot), ou para uma rota DIY completa, você vai precisar de um módulo ESP-01F.

Uma VRX Backpack pronta também apareceu da Happymodel: a [EP82](https://www.happymodel.cn/index.php/2021/11/10/ep82-vrx-backpack-module-for-control-rapidfire-vrx-with-elrs-tx-module/)

Veja as tabelas abaixo para uma lista parcial de dispositivos suportados:

!!! info "Requisito de Backpack"
    Todos os novos lançamentos TX do ExpressLRS após 10 de outubro de 2023 requerem uma TX backpack integrada no hardware.

    A lista abaixo não é definitiva nem exaustiva.  

### Targets de TX-Backpack Suportados {#supported-tx-backpack-targets}

| Módulo TX    | Suporte |
| ---------------------- | ---------------- |
| Happymodel ES24TX Pro | ✔️ Completamente suportado  |
| Happymodel ES24TX  | ✔️ Completamente suportado  |
| Happymodel Slim Pro  | ✔️ Completamente suportado  |
| Happymodel Slim Ironman | ✔️ Completamente suportado  |
| Happymodel Slim T-Lite| ✔️ Completamente suportado  |
| Happymodel ES900TX  | ✔️ Completamente suportado  |
| Happymodel ES915TX (versão STM32)  | ❌ Não compatível  |
| FrSky R9M | ✔️ Suportado com a adição de um ESP8285 |
| FrSky R9 (todos os outros)  | ❌ Não compatível  |
| NamimnoRC Flash (versão STM32)  | ✔️ Completamente suportado |
| NamimnoRC Flash OLED(versão ESP)  | ✔️ Completamente suportado |
| NamimnoRC Voyager (versão STM32)  | ✔️ Completamente suportado |
| NamimnoRC Voyager OLED(versão ESP)  | ✔️ Completamente suportado |
| Axis Flying THOR  | ✔️ Completamente suportado |
| HGLRC Hermes | ❌ Não compatível  |
| BETAFPV 2.4 Micro TX 1W | ✔️ Completamente suportado  |
| BETAFPV 2.4 Micro TX 500mW | ❌ Não compatível  |
| BETAFPV 900 Micro TX | ❌ Não compatível  |
| RadioMaster Zorro  | ✔️ Completamente suportado |
| RadioMaster Pocket  | ✔️ Completamente suportado |
| Jumper Aion T-Pro Internal | ❌ Não compatível  |
| Jumper Aion Nano | ❌ Não compatível  |
| Vantac Lite | ❌ Não compatível  |
| ImmersionRC Ghost TX | ❌ Não compatível  |
| QuadKopters 2.4 TX | ❌ Não compatível  |
| SIYI FM30 | ❌ Não compatível  |
| DIY TX  | ✔️ Completamente suportado com a adição de um ESP8285  |

!!! info "Backpacks Receptoras"
    TODOS os Receptores ExpressLRS baseados em ESP podem ser convertidos em Backpacks Receptoras.

    A lista abaixo não é definitiva nem exaustiva.

### Targets de VRX-Backpack Suportados {#supported-vrx-backpack-targets}

| Target de Backpack | Compatibilidade | Testado?|
| ---------------------- | ---------------- | ---------------- |
| Happymodel EP1/EP2 | ✔️ Compatível | Sim |
| Happymodel ES900RX | ✔️ Compatível | Sim |
| Happymodel EP82 | ✔️ Compatível | Sim |
| BETAFPV Nano 2.4 | ✔️ Compatível | Não |
| Flywoo EL24E | ✔️ Compatível | Não |
| Flywoo EL24P | ✔️ Compatível | Não |
| Ghost ATTO | ❌ Não compatível | N/A |
| HappyModel PP | ❌ Não compatível | N/A |
| HGLRC 2400RX | ✔️ Compatível | Não |
| JHEMCU / HiYOUNGER EP24S | ✔️ Compatível | Não |
| JHEMCU / HiYOUNGER SP24S | ✔️ Compatível | Não |
| JHEMCU / HiYOUNGER RX24T | ❓ Indefinido | Não |
| Matek R24-S | ✔️ Compatível | Não |
| Matek R24-D | ✔️ Compatível | Não |
| Jumper Aion RX | ✔️ Compatível | Não |
| Vantac 2.4GHz RX | ✔️ Compatível | Não |
| Namimno Flash (ESP) | ✔️ Compatível | Não |
| QuadKopters Nano | ✔️ Compatível | Não |
| SIYI FR Mini | ❌ Não compatível | N/A |

### Receptores de Vídeo Atualmente Suportados incluem: {#video-receivers-currently-supported-include}

| Módulo VRX    | Suporte |
| ---------------------- | ---------------- |
| ImmersionRC Rapidfire  | ✔️ Completamente suportado (Versões 1.2.5 do firmware rapidFIRE e posteriores)  |
| SkyZone SteadyView | ✔️ Completamente suportado  |
| TBS Fusion  | ✔️ Completamente suportado (FTDI necessário)  |
| Módulo RX5808 Genérico (alguns)  | ✔️ Completamente suportado  |
| FENIX Module  | ✔️ Fully supported  |
| HDZero VRX4  | ✔️ Fully supported  |
| HDZero Goggles (embarcado, nenhum mod requerido)  | ✔️ Completamente suportado  |

## Estou Pronto para Prosseguir. O Que Faço em Seguida? {#im-ready-to-proceed-what-do-i-do-next}

Se o seu módulo TX já está equipado com uma TX backpack (veja a lista acima), o seu próximo passo é atualizar o firmware da backpack. Prossiga para a [página de Configuração da TX Backpack](backpack-tx-setup.md) para mais detalhes.

Se você estiver usando um módulo TX DIY e quiser adicionar uma backpack a ele, prossiga para a [Wiki da Backpack](https://github.com/ExpressLRS/Backpack/wiki).

Para a VRX Backpack, você vai precisar primeiro atualizar o firmware no dispositivo ESP. O firmware vai depender altamente de qual módulo VRX você vai usá-lo. Prossiga para a [página de Configuração da VRX Backpack](backpack-vrx-setup.md) para mais info.

## Uso da Backpack {#backpack-usage}

### Códigos de Estado do LED {#led-status-codes}

* Firme - A backpack está ligada e pronta para receber pacotes.
* Piscagem Contínua Rápida - O Modo WiFi está ativo, e ou o Access Point está pronto para conexão ou a Backpack conectou à sua Rede WiFi Local (0.2.0; SSID e Senha da Rede Doméstica foram definidos).
* Piscada Dupla, Pausa - A Backpack está no Modo de Binding. Usando o Script Lua do ExpressLRS, pressione `Bind`, e a TX Backpack deve fazer bind com a VRX Backpack.

### Operação do Botão (Se Presente) {#button-operation-if-present}

* Pressionar e Segurar o botão durante o Power Up coloca o dispositivo no modo Bootloader. Daqui, você pode flashear o firmware via UART usando um dongle FTDI (Ponte USB para UART). O LED no dispositivo Backpack estará FIRME quando neste modo.
* Uma Única Pressão durante o modo Normal ou de Binding vai colocar o dispositivo no Modo WiFi.
* Uma Única Pressão durante o Modo WiFi vai colocar o dispositivo de volta no Modo Normal.

### Binding {#binding}

Assim como qualquer dispositivo ExpressLRS, você pode definir uma **frase de bind** para tanto a TX Backpack quanto a VRX Backpack para que elas façam bind automaticamente entre si durante o power up. Esta frase de bind pode ser a mesma que você usou nos seus outros dispositivos ExpressLRS ou pode ser completamente diferente. O conceito é o mesmo.

Caso você escolha fazer bind manualmente, o procedimento é o seguinte:

1. Tenha certeza de que você não flasheou o firmware do VRX com uma frase de bind.
2. Faça um Power Cycle na VRX Backpack 3 vezes a cada ~30s. Este intervalo dá tempo suficiente para os seus óculos e o módulo VRX ligarem e desligarem mais graciosamente. Se a sua VRX Backpack tem um botão, ele também pode ser usado para fazer power cycle do dispositivo alternando entre o Modo WiFi e o modo Normal 3x (já que o modo WiFi reinicia o dispositivo).
3. O LED na Backpack agora deve piscar duas vezes seguido de uma breve pausa, então repete, indicando que ele está no Modo de Binding.
4. Usando o script Lua do ExpressLRS, navegue até a opção `Bind`. Pressione-a uma vez, e o LED em ambas as Backpacks deve piscar uma vez e ficar FIRME daí em diante.
5. As suas Backpacks agora estão em bind e conectadas, e você agora pode usar o **VTX Administrator** no script Lua do ExpressLRS para sincronizar os seus módulos VTX e VRX.

### Timeouts {#timeouts}

Quando no Modo de Binding (Piscada Dupla & Pausa) e nenhum pacote de Bind foi recebido dentro de 120s, a VRX Backpack vai mudar para o Modo WiFi. Isto fornece aos usuários um meio de entrar no Modo WiFi quando a sua VRX Backpack não tem um Botão.
