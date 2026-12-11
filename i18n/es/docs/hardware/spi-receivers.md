---
template: main.html
description: Se lanzaron Flight Controllers todo-en-uno con receptores ExpressLRS usando conexión SPI.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

!!! note "Modos RF soportados"
    Los receptores SPI **NO** soportan los modos D(D250, D500), F(F500, F1000) ni Full Res(100Hz Full Res, 333Hz Full Res) (tasas de paquetes) y por lo tanto no se vincularán ni sincronizarán con un módulo TX en ninguno de estos modos.

    Debes usar una de estas tasas de paquetes con un receptor SPI: 50Hz, 150Hz, 250Hz, 500Hz.
	
	**Actualización** Betaflight 4.5.1 y más nuevas ahora soportan los modos FLRC (F500,F1000) para receptores SPI. F1000 *no* se recomienda para FCs con MCUs F411. 

Unos pocos controladores de vuelo y AIO se han lanzado con receptores ExpressLRS integrados que usan SPI en lugar de una UART normal. Esto significa que puedes armar un whoop o un rig nano de largo alcance más compacto y ligero, sin necesidad de un receptor externo. Más de estos flight controllers están llegando a las tiendas.

Debido a que el código ExpressLRS está "horneado" en el firmware del flight controller en lugar de usar un segundo microcontrolador, estos no pueden actualizarse de la misma manera que los receptores externos basados en UART se actualizan. 

!!! info "NOTA"
    No puedes usar el ExpressLRS Configurator para actualizar estos FCs. Debes actualizar el software del flight controller, p. ej. Betaflight.

