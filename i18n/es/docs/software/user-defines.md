---
template: main.html
description: Los User Defines son flags de firmware similares a las Firmware Options. Puedes usar estos defines con el Manual Mode en el ExpressLRS Configurator.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

Con más funciones siendo añadidas consistentemente, [`./src/user_defines.txt`](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/user_defines.txt) se ha vuelto complicado 🤷‍♂️. ¡Así que lo vamos a desglosar! 🔨

!!! info

    Esta es la lista completa de los User Defines actualmente soportados y te ayudará si pretendes compilar el firmware usando la [Toolchain](toolchain-install.md) o el modo manual en el ExpressLRS Configurator.

## Introducción a los Defines {#defines-101}

- Si se usan en el Configurator Manual Mode o en user_defines.txt, el valor debe comenzar con `-D`. Ejemplo: `NO_SYNC_ON_ARM` sería `-DNO_SYNC_ON_ARM`.
- Una definición de usuario que comienza con `#` está "comentada", es decir, no está activa.

## Binding Phrase {#binding-phrase}

```
MY_BINDING_PHRASE="default ExpressLRS binding phrase"
```
!!! Important
    Este paso es simple pero **importante**. Tanto el TX como el RX NECESITAN tener la misma binding phrase o **ExpressLRS NO FUNCIONARÁ**. Cualquier persona que use la misma binding phrase que tú podrá controlar tu modelo, así que sé único. Establece algo memorable, y limítate a frases alfanuméricas conformes al alfabeto latino<sup>*</sup>.

Los receptores flasheados con builds de firmware que no tienen binding phrases activadas admitirán y requerirán el método de vinculación tradicional. 📜 Para hardware ESP/ESP32, este valor también puede cambiarse a través del WebUI.

