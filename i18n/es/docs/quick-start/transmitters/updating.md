---
template: main.html
description: Directrices generales para la actualización del firmware del módulo TX de ExpressLRS.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Métodos de actualización de módulos TX basados en ESP {#esp-based-tx-module-updating-methods}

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

            !!! tip "AVISO"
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

            !!! tip "AVISO"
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
        - Algunos módulos TX requieren desmontarse antes de poder acceder al puerto USB.
    2. Determina si tu módulo TX está siendo detectado correctamente como un dispositivo USB-to-UART.

        ![CP210x]{ align=right }

        - Los usuarios de Windows pueden comprobarlo en el Device Manager, en el grupo de dispositivos Ports.
        - Se necesitarán controladores si el módulo TX no está siendo detectado correctamente. Esto se indica con un triángulo amarillo de precaución :material-alert-outline: en el Device Manager.
        - Los chips USB-to-UART comúnmente usados en los módulos ExpressLRS incluyen: [CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers?tab=downloads), [CH340](https://sparks.gogo.co.nz/ch340.html) y el [CH9102](https://sparks.gogo.co.nz/ch340.html) (enlaces a las páginas de descarga de controladores).

        <br clear="right" />
    3. Algunos módulos TX tienen switches para cambiar cómo interactúa el puerto USB con los distintos componentes del módulo. Asegúrate de ponerlo en la posición de "Flashing the TX Module via UART".
        - La línea de módulos ES24TX de Happymodel tiene bloques de jumper o dipswitches dentro del módulo.
        - Los módulos BetaFPV Micro tienen dipswitches en la parte trasera.
    4. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
        - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

        <br clear="right" />
    5. Selecciona la Device Category y el Device target que correspondan a tu hardware.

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
    10. Desenchufa tu módulo del USB. Devuelve cualquier dipswitch o bloque de jumper a su posición de "Normal Operation".
    11. Vuelve a conectar tu módulo TX al bahía de módulos externa de tu radio.
    12. Usa el [ExpressLRS Lua Script] desde el menú Tools para comprobar si la versión de firmware se actualizó.

=== "via ETX Passthrough"

    <figure markdown>
    ![mediante EdgeTX Passthrough](../../assets/images/Method_intTX_EdgeTXPassthrough.png)
    </figure>

    !!! info "Información"
        ETX Passthrough es el resultado del esfuerzo colaborativo entre RadioMaster, EdgeTX y ExpressLRS.

        Solo está disponible en radios con módulos ExpressLRS internos.
    
    Antes de empezar, asegúrate de tener la última versión de firmware de EdgeTX en tu radio. Consulta la [documentación](https://github.com/EdgeTX/edgetx.github.io/wiki/EdgeTX-Installation-Guide) de EdgeTX sobre el proceso de actualización.

    - `TX16S MK2`: actualízala al menos a EdgeTX 2.7.0 (f79978b) o EdgeTX 2.7.1 (a55aff0).
    - `Zorro`: actualízala al menos a EdgeTX 2.7.0 (f79978b) o EdgeTX 2.7.1 (a55aff0). A menudo viene con una versión anterior de EdgeTX 2.7.0 (2bdd4974), lo que resulta en un flasheo fallido.
    - `TX12 MK2`: actualízala al menos a EdgeTX 2.8.0 (f6d140e) para tener soporte completo de EdgeTX.
    - `Boxer`: el firmware EdgeTX de fábrica debería basarse en una versión inicial de EdgeTX 2.8.0 y no necesitaría actualización.
    - `BetaFPV Lite Radio 3 Pro`: actualízala al menos a EdgeTX 2.8.0 (f6d140e) para tener soporte completo de EdgeTX.
    - `Jumper T-Pro`: actualízala al menos a EdgeTX 2.7.1 (a55aff0) para tener soporte completo de EdgeTX.
    - `Jumper T-Lite V2`: actualízala al menos a EdgeTX 2.8.0 (f6d140e) para tener soporte completo de EdgeTX.

    ??? Tip "Procedimiento de actualización de EdgeTX más simple (haz clic/toca para expandir)"
        1. Visita http://buddy.edgetx.org/.
        2. Selecciona la versión de EdgeTX y el modelo de radio que quieres actualizar en la columna de la izquierda.
        3. Haz clic en el botón ++"Download .bin"++ en la parte inferior de la página.
        4. Guarda el archivo de firmware en la tarjeta SD de tu radio, dentro de la carpeta `Firmware`.
        5. Reinicia la radio en modo DFU/Bootloader.
            - Apaga tu radio.
            - Mantén pulsados los dos interruptores Trim horizontales y luego pulsa el botón de encendido. La pantalla debería iluminarse. Suelta los botones.
            - Algunas radios tienen un procedimiento diferente, como la BetaFPV Lite Radio 3 Pro. Consulta el manual para ver los pasos para meterla en este modo DFU/Bootloader.
        6. Selecciona `Write Firmware`.
        7. Navega hasta el archivo de firmware de EdgeTX que acabas de descargar.
        8. Sigue las indicaciones de la pantalla.
        9. Una vez terminado el grabado, reinicia la radio.
        10. Comprueba la página Version de la radio para verificar que tienes la versión que necesitas.

    Además, asegúrate de tener un módulo ELRS interno en tu radio. Los pasos siguientes solo se aplican a radios con módulos internos específicos de ExpressLRS. Hay pegatinas marcadas con "ELRS" en el embalaje o cajas de tu radio, así como en los bahías de módulos JR, que indican el tipo de módulo RF interno que tiene la radio.

    El modelo actual de la radio debería estar usando el [módulo ExpressLRS interno](../transmitters/tx-prep.md#rf-protocol). Compruébalo cargando el script Lua de ExpressLRS desde el menú Tools.

    <figure markdown>
    ![Lua Running]
    </figure>

    Hay un ajuste más del que quieres asegurarte de que esté bien configurado antes de continuar.

    1. Pulsa la tecla ++"SYS"++ de la radio.
        - Las radios sin una tecla ++"SYS"++ dedicada deben mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
        - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de sistema.
    2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Hardware.
    3. Desplázate hacia abajo hasta que veas los ajustes de Serial Ports.
    4. Selecciona o resalta USB-VCP. Pulsa ++enter++ y usa la rueda de desplazamiento para ponerlo en modo `CLI` si está en un ajuste diferente. Pulsa ++enter++ una vez más para confirmar los cambios.
    5. Sal del menú Hardware manteniendo pulsada la tecla ++"RTN"++.

    Ahora sigue los pasos siguientes para actualizar tu módulo ExpressLRS interno:

    1. Conecta tu radio encendida a tu ordenador mediante un cable de datos USB.

        <figure markdown>
        ![foto USB](../../assets/images/tx-internalUSBPlugged.jpg)
        </figure>

    2. En tu radio, desplázate hacia abajo y selecciona `USB Serial(VCP)` y luego pulsa la tecla ++enter++. Deja tu radio a un lado mientras tanto.

        <figure markdown>
        ![Opción de depuración](../../assets/images/tx-internalSerialDebug.jpg)
        </figure>

    3. En tu ordenador, comprueba si tu radio está siendo reconocida correctamente como un dispositivo {==STMicroelectronics Virtual COM Port==}.

        !!! tip "Importante"
            Este paso es vital y un punto de fallo común. Presta atención.

        Los usuarios de Windows pueden usar el Device Manager para comprobar si la radio está siendo reconocida correctamente.

        <figure markdown>
        ![Captura del Device Manager](../../assets/images/DeviceMngr.png)
        </figure>

        :material-alert-outline: Triángulos amarillos de precaución en el Device Manager, o cualquier mención de `<Radio Name> Serial Port`, significa que los controladores no están instalados.

        [Descarga](https://www.st.com/en/development-tools/stsw-stm32102.html) el paquete de controladores primero. Descomprime o extrae el contenido del paquete y ejecuta (haz doble clic) el archivo de instalación (`VCP_V1.5.0_Setup_W7_x64_64bits.exe` para usuarios de Windows 10/11).
        
        Una vez instalados los controladores, comprueba de nuevo si la radio está siendo reconocida correctamente. Puede que tengas que desenchufar y volver a enchufar el cable USB o incluso reiniciar el ordenador.

        Normalmente solo tienes que hacer esto una vez.
    
    4. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
        - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

        <br clear="right" />
    5. Selecciona la Device Category y el Device target que correspondan a tu hardware.

    6. Establece el Flashing Method en `EdgeTXPassthrough`

        <figure markdown>
        ![mediante EdgeTX Passthrough](../../assets/images/Method_intTX_EdgeTXPassthrough.png)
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
    10. Desenchufa tu radio del USB.
    11. Usa el [ExpressLRS Lua Script] desde el menú Tools para comprobar si la versión de firmware se actualizó.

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
