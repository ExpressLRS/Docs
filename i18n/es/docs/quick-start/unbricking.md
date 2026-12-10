---
template: main.html
description: Guía de recuperación para receptores ExpressLRS basados en ESP soft-brickeados usando el bootloader de fábrica.
---

![Banner de configuración](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## ¡AYUDA, HE BRICKEADO MI RX! {#help-i-bricked-my-rx}

Respira hondo, cálmate, relájate.

TODOS los receptores basados en ESP tienen un bootloader instalado de fábrica a bordo que NO puede ser dañado ni manipulado. Puedes estropear completamente la actualización y siempre recuperarlo usando este bootloader predeterminado.

Así que técnicamente, tu receptor no está brickeado a menos que hayas dañado el hardware en sí.

Pero para argumentar, usemos la palabra "bricked" o "soft-bricked" para un receptor que no está en orden de funcionamiento y no se comporta como se esperaba.

Sigue los pasos siguientes muy de cerca para recuperar tu receptor "brickeado".

1. Asegúrate de que tu receptor solo se enciende con una LiPo conectada.
    - Si tu receptor se enciende solo con el USB conectado, mueve el cable de 5v del receptor a un pad de 5v que solo se enciende con la LiPo conectada.
        - Toma un multímetro en modo voltímetro DC.
        - Enchufa el USB a tu controlador de vuelo. Desconecta la LiPo.
        - Sondea/comprueba cada uno de los pads de 5v en el controlador de vuelo.
        - Los pads de 5v que marcan 0v en el multímetro son pads que solo se encenderán cuando una LiPo esté conectada.
        - Suelda el 5v de tu receptor en este pad.
    - Si en los pasos anteriores no eres capaz de encontrar un pad de 5v adecuado para este procedimiento, sigue lo siguiente:
        - Desconecta el cable de 5v del receptor del pad de 5v en el controlador de vuelo.
        - Suelda una longitud diferente de cable en cualquiera de los pads de 5v en el controlador de vuelo.
        - Expón una longitud adecuada de conductor de este cable que puedas conectar con el cable de 5v del receptor MÁS ADELANTE.

2. Si has conectado una LiPo del paso anterior, desconéctala. Además, desenchufa el controlador de vuelo de tu ordenador.

3. Prepara el receptor para el modo bootloader.
    - Si tu receptor tiene pads de boot, puéntealos entre sí con soldadura.
    - Si tu receptor tiene un botón, usa una pinza de cocodrilo para mantener el botón pulsado.
    - Si tu receptor solo tiene un pad de Boot, conéctalo a un pad de Ground.

    <figure markdown>
    ![betafpv Lite](../assets/images/betaFPVrxLite.png)
    <figcaption>Ejemplo de receptor con pad de Boot</figcaption>
    </figure>

    <figure markdown>
    ![betafpv SuperD](../assets/images/BetaFPVSuperD.png)
    <figcaption>Ejemplo de receptor con botón de Boot</figcaption>
    </figure>

    !!! warning "AVISO"
        Aunque el LED de tu receptor solo se esté encendiendo de forma fija, NO te saltes este paso para asegurarte de que el receptor está realmente en su estado Bootloader.

4. Conéctate a Betaflight o INAV Configurator y asegúrate de haber [configurado tu FC](receivers/configuring-fc.md) correctamente para uso con ExpressLRS. Establece `Telemetry` en **disabled** por ahora.

5. ++"Save & Reboot"++. Cierra Betaflight Configurator. Además, cierra cualquier otra app que potencialmente esté usando puertos COM.

    !!! info "Cura Slicer"
        Descubrimos que Cura Slicer y posiblemente otras como ella mantienen un puerto COM abierto u ocupado, impidiendo el flasheo/recuperación exitosos mediante Passthrough.

6. Desenchufa y vuelve a enchufar el cable USB. Esto asegurará que el controlador de vuelo tiene una conexión fresca al ordenador y que el puerto COM no está ocupado ni en uso.

7. En el ExpressLRS Configurator, selecciona la versión de firmware que estás intentando recuperar. Selecciona también tu Device Category y Device Target, junto con tus opciones de firmware habituales.

8. Establece el Flashing Method en `Betaflight Passthrough`.

    <figure markdown>
    ![via Passthrough](../assets/images/Method_RX_Passthrough.png)
    </figure>

9. Haz clic en el botón `Flash`. Espera a que aparezca la línea **PASSTHROUGH DONE** en el Build Log y enciende el receptor. 

    <figure markdown>
    ![Passthrough Done](../assets/images/passthrough-done.jpg)
    </figure>

    ??? tip "¿No ves PASSTHROUGH DONE? (haz clic/toca para expandir)"
        Probablemente te has saltado algunos de los pasos anteriores o has configurado mal tu controlador de vuelo. Vuelve y asegúrate de seguir CADA paso.

    - Conecta la LiPo o retuerce los cables de 5v entre sí para encender el receptor (consulta el paso 1). El LED del receptor debería estar fijo.

    <figure markdown>
    ![BOOTLOADER](../assets/images/LED_ON.gif)
    </figure>

10. Espera a que el proceso termine, con suerte con el mensaje de éxito. De lo contrario, repite el procedimiento anterior o prueba un enfoque diferente (como reflashear mediante el adaptador FTDI/UART).

11. Ahora puedes apagar el controlador de vuelo, y desconectar la LiPo y/o el USB.

12. Retira el puente de soldadura de los pads de boot o la conexión a Ground, o, si tu receptor tiene un botón, retira la pinza de cocodrilo usada para pulsar el botón.

13. Vuelve a encender el receptor para verificar que ha vuelto a su estado de funcionamiento normal.

    <figure markdown>
    ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
    </figure>

### ¿Muro de texto? ¡Aquí hay un video! {#wall-of-text-heres-a-video}

<figure markdown>
<iframe width="640" height="390" src="https://www.youtube.com/embed/jYLwaWBkM_A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## ¿Y el TX? {#what-about-the-tx}

La mayoría de los módulos TX ExpressLRS basados en ESP tienen disponible el procedimiento de flasheo mediante UART o el método de flasheo mediante Passthrough ETX. Usa cualquiera de estos otros métodos para recuperar tu módulo TX basado en ESP. 

Para los módulos TX ExpressLRS basados en STM, existe el método de flasheo mediante STLink.

Los módulos TX ExpressLRS son mucho más difíciles de estropear durante las actualizaciones, más aún si sigues las guías de flasheo oficiales de este sitio web.
