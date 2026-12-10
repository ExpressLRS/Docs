---
template: main.html
description: Conectemos tu receptor ExpressLRS a tu controlador de vuelo.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! tip "Consejo"
    Los UART de receptor sugeridos por el fabricante, o los UART asignados a receptores, suelen tener una resistencia de pull-down para ayudar con SBUS (inversión del pad RX), lo que resultará en LEDs FIJOS en los receptores ExpressLRS basados en ESP. Lo mejor es evitar esos UART a menos que conozcas tus UART.

!!! tip "¡Pista!"
    Los FC de KISS pueden etiquetar sus UART de forma diferente. Puede que tengas que cablear el pin RX en un pad RX, y el pin TX en un pad TX. Consulta siempre la guía/manual de cableado de tu FC.

## Introducción {#introduction}

Los receptores ExpressLRS basados en UART usan el protocolo serie CRSF para comunicarse con un controlador de vuelo. Este protocolo usa dos pines: uno para las señales de control y otro para las señales de telemetría. Piénsalo como una autopista de dos carriles sin tráfico en sentido contrario.

Aquí tienes un pinout típico de un receptor ExpressLRS que indica a qué pads del controlador de vuelo debe conectarse cada pin:

<figure markdown>
![Conexión del HM2400](../../assets/images/EPWiring.png)
</figure>

El pin TX de un receptor ExpressLRS envía o transmite las señales de control que recibe de la radio al controlador de vuelo. Mientras tanto, el pin RX de un receptor ExpressLRS acepta o recibe los datos de telemetría (como voltaje de batería, consumo de corriente, coordenadas GPS y/o actitud de la aeronave) del controlador de vuelo para enviarlos de vuelta al transmisor.

??? Tip "¿Qué es un UART? (haz clic/toca para expandir)"
    Un UART es un par de pads RX y TX en el controlador de vuelo. Es común referirse a él como los puertos USB de tu controlador de vuelo donde puedes conectar distintos periféricos como un GPS o un receptor. Solo un dispositivo puede ocupar un UART y solo puede hacer una función.

    R3 y T3 pertenecen a UART3; RX2 y TX2 pertenecen a UART2. Los fabricantes de controladores de vuelo etiquetan sus UART de forma diferente. Algunos usan solo "R" y "T" seguidos del número de UART. Otros usan "RX" y "TX" seguidos del número de UART.

    __UART__ son las siglas de Universal Asynchronous Receiver/Transmitter

## Conectar un receptor {#connecting-a-receiver}

Ahora que tienes algo de información básica, conecta tu receptor a cualquier UART libre de tu controlador de vuelo. Consulta el manual de cableado de tu controlador de vuelo para saber qué UART puedes usar.

- El pad GND o G debería conectarse a cualquier pad de Ground (tierra) del controlador de vuelo (FC)
- El pad VCC o 5 debería conectarse a cualquier pad de 5v (o 4v5) del controlador de vuelo (FC)
- El pad TX o T debería conectarse a un pad RX del mismo número de UART donde esté el cable RX o R en el controlador de vuelo (FC)
- El pad RX o R debería conectarse a un pad TX del mismo número de UART donde esté el cable TX o T en el controlador de vuelo (FC)

<figure markdown>
![Cableado del receptor al FC](../../assets/images/receiver-wiring-to-FC.png)
</figure>

Comprueba que no haya cortocircuitos entre pads y limpia el flux o cualquier residuo de soldadura si has soldado tú mismo el receptor.

!!! warning "¡No tan rápido!"
    NO envuelvas con termorretráctil ni guardes el receptor todavía. ¡Primero tenemos que hacer algunas pruebas preliminares!

Asegúrate de que no haya cortocircuitos en tu cableado y enciende el receptor.

- Lo mejor es alimentar el controlador de vuelo con una LiPo para asegurarte de que el receptor funcionará normalmente en condiciones de vuelo.
- Es importante asegurarse de que no haya cortocircuitos en tu cableado ANTES de alimentar el sistema.

