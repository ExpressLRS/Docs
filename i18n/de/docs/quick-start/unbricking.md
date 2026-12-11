---
template: main.html
description: Wiederherstellungsanleitung für soft-gebrickte ESP-basierte ExpressLRS-Empfänger mit dem werkseitigen Bootloader.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## HILFE, ICH HABE MEINEN RX GEBRICKT! {#help-i-bricked-my-rx}

Ein tiefes Durchatmen, ruhiger werden, entspannen.

ALLE ESP-basierten Empfänger haben ab Werk einen Bootloader vorinstalliert, der NICHT beschädigt oder manipuliert werden kann. Du kannst das Upgrade komplett vermasseln und es immer mit diesem Standard-Bootloader zurückbekommen.

Technisch gesehen ist dein Empfänger also nicht gebrickt, es sei denn, du hast die Hardware selbst beschädigt.

Aber der Argumentation halber verwenden wir das Wort "gebrickt" oder "soft-gebrickt" für einen Empfänger, der nicht in Betrieb ist und sich nicht wie erwartet verhält.

Folge den Schritten unten sehr genau, um deinen "gebrickten" Empfänger wiederherzustellen.

1. Stelle sicher, dass dein Empfänger nur mit angeschlossener LiPo hochfährt.
    - Wenn dein Empfänger nur mit angeschlossenem USB hochfährt, verlege den 5v-Draht des Empfängers an einen 5v-Pad, der nur mit angeschlossener LiPo hochfährt.
        - Nimm ein Multimeter im DC-Voltmeter-Modus.
        - Stecke USB an deinen Flugcontroller. Trenne die LiPo.
        - Teste/prüfe jeden der 5v-Pads im Flugcontroller.
        - Die 5v-Pads, die auf dem Multimeter 0v anzeigen, sind Pads, die nur hochfahren, wenn eine LiPo angeschlossen ist.
        - Löte den 5v-Draht deines Empfängers an diesen Pad.
    - Wenn du in den obigen Schritten keinen für diese Prozedur geeigneten 5v-Pad finden kannst, folge dem unten:
        - Trenne den 5v-Draht des Empfängers vom 5v-Pad auf dem Flugcontroller.
        - Löte ein Drahtstück anderer Länge an einen beliebigen der 5v-Pads auf dem Flugcontroller an.
        - Entblöße eine geeignete Länge Leiter dieses Drahts, den du SPÄTER mit dem 5v-Draht des Empfängers verbinden kannst.

2. Wenn du im vorherigen Schritt eine LiPo angeschlossen hast, trenne sie. Ziehe außerdem den Flugcontroller vom Computer ab.

3. Bereite den Empfänger für den Bootloader-Modus vor.
    - Wenn dein Empfänger Boot-Pads hat, überbrücke sie mit Lötzinn.
    - Wenn dein Empfänger einen Knopf hat, verwende eine Krokodilklemme, um den Knopf gedrückt zu halten.
    - Wenn dein Empfänger nur einen Boot-Pad hat, verbinde ihn mit einem Ground-Pad.

    <figure markdown>
    ![betafpv Lite](../assets/images/betaFPVrxLite.png)
    <figcaption>Beispiel-Empfänger mit Boot-Pad</figcaption>
    </figure>

    <figure markdown>
    ![betafpv SuperD](../assets/images/BetaFPVSuperD.png)
    <figcaption>Beispiel-Empfänger mit Boot-Knopf</figcaption>
    </figure>

    !!! warning "Hinweis"
        Selbst wenn die Empfänger-LED nur fix leuchtet, ÜBERSPRINGE NICHT diesen Schritt, um sicherzustellen, dass sich der Empfänger tatsächlich in seinem Bootloader-Zustand befindet.

4. Verbinde dich mit dem Betaflight- oder INAV-Configurator und stelle sicher, dass du deinen [FC](receivers/configuring-fc.md) für die ExpressLRS-Nutzung richtig konfiguriert hast. Setze `Telemetry` vorerst auf **disabled**.

5. ++"Save & Reboot"++. Schließe den Betaflight-Configurator. Schließe außerdem alle anderen Apps, die möglicherweise COM-Ports verwenden.

    !!! info "Cura Slicer"
        Wir haben festgestellt, dass Cura Slicer und möglicherweise andere wie es einen COM-Port offen oder belegt halten und so ein erfolgreiches Flashen/wiederherstellen via Passthrough verhindern.

6. Ziehe das USB-Kabel ab und stecke es wieder an. Dies stellt sicher, dass der Flugcontroller eine frische Verbindung zum Computer hat und der COM-Port nicht belegt oder in Gebrauch ist.

7. Wähle im ExpressLRS-Configurator die Firmware-Version, die du wiederherzustellen versuchst. Wähle auch deine Device Category und dein Device Target sowie deine üblichen Firmware-Optionen.

8. Setze die Flashing Method auf `Betaflight Passthrough`.

    <figure markdown>
    ![via Passthrough](../assets/images/Method_RX_Passthrough.png)
    </figure>

9. Klicke auf die `Flash`-Schaltfläche. Warte, bis die Zeile **PASSTHROUGH DONE** im Build-Log erscheint, und schalte den Empfänger ein. 

    <figure markdown>
    ![Passthrough Done](../assets/images/passthrough-done.jpg)
    </figure>

    ??? tip "PASSTHROUGH DONE nicht zu sehen? (klicken/antippen zum Erweitern)"
        Du hast wahrscheinlich einige der obigen Schritte übersprungen oder deinen Flugcontroller falsch konfiguriert. Gehe zurück und stelle sicher, dass du JEDEN Schritt befolgst.

    - Schließe die LiPo an oder verdrille die 5v-Drähte, um den Empfänger einzuschalten (siehe Schritt 1). Die Empfänger-LED sollte fix sein.

    <figure markdown>
    ![BOOTLOADER](../assets/images/LED_ON.gif)
    </figure>

10. Warte, bis der Prozess fertig ist, hoffentlich mit der Success-Nachricht. Wiederhole andernfalls die obige Prozedur oder versuche einen anderen Ansatz (wie das Neuflashen via FTDI-/UART-Adapter).

11. Du kannst den Flugcontroller jetzt ausschalten und LiPo und/oder USB trennen.

12. Entferne die Boot-Pad-Überbrückung oder die Verbindung zu Ground, oder entferne, wenn dein Empfänger einen Knopf hat, die Krokodilklemme, die zum Drücken des Knopfs verwendet wurde.

13. Schalte den Empfänger erneut ein, um zu überprüfen, dass er wieder in seinem normalen Arbeitszustand ist.

    <figure markdown>
    ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
    </figure>

### Textwand? Hier ist ein Video! {#wall-of-text-heres-a-video}

<figure markdown>
<iframe width="640" height="390" src="https://www.youtube.com/embed/jYLwaWBkM_A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## Was ist mit dem TX? {#what-about-the-tx}

Die meisten ESP-basierten ExpressLRS-TX-Module haben entweder die via-UART-Flash-Prozedur oder die via-ETX-Passthrough-Flash-Methode verfügbar. Verwende eine dieser anderen Methoden, um dein ESP-basiertes TX-Modul wiederherzustellen. 

Für STM-basierte ExpressLRS-TX-Module gibt es die via-STLink-Flash-Methode.

ExpressLRS-TX-Module sind viel schwerer während der Updates zu vermasseln, insbesondere wenn du den offiziellen Flash-Anleitungen auf dieser Website folgst.
