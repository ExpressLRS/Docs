---
template: main.html
description: La Web UI de ExpressLRS es una parte esencial del ecosistema ExpressLRS. Las actualizaciones por WiFi y la configuración se pueden hacer a través de ella.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Cómo acceder a la Web UI {#how-to-get-to-the-web-ui}
=== "Receivers"
   
    1. Pon tu receptor en modo WiFi.

        === "Auto WiFi On"

            1. Asegúrate de que la radio con el módulo TX esté apagada.

            2. Reinicia la alimentación del receptor (apágalo y vuelve a encenderlo). El LED del receptor debería parpadear lentamente como se muestra abajo.
        
                <figure markdown>
                ![RX esperando](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
                </figure>

                ??? warning "¡El LED del receptor no parpadea! (haz clic/toca para expandir)"
                    Si tiene el LED fijo, puede estar en modo bootloader si acabas de cablearlo. [Cablea](../quick-start/receivers/wiring-up.md) tu receptor en un UART diferente. Si ya has intentado actualizarlo antes, podría estar soft-bricked. Sigue el procedimiento de [Unbricking](../quick-start/unbricking.md) para devolverlo a su estado de funcionamiento normal.

            3. Espera unos 60 segundos o hasta que el LED del receptor parpadee rápidamente o alternate entre verde y amarillo, lo que indica que ya está en modo WiFi.

                <figure markdown>
                ![WiFi del RX](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Receptor basado en ESP8285 con LED de un solo color</figcaption>
                </figure>

                <figure markdown>
                ![LED RGB WiFi](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Receptor basado en ESP32 con LED RGB</figcaption>
                </figure>


        === "via Lua Script"
            1. Asegúrate de que el receptor y el módulo TX están sincronizados y con binding. Los indicadores de RSSI en la pantalla de inicio de tu radio deberían ser visibles y el LED del receptor debería estar fijo como se muestra.

                <figure markdown>
                ![RX con binding](../assets/images/LED_ON.gif)
                </figure>

            2. Pulsa la tecla ++"SYS"++ de tu radio.
                - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
                - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.
            3. Ahora estás en el menú Tools donde se encuentran los scripts Lua. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.

                <figure markdown>
                ![Lua Script]
                </figure>

                - Si no encuentras el script, descárgalo de [esta página](./transmitters/lua-howto.md) y guárdalo en la carpeta Scripts/Tools/ de la tarjeta SD de tu radio.
            4. Pulsa ++enter++ para cargarlo.

                <figure markdown >
                ![Lua Running]
                </figure>

                - Si el script se queda atascado en una pantalla "Loading...", vuelve a la página [Preparación de la radio](./transmitters/tx-prep.md) y asegúrate de haber configurado tu radio correctamente para usar ExpressLRS.
                - Debería aparecer una C en la esquina superior derecha del script Lua indicando que el módulo TX y el receptor están conectados.
            5. Desplázate hacia abajo y selecciona `Wifi Connectivity` y pulsa ++enter++.
            6. Selecciona `Enable RX WiFi` y pulsa ++enter++.

                <figure markdown>
                ![Lua WiFi RX]
                </figure>

            7. Aparecerá brevemente la pantalla `WiFi Running`. Tu receptor ya está en modo WiFi, como indica el LED parpadeando rápidamente.

                <figure markdown>
                ![WiFi del RX](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Receptor basado en ESP8285 con LED de un solo color</figcaption>
                </figure>

                <figure markdown>
                ![LED RGB WiFi](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Receptor basado en ESP32 con LED RGB</figcaption>
                </figure>

                !!! info "Nota"
                    Es normal que el receptor se desconecte del módulo TX al entrar en modo WiFi. Oirás a tu radio anunciar "Telemetry Lost" si tienes el pack de sonido en la tarjeta SD de tu radio.


        === "via Button"
            1. Si tu receptor tiene un botón de boot, puedes usarlo para ponerlo en modo WiFi.
                - Localiza el botón de boot en tu receptor:

            	<figure markdown>
            	![betafpv SuperD](../assets/images/BetaFPVSuperD.png)
            	<figcaption>Ejemplo de receptor con botón de boot</figcaption>
            	</figure>
			
            2. Mantén pulsado el botón de boot del receptor durante 5 segundos. El LED debería empezar a parpadear rápidamente, indicando que el receptor está en modo WiFi.

                <figure markdown>
                ![WiFi del RX](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                <figcaption>Receptor basado en ESP8285 con LED de un solo color</figcaption>
                </figure>

                <figure markdown>
                ![LED RGB WiFi](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)
                <figcaption>Receptor basado en ESP32 con LED RGB</figcaption>
                </figure>
				
    4. Busca el punto de acceso `ExpressLRS RX`.
        ![Punto de acceso WiFi](../assets/images/WifiHotspot.png){ align=right }

        - Si tu receptor se flasheó previamente con el SSID y la contraseña de tu red WiFi doméstica, y puede conectarse a esa red, el punto de acceso no aparecerá.
        - `expresslrs` es la contraseña de este punto de acceso.

        <br clear="right" />

    3. Carga la Web UI en tu navegador con estas direcciones:
        - http://10.0.0.1/ - Si te has conectado al punto de acceso `ExpressLRS RX`

            !!! Note
                Esta dirección IP también la usan a menudo algunos routers. Los ordenadores con conexión ethernet a sus routers descubrirán que esta página no carga la Web UI de ExpressLRS y en su lugar carga los paneles de configuración del router o del módem del ISP.

                Recomendamos desconectarte de la red primero o probar con otro dispositivo, p. ej. un smartphone o una tablet.

            !!! Note
                En algunos dispositivos puede aparecer un aviso de inicio de sesión de red. Al hacer clic normalmente se muestra una versión incompleta de la Web UI que no se comporta como se espera. Accede manualmente a http://10.0.0.1/ en tu navegador.

        - http://elrs_rx.local - Si estableciste previamente el SSID y la contraseña de tu red WiFi doméstica en el receptor al flashearlo.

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
    
=== "TX Modules"

    1. Pon tu módulo en modo WiFi.

        === "via ExpressLRS Lua Script" 

            1. Pulsa la tecla ++"SYS"++ de tu radio.
                - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
                - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.
            2. Ahora estás en el menú Tools donde se encuentran los scripts Lua. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.

                <figure markdown>
                ![Lua Script]
                </figure>

                - Si no encuentras el script, descárgalo de [esta página](./transmitters/lua-howto.md) y guárdalo en la carpeta Scripts/Tools/ de la tarjeta SD de tu radio.
            3. Pulsa ++enter++ para cargarlo.

                <figure markdown >
                ![Lua Running]
                </figure>

                - Si el script se queda atascado en una pantalla "Loading...", vuelve a la página [Preparación de la radio](./transmitters/tx-prep.md) y asegúrate de haber configurado tu radio correctamente para usar ExpressLRS.
            4. Desplázate hacia abajo y selecciona `Wifi Connectivity` y pulsa ++enter++.
            5. Selecciona `Enable WiFi` y pulsa ++enter++.

                <figure markdown>
                ![Lua WiFi]
                </figure>

            6. Aparecerá la pantalla `WiFi Running`. Tu módulo TX ya está en modo WiFi.
                - Si el script se detiene y muestra un Syntax Error, no te preocupes. El módulo sigue en modo WiFi. El Syntax Error puede deberse a que uses una radio antigua, un firmware EdgeTX/OpenTX antiguo o ambas cosas. También puede ser porque tu módulo TX tiene una versión de firmware anterior y estás usando un script Lua más reciente.

        === "External Module detached from Radio"

            1. Con el módulo TX desconectado de la bahía de módulos de tu radio, aliméntalo bien mediante una fuente de alimentación externa (2S) o conectando un cable USB a su puerto USB.
            2. Déjalo 60 s y el LED RGB pasará a un patrón de respiración verde, indicando que ya está en modo WiFi.
                - Los módulos TX con pantalla OLED también mostrarán un mensaje sobre el modo WiFi.

    2. Busca el punto de acceso `ExpressLRS TX`.
        ![Punto de acceso WiFi](../assets/images/WifiHotspotTX.png){ align=right }

        - Si tu módulo TX se flasheó previamente con el SSID y la contraseña de tu red WiFi doméstica, y puede conectarse a esa red, el punto de acceso no aparecerá.
        - `expresslrs` es la contraseña de este punto de acceso.

        <br clear="right" />

    3. Carga la Web UI en tu navegador con estas direcciones:
        - http://10.0.0.1/ - Si te has conectado al punto de acceso `ExpressLRS TX`

            !!! Note
                Esta dirección IP también la usan a menudo algunos routers. Los ordenadores con conexión ethernet a sus routers descubrirán que esta página no carga la Web UI de ExpressLRS y en su lugar carga los paneles de configuración del router o del módem del ISP.

                Recomendamos desconectarte de la red primero o probar con otro dispositivo, p. ej. un smartphone o una tablet.

            !!! Note
                En algunos dispositivos puede aparecer un aviso de inicio de sesión de red. Al hacer clic normalmente se muestra una versión incompleta de la Web UI que no se comporta como se espera. Accede manualmente a http://10.0.0.1/ en tu navegador.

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

## La Web UI de ExpressLRS explicada {#the-expresslrs-web-ui-explained}

La Web UI de ExpressLRS es una parte esencial del ecosistema ExpressLRS. En las primeras versiones del proyecto, su uso principal es actualizar el firmware de ExpressLRS y registrar datos o depurar (en hardware seleccionado).

ExpressLRS 3.0 amplió aún más las capacidades de la Web UI de ExpressLRS. Los usuarios pueden cambiar parámetros de firmware, incluida la Binding Phrase, el protocolo del receptor, el Regulatory Domain (en dispositivos de 900MHz) y más.

ExpressLRS 4.0 mejora esto con un nuevo diseño que permite mostrar más secciones o páginas a los usuarios, incluida la página de Hardware Layout, antes oculta.

=== "ExpressLRS 4.0+ Web UI"
    ## ExpressLRS 4.0 Web UI {#expresslrs-40-web-ui}

    ExpressLRS 4.0 trajo cambios en cómo se presenta la Web UI de ExpressLRS, junto con algunas mejoras de comodidad. El diseño ha cambiado, favoreciendo un menú de navegación vertical para mostrar mucho más, incluido el acceso a páginas y opciones antes «ocultas».

    ### Pestaña Information {#information-tab}
    Esta pestaña muestra la información básica del dispositivo, incluidos el nombre del hardware, la versión de firmware, el hash del commit de GitHub, el chip de radio, el Regulatory Domain, el Binding UID y cualquier opción que haya cambiado respecto a los valores predeterminados o a lo flashado.

    <figure markdown>
    ![Pestaña Information](../assets/images/webui/information.png)
    </figure>

    ### Pestaña Binding {#binding-tab}

    Usa esta pestaña para actualizar la Binding Phrase o el UID de tu dispositivo ExpressLRS. Los dispositivos con la misma Binding Phrase, y por consiguiente el mismo UID, quedan vinculados entre sí y deberían conectarse y sincronizarse al encenderlos.

    Los receptores con binding tradicional recibirán los cuatro últimos números del UID del TX y también aparecerán en esta pestaña.

    De forma predeterminada, se usa la MAC del hardware para determinar el UID.

    <figure markdown>
    ![Pestaña Binding del RX](../assets/images/webui/bindingRX.png)
    <figcaption>Pestaña Binding de la Web UI del receptor</figcaption>
    </figure>

    <figure markdown>
    ![Pestaña Binding del TX](../assets/images/webui/bindingTX.png)
    <figcaption>Pestaña Binding de la Web UI del módulo TX</figcaption>
    </figure>

    ### Pestaña Options {#options-tab}

    Esta pestaña aloja las Runtime Options del dispositivo. Las Runtime Options son los ajustes que estableciste durante el flasheo del firmware. Los cambios que hagas en esta pestaña serán sobrescritos por los ajustes que se flasheen en el dispositivo.

    <figure markdown>
    ![Pestaña Options del RX](../assets/images/webui/optionsRX.png)
    <figcaption>Pestaña Options de la Web UI del receptor</figcaption>
    </figure>

    <figure markdown>
    ![Pestaña Options del TX](../assets/images/webui/optionsTX.png)
    <figcaption>Pestaña Options de la Web UI del módulo TX</figcaption>
    </figure>

    ### Pestaña Connections {#connections-tab}

    Esta pestaña permite a los usuarios cambiar los parámetros de cada pin de salida PWM y/o reasignarlos a una función diferente. Consulta [Receptores PWM](../hardware/pwm-receivers.md) y [Protocolos serie](../software/serial-protocols.md) para más información. Esta pestaña solo aparece en receptores con salidas PWM disponibles.

    <figure markdown>
    ![Pestaña Connections](../assets/images/webui/connections.png)
    </figure>

    ### Pestaña Serial {#serial-tab}

    Esta pestaña permite a los usuarios cambiar el protocolo serie y la baudrate de un receptor basado en UART, o de un receptor PWM configurado con pines establecidos para salida serie. Consulta [Protocolos serie](../software/serial-protocols.md) para más información.

    <figure markdown>
    ![Pestaña Connections](../assets/images/webui/serial.png)
    </figure>

    ### Pestaña Buttons {#buttons-tab}

    Esta pestaña te permite cambiar cómo funcionan los botones Mode de algunos módulos TX externos. También puedes cambiar el color del LED de cada botón en los módulos con iluminación independiente para los botones (como la RadioMaster Bandit o la Ranger).

    <figure markdown>
    ![Pestaña Buttons](../assets/images/webui/buttons.png)
    </figure>

    Las acciones que se pueden realizar son:

    - None (el botón no hace nada; útil si el usuario solo quiere una acción en el botón)
    - Increase Power (incrementa la potencia de salida un nivel, p. ej. 25 -> 50mW, 50 -> 100mW, etc.)
    - Go to VTX Band Menu (salta directamente al menú en la pantalla TFT/OLED, si existe)
    - Go to VTX Channel Menu (salta directamente al menú en la pantalla TFT/OLED, si existe)
    - Send VTX Settings (envía los ajustes actuales de administración del VTX al FC/backpack)
    - Start WiFi (inicia inmediatamente el modo WiFi)
    - Enter Binding Mode (indica al TX que empiece a enviar mensajes de bind)

    ### Pestaña Import/Export {#importexport-tab}

    Esta pestaña te permite exportar o importar la configuración por modelo del módulo TX. Consulta [Model Config Matching](../software/model-config-match.md).

    <figure markdown>
    ![Pestaña Import/Export](../assets/images/webui/import-export.png)
    </figure>

    ### Pestaña WiFi {#wifi-tab}

    Esta pestaña te permite cambiar la conectividad de red WiFi del dispositivo y cómo se comporta cuando está en modo WiFi.

    <figure markdown>
    ![Pestaña WiFi](../assets/images/webui/wifi.png)
    </figure>

    ### Pestaña Update {#update-tab}

    La pestaña Update es donde puedes subir el archivo de firmware que el ExpressLRS Configurator o el ExpressLRS Web Flasher han preparado para ti.

    <figure markdown>
    ![Pestaña Update](../assets/images/webui/update.png)
    </figure>

    ### Hardware Layout {#hardware-layout}

    Esta pestaña es solo para usuarios avanzados. Contiene las asignaciones de pines del hardware, las instrucciones de gestión de alimentación y las definiciones de capacidades del hardware. No edites ninguno de los ajustes aquí a menos que sepas lo que haces o se te haya indicado.

    !!! warning ADVERTENCIA
        NO edites los ajustes aquí si no sabes para qué son o qué implicaciones tienen para tu hardware. Ajustar el nivel de Max Power a 2W no hará que tu receptor sin PA funcione a 2W. Puede que parezca que está a 2W, pero no funcionará a 2W.

    <figure markdown>
    ![Pestaña Hardware Layout](../assets/images/webui/hardware.png)
    </figure>

    ### Continuous Wave {#continuous-wave}

    Esta pestaña es solo para usuarios avanzados. Permite poner el chip de RF en un modo en el que transmite una onda continua en la frecuencia central para la que está hecho el módulo. Puede ayudar a determinar si hay un desplazamiento de frecuencia o una desviación respecto a la frecuencia ideal. Consulta [Error de frecuencia del cristal](../hardware/crystal-frequency-error.md).

    <figure markdown>
    ![Onda continua](../assets/images/webui/continuouswave.png)
    </figure>

    ### LR1121 Firmware {#lr1121-firmware}

    Esta pestaña es solo para usuarios avanzados. Permite flashear manualmente el chip de RF Semtech LR1121 usado en el hardware de doble banda. ExpressLRS también puede hacerlo automáticamente cuando sea necesario.

    !!! warning ADVERTENCIA
        NO flashees el chipset de RF LR1121 sin investigación o conocimiento previo. Flashear el firmware incorrecto o incompatible dejará tu dispositivo inservible y puede requerir un reflasheo mediante una conexión serie o volver a subir el firmware correcto del chipset de RF.

    <figure markdown>
    ![Fw LR1121](../assets/images/webui/lr1121fw.png)
    </figure>

=== "ExpressLRS 3.0+ Web UI"
    ## ExpressLRS 3.0 Web UI {#expresslrs-30-web-ui}

    ### El banner {#the-banner}

    <figure markdown>
        ![Banner de la Web UI](../assets/images/web-banner.png)
        <figcaption>El banner de la Web UI de ExpressLRS</figcaption>
    </figure>

    ### La pestaña Options {#the-options-tab}

    Esta pestaña permite a los usuarios cambiar opciones de firmware sin reflashear sus dispositivos. También permite importar y exportar la configuración de un dispositivo a otro, útil para configurar equipos de repuesto.

    Opciones comunes tanto a receptores como a módulos TX:

    - Binding Phrase: escribe aquí tu Binding Phrase si quieres actualizarla desde el ajuste de fábrica o desde un ajuste flashado anterior.

        !!! abstract "¡Está en blanco!"
            Este campo no almacena la Binding Phrase en texto sin formato. Si la ves en blanco como se muestra, no te preocupes. El siguiente campo, UID, tiene la información.

    - UID: A medida que escribes tu Binding Phrase en el campo anterior, este campo de solo lectura se actualizará con la traducción al UID. Esto es lo que realmente se guarda en tu dispositivo.

    - Regulatory Domain: esto solo se aplica al sistema de 900MHz. Este campo permite a los usuarios cambiar el Regulatory Domain de su dispositivo.

        !!! abstract "¿Y el 2.4GHz?"
            El ajuste del Regulatory Domain EU_CE es una opción de tiempo de compilación y el código LBT debe integrarse para que funcione correctamente.
    
    - WiFi "Auto On" Interval (en segundos): este campo te permite cambiar lo pronto que WiFi se activa automáticamente cuando el dispositivo se enciende y no está recibiendo una señal CRSF válida (para módulos TX) o sync packets (para receptores).

    === "Receiver Options"

        <figure markdown>
            ![Banner de la Web UI](../assets/images/web-options-rx.png)
            <figcaption>Pestaña Options del receptor ExpressLRS</figcaption>
        </figure>

        - UART Baud: la baudrate a la que el receptor enviará y recibirá señales de o hacia un controlador de vuelo u otro dispositivo conectado en serie. En circunstancias normales, este ajuste debería dejarse en los 420000 baud por defecto.
        - Excepción: si usas el firmware KISS/Kiss Ultra, establece la baudrate UART del receptor a 400000, ya que KISS usa esta baudrate para CRSF.

        - Invert TX Pin: este ajuste también debería dejarse desactivado o sin marcar en circunstancias normales. Invierte la señal CRSF que sale del pin TX del receptor.
        - Los receptores que se conecten a un pad SBUS en controladores de vuelo sin pads RX no inversores adicionales deberían activar este ajuste. Además, hará falta el comando `set serialrx_inverted = on` en la configuración del controlador de vuelo.

        - Lock on First Connection: este ajuste acelera la reconexión de un receptor y un módulo TX si nunca cambias tu RF Mode/Packet Rate.

    === "TX Module Options"

        <figure markdown>
            ![Banner de la Web UI](../assets/images/web-options-tx.png)
            <figcaption>Pestaña Options del módulo TX ExpressLRS</figcaption>
        </figure>

        - TLM Report Interval: este ajuste controla cada cuánto se envían paquetes de telemetría de vuelta a la radio. 240LU es el ajuste predeterminado y ya es rápido para EdgeTX u OpenTX.

        - UART Inverted: mantén esto activado o marcado si usas tu módulo TX en una radio OpenTX o EdgeTX. Los pines S.Port en los bahías de módulos externas son pines bidireccionales invertidos.

        - Fan Runtime (en segundos): este ajuste controla cuánto tiempo seguirá girando el ventilador del módulo TX incluso después de que la Transmit Power actual del módulo ya sea Inferior al ajuste Fan Threshold del script Lua.

    ### La pestaña WiFi {#the-wifi-tab}

    <figure markdown>
    ![Banner de la Web UI](../assets/images/web-homenetwork.png)
    <figcaption>Pestaña WiFi de la Web UI de ExpressLRS</figcaption>
    </figure>

    ### La pestaña Model {#the-model-tab}

    <figure markdown>
    ![Banner de la Web UI](../assets/images/web-rxmodel.png)
    <figcaption>Pestaña Model de la Web UI del receptor ExpressLRS</figcaption>
    </figure>

    <figure markdown>
    ![Banner de la Web UI](../assets/images/web-pwmoutput.png)
    <figcaption>Ajustes de salida de la Web UI del receptor PWM ExpressLRS</figcaption>
    </figure>

    ### La pestaña Buttons {#the-buttons-tab}

    Esta sección está disponible para módulos TX externos con dos botones Mode:

    - la RadioMaster Ranger
    - la RadioMaster Bandit
    - la RadioMaster Nomad
    - la BetaFPV Super G

    <figure markdown>
    ![Banner de la Web UI](../assets/images/web-buttonsTX.png)
    <figcaption>Pestaña Buttons del módulo TX ExpressLRS</figcaption>
    </figure>

    Las acciones que se pueden realizar son:

    - None (el botón no hace nada; útil si el usuario solo quiere una acción en el botón)
    - Increase Power (incrementa la potencia de salida un nivel, p. ej. 25 -> 50mW, 50 -> 100mW, etc.)
    - Go to VTX Band Menu (salta directamente al menú en la pantalla TFT/OLED, si existe)
    - Go to VTX Channel Menu (salta directamente al menú en la pantalla TFT/OLED, si existe)
    - Send VTX Settings (envía los ajustes actuales de administración del VTX al FC/backpack)
    - Start WiFi (inicia inmediatamente el modo WiFi)
    - Enter Binding Mode (indica al TX que empiece a enviar mensajes de bind)

    ### La pestaña Update {#the-update-tab}

    === "Receiver Update Tab"
        <figure markdown>
        ![Banner de la Web UI](../assets/images/web-update-rx.png)
        <figcaption>Pestaña Update del receptor ExpressLRS</figcaption>
        </figure>

    === "TX Module Update Tab"
        <figure markdown>
        ![Banner de la Web UI](../assets/images/web-update-tx.png)
        <figcaption>Pestaña Update del módulo TX ExpressLRS</figcaption>
        </figure>

[Lua Script]: ../assets/images/lua1.jpg
[Lua Running]: ../assets/images/lua/config-bw.png
[Lua WiFi]: ../assets/images/lua/wifi-bw.png
[Lua WiFi RX]: ../assets/images/lua/wifi-bw-rx.png
