---
template: main.html
description: Conoce lo que significan tus valores de LQ y RSSI dBm. ¡Prevén un failsafe sabiendo cuándo dar media vuelta!
---

![Banner de info](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

El RSSI se ha convertido en cierto término genérico para qué tan bueno es una señal, y cada fabricante puede tener su propia escala, con la mayoría estando de acuerdo en que "100" es lo mejor, menos que eso es malo, y esperar tener RXLOSS en ???. Esta es una explicación de las métricas de señal proporcionadas por ExpressLRS y cómo entender sus valores.

## Dos tipos de salud de señal {#two-types-of-signal-health}

Hay dos tipos principales de información de señal disponibles de ExpressLRS: RSSI y LQI

* RSSI - Received Signal Strength Indicator, este valor indica qué tan **fuerte** 🎺 es la recepción. El RSSI debe estar por encima del nivel de sensibilidad para ser comprendido. Las unidades son dBm y empiezan desde 0 y bajan a medida que el volumen se hace más bajo (límite duro -130dBm).
* LQI - Link Quality Indicator, este valor indica cuánto de la conversación está siendo comprendida y en última instancia es lo único que importa. Las unidades son porcentaje, siendo 100% que cada paquete es recibido, y 0% significa que no se están recibiendo paquetes.

Considera que estás teniendo una conversación en una habitación tranquila. Tu compañero habla lo suficientemente fuerte para que lo escuches, así que el RSSI de su voz está por encima de la sensibilidad de tus oídos. Vas a comprender la conversación porque estás escuchando cada palabra. Eso es un LQI del 100%-- estás recibiendo el 100% de las palabras. Ahora imagina que alguien toca una bocina de aire justo en medio de una frase. El RSSI sigue estando al mismo nivel, todavía escuchas lo que podías distinguir al mismo volumen, perdiste una palabra así que el LQI es más bajo. Cuanto más cerca esté el volumen de la conversación del nivel de ruido ambiente en la habitación, mayor es la posibilidad de que pierdas una palabra debido a que se mezcla con el ruido ambiente y baja tu LQI. Recuerda, el LQI es lo único que importa. Tu compañero podría gritar lo fuerte que quiera pero si pudieras escuchar cada palabra de todos modos, el volumen no importa, siempre escuchaste cada palabra.

## ¿De cuál me preocupo? {#which-do-i-care-about}

De ambos en realidad. El LQI es lo más importante porque no puedes volar si no estás recibiendo paquetes. El RSSI es importante porque te dice qué tan cerca estás de que el receptor de radio no pueda recibir paquetes en absoluto. Diría que si solo tienes uno, elige LQI, porque eso te dice qué porcentaje de paquetes están pasando y tú tomas la decisión si no es suficiente. Lo que no puedes saber solo con LQI es cuándo ese número se va a precipitar por un acantilado, y podría pasar *extremadamente* rápido porque alcances el límite de sensibilidad del RSSI.

## Límite de sensibilidad del RSSI {#rssi-sensitivity-limit}

Este es el valor de RSSI teórico más bajo que puede ser distinguido por el receptor de radio. Se muestra junto a la tasa de paquetes en el script ELRS.lua, ya que diferentes tasas de paquetes y bandas de frecuencia tienen diferentes límites de sensibilidad. Las tasas más bajas son más sensibles, -123dBm para 25Hz 915MHz hasta -105dBm para 500Hz 2400MHz. Esto te da el límite que sabes que no puedes volar por debajo.

Un valor de aviso razonable es 5-10dBm más alto que el límite de sensibilidad mostrado en los [índices de modo RF](#rf-mode-indexes-rfmd) (p. ej. 250Hz=-108dBm, así que -103dBm a -98dBm para la alarma).

## Canal RSSI {#rssi-channel}

El RSSI y el LQI ya están incluidos en el protocolo usado para comunicarse con el flight controller, así que el "Canal RSSI" en la pestaña Receiver debería establecerse en Disabled. RSSI_ADC / "Analog RSSI input" en la pestaña Configuration también debería estar deshabilitado.

## Campos de OSD de RSSI disponibles {#available-rssi-osd-fields}

* **RSSI dBm** - Este es el verdadero valor de RSSI del que hemos hablado aquí, y está disponible en Betaflight después de 4.1 (?) y iNav después de 2.6 (?)
* **Link Quality** - Este es el LQI del que se habló aquí, y tiene los mismos requisitos de versión. Betaflight y iNav (opción LQ TYPE2) también añaden el modo RF a esto, p. ej. `7:100` significa modo 7 = 250Hz y 100% de LQI.
* **RSSI Value** - O a veces solo **RSSI**. Estas son las viejas unidades indefinidas de valor de Señal que todos están acostumbrados, sin idea de qué valor es bueno o qué valor es demasiado malo. El valor que realmente verás aquí varía, incluso en ExpressLRS, y se cubre en la sección de [campo de OSD RSSI Value](#rssi-value-osd-field). No se recomienda usar este campo a menos que tengas que (p. ej. DJI).

## Campo de OSD RSSI Value {#rssi-value-osd-field}

Lo que aparece en el campo RSSI Value se basa en lo que está seleccionado como el canal RSSI ya que ExpressLRS también envía LQI y RSSI como canales (AUX11/ch15 y AUX12/ch16 respectivamente). Es mejor usar los campos de OSD dBm o LQ en lugar de este si puedes. Los usuarios de DJI se ven forzados a usar este debido a que es el único campo soportado por su OSD. Los cambios en el canal RSSI en Betaflight requieren un reinicio para tener efecto.

* Disabled está establecido como el campo "RSSI Channel" en Betaflight - Muestra el RSSI dBm escalado como un porcentaje de -130dBm a 0dBm. No recomendado, ya que ¿qué porcentaje de 130 es el límite de sensibilidad para tu tasa seleccionada? ¡Matemáticas!
* AUX11/ch15 está establecido como el "RSSI Channel" - Simplemente LQI aunque el valor puede estar ligeramente desviado debido al redondeo.
* AUX12/ch16 está establecido como el "RSSI Channel" - Muestra el RSSI dBm escalado como un porcentaje desde el límite de sensibilidad actual hasta -50dBm y es un indicador decente de cuánto alcance queda antes del acantilado del LQI (0 aquí = límite de sensibilidad).

En iNav, el RSSI Value en el OSD se llama RSSI (Signal Strength), y siempre mostrará 0. Para mostrar un LQI (filtrado por iNav) en ese campo, establece rssi_source a protocol usando la CLI con `set rssi_source = PROTOCOL`.

## Índices de modo RF (RFMD) {#rf-mode-indexes-rfmd}
Los OSDs reportan la tasa de paquetes usando un índice en lugar de la tasa real, ya sea como `RATE:LQ%` o con la tasa en el dígito de los centenas como `799` donde 7 es la RATE y 99 es el LQ%. Los mandos muestran la tasa usando el ítem de telemetría RFMD.

![RFMD OSD](../assets/images/OSD_RFMD.png)

=== "ExpressLRS 4.x"
    | RFMD | Banda | Lua | Tasa de paquetes | Límite de <br/> sensibilidad |
    |--|--|--|--|--|
    | 0 | 900 | 25Hz | 25Hz LoRa | -123dBm |
    | 1 | 900 | 50Hz | 50Hz LoRa | -120dBm |
    | 2 | 900 | 100Hz | 100Hz LoRa | -117dBm |
    | 3 | 900 | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa | -112dBm |
    | 5 | 900 | 200Hz | 200Hz LoRa | -112dBm |
    | 6 | 900 | 200Hz Full | 200Hz 8ch/12ch/16ch LoRa | -111dBm |
    | 7 | 900 | 250Hz | 250Hz LoRa | -111dBm |
    | 10 | 900 | D50 | 50Hz DVDA LoRa  | -112dBm |
    | 11 | 900 | K1000 Full | 1000Hz 8ch/12ch/16ch FSK | -101dBm |
    | 21 | 2.4 | 50Hz | 50Hz LoRa | -115dBm |
    | 23 | 2.4 | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa | -112dBm |
    | 24 | 2.4 | 150Hz | 150Hz LoRa | -112dBm |
    | 27 | 2.4 | 250Hz | 250Hz LoRa | -108dBm |
    | 28 | 2.4 | 333Hz Full | 333Hz 8ch/12ch/16ch LoRa | -105dBm |
    | 29 | 2.4 | 500Hz | 500Hz LoRa | -105dBm |
    | 30 | 2.4 | D250 | 250Hz DVDA FLRC | -104dBm |
    | 31 | 2.4 | D500 | 500Hz DVDA FLRC | -104dBm |
    | 32 | 2.4 | F500 | 500Hz FLRC | -104dBm |
    | 33 | 2.4 | F1000 | 1000Hz FLRC | -104dBm |
    | 34 | 2.4 | DK250 | 250Hz DVDA FSK | -103dBm |
    | 35 | 2.4 | DK500 | 500Hz DVDA FSK | -103dBm |
    | 36 | 2.4 | K1000 | 1000Hz FSK | -103dBm |
    | 100 | X-Band | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa Dual Band | -112dBm |
    | 101 | X-Band | 150Hz | 150Hz LoRa Dual Band | -112dBm |

=== "ExpressLRS 3.x"
    | RFMD | Lua | Tasa de paquetes | Límite de <br/> sensibilidad | Duración TX <br/>(us) | Intervalo TX <br/>(us) |
    |:---:|:---:|:---:|---:|---:|---:|
    | 19 | K1000 Full | 1000Hz | -101dBm | 658 | 1000 |
    | 16 | DK500 | 500Hz | -101dBm | 690 | 1000 |
    | 14 | D50 | 50Hz | -112dBm | 4640.0 | 5000 |
    | 13 | F1000 | 1000Hz | -104dBm | 388.8 | 1000 |
    | 12 | F500 | 500Hz | -104dBm | 388.8 | 2000 |
    | 11 | D500 | 500Hz | -104dBm | 388.8 | 1000 |
    | 10 | D250 | 250Hz | -104dBm | 388.8 | 1000 |
    | 9 | 500Hz | 500Hz | -105dBm | 1507.4 | 2000 |
    | 8 | 333Hz Full | 333Hz | -105dBm | 2374.4 | 3003 |
    | 7 | 250Hz | 250Hz | -108dBm | 3330.0 | 4000 |
    | 6 | 200Hz | 200Hz | -112dBm | 4640.0 | 5000 |
    | 5 | 150Hz | 150Hz | -112dBm | 5891.9 | 6666 |
    | 4 | 100Hz Full | 100Hz | -112dBm | 6690.0 (900) /<br />7605.9 (2.4) | 10000 |
    | 3 | 100Hz | 100Hz | -117dBm | 9280.0 | 10000 |
    | 2 | 50Hz | 50Hz | -120dBm (900) /<br /> -115dBm (2.4) | 19580 (900) /<br /> 10798 (2.4) | 20000 |
    | 1 | 25Hz | 25Hz | -123dBm | 30980 | 40000 |

## ¿Y qué pasa con el SNR? {#what-about-snr}
SNR significa relación señal a ruido y compara el RSSI dBm con el nivel de ruido ambiente de RF y está en unidades dB (no dBm), más alto es mejor. Nota que compara el nivel de ruido ambiente y no el límite de sensibilidad. El valor reportado cambia bastante de paquete a paquete y qué valores son buenos depende de qué tasa de paquetes se está usando. El chip RF solo puede aproximar el nivel de ruido y solo registra un valor tan alto por encima del piso de ruido llevando a que este valor se recorte. Añade a eso, que la modulación LoRa puede en realidad recibir datos por debajo del piso de ruido hasta cierto punto.

* Todos los modos FLRC (F1000, F500, D500, D250) siempre reportan 0 para el SNR.
* TBS Crossfire _creo yo_ reporta `SNR * 4`-- sus valores pueden ser mucho más altos.

ExpressLRS usa un SNR promediado para controlar la potencia dinámica, con los siguientes valores bajo/alto. El SNR más posible más bajo en el que un paquete todavía puede ser recibido es 5-10dB más bajo que el límite de "Raise Power".

### Team2.4 {#team24}
| Tasa de paquetes | SNR "Raise Power" (malo) | SNR "Lower Power" (bueno) |
|--|--|--|
| 500Hz | 5.0dB | 9.5dB |
| 333Hz Full | 5.0dB | 9.5dB |
| 250Hz | 3.0dB | 8.5dB |
| 150Hz | 0.0dB | 8.5dB |
| 100Hz Full | 0.0dB | 8.5dB |
| 50Hz | -1.0dB | 6.5dB |

### Team900 {#team900}
| Tasa de paquetes | SNR "Raise Power" (malo) | SNR "Lower Power" (bueno) |
|--|--|--|
| 200Hz | 1.0dB | 3.0dB |
| 100Hz Full | 1.0dB | 3.0dB |
| 100Hz | 1.0dB | 2.5dB |
| 50Hz | 1.0dB | 1.5dB |
| D50 | 1.0dB | 3.0dB |
| 25Hz | -3.0dB | 0.5dB |

## ¿Qué tan lejos puedo ir con X mW? {#how-far-can-i-go-on-x-mw}

¿Muy lejos? Esta pregunta usualmente se usa en lugar de la pregunta real "¿Tendré buena señal donde vuelo?" la cual es imposible de responder.

ExpressLRS 2.4GHz puede ir sobre 40km a 250Hz 100mW en antenas omnidireccionales con excelente LQI, o puede ir 400m con un LQI menos estelar. Con diferencia el mayor factor en determinar el alcance máximo es la línea de visión directa. Bloquear la línea de visión reduce el RSSI dBm. Unos cuantos árboles o un edificio no te van a impedir volar debido a la excelente sensibilidad de ExpressLRS incluso cuando la línea de visión no está disponible, pero el alcance se reduce un poco por cada objeto físico entre tú y el receptor. Pilotar desde una posición elevada puede eliminar algunos obstáculos del suelo y proporcionar un impulso medible en el alcance.

El segundo mayor factor es la interferencia. La interferencia es el apaleamiento de nuestros paquetes por fuentes externas, como WiFi en 2.4GHz u otras transmisiones ISM en 868/915MHz, y se ve como una caída en el LQI mucho antes del límite de sensibilidad. Incrementar la potencia de salida del TX usualmente no es la solución que esperarías, donde cada duplicación en la potencia de salida solo podría añadir un 10% al alcance útil debido a la interferencia.

## #Team868/#Team915 o #Team2.4 {#team868team915-or-team24}

Desafortunadamente, hay un malentendido sobre el alcance de 2.4GHz gracias a otros protocolos de radio en el mercado. ExpressLRS usa LoRa, que ha tenido algunos resultados increíbles en 2.4GHz. Otra vez, 40km en 100mW 250Hz en 2.4GHz. La ventaja de 2.4GHz es que las antenas son 2.5x más pequeñas que las antenas de 915MHz, y hay más espectro para que ExpressLRS salte por él, abriendo el aire para más pilotos a la vez. 868/915MHz sí tiene penetración incrementada y es el rey definitivo del vuelo de largo alcance, pero la diferencia de penetración puede no ser tan grande como piensas. La alta sensibilidad de los receptores ExpressLRS les permite volar a lugares que no soñarías volar con receptores de 2.4GHz basados en FSK como FrSky ACCST/ACCESS, FlySky AFHDS2A, Spektrum DMX, o Redpine.

## Ruido RF {#rf-noise}

Todos hemos escuchado las historias de pilotos de carreras encendiendo su módulo TBS crossfire completo a 2W y causando que la gente hiciera failsafe durante una carrera. Esto pasa porque la banda de 868/915MHz tiene ancho de banda limitado. La solución para esto es usar un modo de baja potencia durante las carreras, para que no le explotes a nadie del cielo. 2.4GHz no tiene este problema. Flite Test tiene un récord mundial de tener [179 aviones RC](https://www.guinnessworldrecords.com/world-records/most-rc-model-aircraft-airborne-simultaneously#:~:text=The%20most%20RC%20model%20aircraft,USA%2C%20on%2016%20July%202016) en el cielo usando 2.4 GHz.

El LoRa de 2.4GHz también puede manejar el ruido WiFi muy bien. [Estudios](https://link.springer.com/article/10.1007/s11235-020-00658-w) han sido conducidos con la coexistencia de las bandas WiFi y LoRa.

868/915 no tiene que preocuparse por la señal WiFi pero sí tiene que preocuparse por las torres celulares y otro ruido RF. Estás peleando contra termostatos, sistemas de incendios, sistemas de alarma y cualquier otro dispositivo funcionando en esa banda.
