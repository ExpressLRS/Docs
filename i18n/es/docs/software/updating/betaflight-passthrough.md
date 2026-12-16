---
template: main.html
description: Actualizar receptores ExpressLRS vía passthrough serie de Betaflight.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Instrucciones generales {#general-instructions}

Una vez que hayas flasheado ELRS en tus receptores, pueden ser convenientemente actualizados usando la función passthrough de Betaflight (y FW de FC similar). Este es un proceso relativamente simple.
  
1. Abre VS Code o el configurador y prepárate para compilar y subir.  
2. Enchufa tu FC a tu ordenador, pero NO te conectes al configurador de betaflight.  
3. Selecciona `env:YOUR_RX_via_Betaflight_Passthrough` y pulsa upload.  
4. ¡Eso es todo!

## Instrucciones específicas para ESP {#esp-specific-instructions}

Desde 1.0.0, los receptores ESP pueden actualizarse vía passthrough sin usar el botón de boot siempre que el firmware no esté corrupto. Si no consigues que funcione, puede que tu firmware esté corrupto, en cuyo caso necesitarás desactivar temporalmente la función de telemetría en betaflight. Si sigue sin funcionar, puede que el bootloader esté fastidiado y los pasos siguientes deberían funcionar.

1. Abre VS Code o el configurador y prepárate para compilar y subir.  
2. Enchufa tu FC a tu ordenador, pero NO te conectes al configurador de betaflight y NO alimentes el RX. Si tu RX se alimenta desde USB, desoldar el cable de alimentación para que puedas alimentarlo manualmente de forma independiente al controlador de vuelo.  
3. Mantén pulsado el botón de boot del RX o puentea el jumper de boot.  
4. Selecciona `env:YOUR_RX_via_Betaflight_Passthrough` y pulsa upload.  
5. Espera a que la línea de comandos muestre `.....-----`.  
6. Conecta una batería o de otra forma alimenta el RX.

## Resolución de problemas {#troubleshooting}

- Si falla el flasheo (puede mostrar un mensaje de éxito pero tienen errores que aparecen por encima de la salida final de éxito), comprueba si está flasheando el COM correcto. A veces un adaptador ethernet en tu placa base poblará un puerto COM, lo cual confundirá al script e intentará flashear a ese COM. 
   
      - La solución que podría funcionar sería editar manualmente los archivos `UARTUpload.py` y `BetaflightinitPassthrough.py` en `src/python`.
      - Otra solución posible podría ser [cambiar el COM a un número más alto](http://www.co2meters.com/Documentation/AppNotes/AN134-Change-COM-Ports.pdf) para los COM innecesarios 

- A veces se debe usar el jumper o botón de boot mientras se alimenta el receptor.

## Instrucciones para ArduPilot (contribución de la comunidad, sin probar) {#ardupilot-instructions-community-contribution-untested}

- Conecta el autopiloto a un PC usando un cable USB y conéctate con una Ground Station (p. ej. Mission Planner, QGC, etc).
- Establece `SERIAL_PASSTIMO` a una duración (en segundos) que te dé tiempo suficiente para conectarte con el software de configuración del sensor. 30 a 60 segundos es una buena elección
- Establece `SERIAL_PASS2` al número del puerto serie conectado al sensor. P. ej. "2" si el sensor está conectado a Telem2/Serial2.
- Asegúrate de establecer la tasa de baud de cada puerto adecuadamente usando el parámetro `SERIALx_BAUD`. Las tasas pueden ser diferentes para cada puerto. ArduPilot hará el buffering.
- Pulsa el botón "Disconnect" en la ground station pero deja el cable USB del PC al autopiloto conectado.
- Abre el software de configuración del sensor y conéctate al puerto COM del autopiloto. Si todo va bien, el software de configuración debería funcionar como cuando el PC está conectado directamente al sensor
- Si la configuración no logra conectarse, hay algunas cosas que probar:
- Algunos software de configuración no permitirán conectarse al puerto COM del autopiloto por defecto, pero pueden tener una opción para mostrar todos los puertos COM disponibles
- Si no se reciben mensajes serie del PC, el tiempo de espera expirará y SERIAL_PASS2 volverá a -1

   También puedes consultar la [documentación oficial de ArduPilot](https://ardupilot.org/plane/docs/common-serial-passthrough.html) sobre passthrough serie.
