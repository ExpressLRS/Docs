---
template: main.html
description: Para optimizar el rendimiento de ExpressLRS, tiene diferentes Modos de Switch explicados en detalle aquí.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! warning "ADVERTENCIA" 
    Si estás usando `Arm using CH5`, **pon tu switch de arm en AUX1**, y configúralo como **~1000 es desarmado, ~2000 es armado**.

## Resumen de los modos de configuración de switch {#summary-of-switch-configuration-modes}

Esta tabla resume los modos de configuración de switch, las posiciones y resoluciones de switch disponibles por canal, la tasa de actualización de canal, y la tasa de paquetes según se aplica a cada canal o canal auxiliar (Aux) del controlador de vuelo. Debajo de la tabla hay descripciones de cada opción.

| Canal | Controlador <br/>de vuelo | Hybrid | Wide | Full Res <br/>8ch | Full Res <br/>16ch Rate/2 | Full Res <br/>12ch Mixed |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1   | Palancas | **Rango<br/>normal** | **Rango<br/>normal** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 2   | Palancas | **Rango<br/>normal** | **Rango<br/>normal** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 3   | Palancas | **Rango<br/>normal** | **Rango<br/>normal** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 4   | Palancas | **Rango<br/>normal** | **Rango<br/>normal** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 5 | Aux 1 | **2-pos<br/>Arm** | **2-pos<br/>Arm** | **CRSF Ext<br/>Limits<br/>Arm*** | CRSF Ext<br/>Limits<sup>H</sup><br/>**Arm*** | CRSF Ext<br/>Limits<sup>H</sup><br/>**Arm*** |
| 6   | Aux 2 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 7   | Aux 3 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 8   | Aux 4 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 9   | Aux 5 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 10  | Aux 6 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 11  | Aux 7 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 12  | Aux 8 | *16-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 13  | Aux 9 | - | - | - | CRSF Ext<br/>Limits<sup>H</sup> | - |
| 14  | Aux 10 | **2-pos<br/>Arm*** | **2-pos<br/>Arm*** | **2-pos<br/>Arm*** | CRSF Ext<br/>Limits<sup>H</sup> | **2-pos<br/>Arm*** |
| 15  | Aux 11 | LQ% | LQ% | LQ% | CRSF Ext<br/>Limits<sup>H</sup> | LQ% |
| 16  | Aux 12 | RSSI% | RSSI% | RSSI% | CRSF Ext<br/>Limits<sup>H</sup> | RSSI% |
|  | Tasas de <br/>paquetes | 50 hasta <br/>F1000 | 50 hasta <br/>F1000 | Solo Full <br/>Res | Solo Full <br/>Res | Solo Full <br/>Res |

<small>* Cambios de v4.0, con la introducción de los nuevos métodos de arming</small>
 
### Posición de switch / resolución de canal {#switch-position-channel-resolution}

| Etiqueta | Descripción |
|:---:| --- |
| **Rango normal** | 10-bit o 1024 posiciones mapeadas a PWM de 988us a 2012us (1 bit = 1us) |
| **CRSF Ext Limits** | 10-bit o 1024 posiciones mapeadas a PWM de 885us a 2115us (1 bit = 1.23046875us) |
| **64-pos** | 6-bit, bueno para modos de vuelo, flaps, tren, etc. |
| **16-pos** | 4-bit, bueno para modos de vuelo, flaps, tren, etc. |
| **6-pos** | 3-bit, bueno para modos de vuelo, flaps, tren, etc. |
| **2-pos** | 1-bit para Arm, ~1000us es el estado **desarmado** y ~2000us es el estado **armado** (consulta las explicaciones abajo de por qué el estado armado es muy importante para la seguridad y el rendimiento) |
| **LQ%** | Link Quality % (RQly) expresado como un valor de 988us a 2012us |
| **RSSI%** | RSSI dBm % (1RSS/2RSS) expresado como un valor de 988us a 2012us |


!!! warning "ADVERTENCIA" 
    Si estás usando `Arm using CH5`, **pon tu switch de arm en AUX1**, y configúralo como **~1000 es desarmado, ~2000 es armado**.

!!! note "ExpressLRS 3.x salida PWM 5"
    Si usas un receptor con salidas PWM y te gustaría usar la salida PWM 5 del receptor para un servo, tren, etc. Ve a la interfaz WiFi del receptor y mapea cualquiera de los otros canales a PWM Output 5. Mixer Channel 5 seguirá usándose para armar el módulo TX, y será un canal de 2 posiciones.

    Ya no es necesario a partir de ExpressLRS 4.x. Selecciona uno de los modos Full Res y el Canal 5 será un canal proporcional completo, como los demás.

