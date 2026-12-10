---
template: main.html
description: Conoce la versión del firmware de tu receptor ExpressLRS.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## ¿Por qué tienes que conocer la versión del firmware? {#why-do-you-have-to-know-the-firmware-version}

Conocer la versión del firmware de ExpressLRS que tienes actualmente en tus dispositivos determinará si necesitas actualizar a una versión más nueva o si simplemente puedes vincular tus dispositivos sin actualizar. Para los nuevos en el hobby, o para los que están empezando con ExpressLRS, flashear un dispositivo nuevo puede resultar un poco intimidante.

Aun así, se recomienda actualizar tu equipo a la última versión de firmware para asegurarte de tener todas las correcciones de errores y las últimas funciones.

## Versión del firmware del receptor {#receiver-firmware-version}

=== "via Web UI"

    1. Pon tu receptor en modo WiFi.

        === "using Auto WiFi mode"

            1. Enciende tu receptor.
                            
                - Si tienes que conectar una LiPo para encender tu receptor:

                    - asegúrate de haber comprobado ya el cableado del paso anterior.
                    - asegúrate de tener algo de flujo de aire soplando sobre tu Video Transmitter (VTX). También puedes desconectarlo temporalmente del controlador de vuelo.

                - Si ya está alimentado y conectado, o sincronizado con un módulo TX, apaga primero la radio y el módulo TX y luego reinicia el receptor (apágalo y vuelve a encenderlo).

            2. Déjalo al menos 60 s y el LED pasará a un patrón de parpadeo rápido o de respiración verde (para receptores que usan un LED RGB), indicando que ya está en modo WiFi.

                - El ajuste Auto WiFi On Interval controla cuánto esperará el dispositivo para iniciar el modo WiFi cuando se enciende y no está recibiendo paquetes CRSF válidos.

                <figure markdown>
                ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                </figure>

        === "using the ExpressLRS Lua Script" 

            !!! Note
                Este método solo funciona si tu receptor ya está sincronizado y vinculado con tu módulo TX.

            1. Pulsa la tecla ++"SYS"++ de tu radio.
                - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
                - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.
            2. Ahora estás en el menú Tools donde se encuentran los scripts Lua. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.
                - Si no encuentras el script, descárgalo de [esta página](../transmitters/lua-howto.md) y guárdalo en la carpeta Scripts/Tools/ de la tarjeta SD de tu radio.
            3. Pulsa ++enter++ para cargarlo.
            
                <figure markdown >
                ![Lua Running]
                </figure> 

                - Si el script se queda atascado en una pantalla "Loading...", vuelve a la página [Preparación de la radio](../transmitters/tx-prep.md) y asegúrate de haber configurado tu radio correctamente para usar ExpressLRS.
            4. Desplázate hacia abajo y selecciona `Wifi Connectivity` y pulsa ++enter++.
            5. Selecciona `Enable RX WiFi` y pulsa ++enter++.
            
                <figure markdown>
                ![Lua WiFi]
                </figure>
            
            6. El LED del receptor pasará a un patrón de parpadeo rápido o de respiración verde (para receptores que usan un LED RGB), indicando que ya está en modo WiFi.

                <figure markdown>
                ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                </figure>

    2. Busca el punto de acceso `ExpressLRS RX`.
        ![WiFi Hotspot]{ align=right }

        - Si tu receptor se flasheó previamente con el SSID y la contraseña de tu WiFi de casa, y puede conectarse a esa red WiFi, el punto de acceso no aparecerá.
        - `expresslrs` es la contraseña de este punto de acceso.

        ??? question "¿Dónde está el punto de acceso? (haz clic/toca para expandir)"
            Si no encuentras el punto de acceso, asegúrate de que el dispositivo que uses sea capaz de conectarse a redes WiFi de 2.4GHz. Además, prueba a poner los dispositivos más cerca.
                
            Si todavía no encuentras el punto de acceso, lo más probable es que lo hayas configurado previamente con tu SSID y contraseña de WiFi, y se haya conectado a tu red WiFi.

        <br clear="right" />

    3. Carga la Web UI en tu navegador con estas direcciones:
        - http://10.0.0.1/ - Si te has conectado al punto de acceso `ExpressLRS RX`
            
            !!! Note
                Esta dirección IP también la usan a menudo algunos routers. Los ordenadores con conexión ethernet a sus routers descubrirán que esta página no carga la Web UI de ExpressLRS y en su lugar carga los paneles de configuración del router o del módem del ISP.

                Recomendamos desconectarte de la red primero o probar con otro dispositivo, p. ej. un smartphone o una tablet.
        
        - http://elrs_rx.local - Si estableciste previamente el SSID y la contraseña de tu WiFi de casa en el receptor al flashearlo.

            !!! Note
                Si tu navegador no puede resolver esta dirección, lo más probable es que MDNS no esté configurado o no funcione en tu ordenador o red.

            ??? tip "¡Usa la dirección IP en su lugar! (haz clic/toca para expandir)"
                === "The `arp` Command"

                    1. Abre una ventana de Command Prompt en tu ordenador.
                    2. Ejecuta el comando `arp -a`, que lista todos los dispositivos de la red.
                    3. Prueba cada una de las direcciones IP marcadas como `Dynamic` como URL en tu navegador hasta llegar a la Web UI de ExpressLRS.

                === "Router DHCP List"
                    1. Inicia sesión en el panel de tu router.
                    2. Revisa la lista DHCP y busca el dispositivo "elrs".
                    3. Toma nota de la dirección IP que da tu router.
                    4. Usa esta dirección IP como URL en tu navegador.

    4. El banner de la Web UI debería indicarte la versión de firmware flasheada en tu receptor.

        <figure markdown>
        ![Banner de la Web UI](../../assets/images/web-banner-rx.png)
        <figcaption>El banner de la Web UI de ExpressLRS </figcaption>
        </figure>

