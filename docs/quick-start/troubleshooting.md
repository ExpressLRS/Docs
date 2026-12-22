---
template: main.html
description: Stuck on your ExpressLRS setup? Find your symptom and its fix - connection, telemetry, the Lua script, flashing, and updating to ExpressLRS 4.x.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

This page lists symptoms and their fixes. For general questions about hardware, updating, binding and link quality, see the [FAQ](../faq.md).

**Jump to:** [Connection and stick inputs](#general-troubleshooting) · [Telemetry and OSD](#telemetry-and-osd) · [Lua script](#troubleshooting-the-lua-script) · [Flashing and updating](#flashingupdating) · [After updating to ExpressLRS 4.x](#after-updating-to-expresslrs-4x) · [Known bugs fixed by an update](#known-bugs-fixed-by-an-update)

!!! tip "Count your telemetry sensors first"
    Several fixes below depend on how many telemetry sensors your radio finds (Model → Telemetry → Discover new sensors). The ten link sensors, such as `RQly` and `1RSS`, come from the ExpressLRS link itself. Sensors beyond those ten normally come from the flight controller.

## Connection and stick inputs { #general-troubleshooting }

<div class="faq-item" markdown>

### My receiver does not bind or connect

The receiver LED keeps blinking slowly while the radio is on. After about 60 seconds without a connection it blinks fast, because the receiver has switched to WiFi mode; power-cycle it before you try again. Check these in order:

- **Version:** the TX module and the receiver need the same major version, which is the first number.
- **Binding Phrase:** it must be exactly the same on both sides, including upper and lower case.
- **Regulatory Domain:** it must be the same on both sides.
- **No Binding Phrase on the receiver:** put the receiver into Bind Mode, where the LED blinks twice and then pauses. Then press `Bind` in the Lua script.
- **The receiver forgets its binding after a power-cycle:** set `Bind Storage` to `Persistent`.

If the LED blinks three times and then pauses, the receiver is connected but has a Model Mismatch. See [I'm bound and see more than 10 telemetry sensors, but I get no stick inputs](#my-rx-and-tx-are-bound-and-im-getting-more-than-10-telemetry-sensors-on-my-radio-but-im-not-getting-stick-inputs).

More: [Binding: Compatibility Check](binding.md#compatibility-check) · [Traditional Binding](binding.md#traditional-binding) · [Bind Storage](transmitters/lua-howto.md#bind-storage) · [LED Status](led-status.md)

</div>

<div class="faq-item" markdown>

### The receiver LED is solid, but I have no stick inputs or RSSI on the radio { #i-think-my-receiver-and-transmitter-are-bound-as-the-led-on-the-receiver-is-solid-but-i-do-not-have-stick-inputs-or-rssi-on-the-radio }

You are not bound. Your receiver is probably in bootloader mode. Receivers with an RGB LED show no light at all in bootloader mode.

- Make sure the boot pads are no longer bridged if you flashed it via passthrough, and that nothing presses the boot button. Heat shrink can press it.
- Turn off your radio. If the LED is still solid and the boot pads are not bridged, the UART the receiver is wired to is putting it into bootloader mode. This is mostly caused by a pull-down resistor on the flight controller's RX pad, which is there to help with SBUS inversion. To verify, disconnect the receiver's RX and TX wires from the flight controller. The LED should now blink slowly, and after about 60 seconds blink fast to show that it is in WiFi mode. You then have two options:
    - Move the receiver to another free UART.
    - If there is no other UART, wire a resistor of 300 Ohm to 1k Ohm between a 3.3v pad and the flight controller's RX pad (the one the receiver's TX wire connects to).
- With DJI air units, remove the SBUS/DJI HDL wire.
- If the LED is still solid with the TX and RX wires removed, the receiver is probably soft-bricked by a WiFi update that did not finish. Follow the [Unbricking](unbricking.md) procedure.

More: [Receiver Wiring](receivers/wiring-up.md#connecting-a-receiver) · [LED Status](led-status.md)

</div>

<div class="faq-item" markdown>

### I'm bound, but the flight controller does not respond, and I only see 10 telemetry sensors { #my-rx-and-tx-are-bound-but-fc-is-not-responding-to-inputs-and-i-can-only-see-10-telemetry-sensors }

The receiver is not talking to the flight controller.

- Check that the receiver is wired correctly and that the RX and TX wires are not swapped.
- Check the Serial RX configuration of the flight controller.
- Make sure the UART is not inverted and is in full-duplex mode. You can also try a different UART.

More: [Configuring the FC](receivers/configuring-fc.md#serial-rx-setup)

</div>

<div class="faq-item" markdown>

### I'm bound and see more than 10 telemetry sensors, but I get no stick inputs { #my-rx-and-tx-are-bound-and-im-getting-more-than-10-telemetry-sensors-on-my-radio-but-im-not-getting-stick-inputs }

- **Model Mismatch:** the receiver LED blinks three times, then pauses. With the receiver connected, open the Lua script and do one of these:
    - To use Model Matching with this model, set `Model Match` to `Off`, then back to `On`.
    - To not use it, set `Model Match` to `Off`. If it already is `Off`, set it to `On`, wait a second, then set it back to `Off`.
- **The model arms, but ignores the sticks:** this can be a bug in the flight controller firmware. See [Known bugs fixed by an update](#known-bugs-fixed-by-an-update).
- **`RCVR_INVERT_TX` is enabled:** this firmware option is only for flight controllers that have no free UART except an SBUS pad. See [Output Inverting](firmware-options.md#output-inverting).
- **R9MM and R9 Mini receivers:** make sure `USE_R9MM_R9MINI_SBUS` is not enabled.

More: [Model Matching](../software/model-config-match.md)

</div>

<div class="faq-item" markdown>

### I need to plug in two or three times before I get a link, and the receiver LED is dim { #i-need-to-plug-my-fc-a-secondthird-time-before-i-get-a-bind-the-led-on-the-receiver-is-dim-when-i-power-it-up }

Update the receiver to the latest firmware. A batch of Happymodel receivers shipped with voltage regulators (marked SDG) that could not handle the current draw during boot. The firmware works around this; see this [PR](https://github.com/ExpressLRS/ExpressLRS/pull/928).

</div>

<div class="faq-item" markdown>

### My Blackbox log has stepping on the RC trace

Disable the ADC Filter in the Hardware settings of your radio.

More: [Radio Preparation: ADC Filter](transmitters/tx-prep.md#adc-filter)

</div>

## Telemetry and OSD

<div class="faq-item" markdown>

### I have stick inputs, but only 10 telemetry sensors { #my-rx-and-tx-are-bound-and-im-getting-stick-inputs-but-i-can-only-get-10-telemetry-sensors }

The flight controller is not sending telemetry to the receiver.

- Enable the Telemetry feature in the flight controller configuration.
- Check that the receiver's RX pad is connected to the TX pad of the same UART as the receiver's TX wire.
- Delete the sensors on the radio and discover them again. A higher `Telem Ratio` makes this faster.
- If none of this helps, update the flight controller firmware to a version that supports at least version 2 of the CRSF protocol.

More: [Before First Flight: Telemetry](pre-1stflight.md#telemetry)

</div>

<div class="faq-item" markdown>

### There is no C in the top right corner of the Lua script, and I get no telemetry { #there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio }

Make sure `Telem Ratio` is not set to `Off`. Set it to `Std`, or to any other value.

</div>

<div class="faq-item" markdown>

### "Telemetry Lost" and "Telemetry Recovered" keep repeating { #i-am-getting-telemetry-lostrecovered-and-is-getting-annoying }

With a current radio this should only happen when you fly very far with a receiver that has no amplifier for its telemetry signal, such as the EP receivers. Otherwise, check these:

- **X9D(+) or QX7:** these radios have slow inverter chips. See [Troubleshooting the X9D(+)](../hardware/x9d-troubleshooting.md).
- **Early Happymodel Slim Pro:** see the manufacturer's fix in [this Facebook post](https://www.facebook.com/groups/636441730280366/permalink/835603713697499/).
- **2018 ACCST R9M with a baud rate of 400K or higher:** lower the baud rate on the radio to 115200, or do the [resistor mod](../hardware/inverter-mod.md).
- **A loose module:** the module moves inside its enclosure. This is most common on the first batches of the Happymodel ES24TX. Tighten or replace the enclosure.
- **A poor S.Port connection:** check the S.Port pin in the module and the module bay. On DIY modules, look for a cold solder joint on the module connector.

</div>

<div class="faq-item" markdown>

### My OSD shows LQ 0:0 and RSSI dBm at -130 dBm, but everything else works { #my-osd-is-showing-lq-00-and-rssi-dbm-at-130-dbm-but-i-have-stick-inputs-and-more-than-10-telemetry-sensors }

Set `RSSI Channel` to Disabled in the flight controller if it is set to AUX11 or AUX12. If that does not fix it, disable `RSSI ADC` as well. ExpressLRS already sends LQ and RSSI through the protocol.

More: [Before First Flight: RSSI and Link Quality](pre-1stflight.md#rssi-and-link-quality) · [FAQ: How do I read LQ and RSSI in my OSD?](../faq.md#why-does-my-osd-show-strange-lq-or-rssi-values)

</div>

<div class="faq-item" markdown>

### My OSD shows LQ 3:1, sometimes LQ 3:9 { #my-osd-is-showing-lq-31-sometimes-lq-39 }

The Link Quality element is cut off. Move it away from other OSD elements and from the right edge of the screen.

</div>

## Lua script { #troubleshooting-the-lua-script }

<div class="faq-item" markdown>

### The ExpressLRS Lua script is stuck at `Loading...` { #expresslrs-lua-script-is-stuck-at-loading }

The radio is not talking to the TX module. Check these in order:

1. **Model setup:** the module you use (Internal RF or External RF) must be enabled and set to `CRSF`, and the other one must be `Off`.
2. **Baud rate:** raise the baud rate. With an external module, 250Hz is the fastest packet rate that works at 400K.
3. **Script version:** the current Lua scripts need EdgeTX 2.12.1 or newer and ExpressLRS 3.5.4 or newer. With older EdgeTX, OpenTX, a low-RAM radio or older ExpressLRS firmware, use the legacy script.
4. **Module firmware:** update a newly bought module first. Flashing via USB is the recommended method.
5. **X9D(+) or QX7:** see [Troubleshooting the X9D(+)](../hardware/x9d-troubleshooting.md).

More: [Radio Preparation](transmitters/tx-prep.md#model-setup) · [Meet the New ExpressLRS Lua Scripts](../blog/posts/2026-11-08-meet-the-new-expresslrs-lua-scripts.md)

</div>

<div class="faq-item" markdown>

### The Betaflight Lua is stuck at `Initializing` { #betaflight-lua-is-stuck-at-initializing }

Increase the `Telem Ratio` in the ExpressLRS Lua script to 1:4 or even 1:2, then try the Betaflight Lua script again. You also need more than 10 telemetry sensors on the radio before you start the script.

More: [Before First Flight: MSP](pre-1stflight.md#msp)

</div>

<div class="faq-item" markdown>

### I cannot change the Switch Mode

The Switch Mode can only be changed while the TX module and the receiver are **not** connected (a `-` instead of a `C` in the top right corner of the Lua script). Power off the receiver, change the Switch Mode, then power the receiver on again.

More: [Switch Configs](../software/switch-config.md#detailed-description-of-switch-configuration-modes)

</div>

<div class="faq-item" markdown>

### I cannot change my Packet Rate to F1000

F1000 needs a baud rate of 1.87M. Change the baud rate in the Model Setup menu or under System Menu → Hardware, reboot the radio so the setting is applied, then change the packet rate. Not every handset can go above 400K.

More: [Radio Preparation: Serial Baud Rate](transmitters/tx-prep.md#serial-baud-rate)

</div>

<div class="faq-item" markdown>

### I cannot change to Full Resolution rates

The Full Resolution rates use different Switch Modes, so the same rule applies as for changing the Switch Mode. Power down the receiver, change the packet rate to a Full Resolution rate, select your Switch Mode, then power the receiver up again.

</div>

<div class="faq-item" markdown>

### VTX Admin is not working, but I can change VTX channels in the OSD menu { #vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu }

VTX Admin depends on MSP, which depends on telemetry.

- Enable Telemetry in the flight controller configuration.
- Make sure the radio shows more than 10 telemetry sensors. Delete the sensors and discover them again to refresh the list.
- Make sure `Telem Ratio` is not `Off`.

</div>

<div class="faq-item" markdown>

### An option is missing from the Lua script { #on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives }

The script only shows what your hardware and firmware support.

- **Power levels:** only the levels your module can produce are listed.
- **`Enable Backpack WiFi`, `BLE Joystick`:** only on modules that have that hardware.
- **`Rx Mode` and the receiver's Gemini setting:** removed in ExpressLRS 4.0. The antenna mode is now negotiated between transmitter and receiver.
- **`Init Rate` and `Loan Model`:** removed in ExpressLRS 3.4.

More: [Using the Lua Script](transmitters/lua-howto.md#understanding-and-using-the-lua-script)

</div>

## Flashing and updating { #flashingupdating }

The flashing guide for your device is in the menu on the left, under Updating Transmitters and Updating Receivers. The Search Bar at the top of the page gets you there faster.

<div class="faq-item" markdown>

### Invalid serial RX configuration detected

The Serial RX protocol is wrong (it should be CRSF), or `serialrx_inverted` or `serialrx_halfduplex` is `on` (both should be `off`). The **Passthrough Init** section of the log shows which setting to correct.

More: [Configuring the FC](receivers/configuring-fc.md)

</div>

<div class="faq-item" markdown>

### RX Serial not found !! { #rx-serial-not-found }

Set Serial RX to the correct UART on the Ports tab of your flight controller configurator.

More: [Configuring the FC](receivers/configuring-fc.md#serial-rx-setup)

</div>

<div class="faq-item" markdown>

### No CLI Available

This message appears in the ExpressLRS Configurator log during passthrough flashing.

- **The COM port is busy.** Close every other configurator app and anything else that uses COM ports. Cura Slicer is a known one, and some of these apps keep running in the background.
- **The wrong COM port is used.** Another device, such as an ethernet adapter on your motherboard, can show up as a COM port. Disable it, or give it a higher port number.
- **The flight controller is in DFU mode.** Passthrough flashing does not need DFU mode.
- Unplug and replug the flight controller before the next attempt. You can also try a different USB port or cable.

</div>

<div class="faq-item" markdown>

### 10 Retries but no Success

- **Wrong wiring.** The receiver's RX must go to a TX pad of the flight controller and the receiver's TX to an RX pad. The receiver also needs enough voltage (4.5v minimum). See [Receiver Wiring](receivers/wiring-up.md).
- **The receiver is off.** Check that its LED is lit.
- **The UART has hardware inversion.** SBUS UARTs usually do, most often on F4 flight controllers. Some flight controllers have a pair of pads to switch the inversion. Otherwise use a different UART.
- **The receiver LED is solid while the radio is off.** The flight controller's RX pad is pulled low, which puts an ESP-based receiver into bootloader mode. Use a different UART.
- **R9 receivers:** the wrong bootloader is flashed, or it was not flashed properly. See the [Bootloader Flashing Guide](receivers/stm32.md#bootloaders).

</div>

<div class="faq-item" markdown>

### Failed to connect to ESP8266: Timed out waiting for packet header

- **Wrong wiring.** The receiver's RX must go to a TX pad of the flight controller and the receiver's TX to an RX pad. See [Receiver Wiring](receivers/wiring-up.md).
- **The receiver firmware is corrupted.** Temporarily turn off the Telemetry feature in the flight controller and try again. If that fails, the receiver has to be put into bootloader mode by hand: leave it unpowered, bridge the boot pads or press and hold the boot button, and start flashing. Power up the receiver when the log shows a row of dots while it tries to connect. If the receiver gets its power through USB, you need a way to power it separately, for example by disconnecting its power wire for the time being.
- **The UART puts the receiver into bootloader mode.** Move the receiver to another UART.

You can also update via UART with an FTDI adapter (a USB to UART bridge).

More: [Updating receivers via Passthrough](receivers/updating.md#via-passthrough)

</div>

<div class="faq-item" markdown>

### I updated via WiFi, and now the receiver has a solid LED and does not work { #i-updated-via-wifi-but-now-the-receiver-wont-work-and-has-solid-led }

The receiver is not bricked. Every ESP-based receiver has a factory bootloader that cannot be damaged, so a failed update can always be repaired.

The WiFi update did not finish because power was removed too early. Bridge the boot pads and flash the receiver again via Betaflight Passthrough, with the **Telemetry** feature of the flight controller set to off, or use an FTDI adapter. The [Unbricking](unbricking.md) page has every step, and a video.

!!! tip
    After a WiFi update, wait until the receiver LED blinks slowly again before you remove power.

</div>

## After updating to ExpressLRS 4.x

<div class="faq-item" markdown>

### My transmitter and receiver no longer connect

Transmitter and receiver need the same major version, which is the first number. A 4.x TX module does not connect to a 3.x receiver, or the other way round. Update both sides, and use the same binding phrase and Regulatory Domain on both.

More: [Binding: Compatibility Check](binding.md#compatibility-check)

</div>

<div class="faq-item" markdown>

### There is no 4.x firmware for my hardware

ExpressLRS 4.x no longer supports STM32-based hardware. These devices stay on 3.x, so keep the other side of the link on 3.x too.

More: [FAQ: Is my older STM32-based hardware still supported?](../faq.md#is-my-older-stm32-based-hardware-still-supported)

</div>

<div class="faq-item" markdown>

### The receiver built into my flight controller (SPI) no longer binds

An SPI receiver is part of the flight controller firmware, so the ExpressLRS Configurator cannot update it. To bind with an ExpressLRS 4.x TX module it needs a special Betaflight build; a standard build still binds with ExpressLRS 3.x only. See [SPI Receivers: Updating and Version Compatibility](../hardware/spi-receivers.md#updating-and-version-compatibility). SPI receivers are deprecated.

Not every receiver built into a flight controller is SPI-based. If yours is a serial (UART) receiver, update it with the ExpressLRS Configurator like any other receiver.

More: [SPI Receivers](../hardware/spi-receivers.md) · [FAQ: Are SPI receivers still supported?](../faq.md#are-spi-receivers-still-supported) · [FAQ: Are all AIO flight controllers SPI-based?](../faq.md#are-all-aio-flight-controllers-spi-based)

</div>

<div class="faq-item" markdown>

### I cannot find the `Arm using` option

`Arm using Switch` needs EdgeTX 2.11 or newer and ExpressLRS 4.0 or newer. The option is in the Internal RF or External RF section of the radio's Model Setup, not in the Lua script. For an external module it only appears while the radio detects the ExpressLRS module.

Nothing changes if you do not use it. `Arm using CH5` is the default, and your arm switch stays on AUX1.

More: [Radio Preparation: Arming Options](transmitters/tx-prep.md#version-40-arming-options)

</div>

<div class="faq-item" markdown>

### Which Lua script do I use with 4.x?

From ExpressLRS 4.0, the Lua script is no longer tied to a firmware version. Download the current package from [ExpressLRS/Lua](https://github.com/ExpressLRS/Lua/releases/latest), delete the old `elrs.lua`, `elrsV2.lua` and `elrsV3.lua` from `SCRIPTS/TOOLS/`, and extract the zip onto the root of your SD card. The package needs EdgeTX 2.12.1 or newer. For older EdgeTX, OpenTX or low-RAM radios, download the legacy zip from the same page.

More: [Meet the New ExpressLRS Lua Scripts](../blog/posts/2026-11-08-meet-the-new-expresslrs-lua-scripts.md)

</div>

<div class="faq-item" markdown>

### The Web UI looks different

ExpressLRS 4.0 has a new Web UI layout with a vertical navigation menu. It also shows pages that were hidden before, such as Hardware Layout.

More: [The Web UI](webui.md#the-expresslrs-web-ui-explained)

</div>

## Known bugs fixed by an update

Some problems are bugs, not setup mistakes. Before you spend time on your setup, check the version of your ExpressLRS devices, your flight controller and your radio, and update what is old. This table lists bugs that are hard to recognize:

| Symptom | Affected | Fix |
|---|---|---|
| The model arms, but ignores throttle and sticks. It may only happen after a power-cycle. | Betaflight 2025.12 to 2026.12.1, with `Telem Ratio` 1:4 | Set `Telem Ratio` to `1:2` or `1:8`, or update to Betaflight 2026.12.2 ([details](https://github.com/betaflight/betaflight/pull/16157)) |

More: [Updating TX modules](transmitters/updating.md) · [Updating receivers](receivers/updating.md) · [ExpressLRS release notes](https://github.com/ExpressLRS/ExpressLRS/releases)

## Still stuck?

Ask the community. Include your hardware, your ExpressLRS version and what the receiver LED is doing.

[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }
[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }
