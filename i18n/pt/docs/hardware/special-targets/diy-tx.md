---
template: main.html
description: Construindo módulos transmissores ExpressLRS personalizados baseados em ESP para baias JR e lite.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Hardware Personalizado {#custom-hardware}

Possivelmente um dos maiores benefícios de usar o `ExpressLRS` é hardware personalizado!

- 📶 [TX ESP 2.4 GHz Personalizado](#custom-esp-24-ghz-tx-for-jr-module-bay)
- 📡 [TX ESP 2.4 GHz Super Slim Personalizado](#custom-super-slim-esp-24-ghz-tx-for-lite-module-bay)
- ⚡ [TX 900 MHz Personalizado](#custom-900-mhz-tx-not-built-anymore)

### TX ESP 2.4 GHz Personalizado (para baia de módulo JR) {#custom-esp-24-ghz-tx-for-jr-module-bay}

Toda a info sobre este tópico pode ser encontrada [aqui](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280)

<figure markdown>
![tx personalizado](../../assets/images/diytx0.jpg){ width=50% }
</figure>

### TX ESP 2.4 GHz Super Slim Personalizado (para baia de módulo lite) {#custom-super-slim-esp-24-ghz-tx-for-lite-module-bay}

O super slim é uma evolução do slim. Ele usa o mesmo hardware base que o de tamanho JR. É do mesmo tamanho de um R9M Lite, e cabe em todos os handsets com uma baia de módulo lite como o X-Lite, X9 Lite, e Tango 2 (com o adaptador adequado). O resto da info pode ser encontrado [aqui](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim)

<figure markdown>
![tx personalizado slim](../../assets/images/diytx1.jpg){ width=50% }
</figure>

### TX 900 MHz Personalizado (não construído mais) {#custom-900-mhz-tx-not-built-anymore}

No começo, transmissores de 900 MHz às vezes eram construídos DIY. Hoje em dia não são. Se você tem um, a potência de output máxima é 100mW por padrão, mas com `UNLOCK_HIGHER_POWER`, isto pode ser aumentado para 250mW.

## Guia de Firmware do Hardware Personalizado {#custom-hardwares-firmware-guide}

[PlatformIO](https://platformio.org/) é um pré-requisito para desenvolver hardware personalizado.

Os pinouts de hardware para ExpressLRS são mantidos em [ExpressLRS/targets](https://github.com/ExpressLRS/targets/). Clone este repo dentro de `src/` do seu repo [`ExpressLRS/ExpressLRS`](https://github.com/ExpressLRS/ExpressLRS) - ou, se você executar um build, vai acontecer automaticamente.

Nos diretórios `RX` e `TX`, você pode encontrar os pinouts e configuração para diferentes layouts armazenados como arquivos JSON.

Dentro do [`targets.json`](https://github.com/ExpressLRS/targets/blob/master/targets.json), todos os possíveis targets de build para ExpressLRS estão listados.

Para acessar a configuração do seu target, você deve adicionar uma nova entrada ao arquivo `targets.json` - imite o mais próximo existente e mude os valores para corresponder ao seu hardware. É crítico que o campo `firmware` corresponda ao seu processador.

![](../../assets/images/targetsFirmwareSelection.png)

Selecione o target de build correspondente do PlatformIO:

![](../../assets/images/platformioSetEnv.png)

Depois que você executar um build, você deve ser recebido com um seletor de configuração de hardware e a sua nova configuração!

![](../../assets/images/UnifiedConfigurationSelector.png)
