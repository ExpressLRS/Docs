---
template: main.html
description: Init Rate de ExpressLRS o la tasa de paquetes con la que el receptor empezará a buscar el paquete Sync.
---

![Banner de info](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

### ¿Qué pasó con la opción Init Rate de Lua? {#what-happened-to-the-lua-init-rate-option}

La opción de Lua del receptor `Init Rate` fue removida en ExpressLRS 3.4 en favor del almacenamiento automático de la tasa de Init.

### ¿Qué es Init Rate? {#what-is-init-rate}

Al arrancar, el receptor escuchará el paquete Sync empezando con el modo RF o tasa de paquetes más rápida, hasta la más lenta, luego cicla, hasta que finalmente sincroniza y vincula. La `Initialization Rate` controla la tasa de paquetes con la que el receptor empezará a buscar el paquete Sync, lo cual puede permitir una conexión casi instantánea cuando el receptor se enciende.

El Init Rate se almacena cuando se establece una conexión empezando en ExpressLRS 3.5.6 y no se requieren más pasos. Sin embargo, en ExpressLRS 3.4.x y la mayoría de 3.5.x, el Init Rate se almacena en su lugar cuando una conexión termina y requiere uno de los pasos extra abajo para fijar el Init Rate.

### Estableciendo el Init Rate (solo antes de ExpressLRS 3.5.6) {#setting-init-rate-before-expresslrs-356-only}

#### Método 1: Cambiar a la tasa {#method-1-switch-to-rate}

* Enciende tanto un receptor como un transmisor y espera a que se conecten en cualquier tasa de paquetes.
* En el transmisor, selecciona la tasa de paquetes a la que establecer el Init Rate del receptor.
  * **NOTA** la tasa de paquetes debe realmente cambiar para que el ajuste sea enviado. Esto significa cambiar desde, y luego volver a la tasa de paquetes deseada si ya está conectado en la tasa deseada.
* El receptor hace failsafe brevemente al cambiar de modo de paquetes y guardará la tasa objetivo.

El receptor ahora arrancará en la tasa seleccionada en el próximo arranque.

#### Método 2: Apagado del transmisor {#method-2-transmitter-power-off}

* Enciende el transmisor y selecciona la tasa de paquetes a la que establecer el Init Rate del receptor.
* Enciende el receptor y espera a que se conecte. El LED en el receptor debería estar fijo / sin parpadear.
* Apaga el transmisor con el receptor todavía conectado, saltándote cualquier aviso de EdgeTX en el camino.
* El receptor debería hacer failsafe y el LED empezará a parpadear de nuevo.

El receptor ahora arrancará en la tasa seleccionada en el próximo arranque.
