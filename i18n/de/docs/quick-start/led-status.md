---
template: main.html
description: Die LEDs an sowohl ExpressLRS-Empfängern als auch TX-Modulen sind ein sehr hilfreiches Diagnosewerkzeug, um den aktuellen Status des Geräts zu bestimmen.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## LED-Status von Empfänger/Sender {#receivertransmitter-led-status}

ExpressLRS verwendet die LED, um den Status des Senders/Empfängers zu kommunizieren.

Die Zustände und die Status-LED sind wie folgt:

=== "Receiver Single Color LED"
    |                                                                                         | LED-Anzeige                  | Status                                                            |
    |-----------------------------------------------------------------------------------------|---------------------------------|-------------------------------------------------------------------|
    | ![CONNECTED](../assets/images/LED_ON.gif)                                               | Fix an                        | Mit einem Sender verbunden oder Bootloader-Modus aktiviert            |
    | ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)                     | Doppeltes Blinken dann pause  | Binding-Modus aktiviert                                              |
    | ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)                  | Langsames Blinken 500ms an/aus| Wartet auf Verbindung vom Sender                           |
    | ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif) | Dreifaches Blinken dann pause | Mit Sender verbunden, aber abweichende Model-Match-Konfiguration |
    | ![LEDSEQ_RADIO_FAILED](../assets/images/LEDSEQ_RADIO_FAILED_20_100.gif)                 | Mittleres Blinken 100ms an/aus| Radio-Chip nicht erkannt                                           |
    | ![LEDSEQ_WIFI_UPDATE](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)                      | Schnelles Blinken 25ms an/aus | WiFi-Modus aktiviert                                                 |

=== "Receiver RGB LED"
    |                                                                                     | LED-Anzeige                 | Status                                                            |
    |-------------------------------------------------------------------------------------|--------------------------------|-------------------------------------------------------------------|
    | ![LEDRGB_STARTUP](../assets/images/LEDSEQRGB_STARTUP.gif)                           | Regenbogen-Fade-Effekt       | Startet                                                       |
    | ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)                   | Grüner Heartbeat             | Web-Update-Modus aktiviert                                           |
    | ![LEDRGB_WAITING_FOR_CONNECTION](../assets/images/LEDSEQRGB_WAITING_TO_CONNECT.gif) | Langsames Blinken 500ms an/aus| Wartet auf Verbindung vom Sender                           |
    | ![LEDRGB_RADIO_FAILED](../assets/images/LEDSEQRGB_RADIO_FAILED.gif)                 | Rotes Blinken 100ms an/aus   | Radio-Chip nicht erkannt                                           |
    | ![LEDRGB_BINDING_ENABLED](../assets/images/LEDSEQRGB_BINDING.gif)                   | Oranges doppeltes Blinken dann Pause | Binding-Modus aktiviert                                              |
    | ![LEDRGB_MODEL_MISMATCH](../assets/images/LEDSEQRGB_MODEL_MISMATCH.gif)             | Oranges dreifaches Blinken dann Pause | Mit Sender verbunden, aber abweichende Model-Match-Konfiguration |
    | ![LEDRGB_CONNECTED](../assets/images/LED_RGB_ON.png)                                | Fixe einfarbige Leuchtung    | Mit Sender verbunden, Farbe zeigt Paketrate an           |
    | ![BOOTLOADER_OR_OFF](../assets/images/LED_RGB_OFF.png)                              | Kein Licht                    | Aus oder im Bootloader-Modus                                         |

    | LED-Farbe   | 2.4GHz-Paketrate (Hz) | 915/868MHz-Paketrate (Hz) |
    |--------------|-------------------------|-----------------------------|
    | Rot         | F1000                   | 200                         |
    | Gelb        | F500                    |                             |
    | Gelbgrün    | D500                    | 100 Full                    |
    | Grün        | D250                    | 100                         |
    | Cyan        | 333 Full                |                             |
    | Hellblau    | 500                     | 50                          |
    | Blau        | 250                     | 25                          |
    | Blau-Violett| 150                     |                             |
    | Violett     | 100 Full                | D50                         |
    | Magenta     | 50                      |                             |
    
=== "Transmitter RGB LED"
    | LED-Anzeige              | Status                                                 |
    |-------------------------------|--------------------------------------------------------|
    | Regenbogen-Fade-Effekt   | Startet                                                |
    | Grüner Heartbeat         | Web-Update-Modus aktiviert                             |
    | Blauer Heartbeat         | Bluetooth-Joystick aktiviert                           |
    | Rotes Blinken 100ms an/aus| Radio-Chip nicht erkannt                             |
    | Ein Oranges Aufleuchten pro Sekunde | Keine Handset-Verbindung                   |
    | Fixe einfarbige Leuchtung| Mit Empfänger verbunden, Farbe zeigt Paketrate an      |
    | Ausfadende einfarbige Leuchtung | Keine Verbindung zum Empfänger, Farbe zeigt Paketrate an |

    | LED-Farbe   | 2.4GHz-Paketrate (Hz) | 915/868MHz-Paketrate (Hz) |
    |--------------|-------------------------|-----------------------------|
    | Rot         | F1000                   | 200                         |
    | Gelb        | F500                    |                             |
    | Gelbgrün    | D500                    | 100 Full                    |
    | Grün        | D250                    | 100                         |
    | Cyan        | 333 Full                |                             |
    | Hellblau    | 500                     | 50                          |
    | Blau        | 250                     | 25                          |
    | Blau-Violett| 150                     |                             |
    | Violett     | 100 Full                | D50                         |
    | Magenta     | 50                      |                             |
