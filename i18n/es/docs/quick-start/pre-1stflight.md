---
template: main.html
description: ¿Qué es el Bench Test? ¿Cómo configurar Aux1 para el Arming? ¿RSSI dBm y Link Quality en el OSD? ¿Configurar la telemetría de ExpressLRS? ¡Estás en el lugar correcto!
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Antes de tu primer vuelo con ExpressLRS, puede que quieras hacer algunos ajustes en tu configuración para disfrutar de una experiencia ExpressLRS agradable y sin contratiempos.

## Modos {#modes}

De forma predeterminada, ExpressLRS usa bits limitados para los switches AUX (1 bit para AUX1, y 3-4 bits para los otros canales AUX), lo que da como resultado resoluciones muy gruesas de hasta 8 o 16 posiciones para Betaflight/INAV en los canales AUX. En la mayoría de los casos, es suficiente (especialmente en un multirrotor), pero si necesitas una resolución más fina, activar la opción de Switch Mode **Wide** expande la resolución de AUX2-AUX8 hasta 128 posiciones. Para más información, lee la [página de modos de switch](../software/switch-config.md).

Una cosa importante que tener en cuenta es que Aux1 debería usarse como tu switch de Arming, con LOW (~1000us) como `disarmed` y HIGH (~2000us) como `armed`. AUX1 es el switch de baja latencia, enviado con cada paquete, y solo admite funcionamiento encendido/apagado (2 posiciones). ExpressLRS usa AUX1 para determinar si tu modelo está armado, y esta es la manera más fiable de poder decirle a tu modelo que se desarma. Si tu switch de arm está en otro canal aux, pueden pasar varios paquetes antes de que ese switch se transmita, y no hay garantía de que el receptor reciba ese paquete.

!!! warning "ADVERTENCIA" 
    Asegúrate de que tu **modo ARM está en el canal AUX1, y el estado armado está establecido en ~2000.**

<figure markdown>
![Modes](../assets/images/Modes.jpg)
</figure>

## RSSI y Link Quality {#rssi-and-link-quality}

Para que RSSI y Link Quality se muestren en el OSD, establece **RSSI Channel** y **RSSI_ADC** ambos en {==Disabled==}. Ambas configuraciones se encuentran en la pestaña Receiver.

<figure markdown>
![Pestaña Conf](../assets/images/ConfigurationTab.png)
</figure>

<figure markdown>
![Configuración de INAV](../assets/images/FC-rxconfig-INAV.png)
</figure>

En la pestaña OSD, usa los elementos **Link Quality** y **RSSI dBm value** (no "RSSI Value"). INAV lo ha puesto en la sección `CRSF RX Statistics`.

<figure markdown>
![OSD](../assets/images/OSD.jpg)
</figure>

Si deseas activar la advertencia de RSSI dBm, tendrás que cambiar el nivel de alarma usando `set osd_rssi_dbm_alarm = -100` en CLI. Un valor sensato es 5-10 más alto que la sensibilidad mostrada en ELRS.lua para el packet rate (p. ej. 250Hz=-108, así que -103 a -98 para la alarma).

Igualmente, si quieres cambiar el nivel de LQ Alarm, puedes usar el comando CLI `set osd_link_quality_alarm = x` con `x` como tu nivel de LQ Alarm. `60` es un buen valor para empezar.

Si estás usando DJI Goggles V1 o V2 (sin root/sin modificar), se requiere que uses "RSSI Value" como el elemento OSD. Por lo tanto tienes que decidir entre LQ o RSSI, seleccionando AUX11 (LQ) o AUX12 (RSSI) como RSSI Channel en la pestaña Receiver (consulta las imágenes anteriores).

Para sistemas FPV digitales con "Canvas Mode" o soporte OSD nativo completo vía MSP DisplayPort (Walksnail Avatar, HDZero, DJI O3), puedes tratar la configuración como cualquier configuración FPV analógica. Por lo tanto, NO tienes que establecer RSSI Channel (déjalo en disabled). 

Más información sobre las métricas de señal se puede encontrar en este gran [artículo sobre la salud de la señal](../info/signal-health.md).

## Prueba de banco {#bench-test}

<figure markdown>
![Prueba en mesa de ExpressLRS](../assets/images/BenchTest.jpg)
<figcaption>Prueba en mesa de ExpressLRS</figcaption>
</figure>

Arriba se muestra un Bench Test para determinar si estás recibiendo una buena señal de tu radio. Esto pretende darte información sobre si deberías revisar tus antenas (particularmente el Super 8 del R9) o si tienes buen hardware en general. 

- Establece tu módulo ExpressLRS al nivel de potencia más bajo usando el script Lua. El packet rate no importa mucho aquí.
- Pon tu radio a 1 m (3 ft) de tu receptor y enciéndelo. Asegúrate de que las antenas del receptor y del módulo TX están orientadas de la misma manera. (Puede que quieras desconectar tu VTX/Air Unit temporalmente, poner el VTX en pit mode, o tener un ventilador soplándolo).
- Usando tu OSD o la página Telemetry de tu radio, toma nota de los datos de telemetría RSSI dBm o 1RSS.

