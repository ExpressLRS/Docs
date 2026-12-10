---
template: main.html
description: Guía de flasheo de los módulos TX de 900MHz FrSky R9M y R9M Lite Pro basados en STM32.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atención"
    ExpressLRS 4.x ya no es compatible con el hardware basado en STM32. Esto incluye el Happymodel PP, el ES915 Tx y Rx, los primeros NamimnoRC Flash y Voyager, y el hardware FrSky R9, SIYI e ImmersionRC.

    Los recursos de cálculo limitados de la plataforma STM32 y sus carencias de funciones (WiFi, Bluetooth, Backpacks) dieron lugar a una versión inferior de ExpressLRS que supuso una carga de mantenimiento desproporcionada para el equipo de desarrollo.

!!! warning
    El R9M Lite Pro **no puede** flasheararse mediante OpenTX o EdgeTX (método Stock_BL), y por tanto requiere un STLink v2 para flashearlo. Consulta la guía [abajo](#via-stlink)

## Flashear/actualizar el firmware del módulo TX {#flashingupdating-tx-module-firmware}

=== "via Stock_BL"

    <figure markdown>
    ![mediante BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    !!! info
        Este método requiere OpenTX 2.3.12 o posterior; o EdgeTX 2.4.0 o posterior.

    1. Descarga y guarda [`r9m_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9m_elrs_bl.frk?raw=true)(14kb) en la tarjeta SD de tu radio, en la carpeta `/FIRMWARE`.

    2. Flashea `r9m_elrs_bl.frk` en tu módulo TX:

        - Accede al menú de sistema de tu radio.
            - En radios más recientes, puedes pulsar la tecla ++"SYS"++ para abrir el menú de sistema
            - En radios antiguas, o radios que solo tienen una tecla de menú, mantén pulsada la tecla ++context-menu++ para abrir el menú de sistema
        - Usa la(s) tecla(s) ++"Page"++ para navegar a la página SD-HC Card.
        - Desplázate hacia abajo y abre la carpeta `FIRMWARE` donde encontrarás el archivo **r9m_elrs_bl.frk**.
        - Flashea el archivo frk manteniendo pulsada la tecla ++"Enter"++ y seleccionando "Flash external module"

        !!! info Información
            Solo necesitas flashear el Bootloader UNA VEZ. Después de flashearlo en el módulo, **no** tienes que volver a flashearlo en cada actualización.

        Guía en vídeo:
        <figure markdown>
        <iframe width="560" height="315" src="https://www.youtube.com/embed/DG3f-lnNlms" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
        </figure>

    3. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu módulo TX.

        <br clear="right" />
    4. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `FrSky 900 MHz`

        - Device:
            - `FrSky R9M 900MHz TX`
            - `FrSky R9M Lite 900MHz TX`

    5. Establece el Flashing Method en `Stock_BL`

        <figure markdown>
        ![mediante BL](../../assets/images/Method_TX_StockBL.png)
        </figure>

    6. Establece las [opciones de firmware](../firmware-options.md) para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).

    7. Haz clic en el botón ++"Build"++.

        <figure markdown>
        ![Build]
        </figure>
        
    8. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    9. Se abrirá una carpeta Temp con el archivo **firmware.elrs**. Copia y pega el archivo firmware.elrs en la tarjeta SD de tu radio (preferiblemente en la carpeta `/FIRMWARE` para tenerlo a mano).

    10. En tu radio, abre el menú de sistema.

        - En radios más recientes, puedes pulsar la tecla ++"SYS"++ para abrir el menú de sistema
        - En radios antiguas, o radios que solo tienen una tecla de menú, mantén pulsada la tecla ++context-menu++ para abrir el menú de sistema

    11. Usa la(s) tecla(s) ++"Page"++ para navegar a la página SD-HC Card, desplázate hacia abajo y abre la carpeta `FIRMWARE` donde encontrarás el archivo **firmware.elrs**.

    12. Resalta el archivo, mantén pulsado el botón ++"Enter"++ y selecciona "Flash External ELRS". Espera a que se escriba el firmware.

        ??? tip "Sin sincronización (haz clic/toca para expandir)"
            - Asegúrate de haber actualizado el firmware de OpenTX/EdgeTX de tu radio a una versión más reciente
            - Asegúrate de que el modelo actual seleccionado en la radio está configurado para usar ExpressLRS. Consulta la guía [Preparación de la radio][Radio Preparation].

    13. Con el [ExpressLRS Lua Script] en la página Tools del menú de sistema, verifica si la versión de firmware se ha actualizado.

=== "via STLink"

    <figure markdown>
    ![mediante STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    !!! warning ADVERTENCIA
        Este método es **irreversible**. No podrás volver al firmware FrSky con este método. ¡Quedado avisado!

    1. Desmonta con cuidado tu módulo TX para acceder a la placa principal.

    2. Conecta tu dongle STLink V2 a los pads que se muestran en las imágenes siguientes:

        <figure markdown>
        ![Conexión STLink del R9M](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/FrSky%20R9M%20(2018%20model)%20st%20link%20connection.png)
        <figcaption>Conexión STLink del R9M</figcaption>
        </figure>

        <figure markdown>
        ![Conexión STLink del R9M Lite](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS/de61d9f59d5b606ccd5b92ceb5f666d33646c938/img/stlink_connection_r9m_lite.JPG)
        <figcaption>Conexión STLink del R9M Lite</figcaption>
        </figure>

        <figure markdown>
        ![Conexión STLink del R9M Lite Pro](../../assets/images/R9LitePro-STLINK.jpg)
        <figcaption>Conexión STLink del R9M Lite Pro</figcaption>
        </figure>

    3. Conecta tu dongle STLink V2 al puerto USB de tu ordenador. Asegúrate de que está siendo detectado correctamente.

    4. Antes de flashear, desactiva `'Readout Protection'`. Para ello, descarga la [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) y sigue este rápido [vídeo](https://youtu.be/SEYQ1HpRmk0) sobre cómo hacerlo. Después, ya puedes desconectar (Target -> Disconnect) y cerrar la ST-Link Utility.

    5. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu módulo TX.

        <br clear="right" />
    6. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `FrSky 900 MHz`

        - Device:
            - `FrSky R9M 900MHz TX`
            - `FrSky R9M Lite 900MHz TX`
            - `FrSky R9M Lite Pro 900MHz TX`

    7. Establece el Flashing Method en `STLink`

        <figure markdown>
        ![mediante STLink](../../assets/images/Method_TX_STLink.png)
        </figure>

    8. Establece las [opciones de firmware](../firmware-options.md) para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).

    9. Haz clic en el botón ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    11. Desconecta el dongle STLink V2 de la placa del módulo TX y vuelve a montar el módulo.
    12. Vuelve a colocar tu módulo TX en tu radio y, usando el [ExpressLRS Lua Script], verifica si la versión de firmware se ha actualizado.

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Radio Preparation]: tx-prep.md
[ExpressLRS Lua Script]: firmware-version.md#via-lua-script
