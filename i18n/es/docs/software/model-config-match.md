---
template: main.html
description: ExpressLRS puede retener una configuración por modelo, eliminando la necesidad de ajustar tus ajustes cada vez que cambias de modelo en la radio.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Configuración del modelo {#model-configuration}

ExpressLRS almacena configuraciones separadas para cada número de CRSF Receiver configurado en OpenTX/EdgeTX. Esto puede usarse con o sin model matching.

Por ejemplo (sin model match), un solo dron usado para largo alcance y freestyle puede tener sus parámetros RF cambiados rápidamente cambiando el modelo en la radio. 

Inversamente, activar model match asegura que el receptor solo emita señales de control cuando el número de Receiver y el número de Model Match coinciden, previniendo el control accidental de la aeronave equivocada. 

El valor se muestra resaltado abajo en una TX16s.

<figure markdown>
![configuración del modelo](../assets/images/modelcfg.jpg){ width=80% }
</figure>

Los parámetros almacenados por número de Receiver son:

| Ajuste | Descripción |
|---|---|
| Packet Rate | La frecuencia de actualización RC (500Hz, 250Hz, etc) |
| Telem Ratio | Ratio de telemetría (Off, 1:128, 1:64, etc) |
| Switch Mode | Método para enviar switches al receptor |
| Model Match | Activa la función de model match (ver abajo) |
| Max Power | Nivel de potencia de salida del transmisor |
| Dynamic Power | Activa la conmutación de Dynamic Power |

Todos los demás parámetros de configuración son globales entre todos los números de Receiver. Nota: no "por receptor" sino "por número de Receiver". Para detalles sobre los parámetros configurables, consulta [Configuración LUA](../quick-start/transmitters/lua-howto.md#understanding-and-using-the-lua-script).

## Model Match {#model-match}

ExpressLRS usa una binding phrase, lo que significa que el transmisor se conectará a cualquier receptor construido con esa binding phrase. Model Match es una función que previene una conexión completa si el número de Model Match no coincide. En este modo, el receptor se conectará al mando, pero no se enviarán datos desde el receptor al controlador de vuelo. Esto permite al usuario forzar que el modelo seleccionado en OpenTX solo se conecte a un receptor específico, por ejemplo previniendo usar una definición de modelo OpenTX de quad con un modelo de ala fija.

Los términos número de Receiver (establecido en OpenTX/EdgeTX) y número de Model Match (establecido en el receptor) se usan indistintamente aquí-- son lo mismo.

Si la opción `Model Match` está en **Off**, entonces solo receptores sin número de Model Match (255) pueden ser conectados. Si la opción `Model Match` está en **On**, entonces el número de Receiver configurado en la configuración del módulo externo (como se muestra en la imagen de arriba) debe coincidir con el número de Model Match almacenado en el módulo receptor para que el receptor y el transmisor se conecten completamente.

La implementación sigue este conjunto de reglas para manejar conexiones parciales / conexiones completas

| TX ModelMatch | TX Receiver ID | RX Model ID | Resultado |
|---|---|---|---|
| Off | Any | Off | **Conecta / Comunica como de costumbre** |
| Off | Any | A | Conecta pero no comunica al FC |
| On | Any | Off | Conecta pero no comunica al FC |
| On | A | A | **Conecta / Comunica como de costumbre** |
| On | B | A | Conecta pero no comunica al FC |

### Establecer el número de Model Match {#setting-model-match-number}

* Establece el número de Receiver a usar en el OpenTX Model Setup -> External Module -> Receiver
* Asegúrate de que el receptor a asignar está conectado y tiene un LQ alto
* Usa el Lua de ExpressLRS para establecer la opción Model Match en "On"
* El receptor ahora tiene su número de Model Match establecido para coincidir con el número de Receiver y solo se conectará completamente cuando se use este número de Receiver.

**_Alternatively_**

* Para módulos RX con WiFi, usa el WebUI para establecer el Model Match directamente. "Model Match" aún debe estar establecido en "On" en la configuración Lua.

<figure markdown>
![Model Match webui](../assets/images/modelmatchwebui.png)
</figure>

### Borrar el número de Model Match {#clearing-model-match-number}

* Asegúrate de que el receptor a asignar está conectado y tiene un LQ alto
* Usa el Lua de ExpressLRS para establecer la opción Model Match en "Off"
* El receptor ahora tiene su número de Model Match borrado y se conectará con cualquier perfil de configuración que tenga Model Match establecido en "Off"

**_Alternatively_**

* Para módulos RX con WiFi, usa el WebUI para establecer el Model Match en 255 para desactivar el emparejamiento. "Model Match" aún debe estar establecido en "Off" en la configuración Lua.
