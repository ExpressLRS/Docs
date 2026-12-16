---
template: main.html
description: ¡Si estás teniendo problemas con tu FrSky X9D o QX7 mientras usas ExpressLRS, echa un vistazo a esta página!
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

Durante bastante tiempo tuvimos la impresión de que la radio X9D(+) funcionaba bien con las tasas de baud altas que ExpressLRS necesita. Sin embargo, algunos usuarios reportan que no funciona como debería con ExpressLRS. Por ejemplo:

- El script Lua de ExpressLRS simplemente muestra `Loading...`
- El script Lua de ExpressLRS muestra comportamiento inestable, especialmente en las tasas de paquetes más altas, mostrando valores diferentes de `0/[SELECTED PACKET RATE]`
- Notificación constante de Telemetry Lost/Telemetry Recovered.

## Problema potencial {#potential-problem}

Es posible que la radio X9D(+) también padezca un circuito inversor lento que estropea las señales UART de 400000 baudios.

Como sabrás, para la Taranis QX7(S) puedes hacer el [mod de inversor Crossfire](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/) o seleccionar una tasa de baud más baja en el menú Hardware (Página 6/7) de OpenTX para arreglar el problema.

## Resolver problemas {#troubleshoot}

Bueno, aún no hay un veredicto definitivo, pero lo siguiente puede ayudar a resolver el problema:

- Haz también un mod de hardware en tu X9D(+) ya que puedes leer todo sobre esto aquí en [PR# 59](https://github.com/EdgeTX/edgetx/pull/59) para EdgeTX. **Esto requiere cambiar la resistencia de 10k `R82` a una resistencia de 1k**.
- Descarga un firmware OneBit_Status usando [esta versión de OpenTX](https://heatermeter.com/dl/elrs/), basada en OpenTX(2.3.12 o 2.3.14) y activa el Modo de Muestreo `ONEBIT` (Menú Sistema -> Hardware). El Modo de Muestreo One Bit también está disponible en EdgeTX.

<figure markdown>
![Modo de muestreo normal](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/SampleMode_Normal.jpg){ width=45% }
<figcaption>Modo de Muestreo: Normal</figcaption>
![Modo de muestreo One-Bit](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/SampleMode_OneBit.jpg){ width=45% }
<figcaption>Modo de Muestreo: OneBit</figcaption>
</figure>

* Selecciona `115200 baud` usando la versión de OpenTX de arriba. (ExpressLRS te bloqueará de la tasa de paquetes 500Hz con 2.4GHz, pero cualquier tasa de paquetes por debajo de esa debería ser estable ahora.)

Lo bueno sobre el build de OpenTX de arriba es que también añade dos líneas `Sync` adicionales para mostrar el comportamiento actual de OpenTX/UART.
Esto se mostrará en tu Model Setup (Página 2/11) donde seleccionas el tipo de módulo externo (donde seleccionaste CRSF para activar ELRS):

<figure markdown>
![Sync Line](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/Sync.jpg){ width=60% }
</figure>

- La primera línea `Sync` muestra algo como `L00002R04000u`. `L` y `R` indican los microsegundos de Lag y Rate.
    - La `L` es cuánto OpenTX está intentando compensar para clavar la tasa que seleccionaste. (Cuanto más cerca de 0, mejor)
    - La `R` es simplemente la Tasa de Paquetes que seleccionaste usando el script Lua de ExpressLRS.
- La segunda línea `Sync` muestra algo como `G11 C00 F00`. Esto significa `G` (paquetes buenos), `C` (error CRC), `F` (error de Framing). El objetivo es tener cero errores aquí. (¡No olvides alimentar tu receptor para que se establezca un enlace!)

**¡Si esto te ha ayudado de alguna manera (buena o mala) con tu radio X9D(+), háznoslo saber en el [discord de ExpressLRS](https://discord.gg/dS6ReFY)!**
