---
template: main.html
description: Lass deinen ExpressLRS-Empfänger mit deinem Flugcontroller verbinden.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! tip "Heißer Tipp"
    Vom Hersteller vorgeschlagene Empfänger-UARTs oder UARTs, die für Empfänger zugewiesen sind, haben normalerweise einen Pull-down-Widerstand zur Unterstützung von SBUS (RX-Pad-Inversion), was zu FIXEN LEDs auf ESP-basierten ExpressLRS-Empfängern führt. Es ist am besten, diese UARTs zu vermeiden, außer du kennst deine UARTs.

!!! tip "Tipp!"
    KISS-FCs beschriften ihre UARTs möglicherweise anders. Möglicherweise musst du den RX-Pin an einen RX-Pad und den TX-Pin an einen TX-Pad verdrahten. Prüfe immer deine FC-Verdrahtungsanleitung/dein FC-Handbuch.

## Einleitung {#introduction}

UART-basierte ExpressLRS-Empfänger verwenden das CRSF-Serielle-Protokoll, um mit einem Flugcontroller zu kommunizieren. Dieses Protokoll verwendet zwei Pins: einen für die Control-Signale und den anderen für die Telemetrie-Signale. Stell es dir als zweispurige Autobahn ohne Gegenverkehr vor.

Hier ist ein typisches Pinout eines ExpressLRS-Empfängers, das anzeigt, mit welchen Flugcontroller-Pads jeder Pin verbunden werden sollte:

<figure markdown>
![HM2400-Anschluss](../../assets/images/EPWiring.png)
</figure>

Der TX-Pin eines ExpressLRS-Empfängers sendet oder überträgt die Control-Signale, die er vom Radio empfangen hat, an den Flugcontroller. Der RX-Pin eines ExpressLRS-Empfängers hingegen nimmt die Telemetriedaten (wie Batteriespannung, Stromverbrauch, GPS-Koordinaten und/oder Fahrzeughaltung) vom Flugcontroller entgegen, um sie an das Radio-Handset zurückzusenden.

??? Tip "Was ist ein UART? (klicken/antippen zum Erweitern)"
    Ein UART ist ein Paar aus RX- und TX-Pads auf dem Flugcontroller. Es ist üblich, ihn als die USB-Ports deines Flugcontrollers zu bezeichnen, an denen du verschiedene Peripheriegeräte wie ein GPS oder einen Empfänger anschließen kannst. Nur ein Gerät kann einen UART belegen, und er kann nur eine Funktion ausführen.

    R3 und T3 gehören zu UART3; RX2 und TX2 gehören zu UART2. Flugcontroller-Hersteller beschriften ihre UARTs unterschiedlich. Manche verwenden einfach "R" und "T"gefolgt von der UART-Nummer. Andere verwenden "RX" und "TX"gefolgt von der UART-Nummer.

    __UART__ ist die Abkürzung für Universal Asynchronous Receiver/Transmitter

## Anschluss eines Empfängers {#connecting-a-receiver}

Da du jetzt einige Grundinformationen hast, schließe deinen Empfänger an einen freien UART auf deinem Flugcontroller an. Prüfe in deinem Flugcontroller-Verdrahtungshandbuch, welche UARTs du verwenden kannst.

- Der GND- oder G-Pad sollte mit einem beliebigen Ground-Pad auf dem Flugcontroller (FC) verbunden werden
- Der VCC- oder 5-Pad sollte mit einem beliebigen 5v- (oder 4v5-) Pad auf dem Flugcontroller (FC) verbunden werden
- Der TX- oder T-Pad sollte mit einem RX-Pad derselben UART-Nummer verbunden werden, wo sich der RX- oder R-Draht auf dem Flugcontroller (FC) befindet
- Der RX- oder R-Pad sollte mit einem TX-Pad derselben UART-Nummer verbunden werden, wo sich der TX- oder T-Draht auf dem Flugcontroller (FC) befindet

<figure markdown>
![Verdrahtung vom Empfänger zum FC](../../assets/images/receiver-wiring-to-FC.png)
</figure>

Prüfe auf Kurzschlüsse zwischen den Pads und reinige Flux oder Lötmittel-Rückstände, wenn du den Empfänger selbst gelötet hast. 

!!! warning "Nicht so schnell!"
    Isoliere den Empfänger noch nicht mit Schrumpfschlauch und verstau ihn nicht. Wir müssen zuerst einige Vorabtests durchführen!

Stelle sicher, dass keine Kurzschlüsse in deiner Verdrahtung sind, und schalte den Empfänger ein.