### Tasa de actualización de canal frente a tasa de paquetes {#channel-update-rate-versus-packet-rate}

| Etiqueta | Descripción |
|:---:| --- |
| **En negrita** | Este canal se incluirá en cada paquete a la tasa de paquetes seleccionada (así que una Tasa de Paquetes de 150Hz = Tasa de Actualización de Canal de 150Hz) |
| H <br/> Media tasa | La mitad de los canales se incluye en cada paquete - Rate/2 (así que una Tasa de Paquetes de 100Hz dividida a la mitad = Tasa de Actualización de Canal de 50Hz) |
| RR <br/> Round Robin | Estos canales esperan su turno para ser enviados en un paquete (así que una Tasa de Paquetes de 150Hz envía un canal cada 7º paquete = Tasa de Actualización de Canal de 22Hz) |
| 50 hasta<br/>F1000 | Los modos de switch **Hybrid** y **Wide** solo están disponibles en tasas de paquetes de 50Hz, 150Hz, 250Hz, 500Hz, D250Hz, D500Hz, F500Hz y F1000Hz |
| 100&333<br/>Solo | Los modos de switch **Full Resolution** (**8ch**, **16ch Rate/2**, **12ch Mixed**) solo están disponibles en tasas de paquetes de 100Hz Full y 333Hz Full |
 
## Descripción detallada de los modos de configuración de switch {#detailed-description-of-switch-configuration-modes}

!!! note
    El modo de configuración de switch solo se puede cambiar cuando un receptor no está conectado al transmisor y cuando el transmisor no está armado. El modo se cambia mediante la configuración Lua en EdgeTX / OpenTX o con botones, joystick, pantalla, etc. del propio transmisor. 

ExpressLRS tiene algunas opciones sobre cómo se transmiten los switches; Hybrid, Wide, Full Res 8ch, Full Res 16ch Rate/2, Full Res 12ch Mixed.

### Modos de configuración de switch Hybrid y Wide {#hybrid-and-wide-switch-configuration-modes}

Estos dos modos de switch solo están disponibles cuando se seleccionan tasas de paquetes de 50Hz, 150Hz, 250Hz, 500Hz, D250Hz, D500Hz, F500Hz y F1000Hz.

Las entradas de palanca (Chan 1-4) se envían con cada paquete a la resolución de rango normal de 10-bit o 1024 posiciones mapeadas a un PWM de 988us a 2012us (1 bit = 1us), lo que corresponde a -100% y 100% en EdgeTX / OpenTX.

<figure markdown>
![Rango normal](../assets/images/channelrange-normal.png)
</figure>

El primer switch (Chan 5 / AUX 1) se envía con cada paquete. **PON TU SWITCH DE ARMEMENT EN ESTE CANAL / AUX 1**. Se usa para activar salvaguardas y ajustes de rendimiento en el software y el hardware. Consulta las FAQ abajo. Este switch es de 1-bit / 2 posiciones y está mapeado a un PWM de **~1000us para desarmado y ~2000us para armado**.

Para los 7 switches restantes (Chan 6 hasta 12 / AUX 2 hasta AUX 8), solo un switch se envía con cada paquete y se rota en cada paquete (Round Robin).

En el modo **Hybrid**, AUX2-AUX7 / Chan6-11 son de 3-bit y pueden usarse como switches de 2 posiciones, 3 posiciones o 6 posiciones, o como botones selectores. Estos están mapeados a un PWM de 1000us a 2000us.

|Switch 2-pos<br/>|Switch 3-pos<br/>|Switch 6-pos<br/>|PWM de entrada<br/>aprox. del canal (us)|Salida<br/>del canal (us)|Modo de ArduPilot
|:--: | :--: | :--: | :--: | :--: | --
|1|1|1|988 | 1000 | Modo1 (posición arriba para 2-pos / 3-pos)
|||2|1192 | 1275 | Modo2
|||3|1398 | 1425 | Modo3
||2|-|1500 | 1500 | Modo4 (posición central en 3-pos)
|||4|1602 | 1575 | Modo4
|||5|1807 | 1725 | Modo5
|2|3|6|2012 | 2000 | Modo6 (posición abajo para 2-pos / 3-pos)

En el modo **Hybrid**, AUX8 / Chan12 es de 4-bit / 16 posiciones y está mapeado a la tabla PWM de abajo. Se necesitan 7 paquetes para enviar el conjunto completo de switches antes de volver a AUX2. Puedes apilar todos tus modos aquí, estilo Bardwell, o conseguir algo de acción de paneo de cámara de baja resolución (180 grados / 16 = unos 11 grados por posición, lo cual no es tan malo). Las mentes matemáticas ingeniosas notarán que no hay "posición central" (1500us) en un switch de 16 posiciones, así que usar AUX8 con un switch de 3 posiciones hará que salga como 1533 en el controlador de vuelo.

