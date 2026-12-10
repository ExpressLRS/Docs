---
template: main.html
description: Guía de flasheo de las variantes del receptor NamimnoRC Flash 2.4GHz (ESP y STM32).
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! danger Aviso importante
    Si esta es la primera vez que flasheas/actualizas tu receptor, o lo estás actualizando desde un firmware 2.x anterior mediante WiFi, asegúrate primero de que tiene la versión 2.5.2. Una vez tenga flasheada la 2.5.2, entonces podrás actualizarlo a 3.x mediante WiFi.

    Si loflasheas directamente a 3.x y recibes el mensaje emergente "Not Enough Space" durante el flasheo por WiFi, flashea primero el receptor a 2.5.2, y luego flashealo a 3.x.

    Si el firmware del receptor ya es 3.x, y todavía recibes el error "Not Enough Space" al flashear mediante WiFi, asegúrate de estar seleccionando el método correcto en el Configurator (mediante WiFi, en este caso). Consulta los pasos detallados abajo.

    Puedes actualizar directamente a 3.x mediante Passthrough o mediante UART.

    El Repartitioner es solo para **TX**.

## Comprueba tu target {#check-your-target}

Hay más receptores basados en `ESP8285` en el mercado debido a la escasez masiva de chips `STM32`. Estos admiten actualización vía WiFi, y se pueden distinguir fácilmente con unos trucos. La manera más sencilla de saberlo es si en la parte trasera del RX (el lado sin la antena U.fl/SMD) hay un componente blanco grande con la etiqueta **RainSun** (en la imagen siguiente). Si no está, tienes un target basado en STM32; si está, tienes un target `_ESP_`, ¡y puedes actualizar usando WiFi!

<figure markdown>
![RainSun Antenna](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/antenna.jpg){ width=30% }
<figcaption>RainSun Antenna</figcaption>
</figure>

!!! Note
    Las nuevas versiones del receptor también tienen la antena WiFi de PCB, y no tienen la antena SMD RainSun mencionada arriba. Estas usarán el mismo target basado en ESP, no el target basado en STM.

## Cablear tu receptor {#wiring-up-your-receiver}

!!! attention Nota
    Hay controladores de vuelo que pondrán los pads RX en `LOW`, lo que meterá los receptores basados en ESP en `Bootloader Mode` involuntariamente. Una luz LED fija en estos receptores incluso con el módulo TX apagado es una señal de que están en modo Bootloader. Si este es el caso, vuelve a cablear el receptor a un UART diferente.

<figure markdown>
![NamimnoRC Flash](../../assets/images/Pinout-Flash.png){ width=80% }
<figcaption>Flash v1; ESP-based</figcaption>
![NamimnoRC Flash V2 SMD](../../assets/images/Namimno-Flash-RX-V2_S.png){ width=80% }
<figcaption>Flash V2 SMD; ESP-based</figcaption>
![NamimnoRC Flash V2 T](../../assets/images/Namimno-Flash-RX-V2_T.png){ width=80% }
<figcaption>Flash V2 T-Dipole; ESP-based</figcaption>
![NamimnoRC Flash V2 Diversity](../../assets/images/Namimno-Flash-RX-V2_D.png){ width=80% }
<figcaption>Flash V2 Diversity; ESP-based</figcaption>
</figure>

Las imágenes anteriores muestran los pinouts del receptor y sus conexiones. Como estamos lidando con una conexión UART, el RX del receptor va a un pad TX del FC, y el TX del receptor va a un pad RX sin invertir del FC.

Consulta la página [Receiver Wiring] para una guía más detallada y procedimientos de resolución de problemas. Algunos de los procedimientos de actualización siguientes no funcionarán si tu receptor no está cableado correctamente y no se comporta como debe.

## Configurar tu controlador de vuelo {#configuring-your-flight-controller}

Para configurar tu controlador de vuelo correctamente, pasa por la [página de configuración del FC](configuring-fc.md). Estos ajustes se aplican a INAV, Betaflight y otro software de controlador de vuelo.

La pestaña Ports debería configurarse de modo que Serial RX esté en el UART donde has soldado el receptor.

El protocolo del receptor es `CRSF` con `serialrx_inverted = off` y `serialrx_halfduplex = off`.

Los pasos siguientes no podrán continuar correctamente y tendrás problemas más adelante si alguno de estos está configurado de forma diferente. Una vez hayas configurado el software de tu controlador de vuelo, cierra su Configurator y desenchufa y vuelve a enchufar el cable USB del FC o de tu ordenador para refrescar la conexión y asegurarte de que el puerto no está ocupado.

