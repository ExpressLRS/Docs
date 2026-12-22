---
template: main.html
description: The LEDs on both the ExpressLRS Receivers and Transmitter Modules are very helpful diagnostic tool in determining the current status of the device.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Receiver/Transmitter LED Status

ExpressLRS uses the LED to communicate the status of the transmitter/receiver.

The conditions and status LED are as follows:

=== "Receiver Single Color LED"
    |                                                                                         | LED Indication                  | Status                                                            |
    |-----------------------------------------------------------------------------------------|---------------------------------|-------------------------------------------------------------------|
    | ![CONNECTED](../assets/images/LED_ON.gif)                                               | Solid on                        | Connected to a transmitter, or bootloader mode enabled            |
    | ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)                     | Double blink then pause         | Binding mode enabled                                              |
    | ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)                  | Slow blink 500ms on/off         | Waiting for connection from transmitter                           |
    | ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif) | Triple blink then pause         | Connected to transmitter but mismatched model-match configuration |
    | ![LEDSEQ_RADIO_FAILED](../assets/images/LEDSEQ_RADIO_FAILED_20_100.gif)                 | Blink 200ms on, 1s off          | Radio chip not detected                                           |
    | ![LEDSEQ_WIFI_UPDATE](../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)                      | Fast blinking 20ms on, 30ms off | WiFi mode enabled                                                 |

=== "Receiver RGB LED"
    |                                                                                     | LED Indication                 | Status                                                            |
    |-------------------------------------------------------------------------------------|--------------------------------|-------------------------------------------------------------------|
    | ![LEDRGB_STARTUP](../assets/images/LEDSEQRGB_STARTUP.gif)                           | Rainbow fade effect            | Starting Up                                                       |
    | ![LEDRGB_WIFI_UPDATE](../assets/images/LEDSEQRGB_WIFI_UPDATE.gif)                   | Green heartbeat                | Web update mode enabled                                           |
    | ![LEDRGB_WAITING_FOR_CONNECTION](../assets/images/LEDSEQRGB_WAITING_TO_CONNECT.gif) | Slow blink 500ms on/off        | Waiting for connection from transmitter                           |
    | ![LEDRGB_RADIO_FAILED](../assets/images/LEDSEQRGB_RADIO_FAILED.gif)                 | Red flashing 100ms on/off      | Radio chip not detected                                           |
    | ![LEDRGB_BINDING_ENABLED](../assets/images/LEDSEQRGB_BINDING.gif)                   | Orange Double blink then pause | Binding mode enabled                                              |
    | ![LEDRGB_MODEL_MISMATCH](../assets/images/LEDSEQRGB_MODEL_MISMATCH.gif)             | Orange Triple blink then pause | Connected to transmitter but mismatched model-match configuration |
    | ![LEDRGB_CONNECTED](../assets/images/LED_RGB_ON.png)                                | Solid single color             | Connected to a transmitter, color indicates packet rate           |
    | ![BOOTLOADER_OR_OFF](../assets/images/LED_RGB_OFF.png)                              | No Light                       | Off or in Bootloader Mode                                         |

    The colors are listed in [Packet Rate Colors](#packet-rate-colors).

=== "Transmitter RGB LED"
    | LED Indication                | Status                                                 |
    |-------------------------------|--------------------------------------------------------|
    | Rainbow fade effect           | Starting Up                                            |
    | Green heartbeat               | Web update mode enabled                                |
    | Blue heartbeat                | Bluetooth joystick enabled                             |
    | Red flashing 100ms on/off     | Radio chip not detected                                |
    | One Orange flash every second | No handset connection                                  |
    | Solid single color            | Connected to receiver, color indicates packet rate     |
    | Fading single color           | No connection to receiver, color indicates packet rate |

    The colors are listed in [Packet Rate Colors](#packet-rate-colors).

## Packet Rate Colors

On hardware with an RGB LED, the color of the LED shows the packet rate. The firmware spreads its list of packet rates over the color wheel, so the colors depend on the radio chip of the device. The brightness follows the transmit power.

### 2.4GHz hardware (SX128x)

| LED Color    | Packet rate |
|--------------|-------------|
| Red          | F1000       |
| Orange       | F500        |
| Yellow       | D500        |
| Yellow-Green | D250        |
| Green        | 500Hz       |
| Cyan         | 333Hz Full  |
| Light Blue   | 250Hz       |
| Blue         | 150Hz       |
| Purple       | 100Hz Full  |
| Magenta      | 50Hz        |

### 900MHz hardware (SX127x)

| LED Color | Packet rate |
|-----------|-------------|
| Red       | 200Hz       |
| Yellow    | 100Hz Full  |
| Green     | 100Hz       |
| Cyan      | 50Hz        |
| Blue      | 25Hz        |
| Magenta   | D50         |

### LR1121 hardware

An LR1121 device has 20 packet rates on ExpressLRS 4.x, so neighboring rates differ only slightly in color:

| LED Color          | Packet rates, in this order                                             |
|--------------------|-------------------------------------------------------------------------|
| Red to green       | 900MHz: K1000 Full, 250Hz, 200Hz Full, 200Hz, 100Hz Full, 100Hz, 50Hz, 25Hz, D50 |
| Cyan to magenta    | 2.4GHz: K1000, DK500, DK250, 500Hz, 333Hz Full, 250Hz, 150Hz, 100Hz Full, 50Hz |
| Pink               | Dual band: X150, X100 Full                                              |

On ExpressLRS 3.x the list of LR1121 packet rates is shorter and in a different order, so the colors do not match this table.