| Switch Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| PWM de entrada&nbsp;aprox.&nbsp;del&nbsp;canal&nbsp;(us) | 988 | 1056 | 1125 | 1193 | 1261 | 1329 | 1398 | 1466 | 1534 | 1602 | 1671 | 1739 | 1807 | 1875 | 1944 | 2012 | 
| PWM de salida&nbsp;del&nbsp;canal&nbsp;(us) | 1000 | 1066 | 1133 | 1200 | 1266 | 1333 | 1400 | 1467 | 1533 | 1600 | 1666 | 1733 | 1800 | 1866 | 1933 | 2000 |

En el modo **Wide**, AUX2-AUX8 / Chan6-12 son de 6-bit / 64 posiciones. Se necesitan 8 paquetes para enviar el conjunto completo de switches antes de volver a AUX2 (uno más que **Hybrid**). **Wide** usa el 8º slot para transmitir datos extra al receptor, incluyendo la potencia actual del transmisor. Ten en cuenta que en ExpressLRS 3.x, el modo de switch Wide es de 64 posiciones para ratios de telemetría 1:2 y 1:4, pero de 128 posiciones para todos los demás ratios de telemetría.

Si usas ArduPilot en modo **Wide**, verás que las salidas de canal no se alinean muy bien con el rango de salida estándar de -100% (988us) a +100% (2012us) en EdgeTX / OpenTX cuando se usa un selector de 6 posiciones como entrada. Tanto las dos primeras como las dos últimas posiciones se agrupan en Modo 1 y Modo 6 respectivamente. Para conseguir los 6 modos completos de ArduPilot, ve a la página Outputs en la configuración del modelo de OpenTX y establece el min / max de los canales en -75% / +75%.

### Modos de configuración de switch de resolución completa :new: {#full-resolution-switch-configuration-modes}

Estos modos de switch existen en tres variantes según el número de canales de salida que desees, y solo están disponibles en tasas de paquetes de 100Hz Full y 333Hz Full.

=== "Version 4.0 Changes"
    1. **8ch** - Los canales 1 al 8 se envían de 10-bit, a la Tasa de Paquetes seleccionada.

    2. **16ch Rate/2** - Todos los canales se envían de 10-bit pero a media tasa.

    3. **12ch Mixed** - Los canales 1 al 4 se envían de 10-bit a la Tasa de Paquetes seleccionada. Los canales 5 al 12 se envían entonces de 10-bit pero a media tasa.

=== "Version 3.x"
    1. **8ch** - Los canales 1 al 4 y los canales 6 al 9 se envían de 10-bit, a la Tasa de Paquetes seleccionada, junto con el Canal 5 (AUX1) en 1-bit (2 posiciones) para Arm.

    2. **16ch Rate/2** - Todos los canales se envían de 10-bit pero a media tasa.

    3. **12ch Mixed** - Los canales 1 al 4 se envían de 10-bit con el Canal 5 (AUX1) en 1-bit (2 posiciones) para Arm a la Tasa de Paquetes seleccionada. Los canales 6 al 13 se envían entonces de 10-bit pero a media tasa.

Todos estos 10-bit o 1024 posiciones están mapeados a PWM de 885us a 2115us (1 bit = 1.23046875us) en lo que se llama **"CRSF Extended Limits"**

<figure markdown>
![CRSF Extended Limits](../assets/images/channelrange-crsf.png)
</figure>

## FAQ {#faq}

### <span class="custom-heading" data-id="1">¿Qué tiene de tan importante el Arm?</span> {#whats-so-important-with-arming}

??? Note "¿Qué tiene de tan importante el Arm?"

    **SAFETY**

    Tu transmisor y receptor se comportan de forma diferente cuando están "armados" y cuando están "desarmados". Cuando está desarmado, el transmisor y el receptor son libres de ajustar su comunicación para hacer que Lua y otras operaciones de configuración sean más responsivas. Cuando está "desarmado", todo parecerá estar funcionando adecuadamente pero ninguna de las salvaguardas estará en su lugar y el rendimiento no será lo que esperas. 

    !!! warning inline end "Sin salvaguardas"
        Sin estas salvaguardas, estas acciones pueden interrumpir la transmisión OTA causando desconexiones y finalmente failsafe.

    Cuando está `Armed`, se aplican estas salvaguardas:

    - Todas las entradas "Botón" en módulos TX externos están desactivadas
    - Todos los "Joystick" (botones de 5 direcciones) en módulos TX externos están desactivados
    - Bump to Share está desactivado
    - VTX Admin está desactivado
    - El cambio de canal de VTX integrado está desactivado

    **RENDIMIENTO**

    Cuando está `Armed`, se activan estas funciones de rendimiento:

    - Dynamic Power está totalmente activado
        - Perder un paquete de telemetría empujará la potencia de transmisión al máximo
        - Una desconexión súbita o Failsafe empujará la potencia de transmisión al máximo
    - El modo de telemetría Race apaga la telemetría
        - Todos los paquetes se dedican entonces a paquetes de control.
    - Algunos controles de ventilador basados en temperatura están activados
        - Disponible en módulos TX seleccionados