Algunos de los procedimientos siguientes no se completarán, en particular el método mediante Passthrough; o tu receptor no estará totalmente funcional, si estos ajustes son incorrectos.

## Actualizar el firmware de tu receptor (basado en ESP) {#updating-your-receiver-firmware-esp-based}

=== "via Passthrough"

    <figure markdown>
    ![mediante Passthrough](../../assets/images/Method_RX_Passthrough.png)
    </figure>

    1. Asegúrate de haber hecho correctamente el [Receiver Wiring] y de que tu controlador de vuelo está [Configured].

        !!! Warning "¡Paso importante!"
            Este es un paso importante y garantiza el éxito de la actualización. Si no has hecho esto, VUELVE a esas páginas.

        - Desconecta y cierra la app de configuración de tu FC (Betaflight Configurator, INAV Configurator, etc.).
        - Reinicia el controlador de vuelo.
            - Si conectaste una LiPo, desenchúfala.
            - Desenchufa y vuelve a enchufar el cable USB de tu controlador de vuelo o ordenador.
            - Conecta una LiPo si tu receptor **no** se enciende solo con el USB conectado al controlador de vuelo. Asegúrate de tener algo de flujo de aire soplando sobre tu Video Transmitter (VTX) para mantenerlo fresco. También puedes desconectar temporalmente el VTX del controlador de vuelo.

    2. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

        <br clear="right" />
    3. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device:
            - `NamimnoRC Flash ESP 2.4GHz RX`
            - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

    4. Establece el Flashing Method en `BetaflightPassthrough`

        <figure markdown>
        ![mediante Passthrough](../../assets/images/Method_RX_Passthrough.png)
        </figure>

    5. Establece las [opciones de firmware][firmware options] para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
        - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
    6. Haz clic en el botón ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    7. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    8. El LED del receptor debería volver al patrón de parpadeo lento tras unos segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>


