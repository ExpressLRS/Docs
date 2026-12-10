---
template: main.html
description: Los LED tanto de los receptores como de los módulos transmisores de ExpressLRS son una herramienta de diagnóstico muy útil para determinar el estado actual del dispositivo.
---

![Banner de configuración](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Estado del LED del receptor/transmisor {#receivertransmitter-led-status}

ExpressLRS usa el LED para comunicar el estado del transmisor/receptor.

Las condiciones y el estado del LED son los siguientes:

=== "Receiver Single Color LED"
    |                                                                                         |Indicación del LED|Estado|
    |-----------------------------------------------------------------------------------------|---------------------------------|-------------------------------------------------------------------|
    | ![CONNECTED](../assets/images/LED_ON.gif)                                               |Fijo encendido|Conectado a un transmisor, o modo bootloader activado|
    | ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)                     |Doble parpadeo y pausa|Modo de vinculación activado|
    | ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)                  |Parpadeo lento 500ms encendido/apagado|Esperando conexión del transmisor|
    | ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif) |Triple parpadeo y pausa|Conectado al transmisor pero con configuración de model-match incorrecta|
    | ![LEDSEQ_RADIO_FAILED](../assets/images/LEDSEQ_RADIO_FAILED_20_100.gif)                 |Parpadeo a velocidad media 100ms encendido/apagado|Chip de radio no detectado|
    | ![LEDSEQ_WIFI_UPDATE](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)                      |Parpadeo rápido 25ms encendido/apagado|Modo WiFi activado|

=== "Receiver RGB LED"
    |                                                                                     |Indicación del LED|Estado|
    |-------------------------------------------------------------------------------------|--------------------------------|-------------------------------------------------------------------|
    | ![LEDRGB_STARTUP](../assets/images/LEDSEQRGB_STARTUP.gif)                           |Efecto de degradado arcoíris|Iniciando|
    | ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)                   |Latido verde|Modo de actualización web activado|
    | ![LEDRGB_WAITING_FOR_CONNECTION](../assets/images/LEDSEQRGB_WAITING_TO_CONNECT.gif) |Parpadeo lento 500ms encendido/apagado|Esperando conexión del transmisor|
    | ![LEDRGB_RADIO_FAILED](../assets/images/LEDSEQRGB_RADIO_FAILED.gif)                 |Parpadeo rojo 100ms encendido/apagado|Chip de radio no detectado|
    | ![LEDRGB_BINDING_ENABLED](../assets/images/LEDSEQRGB_BINDING.gif)                   | Naranja, doble parpadeo y pausa |Modo de vinculación activado|
    | ![LEDRGB_MODEL_MISMATCH](../assets/images/LEDSEQRGB_MODEL_MISMATCH.gif)             | Naranja, triple parpadeo y pausa |Conectado al transmisor pero con configuración de model-match incorrecta|
    | ![LEDRGB_CONNECTED](../assets/images/LED_RGB_ON.png)                                |Color único fijo| Conectado a un transmisor, el color indica la packet rate                       |
    | ![BOOTLOADER_OR_OFF](../assets/images/LED_RGB_OFF.png)                              |Sin luz|Apagado o en modo Bootloader|

    |Color del LED|Packet rate 2.4GHz (Hz)|Packet rate 915/868MHz (Hz)|
    |--------------|-------------------------|-----------------------------|
    |Rojo| F1000                   | 200                         |
    |Amarillo| F500                    |                             |
    |Amarillo-verdoso| D500                    | 100 Full                    |
    |Verde| D250                    | 100                         |
    |Cian| 333 Full                |                             |
    |Azul claro| 500                     | 50                          |
    |Azul| 250                     | 25                          |
    |Azul-violeta| 150                     |                             |
    |Púrpura| 100 Full                | D50                         |
    |Magenta| 50                      |                             |
    
=== "Transmitter RGB LED"
    |Indicación del LED|Estado|
    |-------------------------------|--------------------------------------------------------|
    |Efecto de degradado arcoíris|Iniciando|
    |Latido verde|Modo de actualización web activado|
    |Latido azul|Joystick Bluetooth activado|
    |Parpadeo rojo 100ms encendido/apagado|Chip de radio no detectado|
    |Un flash naranja cada segundo|Sin conexión con la radio|
    |Color único fijo|Conectado al receptor, el color indica el packet rate|
    |Color único con degradado|Sin conexión al receptor, el color indica el packet rate|

    |Color del LED|Packet rate 2.4GHz (Hz)|Packet rate 915/868MHz (Hz)|
    |--------------|-------------------------|-----------------------------|
    |Rojo| F1000                   | 200                         |
    |Amarillo| F500                    |                             |
    |Amarillo-verdoso| D500                    | 100 Full                    |
    |Verde| D250                    | 100                         |
    |Cian| 333 Full                |                             |
    |Azul claro| 500                     | 50                          |
    |Azul| 250                     | 25                          |
    |Azul-violeta| 150                     |                             |
    |Púrpura| 100 Full                | D50                         |
    |Magenta| 50                      |                             |
