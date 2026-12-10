---
template: main.html
description: Um guia curto sobre como adicionar um resistor para o R9M ACCST Inverter Mod.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

## Visão Geral {#overview}

- Para beneficiar-se da taxa de bits mais alta de 400 kilobits por segundo usando `OpenTX`/`EdgeTX` você precisa **adicionar um resistor de pull-up ao inversor** da porta serial no R9M 2018🗻🆙
- Fortemente sugerido ser feito para qualquer pessoa buscando packet rates mais altas que o padrão usando `ExpressLRS` 🔮

## Identificação {#identification}

⚠️ Isto é somente necessário para a versão 2018 do módulo que tem um logo `ACCST` na carcaça 🔍

## Modificação {#modification}

Fácil - conecte um **resistor de 300Ω a 1000Ω** entre o `3.3V` e o pino do inversor como mostrado na imagem 👧

<figure markdown>
![mod do resistor](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/FrSky%20R9M%20(2018%20model)%20resistor%20mod.png)
</figure>

## Notas de Transmissor {#transmitter-notes}

Alguns Rádios/Transmissores vão requerer o Inverter/[Crossfire Mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/) dependendo da Taxa de Baud que você quer usar ou que você pode usar.  

| Rádio | Taxa de Baud | Inverter/Crossfire Mod | R9M ACCST MOD |  Outras Notas |
|---|---|---|---|---|
| X9D | 400000 | Não Necessário | Requerido | Veja [Solução de Problemas](./x9d-troubleshooting.md) |
| X10S Express | 400000 | Não Necessário | Requerido | - |
| X10S | 400000 | Requerido. [Guia de Modificação.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_for_FrSKY_Horus_X10S) | Requerido | - |
| X12 | 400000 | Requerido. [Guia de Modificação.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_fuer_FrSKY_Horus_X12) | Requerido | - |
| QX7 | 400000 | Requerido. [Guia de Modificação.](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/#Mod_for_FrSKY_Taranis_QX7) | Requerido | Veja [Solução de Problemas](./x9d-troubleshooting.md) |
| QX7 | 115200 | Não Necessário | Não Necessário | A Packet Rate máxima suportada é 200Hz |
| Outros | 400000+ | Não Necessário | Requerido | TX16S, TX12, T16/T18, etc |

Rádios `ACCESS` não precisam do mod de Inverter/Crossfire.
