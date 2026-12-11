---
template: main.html
description: ¡Vincular ExpressLRS es fácil! Con la Binding Phrase, no hace falta pulsar ningún botón! También está disponible la vinculación manual si lo tuyo es pulsar botones.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Comprobación de compatibilidad {#compatibility-check}

El primer número de la cadena de versión debería coincidir entre un módulo TX y un receptor. 
    
Ejemplos:

- un módulo TX con cadena de versión 3.1.2 se sincronizará y funcionará con un receptor con versión de firmware 3.0.1
- un módulo TX con cadena de versión 3.2.0 NO se sincronizará ni hará binding con un receptor con versión de firmware 2.4.0
- un receptor con cadena de versión 3.1.2 se sincronizará y funcionará con un módulo TX con versión de firmware 3.0.1
- un receptor con cadena de versión 3.2.0 NO se sincronizará ni hará binding con un módulo TX con versión de firmware 2.4.0
- Los receptores basados en SPI con Betaflight 4.3.1 (oficial) y anteriores solo se sincronizarán o vincularán con firmware ExpressLRS 2.x
- Los receptores basados en SPI con Betaflight 4.4.0 y posteriores solo se sincronizarán o vincularán con firmware ExpressLRS 3.x

Si tus versiones de firmware son incompatibles, NINGUNO de los métodos siguientes funcionará. 

Consulta estas páginas sobre cómo comprobar la versión de firmware de tus dispositivos ExpressLRS:

- [Módulos TX](../quick-start/transmitters/firmware-version.md)
- [Receptores](../quick-start/receivers/firmware-version.md)
- [Receptores SPI](../hardware/spi-receivers.md)


## Cómo vincular dispositivos ExpressLRS entre sí {#how-to-bind-expresslrs-devices-together}

Hay **DOS** métodos para vincular/sincronizar un módulo TX de ExpressLRS y un receptor:

1. [Usar una Binding Phrase única](#unique-phrase)
2. [El método de vinculación tradicional](#traditional-binding)

Si de todas formas vas a actualizar o reflashear el firmware ExpressLRS en tu dispositivo, usar una Binding Phrase es de sentido común. 

Con el lanzamiento de ExpressLRS v3.0, actualizar tu Binding Phrase vía la WebUI es una razón aún más convincente para usar una Binding Phrase.

A continuación están los diferentes procedimientos de vinculación para ExpressLRS.

## Phrase única {#unique-phrase}
Puedes seleccionar una Binding Phrase corta y sencilla para tus dispositivos antes de flashear o actualizar usando el campo del [ExpressLRS Configurator](installing-configurator.md).

<figure markdown>
![Campo de la Binding Phrase](../assets/images/bindingphrase-textfield.png)
<figcaption>Campo de la Binding Phrase</figcaption>
</figure>

Como alternativa, también puedes cambiar la Binding Phrase vía la WebUI si tu dispositivo tiene Wi-Fi y ya está actualizado a ExpressLRS 3.0 o posterior. Consulta esta [página](webui.md) para la guía de usuario de la WebUI.

<figure markdown>
![Campo de la Binding Phrase en la WebUI](../assets/images/bindingphrase-webui.png)
<figcaption>Campo de la Binding Phrase en la WebUI</figcaption>
</figure>

Recomendamos usar una phrase **única** con al menos 8 caracteres alfanuméricos. El mejor candidato es tu Pilot Handle. Esta phrase no tiene por qué ser complicada ni súper secreta, ya que no es una contraseña ni una clave de cifrado. 

??? info "¿Es mi binding phrase un secreto? (haz clic/toca para expandir)"
    No. Al igual que el canal de tu VTX, esto no es un secreto. La binding phrase no es para la seguridad, sino para evitar colisiones. Si todo el mundo mantuviera su canal de VTX en secreto, las probabilidades de que derribes a alguien por accidente serían bastante altas. Para tener la mejor oportunidad de no interferir con otros pilotos y de que ellos no interfieran contigo, asegúrate de no estar usando la misma bind phrase tonta que otra persona. Expresa tu estilo y algo de creatividad con una bind phrase hilarante o atrevida.

## Vinculación tradicional {#traditional-binding}

Para que la vinculación tradicional funcione, no debe haber una Binding Phrase establecida, al menos para el receptor.

!!! info "Actualizado en 3.4.0"
    Cualquier receptor flasheado con 3.4.0 o posterior puede ponerse en modo Bind, incluso con un Binding UID establecido.

!!! warning "AVISO"
    Un receptor flasheado o configurado con una Binding Phrase NO iniciará el modo de vinculación manual, por muchas veces que intentes el procedimiento siguiente. Primero debes reflashear el receptor con el campo de la Binding Phrase desactivado y/o sin establecer. ¿Por qué no usarías una bind phrase si de todas formas ya tienes que flashear el RX? :grin:

El LED del receptor también debería estar parpadeando al encenderlo.

<figure markdown>
![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
</figure>

??? danger "El LED del receptor no parpadea (haz clic/toca para expandir)"
    Esto es lo que puedes hacer si el receptor está en modo Bootloader:

    1. Comprueba si el botón de Boot del receptor está siendo pulsado o si está dañado.
        - Si el botón está siendo pulsado o pinzado, elimina la causa de la pulsación o el pinzamiento. El termorretráctil a veces puede presionar un botón del receptor.
        - Si el botón está dañado, retira el botón o reemplaza el receptor por uno mejor. Considera pedir un reemplazo al vendedor.

    2. Si el receptor no tiene un botón de Boot y en su lugar tiene un pad de Boot, comprueba que el pad de Boot no esté conectado a un pad de Ground.
        - Si el pad de Boot está conectado a un pad de Ground, desconecta o elimina la conexión.

    3. Desconecta los cables RX y TX del receptor del controlador de vuelo. Vuelve a conectar la alimentación del dron o aeronave. Observa el LED del receptor una vez más.
        - Si empieza a parpadear lentamente (patrón de parpadeo de 500ms), tendrás que mover el cableado del receptor a un UART diferente.
        - Si el otro UART está ocupado por otro periférico, desconéctalo e intercámbialo de sitio con el receptor.
        - Si no hay otro UART completo, puedes probar a cablear una resistencia de pull-up: conecta una resistencia (valor de 300 ohmios a 1k ohmios; un valor más bajo es más efectivo) entre el pad RX de este UART y un pad de 5v o 3.3v como se muestra abajo:

        <figure markdown>
        ![ExpressLRS Pull-up](../assets/images/pull-up.png)
        </figure>

    4. Si estás usando alguno de los sistemas FPV digitales como la DJI FPV Air Unit, Caddx Vista o DJI O3 Air Unit, y has cableado o conectado los seis cables a tu controlador de vuelo, tendrás que retirar el cable SBUS/DJI HDL.

El procedimiento es el siguiente:

1. Apaga tu transmisor/radio.
2. Reinicia el receptor 3 veces. 
    - Suministra energía al receptor.
    - El LED del receptor se enciende.
    - Apágalo en un plazo de 2 segundos.
    - Repite 2 veces más.

    !!! warning "Precaución"
        Este paso se hace mejor usando un pack de vuelo LiPo, así que asegúrate de haber cableado tu controlador de vuelo correctamente y de haber comprobado que no haya cortocircuitos. ¡No querrás dejar salir el humo azul!

3. Asegúrate de que el LED está haciendo un doble parpadeo rápido, lo que indica que el receptor está en modo de vinculación.

    <figure markdown>
    ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
    </figure>

4. Enciende tu transmisor/radio y usa el botón ++"[BIND]"++ del script Lua de ExpressLRS, que envía un pulso de vinculación. El mensaje emergente aparecerá brevemente y luego desaparecerá.

    <figure markdown>
    ![Modo Bind](../assets/images/lua/bind-bw.png)
    </figure>

5. ¡Si el LED del receptor se convirtió en una luz fija, está vinculado!

    <figure markdown>
    ![CONNECTED](../assets/images/LED_ON.gif)
    </figure>

## Procedimiento de vinculación actualizado desde ExpressLRS 3.4.0 {#updated-binding-procedure-since-expresslrs-340}

Con [PR#2542](https://github.com/ExpressLRS/ExpressLRS/pull/2542) formando parte de la actualización 3.4.0, los usuarios ahora tienen los siguientes métodos para vincular un receptor ExpressLRS con un módulo TX:

1. Binding Phrase, flasheada o establecida (vía la WebUI) en ambos dispositivos.
2. 3 reinicios.
3. Botón `Bind Receiver` en la pestaña Receiver de Betaflight Configurator 10.10 (o posterior) (el comando CLI `bind_rx` también funciona). Esto SOLO funcionará si tu controlador de vuelo está flasheado con Betaflight 4.5.0 o posterior. 
4. Pulsación de botón de 1,5 s en el receptor mismo (o puentear el pad de Boot a Ground).

Con los 3 últimos métodos, el LED del receptor parpadeará dos veces, hará una pausa y repetirá, hasta que se establezca la vinculación, indicada por una luz LED fija. Pulsar `[Bind]` en el ExpressLRS Lua Script debería establecer la vinculación, según el procedimiento de vinculación tradicional anterior.

<figure markdown>
![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
</figure>

Después de que un receptor se vincule usando cualquiera de los métodos anteriores, los usuarios pueden volver a poner el receptor en modo Bind en cualquier momento siguiendo cualquiera de los 3 últimos métodos anteriores. La vinculación persistirá o se quedará con el receptor hasta que se inicie otro procedimiento de vinculación, con cualquiera de los métodos anteriores.

Para cancelar el modo Bind, se necesita un reinicio o un reinicio de alimentación, o vincular el receptor con un transmisor. Se usará la información de vinculación antigua si el receptor se reinicia sin la nueva vinculación.

Se puede alternar una opción del script Lua o de la WebUI para hacer que la vinculación sea volátil tras un reinicio de alimentación o un reinicio. Vinculación volátil significa que la vinculación solo es válida mientras el receptor está encendido. Una vez que el receptor se reinicia o se reinicia la alimentación, la información de vinculación se borra y el receptor arrancará en modo Bind. 

## Comprobación de conexión {#connection-check}

Usando el [ExpressLRS Lua Script](transmitters/lua-howto.md), busca una `C` en la esquina superior derecha de la pantalla, lo que indica que el módulo TX y el receptor están conectados y comunicando.

1. Pulsa la tecla ++"SYS"++ de tu radio.
    - Las radios antiguas o las que solo tienen una tecla de menú necesitan mantener pulsada la tecla ++context-menu++ para acceder al menú de sistema.
    - Consulta el manual de usuario de tu radio para saber cómo acceder al menú de sistema.

2. Ahora estás en el menú Tools donde se encuentran los scripts Lua. Desplázate hacia abajo y selecciona el script Lua `ExpressLRS`.

    <figure markdown>
    ![Lua Script]
    </figure>

    - Si no encuentras el script en ningún sitio, descárgalo de [esta página](transmitters/lua-howto.md) y guárdalo en la carpeta Scripts/Tools/ de la tarjeta SD de tu radio.

3. Pulsa ++enter++ para cargarlo.
            
    <figure markdown >
    ![Lua Running]
    </figure> 

    - Si el script se queda atascado en una pantalla "Loading...", vuelve a la página de [Preparación de la radio](transmitters/tx-prep.md) y asegúrate de haber configurado tu radio correctamente para usar ExpressLRS.

4. Debería ser visible una `C` en la esquina superior derecha, lo que indica que el módulo TX y el receptor están conectados y comunicando.

    <figure markdown>
    ![Lua Loaded](../assets/images/tx-internalLuaCheck.jpg)
    </figure>

??? tip "Model Mismatch (haz clic/toca para expandir)"
    Si el ExpressLRS Lua Script está mostrando una `C` en la esquina superior derecha sin problemas, pero luego esa línea desaparece y se reemplaza con una línea que dice "Model Mismatch", no te preocupes. ExpressLRS ha detectado que el Model ID establecido en el receptor es diferente del Receiver ID establecido en el modelo actual de tu configuración de modelos de la radio.

    Esto también se indica en el LED del receptor como 3 parpadeos rápidos y luego una pausa:
    
    <figure markdown>
    ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif)
    </figure>

    Si has configurado Model Matching deliberadamente siguiendo [esta página](../software/model-config-match.md), asegúrate de que tus ajustes son correctos.

    Si el elemento Model Match en el ExpressLRS Lua está en On, y sí quieres usar la función de Model Matching, ponlo brevemente en Off y luego ponlo de nuevo en On para asignar el receptor y el Model ID actuales al receptor.

    De lo contrario, simplemente pon el elemento Model Match en Off.

    Si Model Match está en Off, ponlo brevemente en On y, tras un segundo o así, ponlo de nuevo en Off. Esto debería borrar el Model Match ID en el receptor.

    Esto debe hacerse mientras el módulo TX y el receptor están encendidos y conectados/vinculados.

[Lua Script]: ../assets/images/lua1.jpg
[Lua Running]: ../assets/images/lua/config-bw.png
