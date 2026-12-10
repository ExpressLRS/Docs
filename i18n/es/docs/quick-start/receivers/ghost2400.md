---
template: main.html
description: Guía de flasheo de los receptores 2.4GHz ImmersionRC Ghost Atto y Zepto basados en STM32 mediante STLink.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning Atención
    ExpressLRS 4.x ya no es compatible con el hardware basado en STM32. Esto incluye el Happymodel PP, el ES915 Tx y Rx, los primeros NamimnoRC Flash y Voyager, y el hardware FrSky R9, SIYI e ImmersionRC.

    Los recursos de cálculo limitados de la plataforma STM32 y sus carencias de funciones (WiFi, Bluetooth, Backpacks) dieron lugar a una versión inferior de ExpressLRS que supuso una carga de mantenimiento desproporcionada para el equipo de desarrollo.

## Flasheo/Actualización del firmware de tu receptor {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note Nota
        La única manera de flashear el Ghost Atto/Zepto a ExpressLRS por primera vez es usando STLink. Este es un proceso sin vuelta atrás. No se puede volver al firmware de fábrica después de flashear.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Desconecta el receptor de tu controlador de vuelo.

    2. Cablea el receptor a un dongle STLink V2. Localiza los pads CLK, DIO, 3v3 y Gnd y cablealos a los pines correspondientes del dongle.

        <figure markdown>
        ![ghost atto](../../assets/images/GHST_ATTO_V1.1_PINOUT.png)
        <figcaption>IMRC Ghost</figcaption>
        </figure>

    3. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

        <br clear="right" />
    4. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `ImmersionRC 2.4 GHz`

        - Device: 
            - `Ghost Atto 2.4GHz RX`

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

=== "via Passthrough"

    !!! note Nota
        Este método solo se puede usar para ACTUALIZAR el firmware de ExpressLRS en un Ghost Atto/Zepto.

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Asegúrate de haber hecho correctamente tu [Receiver Wiring] y de que tu controlador de vuelo está [Configured]. Asegúrate también de que los [bootloaders] ya están flasheados en tu receptor cuando aplique.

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
            - `ImmersionRC 2.4 GHz`

        - Device: 
            - `Ghost Atto 2.4GHz RX`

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

[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[Receiver Wiring]: ../receivers/wiring-up.md
[Configured]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
