---
template: main.html
description: TeamRacing permite la selección entre múltiples modelos conectados, poniendo en failsafe todos los modelos no seleccionados.
---

<img src="https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png">

## ¿Qué es Team Racing? {#what-is-team-racing}

Team Racing es una función del receptor que permite múltiples modelos conectados a un transmisor al mismo tiempo. Cada modelo está asignado a una posición de switch diferente y seleccionará ese modelo para controlarlo. Cualquier modelo no seleccionado está en failsafe y tendrá su telemetría desactivada.

El propósito de la selección del receptor es permitir que un modelo derribado (físicamente inalcanzable a mitad de carrera) pueda desactivarse y permitir al piloto tomar el control de otro modelo con el mismo controlador. En una configuración predeterminada, si el piloto enchufa un modelo nuevo y arma, ambos modelos responderán y se armarán, lo cual es increíblemente indeseable. Esto se usaría en un evento de Team Race como MultiGP Mayhem.

### Definición formal {#formal-definition}

Team Racing se define en este contexto como:

* 0 o 1 transmisores activos con una binding phrase distinta. "Un piloto operando su transmisor"
* Múltiples receptores vinculados a la binding phrase de ese transmisor, todos alimentados al mismo tiempo.
* El piloto tiene la habilidad de dirigir qué receptor está actualmente "activo", incluyendo:
  * Enviar datos de canales e información LinkStats al controlador de vuelo
  * Transmitir telemetría al TX
  * Actualizar posiciones de servo

### Team Racing NO hace {#team-racing-does-not}

* Permitir a múltiples pilotos (más de 1 transmisor activo) controlar un modelo. Solo hay una binding phrase y la regla de ExpressLRS es un transmisor activo por binding phrase.
* Soportar tasas de paquetes / modos de switch diferentes por modelo. Todos los modelos usan los mismos parámetros de paquete.
* Fomentar que los pilotos tengan varios modelos activos volando a la vez, p. ej. lanzar un modelo y ponerlo en piloto automático, y luego cambiar a un segundo modelo para perseguirlo poniendo efectivamente en failsafe el primero mediante el switch TeamRace.
* Ajustar los ajustes de potencia del VTX al cambiar.

## Configuración {#setup}

Dos parámetros de configuración están presentes en el Lua del receptor (ExpressLRS Lua -> "Other Devices" -> (selecciona el elemento del receptor) -> Team Race). Consulta el [script Lua de ExpressLRS](../quick-start/transmitters/lua-howto.md#team-race)

* Channel - El canal que se comprueba para determinar el modelo actualmente seleccionado.
* Position - Qué posición del TeamRace Channel activa este modelo.

No se necesita configuración del controlador de vuelo. La selección del receptor es completamente transparente al controlador de vuelo-- los canales dejarán de actualizarse y debería ir a failsafe como de costumbre. **NOTA** Los servos esperarán 1s antes de cambiar a las posiciones de failsafe, lo cual puede ser más largo de lo normal (que el LQ caiga a 0 usualmente es más rápido que el timeout duro de 1s).

Team Racing funciona en los modos de switch Hybrid y Wide así como en los modos de paquetes FullRes. Cuando el receptor está en un modo TeamRace Mismatch, el LED mostrará el patrón de parpadeo / color de "Model Mismatch". El Lua no mostrará Model Mismatch, ya que la telemetría estará desactivada.

## VTX Control {#vtx-control}

No se realiza VTX Admin / Control al deseleccionar un modelo por el momento debido a la variedad de maneras en que un usuario podría configurar su VTX para entrar en Pit Mode: Pit Switch de VTX Admin de ExpressLRS, switch de modo PitMode de Betaflight, o corte de alimentación USER1/USER2/pinio_box. El usuario aún debe configurar su método para desactivar el VTX deseleccionado usando el canal Team Race. Para la salida serie en modo CRSF, ExpressLRS garantiza que al menos un paquete con la posición de canal deseleccionado adecuada será enviado al controlador de vuelo para manejar esto.
