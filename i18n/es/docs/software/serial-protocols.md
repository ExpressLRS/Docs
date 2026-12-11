---
template: main.html
description: Protocolo serie del receptor para receptores PWM y serie regulares.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Descripción {#description}

Los receptores ExpressLRS pueden comunicarse usando una variedad de protocolos serie:

- CRSF (Crossfire) + Inverted
- SBUS + Inverted
- SUMD
- DJI RS2 Pro (SBUS modificado con límites preconfigurados)
- HoTT Telemetry
- Tramp
- SmartAudio

## Selección del protocolo del receptor {#receiver-protocol-selection}

!!! note "Nota"
    Para los receptores R9MM y R9-Mini los protocolos `SBUS`, `DJI RS2 Pro` y `CRSF Inverted` serán emitidos en el pad SBUS (A2).
    Esta es una limitación de hardware de estos receptores, ya que no tienen inversores controlables por software.

En un receptor basado en serie o un receptor PWM con pines de salida configurados para comunicación serie (como se muestra abajo), el protocolo usado para la comunicación serie puede seleccionarse desde el WebUI del receptor en la sección `Serial Protocol`.

<figure markdown>
![Protocolos serie PWM](../assets/images/pwm-serial-protocol.png)
</figure>

Como alternativa, en el script Lua, entra en `> Other Devices` y cambia el valor del campo `Protocol`.

<figure markdown>
![Lua Protocol Selection](../assets/screenshots/receiver-protocol.png)
</figure>

## Selección del pin serie del receptor PWM {#pwm-receiver-serial-pin-selection}

Un receptor PWM también puede configurarse para comunicarse vía serie en dos de sus pines. Los pines exactos variarán dependiendo del receptor. Esto puede configurarse tanto en el WebUI del receptor como en el script Lua del receptor.

!!! note "Nota"
    No todos los pines soportan comunicación serie. Solo los pines que soportan serie tendrán la opción en el desplegable `Mode` en el WebUI o en el campo `Output Mode` en el script Lua.

### WebUI {#webui}

Inicia el WebUI en el receptor y ve a la pestaña `Model`. Desde allí podrás seleccionar `Serial TX` o `Serial RX` en un pin de salida que soporte comunicación serie.

<figure markdown>
![selección de protocolo en la webui](../assets/images/receiver-serial.png)
</figure>

Una vez que hayas configurado los pines de salida para permitir comunicaciones Serial, se te presentará una nueva sección, `Serial Protocol`, debajo de la sección `PWM Output`. En esta sección puedes elegir el protocolo serie que desees usar.

### Script Lua {#lua-script}

Cuando estés conectado al receptor con el transmisor, entra en el script Lua de ExpressLRS y selecciona `> Other Devices` y luego selecciona
`> Output Mapping`. En esa pantalla selecciona el canal/pin de salida que soporte serie (ya sea Serial TX o RX) y establécelo como el modo de salida. Establecer uno activa automáticamente el pin coincidente correspondiente para comunicaciones serie.

<figure markdown>
![Mapeo de salida serie](../assets/screenshots/receiver-serial.png)
</figure>

## Segunda interfaz serie en receptores ESP32 no PWM y PWM {#second-serial-interface-on-esp32-non-pwm-and-pwm-receivers}

A partir de la versión de firmware 3.5, una interfaz serie adicional (Serial2) puede asignarse en cualquier PWM Output destacado o pines expuestos de algunos receptores no-PWM para ejecutar cualquiera de los protocolos serie disponibles. Ambas interfaces serie pueden usarse simultáneamente. Esto habilita configuraciones como ejecutar una unidad de estabilización de ala CRSF y telemetría HoTT, Tramp o SmartAudio al mismo tiempo. Serial2 también puede usarse para simplificar el cableado, p. ej. de una conexión SBUS en receptores que tienen la primera interfaz serie en conectores separados (p. ej. receptores RM con conectores JST).

### Asignación de Serial2 TX vs Serial2 RX y Serial2 TX {#assigning-serial2-tx-vs-serial2-rx-and-serial2-tx}

La mayoría de los protocolos serie soportados son unidireccionales (solo envían datos) o bidireccionales (envían y reciben datos) en un solo cable (half duplex). Para esos protocolos solo es necesario asignar un pin TX. Los protocolos serie verdaderos (full duplex) requieren la asignación de RX y TX. La siguiente lista muestra los requisitos de configuración para los protocolos soportados:

- CRSF y MAVLINK: requieren Serial2 TX y adicionalmente Serial2 RX si el dispositivo devuelve datos (p. ej. telemetría) 
- todos los demás: requieren solo Serial2 TX

### Configuración de Serial2 en receptores ESP32 PWM {#configuring-serial2-on-esp32-pwm-receivers}

Serial2 se configura mejor usando el WebUI, pero también puede configurarse usando el script Lua.

Abre el WebUI como se describe en la sección "How to get to the Web UI" y desplázate hasta la tabla PWM Output. Cualquier PWM Output con la etiqueta azul de función Serial2 puede usarse para asignar Serial2 TX o Serial2 RX. 

<figure markdown>
![Feature Flags](../assets/images/Serial2-1.png)
</figure>

Asigna Serial2 TX. Si es necesario para el protocolo serie que pretendes ejecutar, asigna también Serial2 RX. En este ejemplo queremos ejecutar un protocolo que solo requiere Serial2 TX (ver la sección de arriba). Elige Serial2 TX usando la lista desplegable Mode en el PWM Output deseado.

<figure markdown>
![Selección de modo](../assets/images/Serial2-2.png)
</figure>

Desplázate un poco más abajo. Una nueva línea llamada Serial2 protocol está ahora disponible para elegir el protocolo deseado.

<figure markdown>
![Serial2 Protocol](../assets/images/Serial2-3.png)
</figure>

Guarda la configuración usando el botón SAVE en la parte inferior de la página.

Reinicia el receptor y conecta tu dispositivo serie al PWM Output configurado.

### Configuración de Serial2 en receptores ESP32 no PWM {#configuring-serial2-on-esp32-non-pwm-receivers}

Algunos receptores no-PWM como el RadioMaster RP4TD tienen pines de repuesto expuestos. Los pines están configurados para Serial2 por defecto. Para la selección del protocolo Serial2 usa el script Lua de ELRS y sigue la sección Protocol 2 de ["Other Devices"](https://www.expresslrs.org/quick-start/transmitters/lua-howto/?h=2+protocol#other-devices).

<figure markdown>
![receptor no-PWM](../assets/images/Serial2-4.png)
</figure>

## Notas de SBUS {#sbus-notes}

Si tu hardware tiene soporte del protocolo CRSF, usa el protocolo CRSF. La mayoría de los firmware de controlador de vuelo tienen soporte del protocolo CRSF.

SBUS ha sido añadido para hardware heredado que no soporta CRSF o estabilizadores de vuelo que requieren entrada SBUS. El protocolo solo tiene paquetes de control y no tiene telemetría del controlador de vuelo. Diferentes fabricantes que usan SBUS como su protocolo de control usan sus propios protocolos de telemetría.

## Notas sobre SUMD {#sumd-notes}

SUMD es el protocolo de bus Graupner HoTT usado para transmitir datos de múltiples canales sobre una única línea serie. Transporta hasta 16 canales de resolución completa a una tasa de 100Hz y se usa principalmente para proporcionar datos de canales digitales a Sistemas de Control Flybarless para helicópteros y controladores de vuelo más antiguos.

Como ya se ha indicado muchas veces en este manual, ExpressLRS espera que AUX1 (canal 5) controle el estado de arm. Esto puede llevar a un conflicto al usar protocolos serie como SUMD en conjunción con dispositivos que tienen asignaciones de canales fijas. Para evitar el problema, SUMD implementa un remapeo de canales intercambiando los canales 5 y 8 en su salida serie:

<figure markdown>
![sumd](../assets/images/sumd1.png)
</figure>

Esto abre la posibilidad de asignar un orden lineal de canales de salida para los canales 1 a 7 usando una configuración de mixer OpenTX/EdgeTX adecuada.

Ejemplo: controlador flybarless Microbeast sin gobernador de RPM. (Sigue el manual de Microbeast para configurar el modo de receptor de línea única.)

Orden de canales esperado por Microbeast para SRXL/SUMD:

<figure markdown>
![sumd ch order](../assets/images/sumd2.png)
</figure>

Configuración de mixer OpenTX/EdgeTX requerida para satisfacer el orden de canales esperado por Microbeast:

<figure markdown>
![sumd mixer](../assets/images/sumd3.png)
</figure>

## Notas de DJI RS2 Pro {#dji-rs2-pro-notes}

Aquí hay algunas cosas a tener en cuenta al usar este Modo de receptor:

- El TX ELRS debería establecerse en 100Hz Full, y Switch Mode en 8ch.
- Los canales 1, 2, 4 son Pan, Tilt, Roll
- Aux1/CH5 no se usa pero debería establecerse como switch de arm y dejarse en la posición desarmada (Low).
- Aux2/CH6 debería ser un switch de 3 posiciones. Desde la posición central del switch hacia alto/bajo, se puede iniciar/detener la grabación o capturar fotos.
- Aux3/CH7 debería ser un switch de 3 posiciones. Cada una de las 3 posiciones corresponde a los Modos 1, 2 o 3.
- Aux4/CH8 debería ser un switch de 3 posiciones. Desde la posición central del switch hacia alto/bajo, se puede activar Selfie o Recenter.
- Rec, fotos, recenter y selfies se hacen alternando el switch desde la posición central hacia alto/bajo, y de vuelta al centro en un movimiento rápido de 0.4s. Con algo de magia ETX y de mixer estas funciones pueden mejorarse y mapearse a botones, etc.
- Las salidas ETX para los canales deberían ser de -100 a 100.

Para más información, por favor consulta el [PR 2140](https://github.com/ExpressLRS/ExpressLRS/pull/2140)

## Notas de telemetría HoTT {#hott-telemetry-notes}

El Protocolo serie de Telemetría HoTT permite conectar múltiples dispositivos de Telemetría HoTT de Graupner y pretende soportar la creciente comunidad de entusiastas de ELRS que vuelan modelos de ala fija o helicóptero, proporcionando acceso a dispositivos de telemetría externa disponibles comercialmente sin el uso de controladores de vuelo o hubs de datos DIY.

Un caso de uso típico para un modelo de ala fija eléctrica podría hacer uso de la navaja suiza eléctrica SM Unisens-E para bajar datos de la batería de vuelo como voltaje, corriente, capacidad consumida, y datos de vuelo como altitud, velocidad vertical, mientras que un piloto de planeador eléctrico podría elegir un ESC de telemetría YGE o Graupner para bajar datos de la batería de vuelo y un GPS/Vario para bajar datos de vuelo como posición GPS, velocidad GPS, altitud GPS (MSL) junto con velocidad vertical barométrica y altitud barométrica.

Configuración de ejemplo de Telemetría HoTT - GPS/Vario y Módulo de Voltaje conectados a un receptor RadioMaster ER6:

<figure markdown>
![Ejemplo de configuración de telemetría HoTT - GPS/Vario y módulo de voltaje conectados al ER6](../assets/images/HoTT-TLM-P1.png)
</figure>

Receptores probados:

ESP8285 platform

- BetaFPV Nano RX 2.4 GHz
- Happymodel EPW6

ESP32 platform

- BetaFPV SuperD 900MHz
- BetaFPV SuperP 14ch
- RM ER6 (G and V variants too)
- RM ER8 (G and V variants too)

Dispositivos de Telemetría HoTT probados (OEM y de terceros):

- Graupner 33600 GPS/Vario
- Graupner 336001 Vario
- Graupner 33631 Voltage Module
- Graupner S3046 ESC +T50 (todos los demás ESC +T también funcionarán)
- SM GPSLogger 3
- SM Unisens-E
- SM Microvario (con soporte TEK)
- YGE 35LVT. ESC (todos los demás ESC de telemetría YGE también funcionarán)
- VSpeak Vario Pro
- X-Vario 2
- Telemetría de turbina VSpeak (requisito mínimo firmware ExpressLRS V4, firmware EdgeTX 2.11.0)

El protocolo de Telemetría HoTT funciona en un bus de cable único half duplex que admite múltiples dispositivos y requiere un maestro de bus para orquestar la comunicación entre el maestro de bus y los dispositivos conectados. El receptor ELRS actúa como el maestro de bus comunicándose con los dispositivos. El maestro de bus recibe datos seleccionados de Telemetría HoTT para reenviarlos al enlace descendente de telemetría sobre el aire basado en el protocolo CRSF de ELRS. La lista de sensores de telemetría adicionales proporcionados muestra los sensores de telemetría disponibles para EdgeTX dependiendo de los dispositivos de Telemetría HoTT conectados al bus de Telemetría HoTT:

- Altitud barométrica (AGL)
- Velocidad vertical barométrica (Vario)
- Latitud GPS
- Longitud GPS
- Velocidad sobre suelo GPS
- Rumbo GPS
- Altitud GPS (MSL)
- Número de satélites GPS
- Distancia GPS - posible si se añade como sensor calculado de EdgeTX
- Distancia recorrida GPS - posible con script Lua
- Voltaje de batería
- Corriente de batería
- Capacidad de batería
- Batería restante
- Sensores adicionales de Temp, Volt y RPM dependiendo de los dispositivos de Telemetría HoTT conectados

Sensores de telemetría de turbina ESC VSpeak soportados:

- ESC ASpd Airspeed 1 = 1km/h (only if ECU provides)
- ESC VOLT0 ECU 1 = 0.1V
- ESC VOLT1 Voltaje de bomba/PWM 1 = 0.1V o 100PWM dependiendo del ECU
- ESC RPM0 RPM	1 = 10 RPM
- ESC RPM2 Combustible en ml 1 = 1ml
- ESC RPM3 Flujo de combustible en ml/min 1 = 1ml/min
- ESC TEMP2 EGT 1 = 10C
- ESC TEMP5 Throttle 1 = 1%
- ESC TEMP6 Estado índice de la tabla de estado específica del ECU

Requisitos para usar Telemetría HoTT:

- El puerto Serial debe estar activado. El puerto Serial está activado por defecto en algunos receptores, p. ej. receptores RadioMaster ER6x/ER8x. En otros receptores el puerto Serial debe activarse usando el WebUI o script Lua, ver la sección de arriba WebUI y Lua Script.
- El Serial Protocol debe establecerse en HoTT Telemetry, ver la sección de arriba WebUI y Lua Script.
- En algunos receptores se requieren cables adaptadores.

Cables adaptadores

Si se requiere un cable adaptador depende de la plataforma en la que se basa el receptor (ESP8285 o ESP32) y de la manera en que el puerto serie está diseñado en el receptor específico. RadioMaster usa un conector JST dedicado; en otros receptores incluyendo el BetaFPV SuperP se usa uno o dos de los conectores de servo PWM.

Receptores basados en ESP32 con Serial en conectores de servo PWM dedicados como el BetaFPV SuperP 14ch:

- No se requiere cable adaptador. Los sensores HoTT pueden conectarse directamente al conector de servo PWM de cualquiera de los pines PWM configurados para Serial2 TX (ver la sección de arriba).

Receptores basados en ESP32 con Serial en el conector JST.

- Los RadioMaster ER6x/ER8x necesitan un adaptador JST a JR. Puede usarse el pigtail JST que RadioMaster incluye en el paquete.
- Advertencia: el SuperP 14ch también tiene un conector JST pero no puede usarse como puerto Serial, ver la primera categoría ESP32.
- Como alternativa, usa cualquiera de los pines PWM configurados para Serial2 (ver la sección 2 de arriba).

<figure markdown>
![RM ER6 y ER8](../assets/images/HoTT-TLM-P5.png)
</figure>
<figure markdown>
![Cable adaptador sin diodo](../assets/images/HoTT-TLM-P7.png)
</figure>

Receptores basados en ESP8285:

- Requieren un diodo Schottky entre Serial RX y Serial TX:  

<figure markdown>
![Cable adaptador](../assets/images/HoTT-TLM-P2.png)
</figure>

Realización de ejemplo de un cable adaptador con diodo para receptores no-PWM ESP8285 como el BetaFPV Nano RX:

<figure markdown>
![Cable adaptador montado](../assets/images/HoTT-TLM-P3.png)
</figure>

Configuración de ejemplo de cable adaptador para receptores PWM ESP8285 como el Happymodel EPW6:

<figure markdown>
![SuperP 2](../assets/images/HoTT-TLM-P6.png)
</figure>