La compatibilidad de receptores SPI con ExpressLRS v3.x *requiere* que tu flight controller esté flasheado con [Betaflight 4.4.0](https://github.com/betaflight/betaflight/releases/tag/4.4.0) o más nuevo. Si estás ejecutando [Betaflight 4.3.0](https://github.com/betaflight/betaflight/releases/tag/4.3.0) o [Betaflight 4.3.1](https://github.com/betaflight/betaflight/releases/tag/4.3.1), tu receptor solo funcionará con ExpressLRS v2.x. Por favor actualiza a Betaflight 4.4 o más nuevo para compatibilidad con ExpressLRS v3.x. 


En preparación para la actualización, deberías guardar una copia de tu volcado `diff all`. Simplemente entra en la pestaña CLI del Betaflight Configurator y ejecuta el comando `diff all` y luego pulsa enter. Un montón de texto aparecerá en la pantalla. Al final de la página, haz clic en el botón **Save to File** y navega a la carpeta donde quieres que se guarde el archivo. Finalmente haz clic en `Save` después de tomar nota de la carpeta y el nombre del archivo de texto. Necesitarás navegar a este archivo más adelante, más aún si ya has personalizado tus ajustes en el flight controller, como rates, PID tune, OSD.

Usando el [Betaflight Configurator](https://github.com/betaflight/betaflight-configurator/releases) más reciente, navega a `Firmware Flasher` y selecciona el [release de Betaflight](https://github.com/betaflight/betaflight/releases/) más reciente. Dependiendo de tu placa AIO, el target diferirá. Los targets de Betaflight para FCs con receptores SPI usualmente terminan en `SX1280`. Ejemplos:

* Happymodel AIO: `CRAZYBEEF4SX1280`
* BetaFPV AIO: `BETAFPVF4SX1280`

Si el modelo de tu Flight Controller no está en la lista de arriba, consulta a tu fabricante de Flight Controller para detalles.

!!! info "NOTA"
    El Happymodel Mobula6 900MHz AIO con el FC CrazyF4 ELRS (Target: CRAZYBEEF4DX) no usa un receptor ExpressLRS SPI. Consulta en su lugar la página del [ES915RX](../quick-start/receivers/hmes900.md#updating-your-receiver-firmware-es915rxes868rx).
    
    De manera similar, el [v2.0 BetaFPV F4 1S 5A](https://betafpv.com/collections/brushless-flight-controller/products/f4-1s-5a-aio-brushless-flight-controller-elrs-2-4g) viene con un receptor ExpressLRS basado en UART a bordo y no usa la implementación ExpressLRS SPI. Usa el target de Device `BETAFPV AIO 2400 RX`.

Si estás usando Windows y el flasheo falla al iniciar, puede que necesites corregir los drivers usando una herramienta como [ImpulseRC Driver Fixer](https://github.com/ImpulseRC/ImpulseRC_Driver_Fixer). Estas herramientas y otros drivers también están enlazados en la pestaña Welcome del Betaflight Configurator.

<figure markdown>
![Ajustes de BF](../assets/images/BetaflightConfiguratorTools.png)
</figure>

Una vez flasheado, necesitarás conectar y restaurar los ajustes desde el `diff all` que has guardado. Entra en la pestaña CLI del Betaflight Configurator y pulsa el botón "Load From File". Selecciona el archivo `diff all` que hiciste previamente y pulsa execute. Si hubo algún error, necesitarás escribir manualmente el comando `save` y pulsar enter. El Betaflight Configurator debería desconectarse. Después de reconectar, revisa tus ajustes de Betaflight (por ejemplo el Receiver Type y Protocol en la pestaña Receiver; debería estar establecido en `SPI Receiver`, con Provider como `ExpressLRS`).

A partir de Betaflight 4.4 (con la versión 10.9.0 o más nueva del Betaflight Configurator), tu Binding Phrase de ExpressLRS puede establecerse directamente en la pestaña de receptor en el Betaflight Configurator.

<figure markdown>
![Ajustes de BF](../assets/images/SPIReceiverSetupBF4.4.png)
</figure>
Configuración adecuada de la pestaña Receiver de Betaflight para receptores ExpressLRS SPI. El Receiver Mode (1) debería establecerse en SPI RX. El SPI Bus Receiver Provider (2) debería establecerse en EXPRESSLRS. Introduce tu binding phrase en el cuadro (3) y será convertido a bytes de UID (4) y guardado en tu configuración de Betaflight. También puedes aprovechar esta oportunidad para habilitar Telemetry (5) si lo deseas, y asegurarte de que RSSI_ADC (6) y RSSI Channel (7) están deshabilitados como se muestra. 

## Procedimientos de vinculación alternativos {#alternate-binding-procedures}

Hay dos maneras de vincular el receptor, como se muestra abajo

### Vinculación con botón {#button-binding}

Pon el receptor en modo bind usando cualquiera de estos procedimientos:

- El botón "Bind" en el Betaflight Configurator, página Receiver (si no se puede encontrar, actualiza el firmware de Betaflight).
- Usando la CLI, escribe `bind_rx` y pulsa enter una vez.
- Pulsa el botón de bind en el flight controller.
- Usando la CLI, escribe `set expresslrs_uid = 0`, pulsa enter una vez, y luego guarda y reinicia

Una vez que el receptor SPI está en Modo Bind (indicado por dos parpadeos inmediatos seguidos de una corta pausa), ejecuta el [script Lua de ExpressLRS](../quick-start/transmitters/lua-howto.md) en tu radio y pulsa la opción `Bind`. El RX y el TX deberían estar ahora vinculados (indicado por un LED FIJO en el Flight Controller).

**Por favor ten en cuenta el orden, RX primero, TX segundo.**

Tutorial en vídeo (gracias a @JyeSmith):

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/U2sxqx2oT4k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

### Binding Phrase vía CLI {#binding-phrase-via-cli}

La binding phrase es hasheada en 6 bytes representados como números. Estos 6 bytes se refieren como los bytes UID. 
Los bytes UID se introducen en la CLI de Betaflight para la vinculación. Por favor [mira abajo](#setting-binding-phrase) para las instrucciones. 

!!! info NOTA
    Cuando construyas vía ExpressLRS Configurator o vía VS Code, toma nota de los bytes UID del log de build. También puedes usar el [generador de abajo](#uid-byte-generator) para recuperar tus bytes UID desde tu binding phrase.

<figure markdown>
![Cadena UID](../assets/images/UIDsource.png)
</figure>

#### Generador de bytes UID {#uid-byte-generator}

Binding Phrase:

<div class="bp-wrapper">
  <input class="md-input bp-input" type="text" placeholder="expresslrs" />
</div>

!!! info "¿No se actualiza?"
    Si los campos de abajo no se actualizan mientras escribes tu binding phrase arriba, refresca o recarga esta página en tu navegador.

Bytes UID
```
```

### Model ID {#model-id}

Para establecer u obtener el Model ID actual a través de Betaflight necesitas usar la CLI:
- Establecer nuevo Model ID: `set expresslrs_model_id = N`
- Obtener Model ID actual: `get expresslrs_model_id`

#### Estableciendo la Binding Phrase {#setting-binding-phrase}
Ve a la CLI de Betaflight e introduce los siguientes comandos.
```
```

<script type="text/javascript" src="//unpkg.com/crypto-js@4.1.1/crypto-js.js"></script>
<script type="text/javascript">
  window.addEventListener("load", (event) => {
    initBindingPhraseGen();
  });
</script>

Como se muestra arriba, el Betaflight Configurator 10.9.0 también soporta introducir la Binding Phrase directamente en la pestaña Receiver. Generará los bytes UID por ti. Hacer clic en `Save and Reboot` guardará la Binding Phrase en la configuración del flight controller.

!!! note "Modos RF soportados"
    Los receptores SPI **NO** soportan los modos D(D250, D500), F(F500, F1000) ni Full Res(100Hz Full Res, 333Hz Full Res) (tasas de paquetes) y por lo tanto no se vincularán ni sincronizarán con un módulo TX en ninguno de estos modos.

## Agradecimientos {#acknowledgments}

La implementación SPI de ExpressLRS no habría sido posible sin el trabajo y enormes esfuerzos de los siguientes desarrolladores:

- Paweł Stefanski ([@phobos-](https://github.com/phobos-))
- Dominic Clifton ([@hydra](https://github.com/hydra))
- Hans Christian Olaussen ([@klutvott123](https://github.com/klutvott123))
- Steve Evans ([@SteveCEvans](https://github.com/SteveCEvans))
- ctzsnooze ([@ctzsnooze](https://github.com/ctzsnooze))
