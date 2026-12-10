---
template: main.html
description: ¿Atascado con tu configuración de ExpressLRS? ¡Déjanos ayudarte! Aquí hay algunos consejos de resolución de problemas para salir del apuro.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Resolución general de problemas {#general-troubleshooting}
    
### <span class="custom-heading" data-id="1">Mi RX y TX están vinculados, pero el FC no responde a las entradas, y solo puedo ver 10 sensores de telemetría</span> {#my-rx-and-tx-are-bound-but-fc-is-not-responding-to-inputs-and-i-can-only-see-10-telemetry-sensors}

??? Note "Mi RX y TX están vinculados, pero el FC no responde a las entradas, y solo puedo ver 10 sensores de telemetría"
    Comprueba si has cableado el receptor correctamente y que los cables RX y TX no estén intercambiados.
    
    Además, comprueba que tienes la configuración SerialRX correcta. Puede que quieras volver a la página de [Preparación del FC](receivers/configuring-fc.md#serial-rx-setup) para la configuración del controlador de vuelo.
    
    Además, asegúrate de que el UART donde conectaste el receptor no tiene inversión y está en modo full duplex. También puedes probar un UART diferente.

### <span class="custom-heading" data-id="2">Mi RX y TX están vinculados, y estoy recibiendo más de 10 sensores de telemetría en mi radio, pero no estoy recibiendo entradas de palanca</span> {#my-rx-and-tx-are-bound-and-im-getting-more-than-10-telemetry-sensors-on-my-radio-but-im-not-getting-stick-inputs}

??? Note "Mi RX y TX están vinculados, y estoy recibiendo más de 10 sensores de telemetría en mi radio, pero no estoy recibiendo entradas de palanca"
    Esto se debe a un [model mismatch](../software/model-config-match.md) entre el receptor y el módulo TX. El LED del receptor tendrá 3 parpadeos cortos y luego una pausa de 1 s indicando el desajuste.
    
    Para "solucionar" esto, puede que quieras activar Model Matching. Consulta [Model Matching](../software/model-config-match.md) para más notas.
    
    Otra cosa que comprobar es si has activado la opción **RCVR_INVERT_TX** para el firmware de tu receptor. Esta opción está destinada para FC que no tienen ningún otro UART disponible (p. ej. AIO) además de un pad SBUS. Consulta esta sección para más detalles: [Output Inverting](firmware-options.md#output-inverting).
    
    Para los receptores R9mm/mini, asegúrate de no haber activado **USE_R9MM_R9MINI_SBUS** en tu opción de firmware. Consulta [Output Inverting](firmware-options.md#output-inverting) para ver lo que hace esta opción.

### <span class="custom-heading" data-id="3">Mi RX y TX están vinculados, y estoy recibiendo entradas de palanca, pero solo puedo obtener 10 sensores de telemetría</span> {#my-rx-and-tx-are-bound-and-im-getting-stick-inputs-but-i-can-only-get-10-telemetry-sensors}

??? Note "Mi RX y TX están vinculados, y estoy recibiendo entradas de palanca, pero solo puedo obtener 10 sensores de telemetría"
    Comprueba si tienes la función Telemetry activada en tu configuración del FC.

    Además, verifica que el pad RX del receptor está conectado correctamente a un pad TX del FC en el mismo UART que el cable TX del receptor.

    Además, asegúrate de haber borrado y redescubierto los sensores. Es bueno aumentar el TLM Ratio para que la adquisición de los sensores sea más rápida.

    Esto también podría significar que tendrás que actualizar el firmware de tu FC a una versión más reciente que admita al menos el protocolo CRSFv2.

### <span class="custom-heading" data-id="4">Creo que mi receptor y transmisor están vinculados, ya que el LED del receptor está fijo. Pero no tengo entradas de palanca ni RSSI en la radio.</span> {#i-think-my-receiver-and-transmitter-are-bound-as-the-led-on-the-receiver-is-solid-but-i-do-not-have-stick-inputs-or-rssi-on-the-radio}

??? Note "Creo que mi receptor y transmisor están vinculados, ya que el LED del receptor está fijo. Pero no tengo entradas de palanca ni RSSI en la radio."
    No estás vinculado. Tu receptor probablemente está en modo bootloader.

    * Asegúrate de haber despuenteado los pads de boot si lo flasheaste mediante passthrough.

    * Apaga tu radio y, si el LED sigue fijo pero los pads de boot no están puenteados, el UART donde está el receptor lo está poniendo en modo bootloader involuntariamente. Esto se debe principalmente a la resistencia de pull-down en el pad RX para ayudar con la inversión de línea de SBUS. Para verificar que es el caso con el UART, desconecta los cables RX y TX del UART del FC, y debería empezar a parpadear lentamente; luego, tras el intervalo establecido (20 s - 30 s de forma predeterminada), parpadeará rápido indicando que está en modo WiFi. Para "solucionar" el problema, tienes dos opciones:

        - Mueve el receptor a otro UART libre.
        - Si no hay otro UART, conecta una resistencia con un valor entre 300 ohmios y 1k ohmios entre un pad de 3.3v y el pad RX del FC (donde se conecta el TX del receptor).

    * Sin embargo, si a pesar de desoldar los cables TX y RX el LED sigue fijo, probablemente tengas un receptor soft-brickeado debido a un flasheo WiFi fallido como resultado de no haber dejado reiniciar el receptor normalmente. Sigue el [procedimiento de unbricking](../quick-start/unbricking.md) para recuperar el receptor.

### <span class="custom-heading" data-id="5">Mi OSD está mostrando LQ 0:0 y RSSI dBm en -130 dBm, pero tengo entradas de palanca y más de 10 sensores de telemetría</span> {#my-osd-is-showing-lq-00-and-rssi-dbm-at-130-dbm-but-i-have-stick-inputs-and-more-than-10-telemetry-sensors}

??? Note "Mi OSD está mostrando LQ 0:0 y RSSI dBm en -130 dBm, pero tengo entradas de palanca y más de 10 sensores de telemetría"
    Comprueba si tienes RSSI Channel establecido en Aux11 o Aux12. Si es así, ponlo en disabled.

    Si con eso todavía no se arregla, comprueba si tienes RSSI ADC activado. Si es así, ponlo en disabled.

### <span class="custom-heading" data-id="6">Mi OSD está mostrando LQ 3:1 a veces LQ 3:9</span> {#my-osd-is-showing-lq-31-sometimes-lq-39}

??? Note "Mi OSD está mostrando LQ 3:1 a veces LQ 3:9"
    Mueve tu elemento LQ del OSD por ahí, ya que podría estar siendo obstruido por otro elemento o estar demasiado a la derecha de la vista previa.

### <span class="custom-heading" data-id="7">Estoy recibiendo Telemetry Lost/Recovered y está siendo molesto</span> {#i-am-getting-telemetry-lostrecovered-and-is-getting-annoying}

??? Note "Estoy recibiendo Telemetry Lost/Recovered y está siendo molesto"
    Hay un puñado de razones por las que esto está ocurriendo, y si tienes una radio más nueva, no debería ocurrir en absoluto a menos que estés volando muy lejos usando un receptor sin amplificador para su señal de telemetría (p. ej. los receptores EP).

    - Estás en una X9D(+) o una QX7 con chips inversores deficientes. Consulta [esta página](../hardware/x9d-troubleshooting.md) sobre cómo solventarlo.
    - Estás en una versión inicial del Happymodel Slim Pro. Consulta [esta publicación de FB](https://www.facebook.com/groups/636441730280366/permalink/835603713697499/) para la solución del fabricante.
    - Estás usando un R9M ACCST de 2018, mientras también usas una radio con Baud rate de 400k o superior. Tendrás que bajar el Baud rate de tu radio a 115200 (QX7) o hacer el mod de la resistencia en el módulo como se describe [aquí](../hardware/inverter-mod.md).
    - Tu módulo se está aflojando dentro de su carcasa, más común en los primeros lotes del Happymodel ES24TX (carcasa impresa en 3D blanca; aunque la negra es solo marginalmente mejor al tener 4 puntos de tornillo en lugar de 2). O tienes que imprimir tu carcasa (busca "expresslrs" en Thingiverse) o encontrar una manera de apretar o ajustar la carcasa con la placa del módulo.
    - Comprueba el pin y la conexión S.Port en tu módulo y en el compartimento del módulo, y asegúrate de que tienen una conexión física sólida. En los módulos DIY, particularmente el módulo de tamaño completo, el agujero/vía redondo para el pin plano del conector Molex podría no estar consiguiendo una buena conexión debido a una soldadura fría, o solder insuficiente.


### <span class="custom-heading" data-id="8">Necesito enchufar mi FC una segunda/tercera vez antes de conseguir una vinculación. El LED del receptor está pálido cuando lo enciendo</span> {#i-need-to-plug-my-fc-a-secondthird-time-before-i-get-a-bind-the-led-on-the-receiver-is-dim-when-i-power-it-up}

??? Note "Necesito enchufar mi FC una segunda/tercera vez antes de conseguir una vinculación. El LED del receptor está pálido cuando lo enciendo"
    Actualiza al firmware más reciente tan pronto como puedas. Un lote de receptores HM ha llegado al mercado con reguladores de voltaje (marcados SDG) que eran insuficientes y no eran capaces de manejar el mayor consumo de corriente durante el arranque. Para saber más sobre este problema y la solución, consulta este [PR](https://github.com/ExpressLRS/ExpressLRS/pull/928).

### <span class="custom-heading" data-id="9">Mi log de Blackbox tiene stepping en la traza RC</span> {#my-blackbox-log-has-stepping-on-the-rc-trace}

??? Note "Mi log de Blackbox tiene stepping en la traza RC"
    Asegúrate de haber desactivado ADC Filter en los ajustes de Hardware de tu radio.

## Resolución de problemas del script Lua {#troubleshooting-the-lua-script}

### <span class="custom-heading" data-id="10">El script Lua de ExpressLRS se queda atascado en `Loading...`</span> {#expresslrs-lua-script-is-stuck-at-loading}

??? Note "El script Lua de ExpressLRS se queda atascado en `Loading...`"
    Vuelve a la [guía de configuración de la radio](transmitters/tx-prep.md) y asegúrate de que tu radio está preparada para ExpressLRS.

    Además, asegúrate de que tu módulo ha sido flasheado con firmware v3.0. Lua V3 para módulos flasheados con V3.0, Lua V2 para módulos flasheados con v2.x (incluidos algunos módulos recién salidos de fábrica).

    Para módulos ExpressLRS recién adquiridos, el flasheo vía USB es el método de actualización recomendado.

### <span class="custom-heading" data-id="11">Betaflight Lua se queda atascado en `Initializing`</span> {#betaflight-lua-is-stuck-at-initializing}

??? Note "Betaflight Lua se queda atascado en `Initializing`"
    Aumenta el TLM Ratio vía el script Lua de ExpressLRS a valores como 1:4 o incluso 1:2 y vuelve a intentar el script Lua de Betaflight.

    Además, tienes que asegurarte de estar recibiendo más de diez (10) sensores de telemetría antes de lanzar el script.

    Consulta la [sección MSP](pre-1stflight.md#msp) para más información.

### <span class="custom-heading" data-id="12">¡No puedo cambiar el Switch Mode!</span> {#i-cannot-change-the-switch-mode}

??? Note "¡No puedo cambiar el Switch Mode!"
    Cambiar el modo de switch requiere que el módulo TX y el receptor no estén conectados entre sí (sin C en la esquina superior derecha del script Lua). Apaga primero el receptor, cambia el Switch Mode desde el script Lua, y luego enciende el receptor. El Switch Mode debería aplicarse entonces.

### <span class="custom-heading" data-id="13">¡No puedo cambiar mi Packet Rate a F1000!</span> {#i-cannot-change-my-packet-rate-to-f1000}

??? Note "¡No puedo cambiar mi Packet Rate a F1000!"
    F1000 requiere baud rates superiores a 400K. Primero actualiza tu ajuste de baud rate, ya sea en el menú Model Setup o en System Menu -> Hardware, reinicia tu radio para asegurarte de que el ajuste de baud rate se ha aplicado y luego cambia el Packet Rate.

    Ten en cuenta que no todas las radios son capaces de baud rates superiores a 400K. Consulta la [guía de configuración de la radio](transmitters/tx-prep.md) para los detalles.

### <span class="custom-heading" data-id="14">¡No puedo cambiar a tasas de resolución completa!</span> {#i-cannot-change-to-full-resolution-rates}

??? Note "¡No puedo cambiar a tasas de resolución completa!"
    Como las tasas de resolución completa requieren unos Switch Modes completamente diferentes, primero necesitas desconectar el receptor y el módulo TX entre sí, igual que harías para cambiar el Switch Mode. Apaga el receptor, cambia el Packet Rate a los modos de resolución completa, selecciona tu esquema de Switch Mode y luego enciende el receptor o la aeronave.

### <span class="custom-heading" data-id="15">VTX Admin no funciona, pero puedo cambiar los canales del VTX mediante el menú OSD.</span> {#vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu}

??? Note "VTX Admin no funciona, pero puedo cambiar los canales del VTX mediante el menú OSD."
    Como VTX Admin depende de MSP, que a su vez depende de la telemetría, asegúrate de tener la telemetría activada en la configuración de tu controlador de vuelo y de que estás recibiendo más de 10 sensores de telemetría en tu radio (página Model Setup -> Telemetry; borra y descubre nuevos sensores para actualizar la lista de sensores.)
    Además, asegúrate de que Telem Ratio no está en Off.

### <span class="custom-heading" data-id="16">¡No hay una C en la esquina superior derecha, y no estoy recibiendo telemetría en mi radio!</span> {#there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio}

??? Note "¡No hay una C en la esquina superior derecha, y no estoy recibiendo telemetría en mi radio!"

    Asegúrate de que Telem Ratio no está establecido en `Off`.
    Ponlo en `Std`, o en cualquier otro valor distinto de `Off`.

### <span class="custom-heading" data-id="17">En v1.x podía elegir 2W en el Lua, pero ya no puedo hacerlo. ¿Qué pasa?</span> {#on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives}

??? Note "En v1.x podía elegir 2W en el Lua, pero ya no puedo hacerlo. ¿Qué pasa?"
    Esto significa que tu módulo no puede llegar tan alto o tan bajo. Los niveles de potencia que puedes seleccionar en el nuevo script Lua se basan en los niveles de potencia que tu módulo admite.
    Esto también se aplica a otras opciones como `Enable Backpack WiFi` o `BLE Joystick`. Si tu módulo no admite ninguna de estas funciones, no aparecerá en el script Lua.

## Flasheo/Actualización {#flashingupdating}

!!! Attention
    La guía de flasheo y actualización individual de hardware se puede encontrar usando el menú en la barra lateral izquierda. También puedes usar la barra de búsqueda en la parte superior de la página para llegar más rápido a la guía de flasheo de tu dispositivo.

### <span class="custom-heading" data-id="18">Configuración de RX serie no válida detectada</span> {#invalid-serial-rx-configuration-detected}

??? Note "Configuración de RX serie no válida detectada"
    Esto a menudo se debe a un protocolo Serial RX incorrecto (debería ser CRSF), o `serialrx_inverted = on` (debería ser off) o `serialrx_halfduplex=on` (debería ser off). La sección **Passthrough Init** del log te mostrará qué ajuste debería corregirse. Consulta la [guía de preparación del FC](receivers/configuring-fc.md) para los ajustes correctos.

### <span class="custom-heading" data-id="19">¡RX Serial no encontrado!</span> {#rx-serial-not-found}

??? Note "¡RX Serial no encontrado!"
    Asegúrate de que tu Serial RX en la pestaña Ports de tu configurador del firmware del FC está establecido en el UART correcto. Consulta la [guía de preparación del FC](receivers/configuring-fc.md) para los ajustes correctos.

### <span class="custom-heading" data-id="20">No CLI Disponible</span> {#no-cli-available}

??? Note "No CLI Disponible"
    Este mensaje se puede ver en el log del ExpressLRS Configurator mientras usas el método Passthrough y puede ser causado por un puerto Com ocupado. Asegúrate de que cualquier otra app de Configurator esté cerrada y desenchufa y vuelve a enchufar tu FC al USB. Puede que también quieras usar un puerto USB o cable diferente.

    Esto también podría significar que el FC no puede ser detectado por el script. Esto también podría deberse a que el FC está en modo DFU, lo cual, para el flasheo mediante passthrough, no es necesario.

    Hay algunas apps ejecutándose en segundo plano que podrían causar esto. Una de ellas es Cura Slicer. Si hay tales apps, ciérralas primero antes de intentar otro "Build and Flash". 

    Desenchufa y vuelve a enchufar el USB del FC antes de otro intento.

### <span class="custom-heading" data-id="21">10 Reintentos pero sin Éxito</span> {#10-retries-but-no-success}

??? Note "10 Reintentos pero sin Éxito"
    Esto puede deberse a varias cosas:

    - Hay un bootloader incorrecto flasheado o no está flasheado correctamente. Esto sucede principalmente en los receptores R9. Echa un vistazo a la [guía de flasheo del bootloader](receivers/r9.md#bootloaders).
    - Cableado incorrecto. Asegúrate de que el RX del receptor está conectado a un pad TX del FC y el TX del receptor está conectado a un pad RX del FC. Además, asegúrate de que el receptor está recibiendo voltaje suficiente (mín. 4v5) del FC o de la fuente de voltaje. La guía de cableado está [aquí](receivers/wiring-up.md)
    - El receptor está APAGADO. Comprueba si el LED del receptor está encendido, lo que indica que está alimentado y en un estado de funcionamiento.
    - El UART tiene inversión por hardware. Asegúrate de que el UART al que has conectado el receptor no sea un UART SBUS que normalmente tiene inversión por hardware (más común entre los controladores de vuelo F4). Hay controladores de vuelo que requieren que puentees un par de pads para activar o desactivar la inversión por hardware de un pad RX. Simplemente puedes probar un UART diferente.
    - El LED del receptor está FIJO, mientras la radio está apagada, lo que solo podría significar que el pad RX del FC está siendo puesto en LOW, poniendo el receptor basado en ESP (EP, ES900RX, etc.) en modo Bootloader involuntariamente, lo que obstaculizará las operaciones normales de passthrough. Siéntete libre de probar un UART diferente.

### <span class="custom-heading" data-id="22">Error al conectar con ESP8266: Se agotó el tiempo de espera esperando la cabecera del paquete.</span> {#failed-to-connect-to-esp8266-timed-out-waiting-for-packet-header}

??? Note "Error al conectar con ESP8266: Se agotó el tiempo de espera esperando la cabecera del paquete."
    Esto puede deberse a varias cosas:

    - El receptor está cableado incorrectamente. Comprueba si los cables RX y TX no están intercambiados y conecta RX a RX y TX a TX en el FC. Vuelve a la guía de cableado del receptor [aquí](receivers/wiring-up.md).
    - Los pads "boot" del receptor no están puenteados (o el botón no se pulsó y mantuvo durante el encendido) para el flasheo mediante passthrough. Esto es requerido para el flasheo mediante Passthrough si el receptor viene recién del paquete y tiene una versión de firmware anterior a 1.0.0-RC6.
    - El UART del receptor lo está poniendo en modo Bootloader y está interfiriendo con el flasheo mediante passthrough. Muévelo a otro UART.

    También puedes intentar la actualización vía UART usando un adaptador FTDI (o un puente USB a UART).

    Consulta la guía de flasheo para tu receptor en particular usando la barra lateral izquierda.

### <span class="custom-heading" data-id="23">Actualicé vía WiFi pero ahora el receptor no funciona y tiene el LED FIJO</span> {#i-updated-via-wifi-but-now-the-receiver-wont-work-and-has-solid-led}

??? Note "Actualicé vía WiFi pero ahora el receptor no funciona y tiene el LED FIJO"
    Esto es una señal de que el flasheo WiFi no se completó correctamente debido a un reinicio de alimentación prematuro. Para arreglar esto, tendrás que puentear los pads de boot (consulta [aquí](receivers/wiring-up.md)) y reflashear usando el método Passthrough (opción **Telemetry** en Betaflight/iNav en `OFF`. ¡Esto es importante!) o usando un adaptador FTDI.

    Este video muestra los pasos, aunque usando un entorno de desarrollo VSCode, pero el ExpressLRS Configurator funcionará perfectamente. 

    <iframe width="560" height="315" src="https://www.youtube.com/embed/SShMaLnqZr8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

    Para asegurarte de que el flasheo WiFi termina correctamente, **espera hasta que el LED del receptor parpadee lentamente** (indicando que está buscando una vinculación TX) antes de quitar la alimentación.

Si tienes otras preguntas o inquietudes, o tal vez necesitas más ayuda que no está cubierta por esta guía, ¡ve a nuestro canal de Discord o grupo de Facebook!

<span style="padding-left:10%; display:inline; text-align:center">[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }</span>
<span style="padding-left:10%; display:inline; text-align:center">[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }</span>

<script src="../../assets/javascripts/admonition-enhancement.js"></script>
