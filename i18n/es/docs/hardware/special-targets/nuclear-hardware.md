---
template: main.html
description: El Nuclear RX - un receptor DIY de 2.4GHz ultra compacto con montaje 20x20.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

## Nuclear RX {#nuclear-rx}
### Resumen {#overview}

El Nuclear RX está diseñado para ser tan pequeño como sea posible, usando el mismo target de software que el DIY Nano RX, y ensamblado por JLCPCB. Usa la banda de 2400MHz y el firmware ExpressLRS.

### Funciones {#features}
 
- Montaje de stack 20x20 con pestañas troqueladas (se pueden separar según necesidad) para aplicaciones compactas  
- [Antena SMD](../smd-antenna.md)
- [Actualización WiFi](../../software/updating/wifi-updating.md)
- Hasta tasa de paquetes de 500Hz  

<figure markdown>
![RX nuclear](../../assets/images/IMG_0665.jpg){ width=50% class="center-img" }
</figure>

Cuando recibas tu Nuclear RX, probablemente estará en el firmware del último release. Seguramente tendrás que actualizarlo para que funcione con tu TX. Para actualizar, sigue los pasos en la página de [actualización WiFi](../../software/updating/wifi-updating.md). Como alternativa, puedes usar [betaflight passthrough](../../software/updating/betaflight-passthrough.md) que debería funcionar, pero el jumper de boot debe ser puenteado mientras se aplica alimentación al RX.

Al construir, usa uno de los targets `DIY_2400_RX_ESP8285_SX1280_via_X`. Para usar `via_wifi`, pon tu RX en modo de vinculación, conecta tu computadora al WiFi del RX, y dale a upload.

| LED | Estado |
| --- | ------ |
| Parpadeando lentamente | Esperando conexión  |
| Doble parpadeo rápido | Modo de vinculación  |
| Parpadeo súper rápido | Modo de actualización WiFi  |
| Fijo encendido | Conectado  |

Si por alguna razón el RX necesita estar en modo boot, puentea los jumpers como se muestra aquí:

<figure markdown>
![pads de boot](../../assets/images/Capture.png){ width="50%" class="center-img" }
</figure>

## Nuclear TX {#nuclear-tx}
### Resumen {#overview_1}

El Nuclear TX está diseñado para tener el mismo tamaño que un módulo FrSky slim y usar el mismo target de software que el DIY Slim TX. Usa la banda de 2400MHz y el firmware ExpressLRS. También hay una carcasa que encaja en una bahía de módulo JR de tamaño completo con la misma PCB.

### Antes del vuelo {#before-flight}

Si pediste un Nuclear TX que no estaba completamente ensamblado, estos pasos deberían ayudarte a terminarlo.

#### Imprime una carcasa {#print-a-case}

La versión más reciente de los archivos STL del Nuclear TX se puede encontrar [aquí](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim/stl). Imprime las piezas en la orientación en la imagen y usa soporte. El soporte de árbol en Cura funciona genial. Ten en cuenta que el PLA puede derretirse si se deja en un coche caliente o bajo luz solar directa.  

<figure markdown>
![Carcasa del NuclearTX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/printlayout.png){ width=50% }
</figure>

#### Ensambla {#assemble}

Júntalo como se ve abajo. Solda los cables al pin header en el orden de la imagen, y luego deslízalo desde fuera. El header debería presionarse con un poco de fuerza. Añade algo de pegamento en el interior para evitar que se deslice hacia fuera cuando lo retires de tu radio. Pon el pigtail SMA en el agujero en la parte superior y atorníllalo. Usa una llave para asegurarte de que no se afloja cuando atornillas tu antena. Enchufa el U.FL al módulo y enrótalo por debajo, y hazlo subir alrededor del lateral.  

<figure markdown>
![Ensamblaje del NuclearTX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/exploded.jpg){ width=50% }
</figure>

#### Sube el firmware {#upload-firmware}

Cuando recibas tu Nuclear RX, probablemente estará en el firmware del último release. Seguramente tendrás que actualizarlo para que funcione con el RX que tengas. Para actualizar, sigue los pasos en la página de [actualización WiFi](../../software/updating/wifi-updating.md). Si tu módulo transmisor llega a quedar brickiado por una subida mala, conéctalo con un adaptador serie como se muestra aquí. **ASEGÚRATE DE QUE EL ADAPTADOR ESTÁ ESTABLECIDO EN 3.3V; ¡5V MATARÁ EL MÓDULO!** Usa pinzas o soldadura para puentear el jumper de boot mientras enciendes el módulo para ponerlo en modo boot. Usa el target `DIY_2400_TX_ESP32_SX1280_E28_via_UART`.  

<figure markdown>
![Subida de firmware del NuclearTX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/ftdi.png){ width=50% }
</figure>

!!! note "Nota"
    La versión de las placas con el layout de 6 pads para programación tiene el TX y el RX nombrados al revés. El orden real de los pines es TX, RX, 3V3, GND, GND.