En el hardware de 900MHz, un valor de -20dBm o algo así es una buena indicación de que tu hardware funciona correctamente. En el hardware de 2.4GHz, alrededor de -40dBm hasta -25dBm debería estar bien. Si estás recibiendo números más bajos que estos (más cerca de 0 es más alto y mejor), esto son algunas cosas que podrías revisar:

- La antena del módulo ExpressLRS podría estar suelta. En algunas carcasas de módulo impresas en 3D, la impresión puede ser demasiado gruesa en la parte donde se conectaría el extremo RP-SMA/SMA del pigtail; si es así, aprieta la tuerca del RP-SMA/SMA para dejar a la antena algo más de espacio.
- El pigtail de la antena puede estar dañado o no estar conectado correctamente a la placa base del módulo.
- En receptores que usan antenas SMD, espera valores más bajos que los equipados con antenas de cable. Si el receptor con la antena SMD tiene termorretráctil, está encerrado en una cubierta de whoop, rodeado de piezas de carbono o enterrado dentro de un avión/ala fija, espera algo más de atenuación de la señal.
- La antena Super 8 de FrSky, con la que venían la mayoría de los R9M, es famosa por ser defectuosa o degradarse con solo unas semanas de uso. Reemplázala o, como solución temporal, suelda alrededor de toda la unión donde la malla del coax se encuentra con el RP-SMA. Otro punto de fallo es la conexión del coax a los elementos activos en sí. Parecería estar bien, pero debido al torsionado de la antena, la conexión podría cortarse.

<figure markdown>
![No es Super8](../assets/images/super8notsuper.jpg)
</figure>

<figure markdown>
![No es Super8, en serio](../assets/images/super8notsuper2.jpg)
<figcaption>Puntos de fallo comunes de la antena Super8</figcaption>
</figure>

- Comprueba que no falten componentes en tus receptores, como el filtro RF (se puede encontrar cerca de la antena o del UFL). Comprueba también que la antena SMD no esté rota o dañada y que esté soldada correctamente.

<figure markdown>
![filtro faltante](../assets/images/missingfilter.png)
</figure>

- La mayoría de los módulos DIY requieren mover la resistencia de 0 ohmios del E28 desde el lado de la antena PCB hacia el lado del UFL. Un puente de soldadura también funcionará perfectamente, pero asegúrate de que está en los pads correctos.
- Intercambia las antenas del receptor y/o del módulo TX; la mayoría de las antenas de receptor ExpressLRS usan conectores IPEX 1/UFL y, siempre que la sintonización de frecuencia de la antena sea adecuada para la frecuencia en la que estás, debería funcionar. También puedes usar antenas antiguas de router WiFi de 2.4GHz para tus módulos de 2.4GHz, pero evita las que son de banda dual. Además, asegúrate de que el conector de la antena es el adecuado (RP-SMA en los módulos R9; SMA en la mayoría de los módulos ExpressLRS comerciales)

## RC Link Preset (SOLO BETAFLIGHT) {#rc-link-preset-betaflight-only}
Para controladores de vuelo basados en Betaflight, hay disponibles 'RC Link Presets' que configuran el suavizado feedforward y los ajustes de enlace asociados según tu packet rate y tu caso de uso.

!!! Warning
    Usar ningún link preset, o usar el incorrecto para tu packet rate, puede resultar en ruido y jitter no deseado en el feedforward, lo que puede afectar al seguimiento del setpoint y por tanto a las características de vuelo.

Para instalar el 'RC Link Preset' correcto, sigue estos pasos en **Betaflight Configurator**:

1. Selecciona la pestaña **Preset**
1. En la pestaña de presets, selecciona **Save Backup** y guarda una copia de seguridad en un lugar seguro antes de aplicar ningún preset.
1. Busca 'ExpressLRS' y selecciona el Link Preset que coincida con tu [Packet Rate](transmitters/lua-howto.md#packet-rate-and-telemetry-ratio). Si no hay una coincidencia directa disponible, elige el preset más cercano por debajo de tu packet rate.

    ![Presets Home](../assets/images/preset_home.png)

1. Lee las opciones seleccionando la lista desplegable. NOTA: Todas son opcionales; si ninguna se aplica a tus circunstancias, está bien dejar todo sin marcar.

1. Selecciona 'Pick' para preparar el preset:

    ![Presets Pick](../assets/images/preset_pick.png)
    
1. Selecciona **Save and Reboot** para aplicar el preset:

    ![Presets Save](../assets/images/preset_save.png)

## Blackbox {#blackbox}

Blackbox es útil para evaluar el rendimiento del enlace RF durante un vuelo. Pon tu BB en modo de debug `RC_SMOOTHING_RATE`, lo que capturará la tasa a la que Betaflight está recibiendo paquetes RC del RX.

## Telemetría {#telemetry}

El RX transmite un subconjunto de la telemetría que recibe del controlador de vuelo. Desactivar ciertos mensajes solo funciona si el firmware del controlador de vuelo lo admite. Para Betaflight esto es posible con los ajustes CLI telemetry_disabled_*:

```
# Desactivar el elemento de telemetría Attitude
set telemetry_disabled_pitch = ON
set telemetry_disabled_roll = ON
set telemetry_disabled_heading = ON
# Desactivar el elemento de telemetría Battery
set telemetry_disabled_voltage = ON
set telemetry_disabled_current = ON
set telemetry_disabled_fuel = ON
# Desactivar el elemento de telemetría GPS
set telemetry_disabled_altitude = ON
set telemetry_disabled_lat_long = ON
set telemetry_disabled_ground_speed = ON
set telemetry_disabled_heading = ON
# Desactivar el elemento de telemetría Flight Mode (BF >4.2.9)
set telemetry_disabled_mode = ON 
```

Dado que los mensajes de telemetría se envían con baja prioridad, puede tardar un tiempo en transmitirse los datos. La tasa de telemetría en el script de ajustes Lua controla cada cuánto debería enviarse un mensaje de telemetría. Así, un ratio de 1:2 significa que cada segundo mensaje es un mensaje de telemetría, por lo que los datos de telemetría se transfieren muy rápido. Un ratio de 1:64 significa que solo uno de cada 64 mensajes es un mensaje de telemetría y por tanto la transferencia ocurre mucho más lenta.

La tasa de refresco también impacta la velocidad de transferencia. 50 Hz es más lento comparado con 200 Hz. Así que si necesitas una tasa de actualización de telemetría rápida, elige una tasa de refresco alta, y un ratio que favorezca los mensajes de telemetría; p. ej. 200 Hz y 1:16 suele funcionar bien. Para información detallada sobre el ancho de banda de telemetría a diferentes tasas y ratios, consulta [esta página sobre el ancho de banda de telemetría](../info/telem-bandwidth.md).

Para terminar la configuración de la telemetría, abre la página de telemetría en tu transmisor y selecciona "Discover new sensors" y espera a que la lista se llene. 

!!! hint "* Indicación"
    Observa que hay un signo * en cada fila. Este asterisco indica que este sensor de telemetría acaba de ser actualizado.  

!!! hint "[ ] Indicación"
    Si ves una fila que no cambia, y el nombre de la fila está entre corchetes, significa que este sensor no se ha actualizado durante un tiempo.

Los primeros valores (incluyendo RSSI y link quality) deberían actualizarse siempre (asteriscos parpadeando). Si esto no ocurre varias veces por segundo, el transmisor emitirá una "telemetry warning". Para prevenir esta advertencia usa el ajuste TLM_REPORT_INTERVAL_MS.

Debería verse así (y si no se ve así, hay algo mal en tu configuración):

<figure markdown>
![Velocidad de actualización de datos de enlace](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/link.gif)
</figure>

Los valores restantes se actualizan a una tasa diferente (dependiendo de la tasa de refresco y el ratio de telemetría). Así que si usas 50 Hz y 1:64 ocurrirá lentamente, y la actualización toma varios segundos para cada sensor:

<figure markdown>
![Tasa de actualización lenta](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/slow.gif)
</figure>

Si usas 200Hz y ratio Tlm 1:2, los asteriscos ni siquiera parpadearán porque la actualización ocurre tan rápido:

<figure markdown>
![Tasa de actualización rápida](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/fast.gif)
</figure>

## MSP {#msp}

Para configurar Betaflight desde tu transmisor es posible usar los scripts Lua de Betaflight. Si tienes problemas, asegúrate de estar ejecutando el [Betaflight nightly lua](https://github.com/betaflight/betaflight-tx-lua-scripts-nightlies/releases) más reciente. 
Esto requiere que la función de telemetría esté activada para el RX+TX. Si la página de telemetría de tu radio no muestra actualizaciones regulares de todos los sensores, el script Lua no funcionará.

Para obtener una UI receptiva, configura ExpressLRS para una transferencia de datos rápida. Usa algo como `200Hz/500Hz` con ratio Tlm `1:2` y un baud rate serie de al menos `400000`. La descarga inicial de las tablas de VTX sí toma algo de tiempo, pero después se almacena en caché. 

Si recibes un mensaje "retrying" al guardar cambios, significa que el script Lua no recibió una respuesta lo suficientemente rápida. Pero el cambio normalmente aún se aplica, así que intenta recargar la página para comprobar si se guardó. Con los ajustes recomendados esto no ocurre, pero con ajustes más lentos, podría ocurrir.

## MAVLINK {#mavlink}

Consulta la guía de configuración de [MAVLink](../software/mavlink.md) para más información.

**¡Listo. A volar!**
