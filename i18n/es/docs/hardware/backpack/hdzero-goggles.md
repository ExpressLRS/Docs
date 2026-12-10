---
template: main.html
description: Cómo configurar, flashear y actualizar tu ExpressLRS Backpack de HDZero Goggles.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Flasheando la Backpack de los HDZero Goggles: {#flashing-the-hdzero-goggles-backpack}

Después de construir el firmware de VRX, copia los siguientes 4 archivos en una carpeta llamada `ELRS` en la raíz de la tarjeta SD:
- firmware.bin
- partitions.bin
- bootloader.bin
- boot_app0.bin

Inserta la tarjeta SD en los goggles y arranca los goggles como de normal.

El primer paso es asegurarte de que tienes la backpack habilitada en la página `Connections` en los goggles.

![Connections](../../assets/images/hdzero/connections.png)

Desplázate hacia abajo a la página `Firmware` y selecciona la opción `Update ESP32`.

![Firmware](../../assets/images/hdzero/firmwarepage.png)

Los 4 archivos de firmware serán flasheados a la backpack ESP32, y deberías ver una barra de progreso con el nombre del archivo actual que se está flasheando al inicio.

![Uploading](../../assets/images/hdzero/uploading.png)

Cuando la subida haya completado, la página mostrará la versión (o rama) del firmware de la backpack que está instalada junto al botón de actualización.

![Complete](../../assets/images/hdzero/uploadcomplete.png)

## Iniciando el WiFi de la Backpack {#starting-backpack-wifi}

Para iniciar el endpoint WiFi en la backpack, navega a la página `Connections` de la UI de los goggles y selecciona la opción `Start Backpack WiFi`. Si has configurado tu backpack con tus credenciales de WiFi doméstico, intentará conectarse a eso y hará fallback a crear un access point si no puede conectarse, con el nombre `ExpressLRS VRX Backpack` y contraseña `expresslrs`. La web UI estará disponible como `http://elrs_vrx` o `http://elrs_vrx.local`.

## Vinculación a tu transmisor {#binding-to-your-transmitter}

!!! info "Atención"
    Dado que los goggles tienen un botón de bind en la página `Connections` en la UI, la opción de entrar en modo de vinculación reiniciando la alimentación 3x para vincular ha sido deshabilitada.

Si introdujiste la misma binding phrase que en tu módulo TX y TX backpack al construir el firmware de la backpack de los goggles, tu dispositivo se conectará automáticamente. Puedes validar esto mirando el UID junto al botón `Start Backpack Binding` en la página `Connections` en la UI de los goggles.

Si NO has introducido tu binding phrase en el ExpressLRS Configurator al construir tu firmware de la backpack, puedes usar la opción `Start Backpack Binding` en la página `Connections` en la UI. Una vez que hayas seleccionado esta opción, los goggles esperarán un mensaje de bind de tu transmisor. Para realizar el bind desde el transmisor, carga el script Lua de ExpressLRS en tu mando y selecciona la opción `[Bind]` allí. Cuando el mensaje sea enviado y los goggles hayan recibido el mensaje de bind, deberían mostrar `Success` en lugar del texto del botón. Si no reciben un mensaje de bind, harán timeout después de 2 minutos y mostrarán un mensaje de `Timeout`.

Puedes validar la vinculación navegando a la página `Connections` y verificando que el UID correcto se muestra junto al botón `Start Backpack Binding`.
