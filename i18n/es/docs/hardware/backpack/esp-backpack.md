---
template: main.html
description: La Backpack de ExpressLRS abre nuevas posibilidades, como el ajuste sin manos de tus Goggles FPV.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## ¿Qué es una Backpack? {#what-is-a-backpack}

Una Backpack es un dispositivo adicional que facilita la comunicación inalámbrica entre un módulo ExpressLRS y otro dispositivo (p. ej. un Receptor de Video en tus goggles) usando el protocolo ESPnow.

<figure markdown>
![Comunicaciones del Backpack](https://github.com/ExpressLRS/Backpack/raw/master/img/flow-diagram-backpack.jpg)
<figcaption>Comunicación entre un módulo ExpressLRS y un Receptor de Video</figcaption>
</figure>

## Escenario de uso {#usage-scenario}

Te estás preparando para volar con otros, y tu canal de vídeo favorito ya está en uso. Te piden que uses R2 ya que es el que está libre. Usando el [script Lua de ExpressLRS](../../quick-start/transmitters/lua-howto.md#vtx-administrator), cambias el ajuste a R2 (esto mientras tu aeronave aún no está alimentada). Enciendes tus goggles equipados con una VRX Backpack. Luego enchufa tu aeronave. Al establecerse la conexión, el VTX y el VRX se establecen automáticamente en R2. Ahora estás listo para volar. Sin liar con canales en el OSD o en tus goggles.

## Vale, estoy convencido. ¿Qué necesito para que esto funcione? {#okay-im-sold-what-do-i-need-to-get-this-working}

Ya tienes la mayoría del hardware necesario. La mayoría de los módulos ExpressLRS basados en ESP vienen con la TX Backpack. Para la VRX Backpack, puedes reutilizar cualquier receptor ExpressLRS basado en ESP (se recomiendan los receptores EP1/EP2 ya que tienen pads de boot, en lugar de botones de boot), o para una ruta DIY completa, necesitarás un módulo ESP-01F.

Una VRX Backpack lista para usar también ha aparecido de Happymodel: la [EP82](https://www.happymodel.cn/index.php/2021/11/10/ep82-vrx-backpack-module-for-control-rapidfire-vrx-with-elrs-tx-module/)

Consulta las tablas abajo para una lista parcial de dispositivos soportados:

!!! info "Requerimiento de Backpack"
    Todos los nuevos releases de ExpressLRS TX después del 10 de octubre de 2023 requieren una TX backpack integrada en el hardware.

    La lista abajo no es definitiva ni exhaustiva. 

### Targets de TX-Backpack soportados {#supported-tx-backpack-targets}

| Módulo TX    | Soporte |
| ---------------------- | ---------------- |
| Happymodel ES24TX Pro | ✔️ Completamente soportado  |
| Happymodel ES24TX  | ✔️ Completamente soportado  |
| Happymodel Slim Pro  | ✔️ Completamente soportado  |
| Happymodel Slim Ironman | ✔️ Completamente soportado  |
| Happymodel Slim T-Lite| ✔️ Completamente soportado  |
| Happymodel ES900TX  | ✔️ Completamente soportado  |
| Happymodel ES915TX (versión STM32)  | ❌ No compatible  |
| FrSky R9M | ✔️ Soportado con la adición de un ESP8285 |
| FrSky R9 (todos los demás)  | ❌ No compatible  |
| NamimnoRC Flash (versión STM32)  | ✔️ Completamente soportado |
| NamimnoRC Flash OLED(versión ESP)  | ✔️ Completamente soportado |
| NamimnoRC Voyager (versión STM32)  | ✔️ Completamente soportado |
| NamimnoRC Voyager OLED(versión ESP)  | ✔️ Completamente soportado |
| Axis Flying THOR  | ✔️ Completamente soportado |
| HGLRC Hermes | ❌ No compatible  |
| BETAFPV 2.4 Micro TX 1W | ✔️ Completamente soportado  |
| BETAFPV 2.4 Micro TX 500mW | ❌ No compatible  |
| BETAFPV 900 Micro TX | ❌ No compatible  |
| RadioMaster Zorro  | ✔️ Completamente soportado |
| RadioMaster Pocket  | ✔️ Completamente soportado |
| Jumper Aion T-Pro Internal | ❌ No compatible  |
| Jumper Aion Nano | ❌ No compatible  |
| Vantac Lite | ❌ No compatible  |
| ImmersionRC Ghost TX | ❌ No compatible  |
| QuadKopters 2.4 TX | ❌ No compatible  |
| SIYI FM30 | ❌ No compatible  |
| DIY TX  | ✔️ Completamente soportado con la adición de un ESP8285  |

!!! info "Backpacks de recepción"
    TODOS los receptores ExpressLRS basados en ESP pueden convertirse en Receiving Backpacks.

    La lista abajo no es definitiva ni exhaustiva.

### Targets de VRX-Backpack soportados {#supported-vrx-backpack-targets}

| Target de Backpack | Compatibilidad | ¿Probado?|
| ---------------------- | ---------------- | ---------------- |
| Happymodel EP1/EP2 | ✔️ Compatible | Sí |
| Happymodel ES900RX | ✔️ Compatible | Sí |
| Happymodel EP82 | ✔️ Compatible | Sí |
| BETAFPV Nano 2.4 | ✔️ Compatible | No |
| Flywoo EL24E | ✔️ Compatible | No |
| Flywoo EL24P | ✔️ Compatible | No |
| Ghost ATTO | ❌ No compatible | N/A |
| HappyModel PP | ❌ No compatible | N/A |
| HGLRC 2400RX | ✔️ Compatible | No |
| JHEMCU / HiYOUNGER EP24S | ✔️ Compatible | No |
| JHEMCU / HiYOUNGER SP24S | ✔️ Compatible | No |
| JHEMCU / HiYOUNGER RX24T | ❓ Inseguro | No |
| Matek R24-S | ✔️ Compatible | No |
| Matek R24-D | ✔️ Compatible | No |
| Jumper Aion RX | ✔️ Compatible | No |
| Vantac 2.4GHz RX | ✔️ Compatible | No |
| Namimno Flash (ESP) | ✔️ Compatible | No |
| QuadKopters Nano | ✔️ Compatible | No |
| SIYI FR Mini | ❌ No compatible | N/A |

### Los receptores de vídeo actualmente soportados incluyen: {#video-receivers-currently-supported-include}

| Módulo VRX    | Soporte |
| ---------------------- | ---------------- |
| ImmersionRC Rapidfire  | ✔️ Completamente soportado (versiones 1.2.5 del firmware rapidFIRE y posteriores)  |
| SkyZone SteadyView | ✔️ Completamente soportado  |
| TBS Fusion  | ✔️ Completamente soportado (FTDI necesario)  |
| Módulo RX5808 genérico (algunos)  | ✔️ Completamente soportado  |
| Módulo FENIX  | ✔️ Completamente soportado  |
| HDZero VRX4  | ✔️ Completamente soportado  |
| HDZero Goggles (integrado, no se requieren mods)  | ✔️ Completamente soportado  |

## Estoy listo para proceder. ¿Qué hago ahora? {#im-ready-to-proceed-what-do-i-do-next}

Si tu módulo TX ya está equipado con una TX backpack (consulta la lista arriba), tu siguiente paso es actualizar el firmware de la backpack. Procede a la [página de configuración de TX Backpack](backpack-tx-setup.md) para más detalles.

Si estás usando un módulo TX DIY y quieres añadirle una backpack, procede al [Wiki de Backpack](https://github.com/ExpressLRS/Backpack/wiki).

Para la VRX Backpack, primero necesitarás actualizar el firmware en el dispositivo ESP. El firmware dependerá altamente del módulo VRX en el cual lo vayas a usar. Procede a la [página de configuración de VRX Backpack](backpack-vrx-setup.md) para más información.

## Uso de la Backpack {#backpack-usage}

### Códigos de estado del LED {#led-status-codes}

* Fijo - La backpack está encendida y lista para recibir paquetes.
* Parpadeo rápido continuo - El Modo WiFi está activo, y o el Access Point está listo para conexión o la Backpack se ha conectado a tu red WiFi local (0.2.0; el SSID y contraseña de la red doméstica han sido establecidos).
* Doble parpadeo, pausa - La Backpack está en Modo de Vinculación. Usando el script Lua de ExpressLRS, pulsa `Bind`, y la TX Backpack debería vincularse con la VRX Backpack.

### Operación del botón (si está presente) {#button-operation-if-present}

* Presionar y mantener pulsado el botón durante el encendido pone el dispositivo en modo Bootloader. Desde aquí, puedes flashear el firmware vía UART usando un dongle FTDI (puente USB a UART). El LED en el dispositivo Backpack estará FIJO cuando esté en este modo.
* Una sola pulsación durante el modo Normal o de Vinculación pondrá el dispositivo en Modo WiFi.
* Una sola pulsación durante el Modo WiFi volverá a poner el dispositivo en Modo Normal.

### Vinculación {#binding}

Igual que cualquier dispositivo ExpressLRS, puedes establecer una **Binding Phrase** tanto para la TX Backpack como para la VRX Backpack para que se vinculen automáticamente entre sí durante el encendido. Esta Binding Phrase puede ser la misma que usaste con tus otros dispositivos ExpressLRS o puede ser completamente diferente. El concepto es el mismo.

Si eliges vincular manualmente, el procedimiento es el siguiente:

1. Asegúrate de que no flasheaste el firmware del VRX con una Binding Phrase.
2. Reinicia la VRX Backpack 3 veces cada ~30s. Este intervalo da tiempo de sobra para que tus goggles y tu módulo VRX se enciendan y apaguen de manera más gradual. Si tu VRX Backpack tiene un botón, también puede usarse para reiniciar el dispositivo ciclando entre Modo WiFi y Modo Normal 3x (ya que el modo WiFi reinicia el dispositivo).
3. El LED en la Backpack debería ahora parpadear dos veces seguido de una breve pausa, y luego repetirse, indicando que está en Modo de Vinculación.
4. Usando el script Lua de ExpressLRS, navega a la opción `Bind`. Púlsala una vez, y el LED en ambas Backpacks debería parpadear una vez y quedarse FIJO a partir de entonces.
5. Tus Backpacks están ahora vinculadas y conectadas, y ahora puedes usar **VTX Administrator** en el script Lua de ExpressLRS para sincronizar tus módulos VTX y VRX.

### Tiempos de espera {#timeouts}

Cuando está en Modo de Vinculación (Doble parpadeo & Pausa) y no se han recibido paquetes Bind dentro de los 120s, la VRX Backpack cambiará a Modo WiFi. Esto proporciona a los usuarios un medio para entrar en Modo WiFi cuando su VRX Backpack no tiene botón.
