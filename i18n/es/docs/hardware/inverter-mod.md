---
template: main.html
description: Una breve guía sobre cómo añadir una resistencia para el Inverter Mod del R9M ACCST.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

## Resumen {#overview}

- Para beneficiarse de la tasa de bits más alta de 400 kilobits por segundo usando `OpenTX`/`EdgeTX` necesitas **añadir una resistencia pull-up al inversor** del puerto serie en el R9M 2018🗻🆙
- Fuertemente sugerido hacerse para cualquiera que busque tasas de paquetes mayores que las estándar usando `ExpressLRS` 🔮

## Identificación {#identification}

⚠️ Esto solo se requiere para la versión de 2018 del módulo, la cual tiene un logo `ACCST` en la carcasa 🔍

## Modificación {#modification}

Fácil - conecta una **resistencia de 300Ω a 1000Ω** entre el `3.3V` y el pin del inversor como se muestra en la imagen 👧

<figure markdown>
![mod de resistencia](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/FrSky%20R9M%20(2018%20model)%20resistor%20mod.png)
</figure>

## Notas del transmisor {#transmitter-notes}

Algunas radios/transmisores requerirán el inversor/[Mod Crossfire](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/) dependiendo de la tasa de baud que quieras usar o que puedas usar. 

| Radio | Tasa de baud | Inverter/Crossfire Mod | MOD R9M ACCST |  Otras notas |
|---|---|---|---|---|
| X9D | 400000 | No necesario | Requerido | Consulta [Resolución de problemas](./x9d-troubleshooting.md) |
| X10S Express | 400000 | No necesario | Requerido | - |
| X10S | 400000 | Requerido. [Guía de mod.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_for_FrSKY_Horus_X10S) | Requerido | - |
| X12 | 400000 | Requerido. [Guía de mod.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_fuer_FrSKY_Horus_X12) | Requerido | - |
| QX7 | 400000 | Requerido. [Guía de mod.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_for_FrSKY_Taranis_QX7) | Requerido | Consulta [Resolución de problemas](./x9d-troubleshooting.md) |
| QX7 | 115200 | No necesario | No necesario | La tasa de paquetes máxima soportada es 200Hz |
| Otros | 400000+ | No necesario | Requerido | TX16S, TX12, T16/T18, etc |

Las radios `ACCESS` no necesitan el mod Inverter/Crossfire.