### <span class="custom-heading" data-id="2">¿Por qué sigues diciendo "*pon el arm en AUX1*"?</span> {#why-do-you-keep-saying-put-arm-on-aux1}

??? Note "¿Por qué sigues diciendo "*pon el arm en AUX1*"?"
    Por razones de seguridad y rendimiento.

    AUX1 se envía con cada paquete que sale, esta es la manera más fiable de decirle a tu modelo que se desarme. Si tu switch de arm está en otro canal aux, pueden pasar varios paquetes antes de que ese switch se transmita, y no hay garantía de que el RX reciba realmente ese paquete. Hay una probabilidad no trivial de que tu modelo **pueda no desarmarse nunca** si la calidad del enlace es baja y resulta que el paquete que contiene el switch de arm se pierde cada vez. Forzar el switch de arm en cada paquete en AUX1 significa que si **cualquier** paquete es recibido por ExpressLRS, desarmará tu modelo, no solo una probabilidad de menos de 1 de 7.

    También protege contra desarmes no intencionados causados por un paquete corrupto que cambia el valor del switch de arm a desarmado. Betaflight requiere que se reciban 4 comandos de "disarm" antes de desarmar para proteger contra esta posibilidad. Con el arm en AUX1, un solo paquete corrupto no puede desarmar tu modelo. Con el arm en AUX2-8, el valor de switch corrupto se enviará 6 veces antes de que el valor se actualice, pero el controlador de vuelo ya se habría desarmado para entonces.

    Por favor usa Aux 1 / Chan 5 con ~1000us como el estado **desarmado** y ~2000us como el estado **armado**.

### <span class="custom-heading" data-id="3">Uso un switch de 3 posiciones para el arm, ¿este software es injugable?</span> {#i-use-a-3-pos-switch-for-arm-this-software-is-unusable}

??? Note "Uso un switch de 3 posiciones para el arm, ¿este software es injugable?"
    Buenas noticias, ¡todavía puedes usar un switch de 3 posiciones para armar! Sin embargo, tendrás que ajustar la configuración de entrada del modelo / mixer para AUX1 en EdgeTX / OpenTX para remapear el switch como switch de 2 posiciones / encendido-apagado. Si tu switch de arm de 3 posiciones también tenía una segunda función, como activar Blackbox, simplemente usa uno de los otros canales para enviar el mismo switch en un segundo canal usando la configuración de entrada del modelo / mixer de EdgeTX / OpenTX.

### <span class="custom-heading" data-id="4">¿Y el modo de switch de un bit "Normal"?</span> {#what-about-normal-one-bit-switch-mode}

??? Note "¿Y el modo de switch de un bit "Normal"?"
    En la versión 1.0 de ExpressLRS, también había un modo de switch llamado "Normal" en el que se enviaban ocho switches de 1 posición en cada paquete. Este modo fue eliminado en la versión 2.0 debido a su falta de popularidad y el espacio de flash se usó para otras funciones. Por favor usa los modos Hybrid o Wide y todas las tasas de paquetes de alto rendimiento.

### <span class="custom-heading" data-id="5">¡Cada vez que cambio el modo de switch en Lua, vuelve a cambiar! ¿Está roto mi transmisor?</span> {#every-time-i-change-switch-mode-in-lua-it-changes-back-is-my-transmitter-broken}

??? Note "¡Cada vez que cambio el modo de switch en Lua, vuelve a cambiar! ¿Está roto mi transmisor?"
    Si Lua se carga, entonces sabes que está comunicándose con tu transmisor. Sin embargo, el modo de switch solo se puede cambiar cuando un receptor no está conectado, lo que hace parecer que los cambios no se guardan. Esto se hace para asegurar la consistencia entre la interpretación de los datos de switch del RX y del TX que se están transmitiendo activamente. Esta es una salvaguarda. Apaga tu receptor, espera al aviso de "Telemetry Lost", y el cambio de modo de switch se fijará / guardará. El receptor hablará con el transmisor cuando se enciende para estrechar la conexión con los nuevos ajustes.

<script src="../../assets/javascripts/admonition-enhancement.js"></script>
