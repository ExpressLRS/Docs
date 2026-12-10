---
template: main.html
description: Construir receptores ExpressLRS personalizados basados en ESP para 2.4GHz y 900MHz.
---
![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Hardware personalizado {#custom-hardware}

Posiblemente uno de los mayores beneficios de usar `ExpressLRS` es ¡el hardware personalizado!

- 📶 [RX ESP personalizado de 2.4 GHz](#custom-esp-24-ghz-rx)
- 📡 [RX ESP personalizado de 900 MHz](#custom-esp-900-mhz-rx)
- ⚡ [Flasheo de RX basado en ESP](#flashing-custom-rx)

### RX ESP personalizado de 2.4 GHz {#custom-esp-24-ghz-rx}

<figure markdown>
![20x20 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_20x20/v2.0/img/top.PNG){ width=40% }
<figcaption markdown>[20x20 RX](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_20x20)</figcaption>
</figure>

- Huella de 20x20 y usa componentes SMD de tamaño 0805. Los componentes SMD han sido posicionados en la PCB de una manera amigable con el soldador. 🚸

<figure markdown>
![RX Nano](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_Nano/img/front.jpg){ width=40% }
<figcaption markdown>[ELRS Nano](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_Nano)</figcaption>
</figure>

- El RX `ELRS Nano` es de 18mm x 11mm y usa el mismo pinout que el RX `Crossfire Nano`. Esto permite el montaje directo a flight controllers compatibles. ⚠️ Esta PCB usa componentes SMD 0402 y requerirá una estación de retrabajo de aire caliente y probablemente un microscopio. 🔬

### RX ESP personalizado de 900 MHz {#custom-esp-900-mhz-rx}

<figure markdown>
![900 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_Mini_v0.1/img/front.jpg){ width=25% }
![20x20 900 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_20x20_0805_SMD/img/populated_side_1.jpg){ width=25% }
![esp01F 900 RX](https://images-na.ssl-images-amazon.com/images/I/51BwxcbSjoL._AC_SL1440_.jpg?raw=true){ width=25% }
</figure>

* Usa el `ESP-01F` para WiFi y un `RFM95` para nuestro asunto 🕴️
* Requiere pedir PCBs desde archivos Gerber, un chip regulador, unos cuantos pasivos, un `ESP-01F` y un `RFM95` (915/868MHz)
* Múltiples diseños de PCB de RX [están disponibles](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) ✅
    * [`20x20 RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0603_SMD)
        * antena SMD discreta para Wifi y RF soldada directamente a la PCB
        * Target DIY_900_RX_ESP8285_SX127x_via_UART
    * [`20x20 RX 0805`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0805_SMD) - más fácil de construir debido a las partes SMD más grandes. Antena PCB para Wifi y conector `u.fl` para RF
    * [`Mini RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_Mini_v1.1) - el factor de forma más pequeño, el peso más ligero y el menor costo por PCB
* Si necesitas ayuda soldando, por favor consulta [este video](https://www.youtube.com/watch?v=fqHleZjTaH8)

### Flasheo del RX personalizado {#flashing-custom-rx}

#### Antes de empezar {#before-you-start}

* Los pasos para construir están en cada [`README.md`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) individual para el RX de tu elección
* Si estás usando un `ESP-12F` en lugar de `ESP-01F` se recomienda seguir [este tutorial](https://github.com/ExpressLRS/ExpressLRS/wiki/ESP-Backpack-Addon#board-esp12f) pero usa el target de RX apropiado 🧑‍🏫

#### Consíguelo flasheado {#get-it-flashed}

* Conecta el adaptador serie a `GND`, `TX`, `RX`, y el `3V3` o `5V` apropiado.
* Adicionalmente, conecta `IO0` a `GND` para activar el bootloader y habilitar el flasheo
* Bastantes adaptadores serie tienen `TX` y `RX` intercambiados, mal etiquetados, o ambas cosas 😸. ¡Por favor comprueba dos veces!
* Finalmente, selecciona el target de RX apropiado, asegúrate de que tus user defines son correctos, y pulsa `Upload` en PlatformIO
