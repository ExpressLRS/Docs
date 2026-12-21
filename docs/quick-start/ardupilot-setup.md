---
template: main.html
description: ExpressLRS can be used with ArduPilot! This guide got you covered with the correct ArduPilot Parameters.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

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
Another bit you should enable on RC_Options is the use of 420K baud rate. ExpressLRS receivers use 420K Baudrate to talk to flight controllers.

<figure markdown>
![RC_Options Bitmask](../assets/images/ArduRCOPTIONS.png)
</figure>

Once you have set the parameter above, power-cycle the flight controller by disconnecting and reconnecting your battery and USB. ArduPilot should automatically run with ELRS, but if it fails, set ``RC_PROTOCOL`` parameter 9th bit to 1 (CRSF option)
 and set the other parameter as below:
```
SERIALx_PROTOCOL = 23 (RCIN)
SERIALx_BAUD = 115
RSSI_TYPE = 3 (ReceiverProtocol)
```

## ArduPilot Flight Modes
ArduPilot default flight modes channel is channel 8, but ELRS 8 position channel is on channel 12 (in hybrid switch mode). you will need to set your handset to use channel 12 as flight modes and set ArduPilot parameter:
```
FLTMODE_CH=12
```
if you are using Wide Switch mode (only available in ELRS V2 and above), you can use any channel for your 8 flight mode selection (beside channel 15 which is LQ and channel 16 which is RSSI).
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
