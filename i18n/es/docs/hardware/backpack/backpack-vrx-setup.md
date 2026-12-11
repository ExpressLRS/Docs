---
template: main.html
description: Cómo conectar, configurar, flashear y actualizar tu VRX Backpack de Goggles de ExpressLRS.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Métodos de flasheo para el dispositivo Backpack: {#flashing-methods-for-backpack-device}

Antes de cablear tu VRX Backpack a tu módulo VRX, DEBES flashear primero el firmware de la VRX Backpack, ya sea vía WiFi o UART/FTDI.

Buenos candidatos para VRX Backpack son los receptores EP1 o EP2 de Happymodel ya que estos tienen pads de Boot en lugar de botones de Boot. El pad de Boot será reutilizado para la señal de reloj SPI desde el módulo VRX.

El firmware de VRX que flashiarás en tu dispositivo Backpack dependerá del módulo VRX al que quieras conectarlo. Si no flasheas el firmware correcto, no funcionará correctamente.

### Flasheo vía WiFi (receptores ExpressLRS basados en ESP) {#flashing-via-wifi-esp-based-expresslrs-receivers}

Enciende tu dispositivo VRX Backpack seleccionado (conecta los pads 5v y GND a cualquier fuente de alimentación de 5v). Déjalo entrar en modo de Actualización WiFi (LED parpadeando rápido) y carga la página de Actualización WiFi. En la barra de direcciones de tu navegador, añade `?force=true` para asegurar que aceptará el firmware de la VRX Backpack. La URL resultante debería leerse `http://10.0.0.1/?force=true` (si te conectaste vía Access Point) o `http://elrs_rx.local/?force=true` (si tu dispositivo se ha conectado a tu red WiFi local).

!!! note "Nota"
    El `?force=true` no es necesario para receptores basados en ESP con firmware de fábrica. Solo se requiere si has flasheado previamente el receptor y quieres reutilizarlo como una VRX Backpack.

Ve a la sección Assets del [Backpack Release](https://github.com/ExpressLRS/Backpack/releases) en GitHub, `Download` el binario adecuado para tu módulo VRX. Sube este binario al dispositivo VRX usando la página de Actualización Web. Espera (~30s) hasta que el LED en el dispositivo VRX se haya encendido de nuevo.

Como alternativa, puedes usar el ExpressLRS Configurator para crear tus binarios por ti. **Build** tu binario, con la `binding phrase` establecida (Opcional) así como SSID y Contraseña de la red doméstica (Opcional; disponible a partir de 0.2.0). Sube el binario resultante en la página de Actualización WiFi como se describe arriba.

### Flasheo vía UART/FTDI {#flashing-via-uartftdi}

!!! note "Nota"
    Este método se usa mejor para las VRX Backpacks DIY ESP01F, ya que estos dispositivos no tienen ningún firmware de fábrica. 

Conecta tu pin RX del FTDI al pad TX de tu dispositivo VRX, y el pin TX del FTDI al pad RX del dispositivo VRX; luego los pads de 5V y GND. El pad de Boot necesita ser puenteado con el pad de Ground. Conecta tu FTDI, con el dispositivo VRX conectado, en un puerto USB libre (el LED del dispositivo VRX debería iluminarse FIJO). Usando el ExpressLRS Configurator, selecciona tu módulo VRX, selecciona el método `via UART` y establece tu `binding phrase` (Opcional) y el SSID y Contraseña de la red doméstica (Opcional; disponible a partir de 0.2.0). Haz clic en **Build and Flash** y la compilación y el flasheo deberían comenzar. Si se hace bien, la barra de Success debería aparecer y tu VRX Backpack debería estar ahora lista para cablear a tu módulo VRX seleccionado.

### Flashear el TBS Fusion por primera vez {#flashing-tbs-fusion-for-the-first-time}

Necesitarás un dongle FTDI (USB to UART Bridge) para flashear el firmware de la VRX Backpack en tu módulo TBS Fusion por primera vez. También tendrás que seguir la [Guía de Unbricking del módulo WiFi](https://team-blacksheep.freshdesk.com/support/solutions/articles/4000153255-tbs-cloud-unbrick-the-wifi-module?fbclid=IwAR0LlQEbzJ0kd7iG-W6yli3Ng90PlYGFLlkun7lFB5pcNIfGGNFvYFUuY5Q) de TBS Fusion pero en lugar de subir el archivo de Firmware WiFi de TBS, subirás el Firmware de la VRX Backpack que el ExpressLRS Configurator compiló desde **Build**.

Cualquier actualización de firmware posterior puede hacerse vía WiFi.

## A partir de 0.2.0, también puedes actualizar vía tu Home WiFi {#starting-with-020-you-can-also-update-via-your-home-wifi}

Con tu SSID y Contraseña de la red doméstica establecidos, cuando actives el modo WiFi vía el script Lua (`WiFi Connectivity` -> `Enabled VRX WiFi`), la Backpack intentará conectarse a tu red WiFi doméstica. Una vez conectada, puedes acceder a la página de Actualización Web vía http://elrs_vrx.local/ y subir tu firmware allí.

El ExpressLRS Configurator también detectará el dispositivo después de que haya sido conectado. Estará listado en la sección "Device List", y puedes pulsar `SELECT`, para que el target correcto sea seleccionado automáticamente para el **Build**.

Como alternativa, también puedes **Build and Flash** vía el Configurator a través de WiFi sin tener que acceder a la página de Actualización Web (igual que cualquier receptor ExpressLRS basado en ESP).

## Configuración del módulo VRX antes de cablearlo todo {#vrx-module-setup-before-wiring-it-all-up}

**IMPORTANTE:** Necesitarás establecer tu módulo VRX a la banda y canal más alto al que puede llegar, usualmente Race 8 (5917MHz) antes de cablear cualquier VRX Backpack. Esto es para asegurar que la VRX Backpack sepa "dónde está" en los canales seleccionables.

## Conectando la VRX Backpack a tu módulo VRX {#connecting-the-vrx-backpack-to-your-vrx-module}

Los módulos VRX actualmente soportados incluyen:

* ImmersionRC Rapidfire  
* SkyZone SteadyView
* Módulo RX5808 genérico
* Módulo FENIX
* Módulo Shark Byte RX5.1 HDZero

Las VRX Backpacks se comunican con estos módulos vía SPI, y requieren 3 líneas de señal: `CLK`, `DATA`, `CS`. Adicionalmente, dependiendo de tu VRX Backpack, necesitarán o `5v` (Receptor ExpressLRS basado en ESP) o `3.3v` (módulo ESP01F) y por supuesto la línea `GND`.

<figure markdown>
![backpack EP](../../assets/images/backpackEP.png)
</figure>

<figure markdown>
![Cableado](https://github.com/ExpressLRS/Backpack/raw/master/img/ep1-install-rapidfire/EP1-wired-boot0.JPG)
</figure>

Para el módulo ESP01F, tendrás que conseguir un regulador de voltaje como un `AMS1117` (Regulador de voltaje de caída baja de 1A) que bajará el voltaje de 5V desde el módulo VRX al `3.3v` necesario.

<figure markdown>
![Cableado ESP01f](https://github.com/ExpressLRS/Backpack/raw/master/img/esp-wiring-diagram.jpg)
</figure>

<figure markdown>
![Todo cableado](https://github.com/ExpressLRS/Backpack/raw/master/img/heat-shrink.jpg)
</figure>

### Conexión de la Backpack Rapidfire {#rapidfire-backpack-connection}

Sigue la guía de cableado abajo para el módulo Rapidfire. Asegúrate de que el módulo VRX está establecido en R8 (5917) para que esto funcione correctamente.

<figure markdown>
![Rapidfire Connection](https://github.com/ExpressLRS/Backpack/raw/master/img/rf-wiring0diagram.jpg)
</figure>

<figure markdown>
![Rapidfire Backpack](https://github.com/ExpressLRS/Backpack/raw/master/img/esp-on-rf.jpg)
</figure>

La VRX Backpack encaja ajustadamente en la bahía de módulo. No se necesita más modding.

<figure markdown>
![Rapidfire in Bay](https://github.com/ExpressLRS/Backpack/raw/master/img/installed.jpg)
</figure>

<figure markdown>
![Rapidfire Covered](https://github.com/ExpressLRS/Backpack/raw/master/img/front-cover.jpg)
</figure>

### Conexión de la Backpack SteadyView {#steadyview-backpack-connection}

Necesitarás desoldar 3 pines del módulo, o cortarlos. 

Sigue el cableado mostrado en la imagen abajo:

<figure markdown>
![Cableado Steadyview](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Wiring.jpg)
</figure>

* El cable azul es el pin CLK (Pin 1; conectado al pad de Boot, si usas un receptor ExpressLRS).
* El cable verde es el pin DATA (Pin 2; conectado al pad RX, si usas un receptor ExpressLRS).
* El cable amarillo es el pin CS (Pin 3; conectado al pad TX, si usas un receptor ExpressLRS).

Los cables de alimentación están conectados de la siguiente manera:

* El cable negro es GND y está conectado al Pin 7 del módulo VRX.
* El cable rojo es la alimentación de 5V y está conectado al último pin del módulo (Pin 9).

<figure markdown>
![Ordenándolo todo](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Assembled.jpg)
</figure>

<figure markdown>
![Cubierto](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Lid-On.jpg)
</figure>

### Conexión del módulo Shark Byte RX5.1 HDZero {#shark-byte-rx51-hdzero-module-connection}

El VRX tiene una UART fácilmente accesible en la placa principal, a la que se accede removiendo los 4 tornillos que aseguran la placa trasera.
Usa el montaje de los goggles para tirar de la placa trasera de la carcasa.

Solda tu backpack VRX como se muestra abajo:

<figure markdown>
![Diagrama de cableado RX5.1 - GND-GND, TX-RX, RX-TX, 5V desde el borde interior del regulador de voltaje "N"](../../assets/images/RX5.1-Backpack-wiring.jpg)
</figure>

Es improbable que puedas cerrar la placa trasera con el módulo de la backpack entre la placa y la placa principal. Hay dos soluciones:

* Enruta los cables hacia fuera por las rejillas de ventilación y móntalos externamente
* Monta la backpack en el parche frontal, enrutando los cables a través del montaje de los goggles como se muestra abajo:

<figure markdown>
![Módulo Backpack RX5.1 ubicado detrás de los parches frontales](../../assets/images/RX5.1-Backpack-patch-mounting.jpg)
</figure>

### Conexión RX5808 genérica {#generic-rx5808-connection}

Asegúrate de que tu RX5808 está funcionando en modo SPI. Luego cablealo como se muestra abajo:
<figure markdown>
![Cableado RX5808 genérico](../../assets/images/GenericRX5808.jpg)
</figure>

## ¿Cómo comprobar que has actualizado el firmware de la VRX Backpack? {#how-to-check-you-have-updated-the-vrx-backpack-firmware}

Navega a la carpeta `WiFi Connectivity` del script Lua de ExpressLRS v3 y selecciona `Enable VRX WiFi`.
El LED comenzará a parpadear rápidamente.
Busca Access Points y **ExpressLRS VRX Backpack** debería aparecer. Conéctate a él y apunta tu navegador a http://10.0.0.1/.

Si has establecido tu SSID y Contraseña de la red doméstica, apunta tu navegador a http://elrs_vrx.local/.

El banner principal te mostrará qué tipo de dispositivo es y la versión de firmware que está flasheada en él.

## Configura tu TX Backpack {#setup-your-tx-backpack}

Procede a la sección de [Configuración de TX Backpack](backpack-tx-setup.md) para configurar tu TX Backpack.

## Funcionamiento {#operation}

La sección de [Uso de la Backpack](esp-backpack.md#backpack-usage) proporciona más detalles sobre la Operación de la Backpack de ExpressLRS, incluyendo Vinculación, códigos de estado del LED, y más.