=== "via Lua Script"

    !!! Note
        Este método solo funciona si tu receptor ya está sincronizado y vinculado con tu módulo TX.

    1. Pulsa la tecla ++"SYS"++ de tu radio.

        - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
        - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.

    2. Ahora estás en el menú Tools donde se encuentran los scripts Lua. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.

        - Si no encuentras el script, descárgalo de [esta página](../transmitters/lua-howto.md) y guárdalo en la carpeta Scripts/Tools/ de la tarjeta SD de tu radio.

    3. Pulsa la tecla ++enter++ para activar el script.

        <figure markdown >
        ![Lua Running]
        </figure> 

        - Si el script se queda atascado en una pantalla "Loading...", vuelve a la página [Preparación de la radio](../transmitters/tx-prep.md) y asegúrate de haber configurado tu radio correctamente para usar ExpressLRS.

    4. Desplázate hasta el final de la página y selecciona `Other Devices`.

    5. Pulsa la tecla ++enter++ para abrir la carpeta.

    6. Selecciona el dispositivo receptor y pulsa ++enter++ para consultar sus parámetros.

    7. La imagen siguiente muestra la información de la versión de firmware del receptor.
        - Muestra que el receptor Happymodel EP tiene la versión de firmware 3.2.1 con el hash de Git 8dbbdb.

        <figure markdown>
        ![Información de versión del RX ExpressLRS a color](../../assets/images/LuaColor-RXversion_info.jpg)
        <figcaption>Línea de versión del receptor en radios con pantalla a color</figcaption>
        </figure>

<hr />

Una vez que hayas determinado la versión de firmware flasheada actualmente en tu receptor, podrás decidir si seguir usándolo tal cual o actualizar a la última versión.

!!! Info "Esquema de versionado"
    El esquema de versionado del firmware de ExpressLRS se basa en el [esquema de versionado semántico](https://semver.org/).

    Una versión se define o formatea como "Mayor.Menor.Parche"

        - mayor = nueva función importante y/o cambios incompatibles
        - menor = funciones o mejoras menores y/o targets nuevos
        - patch = correcciones de errores
    
    Ese primer número de la cadena de versión debería coincidir entre un módulo TX y un receptor.
    Ejemplos:

    - un receptor con cadena de versión 3.1.2 se sincronizará y funcionará con un módulo TX con versión de firmware 3.0.1
    - un receptor con cadena de versión 3.2.0 NO se sincronizará ni hará binding con un módulo TX con versión de firmware 2.4.0


Para la última versión de firmware de ExpressLRS, consulta la [página de Releases en GitHub](https://github.com/ExpressLRS/ExpressLRS/releases)

## Ya conozco la versión. ¿Y ahora qué? {#i-know-the-version-what-now}

=== "I have an old version"

    Consulta la [siguiente página](../receivers/updating.md) para ver el procedimiento de actualización típico o expande la sección `Updating Receivers` del menú de la izquierda como se muestra abajo.

    <figure markdown>
    ![Menú Actualizar receptores](../../assets/images/menusectionUpdatingReceivers.png)
    </figure>

    También puedes usar la barra de búsqueda en la parte superior de esta página para buscar la guía específica de actualización/flasheo de tu receptor.

=== "I have a recent one"

    Consulta el [procedimiento de binding](../binding.md) para sincronizar tu receptor con tu módulo TX.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[WiFi Hotspot]: ../../assets/images/WifiHotspot.png
