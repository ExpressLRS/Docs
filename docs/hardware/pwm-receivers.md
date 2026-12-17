---
template: main.html
description: ExpressLRS supports PWM output without the need of converters.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

ExpressLRS now supports direct PWM output from receivers. This documentation refers to only receivers with native PWM output, not receivers attached to external CRSF to PWM converters such as the [CRServoF](https://github.com/CapnBry/CRServoF/) or [Matek CRSF-PWM-C](http://www.mateksys.com/?portfolio=crsf-pwm).

## Channel Mapping and Failsafe
The default channel mapping is straight through: CH1 from the TX goes to PWM Output 1, CH2 to Output 2, etc. To change this on ESP-based receivers, allow the receiver to go into WiFi mode then use the WebUI to configure the mapping. Channel remapping can also be done using the Lua script with the receiver connected and in-sync with a TX. Any input channel can be mapped to any output channel, and the same input can be used for as many outputs as desired. 

!!! note "Take Note"
	CH5/Aux1 will still be 1-bit (2 position) when using "Arming via CH5" even on the Full-Res Modes (8ch or 12ch Mixed). If you want full-resolution on CH5/Aux1, switch to "Arming via Switch".
	On 3.x, since you can only Arm via CH5 with CH5 being 1-bit (2-position), you will still need to remap output 5 to use a different input channel.

<figure markdown>
![default PWM Output webui](../assets/images/web-pwmoutput.png)
<figcaption>PWM Output WebUI</figcaption>
</figure>

Failsafe values are set using this UI as well, with values that can range from 476-2523us. Enter the pulse width you want the servo to receive during failsafe; it is used as entered and is not stretched again (if Stretched is enabled for the channel). The Lua `Set Failsafe Pos` command saves the current output position, including any stretch and inversion.

A receiver enters Failsafe when Link Quality(LQ) drops to 0 or a second has passed without receiving a valid Channels packet, whichever comes first.

On startup, no pulses are generated until a transmitter connects, allowing ESC throttle calibration with the standard "raise the throttle before connecting" method. The default failsafe value is 1500us for all channels except Output 3, which defaults to 988us.
## Channel Resolution
With ExpressLRS v3.0's introduction of Full Resolution Modes (e.g. 100Hz Full and 333Hz Full), PWM Receivers now have access to full 10-bit resolution on all PWM output channels. Prior to this, PWM output is subject to the resolution of the ELRS protocol, which means by default there are still only 4x full resolution channels (10-bit CH1-CH4) and 8x switch channels (CH5-CH12). See the table in [Switch Configs](../software/switch-config/) for more information and breakdown of these modes.

ExpressLRS 4.0 also introduced an alternative arming method that takes away the necessity of remapping outputs to skip Channel Input 5 that is used for arming. See [Alternate Arming](../quick-start/transmitters/tx-prep/#version-40-arming-options).

!!! hint "Stretch and resolution"
	In the full-resolution switch modes, the stretch is applied from the full-resolution channel limits (880-2120us) rather than the standard limits (988-2012us). Stretching does not change the PWM frequency or update rate.
## Supported Output Modes
ELRS receivers support the following PWM output modes:

* PWM output frequencies: 50Hz, 60Hz, 100Hz, 160Hz, 333Hz, 400Hz
* Normal pulse width (988-2012us, center 1500us)
* Extended pulse width (880-2120us, center 1500us)
* Stretched pulse width (4.x or newer, 500-2500us, center 1500us), for servos that need a wider pulse range to reach full travel
	* Half pulse width (494-1006us, center 750us) for 3.x. See the note below.
* 10kHz Duty Cycle 0-100% PWM (e.g. for driving a brushed motor FET)

On top of this, outputs can also be set to:

* Binary On/Off (High/Low signal output)
* DSHOT300 (for driving brushless motor ESCs; ESP32-based receivers only)

!!! note "Half pulse width (750us) mode removed"
	Earlier versions included a "half pulse width" (narrow) option with a 494-1006us range centered on 750us. It was replaced by the Stretch option in ExpressLRS 4.0, and the old setting is not migrated automatically, so recheck your outputs after updating. To get the same result, see [Replicating the old 750us mode](#replicating-the-old-750us-half-pulse-width-mode).

## Servos That Need Non-Standard Pulse Widths

### Stretch mode (500-2500us)
Some servos need pulses of roughly 500-2500us to reach their full range of motion. Instead of buying an external "servo stretcher", check the Stretch option for the channel. With Stretch enabled, the typical 880-2120us-equivalent input produces a 690-2340us output pulse. With EdgeTX' Extended Limits enabled, the input would then result in a 500-2500us output pulse.

Stretch is useful for servos that must travel up to 180° or 270°, as well as for steering and drag-racing setups where users want more travel than a standard range provides. Intermediate scales (e.g. 150%) are not offered. If you need less than the full stretch, reduce the travel in your transmitter with end points or weights.
### Replicating the old 750us (half pulse width) mode
The old half pulse width mode produced roughly 500-1000us pulses centered on 750us. You can get the same output with Stretch mode and channel's Mixer Weight and Offset tweaks.

In EdgeTX, on the channel's mixer line set **Weight 24%** and **Offset -75%**.

For failsafe, enter the pulse width directly in the WebUI (e.g. 750us).

## Serial Output
PWM receivers can also output any supported [serial protocol](https://www.expresslrs.org/software/serial-protocols/), such as CRSF or SBUS. [Select the desired output protocol](https://www.expresslrs.org/software/serial-protocols/#receiver-protocol-selection) using the ELRS lua, or on the Model tab in the receiver's WebUI. 
The default pins used for serial output vary by receiver. If your receiver has a dedicated serial port (e.g. RadioMaster ER6, ER8, ER8G(V)), serial output will be over this port. Otherwise, [check the Model tab](https://www.expresslrs.org/software/serial-protocols/#pwm-receiver-serial-pin-selection) in the receiver's WebUI to see which pins can be mapped to Serial TX and RX (usually Ch2 and Ch3). 

<figure markdown>
![RadioMaster ER6 Serial Output](../assets/images/ER6-serial.png)
<figcaption>JST-GH Serial Port on RadioMaster ER6 PWM Receiver</figcaption>
</figure>

!!! warning "Advanced Output Mapping"
	Advanced users can remap serial, I2C, and PWM outputs to any available pin using the hardware.html page in the receiver's WebUI. Please ask on the [ELRS Discord](https://discord.gg/dS6ReFY) if you need help configuring non-standard receiver output mapping. 
