---
template: main.html
description: Guía de flasheo del módulo TX NamimnoRC Flash 2.4GHz OLED.
---

<figure markdown>
![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)
</figure>

## Flashear/actualizar el firmware del Flash OLED {#flashingupdating-the-flash-oled-firmware}

!!! danger Aviso importante
    Si estás flasheando/actualizando tu módulo TX mediante WiFi por primera vez desde el firmware de fábrica, o desde un firmware anterior, a firmware ExpressLRS 3.x, primero necesitarás flashearlo a la versión 2.5.2 y luego flashearlo con el binario [Repartitioner](https://github.com/ExpressLRS/repartitioner) (archivo [file](https://github.com/ExpressLRS/repartitioner/releases/download/1.0/repartitioner.bin) (clic derecho, guardar como)). Si se queja de Target Mismatch, simplemente haz clic en `Flash Anyway`. Solo entonces podrás flashear al firmware 3.x mediante WiFi.

    Joshua Bardwell tiene un vídeo al respecto [aquí](https://www.youtube.com/watch?v=2kcRi1cHejM).

    Actualizar a 3.x mediante UART o ETX Passthrough no requiere el firmware 2.5.2 ni el Repartitioner.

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
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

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
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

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
        10. Desplázate hacia abajo y selecciona `Wifi Connectivity` y pulsa ++enter++.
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
            - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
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
        4. Desplázate hacia abajo y selecciona `Wifi Connectivity` y pulsa ++enter++.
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
                - `NamimnoRC 2.4 GHz`

            - Device: 
                - `NamimnoRC Flash OLED 2.4GHz TX`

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

    2. Determina si tu módulo TX está siendo detectado correctamente como un dispositivo USB-SERIAL CH340.

        ![CP210x]{ align=right }

        - Los usuarios de Windows pueden comprobarlo en el Device Manager, en el grupo de dispositivos Ports.
        - Se necesitarán controladores si el módulo TX no está siendo detectado correctamente. Esto se indica con un triángulo amarillo de precaución :material-alert-outline: en el Device Manager.
        - Puedes descargar los controladores desde aquí:
            - Los usuarios de Windows necesitarán tener instalados los [Controladores CH340](https://sparks.gogo.co.nz/assets/_site_/downloads/CH34x_Install_Windows_v3_4.zip) (clic derecho, guardar como) para que esto funcione correctamente (descomprime el contenido del archivo; ejecuta el instalador).
            - Para otros sistemas operativos, ve a este [sitio](http://www.wch-ic.com/downloads/CH341SER_ZIP.html) para descargar los controladores que necesites.

        <br clear="right" />
    3. Este módulo TX tiene switches para cambiar cómo interactúa el puerto USB con los distintos componentes del módulo. Asegúrate de que está configurado como se muestra. Esta es la posición predeterminada y, a menos que la hayas movido antes, no necesitas abrir el módulo.

        <figure markdown>
        ![Switch de selección UART](../../assets/images/flash_backpack.png)
        </figure>

        !!! attention
            La posición izquierda del switch es para flashear la [backpack](../../hardware/backpack/backpack-tx-setup.md). La posición derecha del switch es para flashear el TX en sí. La posición derecha es la predeterminada, así que no hay necesidad de abrir el módulo a menos que necesites resucitar tu TX backpack.

    4. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
        - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

        <br clear="right" />
    5. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash OLED 2.4GHz TX`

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
    10. Desenchufa tu módulo del USB.
    11. Vuelve a conectar tu módulo TX al bahía de módulos externa de tu radio.
    12. Usa el script Lua de ExpressLRS desde el menú Tools para comprobar si la versión de firmware se actualizó.

## Flashear/actualizar el firmware del Flash Non-OLED {#flashingupdating-the-flash-non-oled-firmware}

!!! warning "Atención"
    ExpressLRS 4.x ya no es compatible con el hardware basado en STM32. Esto incluye el Happymodel PP, el ES915 Tx y Rx, los primeros NamimnoRC Flash y Voyager, y el hardware FrSky R9, SIYI e ImmersionRC.

    Los recursos de cálculo limitados de la plataforma STM32 y sus carencias de funciones (WiFi, Bluetooth, Backpacks) dieron lugar a una versión inferior de ExpressLRS que supuso una carga de mantenimiento desproporcionada para el equipo de desarrollo.

=== "via Stock_BL"

    <figure markdown>
    ![mediante BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    1. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
        - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

        <br clear="right" />
    2. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash 2.4GHz TX`

    3. Establece el Flashing Method en `Stock_BL`

        <figure markdown>
        ![mediante BL](../../assets/images/Method_TX_StockBL.png)
        </figure>

    4. Establece las [opciones de firmware](../firmware-options.md) para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).

    5. Haz clic en el botón ++"Build"++.

        <figure markdown>
        ![Build]
        </figure>
        
    6. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    7. Se abrirá una carpeta Temp con el archivo **firmware.elrs**. Copia y pega el archivo firmware.elrs en la tarjeta SD de tu radio (preferiblemente en la carpeta `/FIRMWARE` para tenerlo a mano).

    8. En tu radio, abre el menú de sistema.

        - En radios más recientes, puedes pulsar la tecla ++"SYS"++ para abrir el menú de sistema
        - En radios antiguas, o radios que solo tienen una tecla de menú, mantén pulsada la tecla ++context-menu++ para abrir el menú de sistema

    9. Usa la(s) tecla(s) ++"Page"++ para navegar a la página SD-HC Card, desplázate hacia abajo y abre la carpeta `FIRMWARE` donde encontrarás el archivo **firmware.elrs**.

    10. Resalta el archivo, mantén pulsado el botón ++"Enter"++ y selecciona "Flash External ELRS". Espera a que se escriba el firmware.

        ??? tip "Sin sincronización (haz clic/toca para expandir)"
            - Asegúrate de haber actualizado el firmware de OpenTX/EdgeTX de tu radio a una versión más reciente
            - Asegúrate de que el modelo actual seleccionado en la radio está configurado para usar ExpressLRS. Consulta la guía [Preparación de la radio][Radio Preparation].

    11. Con el [ExpressLRS Lua Script] en la página Tools, verifica si la versión de firmware se ha actualizado.

=== "via STLink"

    <figure markdown>
    ![mediante STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! attention 
        Usa este método solo si el firmware se ha corrompido.

    1. Desmonta tu módulo TX para acceder a la placa principal.

        <figure markdown>
            ![Parte trasera del NamimnoRC Voyager](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnoback.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

        <figure markdown>
            ![Cable del NamimnoRC Voyager](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/cable.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

    2. Conecta tu dongle STLink V2 a los pads que se muestran en la imagen siguiente.

        <figure markdown>
        ![Pinout del NamimnoRC](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnopinout.png){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
        </figure>

    3. Conecta tu dongle STLink V2 al puerto USB de tu ordenador. Asegúrate de que está siendo detectado correctamente.

    4. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está seleccionado en la pestaña horizontal.
        - Asegúrate de seleccionar la versión que quieres flashear en tu módulo TX.

        <br clear="right" />
    5. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash 2.4GHz TX`

    6. Establece el Flashing Method en `STLink`

        <figure markdown>
        ![mediante STLink](../../assets/images/Method_TX_STLink.png)
        </figure>

    7. Establece las [opciones de firmware](../firmware-options.md) para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).

    8. Haz clic en el botón ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    9. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    10. Desconecta el dongle STLink V2 de la placa del módulo TX y vuelve a montar el módulo.
    11. Vuelve a colocar tu módulo TX en tu radio y, usando el [ExpressLRS Lua Script], verifica si la versión de firmware se ha actualizado.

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
