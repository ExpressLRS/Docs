---
template: main.html
description: ExpressLRS soporta salida PWM sin la necesidad de conversores.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

ExpressLRS ahora soporta salida PWM directa desde los receptores. Esta documentación se refiere solo a receptores con salida PWM nativa, no a receptores conectados a conversores CRSF a PWM externos como el [CRServoF](https://github.com/CapnBry/CRServoF/) o [Matek CRSF-PWM-C](http://www.mateksys.com/?portfolio=crsf-pwm).

## Mapeo de canales y Failsafe {#channel-mapping-and-failsafe}
El mapeo de canales predeterminado es directo: CH1 del TX va a PWM Output 1, CH2 a Output 2, etc. Para cambiar esto en receptores basados en ESP, permite que el receptor entre en modo WiFi y luego usa el WebUI para configurar el mapeo. Cualquier canal de entrada puede mapearse a cualquier canal de salida, y la misma entrada puede usarse para tantas salidas como se desee. AUX1/CH5 es siempre de 1-bit, así que probablemente querrás cambiar este mapeo a un canal con más resolución.

<figure markdown>
![webui de PWM Output por defecto](../assets/images/web-pwmoutput.png)
<figcaption>PWM Output en la WebUI</figcaption>
</figure>

Los valores de failsafe también se establecen usando esta UI con valores que pueden oscilar de 988us a 2012us. El failsafe se activa si el receptor está conectado y la Calidad de Enlace (LQ) cae a 0, o si pasa 1 segundo sin recibir un paquete de canales válido, lo que ocurra primero. Al inicio, no se generan pulsos hasta que un transmisor se conecta, permitiendo la calibración de throttle del ESC con el método estándar "sube el throttle antes de conectar". El valor de failsafe predeterminado es 1500us para todos los canales excepto Output 3, que se predetermina a 988us.

## Resolución de canal {#channel-resolution}
La salida PWM sigue sujeta a la resolución del protocolo ELRS, lo que significa que por defecto todavía solo hay 4x canales de resolución completa (CH1-CH4 de 10-bit) y 8x canales de switch (CH5-CH12). Para la mejor resolución en los canales de switch, usa `Switch Mode: Wide` y un `TLM Ratio` de `1:8` a `1:256` para resolución de canal de switch de 7-bit (128 pos). Ratios TLM más altos (1:2 y 1:4) se reducen a resolución de 6-bit (64 pos). Recuerda que los canales de switch se envían uno por paquete en modo Wide, tomando 8 paquetes para enviar los 7 canales (p. ej. modo 150Hz 1:64 = 18.657Hz de actualizaciones a CH6-CH12). AUX1/CH5 se envía en cada paquete en todos los modos de switch pero es solo de 1-bit (2-pos). Consulta [Switch Configs](https://www.expresslrs.org/software/switch-config/) para más información.

!!! hint "Modos de switch de resolución completa"
	ELRS v3 ahora soporta [modos de switch de resolución completa](https://www.expresslrs.org/software/switch-config/#full-resolution-switch-configuration-modes), los cuales proporcionan 8, 12 o 16 canales de resolución completa (10-bit) a 100Hz (900MHz y 2.4GHz) o 333Hz (solo 2.4GHz). Para receptores PWM con más de 4 canales, se recomienda que uses uno de los modos full-res para el mejor rendimiento. 

## Modos de salida soportados {#supported-output-modes}
Los receptores ELRS soportan los siguientes modos de salida PWM:

* Frecuencias de salida PWM: 50Hz, 60Hz, 100Hz, 160Hz, 333Hz, 400Hz
* Ancho de pulso normal (988-2012us - centro 1500us), ancho de pulso extendido (885-2115us - centro 1500us), y también servos de medio ancho de pulso (494-1006us - centro 750us)
* PWM de ciclo de trabajo 0-100% de 10kHz (p. ej. para manejar un FET de motor con escobillas)

Además de esto, las salidas también pueden establecerse en:

* Binario On/Off (salida de señal High/Low)
* DSHOT300 (para manejar ESCs de motor brushless; solo receptores basados en ESP32)


## Salida serie {#serial-output}
Los receptores PWM también pueden emitir cualquier [protocolo serie](https://www.expresslrs.org/software/serial-protocols/) soportado, como CRSF o SBUS. [Selecciona el protocolo de salida deseado](https://www.expresslrs.org/software/serial-protocols/#receiver-protocol-selection) usando el script Lua de ELRS, o en la pestaña Model en el WebUI del receptor. 
Los pines predeterminados usados para la salida serie varían por receptor. Si tu receptor tiene un puerto serie dedicado (p. ej. RadioMaster ER6, ER8, ER8G(V)), la salida serie será sobre este puerto. De lo contrario, [consulta la pestaña Model](https://www.expresslrs.org/software/serial-protocols/#pwm-receiver-serial-pin-selection) en el WebUI del receptor para ver qué pines pueden mapearse a Serial TX y RX (usualmente Ch2 y Ch3). 

<figure markdown>
![Salida serie de RadioMaster ER6](../assets/images/ER6-serial.png)
<figcaption>Puerto serie JST-GH en el receptor PWM RadioMaster ER6</figcaption>
</figure>

!!! warning "Mapeo de salida avanzado"
	Los usuarios avanzados pueden remapear las salidas serie, I2C y PWM a cualquier pin disponible usando la página hardware.html en el WebUI del receptor. Por favor pregunta en el [Discord de ELRS](https://discord.gg/dS6ReFY) si necesitas ayuda configurando mapeos de salida de receptor no estándar. 
