---
template: main.html
description: ExpressLRS can be used with ArduPilot! This guide got you covered with the correct ArduPilot Parameters.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

!!! note "CRSF or MAVLink"
    This page sets up the receiver with the CRSF protocol. To use MAVLink over the ExpressLRS link, for example for a ground station, follow [MAVLink](../software/mavlink.md) instead. It needs different parameters.

## ArduPilot Serial Setup

ArduPilot Firmware must be 4.1 or higher to run CRSF protocol.
As with any serial-based receiver, you need to attach the TX/RX pads to a UART on your flight controller, then enable Serial RX in the corresponding UART in ArduPilot.
In mission planner, you will need to go to the ```config tab -> parameter tree```
```
SERIALx_PROTOCOL = 23 (RCIN)
RSSI_TYPE = 3 (ReceiverProtocol)
```
Our packet rate is different from the ArduPilot CRSF packet rate, and ArduPilot will keep on reporting the mismatch, but recently they have an option to suppress the report. Currently ArduPilot provide a way to suppress this notification with the parameter below. (this will not cause any effect to RC link or telemetry Link.)
```
RC_OPTIONS turn on Bit 9th which is  "Suppress CRSF mode/rate message for ELRS systems".
```
Another bit you should enable on RC_Options is bit 13, the use of 420K baud rate. ExpressLRS receivers use 420K Baudrate to talk to flight controllers.

<figure markdown>
![RC_Options Bitmask](../assets/images/ArduRCOPTIONS.png)
</figure>

Once you have set the parameter above, power-cycle the flight controller by disconnecting and reconnecting your battery and USB. ArduPilot should automatically run with ELRS, but if it fails, set ``RC_PROTOCOLS`` parameter 9th bit to 1 (CRSF option)
 and set the other parameter as below:
```
SERIALx_PROTOCOL = 23 (RCIN)
SERIALx_BAUD = 115
RSSI_TYPE = 3 (ReceiverProtocol)
```

## ArduPilot Flight Modes
The parameter `FLTMODE_CH` (`MODE_CH` on Rover) sets the channel that selects the flight mode.

!!! warning "Copter: do not leave it on channel 5"
    The default is channel 5 on Copter, and channel 8 on Plane and Rover. ExpressLRS uses channel 5 (AUX1) to detect that the model is [armed](../software/switch-config.md#whats-so-important-with-arming). On Copter, always change this parameter.

Channels 6 to 12 have enough positions for all six ArduPilot flight modes, in both the Hybrid and the Wide switch mode. For example, to use channel 12, assign your flight mode switch to channel 12 on the handset and set:
```
FLTMODE_CH=12
```
In these switch modes, channels 15 and 16 carry LQ and RSSI. See [Switch Configs](../software/switch-config.md) for what each channel can do.

## ArduPilot RSSI and Link Quality
To get RSSI and LQ shown in OSD (in %) set:
```
RSSI_TYPE = 3 (ReceiverProtocol)
```

and go to your OSD tab, and place your RSSI and LQ element where you want them to be.

If you feel any delay or lag in the control, check the RX connection to the Flight Controller.
On some Flight Controllers you have to use full DMA supported input pin.

Happy Flying! :airplane:

## Updating the Receiver through ArduPilot

This is a community contribution and has not been tested by the ExpressLRS team. If it does not work for you, update the receiver [via WiFi](receivers/updating.md#via-wifi) instead.

1. Connect the flight controller to your computer via USB, and connect with your ground station (Mission Planner, QGroundControl, etc).
2. Set `SERIAL_PASSTIMO` to the number of seconds you need to start the update. 30 to 60 is a good choice. Passthrough ends when no data arrives from the computer for this long.
3. Make sure the baud rate of each port is set correctly with its `SERIALx_BAUD` parameter. The rates can differ between ports.
4. Set `SERIAL_PASS2` to the number of the serial port the receiver is connected to, e.g. `2` for Telem2/Serial2. It returns to `-1` when passthrough ends.
5. Disconnect the ground station, but leave the USB cable plugged in.
6. Flash the receiver through the COM port of the flight controller.

See the [ArduPilot documentation on serial passthrough](https://ardupilot.org/plane/docs/common-serial-passthrough.html) for details.
