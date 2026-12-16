---
template: main.html
description: Configura tu controlador de vuelo para ExpressLRS con la ayuda de esta guía.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Configuración del RX serie {#serial-rx-setup}

Una vez que hayas [cableado](wiring-up.md) tu receptor a tu controlador de vuelo, necesitas configurar el UART para el RX serie. Esto suele hacerse en la pestaña Ports de tu configurador del controlador de vuelo.

En el ejemplo siguiente, el receptor está cableado al UART1 (pads TX1 y RX1), por lo que la columna Serial RX debería estar activada en UART1 en la pestaña Ports.

!!! note "NOTA"
    Este es SOLO un ejemplo. Configura tus Ports según cómo tengas [cableado](wiring-up.md) tu equipo, incluido el receptor.

<figure markdown>
![Pestaña Ports](../../assets/images/PortsTab.png)
<figcaption>Ejemplo de configuración del RX serie en Betaflight</figcaption>
</figure>

<figure markdown>
![Ports de INAV](../../assets/images/FC-portsconfig-INAV.png)
<figcaption>Ejemplo de configuración del RX serie en INAV</figcaption>
</figure>

## Protocolo del receptor serie {#serial-receiver-protocol}

Los receptores ExpressLRS basados en UART usan el protocolo serie CRSF para comunicarse con un controlador de vuelo.

Sigue los pasos siguientes para configurar tu protocolo de receptor serie:

1. Navega a la pestaña ++"Receiver"++ de tu configurador del controlador de vuelo.

2. Establece `Receiver Mode` o `Receiver Type` en {==Serial==}.

3. Establece `Serial Receiver Provider` en {==CRSF==}.

4. Establece `Telemetry` en {==Enabled==}.
    - En INAV, `Telemetry` se encuentra en la pestaña ++"Configuration"++.

5. Asegúrate de establecer `RSSI Channel` en {==Disabled==} si estás usando un sistema FPV analógico, o cualquier sistema FPV con soporte de MSP DisplayPort o "Canvas Mode".
    - Asegúrate también de que `RSSI ADC` esté en {==Disabled==}.


!!! Note
    La ubicación o las etiquetas de estos ajustes pueden cambiar de versión a versión de tu configurador del controlador de vuelo. Consulta las guías de usuario de tu configurador del controlador de vuelo.

<figure markdown>
![Pestaña Conf](../../assets/images/ConfigurationTab.png)
</figure>

<figure markdown>
![Configuración de INAV](../../assets/images/FC-rxconfig-INAV.png)
</figure>

<figure markdown>
![Configuración de INAV](../../assets/images/FC-config-INAV.png)
</figure>

## Inversión por software y modos dúplex {#software-inversion-and-duplex-modes}

El protocolo CRSF requiere un par UART completo, sin invertir y en modo full-duplex. Para comprobar estos ajustes, usa la pestaña ++"CLI"++ de tu configurador del controlador de vuelo y ejecuta `get serialrx`.

- `serialrx_inverted` debería estar en **OFF**; configúralo con `set serialrx_inverted = off`.
- `serialrx_halfduplex` debería estar en **OFF**; configúralo con `set serialrx_halfduplex = off`.
- No olvides usar `save` cuando hayas terminado de configurar estos ajustes.

!!! important
    Cierra tu configurador del controlador de vuelo una vez lo hayas configurado para ExpressLRS. Dejarlo abierto podría impedir que los pasos siguientes se completen correctamente, en particular el flasheo mediante Passthrough. También debes desenchufar el FC del USB antes de continuar con los pasos siguientes para refrescar la conexión.

Con tu controlador de vuelo configurado, ya puedes continuar con el siguiente paso: [Comprobando la versión de firmware del RX](./firmware-version.md).