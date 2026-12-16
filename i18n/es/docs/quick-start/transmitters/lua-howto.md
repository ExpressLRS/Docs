---
template: main.html
description: Aquí tienes una sencilla guía del script Lua de ExpressLRS que explica las distintas opciones.
---

![Banner de configuración](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Instalar el script Lua {#installing-the-lua-script}

Descarga el [ExpressLRS Lua Script](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/lua/elrs.lua?raw=true) (puedes simplemente hacer clic derecho y guardar como) en la tarjeta SD de tu radio, en la carpeta `Scripts/Tools`.

!!! note "ExpressLRS 4.0"
    A partir de ExpressLRS 4.0, el ExpressLRS Lua Script volverá a usar simplemente `elrs.lua` y ya no estará ligado a una versión de firmware específica.

<figure markdown>
![Carpeta Lua](../../assets/images/LuaFolder.jpg)
</figure>

## Ejecutar el script Lua {#running-the-lua-script}

Accede al script navegando al menú de sistema de tu radio.

!!! note "Actualización de EdgeTX 3.0"
    EdgeTX 3.0 traerá cambios en cómo se navega por las radios con pantalla a color. Consulta el manual de usuario de EdgeTX para estos cambios.

1. Pulsa la tecla ++"SYS"++ de tu radio.
    - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
    - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.
2. Ahora estás en el menú Tools donde se encuentran los scripts Lua. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.
        
     Así es como se ve en el menú Tools (pantallas en B/N y a color):

    <figure markdown>
    ![Script Lua en B/N](../../assets/images/lua1.jpg)
    </figure>

    <figure markdown>
    ![Script Lua a color](../../assets/images/lua2.jpg)
    </figure>

3. Pulsa ++enter++ para cargarlo.

??? failure "Atascado en `Loading...` (haz clic/toca para expandir)"
    Vuelve a la [guía de preparación de la radio](tx-prep.md) y asegúrate de que el modelo actual está configurado para usar ExpressLRS.

    Establece también el Baudrate de Internal o External RF en un valor más alto si el script todavía no se carga después de configurar correctamente tu modelo.
    
    As of 3.3.0:

    - Los packet rates de 333Hz o más rápidos requieren un Baudrate >400K para módulos ELRS externos.
    - 250Hz es el packet rate más rápido que puedes usar con 400K de Baudrate en módulos externos.
    - Lo mejor es atenerse al baudrate más rápido que tu radio pueda manejar. Consulta la tabla de [Baud Rate](tx-prep.md#serial-baud-rate).

## Comprender y usar el script Lua {#understanding-and-using-the-lua-script}

### La cabecera {#the-header}

La primera línea, "Header", te mostrará alguna información sobre tu enlace ExpressLRS.

<figure markdown>
![Cabecera de Lua](../../assets/images/lua/lua-header.jpg)
</figure>

**Module Identifier**

:   Muestra el nombre del módulo transmisor o dispositivo activo actual.

**Packet Counter**

:   Muestra el número de paquetes malos y buenos que el módulo TX recibe de la radio. El segundo grupo de números debería coincidir con tu Packet Rate seleccionado. p. ej. si has establecido tu Packet Rate en 500Hz, el Packet Counter debería mostrar 0/500, lo que significa que no estás recibiendo paquetes malos (0 paquetes malos) y solo recibes paquetes buenos (500 paquetes buenos). Cualquier pequeña fluctuación es normal y a menudo vuelve al 100% de paquetes buenos, especialmente cuando cambias un ajuste y se guarda en memoria.

:   Si el indicador empieza a mostrar paquetes malos y los paquetes buenos bajan, no es buena señal. Asegúrate de que tu módulo no se esté sobrecalentando y de que sigue teniendo una buena conexión con la radio. Esto es más peligroso cuando estás armado y volando a varios kilómetros/millas, ya que podría significar un Failsafe repentino.

**Connection Indicator**

:   Muestra el estado actual del enlace RC. Cuando no está conectado a ningún receptor, mostrará un guion (`-`); mientras que una `C` aparece cuando está vinculado y conectado.

El mensaje `Model Mismatch` también aparecerá para indicar que estás conectado a un receptor, pero el modelo seleccionado en tu radio es incorrecto. Consulta la página [Model Match](../../software/model-config-match.md) para más información sobre Model Matching.

<figure markdown>
![Model Mismatch de Lua](../../assets/images/lua/lua-mismatch.jpg)
</figure>

El mensaje `Armed` aparecerá si tienes el switch de arming activo (High, ~2000us). Esto sirve para advertir a los usuarios de que cambiar parámetros puede provocar un desincronismo o una desconexión del receptor, con un FAILSAFE como resultado.

Si no tenías previsto tener el sistema Armed y listo para volar, asegúrate de poner este switch en la posición Disarmed (Low, ~1000us). Actualiza tus ajustes de CH5 en la radio para que la salida de este switch sea correcta (Low = desarmado; High = armado). Consulta [Switch Configs](../../software/switch-config.md).

<figure markdown>
![Lua Armado](../../assets/images/lua/lua-armed.jpg)
</figure>

!!! warning "ADVERTENCIA"
	No cambies parámetros mientras estés ARMED. Cuando se cambia un parámetro, el módulo entra en modo Parameter Commit, interrumpiendo el bucle normal. Esto podría resultar en un desincronismo en algunas combinaciones de hardware, lo que daría lugar a un FAILSAFE.

### Línea de versión {#version-line}

La línea de versión, que se encuentra cerca de la parte inferior del script Lua, indica la versión de firmware flasheada en el dispositivo. Esto está presente tanto en módulos TX como en receptores.

<figure markdown>
![Versión de Lua a color](../../assets/images/lua/lua-other.png)
</figure>

<figure markdown>
![Versión de Lua en B/N](../../assets/images/lua/lua-version-bw.jpg)
</figure>

<figure markdown>
![Versión de Lua del receptor](../../assets/images/lua/lua-otherRX-gemini.png)
</figure>

A partir de estos ejemplos:

* `3.3.0` - El número de versión numérico, en la forma `Mayor.Menor.Parche`.
    - Consulta el [esquema de versionado semántico](https://semver.org/) para conocer el origen de estos números.

* `ISM2G4` - El Regulatory Domain establecido en el dispositivo. Los Regulatory Domains de TX y RX deberían coincidir.

* `ae9df3` - El hash de commit de Git para la versión o rama.

### Títulos de carpetas {#folder-titles}

Los elementos con `>` delante del nombre son una carpeta que, al seleccionarla, muestra otro nivel de personalización. `TX Power`, `VTX Administrator`, `Wifi Connectivity` son ejemplos de estos elementos.

Estos elementos mostrarán ahora lo que está configurado actualmente para los elementos internos. Un ejemplo sería `TX Power`, que mostrará la potencia actual establecida, y si Dynamic Power está activado, mostrará la Max Power actual establecida, seguida del indicador `Dyn`.

### Banda RF {#rf-band}

Esta opción solo está disponible para módulos RF capaces de operación de banda dual (Dual-Band).

Las siguientes opciones estarán disponibles:

- X-Band

    * Modo Gemini X-Band (Crossband) o GemX; operación simultánea en las bandas de 900MHz y 2.4GHz. Disponible solo en módulos con chips RF LR1121 duales como el Nomad, el módulo interno GX12 GemX, los módulos externos Bayck Dual-Band Gemini, etc. Solo se sincronizará o conectará con receptores compatibles con GemX como el XR4, DBR4, GEPRC Gemini Xrossband, Bayck Dual Band, etc.

- 2.4GHz

- 900MHz

### Packet Rate y ratio de telemetría {#packet-rate-and-telemetry-ratio}

<figure markdown>
![Lua a color completo](../../assets/images/lua/lua-color-full.jpg)
</figure>

<figure markdown>
![Lua en B/N completo](../../assets/images/lua/lua-bw-full.jpg)
</figure>

Estos se muestran como `Packet Rate` y `Telem Ratio` en el script Lua, lo que te permite cambiar tus parámetros de rendimiento.

* `Packet Rate` establece la rapidez con la que se envían los paquetes de datos; las tasas más altas envían paquetes con más frecuencia y tienen menor latencia.

	Las siguientes opciones están disponibles para `2.4GHz`:

	- `50Hz, 150Hz, 250Hz & 500Hz`: opciones basadas en Lora. Más alto significa menor latencia a expensas de la sensibilidad. Desde v1.0.
	- `F500 & F1000`: FLRC puro para la latencia más baja, alcance reducido en comparación con LoRa, 500Hz y 1000Hz. [Detalles](https://github.com/ExpressLRS/ExpressLRS/pull/1277)
	- `D250 & D500`: modos FLRC de transmisión redundante. `D` significa `Déjà Vu`, 250Hz y 500Hz. Mayor latencia, menor jitter de paquetes y mayor LQ. Mismo alcance que los otros modos FLRC. [Detalles](https://github.com/ExpressLRS/ExpressLRS/pull/1527)
	- `100Hz Full & 333Hz Full`: Full Resolution de 10 bits basado en Lora con opciones de Switch Mode de 8ch/12ch/16. [Detalles](https://github.com/ExpressLRS/ExpressLRS/pull/1572)
  - `K1000` :new: : los modos K para 2.4GHz son FSK+FEC (Forward Error Correction, también conocido como paquetes autocurativos) y solo están disponibles en hardware LR1121. Los modos K son muy similares a FLRC en sus propiedades sobre el aire y están diseñados para entornos con mucho ruido, como eventos de carrera. [Detalles de FSK](https://github.com/ExpressLRS/ExpressLRS/pull/2789) [Detalles de FEC](https://github.com/ExpressLRS/ExpressLRS/pull/2832)
  - `DK250 & DK500` :new: : estos modos ofrecen la misma redundancia que los modos D pero con modos K (FSK+FEC).
	
	Las siguientes opciones están disponibles para `900MHz`:

	- `25Hz, 50Hz, 100Hz & 200Hz`: opciones basadas en LoRa. Más alto significa menor latencia a expensas de la sensibilidad. Desde v1.0.
	- `100Hz Full`: Full Resolution de 10 bits basado en Lora con opciones de Switch Mode de 8ch/12ch/16. [Detalles](https://github.com/ExpressLRS/ExpressLRS/pull/1572)
  - `D50Hz`: modo de transmisión redundante basado en Lora mediante DVDA. [Detalles](https://github.com/ExpressLRS/ExpressLRS/pull/2089)
  - `250Hz`: solo disponible para dispositivos GemX. [Detalles](https://github.com/ExpressLRS/ExpressLRS/pull/2540)
  - `200Hz Full` :new: : solo disponible para dispositivos GemX. [Detalles](https://github.com/ExpressLRS/ExpressLRS/pull/2540)
  - `K1000 Full` :new: : los modos K para SubGHz son FSK y solo están disponibles en hardware LR1121. Este modo está diseñado para la máxima velocidad de datos cuando se usan protocolos como MAVLink. [Detalles](https://github.com/ExpressLRS/ExpressLRS/pull/2789)

    Las siguientes opciones están disponibles para `GemX`:

    - `X150Hz`:new: : modo Crossband, combinando 900MHz y 2.4GHz en modo Gemini.
    - `X100Hz Full` :new: : modo Crossband, combinando 900MHz y 2.4GHz en modo Gemini, Full Resolution con opciones de Switch Mode de 8ch/12ch/16

    !!! info "GemX es una función de la versión 3.4.0"
        Gemini Crossband (GemX) está disponible en hardware seleccionado, y requiere el chip RF LR1121. GemX es una función de ExpressLRS 3.4.0. [Detalles aquí.](https://github.com/ExpressLRS/ExpressLRS/pull/2540)

	El número que sigue a la tasa entre paréntesis (p. ej. -105dBm para 500Hz) es el límite de sensibilidad para esa tasa, el valor de RSSI en dBm más bajo donde todavía se reciben paquetes. Consulta [Signal Health](../../info/signal-health.md) para más información sobre el límite de sensibilidad.

!!! warning "ADVERTENCIA"
	Nunca cambies el packet rate mientras vuelas, ya que esto **FUERZA UNA DESCONEXIÓN** entre el TX y el RX.

* `Telem Ratio` establece el ratio de telemetría, o cuánto del packet rate se usa para enviar telemetría. Las opciones, en orden de tasa de telemetría creciente, son: `Off, 1:128, 1:64, 1:32, 1:16, 1:8, 1:4, 1:2`. Un Telem Ratio de 1:64 significa que uno de cada 64 paquetes se usa para datos de telemetría.
	- v3.0 incluye las opciones `Std` y `Race`. `Std` cambia el ratio dependiendo del Packet Rate, y `Race` es igual que Std, pero desactivará la telemetría y la sincronización mientras esté Armed.

	Para información sobre la configuración de telemetría, consulta [Primer vuelo: telemetría](../pre-1stflight.md#telemetry) y [Ancho de banda de telemetría](../../info/telem-bandwidth.md).

### Modo Switch {#switch-mode}

El ajuste Switch Mode controla cómo se envían los canales AUX1-AUX8 al receptor (los 4 canales principales siempre son de 10 bits). Las opciones son `Hybrid & Wide`. El modo **Hybrid** es 6x de 2, 3 o 6 posiciones + 1x de 16 posiciones, y **Wide** es 7x de 64 o 128 posiciones. Para más detalles sobre las diferencias, consulta la documentación de [Switch Configs](../../software/switch-config.md).

En los modos de resolución completa, el parámetro Switch Mode selecciona el número de canales que se usarán. [Modos de Switch Mode de resolución completa](../../software/switch-config.md#full-resolution-switch-configuration-modes)

!!! hint "Consejo"
	El Switch Mode solo se puede cambiar cuando no estás conectado a un receptor. La esquina superior derecha del script Lua mostrará un `-` si no estás conectado.

### Modo de antena {#antenna-mode}

Esta opción solo está disponible en módulos TX compatibles con Gemini. Consulta la [página de Gemini](../../software/gemini.md) para más detalles.

Opciones disponibles:

- `Gemini`

    * Transmite en dos antenas TX simultáneamente a frecuencias diferentes separadas 40MHz (para 2.4GHz) o ~10MHz (para 900MHz).

- `Ant 1/Ant 2`

    * Transmite solo en una antena.

- `Switch`

    * Alterna entre las dos antenas. Consulta [PR 2002](https://github.com/ExpressLRS/ExpressLRS/pull/2002) para más detalles.

!!! warning "ADVERTENCIA"
	Cuando uses un TX Gemini con un receptor no Gemini, deberías configurar el TX en modo Switch o de antena única (Ant1/Ant2).

    La razón es que, como el receptor solo recibe la señal del TX con el que se ha sincronizado, el otro TX emitirá señales inútilmente en la otra frecuencia y aumentará tanto el suelo de ruido como el consumo.

    A partir de ExpressLRS 4.0:
    
    - X-Band o modos X (X150 o X100 Full Res) bloquearán esto a `Gemini`, ya que ambas rutas RF estarán en uso en estos modos.
    - Si un receptor vinculado/conectado/sincronizado no es capaz de modo Gemini (receptores de antena única o de diversidad de antenas), Antenna Mode se establecerá en `Switch`.

### Modo de enlace {#link-mode}

Introducido en 3.5.0, `Link Mode` cambia el protocolo y la función principal del módulo TX.

* `Normal` - Esta es la configuración predeterminada. El módulo TX simplemente envía los comandos desde el transmisor, y recibe telemetría del receptor y la envía al transmisor.

* `MAVLink` - Esta opción habilita el enlace descendente de telemetría MAVLink nativo y el enlace de control de radio, haciendo que el módulo TX y el transmisor sean un intermediario entre un GCS y una aeronave compatible con MAVLink. Consulta la página [MAVLink](../../software/mavlink.md) para más detalles.

### Model Match {#model-match}

ExpressLRS admite múltiples perfiles de configuración, y el perfil de configuración se selecciona estableciendo la propiedad "Receiver ID" en Model Setup -> Internal/External RF -> Receiver (número) del transmisor.

<figure markdown>
![Configuración del modelo](../../assets/images/modelcfg.jpg)
</figure>

Model Match se usa para evitar seleccionar accidentalmente el modelo equivocado en el transmisor y volar con un transmisor o una configuración ELRS inesperada. Establecer esto en `On` mientras hay un receptor conectado hará que ese receptor solo se conecte con el Receiver ID actual. Establecerlo en `Off` permitirá la conexión con cualquier receptor vinculado (incluidos los que usan una Bind Phrase). Ambos lados de la conexión deben estar de acuerdo en su ajuste de Model Match. Para una explicación detallada de cómo esto restringe las conexiones, consulta [Model Match](../../software/model-config-match.md).

El Receiver ID del modelo activo se muestra después del valor de la opción.

### Potencia de TX {#tx-power}

<figure markdown>
![Ajustes de potencia a color](../../assets/images/lua/pwrrm.png)
</figure>

<figure markdown>
![Ajustes de potencia en B/N](../../assets/images/lua/power-bw.png)
</figure>

La carpeta `TX Power` es donde puedes cambiar los ajustes de potencia de transmisión de tu módulo TX. Pulsa ++enter++ una vez para acceder a los ajustes y pulsa la tecla ++"RTN"++ para volver a la página anterior.

* `Max Power` establece el nivel de potencia máximo al que transmitirá tu TX. Seleccionar un nivel de potencia más alto o más bajo de lo que tu TX admite reversará al nivel admitido más cercano. Las opciones son `10, 25, 50, 100, 250, 500, 1000 & 2000` mW. Si Dynamic Power está en `Off`, este es el nivel de potencia que tu TX usa siempre.

* `Dynamic` habilita la función de potencia dinámica. `Off` significa que el TX transmitirá a Max Power en todo momento. `Dyn` significa que el TX _reducirá_ dinámicamente la potencia para ahorrar energía cuando no se necesite la potencia máxima. Las opciones `AUX9, AUX10, AUX11, AUX12` indican que el TX se puede cambiar de potencia máxima a potencia dinámica cambiando la posición de un switch, donde el switch en HIGH (>1500us) = potencia dinámica, switch en LOW (<1500us) = potencia máxima. Para más información, [Dynamic Transmit Power](../../software/dynamic-transmit-power.md) ofrece una inmersión más profunda en el algoritmo y su uso.

* `Fan Thresh` establece el nivel de potencia en el que el ventilador debería activarse, p. ej. si se establece en 100mW, entonces el ventilador debería acelerarse si estableces `Max Power` en 100mW con `Dynamic` en OFF tras una breve pausa. El ventilador seguirá funcionando durante un tiempo incluso después de que el nivel de potencia baje del umbral. No todos los módulos tienen un conector de ventilador que se beneficie del ajuste. El umbral de ventilador predeterminado es 250mW.

### Administrador de VTX {#vtx-administrator}

<figure markdown>
![Ajustes de VTX](../../assets/images/lua/vtxrm.png)
</figure>

<figure markdown>
![Ajustes de VTX en B/N](../../assets/images/lua/vtx-bw.png)
</figure>

VTX Administrator te permite cambiar los ajustes de tu VTX directamente desde tu radio, y hacer que esos ajustes de VTX se apliquen a cualquier receptor al que te conectes. Los ajustes de VTX se envían cada vez que se adquiere una nueva conexión, o cuando se pulsa `[Send VTX]`.

!!! hint "Consejo"
    VTX Administrator enviará los ajustes actuales de VTX al controlador de vuelo siempre que el módulo TX detecte una conexión con el RX. Esto significa que los reenviará tras perder/recuperar la telemetría. Así que si has usado cualquier otro método para cambiar el nivel de potencia del VTX (p. ej. OSD), ese se sobrescribirá si pierdes/recuperas la telemetría en vuelo.

* `Band` establece la banda del VTX; las opciones son `Off, A, B, E, F, R & L`, las bandas analógicas FPV estándar. `Off` significa que VTX Administrator no ajustará ningún ajuste de VTX.

* `Channel` establece el canal del VTX; las opciones son `1, 2, 3, 4, 5, 6, 7 & 8`, que son los canales estándar en las bandas anteriores.

* `Pwr Lvl` establece la potencia del VTX por índice; las opciones son `-, 1, 2, 3, 4, 5, 6, 7, & 8`, que son los niveles de potencia que tu VTX puede manejar. Consulta los ajustes de la tabla de VTX en el controlador de vuelo para conocer los niveles de potencia exactos. Por ejemplo, un VTX puede tener 1 = 25mW, 2 = 100mW, 3 = 200mW, 4 = 500mW.

* `Pitmode`; las opciones son `On & Off`, que te permiten cambiar rápidamente al modo pit o salir de él

* Por último, pulsar el botón `[Send VTX]` envía los ajustes configurados al receptor y de ahí al VTX. Estos ajustes también se envían cada vez que se establece una conexión.

### Conectividad WiFi {#wifi-connectivity}

<figure markdown>
![Ajustes de conectividad WiFi](../../assets/images/lua/wifirm.png)
</figure>

<figure markdown>
![Ajustes de conectividad WiFi en B/N](../../assets/images/lua/wifi-bw.png)
</figure>

Esta sección contiene todas las funciones relacionadas con WiFi.

* `Enable WiFi` activará el modo WiFi del módulo TX para la actualización vía WiFi (si el módulo TX tiene capacidades WiFi). Visita [esta página](../../software/updating/wifi-updating.md) para instrucciones sobre cómo funciona el proceso de actualización.

* `Enable RX WiFi` pondrá el receptor vinculado y conectado en modo WiFi para facilitar la actualización vía WiFi (si el receptor tiene capacidades WiFi).

* `Enable Backpack WiFi` pondrá la Backpack del TX en modo WiFi (disponible solo en módulos TX con backpacks conectados y actualizados al nuevo firmware de [Backpack](https://github.com/ExpressLRS/Backpack)).

* `Enable VRX WiFi` pondrá la [Backpack](https://github.com/ExpressLRS/Backpack) del VRX que está vinculada y conectada a la Backpack TX integrada en modo WiFi para facilitar la actualización vía WiFi.

### Opciones de Backpack {#backpack-options}

Los parámetros de esta carpeta te permiten cambiar los parámetros relacionados con la Backpack.

<figure markdown>
![Backpack a color](../../assets/images/lua/backpack-color.png)
</figure>

<figure markdown>
![Backpack en B/N](../../assets/images/lua/backpack-bw.png)
</figure>

* `Backpack` - Activa o desactiva la función de Backpack.
* `DVR Rec` - Establece qué canal Aux y qué posición de canal activarán la grabación DVR en las gafas. Solo posible en gafas FPV con integración de Backpack VRX.
* `DVR Srt Delay` - ¿Cuánto debería tardar la DVR en empezar a grabar tras la activación del switch Aux?
* `DVR Stp Delay` - ¿Cuánto debería tardar la DVR en dejar de grabar tras la desactivación del switch Aux?
* `HT Enable` - Activa o desactiva el Headtracking. Solo disponible en algunas gafas FPV con integración de Backpack VRX.
* `HT Start Channel` - Canal inicial al que enviar las posiciones de Head Tracking.
* `Telemetry` - Permite a la Backpack enviar los fotogramas de telemetría vía ESPNOW. Consulta [Telemetría de Backpack](../../software/backpack-telemetry.md)
* `Version` - La versión de firmware de la Backpack flasheada en la Backpack del TX.

Para más información, consulta la [guía de Backpack](../../hardware/backpack/esp-backpack.md).

### Bind {#bind}

!!! info "¡Tenlo en cuenta!"
    Este comando solo funcionará en receptores que ya estén en `Bind Mode` (indicado por un patrón LED de dos parpadeos). Los receptores (con versión 3.3.2 y anteriores) flasheados o configurados con una binding phrase NO entrarán en este modo Bind, y por tanto este comando no hará nada.

    Los dispositivos con la misma binding phrase y versiones de firmware compatibles deberían sincronizarse/vincularse automáticamente al encender.

<figure markdown>
![Vinculación](../../assets/images/lua/bindrm.png)
</figure>

<figure markdown>
![Binding en B/N](./../../assets/images/lua/bind-bw.png)
</figure>

Pulsar el botón `[Bind]` activa el modo de vinculación para el binding tradicional. Esto no hace nada para los usuarios que han configurado una bind phrase y no es necesario. Para más información, consulta esta página sobre [binding](../binding.md).

### BLE Joystick (solo TX ESP32) {#ble-joystick-esp32-txes-only}

<figure markdown>
![BLE Joystick](../../assets/images/lua/blerm.png)
</figure>

<figure markdown>
![BLE Joystick en B/N](../../assets/images/lua/blejoystick-bw.png)
</figure>

Pulsar la selección `[BLE Joystick]` activa el modo BluetoothLE Joystick, que permite la conexión a simuladores a través del bluetooth de tu ordenador. Reinicia o cambia de modelo para salir de este modo.

## Otros dispositivos {#other-devices}

La carpeta "Other Devices", si está presente, permite cambiar la configuración de otros dispositivos conectados, como el receptor actual. También se usa para volver a las opciones del módulo TX.

<figure markdown>
![Otros dispositivos](../../assets/images/lua/lua-other.png)
</figure>

<figure markdown>
![Otros dispositivos](../../assets/images/lua/lua-otherRX.png)
</figure>

## Opciones del receptor {#receiver-options}

<figure markdown>
![Receptor individual](../../assets/images/lua/lua-otherRX-single.png)
</figure>

Si el receptor conectado es un receptor PWM, también tendrás opciones para establecer Output Mapping y Failsafe Position. Pulsar el control `Output Mapping` abrirá el submenú de mapeo de salidas.

<figure markdown>
![Diversidad del receptor](../../assets/images/lua/lua-otherRX-diversity.png)
</figure>

<figure markdown>
![Output Mapping](../../assets/images/lua/lua-otherRX-mapping.png)
</figure>

Los controles aquí son similares a los que ves en la pestaña Connections de la [Web UI](../webui.md#connections-tab). Así que,

* `Output Ch` - selecciona el canal PWM real que estás gestionando. Cuando cambies este valor, las otras entradas se cambiarán a los valores actuales configurados en el receptor para ese canal y podrás verlos o cambiarlos.
* `Input Ch` - selecciona qué canal sobre el aire enrutar a la salida seleccionada. Por ejemplo, si estás usando el ARM tradicional del canal 5 pero no quieres perder el uso de la salida PWM 5, puedes mapear el canal de entrada 6 al canal de salida 5.
* `Output Mode` - selecciona la tasa de fotogramas de salida. 50Hz es el valor predeterminado, pero algunos servos permiten 100Hz u otros valores. También puedes seleccionar otros protocolos, como Serial (si el receptor admite salida serial en ese canal), DSHOT, etc.
* `Invert` - selecciona si invertir la salida.

Pulsar el botón `[Set Failsafe Pos]` abrirá el menú de ajustes de failsafe. Esto te permite establecer las posiciones a las que se moverán los canales PWM si el receptor pierde la señal. Ten en cuenta que, a diferencia de la Web UI, solo puedes establecer los valores de failsafe a las posiciones actuales de los canales.

<figure markdown>
![Failsafe](../../assets/images/lua/lua-otherRX-failsafe.png)
</figure>

Si estás usando una versión de ExpressLRS anterior a la 4.0, también verás un campo `Rx Mode` que te permitirá seleccionar el modo de diversidad del receptor. En 4.0, esto se negocia entre el módulo transmisor y el receptor, y por tanto el campo falta.

<figure markdown>
![Receptor Gemini](../../assets/images/lua/lua-otherRX-gemini.png)
</figure>

### Protocolo {#protocol}

El ajuste `Protocol` controla la salida del receptor conectado. Las siguientes opciones están disponibles:

* `CRSF` - La salida regular del protocolo CRSF. Recomendada para la mayoría de las aplicaciones.
* `Inverted CRSF` - El protocolo CRSF invertido para usar en controladores de vuelo que no tienen ningún otro UART disponible y la única opción es conectar el pin TX del receptor a un pad de SBUS (RX invertido). Esta es la antigua opción `Invert TX Pin`.
* `SBUS` - Permite al receptor emitir señal SBUS para usar con dispositivos que no admiten el protocolo CRSF, como estabilizadores, controladores de helicóptero, etc.
* `Inverted SBUS` - Como el anterior, pero invertido.
* `SUMD` - Permite al receptor emitir señal Graupner HoTT SUMD para usar con dispositivos que no admiten el protocolo CRSF, como estabilizadores, controladores de helicóptero, etc.
* `DJI RS2 Pro` - Usado principalmente para los gimbals RS2 Pro
* `DisplayPort` - Para controlar (principalmente) unidades DJI Air para sacarlas del modo de bajo consumo. Nuevo en ExpressLRS 4.0.
* `HoTT Telemetry` - Permite usar sensores de telemetría compatibles con Graupner HoTT (Graupner y de terceros)
* `MAVLINK` - Introducido en ExpressLRS 3.5.0, permite al receptor emitir MAVLink nativo a un controlador de vuelo. Consulta la página [MAVLink](../../software/mavlink.md) para más detalles.

Para más información, consulta [protocolos serie del receptor](../../software/serial-protocols.md)

### Protocolo 2 {#protocol-2}

El ajuste `Protocol 2` solo está disponible para receptores basados en ESP32. Esto incluye los de diversidad verdadera como el RP4TD, Super D, Super P y EP Dual. Estos receptores tienen un segundo UART que puede usarse para el mismo propósito que el UART principal. Ten en cuenta que no todos los receptores basados en ESP32 tienen los pads o pines del UART extra expuestos para un uso sencillo.

Tiene las mismas opciones que el ajuste anterior, con estas adicionales:

* `Tramp` - Si quieres controlar un VTX usando el protocolo Tramp directamente a través del VTX Admin del script Lua de ExpressLRS.
* `SmartAudio` - Si quieres controlar un VTX usando el protocolo SmartAudio directamente a través del VTX Admin del script Lua de ExpressLRS.
* `Off` - Establécelo cuando el UART auxiliar no esté en uso.

Este ajuste está disponible en ExpressLRS 3.5.0 y posteriores. Consulta [PR 2605](https://github.com/ExpressLRS/ExpressLRS/pull/2605) para más detalles.

### Failsafe de SBUS {#sbus-failsafe}

`SBUS Failsafe` se usa para establecer el comportamiento de un receptor que usa el protocolo SBUS para la salida. Las siguientes opciones están disponibles:

* `No Pulses` - Cuando ocurre un failsafe, el receptor dejará de enviar cualquier mensaje.
* `Last Pos` - Cuando ocurre un failsafe, el receptor seguirá enviando las últimas posiciones de canal que recibió junto con el bit de Failsafe.

### Modo de antena {#antenna-mode_1}

El ajuste `Antenna Mode` solo está disponible para receptores con diversidad de antenas. Estas opciones están disponibles:

* `Diversity` - Ambas antenas estarán activas. El receptor cambiará a la antena con mejor RSSI.
* `Ant1/Ant2` - Solo se habilitará una antena (tanto para la recepción de comandos RC como para el envío de telemetría).

### Modo de receptor {#receiver-mode}

El ajuste `Receiver Mode` solo está disponible para receptores de diversidad verdadera. Estas opciones están disponibles:

* `Gemini` - Recibe en dos antenas RX simultáneamente a frecuencias diferentes separadas 40MHz (para 2.4GHz) o ~10MHz (para 900MHz). Mejor usar cuando tengas un módulo TX compatible con Gemini.
* `Diversity` - Ambas antenas estarán activas. El receptor cambiará a la antena con mejor RSSI.

En ExpressLRS 4.x esta opción se ha eliminado y el Antenna Mode del receptor se gestiona mediante el ajuste del módulo TX y las capacidades del receptor durante la sincronización.

### Potencia de telemetría {#tlm-power}

El ajuste `Telemetry Power` se usa para ajustar la potencia de transmisión de telemetría del receptor. Esta opción solo está disponible en receptores con amplificador de potencia.

El ajuste `MatchTX` cambiará automáticamente la potencia de salida de telemetría para que coincida con la que el transmisor reporta que está usando. En modo MatchTX, el receptor arrancará con la potencia de salida predeterminada (normalmente la potencia máxima) hasta que reciba una actualización de potencia del transmisor, lo que solo está disponible en Wide Switch Mode o cualquier modo FullRes.

### Tasa de inicialización {#init-rate}

Eliminado en ExpressLRS 3.4, consulta [Init Rate](../../info/init-rate.md). El ajuste `Initialization Rate` controla el packet rate con el que el receptor empezará a buscar el paquete de sincronización. Al arrancar, el receptor escuchará el paquete de sincronización empezando por el modo RF o Packet Rate más rápido, hasta el más lento, y luego ciclará, hasta que finalmente se sincronice y vincule. Establecer este parámetro más cerca o igual al Packet Rate que hayas establecido para el módulo TX permitirá al receptor vincularse o conectarse mucho más rápido.

### Team Race {#team-race}

Team Racing permite la selección entre múltiples modelos conectados, poniendo en failsafe todos los modelos no seleccionados. Consulta [Team Racing](../../software/teamracing.md)

* `Channel` (predeterminado CH11 / AUX7) TeamRace Channel - El canal que se comprueba en el receptor para determinar el modelo actualmente seleccionado. No tiene efecto si la TeamRace Position está en Disabled.
* `Position` (predeterminado Disabled) TeamRace Position - Qué posición del TeamRace Channel activa este modelo. Se admiten switches de 6 posiciones (1-6), así como Low/Mid/High para usar un switch de 2 o 3 posiciones.

### Préstamo/devolución de modelo {#loan-modelreturn-model}

Estos comandos permiten al usuario Prestar/Devolver el modelo. Para más información, consulta la guía [Loan Model](../../software/loan-model.md).

Esto está obsoleto y eliminado en ExpressLRS 3.4.0 a favor de los nuevos procedimientos de vinculación. Consulta la página de [binding](../binding.md) para más detalles o la sección **Bind Storage** más abajo.

### Output Mapping {#output-mapping}

<figure markdown>
![Receptor Gemini](../../assets/images/lua/lua-otherRX-pwm.png)
</figure>

Esta carpeta solo está disponible para receptores PWM. Permitirá a los usuarios establecer opciones para cada uno de los pines de salida de sus receptores PWM.

* `Output Ch` - Selecciona el canal o pin del receptor PWM para el que cambiar los ajustes.
* `Input Ch` - Selecciona qué canal de la mezcla de tu radio enviará su salida al canal PWM del receptor.
* `Output Mode` - Selecciona la tasa de comandos para el pin de salida. Lo mejor es establecerlo a la tasa de refresco del servo o dispositivo.
* `Invert` - Establece esta opción en On u Off para alternar la dirección del canal de salida.

Para más información, consulta la página [receptores PWM](../../hardware/pwm-receivers.md).

### Almacenamiento de binding {#bind-storage}

* `Persistent` - La información de vinculación se conserva entre ciclos de alimentación.
* `Volatile` - La información de vinculación se olvida después de un ciclo de alimentación.

Esta opción está disponible en ExpressLRS 3.4.0 y posterior. Consulta los detalles [aquí](https://github.com/ExpressLRS/ExpressLRS/pull/2542).

* `Returnable` - Introducido en ExpressLRS 3.5.0. Se usa para permitir que los modelos se presten de forma segura desde una flota si se desvinculan OTA. Debe establecerse una Bind Phrase para que esto funcione correctamente. Consulta [PR 2744](https://github.com/ExpressLRS/ExpressLRS/pull/2744) para más detalles.

### Comando de entrada en modo Bind {#enter-bind-mode-command}

Esto pondrá el receptor en modo Bind. Funciona incluso si el receptor ya está flasheado con una binding phrase o ya está vinculado tradicionalmente.

Este comando está disponible en ExpressLRS 3.4.0 y posterior. Consulta los detalles [aquí](https://github.com/ExpressLRS/ExpressLRS/pull/2542).

### Model ID {#model-id}

Esta línea muestra el Model ID actualmente establecido para el receptor cuando Model Matching está activado. Este número debería coincidir con el Receiver ID establecido con el modelo activo actual en el transmisor; de lo contrario, ¡habrá Model Mismatch! Consulta [Model Match](../../software/model-config-match.md) para más detalles.

### Recomendaciones {#recommendations}

* Para carreras donde el máximo rendimiento es imprescindible, los modos `500Hz` o más rápidos, con el modo de telemetría `Race`, son ideales. El Switch Mode `Hybrid` también es bueno aquí.

* Para vuelo freestyle y general de uso diario, puedes usar los modos `250Hz` o más rápidos, con el modo de telemetría `Std`. El Switch Mode importa menos aquí. Selecciona lo que sea apropiado para tus ajustes de Flight Mode.

* Para alas fijas, recomendamos usar `100Hz Full Res`, junto con `Std` o el Telem Ratio que elijas. El Switch Mode dependerá enormemente de cuántos canales de resolución completa pretendas usar.

* Para aplicaciones de largo alcance, consulta la página [Long Range Records](../../info/long-range.md) y prueba los ajustes que los pilotos usaron para lograr el alcance. No se garantiza que logres el mismo alcance que ellos, debido a varios factores como el ruido RF en tu zona, tu ubicación y posición, y la orientación de las antenas en tu aeronave y módulos transmisores. Respeta las leyes y regulaciones locales.

## Resolución de problemas del script Lua {#troubleshooting-the-lua-script}

### <span class="custom-heading" data-id="1">El script Lua de ExpressLRS se queda atascado en `Loading...`</span> {#expresslrs-lua-script-is-stuck-at-loading}

??? Note "El script Lua de ExpressLRS se queda atascado en `Loading...`"
    Vuelve a la [guía de configuración de la radio](tx-prep.md) y asegúrate de que tu radio está preparada para ExpressLRS. Comprueba que el módulo TX de ExpressLRS está activado; de lo contrario, el script no se puede cargar.

    Además, asegúrate de que tu módulo ha sido flasheado con firmware v3.0. Lua V3 para módulos flasheados con V3.0, Lua V2 para módulos flasheados con v2.x (incluidos algunos módulos recién salidos de fábrica).

    Para módulos ExpressLRS recién adquiridos, el flasheo vía USB es el método de actualización recomendado.

### <span class="custom-heading" data-id="2">¡No puedo cambiar el Switch Mode!</span> {#i-cannot-change-the-switch-mode}

??? Note "¡No puedo cambiar el Switch Mode!"
    Cambiar el modo de switch requiere que el módulo TX y el receptor no estén conectados entre sí (sin C en la esquina superior derecha del script Lua). Apaga primero el receptor, cambia el Switch Mode desde el script Lua, y luego enciende el receptor. El Switch Mode debería aplicarse entonces.

### <span class="custom-heading" data-id="3">¡No puedo cambiar mi Packet Rate a F1000!</span> {#i-cannot-change-my-packet-rate-to-f1000}

??? Note "¡No puedo cambiar mi Packet Rate a F1000!"
    F1000 requiere baud rates superiores a 400K. Primero actualiza tu ajuste de baud rate, ya sea en el menú Model Setup o en System Menu -> Hardware, reinicia tu radio para asegurarte de que el ajuste de baud rate se ha aplicado y luego cambia el Packet Rate.

    Ten en cuenta que ningún transmisor es capaz de baud rates superiores a 400K. Consulta la [guía de configuración de la radio](tx-prep.md) para más detalles.

### <span class="custom-heading" data-id="4">¡No puedo cambiar a tasas de resolución completa!</span> {#i-cannot-change-to-full-resolution-rates}

??? Note "¡No puedo cambiar a tasas de resolución completa!"
    Como las tasas de resolución completa requieren unos Switch Modes completamente diferentes, primero necesitas desconectar el receptor y el módulo TX entre sí, igual que harías para cambiar el Switch Mode. Apaga el receptor, cambia el Packet Rate a los modos de resolución completa, selecciona tu esquema de Switch Mode y luego enciende el receptor o la aeronave.

### <span class="custom-heading" data-id="5">VTX Admin no funciona, pero puedo cambiar los canales del VTX mediante el menú OSD.</span> {#vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu}

??? Note "VTX Admin no funciona, pero puedo cambiar los canales del VTX mediante el menú OSD."
    Como VTX Admin depende de MSP, que a su vez depende de la telemetría, asegúrate de tener la telemetría activada en la configuración de tu controlador de vuelo y de que estás recibiendo más de 10 sensores de telemetría en tu radio (página Model Setup -> Telemetry; borra y descubre nuevos sensores para actualizar la lista de sensores.)
    Además, asegúrate de que Telem Ratio no está en Off.

### <span class="custom-heading" data-id="6">¡No hay una C en la esquina superior derecha, y no estoy recibiendo telemetría en mi radio!</span> {#there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio}

??? Note "¡No hay una C en la esquina superior derecha, y no estoy recibiendo telemetría en mi radio!"

    Asegúrate de que Telem Ratio no está establecido en `Off`.
    Establécelo en `Std`, o en cualquier otro valor distinto de `Off`.

### <span class="custom-heading" data-id="7">En v1.x podía elegir 2W en el Lua, pero ya no puedo hacerlo. ¿Qué pasa?</span> {#on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives}

??? Note "En v1.x podía elegir 2W en el Lua, pero ya no puedo hacerlo. ¿Qué pasa?"
    Esto significa que tu módulo no puede llegar tan alto o tan bajo. Los niveles de potencia que puedes seleccionar en el nuevo script Lua se basan en los niveles de potencia que tu módulo admite.
    Esto también se aplica a otras opciones como `Enable Backpack WiFi` o `BLE Joystick`. Si tu módulo no admite ninguna de estas funciones, no aparecerá en el script Lua.

<script src="../../../assets/javascripts/admonition-enhancement.js"></script>
