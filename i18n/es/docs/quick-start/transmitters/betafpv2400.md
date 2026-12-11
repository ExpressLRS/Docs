---
template: main.html
description: Guía de flasheo de los módulos TX BetaFPV 2.4GHz mediante WiFi, UART o EdgeTX Passthrough.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! danger Aviso importante
    Si estás flasheando/actualizando tu módulo TX mediante WiFi por primera vez desde el firmware de fábrica, o desde un firmware anterior, a firmware ExpressLRS 3.x, primero necesitarás flashearlo a la versión 2.5.2 y luego flashearlo con el binario [Repartitioner](https://github.com/ExpressLRS/repartitioner) (archivo [file](https://github.com/ExpressLRS/repartitioner/releases/download/1.0/repartitioner.bin) (clic derecho, guardar como)). Si se queja de Target Mismatch, simplemente haz clic en `Flash Anyway`. Solo entonces podrás flashear al firmware 3.x mediante WiFi.

    Joshua Bardwell tiene un vídeo al respecto [aquí](https://www.youtube.com/watch?v=2kcRi1cHejM).

    Actualizar a 3.x mediante UART o ETX Passthrough no requiere el firmware 2.5.2 ni el Repartitioner.

## Flashear/actualizar el firmware de tu módulo TX {#flashingupdating-your-tx-module-firmware}

=== "via WiFi"

    <figure markdown>
    ![mediante WiFi](../../assets/images/Method_TX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "¡Atención!"
            Esta opción solo es posible si no has flasheado ni configurado previamente tu módulo TX con el SSID y la contraseña de tu red WiFi doméstica, o si no logra conectarse a esa red porque el router está apagado o no es accesible.

        1. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
            ![Configurator Release]{ align=right }

            - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
            - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

            <br clear="right" />

        2. Selecciona la Device Category y el Device target que correspondan a tu hardware.

            - Device Category: 
                - `BETAFPV 2.4 GHz`

            - Device:
                - `BETAFPV 2.4GHz Nano TX`
                - `BETAFPV 2.4GHz Micro TX`
                - `BETAFPV 2.4GHz 1W Micro TX`
                - `BETAFPV SuperG 2.4GHz Gemini TX`

        3. Establece el Flashing Method en `WiFi`.

            <figure markdown>
            ![mediante WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        4. Establece las [opciones de firmware](../firmware-options.md) para tu dispositivo.
            - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
            - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
            - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
        5. Haz clic en el botón ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Una vez que termine el proceso de Build, debería aparecer una ventana de la carpeta Temp con tus binarios de firmware.

            ![Temp TX]{ align=right }

            - No cierres esta carpeta Temp, porque es de donde tomarás tu firmware en los pasos posteriores. Si planeas usar tu teléfono o tablet para subir el archivo de firmware más adelante, copia el archivo de firmware a tu dispositivo.

            !!! tip AVISO
                Con el lanzamiento de ExpressLRS 3.3.0 y ExpressLRS Configurator 1.6.0, solo aparecerá un archivo. Usa el archivo `firmware.bin` para los pasos siguientes.

            <br clear="right" />
            
        7. Pulsa la tecla ++"SYS"++ de tu radio para mostrar el menú Tools, donde se encuentran los scripts Lua.
            - Las radios antiguas o las que solo tienen una tecla de menú deben mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
            - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.

        8. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Si no encuentras el script, descárgalo de [esta página](../transmitters/lua-howto.md) y guárdalo en la carpeta Scripts/Tools/ de la tarjeta SD de tu radio.

        9. Pulsa ++enter++ para cargarlo.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Si el script se queda atascado en una pantalla "Loading...", vuelve a la página [Preparación de la radio](../transmitters/tx-prep.md) y asegúrate de haber configurado tu radio correctamente para usar ExpressLRS.
        10. Desplázate hacia abajo y selecciona `WiFi Connectivity` y pulsa ++enter++.
        11. Selecciona `Enable WiFi` y pulsa ++enter++.

            <figure markdown>
            ![Lua WiFi]
            </figure>

        12. Aparecerá la pantalla `WiFi Running`. Tu módulo TX ya está en modo WiFi.
            - No te preocupes si el script se detiene y muestra un Syntax Error. El módulo sigue en modo WiFi. El Syntax Error puede deberse a que uses una radio antigua, un firmware EdgeTX/OpenTX antiguo o ambas cosas. También puede ser porque tu módulo TX tiene una versión de firmware anterior y estás usando un script Lua más reciente.

        13. Con un dispositivo compatible con WiFi, como tu smartphone o portátil, busca el punto de acceso `ExpressLRS TX`. Conéctate a este punto de acceso.

            ![Punto de acceso WiFi](../../assets/images/WifiHotspotTX.png){ align=right }

            - Si tu módulo TX se flasheó previamente con el SSID y la contraseña de tu red WiFi doméstica, y puede conectarse a esa red, el punto de acceso no aparecerá.
            - `expresslrs` es la contraseña de este punto de acceso.

            ??? question "¿Dónde está el punto de acceso? (haz clic/toca para expandir)"
                Si no encuentras el punto de acceso, asegúrate de que el dispositivo que uses sea capaz de conectarse a redes WiFi de 2.4GHz. Además, prueba a poner los dispositivos más cerca.
                
                Si todavía no encuentras el punto de acceso, lo más probable es que lo hayas configurado previamente con tu SSID y contraseña de WiFi, y se haya conectado a tu red WiFi.

            <br clear="right" />

        14. Una vez conectado al punto de acceso `ExpressLRS TX`, abre una ventana del navegador, escribe la dirección IP `10.0.0.1` en la barra de direcciones y pulsa ++enter++. Se cargará la Web UI de ExpressLRS.
        15. Activa la pestaña `Update`.

            <figure markdown>
            ![Pestaña de actualización TX][TX update tab]
            </figure>

            - Si tu módulo TX todavía tiene una versión de firmware anterior, no habrá pestaña Update y en su lugar tendrás que desplazarte hacia abajo para encontrar la sección Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        16. Arrastra y suelta el archivo de firmware desde la carpeta Temp al campo File Upload.
            - También puedes usar el botón Browse o Choose File y buscar el archivo tú mismo, especialmente si lo copiaste o moviste a otro lugar en un paso anterior.
        17. Haz clic en el botón ++"Update"++ para iniciar el procedimiento de actualización.
        18. Espera a que el archivo de firmware se suba y se flashee en tu dispositivo. Solo toma un par de minutos, y verás el mensaje emergente de éxito.

            <figure markdown>
            ![Success WiFi]
            </figure>

        19. En tu radio, la pantalla `WiFi Running` debería desaparecer y volver al menú WiFi Connectivity del script Lua de ExpressLRS.
        20. Mantén pulsada la tecla ++"RTN"++ para salir del script Lua de ExpressLRS. Luego vuelve a cargarlo para comprobar la versión del firmware de ExpressLRS y verificar que tu módulo TX se ha actualizado.

    === "Manual Upload via Local WiFi"

        !!! Info "¡Atención!"
            Esta opción solo es posible si has flasheado o configurado previamente tu módulo TX con el SSID y la contraseña de tu red WiFi doméstica, y el módulo puede conectarse a esa red.

        1. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
            ![Configurator Release]{ align=right }

            - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
            - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

            <br clear="right" />
        2. Selecciona la Device Category y el Device target que correspondan a tu hardware.

            - Device Category: 
                - `BETAFPV 2.4 GHz`

            - Device:
                - `BETAFPV 2.4GHz Nano TX`
                - `BETAFPV 2.4GHz Micro TX`
                - `BETAFPV 2.4GHz 1W Micro TX`
                - `BETAFPV SuperG 2.4GHz Gemini TX`

        3. Establece el Flashing Method en `WiFi`.

            <figure markdown>
            ![mediante WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        4. Establece las [opciones de firmware](../firmware-options.md) para tu dispositivo.
            - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
            - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
            - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
        5. Haz clic en el botón ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Una vez que termine el proceso de Build, debería aparecer una ventana de la carpeta Temp con tus binarios de firmware.
            ![Temp TX]{ align=right }

            - No cierres esta carpeta Temp, porque es de donde tomarás tu firmware en los pasos posteriores. Si planeas usar tu teléfono o tablet para subir el archivo de firmware más adelante, copia el archivo de firmware a tu dispositivo.

            !!! tip AVISO
                Con el lanzamiento de ExpressLRS 3.3.0 y ExpressLRS Configurator 1.6.0, solo aparecerá un archivo. Usa el archivo `firmware.bin` para los pasos siguientes.

            <br clear="right" />
        7. Pulsa la tecla ++"SYS"++ de tu radio para mostrar el menú Tools, donde se encuentran los scripts Lua.
            - Las radios antiguas o las que solo tienen una tecla de menú deben mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
            - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.

        8. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Si no encuentras el script, descárgalo de [esta página](../transmitters/lua-howto.md) y guárdalo en la carpeta Scripts/Tools/ de la tarjeta SD de tu radio.

        9. Pulsa ++enter++ para cargarlo.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Si el script se queda atascado en una pantalla "Loading...", vuelve a la página [Preparación de la radio](../transmitters/tx-prep.md) y asegúrate de haber configurado tu radio correctamente para usar ExpressLRS.
        10. Desplázate hacia abajo y selecciona `WiFi Connectivity` y pulsa ++enter++.
        11. Selecciona `Enable WiFi` y pulsa ++enter++.
            
            <figure markdown>
            ![Lua WiFi]
            </figure>

        12. Aparecerá la pantalla `WiFi Running`. Tu módulo TX ya está en modo WiFi.
            - No te preocupes si el script se detiene y muestra un Syntax Error. El módulo sigue en modo WiFi. El Syntax Error puede deberse a que uses una radio antigua, un firmware EdgeTX/OpenTX antiguo o ambas cosas. También puede ser porque tu módulo TX tiene una versión de firmware anterior y estás usando un script Lua más reciente.

        13. Con tu módulo ahora en modo WiFi y habiéndose podido conectar a tu red WiFi local, abre una ventana del navegador en cualquier dispositivo compatible con WiFi que también esté conectado a la misma red WiFi local. Escribe la dirección http://elrs_tx.local en la barra de direcciones de tu navegador. Debería cargarse la Web UI de ExpressLRS.
            - Si tu navegador no puede resolver esta dirección y no puede cargar la Web UI de ExpressLRS, significa que MDNS no funciona en tu dispositivo o red.

            ??? tip "¡MDNS no funciona! (haz clic/toca para expandir)"
                === "The `arp` Command"

                    1. Abre una ventana de Command Prompt en tu ordenador.
                    2. Ejecuta el comando `arp -a`, que lista todos los dispositivos de la red.
                    3. Usa cada una de las direcciones IP marcadas como `Dynamic` como URL en tu navegador hasta llegar a la Web UI de ExpressLRS.

                === "Router DHCP List"
                    1. Inicia sesión en el panel de tu router.
                    2. Revisa la lista DHCP y busca el dispositivo "elrs".
                    3. Toma nota de la dirección IP que da tu router.
                    4. Usa esta dirección IP como URL en tu navegador.

        14. Activa la pestaña `Update`.

            <figure markdown>
            ![Pestaña de actualización TX][TX update tab]
            </figure>

            - Si tu módulo TX todavía tiene una versión de firmware anterior, no habrá pestaña Update y en su lugar tendrás que desplazarte hacia abajo para encontrar la sección Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        15. Arrastra y suelta el archivo de firmware desde la carpeta Temp al campo File Upload.
            - También puedes usar el botón Browse o Choose File y buscar el archivo tú mismo, especialmente si lo copiaste o moviste a otro lugar en un paso anterior.
        16. Haz clic en el botón ++"Update"++ para iniciar el procedimiento de actualización.
        17. Espera a que el archivo de firmware se suba y se flashee en tu dispositivo. Solo toma un par de minutos, y verás el mensaje emergente de éxito.

            <figure markdown>
            ![Success WiFi]
            </figure>

        18. En tu radio, la pantalla `WiFi Running` debería desaparecer y volver al menú WiFi Connectivity del script Lua de ExpressLRS.
        19. Mantén pulsada la tecla ++"RTN"++ para salir del script Lua de ExpressLRS. Luego vuelve a cargarlo para comprobar la versión del firmware de ExpressLRS y verificar que tu módulo TX se ha actualizado.

    === "Auto Upload"

        !!! Info "¡Atención!"
            Esta opción solo es posible si has flasheado o configurado previamente tu módulo TX con el SSID y la contraseña de tu red WiFi doméstica, y el módulo puede conectarse a esa red.
            
            MDNS también debe funcionar para que tu navegador pueda resolver la dirección http://elrs_tx.local y cargar la Web UI de ExpressLRS desde dicha dirección.

        1. Pulsa la tecla ++"SYS"++ de tu radio para mostrar el menú Tools, donde se encuentran los scripts Lua.
            - Las radios antiguas o las que solo tienen una tecla de menú deben mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
            - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.

        2. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.

            <figure markdown>
            ![Lua Script]
            </figure>

            - Si no encuentras el script, descárgalo de [esta página](../transmitters/lua-howto.md) y guárdalo en la carpeta Scripts/Tools/ de la tarjeta SD de tu radio.

        3. Pulsa ++enter++ para cargarlo.

            <figure markdown>
            ![Lua Running]
            </figure>

            - Si el script se queda atascado en una pantalla "Loading...", vuelve a la página [Preparación de la radio](../transmitters/tx-prep.md) y asegúrate de haber configurado tu radio correctamente para usar ExpressLRS.
        4. Desplázate hacia abajo y selecciona `WiFi Connectivity` y pulsa ++enter++.
        5. Selecciona `Enable WiFi` y pulsa ++enter++.
            
            <figure markdown>
            ![Lua WiFi]
            </figure>
            
        6. Aparecerá la pantalla `WiFi Running`. Tu módulo TX ya está en modo WiFi.
            - No te preocupes si el script se detiene y muestra un Syntax Error. El módulo sigue en modo WiFi. El Syntax Error puede deberse a que uses una radio antigua, un firmware EdgeTX/OpenTX antiguo o ambas cosas. También puede ser porque tu módulo TX tiene una versión de firmware anterior y estás usando un script Lua más reciente.
        7. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
            ![Configurator Release]{ align=right }

            - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
            - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

            <br clear="right" />
        8. Selecciona la Device Category y el Device target que correspondan a tu hardware.

            - Device Category: 
                - `BETAFPV 2.4 GHz`

            - Device:
                - `BETAFPV 2.4GHz Nano TX`
                - `BETAFPV 2.4GHz Micro TX`
                - `BETAFPV 2.4GHz 1W Micro TX`
                - `BETAFPV SuperG 2.4GHz Gemini TX`

        9. Establece el Flashing Method en `WiFi`.

            <figure markdown>
            ![mediante WiFi](../../assets/images/Method_TX_WiFi.png)
            </figure>

        10. Establece las [opciones de firmware](../firmware-options.md) para tu dispositivo.
            - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
            - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
            - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
        11. Haz clic en el botón ++"Flash"++.

            <figure markdown>
            ![Flash]
            </figure>
        
        12. Espera a que termine la subida. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

            <figure markdown>
            ![Registro de actualización WiFi](../../assets/images/WifiUpdateLog.png)
            </figure>

        13. En tu radio, la pantalla `WiFi Running` debería desaparecer y volver al menú WiFi Connectivity del script Lua de ExpressLRS.
        14. Mantén pulsada la tecla ++"RTN"++ para salir del script Lua de ExpressLRS. Luego vuelve a cargarlo para comprobar la versión del firmware de ExpressLRS y verificar que tu módulo TX se ha actualizado.


=== "via UART"

    <figure markdown>
    ![mediante UART](../../assets/images/Method_TX_UART.png)
    </figure>

    1. Conecta tu módulo TX a tu ordenador mediante un cable de datos USB. Mejor si lo quitas de tu radio.

    2. Determina si tu módulo TX está siendo detectado correctamente como un dispositivo USB-to-UART.

        ![CP210x]{ align=right }

        - Los usuarios de Windows pueden comprobarlo en el Device Manager, en el grupo de dispositivos Ports.
        - Se necesitarán controladores si el módulo TX no está siendo detectado correctamente. Esto se indica con un triángulo amarillo de precaución :material-alert-outline: en el Device Manager.
        - Puedes descargar los controladores desde aquí: [Controladores CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers?tab=downloads)
            - Los usuarios de Windows deberían descargar el paquete `CP210x Windows Drivers` para una instalación más sencilla. Descomprime/extrae el contenido del paquete y ejecuta el asistente de instalación.

        <br clear="right" />
    3. Algunos módulos TX tienen switches para cambiar cómo interactúa el puerto USB con los distintos componentes del módulo. Asegúrate de ponerlo en la posición de "Flashing the TX Module via UART".

        - Los módulos BetaFPV Micro tienen dipswitches en la parte trasera. Pon los switches 1 y 2 en On, y el resto de los switches en Off.

        <figure markdown>
        ![Dipswitches del BetaFPV Micro](https://user-images.githubusercontent.com/1081265/208266962-2e00a222-d44f-48b8-8ea0-e4a9a8433e64.png)
        </figure>

    4. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
        - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

        <br clear="right" />
    5. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `BETAFPV 2.4 GHz`

        - Device:
            - `BETAFPV 2.4GHz Nano TX`
            - `BETAFPV 2.4GHz Micro TX`
            - `BETAFPV 2.4GHz 1W Micro TX`
            - `BETAFPV SuperG 2.4GHz Gemini TX`

    6. Establece el Flashing Method en `UART`

        <figure markdown>
        ![mediante UART](../../assets/images/Method_TX_UART.png)
        </figure>

    7. Establece las [opciones de firmware](../firmware-options.md) para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
        - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
    8. Haz clic en el botón ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    9. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.
    10. Desenchufa tu módulo del USB. Devuelve los dipswitches traseros a la posición de "Normal Operation".
        - Los switches 1, 2, 5, 6, 7 deberían estar en Off; el 3 y el 4 en On. Aplicable solo al módulo de tamaño Micro.
    11. Vuelve a conectar tu módulo TX al bahía de módulos externa de tu radio.
    12. Usa el [ExpressLRS Lua Script] desde el menú Tools para comprobar si la versión de firmware se actualizó.

## ¿No se puede flashear? {#cannot-flash}

Si has seguido cualquiera de los pasos anteriores y todavía no consigues que tus dispositivos se flasheen y actualicen, consulta este vídeo para conocer la explicación del motivo y la solución para flashear y actualizar tus dispositivos (aplicable solo a los módulos Nano).

<figure markdown>
<iframe width="688" height="387" src="https://www.youtube.com/embed/Pt5rMp7Zs8s" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

[Lua Script]: ../../assets/images/lua1.jpg
[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp TX]: ../../assets/images/build-temp-tx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[TX update tab]: ../../assets/images/web-update-tx.png
[Success WiFi]: ../../assets/images/txmoduleWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
