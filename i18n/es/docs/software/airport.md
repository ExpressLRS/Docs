---
template: main.html
description: ExpressLRS puede configurarse como un enlace de datos serie transparente bidireccional, sobre el aire.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTA"
    Con la adición del soporte de [MAVLink](mavlink.md) en ELRS 3.5, ya no se recomienda usar Airport para telemetría MAVLink. Consulta la página de [MAVLink](mavlink.md) para más información.
	
## Descripción {#description}

AirPort proporciona una opción de firmware que te permite convertir un par normal de transmisor y receptor ExpressLRS en un enlace de datos serie transparente bidireccional, sobre el aire.
Un módulo TX puede conectarse vía USB a un portátil, y los módulos RX (o los que se flashean usando RX-as-TX) pueden conectarse a un UART libre en tu dispositivo, como de costumbre. Esto permite un enlace de datos serie inalámbrico entre TX y RX, como si estuvieran conectados directamente vía serie. Ten en cuenta que debido al tamaño del paquete y a los parámetros de modulación LoRa sensibles usados por ELRS, la [tasa de datos](#data-rate-vs-baud-rate) es relativamente lenta. Además, como el protocolo no tiene conocimiento de los datos transportados, no hay ACK ni retransmisión, lo que puede resultar en paquetes perdidos.

!!! warning ADVERTENCIA
    La opción AirPort reemplaza completamente el enlace RC, y lo reutiliza como un enlace de datos. Si pretendes retener el control RC vía ELRS, necesitarás ejecutar 2x TXs y 2x RXs en el suelo y en el aire, respectivamente. Un par TX+RX envía tus datos normales de enlace RC, justo como lo hace ahora, y el otro par TX+RX envía los datos serie.

## Hardware requerido {#required-hardware}

<figure markdown>
![Airport Hardware](../assets/images/airport-hardware.png)
<figcaption>Hardware Airport</figcaption>
</figure>

* **Módulo TX ExpressLRS**: Se requiere un módulo TX externo dedicado para el enlace de datos. El TX debería idealmente tener un puerto USB externo para facilitar su conexión a un ordenador (asumiendo que un ordenador es el punto final deseado para el enlace de datos). También es favorable usar un módulo con una pantalla y un botón de 5 direcciones, lo que hace más fácil la selección de tasa de paquetes y potencia. El TX debería usar un microcontrolador basado en ESP (para acceso al WebUI).
* **RX ExpressLRS**: Cualquier receptor ExpressLRS basado en ESP es compatible con AirPort (técnicamente los receptores basados en STM también pueden funcionar, pero será más difícil de configurar y por lo tanto no se cubre en esta guía). Los receptores con mayor potencia de salida de telemetría (p. ej. 100mW de potencia de telemetría) proporcionarán mejores resultados.

!!! tip "Banda de frecuencia" 
      Si planeas usar dos enlaces ELRS lado a lado en la aeronave (uno para RC y uno para telemetría), es ALTAMENTE recomendable usar frecuencias diferentes para cada enlace. Por ejemplo, verás buenos resultados con RC en 2.4GHz y AirPort en 900MHz. El alcance se reducirá severamente si tanto RC como AirPort están en la misma banda de frecuencia.

## Tasa de datos frente a baud rate {#data-rate-vs-baud-rate}

AirPort usa un buffer de 64 bytes para encolar los bytes que recibe del FC o GCS, antes de enviarlos por el aire. Si el buffer se desborda, los 64 bytes completos se descartan. Por esta razón, es MUY importante seleccionar una tasa de baud serie que limite el flujo de bytes serie para que coincida con la tasa de datos máxima sobre el aire (OTA).

La tasa de datos OTA está determinada por la tasa de paquetes seleccionada. Una tasa de paquetes más rápida resultará en una tasa de datos más alta a expensas del alcance. La tabla de abajo muestra la tasa de baud que deberías usar al configurar la función AirPort.

| Tasa de paquetes | Tasa máxima de datos OTA (bytes/s) | Baud rate a seleccionar |
|---|---|---|
| 25Hz | 62 | 600 |
| 50Hz | 125 | 1200 |
| 100Hz | 250 | 2400 |
| 100Hz Full Res | 500 | 4800 |
| 150Hz | 375 | 2400 |
| 200Hz | 500 | 4800 |
| 200Hz Full Res | 1000 | 9600 |
| 250Hz | 625 | 4800 |
| 333Hz Full Res | 1665 | 14400 or 9600 |
| 500Hz | 1250 | 9600 |
| 1000Hz | 2500 | 19200 |
| 1000Hz Full Res | 5000 | 38400 |

Una buena línea base es:

  * 100Hz Full Res a 4800 baud para 868/915MHz
  * 333Hz Full Res a 14400 o 9600 baud para 2.4GHz

## Configuración de AirPort {#configuring-airport}

!!! warning ADVERTENCIA
    Una vez que AirPort está activado, no habrá manera de acceder a los ajustes del RX desde el script LUA. Antes de activar la opción AirPort, se recomienda que vincules el TX y el RX normalmente, y (usando el LUA) establezcas la potencia de salida de telemetría del RX al máximo. Si ya tienes AirPort activado y necesitas cambiar la potencia del RX, necesitarás desactivar la casilla de AirPort haciendo lo inverso de los pasos de abajo, cambiar la potencia usando LUA, y luego reactivar AirPort.

!!! warning "Frases de vinculación"
    Usa una frase de vinculación que sea diferente de la que estés usando para tu enlace RC si pretendes ejecutar RC + AirPort lado a lado de CUALQUIER manera.


=== "TX Modules"

      1. Flashea el módulo TX con la versión de release más reciente de ELRS (AirPort está disponible en `v3.3.0` en adelante). 

      2. Activa WiFi en el módulo TX. Esto se puede activar insertando el TX en un mando, y en el script LUA selecciona `WiFi Connectivity` -> `Enable WiFi`. WiFi también se puede activar vía la pantalla + 5-way si tu TX tiene una (mientras se alimenta vía USB).

      3. Usando un ordenador o dispositivo móvil, conéctate al WiFi del TX usando tu método preferido (hotspot o WiFi doméstico).

      4. Abre el WebUI (`10.0.0.1` para hotspot, o `http://elrs_tx.local` para WiFi doméstico) en un navegador.

      5. En el WebUI de ELRS, marca la casilla `Use as AirPort Serial device`.

      6. En el campo `AirPort UART baud`, introduce tu tasa de baud deseada. IMPORTANTE: Presta mucha atención a la sección "Tasa de datos frente a baud rate" de arriba al elegir tu baud. Un buen valor predeterminado es `9600` baud para 2.4GHz y `4800`` baud para 868/900MHz.

      7. Click `SAVE & REBOOT`.

=== "RXes"

      1. Flashea el RX con la versión de release más reciente de ELRS (AirPort está disponible en `v3.3.0` en adelante). 

      2. Activa WiFi en el RX. Esto se puede activar encendiendo el RX sin ningún TX alimentado y esperando el tiempo de espera de WiFi.

      3. Usando un ordenador o dispositivo móvil, conéctate al WiFi del RX usando tu método preferido (hotspot o WiFi doméstico).

      4. Abre el WebUI (`10.0.0.1` para hotspot, o `http://elrs_rx.local` para WiFi doméstico) en un navegador.

      5. En el WebUI de ELRS, marca la casilla `Use as AirPort Serial device`.

      6. En el campo `UART baud`, introduce tu tasa de baud deseada. IMPORTANTE: Presta mucha atención a la sección "Tasa de datos frente a baud rate" de arriba al elegir tu baud. Un buen valor predeterminado es `9600` baud para 2.4GHz y `4800`` baud para 868/900MHz.

      7. Click `SAVE & REBOOT`.

### (Opcional) Comprobaciones de funcionamiento pre-instalación {#optional-pre-installation-operation-checks}

Una vez que hayas activado el ajuste AirPort tanto en el TX como en el RX, deberían estar listos para enviar datos serie bidireccionales. Si tienes un FTDI (adaptador USB a serie) a mano, puedes confirmar que el enlace funciona como se espera antes de instalarlo en una aeronave.

1. Usando un cable USB adecuado, conecta tu módulo TX a un ordenador.
2. Abre un cliente de terminal serie, como PuTTY, y conéctate al puerto COM de tu módulo TX usando la tasa de baud que elegiste en la sección de arriba.
3. Conecta tu FTDI a tu ordenador, y conecta el RX al FTDI
4. Abre una segunda instancia de PuTTY, y conéctate al puerto COM de tu FTDI usando la tasa de baud que elegiste en la sección de arriba.
5. Escribe caracteres en cada ventana de PuTTY, y confirma que puedes verlos en la sesión de terminal opuesta (p. ej. escribir en el PuTTY del TX debería hacer que los mismos caracteres aparezcan en la ventana del PuTTY del RX). Si ves comunicaciones, todo está funcionando.

## Instalación {#installation}

Conecta el RX a un UART de repuesto en tu controlador de vuelo, como de costumbre:

<figure markdown>
![AirPort Receiver Wiring](../assets/images/betaFPVrx2400.png)
<figcaption>Ejemplo de cableado de receptor AirPort</figcaption>
</figure>

Usando la herramienta de Configurator adecuada para tu firmware de FC, configura el UART seleccionado con el protocolo de telemetría deseado. Por ejemplo, si usas AirPort para MAVLink en ArduPilot, establecerías:

* `SERIALN_BAUD` al baud que introdujiste en la sección de arriba,
* `SERIALN_OPTIONS` a `0`,
* `SERIALN_PROTOCOL` a `1` o `2` (para MAVLink v1 o MAVLink v2).

Conecta el TX a un ordenador vía USB, abre el programa en el que pretendes ver la telemetría, luego conéctate al puerto COM de tu módulo TX al baud que introdujiste arriba. Por ejemplo, si usas AirPort para MAVLink en ArduPilot, abrirías Mission Planner / QGC etc. y seleccionarías el puerto COM del TX, introducirías el baud, y luego harías clic en Connect.