=== "via UART"

    <figure markdown>
    ![mediante UART](../../assets/images/Method_RX_UART.png)
    </figure>

    1. Conecta tu receptor a tu adaptador UART como se muestra en la imagen siguiente.

        <figure markdown>
        ![Cableado FTDI](../../assets/images/FTDIConn.png)
        </figure>

        - SÍ, tendrás que desconectar tu receptor de tu controlador de vuelo y conectarlo a un adaptador UART/FTDI.

    2. Si tu receptor tiene pads de Boot en lugar de un botón de Boot, suelda los pads de Boot entre sí o conéctalos a Ground. Si tu receptor tiene un botón de Boot, localízalo y pulsalo y mantenlo pulsado.

    3. Conecta tu adaptador UART a un puerto USB de tu ordenador.
        - El LED del receptor debería encenderse de forma fija. Si está parpadeando, repite el paso anterior.
        - Una vez que el LED del receptor esté encendido de forma fija, suelta/despresiona el botón del receptor si lo tiene.

        ??? Warning "El LED del receptor ya está fijo (haz clic/toca para expandir)"
            Si el LED del receptor se ha vuelto fijo por una actualización fallida, y estás flasheando de nuevo con este método, todavía necesitas hacer el paso anterior: poner manualmente el receptor en modo Bootloader. Esto asegura que el receptor está realmente en estado Bootloader en lugar de algún bucle de arranque aleatorio.
        
    4. Determina si tu adaptador UART está siendo detectado correctamente como un dispositivo USB-to-UART.

        ![CP210x]{ align=right }

        - Los usuarios de Windows pueden comprobarlo en el Device Manager, en el grupo de dispositivos Ports.
        - Se necesitarán controladores si el adaptador UART no está siendo detectado correctamente. Esto se indica con un triángulo amarillo de precaución :material-alert-outline: en el Device Manager.
        - Los chips de adaptador USB-to-UART comúnmente usados incluyen: [CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers?tab=downloads), [FTDI FT232](https://ftdichip.com/drivers/vcp-drivers/), [CH340](https://sparks.gogo.co.nz/ch340.html) y el [CH9102](https://sparks.gogo.co.nz/ch340.html) (enlaces a las páginas de descarga de controladores).

        <br clear="right" />

    5. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

        <br clear="right" />
    6. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device:
            - `NamimnoRC Flash ESP 2.4GHz RX`
            - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

    7. Establece el Flashing Method en `UART`

        <figure markdown>
        ![mediante UART](../../assets/images/Method_RX_UART.png)
        </figure>

    8. Establece las [opciones de firmware][firmware options] para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
        - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
    9. Haz clic en el botón ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    11. Si tu receptor tiene un pad de boot en lugar de un botón de boot, asegúrate de desconectarlo de ground o retirar el puente de soldadura que hiciste en el paso 2.

    12. El LED del receptor debería volver al patrón de parpadeo lento tras unos segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>

=== "via WiFi"

    <figure markdown>
    ![mediante WiFi](../../assets/images/Method_RX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "¡Atención!"
            Esta opción solo es posible si no has flasheado ni configurado previamente tu receptor con el SSID y la contraseña de tu WiFi de casa, o si no puede conectarse a dicha red WiFi porque el router está apagado o no es accesible.

        1. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
            ![Configurator Release]{ align=right }

            - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
            - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

            <br clear="right" />

        2. Selecciona la Device Category y el Device target que correspondan a tu hardware.
            
            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        3. Establece el Flashing Method en `WiFi`.

            <figure markdown>
            ![mediante WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Establece las [opciones de firmware][firmware options] para tu dispositivo.
            - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
            - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
            - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
        5. Haz clic en el botón ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Una vez que termine el proceso de Build, debería aparecer una ventana de la carpeta Temp con tus binarios de firmware.

            ![Temp RX]{ align=right }

            - No cierres esta carpeta Temp, porque es de donde tomarás tu firmware en los pasos posteriores. Si planeas usar tu teléfono o tablet para subir el archivo de firmware más adelante, copia el archivo de firmware a tu dispositivo.

            !!! tip AVISO
                Con el lanzamiento de ExpressLRS 3.3.0 y ExpressLRS Configurator 1.6.0, solo aparecerá un archivo. El archivo estará en formato gzip (`firmware.bin.gz`). Usa este archivo tal cual, sin extraerlo ni descomprimirlo.

            <br clear="right" />
            
        7. Pon tu receptor en modo WiFi.

            === "using Auto WiFi mode"

                1. Enciende tu receptor.
                            
                    - Si tienes que conectar una LiPo para encender tu receptor:

                        - asegúrate de haber comprobado ya el cableado del paso [Receiver Wiring].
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

            ??? Warning "¡Mi receptor tiene el LED fijo y no entra en modo WiFi! (haz clic/toca para expandir)"
                Vuelve al paso [Receiver Wiring].
                
                Si intentaste actualizar tu receptor previamente, existe la posibilidad de que se haya soft-brickeado. Repasa el procedimiento de [Unbricking] para recuperarlo.

        8. Con un dispositivo compatible con WiFi, como tu smartphone o portátil, busca el punto de acceso `ExpressLRS RX`. Conéctate a este punto de acceso.

            ![Punto de acceso WiFi](../../assets/images/WifiHotspot.png){ align=right }

            - Si tu receptor está flasheado o configurado con el SSID y la contraseña de tu WiFi de casa, y puede conectarse a esa red WiFi, el punto de acceso no aparecerá.
            - `expresslrs` es la contraseña de este punto de acceso.

            ??? question "¿Dónde está el punto de acceso? (haz clic/toca para expandir)"
                Si no encuentras el punto de acceso, asegúrate de que el dispositivo que uses sea capaz de conectarse a redes WiFi de 2.4GHz. Además, prueba a poner los dispositivos más cerca.

                Si todavía no encuentras el punto de acceso, lo más probable es que lo hayas configurado previamente con tu SSID y contraseña de WiFi, y se haya conectado a tu red WiFi.

            <br clear="right" />

        9. Una vez conectado al punto de acceso `ExpressLRS RX`, abre una ventana del navegador, escribe la dirección IP `10.0.0.1` en la barra de direcciones y pulsa ++enter++. Se cargará la Web UI de ExpressLRS.
        10. Activa la pestaña `Update`.

            <figure markdown>
            ![Web UI Banner]
            </figure>

            - Si tu receptor todavía tiene una versión de firmware anterior, no habrá pestaña Update y en su lugar tendrás que desplazarte hacia abajo para encontrar la sección Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        11. Arrastra y suelta el archivo de firmware desde la carpeta Temp al campo File Upload.
            - También puedes usar el botón Browse o Choose File y buscar el archivo tú mismo, especialmente si lo copiaste o moviste a otro lugar en un paso anterior.
        12. Haz clic en el botón ++"Update"++ para iniciar el procedimiento de actualización.
        13. Espera a que el archivo de firmware se suba y se flashee en tu dispositivo. Solo toma un par de minutos, y verás el mensaje emergente de éxito.

            <figure markdown>
            ![Success WiFi]
            </figure>

        14. El LED del receptor debería volver al patrón de parpadeo lento tras unos segundos.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Manual Upload via Local WiFi"

        !!! Info "¡Atención!"
            Esta opción solo es posible si has flasheado o configurado previamente tu receptor con el SSID y la contraseña de tu WiFi de casa, y el dispositivo puede conectarse a dicha red WiFi.

        1. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
            ![Configurator Release]{ align=right }

            - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
            - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

            <br clear="right" />
        2. Selecciona la Device Category y el Device target que correspondan a tu hardware.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        3. Establece el Flashing Method en `WiFi`.

            <figure markdown>
            ![mediante WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Establece las [opciones de firmware][firmware options] para tu dispositivo.
            - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
            - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
            - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
        5. Haz clic en el botón ++"Build"++.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Una vez que termine el proceso de Build, debería aparecer una ventana de la carpeta Temp con tus binarios de firmware.
            ![Temp RX]{ align=right }

            - No cierres esta carpeta Temp, porque es de donde tomarás tu firmware en los pasos posteriores. Si planeas usar tu teléfono o tablet para subir el archivo de firmware más adelante, copia el archivo de firmware a tu dispositivo.

            !!! tip AVISO
                Con el lanzamiento de ExpressLRS 3.3.0 y ExpressLRS Configurator 1.6.0, solo aparecerá un archivo. El archivo estará en formato gzip (`firmware.bin.gz`). Usa este archivo tal cual, sin extraerlo ni descomprimirlo.

            <br clear="right" />

        7. Pon tu receptor en modo WiFi.

            === "using Auto WiFi mode"

                1. Enciende tu receptor.
                            
                    - Si tienes que conectar una LiPo para encender tu receptor:

                        - asegúrate de haber comprobado ya el cableado del paso [Receiver Wiring].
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

            ??? Warning "¡Mi receptor tiene el LED fijo y no entra en modo WiFi! (haz clic/toca para expandir)"
                Vuelve al paso [Receiver Wiring].
                
                Si intentaste actualizar tu receptor previamente, existe la posibilidad de que se haya soft-brickeado. Repasa el procedimiento de [Unbricking] para recuperarlo.

        8. Con tu receptor ahora en modo WiFi y habiéndose podido conectar a tu red WiFi local, abre una ventana del navegador en cualquier dispositivo compatible con WiFi que también esté conectado a la misma red WiFi local. Escribe la dirección http://elrs_rx.local en la barra de direcciones de tu navegador. Debería cargarse la Web UI de ExpressLRS.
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

        9. Activa la pestaña `Update`.

            <figure markdown>
            ![Web UI Banner]
            </figure>

            - Si tu receptor todavía tiene una versión de firmware anterior, no habrá pestaña Update y en su lugar tendrás que desplazarte hacia abajo para encontrar la sección Firmware Update.

            <figure markdown>
            ![Old File Upload]
            </figure>

        10. Arrastra y suelta el archivo de firmware desde la carpeta Temp al campo File Upload.
            - También puedes usar el botón Browse o Choose File y buscar el archivo tú mismo, especialmente si lo copiaste o moviste a otro lugar en un paso anterior.
        11. Haz clic en el botón ++"Update"++ para iniciar el procedimiento de actualización.
        12. Espera a que el archivo de firmware se suba y se flashee en tu dispositivo. Solo toma un par de minutos, y verás el mensaje emergente de éxito.

            <figure markdown>
            ![Success WiFi]
            </figure>

        13. El LED del receptor debería volver al patrón de parpadeo lento tras unos segundos.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Auto Upload"

        !!! Info "¡Atención!"
            Esta opción solo es posible si has flasheado o configurado previamente tu receptor con el SSID y la contraseña de tu WiFi de casa, y el dispositivo puede conectarse a dicha red WiFi.
            
            MDNS también debe funcionar para que tu navegador pueda resolver la dirección http://elrs_rx.local y cargar la Web UI de ExpressLRS desde dicha dirección.

        1. Pon tu receptor en modo WiFi.

            === "using Auto WiFi mode"

                1. Enciende tu receptor.
                            
                    - Si tienes que conectar una LiPo para encender tu receptor:

                        - asegúrate de haber comprobado ya el cableado del paso [Receiver Wiring].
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

            ??? Warning "¡Mi receptor tiene el LED fijo y no entra en modo WiFi! (haz clic/toca para expandir)"
                Vuelve al paso [Receiver Wiring].
                
                Si intentaste actualizar tu receptor previamente, existe la posibilidad de que se haya soft-brickeado. Repasa el procedimiento de [Unbricking] para recuperarlo.

        2. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
            ![Configurator Release]{ align=right }

            - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
            - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

            <br clear="right" />
        3. Selecciona la Device Category y el Device target que correspondan a tu hardware.

            - Device Category: 
                - `NamimnoRC 2.4 GHz`

            - Device:
                - `NamimnoRC Flash ESP 2.4GHz RX`
                - `NamimnoRC Flash 100mW Diversity 2.4GHz RX`

        4. Establece el Flashing Method en `WiFi`.

            <figure markdown>
            ![mediante WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        5. Establece las [opciones de firmware][firmware options] para tu dispositivo.
            - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
            - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).
            - Credenciales de la red WiFi local (opcional. Se usarán la próxima vez que el dispositivo entre en modo WiFi).
        6. Haz clic en el botón ++"Flash"++.

            <figure markdown>
            ![Flash]
            </figure>
        
        7. Espera a que termine la subida. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

            <figure markdown>
            ![Registro de actualización WiFi](../../assets/images/WifiUpdateLog.png)
            </figure>

        8. El LED del receptor debería volver al patrón de parpadeo lento tras unos segundos.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

## Actualizar el firmware de tu receptor (basado en STM) {#updating-your-receiver-firmware-stm-based}

!!! warning Atención
    ExpressLRS 4.x ya no es compatible con el hardware basado en STM32. Esto incluye el Happymodel PP, el ES915 Tx y Rx, los primeros NamimnoRC Flash y Voyager, y el hardware FrSky R9, SIYI e ImmersionRC.

    Los recursos de cálculo limitados de la plataforma STM32 y sus carencias de funciones (WiFi, Bluetooth, Backpacks) dieron lugar a una versión inferior de ExpressLRS que supuso una carga de mantenimiento desproporcionada para el equipo de desarrollo.

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Asegúrate de haber hecho correctamente el [Receiver Wiring] y de que tu controlador de vuelo está [Configured].

        !!! Warning "¡Paso importante!"
            Este es un paso importante y garantiza el éxito de la actualización. Si no has hecho esto, VUELVE a esas páginas.

        - Desconecta y cierra la app de configuración de tu FC (Betaflight Configurator, INAV Configurator, etc.).
        - Si tu receptor se enciende solo con el USB conectado a tu controlador de vuelo, desenchúfalo. Pulsa y mantén pulsado el botón de boot del receptor (no el del FC) y luego enchufa el USB. Suelta el botón justo después de que el LED se encienda de forma fija.
        - Si tu receptor solo se enciende con una LiPo conectada a tu controlador de vuelo, desenchúfala. Luego desenchufa y vuelve a enchufar el cable USB de tu controlador de vuelo. No vuelvas a enchufar la LiPo todavía.

    2. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

        <br clear="right" />
    3. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash STM 2.4GHz RX`

    4. Establece el Flashing Method en `BetaflightPassthrough`

        <figure markdown>
        ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
        </figure>

    5. Establece las [opciones de firmware][firmware options] para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).

    6. Haz clic en el botón ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
    
    7. Espera a que aparezcan las líneas `Retry...` en el Build Log. Conecta la LiPo para encender el receptor si solo se enciende con una LiPo conectada.

        - Las líneas `Retry...` no aparecerán si tu receptor ya está en modo bootloader y se enciende por USB.
        
    8. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    9. El LED del receptor debería volver al patrón de parpadeo lento tras unos segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Desconecta el receptor de tu controlador de vuelo.

    2. Cablea el receptor a un dongle STLink V2. Localiza los pads CLK, DIO, 3v3 y Gnd y cablealos a los pines correspondientes del dongle.

    3. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

        <br clear="right" />
    4. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 2.4 GHz`

        - Device: 
            - `NamimnoRC Flash STM 2.4GHz RX`

    5. Establece el Flashing Method en `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
        </figure>

    6. Establece las [opciones de firmware][firmware options] para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).

    7. Haz clic en el botón ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
          
    8. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    9. El LED del receptor debería volver al patrón de parpadeo lento tras unos segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

    10. Vuelve a cablear tu receptor a tu controlador de vuelo.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp RX]: ../../assets/images/build-temp-rx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[Web UI Banner]: ../../assets/images/web-update-rx.png
[Success WiFi]: ../../assets/images/receiverWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[Receiver Wiring]: ../receivers/wiring-up.md
[Unbricking]: ../unbricking.md
[Configured]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
