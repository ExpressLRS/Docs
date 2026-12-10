---
template: main.html
description: Guía de flasheo del módulo TX SIYI FM30 basado en STM32 mediante STLink.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Atención"
    ExpressLRS 4.x ya no es compatible con el hardware basado en STM32. Esto incluye el Happymodel PP, el ES915 Tx y Rx, los primeros NamimnoRC Flash y Voyager, y el hardware FrSky R9, SIYI e ImmersionRC.

    Los recursos de cálculo limitados de la plataforma STM32 y sus carencias de funciones (WiFi, Bluetooth, Backpacks) dieron lugar a una versión inferior de ExpressLRS que supuso una carga de mantenimiento desproporcionada para el equipo de desarrollo.

## FM30 {#fm30}

### Flasheo mediante STLink {#flashing-via-stlink}

- Target: `FM30_TX_via_STLINK`

!!! note
    La única forma de flashear la serie FM30 es mediante STLINK. Por suerte, sus pads son bastante generosos en el TX y fáciles de conectar. Este es un proceso sin vuelta atrás: no hay forma de volver al firmware de fábrica después de flashear.

<figure markdown>
![TX sin cables](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-4.JPG)
</figure>

* El módulo TX se abre quitando los cuatro tornillos en las esquinas de la carcasa con un destornillador Philips pequeño, y luego dos tornillos más para quitar la placa del circuito una vez dentro.
* Conecta cables a SWDIO, SWCLK, NRST y GND en los puntos de conexión marcados en rojo arriba en el TX. ¡Conecta 5V al pad de VCC, no al pad de 3.3V!
* Conecta el otro extremo a un programador STLINK
* Flashea usando el target `FM30_TX_via_STLINK`
* Después del procedimiento de flasheo, es seguro dejar el dispositivo STLINK conectado para probar que el firmware funciona, pero desenchufa la conexión USB antes de insertar el módulo en tu emisora para probarlo.
* Asegúrate de que tu emisora tiene el tipo de External Module establecido en CRSF. Consulta la sección general de resolución de problemas para otras formas de determinar que tu módulo está flasheado y listo para volar.

### Actualización mediante DFU {#updating-via-dfu}

- Target: `FM30_TX_via_DFU`

Actualizar el TX es mucho más fácil y puede hacerse mediante DFU sin necesitar un STLINK.

* Quita el módulo de tu emisora. ⚠️ NO enchufes el USB mientras el módulo sigue en la emisora. No hay protección para evitar que la alimentación del USB se conecte directamente a tu emisora.
* Mantén pulsado el botón etiquetado "Bind" en el FM30 TX. Enchufa el USB. Debería aparecer un dispositivo "ExpressLRS DFU bootloader" en el Device Manager de Windows. Si no, puede que necesites instalar los controladores STM32 DFU.
* Flashea usando el target `FM30_TX_via_DFU`
* Ten en cuenta que el proceso **siempre reporta un fallo**, pero esto ocurre después del flasheo, así que busca el mensaje "File downloaded successfully", no lo que viene después:
```
Download        [======================== ]  97%        46080 bytes
Download        [=========================] 100%        47340 bytes
Download done.
File downloaded successfully
Invalid DFU suffix signature
A valid DFU suffix will be required in a future dfu-util release!!!
Error during download get_status
*** [upload] Error 74
```

## FR Mini RX como TX {#fr-mini-rx-as-tx}

El RX tiene los mismos componentes RF que el TX, lo que lo convierte en un posible candidato para un módulo TX pequeño de ~200mW. El cableado al compartimento del módulo JR requiere solo 3 pines (los pines JR empiezan de arriba abajo)

Pin del módulo JR | Pin del FR Mini | Descripción
|--|--|--|
| CPPM | None | |
| Heartbeat | None | |
| VMain | VIN | Usa el pin VIN en el conector de pines (pin del medio), 3.3-3.4V. No lo conectes directamente al voltaje de la batería de la emisora: esto quemará el regulador de 3.3V incluso con 10mW de salida. Usa ya sea un convertidor boost de 3.3V (para elevar el voltaje de 1S que proporciona la emisora) o un convertidor buck de 3.3V (para bajar el voltaje de una emisora de 2S o 3S). El LDO tiene un voltaje de dropout muy pequeño, así que no hay mucha ventaja en soldar directamente a este pad de VDD en el conector de programación. Espera un consumo superior a 250mA en la práctica a 100mW. |
| GND | GND | Usa ya sea el pin GND en el conector de pines (pin más exterior) o el pad GND en el conector de programación.
| SPORT | TX2 | Usa el pad TX2 del receptor y retira la resistencia de pull-up de 4.7K. Sin retirar la resistencia, el módulo funcionará más o menos como transmisor, pero las actualizaciones de firmware a través de OpenTX fallarán con NoSync

<figure markdown>
![Cableado del FR Mini RX como TX](../../assets/images/frmini-rx-as-tx-wiring.jpg)
</figure>

