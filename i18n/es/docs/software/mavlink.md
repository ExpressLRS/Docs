---
template: main.html
description: Soporte MAVLink bidireccional de ExpressLRS
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTA"
    Activar MAVLink fuerza el uso del modo de switch Hybrid o 16ch/2. El modo de switch Wide no es compatible.
    Activar MAVLink fuerza un ratio de telemetría de 1:2

## Resumen {#overview}

ExpressLRS proporciona soporte completo bidireccional de [MAVLink](https://mavlink.io/en/), permitiendo tanto el enlace descendente de telemetría MAVLink nativa **como** el enlace ascendente de control RC sobre un solo enlace de radio. Esta integración te permite usar el hardware ExpressLRS como reemplazo completo de las radios de telemetría tradicionales manteniendo la funcionalidad de control RC.

<figure markdown>
![Resumen Mavlink-RC](../assets/images/mavlink_rc_summary.png)
</figure>

### Beneficios clave {#key-benefits}

- **Enlace de radio y UART único** para control RC y telemetría (no se necesita una radio de telemetría separada), y solo se necesita un UART en el controlador de vuelo tanto para RC como para telemetría
- **Mejor alcance** que las radios de telemetría tradicionales gracias a los modos LoRa
- **Stubborn sender** ELRS usa su sistema de remitente obstinado de telemetría para los mensajes MAVLink - este sistema reintenta los paquetes que no se entregaron, manteniendo alta la calidad del enlace MAVLink en distancias más largas y/o con interferencias. Esto asegura la entrega fiable de los mensajes MAVLink, incluso en situaciones donde hay pérdida significativa de paquetes
- **Edición completa de parámetros** y soporte de planificación de misiones
- **Compatible con todo el software GCS principal** (Mission Planner, QGroundControl, etc.)

## Requisitos de hardware {#hardware-requirements}

Para empezar a usar MAVLink, solo necesitas un transmisor ELRS basado en ESP, y un receptor ELRS basado en ESP. La mayoría del hardware ELRS reciente es basado en ESP, y será compatible con MAVLink. Una manera fácil de comprobarlo es: si el RX/TX tienen WiFi, entonces es basado en ESP. El hardware basado en STM32 no puede soportar ejecutar el modo MAVLink.

!!! note "NOTA: Rendimiento"
    **Recomendación:** Usa hardware de 2.4GHz o de banda doble capaz (LR1121) para MAVLink siempre que sea posible. Si debes usar el hardware más antiguo de 900MHz (SX127X), prepárate para transferencias de datos lentas.

!!! note "NOTA: Módulos TX internos"
    Si estás usando un módulo TX interno (p. ej. una TX16S con ELRS interno), se te requerirá usar la TX Backpack para conectarte a tu GCS vía WiFi (el cable USB entre el TX y el PC no es una opción para módulos internos). Consulta WiFi Connectivity abajo.

## Flashear ELRS para MAVLink {#flashing-elrs-for-mavlink}

Asegúrate de que tanto tu módulo transmisor, la TX-Backpack embebida (si usas reenvío WiFi), como tu receptor están al día con las últimas versiones de release:

- Para el firmware principal de ELRS, sigue la [Guía de actualización de firmware](https://www.expresslrs.org/quick-start/getting-started/) para instrucciones detalladas.
- Para la TX-Backpack, sigue la [Guía de firmware de la Transmitter Backpack](https://www.expresslrs.org/hardware/backpack/backpack-tx-setup/) para instrucciones detalladas.

Las versiones mínimas para usar esta función son:
- Firmware de transmisor / receptor: `3.5.0`
- Firmware de la TX Backpack: `1.5.0`

## Configurar el TX y RX de ELRS para MAVLink {#configuring-elrs-tx-rx-for-mavlink}

1. Enciende tanto el RX como el TX, y asegúrate de que están vinculados, conectados y comunicando. En el script Lua de ELRS busca una C en la esquina superior derecha de la pantalla, lo cual indica que el módulo TX y el receptor están conectados y comunicando.

1. Establece el protocolo en la UART del RX en MAVLink.
    - Para ELRS v3, con el TX y el RX aún conectados, en el script Lua de ELRS, selecciona `Other Devices`, selecciona tu receptor, y establece el `serial protocol` en `MAVLink`.
    - Para ELRS v4, este paso se puede omitir. El protocolo del RX ahora se configura automáticamente al cambiar el modo del TX a MAVLink.
   
1. Apaga tu receptor, el modo de enlace no se puede cambiar cuando está conectado. En el menú principal selecciona la opción `Link Mode`. Cámbialo de `Normal` a `MAVLink`. Esto configura el módulo TX para enviar / recibir MAVLink.

1. Configura tu potencia, tasa de paquetes, etc. habituales. El ratio de telemetría se preseleccionará en 1:2 (y no se puede cambiar mientras está en modo MAVLink).

1. Enciende tu receptor y verifica que está conectado y comunicando con el transmisor. Como arriba, busca la C en la esquina superior derecha.

1. Cablea el RX a una UART libre en tu controlador de vuelo que sea adecuada para TLM + RC. Se recomienda una UART con capacidad DMA.

## Configuración del controlador de vuelo {#flight-controller-setup}

=== "ArduPilot"
    Para los pasos siguientes, cuando se menciona una conexión UART, se escribirá como `SERIALx`. Reemplaza `x` con el número de UART que estás usando.

    1. Configura `SERIALx_PROTOCOL=2`, `SERIALx_BAUD=460`, y `RSSI_TYPE=5`
    1. Configura todos los parámetros `SRx_` o `MAVx_` correspondientes a tu puerto serie del receptor en `1`, excepto `ADSB`, `PARAMS`, y `RAW_CTRL` que deberían permanecer en `0` (de lo contrario yaapu verá solo unos pocos sensores y puede que la GCS no pueda conectarse) 
    1. Guarda los parámetros y reinicia el controlador de vuelo

=== "PX4"
    Para los pasos siguientes, cuando se menciona una conexión UART, se escribirá como `SER_TELx`. Reemplaza `x` con el número de UART que estás usando.

    1. Configura SER_TELx_BAUD en `460800 8N1`
    1. Configura MAVLink con MAV_0_CONFIG en `TELEM2`
    1. Configura la tasa de envío de MAVLink con MAV_0_RATE en `9600 B/s`
    1. Guarda los parámetros y reinicia el controlador de vuelo

=== "INAV"
    Las versiones publicadas de INAV (desde la versión 8 en adelante) pueden usar MAVLink para monitoreo de vuelo. Sin embargo, dado que INAV es principalmente un controlador de vuelo MSP, no se debería esperar funcionalidad y configuración completas vía MAVLink.

    Para los pasos siguientes, cuando se menciona una conexión UART, se escribirá como `UARTx`. Reemplaza `x` con el número de UART que estás usando.

    1. En la pestaña Ports, establece el `Telemetry Protocol` de la UARTx en `MAVLink`, y la tasa de baud en `460800`. Asegúrate de que `RX Serial` está desactivado.
    1. En la pestaña Receiver, establece el tipo de receptor en `SERIAL` y el `Serial Receiver Provider` en `MAVLink`. Deja inversión y half-duplex en `disabled`.
    1. En la CLI, introduce ```set mavlink_radio_type=ELRS``` para obtener los valores correctos de RSSI y LQ en el OSD de INAV.
    1. Guarda y reinicia el controlador de vuelo.

=== "Betaflight"

    Betaflight 2025.12.0-beta y posterior incluye soporte mejorado de MAVLink con control de flujo por software (vía el mensaje RADIO_STATUS). DEBES usar Betaflight 2025.12.0-beta o posterior para que MAVLink funcione con ELRS.

    Para los pasos siguientes, cuando se menciona una conexión UART, se escribirá como `UARTx`. Reemplaza `x` con el número de UART que estás usando.

    1. En la pestaña Ports, en la fila de la UARTx, asegúrate de que `RX Serial` está activado, establece el `Telemetry Output` en `MAVLink`, y la tasa de baud en `460800`.
    1. En la pestaña Receiver, establece el tipo de receptor en `Serial (via UART)` y el `Serial Receiver Provider` en `MAVLINK`.
    1. Guarda y reinicia el controlador de vuelo.

## Configuración del mando {#handset-setup}

Una vez que tu controlador de vuelo y el hardware ExpressLRS están configurados para MAVLink, deberías tener control RC de tu aeronave desde tu mando. Configura tus canales RC y de switch como de costumbre en las pantallas del modelo de EdgeTX.

### Telemetría del mando {#handset-telemetry}

ELRS convierte la telemetría MAVLink al formato CRSF estándar que es entendido por EdgeTX. En la página Telemetry de EdgeTX, haz clic en "Discover new" para ver GPS, estadísticas de batería, modo de vuelo, etc.

El script Lua Yaapu no funciona con ELRS MAVLink en `v3.x.x` pero es soportado en `v4.x.x`.

## Conectarse a la Ground Control Station {#connecting-to-the-ground-control-station}

Ahora estás listo para conectar tu software de Ground Control Station (GCS) al módulo TX. ExpressLRS soporta dos métodos de conexión: **Serial (USB)** y **WiFi (UDP)**. Elige el método que mejor se adapte a tu configuración.

### Resumen de los métodos de conexión {#connection-methods-overview}

| Método | Caso de uso | Pros | Contras |
|--------|----------|------|------|
| **Serial (USB)** | Conexión por cable directa | Configurable y fiable, no necesita WiFi, funciona en cualquier lugar | Requiere cable USB entre el TX y el PC, lo cual limita la movilidad; no funciona con módulos internos (p. ej. módulo TX16S interno o similar) |
| **WiFi (UDP)** | Conexión inalámbrica vía TX Backpack | Sin cables, operación de GCS móvil, funciona con módulos internos | Requiere TX Backpack, más configuración requerida, limitado por el alcance del WiFi |

### Conexión Serial (USB) {#serial-usb-connection}

La conexión serie proporciona un enlace directo y fiable entre tu GCS y el módulo TX vía cable USB. Este es el método recomendado para la configuración inicial, asumiendo que tu módulo TX lo soporta (no adecuado para módulos internos).

### Configuración de Mission Planner (Serial) {#mission-planner-setup-serial}

1. **Conectar el hardware**:
    - Conecta tu módulo TX a tu ordenador vía cable USB
    - Asegúrate de que el módulo TX está encendido y vinculado a tu receptor
    - Enciende tu aeronave para que el TX y el RX estén enlazados

1. **Configurar la conexión**:
    - Inicia Mission Planner
    - En el panel de conexión superior derecha, haz clic en el menú desplegable junto a "Connect"
    - Selecciona el puerto COM correspondiente a tu módulo TX

1. **Establecer la tasa de baud**:
    - Selecciona `460800` del desplegable de tasa de baud
    - Esta es la tasa de baud fija para ExpressLRS MAVLink

1. **Conectar**:
    - Haz clic en el botón **Connect**
    - Mission Planner debería conectarse y comenzar a recibir telemetría
    - El HUD debería mostrar datos de vuelo, posición GPS, voltaje de batería, etc.

### Configuración de QGroundControl (Serial) {#qgroundcontrol-setup-serial}

Si estás en Windows, QGroundControl requiere una daily build reciente para soportar los ajustes USB de DTR necesarios para el hardware ExpressLRS.

1. **Descargar e instalar**:
    - Descarga la daily build más reciente de [QGroundControl Daily Builds](https://docs.qgroundcontrol.com/master/en/qgc-user-guide/releases/daily_builds.html)
    - Instala e inicia QGroundControl

1. **Desactivar Auto-Connect**:
    - Haz clic en el **icono Q** (Application Settings) en la esquina superior izquierda
    - Selecciona **Comm Links** de la barra lateral
    - **Desactiva todos los toggles de auto-connect** en la parte superior de la página
    - Esto evita que QGC se conecte con los ajustes USB incorrectos

1. **Crear una nueva conexión**:
    - Haz clic en el botón **Add** (parte inferior de la pantalla) para crear un nuevo enlace de comunicación
    - Dale un nombre descriptivo como "ExpressLRS TX Module"

1. **Configurar el enlace serie**:
    - Establece **Type** en `Serial`
    - Conecta tu módulo TX vía USB
    - Selecciona tu **puerto COM/Serie** del desplegable:
        - **Windows**: número de puerto COM (p. ej., COM3, COM5)
        - **Linux**: `/dev/ttyUSB0` o `/dev/ttyACM0`
        - **macOS**: `/dev/cu.usbserial-*`
    - Establece **Baud Rate** en `460800`

1. **Configurar DTR (paso crítico)**:
    - Haz clic en **Advanced Settings** para expandir opciones adicionales
    - Configura basado en tu sistema operativo:
        - **Windows**: ✅ Marca la casilla `Force DTR Low`
        - **Linux**: ⬜ Deja la casilla `Force DTR Low` **sin marcar**
        - **macOS**: ⬜ Deja la casilla `Force DTR Low` **sin marcar**

    !!! danger "Usuarios de Windows: DTR DEBE estar en Low"
        En Windows, **debes** activar "Force DTR Low" o la conexión fallará y tu módulo TX se reiniciará / bloqueará. Esto se debe a cómo Windows maneja las señales de control del puerto serie con hardware ESP32. Este ajuste es una adición reciente a QGC, razón por la cual se sugieren las daily builds.

1. **Guardar y conectar**:
    - Haz clic en **OK** para guardar el enlace de comunicación
    - Selecciona tu nuevo enlace de comunicación del desplegable
    - Haz clic en **Connect**
    - QGroundControl debería conectarse y mostrar la telemetría del vehículo

## Conectividad WiFi {#wifi-connectivity}

Para los módulos TX que tienen una Backpack a bordo, los datos MAVLink pueden ser enviados / recibidos vía WiFi a un PC o tablet, etc. que esté ejecutando el software GCS. Esto proporciona una solución sin cables en tu mando, ya que elimina la necesidad de un cable USB entre el TX y el dispositivo GCS.

### Una nota sobre los modos de red WiFi {#a-note-on-wifi-network-modes}

La Backpack soporta dos modos WiFi:

- **Modo Access Point (AP)**: Crea su propia red WiFi con SSID `ExpressLRS TX Backpack XXXXXX`
    - Mejor para uso en campo donde no hay una red WiFi existente disponible
    - Alcance limitado (típicamente 5-10m dependiendo del entorno)
    - Conexión WiFi directa entre el dispositivo GCS y la TX Backpack

- **Modo Home WiFi (STA)**: Se conecta a tu red WiFi doméstica
    - Mejor para uso en banco y en interiores
    - Usa tu infraestructura WiFi doméstica existente para un alcance extendido
    - La GCS y la Backpack deben estar en la misma red

### Configurar el reenvío WiFi para MAVLink {#setup-wifi-forwarding-for-mavlink}

1. Asegúrate de que la TX Backpack está ejecutando la versión `1.5.0` o posterior

1. En el script Lua de ELRS, selecciona `Backpack`, desplázate hasta la opción `Telemetry`, y cambia el valor a `WiFi`

    !!! danger "¡Atención!"
        NO pongas manualmente la TX Backpack en modo WiFi vía `WiFi Connectivity -> Enable Backpack WiFi`. No está en los pasos de arriba por una razón. 
        
        Cuando estableces `Telemetry` en modo `WiFi` en el script Lua de ELRS, la Backpack automáticamente:
        
        - Inicia el modo WiFi
        - Configura el servicio WiFi para el reenvío de MAVLink
        - Configura los puertos UDP correctamente
        
        ¡Activar WiFi manualmente pone la Backpack en modo de actualización de firmware, no en modo MAVLink!

1. Si NO estás usando Home WiFi en la Backpack, estará disponible un nuevo punto de acceso WiFi al que conectarte:
    - Formato de SSID: `ExpressLRS TX Backpack XXXXXX` (donde `XXXXXX` es parte del UID de tu módulo)
    - Contraseña WiFi: `expresslrs`
    - La Backpack usará la IP `10.0.0.1` en modo AP
    
    Alternativamente, si SÍ estás usando Home WiFi en la Backpack, la Backpack iniciará WiFi automáticamente y se conectará a tu router.

1. Conecta tu PC o tablet a la red WiFi de la Backpack (o a la misma red doméstica)

1. Enciende la aeronave para que el TX y el RX tengan un enlace activo

1. Asegúrate de que ningún firewall esté bloqueando el tráfico UDP (p. ej. Linux: desactiva `ufw`, Android: selecciona "use network as is")

1. Configura tu software GCS:

### Configuración de Mission Planner (UDP) {#mission-planner-setup-udp}

1. **Conéctate al WiFi de la Backpack**:
    - Conecta tu ordenador a la red WiFi de la TX Backpack
    - SSID: `ExpressLRS TX Backpack XXXXXX` (donde XXXXXX es parte de tu UID)
    - Contraseña: `expresslrs`
    - O conéctate a tu red doméstica si usas modo STA

1. **Configura la conexión UDP**:
    - Inicia Mission Planner
    - En el panel de conexión superior derecha, haz clic en el desplegable y selecciona **UDP**
    - Haz clic en el botón **Connect**
    - Aparecerá un cuadro de diálogo pidiendo el número de puerto

1. **Establece el puerto**:
    - Introduce `14550` (el puerto UDP predeterminado de MAVLink)
    - Haz clic en **OK**

### Configuración de QGroundControl (UDP) {#qgroundcontrol-setup-udp}

1. **Conéctate al WiFi de la Backpack**:
    - Conecta tu dispositivo a la red WiFi de la TX Backpack
    - SSID: `ExpressLRS TX Backpack XXXXXX`
    - Contraseña: `expresslrs`
    - O conéctate a tu red doméstica si usas modo STA

1. **Activa Auto-Connect**:
    - Abre QGroundControl
    - Haz clic en el **icono Q** (Application Settings)
    - Selecciona **Comm Links**
    - Activa el toggle de auto-connect para UDP (debería estar activado por defecto a menos que lo hayas desactivado)
    - QGroundControl debería conectarse automáticamente y recibir telemetría tan pronto como tu Backpack comience a enviarla

## Mejores prácticas y consejos {#best-practices-and-tips}

### Elegir las tasas de paquetes {#choosing-packet-rates}

Para MAVLink, las tasas de paquetes más altas proporcionan mejores velocidades de datos de telemetría.

Ajustes sugeridos:

- **2.4GHz**: Las mejores velocidades se lograrán con la tasa de paquetes F1000. Recomendamos que uses F1000 o 333Hz Full para la descarga inicial de parámetros y cualquier subida de misión. Cuando estés listo para volar, cambia a 333Hz Full (o 250Hz, etc.) para mayor alcance a tasas de datos más lentas.
- **Banda doble**: Las mejores velocidades se lograrán con la tasa de paquetes K1000. Recomendamos que uses K1000 para la descarga inicial de parámetros y cualquier subida de misión. Cuando estés listo para volar, cambia a 200Hz Full (si quieres la banda de 900MHz) para mayor alcance a tasas de datos más lentas. Alternativamente, cambia a 333Hz Full (si quieres la banda de 2.4GHz).
- **Banda única 900MHz**: Las tasas de paquetes heredadas de 900MHz NO son recomendadas. Si insistes en usar estas tasas / hardware, sugerimos que uses la tasa de paquetes máxima de 200Hz.

### Rendimiento por modo RF {#throughput-per-rf-mode}

Las tablas de abajo dan la capacidad de datos MAVLink estimada para cada tasa de paquetes, usando los nombres de tasa de paquetes tal como aparecen en el script Lua de ELRS. Las tasas más altas y los modos *Full* (que usan el paquete sobre el aire más grande de 13 bytes) llevan más datos MAVLink.

La columna **Uplink (TX→RX)** asume que también se están enviando canales RC (el caso normal), donde MAVLink comparte el enlace ascendente con los paquetes RC. La columna **Uplink (no RC)** es la tasa más alta disponible al ejecutar en modo independiente sin mando/RC, de modo que el enlace ascendente completo está disponible para MAVLink.

#### 2.4GHz {#24ghz}

| Tasa de paquetes | Sensibilidad RX | Paquete OTA | Enlace descendente (RX→TX) | Enlace descendente (Gemini)[^gemini] | Enlace ascendente (TX→RX) | Enlace ascendente (sin RC) | Conjuntos de chips      |
|-------------|:--------------:|:----------:|:----------------:|:--------------------------:|:--------------:|:--------------:|----------------|
| 50Hz        |   -115 dBm     |    8 B     |    ~110 B/s      |         ~225 B/s           |    ~60 B/s     |    ~120 B/s    | SX128x, LR1121 |
| 100Hz Full  |   -112 dBm     |   13 B     |    ~435 B/s      |         ~870 B/s           |   ~220 B/s     |    ~445 B/s    | SX128x, LR1121 |
| 150Hz       |   -112 dBm     |    8 B     |    ~350 B/s      |         ~700 B/s           |   ~180 B/s     |    ~360 B/s    | SX128x, LR1121 |
| 250Hz       |   -108 dBm     |    8 B     |    ~590 B/s      |        ~1175 B/s           |   ~300 B/s     |    ~595 B/s    | SX128x, LR1121 |
| 333Hz Full  |   -105 dBm     |   13 B     |   ~1470 B/s      |        ~2935 B/s           |   ~735 B/s     |   ~1475 B/s    | SX128x, LR1121 |
| 500Hz       |   -105 dBm     |    8 B     |   ~1185 B/s      |        ~2370 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x, LR1121 |
| F500        |   -104 dBm     |    8 B     |   ~1185 B/s      |        ~2370 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x         |
| F1000       |   -104 dBm     |    8 B     |   ~2375 B/s      |        ~4755 B/s           |  ~1190 B/s     |   ~2385 B/s    | SX128x         |
| D250        |   -104 dBm     |    8 B     |    ~595 B/s      |        ~1190 B/s           |   ~300 B/s     |    ~595 B/s    | SX128x         |
| D500        |   -104 dBm     |    8 B     |   ~1190 B/s      |        ~2375 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x         |
| K1000       |   -103 dBm     |    8 B     |   ~2375 B/s      |        ~4755 B/s           |  ~1190 B/s     |   ~2385 B/s    | LR1121         |
| DK500       |   -103 dBm     |    8 B     |   ~1190 B/s      |        ~2375 B/s           |   ~595 B/s     |   ~1190 B/s    | LR1121         |
| DK250       |   -103 dBm     |    8 B     |    ~595 B/s      |        ~1190 B/s           |   ~300 B/s     |    ~595 B/s    | LR1121         |

#### 900MHz {#900mhz}

| Tasa de paquetes | Sensibilidad RX | Paquete OTA | Enlace descendente (RX→TX) | Enlace descendente (Gemini)[^gemini] | Enlace ascendente (TX→RX) | Enlace ascendente (sin RC) | Conjuntos de chips      |
|-------------|:--------------:|:----------:|:----------------:|:--------------------------:|:--------------:|:--------------:|----------------|
| 25Hz        |   -123 dBm     |    8 B     |     ~50 B/s      |         ~105 B/s           |    ~30 B/s     |     ~60 B/s    | SX127x, LR1121 |
| 50Hz        |   -120 dBm     |    8 B     |    ~110 B/s      |         ~225 B/s           |    ~60 B/s     |    ~120 B/s    | SX127x, LR1121 |
| D50Hz       |   -112 dBm     |    8 B     |    ~115 B/s      |         ~235 B/s           |    ~60 B/s     |    ~120 B/s    | SX127x, LR1121 |
| 100Hz       |   -117 dBm     |    8 B     |    ~230 B/s      |         ~460 B/s           |   ~120 B/s     |    ~240 B/s    | SX127x, LR1121 |
| 100Hz Full  |   -112 dBm     |   13 B     |    ~435 B/s      |         ~870 B/s           |   ~220 B/s     |    ~445 B/s    | SX127x, LR1121 |
| 200Hz       |   -112 dBm     |    8 B     |    ~470 B/s      |         ~940 B/s           |   ~240 B/s     |    ~475 B/s    | SX127x, LR1121 |
| 200Hz Full  |   -111 dBm     |   13 B     |    ~880 B/s      |        ~1760 B/s           |   ~445 B/s     |    ~885 B/s    | LR1121         |
| 250Hz       |   -111 dBm     |    8 B     |    ~590 B/s      |        ~1175 B/s           |   ~300 B/s     |    ~595 B/s    | LR1121         |
| K1000 Full  |   -101 dBm     |   13 B     |   ~4420 B/s      |        ~8845 B/s           |  ~2215 B/s     |   ~4430 B/s    | LR1121         |

#### Banda doble (LR1121) {#dual-band-lr1121}

La banda doble siempre ejecuta Gemini (un radio por banda), así que las cifras de enlace descendente de abajo ya incluyen la duplicación.

| Tasa de paquetes | Sensibilidad RX | Paquete OTA | Enlace descendente (RX→TX) | Enlace ascendente (TX→RX) | Enlace ascendente (sin RC) | Conjuntos de chips      |
|-------------|:--------------:|:----------:|:----------------:|:--------------:|:--------------:|----------------|
| 100Hz Full  |   -112 dBm     |   13 B     |    ~870 B/s      |   ~220 B/s     |    ~445 B/s    | LR1121 (dual)  |
| 150Hz       |   -112 dBm     |    8 B     |    ~700 B/s      |   ~180 B/s     |    ~360 B/s    | LR1121 (dual)  |

??? info "Cómo se calculan estos números"
    El modo MAVLink fuerza un ratio de telemetría 1:2, así que la mitad de todos los slots de paquetes son el enlace descendente (telemetría) y la mitad son el enlace ascendente. En el enlace ascendente, los paquetes de datos MAVLink se alternan con los paquetes de canales RC, y los datos del enlace ascendente solo se confirman en los paquetes de telemetría — así que el enlace ascendente obtiene aproximadamente un cuarto de los slots mientras que el enlace descendente obtiene la mitad.

    Por modo, con tasa de paquetes efectiva `F = 1e6 / (interval_us × numOfSends)`, carga OTA `P` = 5 bytes (paquete de 8 bytes) o 10 bytes (paquete *Full* de 13 bytes), y ráfaga de telemetría `B = TLMBurstMaxForRateRatio(1e6/interval_us, 2)`:

    ```
    U(P)  = 62 / ceil(64 / P)                     # 2-byte message header + partial-chunk framing
    P_dl  = ((P - 4) + B·P) / (B + 1)             # one LinkStats frame (4 B) per B data frames

    Downlink [B/s]       = (F / 2) · U(P) · (P_dl / P)
    Downlink (Gemini)    = 2 · Downlink        # two radios send different halves
    Uplink [B/s]         = (F / 4) · U(P)     # shared with RC channel packets
    Uplink (no RC) [B/s] = (F / 2) · U(P)     # standalone, full uplink available
    ```

    El acuse de recibo es el único bit `stubbornAck` llevado en la cabecera de cada paquete (sin bytes extra).

[^gemini]: Tasa de enlace descendente en hardware de doble radio ejecutando el modo **Gemini** (necesita dos radios de la misma banda y el modo de antena Gemini). Los dos radios envían mitades diferentes del flujo de telemetría en lugar de copias redundantes, duplicando el enlace descendente. El enlace ascendente no se ve afectado. Los modos de banda doble siempre ejecutan Gemini, así que sus cifras de enlace descendente ya incluyen esto.

## Funciones avanzadas {#advanced-features}

### System IDs de MAVLink (opcional) {#mavlink-system-ids-optional}

MAVLink usa System IDs (SysID) para identificar diferentes dispositivos en la red. ExpressLRS te permite configurar estos IDs para que coincidan con tu configuración:

- **Source SysID**: El System ID que el receptor ExpressLRS usa cuando actúa como una GCS (Ground Control Station). El valor predeterminado es `255`, que es el ID estándar de GCS.
- **Target SysID**: El System ID de tu controlador de vuelo/vehículo. El valor predeterminado es `1`, que es el ID estándar de vehículo.

    !!! info "Cuándo cambiar los System IDs"
        En la mayoría de los casos, los valores predeterminados (Source: 255, Target: 1) funcionan perfectamente. Puede que necesites cambiarlos si:
        
        - Tienes múltiples vehículos en la misma red MAVLink
        - Tu controlador de vuelo usa un System ID no estándar
        - Estás integrando con otros dispositivos MAVLink (ordenadores acompañantes, gimbals, etc.)

**Para configurar los System IDs:**

1. Establece el receptor en modo MAVLink (como se describió arriba)
1. Enciende el TX y el RX para que estén enlazados (LED fijo en el RX)
1. Abre el script Lua de ELRS, navega a `Other Devices` y selecciona tu receptor
1. Establece `Target SysID` para que coincida con el System ID de tu vehículo (típicamente `1`)
1. Establece `Source SysID` a tu System ID de GCS preferido (típicamente `255`)
1. Guarda y reinicia

El receptor ahora usará estos IDs para toda la comunicación MAVLink, asegurando el enrutamiento adecuado de mensajes en redes MAVLink complejas.

### Modo de radio de telemetría independiente {#standalone-telemetry-radio-mode}

Los módulos TX ExpressLRS pueden usarse como radios de telemetría independientes, similares a las radios SiK tradicionales, **sin requerir una conexión a un mando**. Este modo es útil para:

- Vuelos de largo alcance con ala fija donde solo necesitas telemetría (control RC separado)
- Pruebas y configuración en banco
- Misiones autónomas donde no se necesita control RC

### Cómo usar el modo independiente {#how-to-use-standalone-mode}

1. Antes de usar el módulo TX de forma independiente, necesitarás configurar la tasa de paquetes, potencia RF, etc. usando un mando y el script Lua de ELRS. También puedes establecer la opción `Link Mode` en `MAVLink` si quieres, aunque esto no es estrictamente necesario ya que el TX detectará MAVLink y cambiará este ajuste automáticamente.

    !!! danger "¡IMPORTANTE!"
        Asegúrate de estar usando el Model ID 0 en EdgeTX cuando hagas esta configuración. ELRS usa los ajustes que están asociados con el Model ID 0 cuando no hay ningún mando conectado.

1. Conecta el módulo TX a tu ordenador vía USB (no se necesita mando)

1. Enciende tu aeronave con el receptor

1. Configura tu software GCS (Mission Planner, QGroundControl, etc.) para usar el puerto COM del módulo TX a `460800` baud

1. Haz clic en conectar en tu GCS. El módulo TX **detectará automáticamente** los paquetes MAVLink de tu software GCS e iniciará el enlace

    - El módulo monitorea la conexión USB para tráfico MAVLink entrante
    - Cuando se detectan paquetes MAVLink, automáticamente inicia el enlace de radio

1. El módulo ahora funciona como una radio de telemetría bidireccional, reenviando MAVLink entre tu GCS y la aeronave

### Estadísticas MAVLink de la TX Backpack {#tx-backpack-mavlink-statistics}

Al usar reenvío WiFi a través de la TX Backpack, la Backpack rastrea estadísticas adicionales y las muestra en el WebUI de la Backpack, en la pestaña MAVLink (ve a `http://10.0.0.1`, o `http://elrs_txbp.local/` si usas WiFi doméstico).

- **Paquetes de enlace descendente**: Conteo de mensajes MAVLink de la aeronave a la GCS
- **Paquetes de enlace ascendente**: Conteo de mensajes MAVLink de la GCS a la aeronave  
- **Paquetes descartados**: Número de mensajes con huecos en el número de secuencia (indica problemas del enlace RF)
- **Desbordamientos de buffer**: Número de veces que el buffer de 16 mensajes se llenó (indica demasiada telemetría para el ancho de banda disponible)

Estas estadísticas ayudan a diagnosticar problemas de rendimiento.
