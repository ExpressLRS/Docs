---
template: main.html
description: Respondemos las preguntas hechas más comúnmente aquí.
hide:
  - navigation
---

![Banner de FAQ](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/faq.png)

## <span class="custom-heading" data-id="1">¿Por qué ExpressLRS?</span> {#why-expresslrs}

??? faq "¿Por qué ExpressLRS?"
    ExpressLRS es un protocolo de control de radio de alto rendimiento, de código abierto, construido desde cero para ser extremadamente rápido (<strong>E</strong>xpress), extremadamente sensible (<strong>L</strong>ong <strong>R</strong>ange) un <strong>S</strong>istema. ELRS usa transceptores Semtech `SX12xx` o `LR1121` y un protocolo ligero y altamente optimizado sobre el aire (OTA) para proporcionar un rendimiento superior comparado con enlaces RC heredados. Mientras que ExpressLRS empezó con DIY y hardware reutilizado, un gran número de fabricantes ahora están produciendo transmisores y receptores de alta calidad y bajo costo para que sea fácil para cualquiera empezar!
## <span class="custom-heading" data-id="2">¿Cómo se compara ExpressLRS con otros sistemas?</span> {#how-does-expresslrs-compare-to-other-systems}

??? faq "¿Cómo se compara ExpressLRS con otros sistemas?"
    ExpressLRS es capaz de tasas de paquetes extremadamente altas (hasta 1000 Hz) y sensibilidad extrema (alcances de bien sobre 100+ km han sido alcanzados con hardware de 2.4 GHz), haciéndolo extremadamente competitivo con cualquier sistema comercialmente disponible. ¡Y ya que ExpressLRS es de código abierto, también cuesta mucho menos que otros sistemas!
## <span class="custom-heading" data-id="3">¿Qué versión de OpenTX/EdgeTX necesito y por qué debería actualizar?</span> {#which-opentxedgetx-version-do-i-need-and-why-should-i-update}

