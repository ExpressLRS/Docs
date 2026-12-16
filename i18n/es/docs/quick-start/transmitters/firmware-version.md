---
template: main.html
description: Conoce la versión del firmware de tu módulo TX de ExpressLRS.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## ¿Por qué tienes que conocer la versión del firmware? {#why-do-you-have-to-know-the-firmware-version}

Conocer la versión del firmware de ExpressLRS que tienes actualmente en tus dispositivos determinará si necesitas actualizar a una versión más nueva o si simplemente puedes vincular tus dispositivos sin actualizar. Para los nuevos en el hobby, o para los que están empezando con ExpressLRS, flashear un dispositivo nuevo puede resultar un poco intimidante.

Aun así, se recomienda actualizar tu equipo a la última versión de firmware para asegurarte de tener todas las correcciones de errores y las últimas funciones.

## Versión del firmware del módulo transmisor {#transmitter-module-firmware-version}
Hay tres métodos para determinar qué versión de firmware tienes actualmente en tu módulo transmisor

=== "via Lua Script"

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

    4. Desplázate hasta el final de la página y deberías ver la versión actual flashada en tu módulo TX.
        - Muestra que ambos tienen la versión de firmware 3.2.1 con el hash de Git 8dbbdb.

        <figure markdown>
        ![Información de versión de ExpressLRS a color](../../assets/images/LuaColor-version_info.jpg)
        <figcaption>Línea de versión del script Lua de ExpressLRS en pantallas a color</figcaption>
        </figure>

        <figure markdown>
        ![Información de versión de ExpressLRS en B/N](../../assets/images/LuaBW-version_info.jpg)
        <figcaption>Línea de versión del script Lua de ExpressLRS en pantallas monocromo</figcaption>
        </figure>

=== "via OLED Screen"

    Si tu módulo TX externo tiene pantalla, la pantalla de inicio debería mostrar los distintos parámetros configurados actualmente en el módulo. También mostrará la versión de firmware actual flashada en el módulo.

    <figure markdown>
    ![Información de versión de ExpressLRS a color](../../assets/images/OLED-version_info.jpg)
    <figcaption>Línea de versión en la pantalla OLED</figcaption>
    </figure>

=== "via Web UI"

    1. Pon tu módulo en modo WiFi.

        === "using the ExpressLRS Lua Script" 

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
            5. Selecciona `Enable WiFi` y pulsa ++enter++.
            
                <figure markdown>
                ![Lua WiFi]
                </figure>
            
            6. Aparecerá la pantalla `WiFi Running`. Tu módulo TX ya está en modo WiFi.
                - Si el script se detiene y muestra un Syntax Error, no te preocupes. El módulo sigue en modo WiFi. El Syntax Error puede deberse a que uses una radio antigua, un firmware EdgeTX/OpenTX antiguo o ambas cosas. También puede ser porque tu módulo TX tiene una versión de firmware anterior y estás usando un script Lua más reciente.

        === "using Auto WiFi mode"

            1. Con el módulo TX desconectado de la bahía de módulos de tu radio, aliméntalo bien mediante una fuente de alimentación externa (2S) o conectando un cable USB a su puerto USB.
            2. Déjalo al menos 60 s y el LED RGB pasará a un patrón de respiración verde, indicando que ya está en modo WiFi.
                - El ajuste Auto WiFi On Interval controla cuánto esperará el dispositivo para iniciar el modo WiFi cuando se enciende y no está recibiendo paquetes CRSF válidos.
                - Los módulos TX con pantalla OLED también mostrarán un mensaje para indicar que están en modo WiFi.

    2. Busca el punto de acceso `ExpressLRS TX`.
        ![WiFi Hotspot]{ align=right }

        - Si tu módulo TX se flasheó previamente con el SSID y la contraseña de tu red WiFi doméstica, y puede conectarse a esa red, el punto de acceso no aparecerá.
        - `expresslrs` es la contraseña de este punto de acceso.

        ??? question "¿Dónde está el punto de acceso? (haz clic/toca para expandir)"
            Si no encuentras el punto de acceso, asegúrate de que el dispositivo que uses sea capaz de conectarse a redes WiFi de 2.4GHz. Además, prueba a poner los dispositivos más cerca.
                
            Si todavía no encuentras el punto de acceso, lo más probable es que lo hayas configurado previamente con tu SSID y contraseña de WiFi, y se haya conectado a tu red WiFi.

        <br clear="right" />

    3. Carga la Web UI en tu navegador con estas direcciones:
        - http://10.0.0.1/ - Si te has conectado al punto de acceso `ExpressLRS TX`
            
            !!! Note
                Esta dirección IP también la usan a menudo algunos routers. Los ordenadores con conexión ethernet a sus routers descubrirán que esta página no carga la Web UI de ExpressLRS y en su lugar carga los paneles de configuración del router o del módem del ISP.

                Recomendamos desconectarte de la red primero o probar con otro dispositivo, p. ej. un smartphone o una tablet.
        
        - http://elrs_tx.local - Si estableciste previamente el SSID y la contraseña de tu red WiFi doméstica en tu módulo TX al flashearlo.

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

    4. El banner de la Web UI debería indicarte la versión de firmware flashada en tu módulo TX.

        <figure markdown>
        ![Banner de la Web UI](../../assets/images/web-banner.png)
        <figcaption>El banner de la Web UI de ExpressLRS</figcaption>
        </figure>

<hr />

Una vez que hayas determinado la versión de firmware flashada actualmente en tu módulo transmisor, podrás decidir si seguir usándolo tal cual o actualizar a la última versión.

!!! Info "Esquema de versionado"
    El esquema de versionado del firmware de ExpressLRS se basa en el [esquema de versionado semántico](https://semver.org/).

    Una versión se define o formatea como "Mayor.Menor.Parche"

        - mayor = nueva función importante y/o cambios incompatibles
        - menor = funciones o mejoras menores y/o targets nuevos
        - patch = correcciones de errores
    
    Ese primer número de la cadena de versión debería coincidir entre un módulo TX y un receptor.
    Ejemplos:

    - un módulo TX con cadena de versión 3.1.2 se sincronizará y funcionará con un receptor con versión de firmware 3.0.1
    - un módulo TX con cadena de versión 3.2.0 NO se sincronizará ni hará binding con un receptor con versión de firmware 2.4.0


Para la última versión de firmware de ExpressLRS, consulta la [página de Releases en GitHub](https://github.com/ExpressLRS/ExpressLRS/releases)

## Ya conozco la versión. ¿Y ahora qué? {#i-know-the-version-what-now}

=== "I have an old version"

    Consulta la [siguiente página](../transmitters/updating.md) para ver el procedimiento de actualización típico o expande la sección `Updating Transmitters` del menú de la izquierda como se muestra abajo.

    <figure markdown>
    ![Menú Actualizar transmisores](../../assets/images/menusectionUpdatingTransmitters.png)
    </figure>

    También puedes usar la barra de búsqueda en la parte superior de esta página para buscar la guía específica de actualización/flasheo de tu módulo TX.

=== "I have a recent one"

    Consulta el [procedimiento de binding](../binding.md) para sincronizar tu módulo TX con tu receptor.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw.png
[WiFi Hotspot]: ../../assets/images/WifiHotspotTX.png