- Am besten versorgst du den Flugcontroller mit einer LiPo, um sicherzustellen, dass der Empfänger unter flugbereiten Bedingungen normal funktioniert. 
- Es ist wichtig, sicherzustellen, dass keine Kurzschlüsse in deiner Verdrahtung sind, BEVOR du das System einschaltest.

Beobachte die Empfänger-LED. Sie sollte eines dieser Verhaltensweisen zeigen:

|| LED-Anzeige | Status |
|---|---|---|
|![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)| Langsames Blinken 500ms an/aus | Wartet auf Verbindung vom Sender |
|![LEDSEQ_BINDING](../../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)| Doppeltes Blinken dann Pause | Binding-Modus ist aktiv |
|![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)| Schnelles Blinken 25ms an/aus | WiFi-Modus hat gestartet. Startet nach 60s. |
|![CONNECTED](../../assets/images/LED_ON.gif)| Fix an | Bootloader-Modus ist aktiv |

Wenn der Empfänger eine RGB-LED verwendet (z. B. Foxeer LNA, BetaFPV SuperD, Happymodel EP Dual), kann das beobachtet werden:

| LED-Anzeige | Status |
|---|---|
| Regenbogen-Fade-Effekt | Startet |
| Langsames Blinken 500ms an/aus | Wartet auf Verbindung vom Sender |
| Oranges doppeltes Blinken dann Pause | Binding-Modus aktiviert |
| Grüner Heartbeat | WiFi-Modus hat gestartet. Startet nach 60s  |

Wenn die Empfänger-LED überhaupt nicht aufgeht, trenne schnell die Stromversorgung und prüfe deine Verdrahtung.

Wenn dein Empfänger die RGB-LED hat (z. B. Foxeer LNA, BetaFPV SuperD, Happymodel EP Dual) und die Empfänger-LED nicht aufgeht, obwohl du sichergestellt hast, dass er richtig verdrahtet ist, könnte das bedeuten, dass sich der Empfänger im Bootloader-Modus befindet.

Wenn deine Empfänger-LED aufgeht, aber nur ein fixes Licht ist, befindet sie sich im Bootloader-Modus, wie die Tabelle oben zeigt.

??? danger "Mein Empfänger ist im Bootloader-Modus! (klicken/antippen zum Erweitern)"

    Hier sind die Dinge, die du tun kannst, wenn sich der Empfänger im Bootloader-Modus befindet:

    1. Prüfe, ob der Boot-Knopf am Empfänger gedrückt wird oder ob er beschädigt ist.
        - Wenn der Knopf gedrückt oder gezwängt wird, behebe die Ursache des Drückens oder Zwängens. Schrumpfschlauch kann manchmal einen Knopf am Empfänger drücken.
        - Wenn der Knopf beschädigt ist, entferne den Knopf oder ersetze den Empfänger durch einen besseren. Ziehe in Betracht, den Verkäufer um einen Ersatz zu bitten.

    2. Wenn der Empfänger keinen Boot-Knopf hat sondern einen Boot-Pad, prüfe, ob der Boot-Pad nicht mit einem Ground-Pad verbunden ist. 
        - Wenn der Boot-Pad mit einem Ground-Pad verbunden ist, trenne oder entferne die Verbindung.

    3. Trenne die RX- und TX-Drähte des Empfängers vom Flugcontroller. Verbinde die Stromversorgung der Drohne oder des Flugzeugs erneut an. Beobachte die LED am Empfänger noch einmal.
        - Wenn sie langsam zu blinken beginnt (500ms-Blink-Muster), musst du die Empfänger-Verdrahtung auf einen anderen UART verlegen.
        - Wenn der andere UART von einem anderen Peripheriegerät belegt ist, trenne es und tausche die Plätze mit dem Empfänger.
        - Wenn es keinen anderen Full-UART gibt, kannst du versuchen, einen Pull-up-Widerstand zu verdrahten: Schließe einen Widerstand (300 Ohm bis 1k Ohm; ein niedrigerer Wert ist wirksamer) zwischen den RX-Pad dieses UARTs und einen 5v- oder 3.3v-Pad an, wie unten gezeigt:        

        <figure markdown>
        ![ExpressLRS Pull-up](../../assets/images/pull-up.png)
        </figure>

    4. Wenn du eines der Digital-FPV-Systeme wie die DJI-FPV-Air-Unit, Caddx Vista oder DJI-O3-Air-Unit verwendest und du alle sechs Drähte an deinen Flugcontroller verdrahtet oder angeschlossen hast, musst du den SBUS-/DJI-HDL-Draht entfernen.

Wenn dein Empfänger sich normal verhält (d. h. nicht im Bootloader-Modus ist), kannst du dein Flugzeug ausschalten und zum nächsten Schritt übergehen: [Konfigurieren deines Flugcontrollers](../receivers/configuring-fc.md)