??? faq "¿Qué versión de OpenTX/EdgeTX necesito y por qué debería actualizar?"
    ExpressLRS requiere [OpenTX 2.3.12](https://www.open-tx.org/downloads.html#Releases23-ref) o más nuevo, ya que depende de CRSFShot (también conocido como mixer sync) para funcionar correctamente. Sin embargo, ya que OpenTX ya no está siendo mantenido, se recomienda fuertemente que actualices a [EdgeTX](https://github.com/EdgeTX/edgetx) con el fin de aprovechar las últimas mejoras de rendimiento y correcciones de bugs. 
	
	Haz clic [aquí](quick-start/transmitters/tx-prep.md) para leer más sobre los requisitos y configuración del firmware de la radio.

## <span class="custom-heading" data-id="4">¿Cómo flashear/actualizar mi receptor/módulo?</span> {#how-do-i-flashupdate-my-receivermodule}

??? faq "¿Cómo flasheo/actualizo mi receptor/módulo?"
    Consulta [Primeros pasos](quick-start/getting-started.md) para una guía de Configuración Rápida y instrucciones detalladas sobre flasheo, funciones, hardware, y resolución de problemas.

## <span class="custom-heading" data-id="5">¿Funcionará un Receptor x con un Módulo TX y del fabricante z?</span> {#will-x-receiver-work-with-y-tx-module-from-z-manufacturer}

??? faq "¿Funcionará el receptor x con el módulo TX y del fabricante z?"
    Cualquier receptor y módulo TX de la misma banda (p. ej. 2.4 GHz o 900 MHz) funcionarán juntos. Por ejemplo, un receptor de 900 MHz de BetaFPV funcionará con un módulo TX de 900 MHz de HappyModel. Igualmente, cualquier receptor de 2.4 GHz funcionará con cualquier módulo TX de 2.4 GHz, de cualquier fabricante (incluyendo los DIY). Esto supuesto por supuesto que el hardware está funcionando correctamente, flasheado con la misma versión mayor de ELRS (p. ej. 3.x), y está usando la misma binding phrase y opciones de configuración (p. ej. Regulatory Domain).

## <span class="custom-heading" data-id="6">¿Cuál es la diferencia entre los distintos receptores de 2.4 GHz (PP, EP1/RP1, EP2/RP2, EP1 Dual, RP3, RP4TD, TCXO)?</span> {#whats-the-difference-between-the-different-24-ghz-receivers-pp-ep1rp1-ep2rp2-ep1-dual-rp3-rp4td-tcxo}

??? faq "¿Cuál es la diferencia entre los diferentes receptores de 2.4 GHz (PP, EP1/RP1, EP2/RP2, EP1 Dual, RP3, RP4TD, TCXO)?"
    Los receptores ELRS tempranos como el HappyModel PP usaban un MCU STM32, mientras que los diseños posteriores EP1/EP2/etc usan MCUs ESP. Todos ofrecen actualizaciones de firmware vía UART o Betaflight Passthrough, pero el hardware basado en ESP también soporta actualización y configuración de firmware sobre WiFi. Los receptores EP1/RP1 usan antenas u.fl (externas), mientras que los receptores EP2/RP2 usan antenas cerámicas a bordo. Receptores como el RP3 y R24D tienen dos antenas para diversidad de antenas, mientras que receptores como el EP1 Dual, RP4TD, y SuperD añaden un segundo camino RF paralelo para proporcionar diversidad de receptor completa. 
	
   Consulta [aquí](software/gemini.md#comparison-with-other-antenna-modes) para más sobre diferentes configuraciones de antenas. 

## <span class="custom-heading" data-id="7">¿Qué se requiere para lograr una tasa de actualización de 1000 Hz en 2.4 GHz?</span> {#what-is-required-to-achieve-a-1000-hz-update-rate-on-24-ghz}

??? faq "¿Qué se requiere para lograr una tasa de paquetes de 1000 Hz en 2.4 GHz?"
    Con el fin de lograr la tasa de paquetes más rápida, tu radio debe estar ejecutando un [firmware](quick-start/transmitters/tx-prep.md#radio-operating-system) soportado, establecido en una [tasa de baud](quick-start/transmitters/tx-prep.md#serial-baud-rate) de hardware mínima de 921000, y estar conectado a un receptor ELRS serie (los receptores SPI no soportan los modos FLRC requeridos). Además asegúrate absolutamente de que el [filtro ADC](quick-start/transmitters/tx-prep.md#adc-filter) está deshabilitado en tu radio, y de que has aplicado el [Preset](https://betaflight.com/docs/wiki/configurator/presets-tab) de RC Link apropiado en Betaflight. 

    Puedes usar el lua de ELRS para comprobar tu tasa de paquetes actual y asegurar que el mixer sync de la radio está funcionando correctamente. Consulta [Usar el script Lua](quick-start/transmitters/lua-howto.md) para más detalles.

## <span class="custom-heading" data-id="8">¿Cuántos canales soporta ELRS?</span> {#how-many-channels-does-elrs-support}

??? faq "¿Cuántos canales soporta ELRS?"
    ELRS soporta hasta 16 canales*. Los canales 1-4 son siempre enviados en resolución completa (10-bit). La resolución y tasa de actualización de los canales restantes puede configurarse de la siguiente manera, basado en tus requisitos:

      * 4x canales de resolución completa (10-bit) para palancas (CH1-4) con ya sea:
        * **Modo HYBRID** 1x canal de 2 posiciones, AUX1 (CH5; Debe usarse para Arming), 6x 2-posiciones/3-posiciones/6-posiciones (AUX2-7) y 1x 16-posiciones (AUX8), O
        * **Modo WIDE** 1x canal de 2 posiciones, AUX1 (CH5; Debe usarse para Arming), 7x canales de 64 o 128 posiciones (AUX2-8). Disponible vía el script Lua desde 2.0.
      * 8x resolución completa (10-bit, ext-limits) con 1x canal de 2 posiciones, AUX1
      * 16x resolución completa (10-bit, ext-limits, todos a mitad de tasa) con 1x canal de 2 posiciones, AUX1
      * 12x resolución completa (10-bit, ext-limits) con 1x canal de 2 posiciones, AUX1, los canales AUX2-9 funcionan a mitad de tasa.
        
      Consulta [Modos de switch](software/switch-config.md) para más detalles sobre los modos de switch y cómo funcionan.

## <span class="custom-heading" data-id="9">¿Mi binding phrase es un secreto?</span> {#is-my-binding-phrase-a-secret}

??? faq "¿Es mi binding phrase un secreto?"
    No, igual que en qué canal está tu VTX no es un secreto. Si todos mantuvieran su canal de VTX en secreto, las posibilidades de que le explotes a alguien del cielo accidentalmente son altas. La binding phrase *no* se usa para seguridad, se usa para prevenir colisiones. Específicamente, la binding phrase es hasheada y usada para semillar el generador de números aleatorios que determina el patrón de salto de frecuencia. Así, cada binding phrase resulta en un patrón de salto único, minimizando la probabilidad de colisiones con otros usuarios.  Para proporcionar la mejor posibilidad de no interferir con otros pilotos y que ellos no interfieran contigo, asegúrate de no estar usando la misma binding phrase tonta que alguien más. Expresa tu estilo con una binding phrase hilarante o atrevida.

## <span class="custom-heading" data-id="10">¿Qué significan RQly, TQLY, RSSI x2, SNR x2?</span> {#what-does-rqly-tqly-rssi-x2-snr-x2-mean}

??? faq "¿Qué significan RQly, TQLY, RSSI x2, SNR x2?"

    | Datapoint| Descripción   |   Rango | Info |
    |------|-----------------------------------------|---|---|
    | RQly | Enlace subido - calidad de enlace (paquetes válidos)                |  0 - 100  | El número de paquetes exitosos de los últimos 100 desde el TX. TX → RX |
    | 1RSS | Enlace subido - fuerza de señal recibida antena 1 (RSSI)   | -128 - 0  | RSSI dBm de la primera antena como lo reporta el RX. Los valores varían dependiendo del modo, calidad de la antena, potencia de salida y distancia. TX → RX |
    | 2RSS | Enlace subido - fuerza de señal recibida antena 2 (RSSI)   |           | RSSI dBm de la segunda antena, para receptores de diversidad.  TX → RX |
    | ANT  | Antena activa del RX                                    | 0 - 1     | Antena receptora activa para RX de diversidad.  |
    | RSNR | Enlace subido - relación señal a ruido                       |           | SNR reportado por el RX. El valor varía principalmente por el chip de radio y se hace más bajo con la distancia (una vez que el agc alcanza su límite). TX → RX |
    | RFMD | Enlace subido - tasa de paquetes                                 | 0 - 7     | [Índices de modo RF](info/signal-health.md#rf-mode-indexes-rfmd) |
    | TPWR | Enlace subido - potencia de transmisión                          |           | 50mW reportado como 0, ya que CRSF/OpenTX no tienen esta opción |
    | TQly | Enlace bajado - calidad de enlace (paquetes válidos)              |  0 - 100  | Un indicador LQ de paquetes de telemetría recibidos por el TX. RX → TX |
    | TRSS | Enlace bajado - fuerza de señal recibida (RSSI)           |           | RSSI dBm de paquetes de telemetría recibidos por el TX. RX → TX |
    | TSNR | Enlace bajado - relación señal a ruido                     |           | SNR reportado por el TX para paquetes de telemetría. RX → TX |

    Consulta la página de [Salud de señal](info/signal-health.md) para más información sobre la interpretación de las estadísticas del enlace. 

Si tienes otras preguntas o inquietudes, o tal vez necesitas más ayuda que no está cubierta por esta guía, ¡ve a nuestro canal de Discord o grupo de Facebook!

<span style="padding-left:15%; display:inline; text-align:center">[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }</span>
<span style="padding-left:15%; display:inline; text-align:center">[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }</span>

<script src="../assets/javascripts/admonition-enhancement.js"></script>
