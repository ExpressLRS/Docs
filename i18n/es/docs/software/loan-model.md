---
template: main.html
description: Presta tus modelos ExpressLRS a tus amigos sin tener que reflashear la Binding Phrase cada vez.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "Escenario"
    Estás volando con tus amigos y tu amigo ha estrellado todos sus modelos. Te gustaría poder prestarle uno de los tuyos pero no
    puedes porque está usando una binding phrase, ¡así que queda relegado a ser el recuperador de modelos estrellados por el resto del día!

    Ya no está destinado a correr al bando y volver de nuevo a buscar quads derribados. ¡Puedes usar la función "Loan Model" y prestarle uno de tus modelos!

    **Esto está obsoleto y eliminado en ExpressLRS 3.4.0 a favor de los nuevos Procedimientos de vinculación. Consulta la página de [vinculación](../quick-start/binding.md) para más detalles.**

## Cómo "prestar un modelo" {#how-to-loan-model}

### En el mando del prestamista {#on-the-lenders-handset}

* Conéctate al modelo que deseas prestar con tu mando
* Entra a la pantalla LUA y selecciona "Other Devices" al final de la lista

<figure markdown>
![Otros dispositivos](../assets/images/loan-other-devices.png)
</figure>

* Elige el RX de la lista

<figure markdown>
![Seleccionar RX](../assets/images/loan-rx-select.png)
</figure>

* Selecciona la entrada "Loan Model"

<figure markdown>
![Loan Model](../assets/images/loan-rx-menu.png)
</figure>

* El LED del receptor debería entrar en el estado de parpadeo de vinculación

<figure markdown>
![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
</figure>

### En el mando del prestatario {#on-the-borrowers-handset}
* Desde la pantalla LUA principal de ExpressLRS selecciona `[Bind]`
* El LED del receptor debería encenderse fijo, y el mando debería conectarse al receptor

<figure markdown>
![CONNECTED](../assets/images/LED_ON.gif)
</figure>

## Devolver un modelo "prestado" {#returning-a-loaned-model}

Hay un par de maneras de devolver un modelo al dueño. 

El primer método es para que el prestatario lo devuelva desde el script LUA de la siguiente manera:

* En el mando del prestatario, conéctate al modelo "prestado"
* Entra a la pantalla LUA y selecciona "Other Devices" al final de la lista

<figure markdown>
![Otros dispositivos](../assets/images/loan-other-devices.png)
</figure>

* Elige el RX de la lista

<figure markdown>
![Seleccionar RX](../assets/images/loan-rx-select.png)
</figure>

* Selecciona la entrada "Return Model"

<figure markdown>
![Return Model](../assets/images/loan-return.png)
</figure>

El segundo método, usado si el prestatario olvida devolver el modelo, es el siguiente:

1. Reinicia el modelo 3 veces en rápida sucesión, apagándolo cada vez después de que el LED parpadee encendido y apagado de nuevo.
2. Si se hace correctamente, el modelo volverá al estado en el que está vinculado a tu transmisor.

!!! note
    Si el LED vuelve al parpadeo normal entre reinicios, el contador se restablece a 0 y debes reiniciar el proceso.


## Pasar a préstamo {#bump-to-loan}

En módulos transmisor con acelerómetro (como el Axis Thor), puedes prestar y devolver un modelo chocándolo contra otro transmisor. 

El proceso es fácil - simplemente mantén verticales ambos transmisores, el del prestamista y el del prestatario, mientras un modelo está conectado y no armado, y chocarlos juntos. 

!!! note
    Si el prestatario no tiene acelerómetro, el prestatario debe entrar en modo de vinculación manualmente.