---
template: main.html
description: Integración de la Backpack de ExpressLRS con el AAT MFD Crossbow.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Introducción {#introduction}
ExpressLRS proporciona una integración con los trackers de antena MFD [Crossbow](https://myflydream.com/trackers-c-1/crossbow-tracker-p-1) y [mini Crossbow](https://myflydream.com/trackers-c-1/mini-crossbow-p-4), que reenvía la telemetría de forma inalámbrica desde un módulo TX ELRS al Crossbow con el fin de rastrear la aeronave.

![Integración Crossbow](../assets/images/crossbow-bokeh.jpg)

### ¿Cómo funciona? {#how-does-it-work}
Para reenviar los datos de telemetría (que el TX está recibiendo de la aeronave) al MFD Crossbow, hemos aprovechado la funcionalidad "Backpack" que está integrada en muchos módulos transmisores ELRS. La Backpack permite a un módulo TX ELRS comunicarse con dispositivos cercanos usando [ESP-NOW](https://www.espressif.com/en/solutions/low-power-solutions/esp-now), que es un protocolo WiFi punto a punto.

Al flashear el firmware `MFD Crossbow Antenna Tracker Backpack` a un receptor, ahora escuchará paquetes de telemetría ESP-NOW, y los reenviará como MAVLink (vía UART) al Crossbow.

Cuando el firmware principal de ELRS recibe la telemetría de la aeronave, la envía a la unidad TX-Backpack integrada, que luego la difunde vía ESP-NOW a cualquier receptor con Backpack flasheado con tu Binding Phrase. El receptor en el Crossbow recibe estos paquetes, y es capaz de rastrear la aeronave.

## ¿Qué necesito? {#what-do-i-need}
- Un módulo transmisor ELRS con TX-Backpack interna.
- Un receptor compatible con Backpack - esto puede ser un receptor ExpressLRS basado en ESP, o para mejor rendimiento WiFi, también puedes usar una dev board ESP32, etc.
- Un tracker MFD Crossbow (mini o de tamaño completo)
- Script Lua de ELRS instalado en tu radio
- Una aeronave equipada con GPS con un receptor ELRS

## ¿Qué tendré que hacer para configurarlo? {#what-will-i-need-to-do-to-set-this-up}

Para recorrer esta guía, necesitarás:

- Actualizar el firmware en tu TX y TX-Backpack (dependiendo de tu versión actual)
- Flashear un receptor ELRS, o una dev board basada en ESP como receptor con Backpack
- Cablear el receptor al Crossbow
- Configurar el Crossbow para el protocolo MAVLink
- Configurar ELRS vía Lua para el reenvío de telemetría en la Backpack

## Paso 1: Flashear el firmware {#step-1-flash-firmware}

### Firmware del transmisor {#transmitter-firmware}
Asegúrate de que tanto tu módulo transmisor, como la Backpack embebida están al día con las últimas versiones de release:

- Para el firmware principal de ELRS, sigue la [Guía de actualización de firmware](https://www.expresslrs.org/quick-start/getting-started/) para instrucciones detalladas.
- Para la TX-Backpack, sigue la [Guía de firmware de la Transmitter Backpack](https://www.expresslrs.org/hardware/backpack/backpack-tx-setup/) para instrucciones detalladas.

Las versiones mínimas para usar esta función son:

- Firmware principal del TX: `3.5.0`
- Firmware de la TX Backpack: `1.5.0`

### Seleccionar un receptor con Backpack {#select-a-backpack-receiver}
Selecciona un receptor con Backpack para usar en el Crossbow.
La mayoría de los receptores ExpressLRS funcionarán para esto (los receptores STM32 no pueden usarse ya que no tienen WiFi).

Al seleccionar un receptor para esta integración, la calidad de la **antena WiFi** (no confundir con la antena ELRS) en el receptor es importante si quieres un alcance decente (más de 5 metros). Algunos receptores ELRS tienen una antena de chip para el WiFi a bordo, lo cual ayuda.

El mejor receptor para el alcance WiFi es una dev board ESP32:

<figure markdown>
![ESP32DevBoard](../assets/images/esp32-dev-board.png)
<figcaption>ESP32 Dev Board</figcaption>
</figure>

Estas se pueden encontrar baratas en Amazon, y tienen mucho mejor alcance WiFi que un receptor ELRS estándar.

Una vez que hayas elegido un receptor para usar, necesitas determinar el tipo de MCU que usa:

- ESP8285 / ESP8266
- ESP32
- ESP32C3
- ESP32S3

Si estás usando un receptor ELRS, puedes mirar esto (para hardware soportado) en el archivo [targets.json](https://github.com/ExpressLRS/targets/blob/master/targets.json). Haz clic en el enlace de [targets.json](https://github.com/ExpressLRS/targets/blob/master/targets.json), y luego busca tu receptor (p. ej. `RadioMaster RP1`) y toma nota del `platform` que usa:

<figure markdown>
![RP1Platform](../assets/images/find-platform.png)
<figcaption>Plataforma para el RadioMaster RP1</figcaption>
</figure>

Si estás usando una dev board ESP32, comprueba el listado para ver si es un `ESP32`, un `ESP32C3` o un `ESP32S3`.

### Flashear el receptor con Backpack {#flash-the-backpack-receiver}
- Abre el ExpressLRS Configurator y selecciona `Backpack` en la barra de menús de la izquierda.
- Selecciona la versión de Backpack Release `1.5.0` o más nueva del desplegable `Releases`.
- Selecciona `MFD Crossbow Antenna Tracker Backpack` bajo `Device category`
- Selecciona `Generic ESPxxxx Receiver` (donde "ESPxxxx" es la plataforma para tu tipo de receptor) en el desplegable `Device`
- Introduce tu Binding Phrase y tu SSID y Contraseña de WiFi doméstico (Opcional).
- Elige tu `Flashing Method` basado en tu hardware (elige de las opciones de abajo):

### Flasheo vía USB/UART {#flashing-via-usbuart}

Usa este método si tienes un FTDI (convertidor USB a serie), o si estás usando una dev board ESP32 conectada al PC vía cable USB.

- Asegúrate de tener los drivers instalados para tu FTDI, y de que el dispositivo aparece como un puerto COM en el Device Manager cuando se enchufa.
- Conecta el receptor al FTDI:

<figure markdown>
![Conexión FTDI](../assets/images/FTDIConn.png)
<figcaption>Cableado de FTDI a receptor</figcaption>
</figure>

- Mantén pulsado el botón BOOT en el receptor / dev board, o temporalmente puentea los pads BOOT si el receptor usa pads en su lugar (p. ej. con pinzas) mientras enchufas el USB / FTDI al PC.
- En el Configurator, selecciona la opción `UART` bajo `Flashing Method`.
- Asegúrate de haber completado los pasos en la sección "Flash the Backpack Receiver" de arriba, luego haz clic en `Flash` en el ExpressLRS Configurator.
- Espera a que el proceso se complete y deberías ver la notificación verde de `Success`.

### Flasheo vía WiFi {#flashing-via-wifi}

Si estás flasheando un receptor ExpressLRS, puedes elegir usar WiFi para flashear el firmware de la Backpack.

- Enciende el receptor (sin ningún transmisor activo), y espera a que entre en modo WiFi (LED parpadeando rápido).
- Si NO estás usando Home WiFi, conéctate al punto de acceso WiFi `ExpressLRS RX` (la contraseña es `expresslrs`) y navega con tu navegador a http://10.0.0.1/?force=true **NOTA EL ?force=true EXTRA EN LA URL**
- Si SÍ estás usando Home WiFi, navega con tu navegador a http://elrs_rx.local/?force=true **NOTA EL ?force=true EXTRA EN LA URL**
- En el Configurator, selecciona la opción `WIFI` bajo `Flashing Method`.
- Asegúrate de haber completado los pasos en la sección "Flash the Backpack Receiver" de arriba, luego haz clic en `Build` en el ExpressLRS Configurator.
- Coge el `firmware.bin.gz` compilado (NO lo extraigas) y arrástralo y suéltalo en la sección File Upload de la página web. Si estás usando un dispositivo basado en ESP32, el nombre de archivo puede ser `firmware.bin`. Arrástralo y suéltalo en la sección File Upload de la página web.
- Haz clic en `Update`. Espera un poco (~10s) por el "Update Success! Rebooting...". El AP debería desaparecer y desconectarse automáticamente.

<figure markdown>
![WiFi ESP](../assets/images/backpackwifiESP.png)
<figcaption>WiFi ESP</figcaption>
</figure>

## Paso 2: Cablear el receptor al Crossbow {#step-2-wire-the-receiver-to-the-crossbow}
El receptor se comunica vía UART con el Crossbow, usando el protocolo MAVLink a 115200 baud.
Necesitamos cablear el pad `tx` en el receptor a uno de los pines `rx` en el Crossbow:

<figure markdown>
![Diagrama de cableado Crossbow](../assets/images/rx-to-crossbow-wiring-diagram-v2.png)
<figcaption>Diagrama de cableado del Crossbow</figcaption>
</figure>

El Crossbow mini puede comunicarse vía MAVLink en `RX3` o `RX1`, dependiendo del puerto que quieras usar:

<figure markdown>
![Puertos Crossbow](../assets/images/crossbow-mini-plug.png)
<figcaption>Puertos del Crossbow</figcaption>
</figure>

Si usas el L-Port en el mini, también obtienes una fuente de +5V y GND para el receptor:

<figure markdown>
![Cableado RX Crossbow](../assets/images/rx-to-crossbow-wiring.jpg)
<figcaption>Ejemplo de cableado RX del Crossbow</figcaption>
</figure>

## Paso 3: Configurar el Crossbow para MAVLink {#step-3-configure-the-crossbow-for-mavlink}
Consulta el manual de usuario respectivo para tu modelo de Crossbow con el fin de cambiar la UART al protocolo MAVLink, a una tasa de baud de 115200.

Por ejemplo, en el Crossbow mini, asumiendo que estás usando el L-Port:

- Mantén pulsado el botón izquierdo para entrar al menú
- Pulsa brevemente el botón izquierdo hasta que llegues a `L-Baudrate` y pulsa brevemente el botón derecho para entrar
- Pulsa brevemente el botón izquierdo hasta que `115200` esté resaltado, y pulsa brevemente el botón derecho para confirmar
- Pulsa brevemente el botón izquierdo hasta que `Exit` esté resaltado, y pulsa brevemente el botón derecho para salir
- Pulsa brevemente el botón izquierdo hasta que llegues a `Protocol` y pulsa brevemente el botón derecho para entrar
- Pulsa brevemente el botón izquierdo hasta que `L:<protocol>` esté resaltado, y pulsa brevemente el botón derecho hasta que lea `L:MAVLink`
- Pulsa brevemente el botón izquierdo hasta que `Exit` esté resaltado, y pulsa brevemente el botón derecho para salir. Haz lo mismo de nuevo para salir del menú principal.

## Paso 4: Habilitar la telemetría del Backpack en el script Lua de ELRS {#step-4-enable-backpack-telemetry-in-elrs-lua-script}
1. **Acceder al script Lua:**
      - Enciende tu transmisor y navega al menú System.
      - Ejecuta el script Lua de ELRS.

2. **Navegar a la sección Backpack:**
      - Desplázate para encontrar la sección "Backpack" dentro del script Lua.
      - Selecciona la opción "Telemetry".

3. **Activar Backpack Telemetry:**
      - Establece la opción "Telemetry" en `ESPNOW`.
      - Sal del script.
      - Tu módulo TX ahora está configurado para difundir telemetría al receptor con Backpack.

      **NOTA:** La telemetría de Backpack se transmite en la banda WiFi de 2.4G, vía ESPNOW (esto debería tener un impacto muy limitado en cualquier señal LoRa, ya que está modulada vía OFDM como un hotspot WiFi normal). Cada mensaje de telemetría que tu transmisor reciba de la aeronave será retransmitido vía ESPNOW. Puede que quieras desactivar Backpack Telemetry para reducir tu huella en el piso de ruido RF cuando no lo estés usando, especialmente si estás en algo como un día de carrera, donde a menudo hay contención en el espectro RF. Desactivar Backpack Telemetry hará que la integración con el Crossbow deje de funcionar.
      
      Para desactivar Backpack Telemetry (haz esto solo si NO estás usando la integración con el Crossbow):

      - Ejecuta el script Lua de ELRS.
      - Desplázate para encontrar la sección `Backpack` dentro del script Lua.
      - Selecciona la opción "Telemetry".
      - Establece la opción "Telemetry" en `Off`.
      - Sal del script.

## Paso 5: Establecer el Telemetry Ratio {#step-5-set-the-telemetry-ratio}
El Crossbow requiere actualizaciones frecuentes de coordenadas GPS con el fin de rastrear la aeronave, y mantener el enlace.

La recomendación es usar un ratio de telemetría de:

- `1:2` o `1:4` si estás usando una tasa de paquetes baja como 50Hz o 100Hz
- `1:2` a `1:8` si estás usando una tasa de paquetes más alta como 250Hz o superior

Para cambiar el ratio de telemetría:

- Ejecuta el script Lua de ELRS.
- Desplázate para encontrar la opción `Telem Ratio`.
- Selecciona el ratio como arriba.
- Sal del script.

## Confirmando el funcionamiento {#confirming-operation}
Una vez configurado, enciende tu aeronave equipada con GPS y establece el enlace entre tu Transmisor y Receptor ELRS.
Asegúrate de que la telemetría GPS se está recibiendo en tu radio (ve al menú `Model` en EdgeTX, e inspecciona la página Telemetry para asegurarte de que estás recibiendo coordenadas GPS).

La pantalla de estado del Crossbow ahora debería estar mostrando `DLink:100%` y `GPS:` debería reflejar el número de satélites adquiridos. Una vez que `GPS:` sea mayor que 6, pulsa el botón derecho para establecer home, según el manual de usuario.

## Solución de problemas {#troubleshooting}
Si encuentras problemas:

- **Sin datos de telemetría / DLink:0%:** Asegúrate de que la opción "Telemetry" está establecida en `ESPNOW` en la sección Backpack del script Lua y de que el firmware está al día. Además comprueba que tu Telemetry Ratio está establecido en un valor capaz de proporcionar paquetes de telemetría frecuentes. Como regla general, un ratio en algún lugar entre 1:2 y aproximadamente 1:16 (dependiendo de tu tasa de paquetes) será suficiente. Como paso de resolución de problemas, prueba 1:2 para garantizar que el tracker está recibiendo actualizaciones regulares. Para más información, consulta ["Packet Rate and Telemetry Ratio"](https://www.expresslrs.org/quick-start/transmitters/lua-howto/#packet-rate-and-telemetry-ratio) y [Telemetry](https://www.expresslrs.org/quick-start/pre-1stflight/#telemetry)

- **Problemas de vinculación:** Verifica que la bind phrase está correctamente establecida y coincide entre la Backpack en tu transmisor y el receptor con Backpack. Esto también debería coincidir con la bind phrase que usas para los receptores ELRS regulares.

- **Interferencia / Mal alcance:** La función Backpack Telemetry usa un enlace punto a punto basado en WiFi para reenviar la telemetría. El receptor con Backpack debería estar dentro de los 10m del transmisor ELRS (idealmente 5m o menos si se usa un receptor ELRS) para una buena señal WiFi. Algunos transmisores y receptores ELRS tienen mejores antenas WiFi de Backpack que otros, así que tus resultados pueden variar dependiendo de tu hardware. Si estás experimentando caídas en el enlace entre ELRS y el tracker, intenta acercar los dos, o considera usar una dev board ESP32 como receptor.
