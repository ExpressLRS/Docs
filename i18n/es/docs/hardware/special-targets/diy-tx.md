---
template: main.html
description: Construir módulos transmisores ExpressLRS personalizados basados en ESP para bahías JR y lite.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Hardware personalizado {#custom-hardware}

Posiblemente uno de los mayores beneficios de usar `ExpressLRS` es ¡el hardware personalizado!

- 📶 [TX ESP personalizado de 2.4 GHz](#custom-esp-24-ghz-tx-for-jr-module-bay)
- 📡 [TX ESP Super Slim personalizado de 2.4 GHz](#custom-super-slim-esp-24-ghz-tx-for-lite-module-bay)
- ⚡ [TX personalizado de 900 MHz](#custom-900-mhz-tx-not-built-anymore)

### TX ESP personalizado de 2.4 GHz (para bahía de módulo JR) {#custom-esp-24-ghz-tx-for-jr-module-bay}

Toda la información sobre este tema se puede encontrar [aquí](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280)

<figure markdown>
![custom tx](../../assets/images/diytx0.jpg){ width=50% }
</figure>

### TX ESP Super Slim personalizado de 2.4 GHz (para bahía de módulo lite) {#custom-super-slim-esp-24-ghz-tx-for-lite-module-bay}

El super slim es una evolución del slim. Usa el mismo hardware base que el de tamaño JR. Tiene el mismo tamaño que un R9M Lite, y encaja en todos los mandos con una bahía de módulo lite como el X-Lite, X9 Lite, y Tango 2 (con el adaptador apropiado). El resto de la información se puede encontrar [aquí](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim)

<figure markdown>
![custom tx slim](../../assets/images/diytx1.jpg){ width=50% }
</figure>

### TX personalizado de 900 MHz (ya no se construye) {#custom-900-mhz-tx-not-built-anymore}

Al principio, los transmisores de 900 MHz a veces se construían DIY. Hoy en día no. Si tienes uno, la potencia de salida máxima está por defecto en 100mW, pero con `UNLOCK_HIGHER_POWER`, eso puede incrementarse a 250mW.

## Guía del firmware para el hardware personalizado {#custom-hardwares-firmware-guide}

[PlatformIO](https://platformio.org/) es un prerrequisito para desarrollar hardware personalizado.

Los pinouts de hardware para ExpressLRS se mantienen en [ExpressLRS/targets](https://github.com/ExpressLRS/targets/). Clona este repo dentro de `src/` de tu repo [`ExpressLRS/ExpressLRS`](https://github.com/ExpressLRS/ExpressLRS) - o, si ejecutas un build, esto pasará automáticamente.

En los directorios `RX` y `TX`, puedes encontrar los pinouts y configuración para diferentes layouts almacenados como archivos JSON.

Dentro de [`targets.json`](https://github.com/ExpressLRS/targets/blob/master/targets.json), están listados todos los posibles targets de build para ExpressLRS.

Para acceder a la configuración de tu target, debes añadir una nueva entrada al archivo `targets.json` - imita el más cercano existente y cambia los valores para que coincidan con tu hardware. Es crítico que el campo `firmware` coincida con tu procesador.

![](../../assets/images/targetsFirmwareSelection.png)

Selecciona el target de build coincidente desde PlatformIO:

![](../../assets/images/platformioSetEnv.png)

Después de que ejecutes un build, deberías encontrarte con un selector de configuración de hardware y tu nueva configuración!

![](../../assets/images/UnifiedConfigurationSelector.png)