Esta función puede, pero no debe, usarse como función de model match (para bloquear un transmisor específico único a un receptor específico único). Para ese uso, la [opción Model Match](model-config-match.md#model-match).

<small><sup>*</sup> Esta frase se hashea con md5 y se integra en el binario que vas a flashear.</small>

## Dominio regulatorio {#regulatory-domain}

```
Regulatory_Domain_AU_915
Regulatory_Domain_EU_868
Regulatory_Domain_AU_433
Regulatory_Domain_EU_433
Regulatory_Domain_FCC_915
Regulatory_Domain_ISM_2400
```
Este es relativamente simple - activa el dominio regulatorio en el que te encuentres. `EU 868` 🇪🇺 es conforme con la frecuencia pero **no** es conforme con LBT 👂. Todas las demás bandas son casi conformes 👿 pero puede que no sean plenamente conformes para tu dominio regulatorio.

```
TLM_REPORT_INTERVAL_MS=240LU
```
El módulo TX envía la telemetría LinkStats a OpenTX con frecuencia para hacer saber al mando que la conexión sigue activa y reducir los avisos de "Telemetry Lost". Reducir este valor puede reducir avisos causados por errores del mando a tasas de baud más altas. Esto solo afecta la conexión del módulo TX al mando y no hace nada con la conexión de telemetría desde el receptor. El valor predeterminado es **240LU**. Al cambiar este valor, añade el sufijo **LU** a tu valor de milisegundos. Por ejemplo, para especificar una tasa de actualización de LinkStats de 100ms, tienes que introducirlo así: **100LU**.

## Límite de potencia de salida {#output-power-limit}

````
UNLOCK_HIGHER_POWER
````
Por defecto, la potencia máxima del hardware está limitada a lo que puede emitir de forma segura sin enfriamiento extra. Algunos hardware soportan aumentar la potencia activando la opción siguiente. Consulta la página de [hardware soportado](../hardware/hardware-selection.md) para ver si esto está disponible y qué modificaciones de enfriamiento se pueden hacer. Al activar esto, estás arriesgando daños permanentes a tu hardware, a veces incluso cuando añades enfriamiento extra. Por ejemplo, los módulos R9M se quemarán sin enfriamiento.

## Opciones de rendimiento {#performance-options}

```
LOCK_ON_FIRST_CONNECTION
```
RF Mode Locking - Cuando el RX está esperando una conexión, recorre todas las tasas disponibles esperando una conexión en cada una. Por defecto, ExpressLRS volverá a este modo después de una desconexión (failsafe). Si se usa `LOCK_ON_FIRST_CONNECTION`, ELRS no recorrerá las tasas después de una desconexión, sino que simplemente se quedará en la tasa que fuera de la última conexión. Esto hace que el restablecimiento de la conexión sea rápido, porque el RX siempre está escuchando a la tasa adecuada. Esto es generalmente lo que todo el mundo quiere, pero hay utilidad en poder cambiar el TX a la tasa más baja para conseguir más alcance al restablecer un enlace con un modelo derribado, lo cual no puede suceder si el RX está bloqueado en la tasa anterior.

Al recorrer las tasas, el RX empieza con la tasa de paquetes más rápida y va bajando hasta la más lenta, luego repite. Espera `PACKET_INTERVAL * PACKS_PER_HOP * HOP_COUNT * 1.1` en cada tasa. Ejemplo: 4ms * 4 * 80 * 1.1 = 1.408s para 250Hz. La duración se extiende 10x si se recibe un paquete válido durante ese tiempo. Incluso con `LOCK_ON_FIRST_CONNECTION`, la tasa se puede cambiar cambiando la tasa del TX usando ELRS.lua mientras está conectado, o reiniciando el RX.

```
FAN_MIN_RUNTIME=30
```
Para dispositivos TX con ventiladores, FAN_MIN_RUNTIME mantiene el ventilador funcionando incluso después de que el nivel de potencia haya caído por debajo del Fan Threshold configurado. Esto evita que el ventilador se encienda y apague cada pocos segundos si el nivel de potencia está cambiando constantemente. El valor predeterminado es 30 segundos si no se define, el valor puede ser 0-254. Siempre hay una breve pausa antes de que el ventilador se active, que no se puede desactivar.

## Opciones de compatibilidad {#compatibility-options}

```
UART_INVERTED
```
Esto **solo funciona** con TXes basados en `ESP32` (no funcionará con módulos sin inversión/no-inversión integrada), pero habilita la compatibilidad con radios que emiten CRSF invertido, como la FrSky QX7, TBS Tango 2, RadioMaster TX16S. Querrás mantener esto activado en la mayoría de los casos. Si tu radio es una T8SG V2 o usas firmware Deviation, apaga esta configuración.

```
RCVR_INVERT_TX
```
Esto **solo funciona** con RXes basados en `ESP8266/ESP8285`. Invierte el pin TX en el código del receptor para permitir que se use un pin RX invertido en el controlador de vuelo (usualmente etiquetado como entrada SBUS o RXI). Salida CRSF invertida. El pin RX (telemetría) no se ve afectado. Update via_BetaflightPassthrough no funcionará, solo via_Wifi. Ten en cuenta que solo porque esta descripción incluye la palabra SBUS, no significa que el RX emitirá SBUS. Sigue siendo protocolo CRSF, solo invertido, así que CRSF debería seguir siendo el protocolo de receptor seleccionado en el software del controlador de vuelo.

```
RCVR_UART_BAUD=420000
```
Usa una tasa de baud personalizada en el receptor en lugar de los 420000 baud predeterminados. Esto es útil para un FC KISS v1 (que funciona a 400000) o cualquier otra baud poco común, como 115200 para interactuar con un Arduino.

```
USE_R9MM_R9MINI_SBUS
```
**Esto no activa el protocolo SBUS** simplemente cambia el pin usado para la comunicación desde esos dos pines laterales (A9 y A10) para usar el pin etiquetado "SBUS" en el RX, que está invertido. Esto es útil para `F4 FCs` que solo tienen una entrada RX de receptor invertida. 🔼. Esto es solo en una dirección, así que también pierdes el enlace de bajada de telemetría a tu radio, así como el flasheo passthrough. Activar esto enciende la salida del protocolo CRSF en el pin `S.BUS` 🚌 de tu `R9MM/R9Mini`. `set serialrx_inverted = ON` también puede ser necesario dentro de Betaflight 🐝 para compatibilidad

## Opciones de red {#network-options}

```
AUTO_WIFI_ON_INTERVAL=30
```
⚠️ Debe definirse si planeas actualizar tu RX sobre WiFi sin usar un botón en el RX ⚠️ Esto activará automáticamente el WiFi 📶 en **cualquier módulo** que tenga un `ESP8285` si no se establece conexión TX después de N segundos del arranque (el 30 es el tiempo). Esto permite enviar actualizaciones de firmware al RX conectándose a su red WiFi y visitando `http://10.0.0.1`.

```
HOME_WIFI_SSID
HOME_WIFI_PASSWORD
```

Estas opciones establecen el acceso a la red doméstica para tu hardware con WiFi. Con estos ajustes, los dispositivos intentarán conectarse a tu red WiFi existente cuando hagas clic en "(WiFi) Update" en el script Lua de ExpressLRS (para algunos módulos TX) o automáticamente después de tu tiempo de intervalo establecido. Una vez que los dispositivos se conecten a tu WiFi doméstico, la página de actualización puede accederse desde cualquier lugar, desde cualquier dispositivo en la misma red. La página de actualización WiFi del módulo TX se puede alcanzar usando la dirección http://elrs_tx.local, mientras que la página de actualización de los receptores se puede alcanzar vía http://elrs_rx.local.

El modo WiFi intentará primero conectarse a la red especificada antes de recurrir a crear una nueva red WiFi. La red doméstica también se puede modificar desde el sitio web.

## Otras opciones {#other-options}

```
JUST_BEEP_ONCE
MY_STARTUP_MELODY="<music string>|<bpm>|<semitone offset>" -or-
MY_STARTUP_MELODY="<rtttl string>"
```
Para TXes como el R9M, esto establece si el TX solo pita una vez **versus** reproducir una canción de inicio. Actualmente, está configurado para reproducir la canción de inicio 🎼, pero si no lo prefieres, descomenta esto para apagarlo. ✖️

Para todas tus necesidades de personalización, usa `DMY_STARTUP_MELODY` para definir tu propia canción de inicio usando la sintaxis BLHeli32 o RTTTL. Para BLHeli32, los parámetros `music string` y `bpm` son requeridos, mientras que `semitone offset` es opcional para transponer toda la melodía arriba o abajo por la cantidad de semitonos definida.

Por ejemplo, las melodías BLHeli32 están disponibles en [el canal de youtube de Rox Wolf](https://www.youtube.com/playlist?list=PL_O0XT_1mZinetucKyuBUvkju8P7DEg-v), aunque puede que se requiera algo de experimentación. :musical_note: Para escribir tu propia melodía, **[esto (Sheet Music 101)](https://github.com/nseidle/AxelF_DoorBell/wiki/How-to-convert-sheet-music-into-an-Arduino-Sketch)** y **[esto (BLHeli Piano)](https://dra6n.github.io/blhelikeyboard.github.io/)** son recursos útiles.

El proceso de compilación también admite cadenas de timbre formateadas RTTTL. Las melodías RTTTL están delimitadas por dos puntos `:` y empiezan con una descripción, versus el estilo BLHeli con tuberías `|`. p. ej. `Mario:d=4,o=5,b=100:32p,16e6,16e6,16p,16e6,16p,16c6,16e6,16p,16g6,8p,16p,16g`

```
DISABLE_STARTUP_BEEP
```
Desactiva la secuencia de pitidos al inicio del TX, pero el TX seguirá pitando cuando se adquiera la conexión CRSF

```
DISABLE_ALL_BEEPS
```
Desactiva todos los pitidos del zumbador del TX en cualquier estado

```
USE_TX_BACKPACK
```
Habilita el código para hablar con una [backpack ESP8266](https://github.com/ExpressLRS/Backpack) conectada en el módulo TX, y los parámetros Lua asociados. El target del dispositivo debería habilitar esto automáticamente para dispositivos que vienen con esto integrado, pero se puede añadir a cualquier dispositivo. La backpack TX permite la integración inalámbrica con módulos VRX y el espejado de telemetría planificado sobre WiFi.

## Opciones de debug {#debug-options}

```
DEBUG_LOG
```
Activa mensajes de debug, enviados al UART de la TX Backpack si está disponible o si no directamente a la UART CRSF principal (como en el receptor).

```
DEBUG_LOG_VERBOSE
```
Usa para ver logging de debug detallado (cosas spammy)

```
DEBUG_RX_SCOREBOARD
```
Imprime una letra por cada paquete recibido o perdido (debugging del receptor)

```
DEBUG_CRSF_NO_OUTPUT
```
No envíes mensajes CRSF sobre la UART CRSF (solo receptor). Usado para ver solo logging y no logging mezclado con CRSF.

```
DEBUG_RCVR_LINKSTATS
```
Imprime una línea de log por cada paquete de canales recibido en el RX `ID,Antenna,RSSI,LQ,SNR,PWR,FHSS,TimingOffset`. El ID se genera en el lado del TX y sobrescribe CH1-CH4 e incrementa una vez por cada paquete de canales. Escribe directamente a Serial, y no requiere DEBUG_LOG. Flashea tanto el TX como el RX con esto activado para usarlo si se requiere el ID.

```
DEBUG_FREQ_CORRECTION
```
Habilita el informe de FreqCorrection RF en las LinkStatistics de SNR del receptor, también disminuye la tasa de paquetes en Team2.4 por el tiempo adicional necesario para incluir la cabecera del paquete / habilitar FreqCorrection. El valor actual de FreqCorrection se informará en RSNR en los LinkStats escalado de -127 a +127, donde 127 es la desviación máxima permitida. 200kHz para Team2.4, 100kHz para Team900. La potencia dinámica debe estar en OFF, o si no se ajustará basándose en el FreqCorrection informado en SNR. **Tanto el TX como el RX deben tener esta definición activada, de lo contrario no se vincularán.**

## user_defines obsoletos {#obsolete-user_defines}

Consulta los [user_defines obsoletos](obsolete-defines.md)
