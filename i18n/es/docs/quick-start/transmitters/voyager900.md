---
template: main.html
description: Guía de flasheo del módulo TX NamimnoRC Voyager 900MHz basado en STM32.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atención"
    ExpressLRS 4.x ya no es compatible con el hardware basado en STM32. Esto incluye el Happymodel PP, el ES915 Tx y Rx, los primeros NamimnoRC Flash y Voyager, y el hardware FrSky R9, SIYI e ImmersionRC.

    Los recursos de cálculo limitados de la plataforma STM32 y sus carencias de funciones (WiFi, Bluetooth, Backpacks) dieron lugar a una versión inferior de ExpressLRS que supuso una carga de mantenimiento desproporcionada para el equipo de desarrollo.

## Flashear/actualizar el firmware del módulo TX {#flashingupdating-the-tx-module-firmware}

=== "via Stock_BL"

    <figure markdown>
    ![mediante BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    1. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu módulo TX.

        <br clear="right" />
    2. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 900 MHz`

        - Device: 
            - `NamimnoRC Voyager 900MHz TX`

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

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu módulo TX.

        <br clear="right" />
    5. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `NamimnoRC 900 MHz`

        - Device: 
            - `NamimnoRC Voyager 900MHz TX`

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
