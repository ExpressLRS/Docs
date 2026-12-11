---
template: main.html
description: Archivo de defines de firmware eliminados o sustituidos, con su versión de eliminación y sus reemplazos.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note
    Esta página contiene antiguos user_defines.txt que han sido eliminados o sustituidos por nuevos defines.

Los nuevos elementos deben añadirse al principio de la lista, de modo que la última entrada aquí sea la más antigua. El orden de cada entrada debe ser `[code]definename[/code]` seguido del texto original de la documentación, terminando con un párrafo aparte "**ELIMINADO** [versión] [reemplazo o motivo de la eliminación]".

## Defines obsoletos {#obsolete-defines}

```
USE_DIVERSITY
```
Activa la diversidad de antenas conmutadas en los RX que la admiten. Es seguro dejarla activada en hardware sin diversidad, excepto en compilaciones DIY donde no se soldó el switch RF.

{++**ELIMINADO** 3.0. La diversidad es ahora una opción del receptor, cambiada vía Lua para dispositivos que la admiten en hardware.++}

```
DYNPOWER_THRESH_UP=15
DYNPOWER_THRESH_DN=21
```
Cambia los umbrales de RSSI usados por el algoritmo de Dynamic Power. Si la media móvil de RSSI está por debajo de `DYNPOWER_THRESH_UP` dBm desde el límite de sensibilidad, el algoritmo aumentará la salida de potencia en un paso. Igualmente, si el RSSI está por encima de `DYNPOWER_THRESH_DN` desde el límite de sensibilidad, la potencia se disminuirá en un paso.

{++**ELIMINADO** 3.0. El algoritmo de potencia dinámica usa SNR, que se define por tasa, por lo que los umbrales son más complicados que 2 defines.++}

```
NO_SYNC_ON_ARM
```
**no sync on arm** no transmite paquetes de sincronización mientras está armado. Esto es útil para carreras, ya que hay menos tiempo y paquetes desperdiciados 🗑️ enviando paquetes de sincronización (un paquete cada 5 segundos si está conectado). **SIN EMBARGO** si estás haciendo largo alcance serio ⛰️, mantén esto desactivado porque, en caso de un failsafe sostenido, el enlace no se puede recuperar mientras está armado.

AUX1 es el canal que ExpressLRS usa para detectar "ARMED", y esta función asume que un **valor bajo del switch de armado significa desarmado, y un valor alto, armado**. OpenTX puede invertir tu switch si prefieres que esté invertido mecánicamente. Lo mejor es no activar no sync on arm cuando estás configurando ExpressLRS por primera vez, ya que puede ser una fuente de confusión.

{++**ELIMINADO** 3.0. Reemplazado con el modo de telemetría "Race", que también desactiva el envío de SYNC en arm.++}

```
FEATURE_OPENTX_SYNC
FEATURE_OPENTX_SYNC_AUTOTUNE
```

Estas funciones habilitan **menor latencia** 🏃‍♂️ y **offset** desde la radio OpenTX hacia el TX. La primera es menor latencia, que debería mantenerse activada. La segunda es más experimental y puede reducir el offset desde la radio ajustándolo lo más cerca posible de `0`, pero es experimental (incluso en 1.0) y lo mejor es dejarla desactivada.