Observa el LED del receptor. Debería tener uno de estos comportamientos:

|| Indicación del LED | Estado |
|---|---|---|
|![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)| Parpadeo lento 500ms encendido/apagado | Esperando conexión del transmisor |
|![LEDSEQ_BINDING](../../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)| Doble parpadeo y pausa | El modo de vinculación está activo |
|![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)| Parpadeo rápido 25ms encendido/apagado | El modo WiFi se ha iniciado. Comienza tras 60s. |
|![CONNECTED](../../assets/images/LED_ON.gif)| Fijo encendido | El modo Bootloader está activo |

Si el receptor usa un LED RGB (p. ej. Foxeer LNA, BetaFPV SuperD, Happymodel EP Dual), se puede observar lo siguiente:

| Indicación del LED | Estado |
|---|---|
| Efecto de degradado arcoíris | Iniciando |
| Parpadeo lento 500ms encendido/apagado | Esperando conexión del transmisor |
| Doble parpadeo naranja y pausa | Modo de vinculación activado |
| Latido verde | El modo WiFi se ha iniciado. Comienza tras 60s  |

Si el LED del receptor no se enciende en absoluto, desconecta rápidamente la alimentación y comprueba tu cableado.

Si tu receptor tiene el LED RGB (p. ej. Foxeer LNA, BetaFPV SuperD, Happymodel EP Dual), y el LED del receptor no se enciende a pesar de asegurarte de que está cableado correctamente, esto podría significar que el receptor está en modo Bootloader.

Si el LED de tu receptor se enciende pero es solo una luz fija, está en modo Bootloader como indica la tabla anterior.

??? danger "¡Mi receptor está en modo Bootloader! (haz clic/toca para expandir)"

    Esto es lo que puedes hacer si el receptor está en modo Bootloader:

    1. Comprueba si el botón de Boot del receptor está siendo pulsado o si está dañado.
        - Si el botón está siendo pulsado o pinzado, elimina la causa de la pulsación o el pinzamiento. El termorretráctil a veces puede presionar un botón del receptor.
        - Si el botón está dañado, retira el botón o reemplaza el receptor por uno mejor. Considera pedir un reemplazo al vendedor.

    2. Si el receptor no tiene un botón de Boot y en su lugar tiene un pad de Boot, comprueba que el pad de Boot no esté conectado a un pad de Ground.
        - Si el pad de Boot está conectado a un pad de Ground, desconecta o elimina la conexión.

    3. Desconecta los cables RX y TX del receptor del controlador de vuelo. Vuelve a conectar la alimentación del dron o aeronave. Observa el LED del receptor una vez más.
        - Si empieza a parpadear lentamente (patrón de parpadeo de 500ms), tendrás que mover el cableado del receptor a un UART diferente.
        - Si el otro UART está ocupado por otro periférico, desconéctalo e intercambiarlo de sitio con el receptor.
        - Si no hay otro UART completo, puedes probar a cablear una resistencia de pull-up: conecta una resistencia (valor de 300 ohmios a 1k ohmios; un valor más bajo es más efectivo) entre el pad RX de este UART y un pad de 5v o 3.3v como se muestra abajo:

        <figure markdown>
        ![Pull-up de ExpressLRS](../../assets/images/pull-up.png)
        </figure>

    4. Si estás usando alguno de los sistemas FPV digitales como la DJI FPV Air Unit, Caddx Vista o DJI O3 Air Unit, y has cableado o conectado los seis cables a tu controlador de vuelo, tendrás que retirar el cable SBUS/DJI HDL.

Si tu receptor se comporta normalmente (es decir, no está en modo Bootloader), entonces puedes apagar tu aeronave y continuar con el siguiente paso: [Configurando tu controlador de vuelo](../receivers/configuring-fc.md)
