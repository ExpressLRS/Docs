---
template: main.html
description: ¡Configura tus dispositivos ExpressLRS como consideres oportuno! Personaliza tus receptores y módulos de emisión según tus necesidades con las opciones de firmware.
---

![Banner de configuración](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

Esta página pretende explicar solo las opciones clave del ExpressLRS Configurator que puedes necesitar para tu configuración inicial. Para una descripción completa de **todas** las opciones disponibles, consulta la [página de User Defines](../software/user-defines.md).

Algunas de estas opciones están presentes tanto en los targets TX como RX. Es importante que estas opciones coincidan entre el módulo TX y el receptor para que puedan hacer binding. `team2400` y `team900` también comparten algunas opciones, y hay opciones únicas de cada banda de frecuencia. A continuación se muestran las opciones comunes disponibles en los TX `team2400` y `team900`, respectivamente.

<figure markdown>
![Opciones TX 2400](../assets/images/ConfigurationOptions2400tx.png)
</figure>

<figure markdown>
![Opciones TX 900](../assets/images/ConfigurationOptions900tx.png)
</figure>

## Dominios regulatorios {#regulatory-domains}
```
Regulatory_Domain_AU_915
Regulatory_Domain_EU_868
Regulatory_Domain_IN_866
Regulatory_Domain_FCC_915

Regulatory_Domain_ISM_2400
Regulatory_Domain_EU_CE_2400
```
Esta es relativamente simple: activa el dominio regulatorio en el que te encuentres para seleccionar el rango de frecuencias que se usará.

¡Los dominios regulatorios de la UE ya son compatibles con LBT!

## Binding Phrase {#binding-phrase}

Introducir una binding phrase te permite saltarte el paso de binding con tus receptores: querrás tenerla bien configurada. Cualquier transmisor que use la misma binding phrase se conectará a cualquier receptor con la misma binding phrase, así que sé original. Limítate a frases alfanuméricas conforme al alfabeto latino. Los receptores flasheados con compilaciones de firmware que no tengan la binding phrase activada requerirán binding con el [método de binding](binding.md) tradicional.

## Opciones de red {#network-options}

```
HOME_WIFI_SSID
HOME_WIFI_PASSWORD
```
Configúralas para que el modo «WiFi Update» intente conectarse a una red WiFi existente con estas credenciales. Configúralas con los ajustes WiFi del lugar donde vas a flashear tu firmware, para ahorrarte el paso de cambiar de red WiFi en tu ordenador o teléfono durante el proceso de flasheo. Si el dispositivo no puede conectarse a esta red, creará su propia red.

## Otras opciones {#other-options}

```
UNLOCK_HIGHER_POWER 
```
Permite una potencia de salida superior en dispositivos que la admiten, aunque podría fundirse por intentarlo. No la actives sin actualizar antes tu sistema de refrigeración o sin verificar que el dispositivo no se sobrecalienta al funcionar con la potencia elegida.

```
UART_INVERTED
```
Esto **solo funciona** con TX basados en ESP32. **Casi todas las radios** requieren `UART_INVERTED` activado, como la FrSky QX7, la TBS Tango 2 y la RadioMaster TX16S. Para T8SG V2 o firmware Deviation, desactiva este ajuste.

## Opciones solo de receptor {#receiver-only-options}

<figure markdown>
![Opciones RX 2400](../assets/images/ConfigurationOptions2400rx.png)
</figure>

<figure markdown>
![Opciones RX 900](../assets/images/ConfigurationOptions900rx.png)
</figure>

!!! attention "Nota"
    La configuración de los receptores debe coincidir con la del módulo TX para que se produzca el Sync/Binding entre los dispositivos.

La mayoría de las opciones listadas arriba para los módulos TX también se aplican a los receptores. Las siguientes son opciones específicas de receptores que puedes necesitar.

### Inversión de salida {#output-inverting}

```
RCVR_INVERT_TX
```
Si usas un controlador de vuelo que **solo** tiene un pad RXI / SBUS (RX invertido), activa esta opción para invertir la salida CRSF del receptor y poder usar ese pad. Esto no convierte la salida a SBUS: es CRSF invertido, por lo que CRSF debe seguir siendo el protocolo de receptor seleccionado en el software del controlador de vuelo. Solo receptores basados en ESP.

```
USE_R9MM_R9MINI_SBUS
```
Solo en el R9MM/R9Mini, esto cambia el pin usado para emitir CRSF del receptor: de los dos pines laterales (A9 y A10) al pin etiquetado «SBUS» en el RX, que está invertido. Igual que con `RCVR_INVERT_TX`, esto no convierte la salida al protocolo SBUS, por lo que CRSF debe seguir siendo el protocolo de receptor seleccionado en el software del controlador de vuelo.

## ¿Debo activarlas o desactivarlas? {#should-i-turn-these-offon}

```
NO_SYNC_ON_ARM
```
Los Sync packets son un paquete cada 5 segundos cuando está armado. Déjalo desactivado a menos que tengas el telemetry ratio en Off, porque no podrás reconectar después de un failsafe estando armado si esto está activado.

```
LOCK_ON_FIRST_CONNECTION
```
Mantiene el receptor en el último packet rate en el que estaba si entra en failsafe, en lugar de probar todos los packet rates para reconectar. Debe dejarse activado.

## Lista completa {#full-list}

Para obtener una lista completa de User Defines, ve a la [página de User Defines](../software/user-defines.md).

**¡Listo! Es hora de flashear el firmware en tu transmisor**