Ambas requieren [OpenTX `2.3.12`](https://www.open-tx.org/) o superior. Para instalarlo, tendrás que usar la aplicación OpenTX companion.

Los usuarios de radios Deviation, como los que tienen la T8SG v2/v3, deberían desactivar esta función.

También puedes usar [EdgeTX](https://github.com/EdgeTX/edgetx).

{++**ELIMINADO** Después de 2.2.0. Los paquetes de sincronización siempre se enviaban independientemente de si esto estaba activado, pero el offset de sincronización estaría simplemente mal si no se definía.++}

```
USE_ESP8266_BACKPACK
```
Esto habilita la comunicación con la **[ESP Backpack](../hardware/backpack/esp-backpack.md)** para actualizaciones sobre el aire (`env:FrSky_TX_R9M_via_WiFi`) 🖥️ y debugging vía WebSocket 🔍. Descomentado de forma predeterminada, no necesita ser cambiado.

{++**ELIMINADO** desarrollo 2.0. Reemplazado con USE_TX_BACKPACK.++}

```
#-DHYBRID_SWITCHES_8
```
Cambia cómo se envían los canales AUX sobre el aire. La opción predeterminada es Normal Mode con 8x switches de 2 posiciones de baja latencia. Activar `HYBRID_SWITCHES_8` cambia esto a 1x 2-pos + 6x 7-pos + 1x 16-pos, con solo el de 2 posiciones siendo de baja latencia. En Normal Mode, todos los switches se envían con cada paquete; en Hybrid Mode, solo AUX1 se envía con cada paquete y el resto se rotan. Nota: El modo de switch DEBE coincidir entre el RX y el TX. Una explicación detallada de las diferencias entre las dos opciones se puede encontrar en [Switch Modes](switch-config.md), pero
  1. Si solo se necesitan switches de dos posiciones, y deben actualizarse lo más rápido posible: Normal Mode
  2. Casi todo el mundo: Hybrid Mode (Pon ARM en AUX1)

{++**ELIMINADO** desarrollo 2.0, todos los modos de switch están disponibles vía configuración Lua. HYBRID_SWITCHES_8 está siempre activado / disponible.++}

```
#-DENABLE_TELEMETRY
```
Activa el soporte de telemetría avanzada. Esta opción debe activarse tanto en **TX** como en **RX**. Se admiten los siguientes mensajes de telemetría:

* GPS
* BATTERY_SENSOR
* ATTITUDE
* DEVICE_INFO
* FLIGHT_MODE
* MSP_RESP

!!! note
    Aumenta la tasa de telemetría con el script Lua de ExpressLRS. Aumenta la tasa hasta que desaparezcan las advertencias de sensor perdido. Es normal configurarlo hasta 1:16 con tasa de refresco de 200 Hz.

!!! note
    Debe activarse junto con **HYBRID_SWITCHES_8**.

{++**ELIMINADO** desarrollo 2.0, ENABLE_TELEMETRY está siempre activado. Advanced Telemetry solo se enviará si se reciben mensajes de telemetría del FC.++}

```
-DUSE_500HZ
```
Esto habilita el modo 500Hz para RX y TX de 2.4 GHz. El inconveniente es que tienes que renunciar al modo 25Hz para añadir el modo 500Hz. Requiere [OpenTX 2.3.12 o posterior](https://www.open-tx.org/2021/06/14/opentx-2.3.12), [EdgeTX](https://github.com/EdgeTX/edgetx) o un firmware de radio que tenga CRSFShot o Mixer Sync.

{++**ELIMINADO** 1.0.0-RC9, esta opción ahora está siempre activada y, a su vez, 25Hz ha sido descartado/eliminado.++}

```
-DUSE_UART2
```
Esto habilita la integración con el **[FENIX rx5805 pro-diversity module](https://github.com/JyeSmith/FENIX-rx5808-pro-diversity)** de Jye

{++**ELIMINADO** En algún lugar del ciclo 1.0.0-RC. Función eliminada.++}

```
-DFAST_SYNC
```
Una opción que añade una sincronización inicial más rápida, cambiando el tiempo que el receptor espera una conexión en cada modo mientras no está conectado. Esta opción ahora es la predeterminada, pero desactivarla puede ayudar a sincronizar a tasas de paquetes más bajas (50Hz y por debajo).

{++**ELIMINADO** 1.0.0-RC2 la sincronización inicial fue reemplazada con una espera de un período FHSS completo++}

````
#-DR9M_UNLOCK_HIGHER_POWER
````
{++**ELIMINADO** 1.0.0-RC1 reemplazado con el genérico `-DUNLOCK_HIGHER_POWER`++}

```
#-DARM_CHANNEL=AUX1
```
Si estás usando un canal diferente al predeterminado **necesitas** editar 🔥 (o puede que no seas capaz de ganar sincronización de forma segura - el predeterminado se lista en `#DARM_CHANNEL` como AUX1, que es el canal 5).

NB Esta función asume que un valor bajo del switch de arm es desarmado, y un valor alto es armado. Si tienes el switch de arm invertido, no funcionará correctamente y el enlace no se establecerá. Por esta razón, puede ser mejor no activar no sync on arm cuando estás configurando ExpressLRS por primera vez, ya que puede ser una fuente de confusión.

{++**ELIMINADO** 1.0.0-RC1 AUX1 es **siempre** el switch de arm ahora, ya no configurable++}

```
#-DLOCK_ON_50HZ
```
`LOCK_ON_50HZ` bloquea el RX en modo `50Hz` desde el encendido. (Solo recomendado para largo alcance, y parcialmente redundante con la función anterior.) Fusionado en [Pull 143](https://github.com/ExpressLRS/ExpressLRS/pull/143)

{++**ELIMINADO** 1.0.0-RC1 no se seguro por qué esto fue eliminado++}

```
-DAUTO_WIFI_ON_BOOT
```
{++**ELIMINADO** 1.0.0-RC1 reemplazado con `-DAUTO_WIFI_ON_INTERVAL=X`++}
