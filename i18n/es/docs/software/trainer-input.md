---
template: main.html
description: Recibir datos de canales desde fuentes externas.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Resumen {#overview}

La backpack TX de ExpressLRS tiene la habilidad de recibir datos de canales desde fuentes/backpacks externas, p. ej. la backpack HDZero VRX.
Estos datos de canales pueden ser enviados de vuelta a EdgeTX como entradas de trainer, que pueden luego mezclarse en canales de salida o pueden configurarse
para sobrescribir directamente canales antes de que sean enviados a un receptor.

## Requisitos {#requirements}

- ExpressLRS V4 (mínimo)
- TX Backpack 1.5.2 o posterior
- EdgeTX 2.11 o posterior

## Configuración del mando {#handset-setup}

En el script Lua de ExpressLRS, ve a seleccionar la entrada de menú "> Backpack"

![Entrada de menú Backpack](../assets/screenshots/backpack-menu.png)

Asegúrate de que la Backpack está encendida

![Backpack activada](../assets/screenshots/backpack-on.png)


Desplázate hasta "HT Enable" y establece esto en "On"

![HT Enable](../assets/screenshots/ht-enable.png)

### Salida directa de canal {#direct-channel-output}

Como se mencionó arriba, ExpressLRS puede sobrescribir directamente los canales que se están enviando al receptor.
Para lograr esto, establece el "HT Start Channel" en un valor desde "Aux1" hasta "Aux10".

![HT Start Aux6](../assets/screenshots/ht-aux6.png)

Como ejemplo, si eliges AUX6 entonces las sobrescrituras de canal serán los canales 10 hacia arriba, dependiendo
del número de canales enviados vía la backpack. Las gafas HDZero emiten 3 canales para un head tracker
Pan/Tilt/Roll, así que si "Aux6" está seleccionado para el "HT Start Channel", los canales 10, 11 y 12 serán sobrescritos cuando
se envían al receptor.

!!! note "NOTA"
    Es importante recordar que también debes seleccionar una tasa de paquetes y un modo de switch que realmente envíen todos los
    canales que necesitas al receptor. p. ej. si estás seleccionando "Aux6" entonces necesitarás estar usando modos de canal 12ch o 16/2.
    channel modes.

### Entrada de trainer de EdgeTX {#edgetx-trainer-input}

Para pasar la información de canales desde la backpack de vuelta a EdgeTX como datos del puerto de trainer, establece el "HT Start Channel" en
"EdgeTX" como en la captura de pantalla de abajo.

![HT Start EdgeTX](../assets/screenshots/ht-edgetx.png)

Para hacer que los datos de canal del trainer estén disponibles en EdgeTX para usarlos en mezclas, ve a "Model Setup" y selecciona "Trainer" y establece
el Mode como "Master/CRSF".

![Trainer](../assets/screenshots/trainer.png)
![Master CRSF](../assets/screenshots/master-crsf.png)

Una vez hecho esto, puedes ir a la pestaña Mixes y establecer la fuente como una entrada de trainer, como TR1, TR2, etc.

![Mixes](../assets/screenshots/mixes.png)

Con todo esto configurado, el canal 1 que llega a través de la backpack debería estar mapeado al canal 10 en el receptor.

!!! note "NOTA"
    Nuevamente, es importante recordar que también debes seleccionar una tasa de paquetes y un modo de switch que realmente envíen
    todos los canales que necesitas al receptor. p. ej. si estás mapeando TR1 al canal, TR2 al canal 11, etc., entonces
    necesitarás estar usando modos de canal 12ch o 16/2.

## Uso de ejemplo {#example-usage}

### Head-tracking de las gafas HDZero {#hdzero-goggle-head-tracking}

Esto aplica a las HDZero Goggle, HDZero Goggle 2 y HDZero BoxPro+ (no al BoxPro ya que no tiene la backpack)

- Asegúrate de que la backpack de las gafas está actualizada con la última versión del firmware de la backpack HDZero VRX
  ![Backpack On](../assets/screenshots/hdzero-backpack-version.png)
- En el sistema de menús de las gafas, ve a la sección "ELRS" y asegúrate de que la Backpack está "On"
  ![Mixes](../assets/screenshots/hdzero-backpack-on.png)
- En el menú "Head Tracker" asegúrate de que "Tracking" está establecido en "On"
  ![Mixes](../assets/screenshots/hdzero-headtracker-on.png)

Eso debería ser todo lo requerido para obtener head-tracking con las gafas HDZero.

### Pedal de boost {#boost-pedal}

Un pedal inalámbrico fácil de construir que puede enviar un único canal alto/bajo a través de la backpack de ExpressLRS.
Esto se usa para las funciones de carrera RPM BOOST de Street League y Underground Drone League, o un disparador de
armas de combate de Velocidrone.

Para más detalles, consulta el PR de la backpack https://github.com/ExpressLRS/Backpack/pull/201.
