---
template: main.html
description: La Backpack de ExpressLRS puede reenviar datos de telemetría a sistemas de terceros vía ESPNOW.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Introducción {#introduction}
La versión 3.4+ de ELRS introduce una nueva opción en la sección Backpack del script LUA de ELRS llamada "Telemetry". Esta función permite a un Transmisor ELRS con Backpack reenviar marcos de telemetría CRSF a cualquier par que sea capaz de recibir mensajes ESPNOW. Estos marcos pueden ser consumidos por cualquier receptor con Backpack que esté vinculado con tu bind phrase.

<figure markdown>
![Sentinel Integration](../assets/images/backpack-telemetry.png)
<figcaption>Integración Sentinel</figcaption>
</figure>

Esta capacidad es particularmente útil para dispositivos como el Sentinel Antenna Tracker, que puede suscribirse a paquetes de telemetría ESPNOW y leer datos GPS del feed de telemetría. Consulta [la página del producto Sentinel](https://www.virtualpilot.co.uk/)

## Prerrequisitos {#prerequisites}
- Transmisor y receptor ELRS con el firmware más reciente.
- Receptor capable de Backpack (p. ej., en el Sentinel Antenna Tracker).
- Script LUA de ELRS configurado en tu transmisor.

## Configuración de la función Backpack Telemetry {#setting-up-the-backpack-telemetry-feature}

### Paso 1: Actualizar el firmware {#step-1-update-firmware}
Asegúrate de que tanto tu transmisor como tu receptor están ejecutando el firmware más reciente. Sigue la [guía de actualización de firmware](https://www.expresslrs.org/quick-start/getting-started/) para instrucciones detalladas. Esta función está disponible en v3.4.0 en adelante.

### Paso 2: Activar Backpack Telemetry en el script LUA de ELRS {#step-2-enable-backpack-telemetry-in-elrs-lua-script}
1. **Acceder al script LUA:**
      - Enciende tu transmisor y navega al menú System.
      - Ejecuta el script LUA de ELRS.

2. **Navegar a la sección Backpack:**
      - Desplázate para encontrar la sección "Backpack" dentro del script LUA.
      - Selecciona la opción "Telemetry".

3. **Activar Backpack Telemetry:**
      - Establece la opción "Telemetry" en `ESPNOW`.
      - Sal del script.

      **NOTA:** La telemetría de Backpack se transmite en la banda WiFi de 2.4G, vía ESPNOW (esto debería tener un impacto muy limitado en cualquier señal LoRa, ya que está modulada vía OFDM como un hotspot WiFi normal). Cada mensaje de telemetría que tu transmisor reciba de la aeronave será retransmitido vía ESPNOW. Puede que quieras desactivar Backpack Telemetry para reducir tu huella en el piso de ruido RF cuando no lo estés usando, especialmente si estás en algo como un día de carrera, donde a menudo hay contención en el espectro RF. Para desactivar Backpack Telemetry:

      - Ejecuta el script LUA de ELRS.
      - Desplázate para encontrar la sección "Backpack" dentro del script LUA.
      - Selecciona la opción "Telemetry".
      - Establece la opción "Telemetry" en `Off`.
      - Sal del script.

### Paso 3: Vincular los receptores con Backpack {#step-3-bind-backpack-receivers}
Asegúrate de que tus receptores con Backpack (p. ej., el que está en el Sentinel Antenna Tracker) estén vinculados usando tu bind phrase. Esto les permite recibir datos de telemetría enviados vía ESPNOW. Consulta [la guía de configuración ELRS de Sentinel](https://github.com/aat-sentinel/Documentation/blob/main/Sentinel%20AAT%20lite%20User%20Guide%20-%20ELRS%20setup.pdf)

## Usar la función de telemetría con el Sentinel Antenna Tracker {#using-the-telemetry-feature-with-sentinel-antenna-tracker}

### Configuración de Sentinel {#sentinel-configuration}
El Sentinel Antenna Tracker incluye un receptor ESP12 capable de Backpack que puede consumir marcos de telemetría ESPNOW. Asegúrate de que el tracker está correctamente configurado para suscribirse a paquetes de telemetría ESPNOW. Consulta [la guía de configuración ELRS de Sentinel](https://github.com/aat-sentinel/Documentation/blob/main/Sentinel%20AAT%20lite%20User%20Guide%20-%20ELRS%20setup.pdf)

### Ver los datos de telemetría {#viewing-telemetry-data}
Una vez configurado, enciende tu aeronave equipada con GPS y establece el enlace entre tu Transmisor y Receptor ELRS. Asegúrate de que la telemetría GPS se está recibiendo en tu mando (ve al menú Model en EdgeTX, e inspecciona la página Telemetry para asegurarte de que estás recibiendo coordenadas GPS). El Sentinel Antenna Tracker podrá leer datos GPS y otra información de telemetría del feed de telemetría proporcionado por el transmisor ELRS.

## Casos de uso avanzados {#advanced-use-cases}
Esta nueva función de telemetría puede expandirse para varias aplicaciones, p. ej.:

- Monitoreo de datos de vuelo en tiempo real.
- Integración con otros dispositivos compatibles con ESP Backpack.

Cualquier microcontrolador basado en ESP de Espressif, como el ESP32 o ESP8266 (y muchas variantes), es capaz de recibir marcos ESPNOW. Podría escribirse un firmware personalizado para decodificar la telemetría CRSF y consumirla en tu propia solución personalizada. Consulta [esta guía de ESPNOW](https://randomnerdtutorials.com/esp-now-esp32-arduino-ide/) para un ejemplo de desarrollo usando ESPNOW.

## Resolución de problemas {#troubleshooting}
Si encuentras problemas:

- **Sin datos de telemetría:** Asegúrate de que la opción "Telemetry" está establecida en `ESPNOW` en la sección Backpack del script LUA y de que el firmware está al día. Además comprueba que tu Telemetry Ratio está establecido en un valor capaz de proporcionar paquetes de telemetría frecuentes. Como regla general, un ratio en algún lugar entre 1:2 y aproximadamente 1:16 (dependiendo de tu tasa de paquetes) será suficiente. Consulta ["Packet Rate and Telemetry Ratio"](https://www.expresslrs.org/quick-start/transmitters/lua-howto/#packet-rate-and-telemetry-ratio) y [Telemetry](https://www.expresslrs.org/quick-start/pre-1stflight/#telemetry)

- **Problemas de vinculación:** Verifica que la bind phrase está correctamente establecida y coincide entre la Backpack en tu transmisor y el receptor Sentinel.

- **Interferencia:** La función Backpack Telemetry usa un enlace punto a punto basado en WiFi para reenviar la telemetría. El tracker Sentinel (u otro tipo de receptor con Backpack) debería estar dentro de los 10m del transmisor ELRS (idealmente 5m o menos) para una buena señal WiFi. Algunos transmisores ELRS tienen mejores antenas WiFi de Backpack que otros, así que tus resultados pueden variar dependiendo de tu hardware. Si estás experimentando caídas en el enlace entre ELRS y el tracker Sentinel (u otro tipo de receptor con Backpack), intenta acercar los dos, o muévete a un área con menos ruido WiFi.
