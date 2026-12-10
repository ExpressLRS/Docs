---
template: main.html
description: ExpressLRS Gemini es un sistema de canal doble de 2.4GHz y/o 900MHz.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## ¿Qué es Gemini? {#what-is-gemini}

Gemini es un modo de transmisión de canal doble de 2.4GHz y/o 900MHz (y potencialmente otras frecuencias de banda baja) que aprovecha el hardware de verdadera diversidad para maximizar el LQ.

Hay Gemini de banda única; que usa hardware de diversidad para transmitir en múltiples canales dentro de la misma banda (2.4GHz o 900MHz), y también hay Gemini Xrossband (Crossband; es decir, banda doble) que es capaz de transmitir en ambas bandas de 2.4GHz y 900MHz simultáneamente usando dos transceptores LR1121.

En el modo Gemini de banda única, un módulo TX transmite simultáneamente un paquete en dos frecuencias separadas 40MHz para usuarios de 2.4GHz y ~10MHz para usuarios de 900MHz. La separación de paquetes usada es la mitad del dominio de frecuencia seleccionado y variará un poco.

En el modo GemX de banda doble (p. ej. X150 o X100 Full Res), un módulo TX transmite un paquete en SubGHz (900MHz) vía la Antena 1 y en 2.4GHz vía la Antena 2. 

Se usa un receptor de verdadera diversidad para recibir ambos paquetes simultáneamente.

Transmitir en 2 frecuencias separadas proporciona mejor evitación y/o mitigación de interferencias, de manera similar a como DVDA lo hace enviando paquetes de repetición secuencialmente en diferentes frecuencias. Esto significa que el receptor tiene una mayor probabilidad de recibir el paquete. Esto resulta en un LQ mucho más alto y estable.

## Configuración {#setup}

**Vía Lua, establece tus modos de antena del TX Y del RX en Gemini.**

Usa [Model Config Matching](model-config-match.md) para establecer el modo de antena correcto basado en el modelo activo en la radio.
p. ej. usa el Modelo 5 para receptores de antena única, el Modelo 6 para receptores capaces de Gemini.

## Video introductorio y pruebas {#introductory-video-and-testing}

<figure markdown>
<iframe width="640" height="390" src="https://www.youtube.com/embed/VcC50cX3a7E?si=qao7AO_M5Ykbn2jI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</figure>

## ¿Qué tal usar Gemini con DVDA? {#what-about-using-gemini-with-dvda}

Gemini duplica la redundancia de los modos DVDA. Por ejemplo, D500 envía 2 paquetes de repetición en 2 frecuencias diferentes. Al usar D500 con un TX Gemini ahora tendrás 4 paquetes enviados a través de 4 frecuencias diferentes.

Al usar D250, que envía 4 paquetes de repetición a través de 3 frecuencias. Con Gemini ahora tendrás 8 paquetes de repetición a través de 6 frecuencias diferentes.

## ¿Cuáles son los beneficios? {#what-are-the-benefits}

### Pilotos de freestyle {#freestylers}

¿Vuelas en entornos urbanos con mucho ruido RF? Gemini ayudará a esquivar la interferencia y mantener un enlace fuerte.

### Pilotos de carrera {#racers}

Volar en eventos con 6 a 8 pilotos en pista, más quién sabe cuántos mandos dejados encendidos en los pits, puede hacer que tu preciado enlace reciba un golpe. Gemini es una elección obvia para estos entornos cuando cada paquete cuenta.

### Amantes de la telemetría {#lovers-of-telemetry}

Un TX Gemini tiene la ventaja de no solo enviar paquetes simultáneos, sino también recibir paquetes simultáneos. O cuando se usa en modo de antena única (o modo switch), ambas antenas escucharán el mismo paquete TLM, de la misma manera que un RX de diversidad escucha paquetes RC. Así que tu enlace TLM se vuelve más fuerte con menos paquetes perdidos, incluso cuando no se usa en modo Gemini y con receptores de antena única.

### Usuarios de AirPort y MAVLink {#airport-and-mavlink-users}

Para enlaces de datos, un solo paquete perdido puede significar más de 1 paquete perdido. Si se pierde un solo paquete, esto significa que el resto de los datos que se recibieron para ese paquete MAVLink ahora está desperdiciado. Dado que el paquete MAVLink puede haber sido dividido a través de múltiples paquetes OTA y no estará completo. El solo paquete perdido puede convertirse en 10 paquetes perdidos. ¡Gemini ayudará a asegurarse de que obtienes la tasa de paquetes MAVLink más alta posible!

## ¿Aumentará Gemini mi alcance? {#will-gemini-increase-my-range}

No. La sensibilidad de paquete permanece igual para el modo RF (o tasa de paquetes) usado. Gemini ayudará a mantener un LQ más alto hasta el punto de failsafe. Sin embargo, el failsafe seguirá ocurriendo aproximadamente a la misma distancia, p. ej. la luna.

## Comparación con otros modos de antena {#comparison-with-other-antenna-modes}

<figure markdown>
![Información de Gemini](../assets/images/gemini-sunjun.png)
</figure>

## Gemini Xrossband {#gemini-xrossband}

Gemini Xrossband o GemX es capaz de transmitir en ambas bandas de 2.4GHz y 900MHz simultáneamente. Está disponible en dispositivos ExpressLRS con 2 chipsets RF LR1121. En los modos X (X100 Full Res o X150), un circuito RF (típicamente designado como Antena 1) opera en SubGHz (principalmente 900MHz) y el otro (típicamente designado como Antena 2) opera en 2.4GHz. En los modos X, la opción Antenna Mode se bloqueará en `Gemini` ya que necesitas que ambas rutas RF estén funcionando simultáneamente. 

Se requerirá un receptor capaz de GemX para este modo, y cualquier receptor de banda única no conseguirá una sincronización.

## ¿Hay conmutación de antenas con Gemini? ¿Puede la Antena 1 del receptor hablar con la Antena 2 del TX si están en la misma polarización durante un vuelo? {#is-there-antenna-switching-with-gemini-can-antenna-1-of-receiver-talk-with-antenna-2-of-tx-if-they-are-in-the-same-polarization-during-a-flight}

Sí, hay conmutación de antenas.

## ¿Qué pasa si uso un TX Gemini, en modo Gemini, con un receptor de antena única? {#what-happens-if-i-use-a-gemini-tx-in-gemini-mode-with-a-single-antenna-receiver}

El TX Gemini funcionará como está diseñado, en modo Gemini. El receptor solo recibirá la señal del TX con el que se ha sincronizado. El otro TX seguirá transmitiendo inútilmente en la otra frecuencia.

En ExpressLRS 4.0, esto es gestionado automáticamente por el módulo TX, cambiando el modo dependiendo del receptor en sincronía.

## ¿Qué pasa si uso un TX Gemini, en modo Gemini, con receptores de diversidad no capaces de Gemini? {#what-happens-if-i-use-a-gemini-tx-in-gemini-mode-with-gemini-incapable-diversity-receivers}

Como arriba, con las antenas del receptor consiguiendo sincronización solo de un TX. Recomendamos establecer el TX en modos no-Gemini.

## ¿Cómo se comporta un RX Gemini cuando se empareja con un TX no-Gemini? {#how-does-a-gemini-rx-behave-when-paired-with-a-non-gemini-tx}

El receptor seguirá escuchando en ambas antenas, pero solo conseguirá sincronización en una. Ambos RX enviarán telemetría, pero solo una de ellas será usada.
