---
template: main.html
description: Prepara tu radio para ExpressLRS con esta guía de configuración.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Módulos ExpressLRS externos {#external-expresslrs-modules}

Inserta o conecta tu módulo transmisor ExpressLRS externo en el compartimento de módulos de tu radio, asegurándote de que no haya pines doblados o faltantes. Los módulos ExpressLRS externos necesitan tres (3) pines para funcionar: VCC/VBAT, GND y S.Port/Data/Signal.

<figure markdown>
![Pinout del módulo externo Micro](../../assets/images/pinout-extmicro.jpg)
<figcaption>Pinout del compartimento externo Micro</figcaption>
</figure>

<figure markdown>
![Pinout del módulo externo Nano](../../assets/images/pinout-extnano.jpg)
<figcaption>Pinout del compartimento externo Nano</figcaption>
</figure>

## Módulos ExpressLRS internos {#internal-expresslrs-modules}

Asegúrate de tener un módulo ExpressLRS interno en tu flamante radio nueva. Las siguientes radios vienen en variantes ELRS (ExpressLRS) o 4-en-1; algunas con una tercera (CC2500). Solo la variante ELRS funciona con ExpressLRS. Las demás no funcionarán, ya que tienen un hardware diferente incompatible con ExpressLRS.

- RadioMaster TX16S Mark II (ELRS, 4-in-1 CC2500) - la variante ExpressLRS lleva una pegatina ELRS en la caja.
- RadioMaster TX12 Mark II (ELRS, 4-in-1, CC2500) - la variante ExpressLRS lleva una pegatina ELRS en la caja y una pegatina ELRS azul en el compartimento de módulos JR.
- RadioMaster Zorro (ELRS, 4-in-1, CC2500) - la variante ExpressLRS lleva una pegatina ELRS en la caja.
- RadioMaster Boxer (ELRS, 4-in-1, CC2500) - la variante ExpressLRS lleva una pegatina ELRS en la caja y una pegatina ELRS azul dentro del compartimento de la batería.
- RadioMaster Pocket (ELRS, CC2500) - la variante ExpressLRS lleva una pegatina ELRS en la caja y una pegatina ELRS azul dentro de la radio.
- RadioMaster MT12 (ELRS, 4-in-1) - la variante ExpressLRS lleva una pegatina ELRS en la caja y una pegatina ELRS azul dentro del compartimento de la batería.
- Jumper T-Lite V2 (ELRS, 4-in-1, CC2500) 
- Jumper T-Pro V1/V2 (ELRS, 4-in-1)
- BetaFPV Lite Radio 3 Pro (ELRS, CC2500) - una pegatina con el código de barras en la parte inferior de la caja debería indicarte si es la variante ELRS o la variante CC2500.

<figure markdown>
![Marcaje ELRS interno](../../assets/images/ELRS-variant-Box.jpg)
<figcaption>Ejemplo de pegatina en radios RadioMaster</figcaption>
</figure>

FlySky también ofrece ahora radios con un módulo interno compatible con ExpressLRS, como la PA01. Los primeros lotes de esta radio vienen con firmware AFHDS3 y pueden convertirse a ExpressLRS mediante la [herramienta en línea](https://firmwareswitcher.flyskytech.com/en) de FlySky, en la pestaña RF Firmware, o simplemente flasheando con el ExpressLRS Configurator o el Web Flasher.

## Sistema operativo de la radio {#radio-operating-system}

ExpressLRS **requiere** CRSFShot o Mixer Sync para garantizar el soporte completo de packet rates altos. Deberías tener [OpenTX 2.3.12](https://www.open-tx.org/2021/06/14/opentx-2.3.12) o posterior, o [EdgeTX 2.4.0](https://github.com/EdgeTX/edgetx/releases/tag/v2.4.0) o posterior; estas versiones tienen soporte completo de CRSFShot/Mixer Sync.

!!! note "Actualización de EdgeTX 3.0"
    EdgeTX 3.0 traerá cambios en cómo se navega por las radios con pantalla a color. Consulta el manual de usuario de EdgeTX para estos cambios.

Para averiguar la versión de tu sistema operativo de radio, abre la página Version desde el menú de sistema de tu radio:

1. Pulsa la tecla ++"SYS"++.
    - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
    - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.
2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Version.

<figure markdown>
![Tecla System](../../assets/images/SystemKey.jpg)
<figcaption>Tecla System; pulsa brevemente para acceder al menú de sistema</figcaption>
</figure>

<figure markdown>
![Tecla Menu](../../assets/images/MenuKey.jpg)
<figcaption>Tecla Menu; mantén pulsada para acceder al menú de sistema</figcaption>
</figure>

Si tienes una versión anterior, actualiza primero el sistema operativo de tu radio al menos a las versiones mencionadas. Consulta el procedimiento de actualización del sistema operativo de tu radio si no sabes cómo hacerlo.

ExpressLRS recomienda encarecidamente [EdgeTX](https://github.com/EdgeTX/edgetx/releases) para la mejor experiencia y compatibilidad. EdgeTX ha introducido opciones de las que se beneficiarán radios antiguas y nuevas, como el One Bit Sample Mode (principalmente para radios FrSky antiguas como la X9D y la QX7) y los Mega Bauds (baud rates superiores a 400K).

??? Tip "Procedimiento de actualización de EdgeTX más simple (haz clic/toca para expandir)"
    1. Visita http://buddy.edgetx.org/.
    2. Selecciona la versión de EdgeTX y el modelo de radio que quieres actualizar en la columna de la izquierda.
    3. Haz clic en el botón ++"Download .bin"++ en la parte inferior de la página.
    4. Guarda el archivo de firmware en la tarjeta SD de tu radio, dentro de la carpeta `Firmware`.
    5. Reinicia la radio en modo DFU/Bootloader.
        - Empieza apagando tu radio.
        - Mantén pulsados los dos interruptores Trim horizontales y luego pulsa el botón de encendido. La pantalla debería iluminarse. Suelta los botones.
        - Algunas radios tienen un procedimiento diferente, como la BetaFPV Lite Radio 3 Pro. Consulta el manual para ver los pasos para meterla en este modo DFU/Bootloader.
    6. Selecciona `Write Firmware`.
    7. Navega hasta el archivo de firmware de EdgeTX que acabas de descargar.
    8. Sigue las indicaciones de la pantalla.
    9. Una vez terminado el grabado, reinicia la radio.
    10. Comprueba la página Version de la radio para verificar que tienes la versión que necesitas.

Consulta [esta página](https://manual.edgetx.org/installing-and-updating-edgetx) para las instrucciones de instalación de EdgeTX si vienes de OpenTX o actualizas desde una versión anterior de EdgeTX.

## Ajustes de la radio {#radio-settings}

### Baud rate serie {#serial-baud-rate}

El baud rate es la velocidad a la que (en este caso) se comunican el módulo transmisor y la radio. Se mide en bits por segundo. Los baud rates comunes incluyen 115200bps (a veces mostrado como 115K) y 400000bps (a veces mostrado como 400K).

Un baud rate más rápido o más alto significa que el módulo y la radio pueden comunicarse mucho más rápido, reduciendo aún más la latencia de extremo a extremo del sistema. Sin embargo, no todas las radios o módulos transmisores son capaces de baud rates más altos, ya que esto depende mucho del hardware.

Dependiendo del firmware que ejecuta tu radio, puedes cambiar el ajuste de baud rate para que se adapte mejor a tu configuración.

Para llegar al ajuste de baud rate en tu radio:

=== "EdgeTX, Internal Module"

    1. Pulsa la tecla ++"SYS"++.
        - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
        - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de sistema.
    2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Hardware.
    3. Desplázate hacia abajo hasta llegar al ajuste `Baudrate`.
    4. Pulsa la tecla ++enter++.
    5. Usa la rueda de desplazamiento para cambiar y seleccionar la `Baudrate` que quieres usar.
    6. Pulsa la tecla ++enter++ una vez para aplicar los cambios.
    7. Reinicia la radio (apágala y vuelve a encenderla).

    <figure markdown>
    ![Baudrate](../../assets/images/txprep-clr-hardware.jpg)
    <figcaption>Ajuste Baudrate en EdgeTX para módulos ExpressLRS internos</figcaption>
    </figure>

=== "EdgeTX, External Module"

    1. Pulsa la tecla ++"MDL"++.
        - Las radios antiguas o las que solo tienen una tecla de menú necesitan pulsar brevemente la tecla ++context-menu++ para acceder al menú de modelo.
        - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de modelo.
    2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Model Setup. En radios con pantalla a color, esto no debería ser necesario.
    3. Desplázate hacia abajo hasta llegar a los ajustes de External RF.
    4. Selecciona el ajuste `Baudrate`.
    5. Pulsa la tecla ++enter++.
    6. Usa la rueda de desplazamiento para cambiar y seleccionar la `Baudrate` que quieres usar.
    7. Pulsa la tecla ++enter++ una vez para aplicar los cambios.
    8. Reinicia la radio (apágala y vuelve a encenderla).

    <figure markdown>
    ![External RF a color](../../assets/images/txprep-clr-externalRF.jpg)
    <figcaption>Ajuste Baudrate en EdgeTX para módulos ExpressLRS externos</figcaption>
    </figure>

=== "OpenTX"

    1. Pulsa la tecla ++"SYS"++.
        - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
        - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de sistema.
    2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Hardware.
    3. Desplázate hacia abajo hasta llegar al ajuste `Baudrate`.
        - Si no ves este ajuste, significa que tu radio no permite cambiar el baud rate con este firmware y está bloqueado a 400000.
    4. Pulsa la tecla ++enter++.
    5. Usa la rueda de desplazamiento para cambiar y seleccionar la `Baudrate` que quieres usar.
    6. Pulsa la tecla ++enter++ una vez para aplicar los cambios.
    7. Reinicia la radio (apágala y vuelve a encenderla).

    <figure markdown>
    ![Baud Rate](https://fpvfrenzy.com/wp-content/uploads/2017/11/baud-rate.jpg)
    <figcaption>Ajuste Baudrate en radios antiguas</figcaption>
    </figure>

<hr />

#### Baud rates recomendados {#recommended-baud-rates}

El baud rate mínimo requerido depende del Packet Rate más alto que pretendas usar. El baud rate debería establecerse en:

- 400K (400000bps): para Packet Rates de 250Hz o inferiores. Este ajuste debería funcionar en la mayoría de las radios y módulos TX.
- 921k (921000bps): para Packet Rates de 500Hz o inferiores.
- 1.87M (1870000bps): para Packet Rates F1000 o inferiores.

Sin embargo, hay algunas excepciones:

- La FrSky Taranis QX7 ACCST, la Horus X12S y la Horus X10S no pueden funcionar de forma fiable a 400K baud rate sin el [Crossfire Mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/).

- La FrSky Taranis X9D ha demostrado ser problemática incluso con el baud rate predeterminado de 400K y se beneficiará del ajuste One Bit Sample Mode y de un mod de hardware. Consulta [Solución de problemas del X9D](../../hardware/x9d-troubleshooting.md) para más detalles.

En otras radios, puedes establecer el baud rate por encima de 400K, pero dependerá mucho del módulo TX que uses con ella.

#### Baud rates utilizables máximos {#max-usable-baud-rates}

| Módulo TX interno | Baud rate máx. | Notas |
| ---- | ---- | ---- |
| RadioMaster TX16S | 5.25M | |
| RadioMaster Zorro | 5.25M | |
| RadioMaster Boxer | 5.25M | |
| RadioMaster Pocket | 5.25M | |
| RadioMaster MT12 | 5.25M | |
| RadioMaster TX12 | 5.25M | |
| RadioMaster GX12 | 5.25M | Externo a 1.87M |
| RadioMaster TX15 | 5.25M | |
| RadioMaster TX16MK3 | 5.25M | |
| Jumper T-Lite V2 | 1.87M | Limitado por la radio |
| Jumper T-Pro | 1.87M | Limitado por la radio |
| Jumper T20 | 1.87M | Limitado por la radio |
| Jumper T14 | 5.25M | |
| Jumper T15/Pro | 5.25M | |
| Jumper T12 Max | 5.25M | |
| BetaFPV Lite Radio 3 Pro | 1.87M | Limitado por la radio |
| HelloRadio V16/R | 5.25M | |
| HelloRadio V14 | 5.25M | |
| HelloRadio V12 | 5.25M | |
| FlySky PA01 | 5.25M | |

| Módulo TX externo | Baud rate máx. | Notas |
| ---- | ---- | ---- |
| Happymodel ES24TX (incl. slim, nano, etc) | 3.75M | |
| Happymodel ES24TX Pro/Slim Pro | 3.75M | |
| Happymodel ES900TX | 3.75M | |
| BetaFPV Micro & Nano (V1 & V2) | 3.75M| |
| BetaFPV SuperG | 3.75M | |
| RadioMaster Ranger (Micro y Nano incluidos) | 3.75M | |
| RadioMaster Bandit (Micro y Nano incluidos) | 3.75M | |
| RadioMaster Nomad | 3.75M | |
| Axisflying Thor | 3.75M | |
| EMAX Aeris OLED & Nano | 3.75M | |
| GEPRC LinkFlow | 3.75M | |
| BAYCK Dual-Band Gemini Micro & Nano | 3.75M | |
| BAYCK Dual-Band Nano | 3.75M | |
| Runcam Sirius | 3.75M | |
| NamimnoRC Flash/Voyager OLED | 3.75M | |
| Vantac Lite | 1.87M | |
| Jumper Aion Nano | 1.87M | |
| iFlight Command 8 | 3.75M | cableado como módulo externo |
| HGLRC Hermes | 3.75M | |
| HGLRC T ONE OLED | 3.75M | |
| Happymodel ES915/868TX | 1.87M | Basado en STM; ya no compatible desde ELRS 4.0 |
| NamimnoRC Flash/Voyager (no OLED) | 3.75M | Basado en STM; ya no compatible desde ELRS 4.0 |
| FrSky R9M/R9M Lite/R9M Lite Pro | 1.87M | Basado en STM; ya no compatible desde ELRS 4.0 |
| FrSky R9M 2018 (non-ACCESS) | 115K | [Mod de resistencia](../../hardware/inverter-mod.md) para 400K; <br />Basado en STM; ya no compatible desde ELRS 4.0 |
| QuadKopters JR & Slim | 3.75M | Basado en STM; ya no compatible desde ELRS 4.0 |
| SIYI FM30 | 1.87M | Basado en STM; ya no compatible desde ELRS 4.0 |
| ImmersionRC GHOST | 1.87M | Basado en STM; ya no compatible desde ELRS 4.0 |

!!! note "Nota"
    El baud rate máximo para los módulos externos seguirá dependiendo de las capacidades de la radio.

    Como se indicó arriba, las radios antiguas como la QX7 y la X9D(+) requerirán mods de hardware y ajustes de software, como el modo de muestreo One Bit, para funcionar de forma fiable a baud rates más altos. Recomendamos no superar 400K en estas radios. Establécelas más alto bajo tu propio riesgo.

    Las radios EdgeTX basadas en F4 estarán limitadas a 3.75M de baud rate para módulos externos. Las radios EdgeTX más recientes basadas en H7 pueden establecerse en 5.25M para módulos externos, pero recomendamos usar 3.75M si no sabes qué MCU usa tu radio.

??? question "¡Mi módulo TX no está en esta lista! (haz clic/toca para expandir)"
    No te lo tomes a mal. Solo significa que los mantenedores van con retraso con las actualizaciones. Los módulos TX más recientes que se lanzan son todos basados en ESP ahora. Si tu módulo TX tiene conectividad WiFi o Bluetooth, entonces es basado en ESP y, por tanto, debería ser capaz de 3.75M de baud rate (dependiendo de la radio).

### Filtro ADC {#adc-filter}

El filtro ADC está activado de forma predeterminada en OpenTX y se sabe que causa problemas con los datos de comandos RC. Esto puede producir respuestas de comandos RC "dentadas" en los registros de black box, causadas por paquetes RC secuenciales que tienen el mismo valor de comando (que fueron "suavizados" por el filtro ADC). Recomendamos desactivar el filtro ADC en [OpenTX/EdgeTX](https://www.youtube.com/watch?v=ESr2H_EZ89Q) para aplicaciones que involucren un controlador de vuelo que pueda suavizar o filtrar los datos del canal (como Betaflight, etc.).

Para comprobar y cambiar este ajuste, sigue estos pasos:

1. Pulsa la tecla ++"SYS"++.
    - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
    - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de sistema.
2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Hardware.
3. Desplázate hacia abajo hasta llegar al ajuste `ADC Filter`.
4. Pulsa la tecla ++enter++ para alternarlo entre On u Off.

??? info "Ajustes por modelo de EdgeTX 2.7.0 (y posteriores) (haz clic/toca para expandir)"

    Con EdgeTX 2.7 o posterior, puedes establecer esto por modelo (Global, On, Off), ya que es útil en modelos de ala fija equipados con receptores PWM conectados a servos más lentos.

    1. Pulsa la tecla ++"MDL"++.
        - Las radios antiguas o las que solo tienen una tecla de menú necesitan pulsar brevemente la tecla ++context-menu++ para acceder al menú de modelo.
        - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de modelo.
    2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Model Setup. En radios con pantalla a color, esto no debería ser necesario.
    3. Desplázate hacia abajo hasta llegar al ajuste `ADC Filter`.
    4. Pulsa la tecla ++enter++ una vez.
    5. Usa la rueda de desplazamiento para elegir entre Global (usa el ajuste de la página Hardware del menú de sistema), On u Off.
    6. Pulsa la tecla ++enter++ una vez más para establecerlo.

!!! note "Receptores PWM"
    **DEBES** activar `ADC Filter` en los modelos que uses con receptores PWM de ExpressLRS (o cualquier receptor PWM) para ayudar a aliviar las vibraciones de las salidas del canal.

## Configuración del modelo {#model-setup}

### Protocolo RF {#rf-protocol}

!!! Note
    Si usas un módulo ExpressLRS externo, asegúrate de que el Internal RF Module esté en **OFF**.

    Si tu radio tiene un módulo ExpressLRS interno y quieres usarlo en lugar de un módulo externo, establece el External RF Module en **OFF** y luego establece el Internal RF Module en el protocolo **CRSF**.

ExpressLRS usa el protocolo serie CRSF para comunicarse entre el transmisor y el módulo TX. Sigue este procedimiento para configurarlo en el modelo seleccionado actualmente:

=== "External ExpressLRS Modules"

    1. Pulsa la tecla ++"MDL"++.
        - Las radios antiguas o las que solo tienen una tecla de menú necesitan pulsar brevemente la tecla ++context-menu++ para acceder al menú de modelo.
        - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de modelo.
    2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Model Setup. En radios con pantalla a color, esto no debería ser necesario.
    3. Desplázate hacia abajo hasta llegar a los ajustes de Internal RF. Establécelo en `Off`.
    3. Desplázate hacia abajo hasta llegar a los ajustes de External RF.
    4. Establece el Mode en `CRSF`.
        - También puedes cambiar el ajuste de baud rate en este punto.
    5. (Opcional) Establece el Receiver ID a un número único.
    6. Pulsa la tecla ++"RTN"++ o sal del menú de modelo

    <figure markdown>
    ![External RF en B/N](../../assets/images/txprep-bw-externalRF.jpg)
    </figure>

    <figure markdown>
    ![External RF a color](../../assets/images/txprep-clr-externalRF.jpg)
    </figure>

=== "Internal ExpressLRS Modules"

    1. Pulsa la tecla ++"MDL"++.
        - Las radios antiguas o las que solo tienen una tecla de menú necesitan pulsar brevemente la tecla ++context-menu++ para acceder al menú de modelo.
        - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de modelo.
    2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Model Setup. En radios con pantalla a color, esto no debería ser necesario.
    3. Desplázate hacia abajo hasta llegar a los ajustes de Internal RF.
    4. Establece el Mode en `CRSF`.
    5. (Opcional) Establece el Receiver ID a un número único.
    6. Desplázate hacia abajo hasta llegar a los ajustes de External RF. Establécelo en Off.
    7. Pulsa la tecla ++"RTN"++ o sal del menú de modelo

    ??? info "¿No hay opción de modo CRSF? (haz clic/toca para expandir)"
        Si por alguna razón no encuentras el protocolo CRSF entre los Internal RF Modes, establece el `Internal Module Type` en CRSF desde la página `System Menu -> Hardware` de tu radio.

        1. Pulsa la tecla ++"SYS"++.
            - Las radios sin una tecla ++"SYS"++ dedicada necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
            - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de sistema.
        2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Hardware.
        3. Desplázate hacia abajo hasta llegar a los ajustes de Internal RF.
        4. Establece el Type en `CRSF`.
            - También puedes establecer el Baudrate en este punto.
        5. Pulsa la tecla ++"RTN"++ o sal del menú Hardware, y vuelve a configurar tu módulo Internal RF.

    <figure markdown>
    ![Internal RF en B/N](../../assets/images/txprep-bw-internalRF.jpg)
    </figure>

    <figure markdown>
    ![Internal RF a color](../../assets/images/txprep-clr-internalRF.jpg)
    </figure>

!!! Note
    El iFlight Commando 8 NO usa un módulo RF interno en sus unidades ExpressLRS, a diferencia de la RadioMaster Zorro, la RadioMaster TX16S MK2/MK3, la RadioMaster TX12 MK2, la Jumper T-lite V2, la Jumper T-pro o la BetaFPV Lite Radio 3 Pro.

    Establece el módulo Internal RF en Off, y el módulo External RF en protocolo CRSF, como requiere cualquier módulo External RF.

### Opciones de arming de la versión 4.0 {#version-40-arming-options}

A partir de ExpressLRS v4.0.0 se introduce un método de arming adicional.

!!! info "¿Qué tan importante es el arming?"
    ExpressLRS comprueba la posición de un switch para determinar qué protecciones o mejoras de rendimiento estarán activas para evitar desconexiones, especialmente cuando el receptor va en una aeronave o vehículo RC en vuelo o en movimiento. Consulta [La importancia del arming](../../software/switch-config.md#whats-so-important-with-arming) para una explicación en profundidad.

El método de arming tradicional, que usa el canal 5 (Aux1) controlado por el canal 5 del Mixer de EdgeTX, es el predeterminado y sigue siendo el recomendado para la mayoría de pilotos FPV que usan Betaflight, INAV o Ardupilot (y sus derivados como Emuflight, Rotorflight, etc.), aún más cuando usan modos no Full Res. Esto es porque sigue siendo necesario tener un modo para armar usando un canal Aux. Ahora se llamará **Arm using CH5** y EdgeTX (2.11 o posterior) lo establece como predeterminado.

<figure markdown>
![Arming a color](../../assets/images/armingSwitch01.png)
</figure>

Consulta la [siguiente sección](#switches-and-aux-channels) sobre cómo configurar tus mezclas de canal.

!!! Tip "Requisitos de **Arm using Switch**"
    Arm using Switch **requiere** la versión 2.11 o posterior de EdgeTX y la versión 4.0 o posterior de ExpressLRS. Si no encuentras la opción "Arm using", necesitas actualizar tu firmware de EdgeTX y/o ExpressLRS.

El método de arming alternativo, **Arm using switch**, es más adecuado para usuarios que no conocen el concepto de arming en el dron, o principalmente para los que usan receptores PWM. **Arm using Switch** se realiza con fuentes elegidas por el usuario, p. ej. switches físicos o lógicos, cualquier cosa que EdgeTX ofrezca como fuente. Funciona en todos los packet rates y modos de switch, con reacciones de canal variables, explicadas abajo.

En modos Full Res, el canal 5 se comporta como cualquiera de los otros canales proporcionales completos. Esto significa:

- No es necesario remapear la salida 5 con otras fuentes de entrada de canal.
- No es necesario omitir la salida 5 en tus receptores PWM si no sabes cómo remapear salidas.
- El control de ganancia del estabilizador dependiente de SBUS que requiere el canal 5 funcionará ahora.
- Los Flight Modes que requieren el canal 5 también funcionarán.

Cuando no está en modo Full Res, el canal 5 se comporta como un switch de 2 posiciones, pero no usará la mezcla configurada para el canal 5 y en su lugar usará el switch de arming configurado como fuente del canal.

!!! Note "Modos de switch Hybrid y Wide"
    Con **Arm using Switch** seleccionado, los valores mín. y máx. del canal 5 seguirán viniendo del switch que hayas seleccionado para el arming, y seguirá funcionando como un switch de 2 posiciones. Sobrescribirá la configuración de mezclas del canal 5 del modelo.

!!! info "Comportamiento del canal 14"
    Para ayudar a los receptores a determinar el estado Armed, el canal 14 recibe los valores del canal del switch configurado para el arming en los modos de switch Hybrid, Wide y Full Res de 8ch/12ch.

**Arm using Switch** se puede activar en el menú EdgeTX Internal/External RF Model Setup cambiando "Arm using" a "Switch".

<figure markdown>
![Arming](../../assets/images/v4Arming.png)
</figure>

#### Cómo configurar el switch de modo de arming: {#how-to-set-up-arming-mode-switch}

1. Pulsa la tecla ++"MDL"++.
    - Las radios antiguas o las que solo tienen una tecla de menú necesitan pulsar brevemente la tecla ++context-menu++ para acceder al menú de modelo.
    - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de modelo.
2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Model Setup.
    - En radios con pantallas a color, esta debería ser la primera página al activar el menú de modelo.
    - En radios con pantallas monocromo, esta debería ser la segunda página al activar el menú de modelo.
3. Desplázate hacia abajo hasta llegar a los ajustes de Internal o External RF, dependiendo del módulo que quieras usar para este modelo.
    - Las radios con pantalla a color ofrecen páginas separadas para esto.
    - En pantallas monocromo, las opciones están todas en una página.
4. Pulsa brevemente el botón de la rueda de desplazamiento o pulsa la tecla ++enter++ y cambia el ajuste a "Switch". Esta opción no aparecerá para External RF a menos que el módulo ExpressLRS externo sea detectado por la radio.
    <figure markdown>
    ![Arming a color](../../assets/images/armingSwitch01.png)
    </figure>

    <figure markdown>
    ![Arming a color](../../assets/images/armingSwitch02.png)
    </figure>

5. Pulsa la tecla ++enter++ para aplicar tu selección.

    <figure markdown>
    ![Arming a color](../../assets/images/armingSwitch03.png)
    </figure>

6. Selecciona la siguiente opción para configurar tu switch de arming.
6. Pulsa la tecla ++enter++ y usa la rueda de desplazamiento para configurar tu nuevo switch de arming. Puede ser cualquier switch de la radio, un Logical Switch o cualquier fuente. También puedes mover el switch físico de la radio para establecerlo.

    <figure markdown>
    ![Arming a color](../../assets/images/armingSwitch04.png)
    </figure>

7. Pulsa la tecla ++enter++ una vez más para establecer el switch.
8. Pulsa la tecla ++"RTN"++ cuando hayas terminado con el resto de tus cambios.

### Switches y canales Aux {#switches-and-aux-channels}

De forma predeterminada, un modelo nuevo no tiene ningún canal Aux configurado (los canales Aux empiezan en Ch5, con los 4 primeros canales asignados a tus palancas/gimbals). Si mover cualquiera de los switches de tu radio no afecta a tus Modes en Betaflight o INAV, esta es una de las razones principales. ¡Vamos a arreglarlo!

1. Pulsa la tecla ++"MDL"++.
    - Las radios antiguas o las que solo tienen una tecla de menú necesitan pulsar brevemente la tecla ++context-menu++ para acceder al menú de modelo.
    - Consulta el manual de usuario de tu radio para saber cómo llegar al menú de modelo.
2. Pulsa la tecla ++"PAGE"++ hasta llegar a la página Mixes.
3. Desplázate hacia abajo y selecciona el canal que quieras configurar.
4. Mantén pulsado ++enter++, selecciona Edit y pulsa ++enter++ una vez más.
5. (Opcional) Puedes nombrar este canal como quieras para que te recuerde su propósito.
6. Selecciona Source. Pulsa la tecla ++enter++.
7. Activa o mueve el switch que quieras usar para este canal.
    - Un ejemplo sería para CH5, que puede ser tu switch de arming: querrás elegir un switch de 2 posiciones.
8. Pulsa la tecla ++enter++ una vez más para establecer el switch.
9. Pulsa la tecla ++"RTN"++ una vez para salir del editor de mezclas de canal.
10. Repite los pasos 3-9 hasta que hayas configurado todos los switches que creas que necesitarás.

=== "Mono-Screen Radio"

    <figure markdown>
    ![mezclas en B/N](../../assets/images/txprep-bw-mixes.jpg)
    </figure>
    
    <figure markdown>
    ![mezclas Aux en B/N](../../assets/images/txprep-bw-mixAux.jpg)
    </figure>

=== "Colored-Screen Radio"

    <figure markdown>
    ![mezclas a color](../../assets/images/txprep-clr-mixes.jpg)
    </figure>

    <figure markdown>
    ![mezclas Aux a color](../../assets/images/txprep-clr-mixAux.jpg)
    </figure>

### Mezcla de canales {#channel-mixing}

Esto es importante para los que usan receptores PWM y no usan controladores de vuelo. Querrás configurar al menos una mezcla de canal básica para tu aplicación. Consulta la [documentación de EdgeTX](https://manual.edgetx.org/) para algunas mezclas sencillas o utiliza su Model Wizard para la configuración básica.

Una vez que tu receptor PWM esté sincronizado con tu módulo TX o tu radio, revisa tu mezcla para confirmar que tus superficies de control funcionan como deberían y ajústala según sea necesario, **ANTES** de intentar tu primer vuelo.