### Flasheo mediante STLink {#flashing-via-stlink_1}

- Target: `FM30_RX_MINI_AS_TX_via_STLINK`

!!! note
    La única forma de flashear el FR Mini es mediante STLINK. Este es un proceso sin vuelta atrás: no hay forma de volver al firmware de fábrica después de flashear.
    
El procedimiento de flasheo es similar al del módulo TX FM30 listado arriba, pero usando estos pads del receptor. Usa el target `FM30_RX_MINI_AS_TX_via_STLINK` para el flasheo inicial.

<figure markdown>
![Pads del FR Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-12.JPG)
</figure>

### Actualización mediante UART {#updating-via-uart}

- Target: `FM30_RX_MINI_AS_TX_via_UART`

Las actualizaciones se hacen a través de la herramienta de flasheo de firmware integrada en OpenTX.

* Compila el firmware usando el Configurator y seleccionando el target `FM30_RX_MINI_AS_TX_via_UART`. El proceso de compilación generará un archivo `firmware.elrs`.
* Copia este archivo al directorio `FIRMWARE/` de la emisora en la tarjeta SD.
* Flashea el firmware al módulo usando OpenTX
* Mantén pulsado el botón MENU/SYS en la emisora para abrir el menú de sistema
* Pulsa PAGE para navegar al explorador de la tarjeta SD
* Desplázate hasta el directorio FIRMWARE y pulsa ENTER
* Encuentra `firmware.elrs` y mantén pulsada la tecla ENTER para abrir el menú contextual
* Selecciona `Flash Ext. ELRS` del menú

## Resolución de problemas de flasheo {#troubleshooting-flashing}

### <span class="custom-heading" data-id="1">No se puede conectar al dispositivo destino</span> {#unable-to-connect-to-the-target-device}

??? Note "No se puede conectar al dispositivo destino (haz clic/toca para expandir)"
    Si el flasheo falla con "Unable to connect to target device" (no "No STLINK found!") lo más probable es que tu clon de STLINK no tenga la línea RST conectada, pero puedes provocar el reinicio necesario manualmente con un poco más de esfuerzo. La razón de esto es que SIYI ha desactivado el "Software Reset" para protegerte de robar su binario de firmware.

    * Verifica tu cableado
    * Asegúrate de que la placa TX se está alimentando (los LEDs se encienden)
    * Usa el [STM32CubeProgrammer](https://www.st.com/content/st_com/en/products/development-tools/software-development-tools/stm32-software-development-tools/stm32-programmers/stm32cubeprog.html) o la [STLINK GUI](https://www.st.com/en/development-tools/stsw-link004.html) para conectarte; consulta el paso siguiente.
    * Antes de pulsar CONNECT. Cortocircuita la línea RST del TX a GND. Pulsa CONNECT y retira rápidamente el cable del pad de GND.
    * Si funciona, la GUI te dirá que la placa tiene protección de lectura y debe desactivarse. Hazlo.

### <span class="custom-heading" data-id="2">Error al ejecutar el cargador de flash</span> {#flash-loader-run-error}

??? Note "Error al ejecutar el cargador de flash (haz clic/toca para expandir)"
    Antes de que puedan flasheararse tanto el TX como el RX usando la utilidad `st-flash` que usa PlatformIO en Linux, el chip STM32 debe tener desactivada su "Readout Protection" (RDP), que SIYI estableció de fábrica para hacernos la vida más difícil. La utilidad de flasheo de Windows suele desactivarla automáticamente, pero la de Linux no. Si no desactivas la protección de lectura obtendrás este error críptico al flashear:
    ```
    2021-07-06T21:08:42 ERROR flash_loader.c: flash loader run error
    2021-07-06T21:08:42 ERROR common.c: stlink_flash_loader_run(0x8000000) failed! == -1
    stlink_fwrite_flash() == -1
    ```
    La única forma que conozco de desactivar la RDP es usar el STM32CubeProgrammer para Linux, o usar una VM/máquina con Windows para usar la GUI/CLI de ST-LINK.exe y borrar la RDP.

    <figure markdown>
    ![Pasos de STM32CubeProgrammer](../../assets/images/stm32cubesteps.png)
    </figure>

    * Haz clic en el botón "Connect" para conectarte al dispositivo ST-LINK. Probablemente obtendrás un error emergente **Error: Data read failed**. Eso es normal. Si dice que no puede conectar o que no hay dispositivo, tendrás que resolver eso primero.
    * Haz clic en el botón "OB" a la izquierda.
    * Expande la sección "Read Out Protection".
    * Selecciona RDP = "AA"
    * Haz clic en el botón "Apply" en la parte inferior.
    * Deberías recibir un mensaje que indique "Option bytes successfully programmed". Si es así, estás listo. Haz clic en "Disconnect" en la parte superior y flashea desde PlatformIO ahora. También puedes flashear directamente desde esta GUI si tienes los binarios y conoces sus direcciones de destino.

<script src="../../../assets/javascripts/admonition-enhancement.js"></script>
