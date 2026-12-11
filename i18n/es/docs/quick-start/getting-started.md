---
template: main.html
description: ¡Empieza aquí tu experiencia con ExpressLRS! Esta es la guía más completa para ponerte a volar con ExpressLRS.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "¡Ten en cuenta!"
    El equipo de ExpressLRS trabaja estrechamente con los fabricantes para revisar y probar el hardware. No es hasta después de las pruebas que se añade un target específico del ExpressLRS Configurator.

    Si un hardware no aparece en el ExpressLRS Configurator, significa que no cumplió los requisitos o que el fabricante decidió no participar. En ese caso, ponte en contacto con el fabricante para obtener soporte técnico.

    Los targets genéricos están pensados para hardware de preproducción o DIY. El hardware comercial debería usar targets específicos de hardware.

    En resumen: consulta el Configurator antes de comprar, y apoya a los fabricantes que apoyan el open source y el proyecto ExpressLRS.

## Bienvenido a la guía de inicio rápido {#welcome-to-the-quick-start-guide}

### Requisitos previos {#prerequisites}

Deberías moverte con soltura por el firmware de tu radio (OpenTX/EdgeTX) y configurar modelos, ya que la guía de este sitio web se centra principalmente en configurar tu radio para poder usar ExpressLRS.
    
Igualmente, deberías estar cómodo con el firmware de tu controlador de vuelo (Betaflight, INAV, etc.), ya que la guía solo cubre la configuración de tu receptor ExpressLRS para que funcione con el firmware de tu controlador de vuelo.

### ¿Qué debería hacer primero? {#what-should-i-do-first}

Supongamos que ya tienes tu hardware ExpressLRS: ya sea una radio nueva con un módulo ExpressLRS interno, o un módulo ExpressLRS externo; y un juego de receptores ExpressLRS en un pack o un dron Bind-and-Fly con el receptor ya cableado. ¿Por dónde empiezas?

Esta es nuestra recomendación:

=== "Transmitter Side"
    1. [Configura tu radio](transmitters/tx-prep.md)
    2. [Comprueba la versión del firmware TX](transmitters/firmware-version.md)
    3. [Actualiza el módulo TX](transmitters/updating.md)

=== "Receiver Side"
    1. [Cablea tu receptor](receivers/wiring-up.md)
    2. [Configura tu controlador de vuelo](receivers/configuring-fc.md)
    3. [Comprueba la versión del firmware del receptor](receivers/firmware-version.md)
    4. [Actualiza el firmware del receptor](receivers/updating.md)

Después de ambas cosas, puedes continuar con lo siguiente:

- [Binding](binding.md)
- Haz la [prueba en mesa](pre-1stflight.md#bench-test)
- Otra [configuración de la radio y del controlador de vuelo](pre-1stflight.md)
- ¡Vuela!

### Cómo usar o navegar por la guía {#how-to-use-or-navigate-through-the-guide}

![Estructura de la guía](../assets/images/PageOrder.png){ align=right }

<br />
Esta Guía de usuario está organizada para servir tanto a usuarios nuevos como con experiencia del sistema. El menú de navegación de la izquierda comienza con la instalación del ExpressLRS Configurator, sigue con una explicación de las opciones disponibles, los pasos relacionados con la radio y el módulo TX, la configuración del FC y del receptor, una página de «antes del primer vuelo» y una página de solución de problemas.

<br clear="right" />

También puedes usar la navegación del pie de página que se muestra a continuación para seguir estos pasos:

<figure markdown>
![Navegación del pie de página](../assets/images/FooterNav.png)
</figure>

Para la guía de flasheo de un hardware concreto, las páginas están en las secciones Actualizar receptores o Actualizar transmisores, organizadas semi-alfabéticamente.

<figure markdown>
![Menú Actualizar receptores](../assets/images/menusectionUpdatingReceivers.png)
</figure>

<figure markdown>
![Menú Actualizar transmisores](../assets/images/menusectionUpdatingTransmitters.png)
</figure>

También puedes usar la barra de búsqueda para cualquier tema o información que busques:

<figure markdown>
![Barra de búsqueda](../assets/images/SearchBar.png)
</figure>

Las páginas más largas tienen un menú de **tabla de contenido** en la parte derecha de la página.

![Barra de búsqueda](../assets/images/website-tabbed.png){ align=right }

<br />

Cada método de actualización disponible para un dispositivo se accede haciendo clic en su pestaña correspondiente.

<br clear="right">

Esperamos que estas páginas te ayuden a empezar con ExpressLRS y a disfrutar de uno de los enlaces RC mejores y más innovadores del hobby.

Si tienes otras preguntas o dudas, o quizá necesitas más ayuda de la que cubre esta guía, ¡ven a nuestro canal de Discord!

[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button .md-button--primary .center-block }

## ¿Dónde están las guías en vídeo? {#where-are-the-video-guides}

Debido al rápido ritmo de desarrollo actual, las guías en vídeo suelen quedar obsoletas antes de lo previsto. Las guías de hardware específico a veces usan targets de firmware pre-lanzamiento o targets destinados a hardware diferente, lo que puede confundir cuando se añaden targets de firmware específicos.

Pronto añadiremos una sección de videos aparte, pero por ahora, hasta que encontremos guías de alta calidad, relevantes y aplicables, tienes que arreglártelas solo. Ten en cuenta la fecha de publicación de estos videos para asegurarte de que siguen siendo relevantes.
