---
template: main.html
description: ExpressLRS supports PWM output without the need of converters.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

ExpressLRS receivers with PWM outputs drive servos and ESCs directly, without a flight controller. This page covers only receivers with native PWM output, not receivers attached to external CRSF to PWM converters such as the [CRServoF](https://github.com/CapnBry/CRServoF/) or [Matek CRSF-PWM-C](http://www.mateksys.com/?portfolio=crsf-pwm).

## Minimal Setup { #recommended-setup }

A PWM receiver works without any configuration. After [binding](../quick-start/binding.md), Output 1 follows CH1, Output 2 follows CH2 and so on, each with a standard 50Hz servo signal. Only three things need your attention; everything else on this page is optional.

**1. Pick the packet rate for the number of outputs you use**

<div class="grid" markdown>

<div class="card" markdown>

**Up to 4 outputs**

---

Any packet rate and switch mode works. Outputs 1-4 use CH1-CH4, which always have the full 1024 positions.

Nothing has to be changed in the Lua script.

</div>

<div class="card" markdown>

**More than 4 outputs**

---

1. Select a Full Res packet rate in the Lua script: `100Hz Full` (900MHz and 2.4GHz) or `333Hz Full` (2.4GHz only). Every output then gets a channel with 1024 positions.
2. Set the switch mode to the number of channels you need: `8ch`, `12ch Mixed` or `16ch Rate/2`.
3. On ExpressLRS 4.x, set `Arm using` to `Switch` in the EdgeTX Model Setup, so CH5 is free for a servo. On ExpressLRS 3.x, see [Using Output 5](#using-output-5).

</div>

</div>

**2. Check the failsafe of the throttle**

Only Output 3 stops the motor on a lost link by default. If your throttle is on another output, set its [Failsafe Pos](#failsafe-pos).

**3. Set up an arm switch**

The model also works without one, but the link is only fully protected when it is armed. See [Arming](#arming).

## Arming

The outputs of a PWM receiver work the same whether the link is armed or not, so a plane or car can be operated without ever arming. Arming is still recommended, because it changes how the transmitter behaves:

* With Dynamic Power enabled, the transmitter only raises its power to the maximum on lost telemetry or a disconnect when it is armed.
* The buttons of the transmitter module are locked when armed, so the link cannot be interrupted by accident.

To arm, use a 2-position switch:

| ExpressLRS version | Setup |
|---|---|
| ExpressLRS 4.x | Set `Arm using` to `Switch` in the EdgeTX Model Setup and select the switch there. CH5 stays free. |
| ExpressLRS 3.x | Put the switch on CH5, with the low position as disarmed and the high position as armed. |

Arm before you fly or drive, and disarm afterwards. [What's so important with Arming?](../software/switch-config.md#whats-so-important-with-arming) lists everything that depends on it.

## Channel Resolution

Resolution is the number of positions a channel can take. The more positions, the smoother a servo moves.

### Full Res modes

With a Full Res packet rate (`100Hz Full` or `333Hz Full`, since 3.0.0), every channel has 1024 positions, so a servo on any output moves as smoothly as one on a stick. The switch mode sets how many channels are sent:

| Switch mode | Channels | Positions |
|---|---|---|
| 8ch | CH1-CH8 | 1024 |
| 12ch Mixed | CH1-CH12 | 1024 |
| 16ch Rate/2 | CH1-CH16 | 1024 |

CH5 has a special role, see [Using Output 5](#using-output-5).

### All other packet rates

With any other packet rate, the switch mode is Hybrid or Wide. Only the sticks keep their full resolution:

| Channels | Positions in Hybrid | Positions in Wide | A servo on this channel |
|---|---|---|---|
| CH1-CH4 | 1024 | 1024 | moves smoothly |
| CH5 | 2 | 2 | jumps from one end to the other |
| CH6-CH11 | 6 | 64 (up to 128 on 3.x) | moves in steps |
| CH12 | 16 | 64 (up to 128 on 3.x) | moves in steps |
| CH13-CH16 | - | - | not available for servos |

That is enough for a switch, flaps or retracts. For a servo on a slider or knob, or for more than 4 outputs in general, use a Full Res mode.

The table in [Switch Configs](../software/switch-config.md#summary-of-switch-configuration-modes) has more details on every channel in each switch mode.

### Using Output 5

CH5 is the channel ExpressLRS watches to know whether the model is armed. What a servo on Output 5 can do depends on the ExpressLRS version of your transmitter module and receiver, and on the packet rate:

| ExpressLRS version | Packet rate | CH5 | What to do |
|---|---|---|---|
| ExpressLRS 4.x | Full Res | 1024 positions | Set `Arm using` to `Switch` in the EdgeTX Model Setup |
| ExpressLRS 4.x | any other | 2 positions | [Map Output 5](#input) to another input channel |
| ExpressLRS 3.x | Full Res, switch mode 16ch Rate/2 | 1024 positions | Nothing |
| ExpressLRS 3.x | any other | 2 positions | [Map Output 5](#input) to another input channel |

On ExpressLRS 4.x, the other `Arm using` setting is described in [Version 4.0 Arming Options](../quick-start/transmitters/tx-prep.md#version-40-arming-options).

## Output Settings { #channel-mapping-and-failsafe }

Each PWM output has its own row of settings on the [Connections tab](../quick-start/webui.md#connections-tab) of the receiver's WebUI. To open the WebUI, let the receiver go into WiFi mode, see [How to get to the Web UI](../quick-start/webui.md#how-to-get-to-the-web-ui). The mode, the input channel and the inversion can also be set in the [Output Mapping](../quick-start/transmitters/lua-howto.md#output-mapping) folder of the Lua script, with the receiver connected to the transmitter.

<figure markdown>
![default PWM Output webui](../assets/images/web-pwmoutput.png)
<figcaption>PWM output settings in the WebUI of ExpressLRS 4.x</figcaption>
</figure>

The sections below follow the columns from left to right. On ExpressLRS 3.x, the `Stretch` column is replaced by `750us?`, the half pulse width option.

### Output and Features

`Output` is the number of the output pin on the receiver.

`Features` shows what else the pin could be used for besides a servo signal. A badge is a possibility, not the current function: the pin only takes that function once you select the matching entry in the `Mode` column.

| Badge | The pin can also be | Entry in `Mode` |
|---|---|---|
| `TX` | the transmit line of the serial port | `Serial TX` |
| `RX` | the receive line of the serial port | `Serial RX` |
| `I2C` | either of the two I2C lines | `I2C SCL` or `I2C SDA` |
| `SCL`, `SDA` | only this one I2C line | `I2C SCL`, `I2C SDA` |
| `Serial2` | either line of a second serial port (ESP32-based receivers) | `Serial2 RX` or `Serial2 TX` |
| `RX2`, `TX2` | only this one line of the second serial port (ESP32-based receivers) | `Serial2 RX`, `Serial2 TX` |

An output without a badge only offers the servo, On/Off and DSHOT modes. There is no badge for DSHOT. For the serial functions, see [Serial Output](#serial-output).

### Mode { #supported-output-modes }

`Mode` selects the kind of signal on the output:

| Mode | Signal | Used for | Availability |
|---|---|---|---|
| 50Hz, 60Hz, 100Hz, 160Hz, 333Hz, 400Hz | Servo pulses at the selected frequency | Servos and ESCs | all PWM receivers |
| 10kHz Duty | 10kHz PWM with 0-100% duty cycle | Driving a brushed motor FET | all PWM receivers |
| On/Off | Output is high or low | Switching something on and off | all PWM receivers |
| `DShot` | DSHOT300 | Brushless motor ESCs, see [DSHOT Output](#dshot-output) | ESP32-based receivers, since 3.4.0 |
| `DShot 3D` | DSHOT300 with reverse | Reversible brushless motor ESCs, see [DSHOT Output](#dshot-output) | ESP32-based receivers, since 4.0.0 |

Which frequency fits depends on the servo or ESC. Start with 50Hz, the safe default, and only select a higher frequency if the servo or ESC supports it.

Some outputs can also be switched to serial or I2C, see [Serial Output](#serial-output). On some receivers, the outputs that share a pin with the serial port or I2C start in that mode. To connect a servo to such an output, set its `Mode` to a frequency.

### Input

`Input` is the channel from the transmitter that drives the output. By default the mapping is straight through: CH1 goes to Output 1, CH2 to Output 2, etc. Any input channel can be mapped to any output, and the same input can be used for as many outputs as desired. For CH5, see [Using Output 5](#using-output-5).

### Invert

`Invert` reverses the direction of the output around the 1500us center.

### Stretch { #stretch-mode-500-2500us }

Some servos need pulses of roughly 500-2500us to reach their full range of motion. Instead of buying an external "servo stretcher", check `Stretch` for the output (since 4.0.0).

In the Full Res modes, the full travel also needs Extended Limits: enable them in the EdgeTX Model Setup and set Min and Max of the channel on the Outputs page to -125% and 125%. In the Hybrid and Wide switch modes nothing else is needed.

Stretch is useful for servos that must travel up to 180° or 270°, as well as for steering and drag-racing setups where users want more travel than a standard range provides. Intermediate scales (e.g. 150%) are not offered. If you need less than the full stretch, reduce the travel in your transmitter with end points or weights. Stretching does not change the PWM frequency or update rate.

??? info "The exact pulse widths"
	A stretched output covers 476-2523us, centered on 1500us.

	| Switch mode | Channel at -100% to +100% | With Extended Limits |
	|---|---|---|
	| Hybrid, Wide | 476-2523us | no change |
	| Full Res (8ch, 16ch Rate/2, 12ch Mixed) | about 654-2345us | 476-2523us |

	In the Full Res modes, the stretch is applied from the extended channel range (880-2120us) instead of the standard range (988-2012us), which is why a channel at 100% does not reach the end of the stretched range there.

With and without Stretch, these are the pulse width ranges of a servo output:

| Range | Pulse width | Center | ExpressLRS version | How to get it |
|---|---|---|---|---|
| Normal | 988-2012us | 1500us | 3.x and 4.x | Default |
| Extended | 880-2120us | 1500us | 3.x and 4.x | A Full Res packet rate with Extended Limits enabled in EdgeTX |
| Stretched | roughly 500-2500us | 1500us | since 4.0.0 | The Stretch option of the output |
| Half pulse width | 494-1006us | 750us | 3.x only | The half pulse width option of the output. See the note below. |

!!! note "Half pulse width (750us) removed in ExpressLRS 4.0.0"
	The half pulse width option of ExpressLRS 3.x does not exist in 4.x, and the setting is not migrated. After updating, such an output sends normal pulse widths, so recheck your outputs.

	To get the 494-1006us range back on 4.x, enable Stretch for the output and set Weight and Offset on the mixer line of the channel in EdgeTX:

	| Switch mode | Weight | Offset | Also needed |
	|---|---|---|---|
	| Hybrid, Wide | 25% | -73% | - |
	| Full Res (8ch, 16ch Rate/2, 12ch Mixed) | 30% | -89% | Extended Limits enabled, and Min of the channel lowered to -125% on the Outputs page |

	For failsafe, enter the pulse width directly in `Failsafe Pos` in the WebUI (e.g. 750us).

### Failsafe Mode

`Failsafe Mode` selects what the output does when the link is lost:

| Failsafe Mode | The output |
|---|---|
| Set Position | sends the pulse width entered in `Failsafe Pos` |
| No Pulses | stops sending a signal |
| Last Position | holds the last value it received |

A receiver enters failsafe when Link Quality (LQ) drops to 0 or a second has passed without receiving a valid Channels packet, whichever comes first.

### Failsafe Pos

`Failsafe Pos` is the pulse width used by `Set Position`. It accepts 476-2523us on ExpressLRS 4.x and 988-2011us on ExpressLRS 3.x.

The default is 1500us, the center position, for every output except Output 3. Output 3 defaults to the lowest position (880us on ExpressLRS 4.x, 988us on 3.x), because the throttle is usually on CH3.

!!! warning "Throttle on another output"
	If your throttle is not on Output 3, its failsafe is 1500us, which is half throttle on a lost link. Set `Failsafe Pos` of the throttle output to 988us, and set Output 3 to the position you want for the control that is connected there.

The value is an absolute pulse width: it is used as entered, and `Invert` and `Stretch` are not applied to it. On an `On/Off` output, a value above 1500us switches the output on.

Instead of typing the values, you can move all controls to the wanted positions and run `Set Failsafe Pos` in the Lua script. It saves the current position of every output, including any stretch and inversion.

## Startup and ESC Calibration

On startup, no pulses are generated until a transmitter connects. This allows the usual throttle calibration of an ESC, which has to see full throttle as its first signal:

1. Switch on the transmitter and move the throttle stick to full.
2. Power the receiver and the ESC. Once the receiver connects, the first signal the ESC gets is full throttle, and it enters calibration.
3. When the ESC confirms with its beeps, move the throttle stick to minimum.

Remove the propeller first, and check the manual of the ESC for its exact sequence.

## Serial Output

A PWM receiver can also output a [serial protocol](../software/serial-protocols.md), such as CRSF or SBUS. Which pins carry it depends on the receiver:

* **Receivers with a dedicated serial port** (e.g. RadioMaster ER6, ER8, ER8G(V)) output serial on that port. All PWM outputs stay available.
* **On other receivers**, two of the outputs are switched to serial. These are the outputs with the `TX` and `RX` badge in the [Features](#output-and-features) column, usually Outputs 2 and 3. Set their `Mode` as described in [PWM Receiver Serial Pin Selection](../software/serial-protocols.md#pwm-receiver-serial-pin-selection).

<figure markdown>
![RadioMaster ER6 Serial Output](../assets/images/ER6-serial.png)
<figcaption>JST-GH Serial Port on RadioMaster ER6 PWM Receiver</figcaption>
</figure>

In both cases, choose the protocol as described in [Receiver Protocol Selection](../software/serial-protocols.md#receiver-protocol-selection).

!!! warning "Advanced Output Mapping"
	Advanced users can remap serial, I2C, and PWM outputs to any available pin on the [Hardware Layout](../quick-start/webui.md#hardware-layout) page of the receiver's WebUI (the `hardware.html` page on ExpressLRS 3.x). Please ask on the [ELRS Discord](https://discord.gg/dS6ReFY) if you need help configuring non-standard receiver output mapping.

## DSHOT Output

ESP32-based receivers can drive a brushless motor ESC directly with DSHOT300 (since 3.4.0). To enable it, set the `Mode` of the output to `DShot` in the WebUI, or set `Output Mode` in the [Output Mapping](../quick-start/transmitters/lua-howto.md#output-mapping) folder of the Lua script. The option is only listed on outputs that support it.

The channel mapped to the output is the throttle: 1000us stops the motor and 2000us is full throttle. Since 4.0.0 there is also `DShot 3D` for reversible ESCs, where 1500us stops the motor, higher values run it forward and lower values run it in reverse. ESC telemetry (bidirectional DSHOT) is not supported.

!!! warning "Set the failsafe of a DSHOT output"
	The default failsafe position is 1500us for every output except Output 3 (see [Failsafe Pos](#failsafe-pos)). On a `DShot` output that is half throttle. Set `Failsafe Pos` of the output to 988us so the motor stops when the link is lost.
