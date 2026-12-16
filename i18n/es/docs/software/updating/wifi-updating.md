---
template: main.html
description: Actualizar dispositivos ExpressLRS sobre WiFi usando los métodos hotspot, red doméstica o auto-actualización.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Métodos de flasheo {#flashing-methods}

**Con el lanzamiento de la v2.0.0, habrá un total de 3 métodos diferentes para flashear tus dispositivos vía WiFi**

### Método 1: Hotspot {#method-1-hotspot}

**Build** tu archivo de firmware, ya sea vía el ExpressLRS Configurator o PlatformIO. El ExpressLRS Configurator abrirá una carpeta para ti donde se creó el archivo de firmware correcto y debería llamarse como `<target name>-<version>.bin` (p. ej. para el Happymodel ES24TX, el archivo será `HappyModel_ES24TX_2400_TX-2.0.0.bin`). Mientras tanto, PlatformIO debería crear el archivo dentro de la carpeta `\src\.pio\build\<target name>\`.

Pon tu dispositivo en modo WiFi Updating. Para los módulos TX, esto se logra usando el Script Lua de ExpressLRS. Selecciona `WiFi Connectivity` seguido de `Enable WiFi` en el script y debería entrar en modo WiFi. Para los receptores, alimenta el receptor y espera hasta que haya transcurrido el tiempo de `AUTO_WIFI_ON_INTERVAL` o mantén pulsado el botón de boot durante 5 segundos (sigue manteniéndolo más allá del 'modo de vinculación' a los 1.5 segundos). Una vez que el receptor ha entrado en modo WiFi, el LED del receptor parpadeará rápido (LED de un solo color) o pulsará verde/amarillo (LED RGB). Ten en cuenta que en algunos receptores, el botón de boot está ausente o tiene un propósito diferente después de que el receptor ha arrancado. Consulta el manual de usuario del receptor.

Conéctate al hotspot que el dispositivo ha creado. Para los módulos TX, este hotspot debería aparecer como **ExpressLRS TX** mientras que para los receptores, el hotspot tendrá un nombre como **ExpressLRS RX**. Tienen la misma contraseña: `expresslrs`. 

??? Warning "Actualización en teléfonos (haz clic/toca para expandir)"
    Si tu ordenador no tiene Wi-Fi, también puedes usar un smartphone con Wi-Fi. La mayoría de los teléfonos muestran una notificación tras una conexión exitosa. Esto se debe a que el teléfono no reconoce una conexión a Internet. Se recomienda confirmar esta notificación, porque si no el teléfono podría desconectarse de nuevo.

    En iOS, la página de WiFi Update puede abrirse inmediatamente. Puedes cerrarla vía el botón "Cancel" en la parte superior derecha y elegir "Use without internet"

    <figure markdown>
    ![Confirmación de iOS](../../assets/images/WifiHotspotIosAcknowledge.jpg)
    </figure>

    En Android, puede que veas una notificación. Haz clic en la notificación para abrir la página de WiFi Update y luego pulsa los tres puntos en la parte superior derecha y elige "Use this network as is".
    
    <figure markdown>
    ![Confirmación de Android](../../assets/images/WifiHotspotAndroidAcknowledge.jpg)
    </figure>

    Ahora continúa con la guía de abajo.

!!! Note
    Los receptores, debido a sus tamaños respectivos, no tienen antenas WiFi robustas y tendrás que acercarlos al dispositivo desde el que te estás conectando. La ventana que se abre se puede cerrar fácilmente.

<figure markdown>
![ExpressLRS RX Hotspot](../../assets/images/WifiHotspot.png)
</figure>

<figure markdown>
![ExpressLRS TX Hotspot](../../assets/images/WifiHotspotTX.png)
</figure>

Navega con tu navegador a `http://10.0.0.1/` y la página de WiFi Update debería aparecer.

Usando el botón `Choose File`, navega a la carpeta donde está el archivo de firmware. También puedes arrastrar y soltar el archivo desde la ventana de la carpeta al campo Choose File.

<figure markdown>
![Actualización de firmware web](../../assets/images/web-firmwareupdate.png)
</figure>

Haz clic en el botón `Update` adyacente al campo Upload, y el proceso de Update debería comenzar. Se mostrará una barra de progreso para mostrar el estado del Update.

<figure markdown>
![Progreso de la actualización web](../../assets/images/web-firmwareupdateProgress.png)
</figure>

Una vez que el proceso de Update se completa, un Popup debería mostrar el resultado del Update. Normalmente, mostrará el mensaje de Success. De lo contrario, se mostrará algo de información sobre la razón del fallo, como un archivo de firmware incorrecto, firmware antiguo o un formato de archivo de firmware incorrecto.

<figure markdown>
![Actualización web exitosa](../../assets/images/web-firmwareupdateSuccess.png)
</figure>

**NO** desconectes/apagues el dispositivo todavía. Para los módulos TX, espera a que el Script Lua vuelva a su Pantalla Principal, indicando que el módulo TX se ha reiniciado. Para los receptores, espera hasta que el LED vuelva a parpadear, o incluso puedes esperar a que active el modo WiFi de nuevo por si acaso.

Además, usando esta misma página de Wifi Update, también puedes configurar el receptor para que se conecte a tu red WiFi local, en preparación para los otros métodos (mejores).

<figure markdown>
![Unión a la actualización web](../../assets/images/web-joinnetwork.png)
</figure>

### Método 2: Red doméstica {#method-2-home-network}

Este método solo funcionará si el dispositivo ha sido configurado para conectarse a la red WiFi local, ya sea vía la sección Join Network en el Hotspot, o está flasheado con un firmware con las opciones de SSID y Contraseña de la red WiFi doméstica establecidas.

**Build** tu archivo de firmware, ya sea vía el ExpressLRS Configurator o PlatformIO. El ExpressLRS Configurator abrirá una carpeta para ti donde se creó el archivo de firmware correcto y debería llamarse como `<target name>-<version>.bin` (p. ej. para el Happymodel ES24TX, el archivo será `HappyModel_ES24TX_2400_TX-2.0.0.bin`). Mientras tanto, PlatformIO debería crear el archivo dentro de `\src\.pio\build\<target name>\`.

Pon tu dispositivo en modo WiFi Updating. Para los módulos TX, esto se logra usando el Script Lua de ExpressLRS. Simplemente selecciona `WiFi Update` en el script y debería conectarse a tu red WiFi. Para los receptores, alimenta el receptor y espera hasta que haya transcurrido el tiempo de `AUTO_WIFI_ON_INTERVAL` y el LED del receptor esté parpadeando rápido.

Usando tu navegador, navega a la página de Wifi Update. Para los módulos TX, esto debería ser `http://elrs_tx.local` mientras que para los receptores, la URL debería ser `http://elrs_rx.local`.

Usando el botón `Choose File`, navega a la carpeta donde está el archivo de firmware. También puedes arrastrar y soltar el archivo desde la ventana de la carpeta al campo Choose File.

<figure markdown>
![Actualización de firmware web](../../assets/images/web-firmwareupdate.png)
</figure>

Haz clic en el botón `Update` adyacente al campo Upload, y el proceso de Update debería comenzar. Se mostrará una barra de progreso para mostrar el estado del Update.

<figure markdown>
![Progreso de la actualización web](../../assets/images/web-firmwareupdateProgress.png)
</figure>

Una vez que el proceso de Update se completa, un Popup debería mostrar el resultado del Update. Normalmente, mostrará el mensaje de Success. De lo contrario, se mostrará algo de información sobre la razón del fallo, como un archivo de firmware incorrecto, firmware antiguo o un formato de archivo de firmware incorrecto.

<figure markdown>
![Actualización web exitosa](../../assets/images/web-firmwareupdateSuccess.png)
</figure>

**NO** desconectes/apagues el dispositivo todavía. Para los módulos TX, espera a que el Script Lua vuelva a su Pantalla Principal, indicando que el módulo TX se ha reiniciado. Para los receptores, espera hasta que el LED vuelva a parpadear, o incluso puedes esperar a que active el modo WiFi de nuevo por si acaso.

### Método 3: "Build and Flash" {#method-3-build-and-flash}

Este método solo funcionará si el dispositivo ha sido configurado para conectarse a la red WiFi local, ya sea vía la sección Join Network en el Hotspot, o está flasheado con un firmware con las opciones de SSID y Contraseña de la red WiFi doméstica establecidas.

Pon tu dispositivo en modo WiFi Updating. Para los módulos TX, esto se logra usando el Script Lua de ExpressLRS. Simplemente selecciona `WiFi Update` en el script y debería iniciar el Hotspot de Update. Para los receptores, alimenta el receptor y espera hasta que haya transcurrido el tiempo de `AUTO_WIFI_ON_INTERVAL` y el LED del receptor esté parpadeando rápido. 

Establece tus User Defines o Firmware Options. Asegúrate de haber seleccionado el Target correcto.

Con PlatformIO, selecciona **Upload** con el Target Wifi. Con el ExpressLRS Configurator, haz clic en **Build and Flash**. Espera a que la Compile termine y deberías ver una sección del log como la imagen de abajo:

<figure markdown>
![Registro de actualización WiFi](../../assets/images/WifiUpdateLog.png)
</figure>

**NO** desconectes/apagues el dispositivo todavía. Para los módulos TX, espera a que el Script Lua vuelva a su Pantalla Principal, indicando que el módulo TX se ha reiniciado. Para los receptores, espera hasta que el LED vuelva a parpadear, o incluso puedes esperar a que active el modo WiFi de nuevo por si acaso.
