---
template: main.html
description: Cómo configurar, flashear y actualizar tu Transmitter Backpack de ExpressLRS.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Guía del firmware de la Transmitter Backpack {#transmitter-backpack-firmware-guide}

<figure markdown>
![Backpack Configurator](../../assets/images/backpackconf.png)
<figcaption>Backpack Configurator</figcaption>
</figure>

La mayoría de los módulos ExpressLRS basados en ESP vienen con la TX Backpack. Una "TX Backpack" se refiere a un microcontrolador adicional capable de WiFi dentro del módulo TX, que puede comunicarse inalámbridicamente con "receptores Backpack". Esto permite al TX comunicarse con otros dispositivos como tus Goggles (para cambiar el canal del VRX), cronómetros de carrera, antenna trackers, estaciones de control terrestre, etc.

### Configuración {#setup}

- Abre el ExpressLRS Configurator y selecciona `Backpack` en la barra de menús de la izquierda.
- Selecciona la versión de Backpack Release más reciente del desplegable `Releases`.
- Selecciona tu target de dispositivo. Si hay un target que coincide con tu hardware, úsalo. Si no puedes encontrar un target que coincida con tu módulo TX, usa los targets `Generic backpack for any TX module`.
- Introduce tu Binding Phrase y tu SSID y Contraseña de WiFi doméstico (Opcional).
- Elige tu `Flashing Method` basado en tu hardware (elige de las opciones de abajo):

### Flasheo vía USB/UART (para módulos TX más antiguos con DIP switches / jumper pins) {#flashing-via-usbuart-for-older-tx-modules-with-dip-switches-jumper-pins}

Se aplica a: Módulos TX más antiguos que tienen DIP switches o jumper pins, p. ej. `Happymodel TX modules`. Los módulos transmisores recientes no requieren ninguna preparación previa al flasheo del firmware de la TX-Backpack. Si tu módulo TX no tiene DIP switches o jumper pins, puedes saltarte este paso, y proceeding a flashear vía Passthrough o WiFi.

Para módulos TX más antiguos como los Happymodel TX Modules, necesitarás mover los jumpers o DIP switches a la posición correcta antes de flashear el firmware. Por favor consulta la sección de Flasheo USB/UART de tu módulo TX particular para la posición del jumper o DIP switch.

- [Jumpers del ES24TX](../../quick-start/transmitters/es24tx.md#via-uart)
- [Jumpers del ES900TX](../../quick-start/transmitters/es900tx.md#via-uart)

Necesitas activar el jumper o DIP switch de `Backpack Flashing` (par central). Abrir la carcasa del módulo también será necesario para acceder a los botones en los módulos. Asegúrate de que tu computadora reconoce tu módulo TX como un `USB to UART Bridge`. Los drivers de Windows están enlazados en las Guías de Flasheo.

Para los módulos TX NamimnoRC Flash y Voyager sin pantalla OLED (Gen 1 basados en STM), asegúrate de poder acceder a la página de Actualización Web de la Backpack (consulta la [Guía de Flasheo](../../quick-start/transmitters/flash2400.md)) vía WiFi.

Para los módulos TX Happymodel, conéctate a tu computadora vía USB. Como se indicó arriba, el módulo debería ser detectado como un `USB to UART Bridge` y los jumpers/DIP switches están establecidos en la posición correcta (los pines/switches centrales deberían estar en On).

**Baile de botones:** Se necesitan presionar unos cuantos botones en el mientras el firmware se está compilando. Mantén pulsado el botón `GPI0` y luego el botón `RST` (GPIO sigue presionado) y luego suelta el botón `RST` y luego el botón `GPIO`.

<figure markdown>
![Module Buttons](../../assets/images/backpackbuttons.jpg)
<figcaption>Botones del módulo</figcaption>
</figure>

- En el Configurator, selecciona la opción `UART` bajo `Flashing Method`.
- Asegúrate de haber completado los pasos en la sección de Configuración de arriba, luego haz clic en `Flash` en el ExpressLRS Configurator.
- Espera a que el proceso se complete y deberías ver la notificación verde de `Success`.
- Desenchufa el USB y cambia la posición de los jumpers/DIP switches a `Normal Operation` (vuelve a la página de Guía de Flasheo del módulo para la posición correcta).
- Vuelve a poner la cubierta del módulo y adjúntalo a tu bahía de módulo.

### Flasheo vía Passthrough {#flashing-via-passthrough}

Se aplica a: Módulos TX más nuevos que NO tienen DIP switches / jumper pins, p. ej. `Radiomaster Ranger Series`

- Enchufa un cable de datos USB al módulo TX.
- En el Configurator, selecciona la opción `Passthrough` bajo `Flashing Method`.
- Asegúrate de haber completado los pasos en la sección de Configuración de arriba, luego haz clic en `Flash` en el ExpressLRS Configurator.
- Espera a que el proceso se complete y deberías ver la notificación verde de `Success`.

### Flasheo vía WiFi {#flashing-via-wifi}

Se aplica a: Todos los módulos TX que tienen una Backpack (este método asume que el firmware de la Backpack ha sido flasheado en el pasado y es funcional).

- Usando el script Lua de ExpressLRS, navega a `WiFi Connectivity` y selecciona `Enable Backpack WiFi`.
- El script LUA mostrará brevemente `Sending`, y luego volverá al menú WiFi.
- El Access Point WiFi de la Backpack (o Home WiFi, si lo habilitaste) se activará.

!!! info "Home WiFi"
    Con tu SSID y Contraseña de la red doméstica establecidos, cuando actives el modo WiFi vía el script Lua (`WiFi Connectivity` -> `Enabled Backpack WiFi`), la Backpack intentará conectarse a tu red WiFi doméstica. Una vez conectada, puedes acceder a la página de Actualización Web vía http://elrs_txbp.local/ y subir tu firmware allí.

- Si NO estás usando Home WiFi, conéctate al access point WiFi `ExpressLRS TX Backpack` (la contraseña es `expresslrs`) y navega con tu navegador a http://10.0.0.1/.
- Si SÍ estás usando Home WiFi, navega con tu navegador a http://elrs_txbp.local/.
- En el Configurator, selecciona la opción `WIFI` bajo `Flashing Method`.
- Asegúrate de haber completado los pasos en la sección de Configuración de arriba, luego haz clic en `Flash` en el ExpressLRS Configurator.
- Espera a que el proceso se complete y deberías ver la notificación verde de `Success`.

- Alternativamente, puedes construir el archivo de firmware, y luego arrastrarlo al WebUI. Para hacer esto, asegúrate de haber completado los pasos en la sección de Configuración de arriba, y luego haz clic en `Build` en el ExpressLRS Configurator.
- Coge el `firmware.bin.gz` construido (NO lo extraigas) y arrástralo y suéltalo en la sección File Upload de la página web. Si estás usando una Backpack basada en ESP32, el nombre de archivo puede ser `firmware.bin`. Arrástralo y suéltalo en la sección File Upload de la página web.
- Haz clic en `Update`. Espera un poco (~10s) por el "Update Success! Rebooting...". El AP debería desaparecer y desconectarse automáticamente.

<figure markdown>
![WiFi ESP](../../assets/images/backpackwifiESP.png)
<figcaption>WiFi ESP</figcaption>
</figure>

### Flasheo vía WiFi (módulos TX NamimnoRC Gen1 más antiguos) {#flashing-via-wifi-older-namimnorc-gen1-tx-modules}

Para los módulos TX NamimnoRC de Primera Generación (sin OLED), tendrás que primero `Build` el firmware de la Backpack. Una vez construido, coge el archivo `backpack.bin` desde la carpeta que el ExpressLRS Configurator abrió. Abre la URL http://elrs_tx.local en tu navegador y desplázate hacia abajo hasta donde está la sección **WiFi Backpack Firmware Update** (mostrada en la imagen de abajo). Si la página no carga, asegúrate de haber seguido la guía de Flasheo WiFi para estos módulos (consulta la [Guía de Flasheo](../../quick-start/transmitters/flash2400.md#via-wifi)).

<figure markdown>
![Wifi Backpack](../../assets/images/backpackwifi.png)
<figcaption>Wifi Backpack</figcaption>
</figure>

Espera un poco (~10s) después de que el mensaje "Update Success! Rebooting..." aparezca antes de reiniciar el módulo. Tu TX Backpack debería estar ahora lista.

### Flasheo vía ETX Passthrough {#flashing-via-etx-passthrough}

Se aplica a: Módulos TX ExpressLRS internos, p. ej. `RadioMaster Zorro TX Backpack`, `RadioMaster TX16S Backpack`, etc.

!!! info Información
    Este método es el resultado del esfuerzo colaborativo entre EdgeTX, RadioMaster, y ExpressLRS.

- Con tu mando encendido, conecta un cable de datos USB al puerto de datos USB de la radio.
- Selecciona `USB Serial(Debug)` o `USB Serial(VCP)` en la ventana de opciones que aparece.

<figure markdown>
![foto USB](../../assets/images/tx-internalUSBPlugged.jpg)
</figure>

<figure markdown>
![Opción de depuración](../../assets/images/tx-internalSerialDebug.jpg)
</figure>

- En el Configurator, selecciona la opción `EdgeTXPassthrough` bajo `Flashing Method`.
- Asegúrate de haber completado los pasos en la sección de Configuración de arriba, luego haz clic en `Flash` en el ExpressLRS Configurator.
- Espera a que el proceso se complete y deberías ver la notificación verde de `Success`.
- Desenchufa el USB del mando y ¡estás listo!

## ¿Cómo comprobar que has actualizado el firmware de la TX Backpack? {#how-to-check-you-have-updated-the-tx-backpack-firmware}

Asegúrate de establecer los jumpers o DIP switches en tus módulos (si se requiere, p. ej. los Happymodel TX Modules) en la posición de `Normal Operation` (consulta la parte superior de esta página). Esto permite al chip ESP32 principal hablar con el chip de la Backpack. La Backpack **NO** funcionará correctamente si los DIP switches o jumper pins no están en la posición de `Normal Operation`.

!!! info "Atención"
    Cambia la posición de los DIP switches o jumper pins a `Normal Operation` si se requiere para tu módulo (p. ej. Happymodel TX modules).

Navega a la carpeta `WiFi Connectivity` del script Lua de ExpressLRS y selecciona `Enable Backpack WiFi`. Busca Access Points, y **ExpressLRS TX Backpack** debería aparecer. Conéctate a él y apunta tu navegador a http://10.0.0.1/.

Si has establecido tu SSID y Contraseña de la red doméstica, apunta tu navegador a http://elrs_txbp.local/.

El banner principal te mostrará qué tipo de dispositivo es y la versión de firmware que está flasheada en él.

## Configura tu VRX Backpack {#setup-your-vrx-backpack}

Procede a la sección de [Configuración de VRX Backpack](backpack-vrx-setup.md) para configurar tu VRX Backpack, si lo deseas.

## Operación {#operation}

La sección de [Uso de la Backpack](esp-backpack.md#backpack-usage) proporciona más detalles sobre la Operación de la Backpack de ExpressLRS, incluyendo Vinculación, códigos de estado del LED, y más.
