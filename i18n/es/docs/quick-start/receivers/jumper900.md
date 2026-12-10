---
template: main.html
description: Guía de flasheo del receptor 900MHz Jumper R9 Mini basado en STM32 mediante STLink.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning Atención
    ExpressLRS 4.x ya no es compatible con el hardware basado en STM32. Esto incluye el Happymodel PP, el ES915 Tx y Rx, los primeros NamimnoRC Flash y Voyager, y el hardware FrSky R9, SIYI e ImmersionRC.

    Los recursos de cálculo limitados de la plataforma STM32 y sus carencias de funciones (WiFi, Bluetooth, Backpacks) dieron lugar a una versión inferior de ExpressLRS que supuso una carga de mantenimiento desproporcionada para el equipo de desarrollo.

## Flasheo/Actualización del firmware de tu receptor {#flashingupdating-your-receiver-firmware}

=== "via STLink"

    !!! note Nota
        La única manera de flashear el Jumper R9 Mini a ExpressLRS por primera vez es usando STLink. Este es un proceso sin vuelta atrás. No se puede volver al firmware de fábrica después de flashear.

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Desconecta el receptor de tu controlador de vuelo.

    2. Cablea el receptor a un dongle STLink V2. Conecta `+ a 3v3`, `- a GND`, `C a CLK` y `D a DIO`.

        <figure markdown>
        ![Jumper R9 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/r900mini-rx/r900mini-side2-closeup.jpg){ style="display: block; margin-left: auto; margin-right: auto; width:70%;" }
        <figcaption>Jumper R9 Mini</figcaption>
        </figure>

        Como esos pines son tan pequeños, una opción es soldar cables solo en CLK y DIO y luego alimentar el receptor con el pin 5v desde una fuente de alimentación externa. Conecta - (Gnd) tanto a la fuente de alimentación como al dongle STLink.

    3. Desactiva 'Readout Protection'. Para ello descarga la [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) y sigue este rápido [video de cómo se hace](https://youtu.be/SEYQ1HpRmk0). O alternativamente, en linux puedes usar [OpenOCD](../../software/open-ocd.md).

        Video de cómo se hace:

        <figure markdown>
        <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/SEYQ1HpRmk0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
        </figure>

    4. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

        <br clear="right" />
    5. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `Jumper 900 MHz`

        - Device: 
            - `Jumper 900 Mini RX`

    6. Establece el Flashing Method en `STLink`

        <figure markdown>
        ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
        </figure>

    7. Establece las [opciones de firmware][firmware options] para tu dispositivo.
        - Regulatory Domain (obligatorio. Elige el dominio adecuado para la ubicación o el país donde vas a volar).
        - Binding Phrase (opcional, pero muy recomendable. Toma nota de esta frase, ya que debe ser la misma en tus otros dispositivos, o no harán binding ni se sincronizarán).

    8. Haz clic en el botón ++"Flash"++.

        <figure markdown>
        ![Flash]
        </figure>
          
    9. Espera a que termine el proceso. Aparecerá una barra verde de éxito en el ExpressLRS Configurator.

    10. El LED del receptor debería volver al patrón de parpadeo lento tras unos segundos.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

    11. Vuelve a cablear tu receptor a tu controlador de vuelo. Conecta RX2 y TX2 (necesitarás soldar en los pines del STM32; mira el paso 2 arriba) a un controlador de vuelo. Configura tu controlador de vuelo según la [Guía de configuración del FC][FC Configuration Guide].

=== "via Passthrough"

    !!! note Nota
        Este método solo se puede usar para ACTUALIZAR el firmware de ExpressLRS en un Jumper R9 mini.

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Asegúrate de haber hecho correctamente tu [Receiver Wiring] y de que tu controlador de vuelo está [Configured]. Asegúrate también de que los [bootloaders] ya están flasheados en tu receptor cuando aplique.

        !!! Warning "¡Paso importante!"
            Este es un paso importante y garantiza el éxito de la actualización. Si no has hecho esto, VUELVE a esas páginas.

        - Desconecta y cierra la app de configuración de tu FC (Betaflight Configurator, INAV Configurator, etc.).
        - Reinicia el controlador de vuelo.
            - Si conectaste una LiPo, desenchúfala.
            - Desenchufa y vuelve a enchufar el cable USB de tu controlador de vuelo o ordenador.
            - Si tienes que conectar una LiPo para encender tu receptor, asegúrate de tener algo de flujo de aire soplando sobre tu Video Transmitter (VTX). También puedes desconectarlo temporalmente del controlador de vuelo.

    2. Abre el [ExpressLRS Configurator](../installing-configurator.md) en tu ordenador.
        ![Configurator Release]{ align=right }

        - Asegúrate de que `Official Releases` está activo en la pestaña horizontal.
        - Asegúrate de seleccionar la versión publicada que quieres flashear en tu receptor.

        <br clear="right" />
    3. Selecciona la Device Category y el Device target que correspondan a tu hardware.

        - Device Category: 
            - `Jumper 900 MHz`

        - Device: 
            - `Jumper 900 Mini RX`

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
[FC Configuration Guide]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
