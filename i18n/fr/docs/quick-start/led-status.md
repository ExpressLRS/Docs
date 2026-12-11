---
template: main.html
description: Les LED des récepteurs et des modules émetteurs ExpressLRS sont un outil de diagnostic très utile pour déterminer le statut actuel de l'appareil.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Statut des LED du récepteur/de l'émetteur {#receivertransmitter-led-status}

ExpressLRS utilise la LED pour communiquer le statut de l'émetteur/récepteur.

Les conditions et la LED de statut sont les suivantes :

=== "Receiver Single Color LED"
    |                                                                                         | Indication LED | Statut |
    |-----------------------------------------------------------------------------------------|---------------------------------|-------------------------------------------------------------------|
    | ![CONNECTED](../assets/images/LED_ON.gif)                                               | Allumé fixe                    | Connecté à un émetteur, ou mode bootloader activé |
    | ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)                     | Double clignotement puis pause | Mode de binding activé |
    | ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)                  | Clignotement lent 500ms on/off | En attente de connexion de l'émetteur |
    | ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif) | Triple clignotement puis pause | Connecté à l'émetteur mais configuration model-match non correspondante |
    | ![LEDSEQ_RADIO_FAILED](../assets/images/LEDSEQ_RADIO_FAILED_20_100.gif)                 | Clignotement 100ms on/off      | Puce radio non détectée |
    | ![LEDSEQ_WIFI_UPDATE](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)                      | Clignotement rapide 25ms on/off| Mode WiFi activé |

=== "Receiver RGB LED"
    |                                                                                     | Indication LED | Statut |
    |-------------------------------------------------------------------------------------|--------------------------------|-------------------------------------------------------------------|
    | ![LEDRGB_STARTUP](../assets/images/LEDSEQRGB_STARTUP.gif)                           | Rainbow fade effect            | Démarrage |
    | ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)                   | Green heartbeat                | Mode de mise à jour web activé |
    | ![LEDRGB_WAITING_FOR_CONNECTION](../assets/images/LEDSEQRGB_WAITING_TO_CONNECT.gif) | Slow blink 500ms on/off        | En attente de connexion de l'émetteur |
    | ![LEDRGB_RADIO_FAILED](../assets/images/LEDSEQRGB_RADIO_FAILED.gif)                 | Red flashing 100ms on/off      | Puce radio non détectée |
    | ![LEDRGB_BINDING_ENABLED](../assets/images/LEDSEQRGB_BINDING.gif)                   | Orange double clignotement puis pause | Mode de binding activé |
    | ![LEDRGB_MODEL_MISMATCH](../assets/images/LEDSEQRGB_MODEL_MISMATCH.gif)             | Orange triple clignotement puis pause | Connecté à l'émetteur mais configuration model-match non correspondante |
    | ![LEDRGB_CONNECTED](../assets/images/LED_RGB_ON.png)                                | Solid single color             | Connecté à un émetteur, la couleur indique le débit de paquets           |
    | ![BOOTLOADER_OR_OFF](../assets/images/LED_RGB_OFF.png)                              | No Light                       | Éteint ou en Bootloader Mode |

    | Couleur LED | Débit de paquets 2.4GHz (Hz) | Débit de paquets 915/868MHz (Hz) |
    |--------------|-------------------------|-----------------------------|
    | Rouge | F1000                   | 200                         |
    | Jaune | F500                    |                             |
    | Jaune-vert | D500                    | 100 Full                    |
    | Vert | D250                    | 100                         |
    | Cyan         | 333 Full                |                             |
    | Bleu clair | 500                     | 50                          |
    | Bleu | 250                     | 25                          |
    | Bleu-violet | 150                     |                             |
    | Violet | 100 Full                | D50                         |
    | Magenta      | 50                      |                             |
    
=== "Transmitter RGB LED"
    | Indication LED | Statut |
    |-------------------------------|--------------------------------------------------------|
    | Rainbow fade effect           | Démarrage |
    | Green heartbeat               | Mode de mise à jour web activé |
    | Blue heartbeat                | Joystick Bluetooth activé |
    | Red flashing 100ms on/off     | Puce radio non détectée |
    | One Orange flash every second | Pas de connexion à la radiocommande |
    | Solid single color            | Connecté au récepteur, la couleur indique le débit de paquets |
    | Fading single color           | Pas de connexion au récepteur, la couleur indique le débit de paquets |

    | Couleur LED | Débit de paquets 2.4GHz (Hz) | Débit de paquets 915/868MHz (Hz) |
    |--------------|-------------------------|-----------------------------|
    | Rouge | F1000                   | 200                         |
    | Jaune | F500                    |                             |
    | Jaune-vert | D500                    | 100 Full                    |
    | Vert | D250                    | 100                         |
    | Cyan         | 333 Full                |                             |
    | Bleu clair | 500                     | 50                          |
    | Bleu | 250                     | 25                          |
    | Bleu-violet | 150                     |                             |
    | Violet | 100 Full                | D50                         |
    | Magenta      | 50                      |                             |
