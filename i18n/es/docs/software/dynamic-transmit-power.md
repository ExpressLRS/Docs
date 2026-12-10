---
template: main.html
description: ExpressLRS puede limitar su potencia de transmisión al nivel que necesita para mantener buena Signal Health.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Descripción {#description}

Dynamic Power permite al módulo TX bajar su potencia de salida desde el nivel de potencia configurado usando información de señal del RX. El TX bajará la potencia si el nivel de señal está por encima de un umbral (ver abajo) y subirá la potencia si no lo está, tiene un LQ bajo, o tiene una caída súbita de LQ. Debido a que Dynamic Power depende de la telemetría, la telemetría debe estar activada. Es decir, "Telem Ratio" debe establecerse en cualquier cosa excepto "Off" o "Race".

!!! warning ADVERTENCIA
    Dynamic Power depende de la telemetría. Si no se recibe telemetría mientras está armado, entonces el nivel de potencia se impulsará al nivel de potencia máximo configurado.

### Cómo configurar Dynamic Power {#how-to-configure-dynamic-power}

En el script Lua de ELRS, selecciona `> TX Power`. Hay tres elementos configurables.

* `Max Power`: La potencia de salida nunca excederá este nivel de salida de potencia en ninguna situación.
* `Dynamic`: Tres opciones están disponibles.
    - `Off`: Potencia fija, siempre establece la potencia a la salida `Max Power` configurada.
    - `Dyn`: La potencia dinámica está activada.
    - `AUX9`-`AUX12`: La potencia dinámica se activa solo cuando este canal AUX está en `high`, y la potencia se fija al `Max Power` cuando está en `low`. [Video de demo](https://www.youtube.com/watch?v=wdPWw2xu8Ig)
* `Fan Thresh`: Umbral del ventilador. Si el módulo tiene un ventilador, se activará a partir de este nivel de potencia tras una breve pausa.

Otro ajuste importante es asegurarte de que tu aeronave está **armada** en AUX1=`high` (~2000us). Consulta [Switch Modes](switch-config.md) para más información sobre los canales AUX.

## Detalles {#details}

### Potencia inicial {#starting-power}

Al encender el módulo con Dynamic Power activado, la potencia de transmisión se establece en la potencia mínima soportada.

### Bajar la potencia {#lowering-power}

Para los modos no-FLRC, Dynamic Power usa la relación señal a ruido (SNR) promedio informada por el receptor. Si la SNR está por encima de un umbral, la potencia se bajará un nivel. Se usa la SNR porque tiene en cuenta la interferencia (el "ruido" en señal-a-ruido) y no se ve afectada por receptores con LNAs, que aumentan el RSSI dBm. Los umbrales para bajar la potencia son específicos de cada tasa de paquetes. Por ejemplo, 250Hz (LoRa) bajará la potencia si la SNR es >= 9.5 pero 150Hz (LoRa) bajará la potencia si la SNR es >= 8.5.

Para los modos FLRC (tasas de paquetes que empiezan con `F` o `D`) Dynamic Power promedia las últimas lecturas de RSSI dBm del RX. Si el RSSI es >= -83dBm, la potencia de transmisión se baja un nivel.

Para ambos algoritmos, la potencia solo se bajará si la calidad de enlace (LQ) es del 95% o superior.

### Subir la potencia {#raising-power}

La opción opuesta del algoritmo de "bajar la potencia" también está en su lugar, para subir la potencia según sea necesidad lentamente, como cuando se vuela hacia lejos en un vuelo de largo alcance. Los algoritmos son los mismos que para bajar la potencia, excepto con umbrales diferentes. Ejemplos:

  * 250Hz (LoRa) sube la potencia si SNR <= 3.0
  * 150Hz (LoRa) sube la potencia si SNR <= 0.0
  * F500 (FLRC) sube la potencia si RSSI <= -89 dBm. Ten en cuenta que todos los modos FLRC usan este mismo límite.

Para ser proactivo cuando no se recibe telemetría, Dynamic Power también aumentará la potencia un nivel por cada paquete de telemetría perdido, empezando cuando se pierden dos seguidos.

  * TX pierde el primer paquete de telemetría: ninguna acción, mantener el nivel de potencia
  * TX pierde el segundo paquete de telemetría: aumentar la potencia 1 nivel
  * TX pierde el tercer paquete de telemetría: aumentar la potencia 1 nivel
  * ...
  * TX recibe un paquete de telemetría: se aplican las condiciones normales de subir / bajar

Además de la subida lenta de potencia, tres condiciones basadas en LQ subirán la potencia inmediatamente al valor máximo configurado.

1. Si el LQ llega a caer por debajo del límite duro (50% LQ), la potencia saltará al máximo.
2. Si el LQ cae súbitamente en una sola actualización de telemetría en comparación con la media móvil. Esto está pensado para reaccionar al volar detrás de una estructura donde el LQ súbitamente recibe un golpe y se espera que caiga más. Ejemplo: el LQ está funcionando al 100% (como hace ExpressLRS bajo la mayoría de las condiciones) y el TX recibe un paquete de telemetría con 80% LQ, la potencia saltará al máximo.
3. Si la telemetría se pierde completamente con el switch de arm en alto. Cada vez que el TX está "desconectado" mientras está armado, la potencia saltará al máximo.

Finalmente, si el LQ informado está por debajo del 85% y ninguna otra condición se ha cumplido este período, aumenta la potencia un nivel.

## Notas {#notes}

### Ratio de telemetría mínimo recomendado {#minimum-recommended-telemetry-ratio}

Debido a que la potencia dinámica depende de la información que vuelve del RX para saber cómo ajustar la potencia, la potencia dinámica solo está disponible si el "Telemetry Ratio" no está establecido en Off / Race. Cualquier ratio permitirá que funcione, pero el algoritmo está optimizado alrededor de tener al menos 2x paquetes de telemetría de Link Statistics por segundo, lo cual se proporciona con la opción de telemetría "Std". Si usas un ratio de telemetría manual, se recomienda usar **al menos** el ratio sugerido abajo.

| Tasa de paquetes en el aire | Telemetry Ratio |
|---|---|
| 1000Hz | 1:128 |
| 500Hz | 1:128 |
| 250Hz | 1:64 |
| 200Hz | 1:64 |
| 150Hz | 1:32 |
| 100Hz | 1:32 |
| 50Hz | 1:16 |

Al inicio, la potencia de salida se establecerá en el valor más bajo posible. Si se pierde la telemetría mientras está desarmado, la potencia de salida se mantendrá en el valor actual hasta que se reciba telemetría de nuevo. Esto está pensado para evitar que el TX de todo el mundo se dispare a máxima potencia al cambiar baterías.

### Visualización de potencia en el OSD {#osd-power-display}

Para ver la potencia de salida actual en tu OSD FPV, activa el elemento OSD `TX Uplink Power` y establece `Switch Mode` en `Wide` en el lua de ELRS. `TX Uplink Power` no está disponible si `Switch Mode` está establecido en `Hybrid`, o en versiones antiguas de Betaflight (<4.3.0) e iNav (<2.6.0). 

### Lectura de potencia en EdgeTX / OpenTX {#edgetx-opentx-power-readout}

Alternativamente, se puede usar una función especial del mando para generar una notificación de audio cuando el nivel de potencia del TX cambia.

* Establece un logical switch a `|Δ|>x` / `TPWR` / `1mW` como se muestra en L04 abajo. El logical switch se activa cuando la potencia cambia en al menos 1mW.

<figure markdown>
![Página de logical switch de OpenTX, L04 está establecido en delta absoluto igual o mayor que x, TPWR, 1mW](../assets/images/IMG_9220.png)
</figure>

* Para una lectura cuando la potencia cambia, establece una función especial activada desde el logical switch, y asigna `Play Value` / `TPWR` / `1x` (SF10 en la imagen). Si en su lugar prefieres que la potencia se lea periódicamente, elige un switch para activar la función especial, y asigna `Play Value` / `TPWR` / (SF11 en la imagen, con intervalo de 10s).

<figure markdown>
![Página de Special function de OpenTX, SF10 está establecido en L04, Play Value, TPWR, 1x. SF11 está establecido en SB1 down, Play Value, TPWR, 10s](../assets/images/IMG_9221.png)
</figure>

!!! note "Nota"
    OpenTX no tiene un valor para 50mW en el protocolo de telemetría CRSF y en su lugar se leerá como 0mW. Las versiones de EdgeTX 2.5.0 y posteriores tienen la lectura correcta de 50mW.
