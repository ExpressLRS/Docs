---
template: main.html
description: ¡ExpressLRS se puede usar con ArduPilot! Esta guía te cubre con los parámetros correctos de ArduPilot.
---

![Banner de configuración](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Configuración serie de ArduPilot {#ardupilot-serial-setup}

El firmware ArduPilot debe ser 4.1 o superior para ejecutar el protocolo CRSF.
Igual que con cualquier receptor basado en serie, necesitas conectar los pads TX/RX a un UART de tu controlador de vuelo, y luego activar Serial RX en el UART correspondiente en ArduPilot.
En mission planner, tendrás que ir a la ```config tab -> parameter tree```
```
SERIALx_PROTOCOL = 23 (RCIN)
RSSI_TYPE = 3 (ReceiverProtocol)
```
Nuestro packet rate es diferente del packet rate CRSF de ArduPilot, y ArduPilot seguirá informando del desajuste, pero recientemente tienen una opción para suprimir el informe. Actualmente ArduPilot proporciona una manera de suprimir esta notificación con el parámetro siguiente. (esto no causará ningún efecto al enlace RC ni al enlace de telemetría.)
```
RC_OPTIONS turn on Bit 9th which is  "Suppress CRSF mode/rate message for ELRS systems".
```
Otro bit que deberías activar en RC_Options es el uso del baud rate de 420K. Los receptores ExpressLRS usan Baudrate de 420K para hablar con los controladores de vuelo.

<figure markdown>
![RC_Options Bitmask](../assets/images/ArduRCOPTIONS.png)
</figure>

Una vez hayas establecido el parámetro anterior, reinicia el controlador de vuelo desconectando y volviendo a conectar la batería y el USB. ArduPilot debería funcionar automáticamente con ELRS, pero si falla, establece el 9º bit del parámetro ``RC_PROTOCOL`` en 1 (opción CRSF)
 y establece el otro parámetro como se muestra abajo:
```
SERIALx_PROTOCOL = 23 (RCIN)
SERIALx_BAUD = 115
RSSI_TYPE = 3 (ReceiverProtocol)
```

## Modos de vuelo de ArduPilot {#ardupilot-flight-modes}
El canal de modos de vuelo predeterminado de ArduPilot es el canal 8, pero el canal de 8 posiciones de ELRS está en el canal 12 (en modo de switch hybrid). Tendrás que configurar tu radio para usar el canal 12 como modos de vuelo y establecer el parámetro de ArduPilot:
```
FLTMODE_CH=12
```
si estás usando el modo Wide Switch (solo disponible en ELRS V2 y superior), puedes usar cualquier canal para tu selección de 8 modos de vuelo (excepto el canal 15, que es LQ, y el canal 16, que es RSSI).
## RSSI y Link Quality de ArduPilot {#ardupilot-rssi-and-link-quality}
Para que RSSI y LQ se muestren en el OSD (en %), establece:
```
RSSI_TYPE = 3 (ReceiverProtocol)
```

y ve a tu pestaña OSD, y coloca tus elementos RSSI y LQ donde quieras que estén.

Si sientes algún retraso o lag en el control, comprueba la conexión del RX al controlador de vuelo.
En algunos controladores de vuelo tienes que usar un pin de entrada con soporte DMA completo.

¡Feliz vuelo! :airplane:
