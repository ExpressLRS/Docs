---
template: main.html
description: Una breve guía sobre cómo añadir un ventilador a tu módulo FrSky R9M flasheado con ExpressLRS.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

Inicialmente, este mod fue creado por [Niklas Voigt](https://discordapp.com/users/773143572354039828) con Seba112PL como beta tester, y aún es un trabajo en progreso... Si tienes sugerencias, no dudes en contactarnos.

!!! warning "AVISO"
    Los usuarios han experimentado [problemas de temperatura](https://github.com/ExpressLRS/ExpressLRS/issues/429) en el R9M que degradan la calidad del enlace. Te recomendamos que uses el ajuste de potencia más bajo requerido para tu vuelo y que actives la potencia dinámica en todo momento (ELRS v2.0+)

!!! hint "Consejo"
    Puede parecer contraintuitivo, pero usar menos potencia podría alargar los tiempos de vuelo y aumentar el alcance, al reducir el calor. ELRS no requiere mucha energía y, si miras la [tabla de líderes de largo alcance](https://github.com/ExpressLRS/ExpressLRS#current-leaderboard)

## Mod 1W {#1w-mod}
!!! warning "ADVERTENCIA" 
    Con este mod tu R9M sigue limitado a 1W

<figure markdown>
![1W mod superior](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-top.png){ width=40% }
![1W mod inferior](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-bottom.png){ width=40% }
</figure>

Necesitas un **ventilador** de **20x20mm** o **25x25mm** en versión de **5V**. 
Ambos tamaños están soportados. Para fijar el ventilador a la carcasa puedes usar **2x tornillos M2**; la impresión ya trae una rosca.
Puedes soldar los pines del ventilador directamente al **puerto 5v del R9M** o usar el [**Controllable Fan Mod**](#controllable-fan-mod) que puede controlar el ventilador desde software (el ventilador sopla solo a >250mW). 

La Carcasa del R9M Fan Mod está construida de cuatro piezas y un sticker:

<figure markdown>
![Carcasa del R9M Fan Mod](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-description.png){ width=50% }
</figure>

### Descarga {#download}

* [R9M-Fan-Case-Cover.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Cover.stl)
* [R9M-Fan-Case-Pins.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Pins.stl)
* [R9M-Fan-Case-XT30.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-XT30.stl)
* [R9M-Fan-Case-Standoff.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Standoff.stl) (2x)
* [R9M-ExpressLRS-900MHz.pdf](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-ExpressLRS-900Mhz.pdf)

o desde [Thingiverse](https://www.thingiverse.com/thing:4829360)

## Mod de ventilador controlable {#controllable-fan-mod}

Adicionalmente al ventilador, necesitarás un transistor NPN (p. ej. `2N4401`) o un MOSFET de canal N (p. ej. `BS170` tiene diodo Schottky integrado) y una resistencia (200-3k7)

<figure markdown>
![Fan Mod Controlable](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/n-channel-mosfet.png){ width=40% }'
![Fan Mod Controlable vía transistor NPN](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/npn-transistor.png){ width=40% }
</figure>

### Nota de la revisión R9M2019 {#r9m2019-build-notice}

La ubicación del pad PB9 en el módulo R9M2019 es un poco diferente. Por favor mira la foto.

<figure markdown>
![Ubicación del pad PB9](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/R9M2019.png){ width=40% }
<figcaption>Ubicación del pad PB9</figcaption>
</figure>

## Mod 2W {#2w-mod}

!!! warning "ADVERTENCIA"
    Haz esto solo si te sientes cómodo modificando hardware

Adicionalmente a la [carcasa impresa en 3D](#download) y al [**Controllable Fan Mod**](#controllable-fan-mod) necesitarás:

* Fan + Heatsink `"2507 25MM 25x25x13MM Hydraulic bearing Graphics card Cooling fan with heat sink 5V 12V m.2 SSD Fan with 2pin"`
* Thermal Pad 0.5mm `"1pc 100mmx100mmx0.5mm GPU Northbridge IC LED Chipset Heatsink Cooling Conductive Silicone Thermal Pad,100x100x0.5mm w/ 3.2W/M-K"`

Las cabezas de los tornillos se cortan para reducir la altura.

<figure markdown>
![vista del disipador 1](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink.jpeg){ width=40% }
![vista del disipador 2](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink2.jpeg){ width=40% }
![vista del disipador 3](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink4.jpeg){ width=40% }
![vista del disipador 4](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink5.jpeg){ width=40% }
</figure>

Como puedes ver en la imagen 3, el ventilador de 5v está conectado a la fuente de alimentación del módulo, así que el ventilador se usa con algo de sobvoltaje y gira con rpm más altas... probado por un largo tiempo y no debería ser un problema para el ventilador.
Si no sabes cómo permitir los 2W en el firmware, ¡no hagas este mod!🤦‍♂️

## Aquí hay algunos hechos {#here-are-some-makes}

<figure markdown>
![hecho 1](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/view-real.jpg){ width=40% }
![hecho 2](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make2.jpeg){ width=40% }
![hecho 3](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make3.jpeg){ width=40% }
![hecho 4](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make4.jpeg){ width=40% }
</figure>
