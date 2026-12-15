---
template: main.html
description: Short answers to the most common ExpressLRS questions - choosing hardware, updating, binding, the Lua script, telemetry and link quality - with links to the full guides.
hide:
  - navigation
---

Short answers to common questions, each with a link to the page that covers it in full. Something not working? The [Troubleshooting](quick-start/troubleshooting.md) page lists symptoms and fixes.

**Jump to:** [Choosing hardware](#choosing-hardware) · [Firmware and updating](#firmware-and-updating) · [Radio and Lua script](#radio-and-lua-script) · [Binding and setup](#binding-and-setup) · [Channels, switches and outputs](#channels-switches-and-outputs) · [Link quality, telemetry and range](#link-quality-telemetry-and-range) · [Still stuck?](#still-stuck)

## Choosing hardware

<div class="faq-item" markdown>

### What is ExpressLRS? { #why-expresslrs }

<a id="how-does-expresslrs-compare-to-other-systems"></a>
ExpressLRS (ELRS) is an open-source radio control link built to be extremely fast (<strong>E</strong>xpress) and extremely sensitive (<strong>L</strong>ong <strong>R</strong>ange <strong>S</strong>ystem). It runs on Semtech `SX12xx` and `LR1121` transceivers, reaches packet rates of up to 1000 Hz, and has flown more than 100 km on 2.4 GHz hardware. Because it is open source, more than 50 manufacturers build low-cost transmitters and receivers for it.

</div>

<div class="faq-item" markdown>

### Which hardware should I buy?

There is no single best option, only the one with the features, size and price you want. Three things to check first:

- **Buy officially supported hardware.** Every device in the [Product Finder](product-finder.md) has been tested by the development team and has its own target in the ExpressLRS Configurator. Off-the-shelf hardware without its own target either did not pass, or its manufacturer chose not to work with the project. The generic targets are meant for DIY and pre-production hardware.
- **Pick the receiver for the craft.** Whoops and light aircraft want the smallest receiver with an on-board antenna. Freestyle quads benefit from an LNA and an external antenna. Long range wants an LNA, a PA and an external antenna, and often diversity.
- **Pick the transmitter for your radio.** Many handsets have an ELRS module built in. External modules come in Micro (JR bay) and Nano (lite bay) sizes.

More: [Hardware Selection](hardware/hardware-selection.md)

</div>

<div class="faq-item" markdown>

### 2.4 GHz or 900 MHz?

Transmitter and receiver must be on the same band. For new users we recommend **2.4 GHz**: it is the most popular band, has the fastest packet rates and still offers massive range. 900 MHz is the original long-range band. It has slightly better penetration and can be the better choice where the 2.4 GHz band is crowded with WiFi.

Dual-band hardware with two `LR1121` chips can also run Gemini Xrossband (GemX), which transmits on 900 MHz and 2.4 GHz at the same time. It needs a GemX-capable transmitter *and* receiver.

More: [Hardware Selection](hardware/hardware-selection.md#receiver-selection) · [Gemini](software/gemini.md#gemini-xrossband)

</div>

<div class="faq-item" markdown>

### Will x Receiver work with y TX Module from z Manufacturer?

Yes, if all of these are true:

- Both are on the **same band** (2.4 GHz with 2.4 GHz, 900 MHz with 900 MHz). The brand does not matter, and DIY hardware counts too.
- Both run the **same major firmware version**. The first number of the version must match: 4.1.0 works with 4.0.0, but 4.x does not work with 3.x.
- Both use the **same binding phrase** (or were bound manually) and the same Regulatory Domain.

More: [Binding: Compatibility Check](quick-start/binding.md#compatibility-check)

</div>

<div class="faq-item" markdown>

### My radio has an internal module. Is it ExpressLRS?

Not necessarily. Many handsets are sold in an ELRS version and in 4-in-1 or CC2500 versions, and only the ELRS version works with ExpressLRS. The others use different hardware that cannot be flashed to ELRS. Look for the ELRS sticker on the box (and often inside the module or battery bay).

A radio without an internal ELRS module can still use ExpressLRS with an external TX module in its module bay.

More: [Radio Preparation: Internal ExpressLRS Modules](quick-start/transmitters/tx-prep.md#internal-expresslrs-modules)

</div>

<div class="faq-item" markdown>

### What's the difference between the receiver types? { #whats-the-difference-between-the-different-24-ghz-receivers-pp-ep1rp1-ep2rp2-ep1-dual-rp3-rp4td-tcxo }

- **Antenna:** some receivers have an on-board ceramic antenna (for example EP2, RP2), others a U.FL connector for an external antenna (EP1, RP1). In terms of range: ceramic < mini dipole < sleeved dipole < half-wave dipole.
- **Antenna diversity:** two antennas and one radio chip; the receiver switches to the better antenna (RP3, R24-D).
- **True diversity:** two antennas and two radio chips, each receiving independently (EP1 Dual, SuperD, RP4TD). Required for [Gemini](software/gemini.md).
- **PA / LNA:** an LNA improves reception, a PA extends telemetry range. The smallest receivers have neither.
- **PWM receivers** drive servos and ESCs directly, for craft without a flight controller.
- **SPI receivers** are built into a flight controller and are [deprecated](#are-spi-receivers-still-supported).

More: [Hardware Selection](hardware/hardware-selection.md#receiver-selection) · [Gemini: comparison of antenna modes](software/gemini.md#comparison-with-other-antenna-modes)

</div>

<div class="faq-item" markdown>

### Are SPI receivers still supported?

Yes, but they are deprecated. SPI receivers are the ones built into some whoop and AIO flight controllers, but [not every AIO has one](#are-all-aio-flight-controllers-spi-based). They work with ExpressLRS 4.x when the flight controller runs Betaflight 2026.6, but they have been deprecated for some time and will probably not be available for ExpressLRS 5.

For a new build, choose a flight controller or receiver with a serial (UART) ExpressLRS receiver. The [Product Finder](product-finder.md) only lists hardware that the ExpressLRS Configurator can flash, so it contains no SPI receivers.

If you fly an SPI receiver:

- **Updating:** the ExpressLRS code is part of the flight controller firmware, so the ExpressLRS Configurator cannot update it. You update Betaflight instead.
- **Version matching:** the Betaflight version decides which ExpressLRS version the receiver binds with. Betaflight 4.4.0 was the first version to bind with ExpressLRS 3.x, and Betaflight 2026.6 binds with 4.x.
- **Binding:** set the binding phrase on the Receiver tab of Betaflight Configurator.
- **Packet rates:** use 50Hz, 150Hz, 250Hz or 500Hz. F500 and F1000 work from Betaflight 4.5.1, but F1000 is not recommended on F411 boards. The D and Full Res packet rates are not supported.

More: [SPI Receivers](hardware/spi-receivers.md)

</div>

<div class="faq-item" markdown>

### Are all AIO flight controllers SPI-based?

No. Many AIOs carry a regular serial (UART) ExpressLRS receiver, which you flash and update with the ExpressLRS Configurator like any external receiver.

To tell them apart, look at the Receiver tab of Betaflight Configurator:

- **SPI receiver:** the receiver mode is `SPI Rx` and the provider is `EXPRESSLRS`. The Betaflight target usually ends in `SX1280`, for example `CRAZYBEEF4SX1280` or `BETAFPVF4SX1280`.
- **Serial receiver:** the receiver mode is `Serial (via UART)` and the provider is `CRSF`.

More: [SPI Receivers](hardware/spi-receivers.md)

</div>

<div class="faq-item" markdown>

### Is my older STM32-based hardware still supported?

Not by ExpressLRS 4.x. Support for STM32-based hardware was removed in 4.0.0, so these devices stay on 3.x firmware. This affects the Happymodel PP, ES915 TX and RX, early NamimnoRC Flash and Voyager, FrSky R9, SIYI and ImmersionRC hardware. All newer devices are ESP-based. If your device has WiFi or Bluetooth, it is ESP-based.

More: [Radio Preparation: Max Usable Baud Rates](quick-start/transmitters/tx-prep.md#max-usable-baud-rates) lists the affected TX modules.

</div>

## Firmware and updating

<div class="faq-item" markdown>

### How do I check which firmware version I have?

- **TX module:** open the ExpressLRS Lua script. The version line near the bottom shows the version and the Regulatory Domain. Modules with a screen show it there too.
- **Receiver:** with the receiver connected, open `Other Devices` in the Lua script, or open the receiver's Web UI.

The version has the form `Major.Minor.Patch`. Only the first number has to match between transmitter and receiver, but we recommend running the latest release on both for the bug fixes.

More: [TX firmware version](quick-start/transmitters/firmware-version.md) · [Receiver firmware version](quick-start/receivers/firmware-version.md)

</div>

<div class="faq-item" markdown>

### How do I flash/update my receiver/module?

Use the [ExpressLRS Configurator](quick-start/installing-configurator.md) (recommended) or the [Web Flasher](https://expresslrs.github.io/web-flasher/). Select your exact device target, set your Regulatory Domain and binding phrase, then pick a flashing method:

- **TX modules:** WiFi, UART (USB) or EdgeTX Passthrough.
- **Receivers:** Betaflight Passthrough, WiFi or UART.

!!! tip
    After a WiFi update, do not remove power straight away. Wait until the receiver LED blinks slowly again, or until the Lua script on the radio is back on its main screen.

More: [Updating TX modules](quick-start/transmitters/updating.md) · [Updating receivers](quick-start/receivers/updating.md) · [Getting Started](quick-start/getting-started.md)

</div>

<div class="faq-item" markdown>

### Do my transmitter and receiver need the same firmware version?

They need the same **major** version, which is the first number. If the major versions differ, they will not bind, whichever binding method you use. Update both sides when you move to a new major version.

More: [Binding: Compatibility Check](quick-start/binding.md#compatibility-check)

</div>

<div class="faq-item" markdown>

### How do I get into WiFi mode, and what is the password?

- **Receiver:** switch your radio off and power the receiver. After about 60 seconds without a connection it starts its WiFi hotspot; the LED blinks rapidly (single-color LED) or pulses green (RGB LED). You can also select `Enable RX WiFi` in the Lua script while connected, or hold the receiver's button for 5 seconds.
- **TX module:** in the Lua script, select `WiFi Connectivity` → `Enable WiFi`.

Connect to the `ExpressLRS RX` or `ExpressLRS TX` network with the password `expresslrs`, then open `http://10.0.0.1/`. If the device has joined your home network, use `http://elrs_rx.local` or `http://elrs_tx.local` instead.

!!! tip
    Receivers have tiny WiFi antennas, so keep your phone or computer close. If your phone complains that the network has no internet, choose to stay connected.

More: [The Web UI](quick-start/webui.md#how-to-get-to-the-web-ui) · [WiFi Updating](software/updating/wifi-updating.md)

</div>

<div class="faq-item" markdown>

### Which Regulatory Domain should I choose?

Choose the domain for the place you fly; it selects the frequency range the hardware uses. For 2.4 GHz that is `ISM_2400` or `EU_CE_2400`. For 900 MHz it is `FCC_915`, `AU_915`, `EU_868` or `IN_866`. `EU_CE_2400` uses LBT (Listen Before Talk).

Always use the same domain on the transmitter module and the receiver. Do not mix them, for example an `ISM_2400` transmitter with an `EU_CE_2400` receiver. The Lua script shows the domain of each device next to its firmware version.

More: [Firmware Options: Regulatory Domains](quick-start/firmware-options.md#regulatory-domains)

</div>

<div class="faq-item" markdown>

### Flashing via Betaflight Passthrough fails. What should I check?

- **The serial port is busy.** Close Betaflight Configurator and any other app that uses COM ports (Cura Slicer is a known one), then unplug and replug the flight controller.
- **Flight controller settings.** The Serial RX port must be the UART the receiver is wired to, the provider must be CRSF, and `serialrx_inverted` and `serialrx_halfduplex` must both be `off`.
- **The flight controller is in DFU mode.** Passthrough does not need DFU.
- **Wiring.** Receiver TX goes to a flight controller RX pad and receiver RX to the TX pad of the same UART. Avoid SBUS pads and other UARTs with hardware inversion.
- **The receiver LED is solid while the radio is off.** The receiver is stuck in bootloader mode; see [the solid LED question](#the-receiver-led-is-solid-but-i-have-no-link-why).

More: [Troubleshooting: Flashing/Updating](quick-start/troubleshooting.md#flashingupdating) · [Configuring the FC](quick-start/receivers/configuring-fc.md)

</div>

<div class="faq-item" markdown>

### I updated and now my receiver does not work. Is it bricked?

Almost certainly not. Every ESP-based receiver has a factory bootloader that cannot be damaged, so a failed update can always be repaired. A solid LED after a WiFi update usually means power was removed before the update had finished. Put the receiver into bootloader mode (bridge the boot pads or hold the button) and flash it again via Betaflight Passthrough, with Telemetry temporarily disabled in the flight controller.

More: [Unbricking](quick-start/unbricking.md)

</div>

## Radio and Lua script

<div class="faq-item" markdown>

### Which OpenTX/EdgeTX version do I need and why should I update?

ExpressLRS needs CRSFShot (mixer sync), so the minimum is OpenTX 2.3.12 or EdgeTX 2.4.0. OpenTX is no longer maintained, and we strongly recommend [EdgeTX](https://github.com/EdgeTX/edgetx/releases). Newer EdgeTX versions add things ExpressLRS uses:

- Baud rates above 400K, and One Bit Sample Mode for older FrSky radios.
- **EdgeTX 2.11** or newer for the `Arm using Switch` option of ExpressLRS 4.0.
- **EdgeTX 2.12.1** or newer for the new ExpressLRS Lua scripts.

More: [Radio Preparation: Radio Operating System](quick-start/transmitters/tx-prep.md#radio-operating-system)

</div>

<div class="faq-item" markdown>

### Where do I get the Lua script, and which one do I need?

The Lua scripts live in the [ExpressLRS/Lua](https://github.com/ExpressLRS/Lua/releases/latest) repository and are no longer tied to a firmware version.

- **EdgeTX 2.12.1+ or 3.0+ with ExpressLRS 3.5.4+:** download `expresslrs-lua-vX.Y.Z.zip`.
- **Older EdgeTX, OpenTX or low-RAM radios:** download `expresslrs-lua-legacy.zip`.

Delete the old `elrs.lua`, `elrsV2.lua` and `elrsV3.lua` files from `SCRIPTS/TOOLS/`, then extract the zip onto the root of your SD card.

More: [Meet the New ExpressLRS Lua Scripts](blog/posts/2026-11-08-meet-the-new-expresslrs-lua-scripts.md) · [The ExpressLRS Lua Script](quick-start/transmitters/lua-howto.md)

</div>

<div class="faq-item" markdown>

### The Lua script is stuck at `Loading...`. What is wrong?

The radio is not talking to the TX module. Check these in order:

1. **Model setup.** The module you use (Internal RF or External RF) must be set to `CRSF`, and the other one must be `Off`.
2. **Baud rate.** Raise the baud rate if the script still does not load. With an external module, 250Hz is the fastest packet rate that works at 400K.
3. **Older FrSky radios.** The X9D(+) and QX7 need One Bit Sample Mode, a lower baud rate or a hardware mod.

More: [Radio Preparation](quick-start/transmitters/tx-prep.md#model-setup) · [Troubleshooting the X9D(+)](hardware/x9d-troubleshooting.md)

</div>

<div class="faq-item" markdown>

### Which baud rate should I set on my radio?

It depends on the fastest packet rate you want to use:

| Packet rate | Baud rate to set |
|---|---|
| 250Hz and lower | 400K |
| 500Hz and lower | 921K |
| F1000 and lower | 1.87M |

Reboot the radio after changing the baud rate. Not every handset and module can go this high.

More: [Radio Preparation: Serial Baud Rate](quick-start/transmitters/tx-prep.md#serial-baud-rate)

</div>

<div class="faq-item" markdown>

### What is required to achieve a 1000 Hz packet rate on 2.4 GHz? { #what-is-required-to-achieve-a-1000-hz-update-rate-on-24-ghz }

- A radio and TX module that can run the [baud rate](quick-start/transmitters/tx-prep.md#recommended-baud-rates) recommended for F1000 (1.87M).
- [ADC Filter](quick-start/transmitters/tx-prep.md#adc-filter) disabled on the radio.
- A serial (UART) receiver. SPI receivers only support F1000 from Betaflight 4.5.1, and it is not recommended on F411 flight controllers.
- On Betaflight, the [RC Link Preset](quick-start/pre-1stflight.md#rc-link-preset-betaflight-only) that matches your packet rate.

The header of the Lua script shows the bad and good packets the module receives from the radio. It should show no bad packets, and a good-packet count that matches your packet rate (for example `0/500` at 500Hz).

More: [Using the Lua Script](quick-start/transmitters/lua-howto.md#the-header)

</div>

<div class="faq-item" markdown>

### Which packet rate and telemetry ratio should I use?

- **Racing:** 500Hz or faster with the `Race` telemetry ratio.
- **Freestyle and everyday flying:** 250Hz or faster with `Std`.
- **Fixed wing:** 100Hz Full Res with `Std`.
- **Long range:** lower packet rates are more sensitive. See the settings pilots used on the [Long Range Competition](info/long-range.md) page.

!!! warning
    Never change the packet rate while flying, because it forces a disconnect. Do not change any parameter while armed.

More: [Lua Script: Recommendations](quick-start/transmitters/lua-howto.md#recommendations) · [Packet Rate and Telemetry Ratio](quick-start/transmitters/lua-howto.md#packet-rate-and-telemetry-ratio)

</div>

<div class="faq-item" markdown>

### Why can't I change the Switch Mode or select a Full Res rate?

The Switch Mode can only be changed while **no receiver is connected** (a `-` instead of a `C` in the top right corner of the Lua script). Power the receiver off, change the Switch Mode, then power the receiver on again. The same applies to switching to a Full Res packet rate, because it uses different switch modes.

If you cannot select F1000, your [baud rate](#which-baud-rate-should-i-set-on-my-radio) is too low.

More: [Switch Configs](software/switch-config.md#detailed-description-of-switch-configuration-modes)

</div>

<div class="faq-item" markdown>

### Why are some options missing from my Lua script?

The script only shows what your hardware and firmware support:

- **Power levels:** only the levels your module can actually produce.
- **`Enable Backpack WiFi`, `BLE Joystick`:** only on modules that have that hardware.
- **`Rx Mode` and the receiver's Gemini setting:** removed in ExpressLRS 4.0. The antenna mode is now negotiated between transmitter and receiver.
- **`Init Rate` and `Loan Model`:** removed in ExpressLRS 3.4.

The `Arm using` option is not in the Lua script. It is in the radio's Model Setup, and it only appears with EdgeTX 2.11 and ExpressLRS 4.0 or newer.

More: [Using the Lua Script](quick-start/transmitters/lua-howto.md#understanding-and-using-the-lua-script) · [Arming Options](quick-start/transmitters/tx-prep.md#version-40-arming-options)

</div>

## Binding and setup

<div class="faq-item" markdown>

### How do I bind my receiver?

The easiest way is a **binding phrase**: set the same phrase on the transmitter module and the receiver, and they connect on power-up with no button presses. You can set it when flashing, in the Web UI or, from ExpressLRS 4.1, with the Bind Phrase Manager on your radio.

Without a phrase, put the receiver into bind mode (LED double-blinks) and press `[Bind]` in the Lua script. From ExpressLRS 3.4.0, any of these puts the receiver into bind mode:

- Power-cycle the receiver 3 times.
- Press `Bind Receiver` in Betaflight Configurator (Betaflight 4.5.0 or newer).
- Hold the receiver's button for 1.5 seconds.

More: [Binding ExpressLRS](quick-start/binding.md)

</div>

<div class="faq-item" markdown>

### Is my binding phrase a secret?

No, just like the channel your VTX is on is not a secret. The binding phrase is *not* used for security; it is used to prevent collisions. It is hashed and used to seed the frequency hopping pattern, so each phrase results in a unique pattern. Pick something unique but public, so you are not using the same phrase as someone else. Your pilot handle is a good candidate.

More: [Binding: Unique Phrase](quick-start/binding.md#unique-phrase)

</div>

<div class="faq-item" markdown>

### Is ExpressLRS encrypted?

No, and that is a deliberate design choice. ExpressLRS works as well as it does because packets are very short. Encryption or authentication would cost range and add ways for the link to fail. Encrypted transmissions are also not allowed under amateur radio rules in many countries. What matters in practice is that you set up sensible failsafe behavior and test it.

More: [On Link Security and Vulnerability Reports](blog/posts/2026-10-29-on-link-security-and-vulnerability-reports.md)

</div>

<div class="faq-item" markdown>

### What do the receiver LED patterns mean?

| LED | Meaning |
|---|---|
| Solid | Connected to a transmitter. On a single-color LED it can also mean bootloader mode |
| No light (RGB LED) | Off, or in bootloader mode |
| Slow blink (500ms) | Waiting for a connection from the transmitter |
| Double blink, then pause | Binding mode |
| Triple blink, then pause | Connected, but Model Match does not match |
| Fast blink (25ms) or green heartbeat | WiFi mode |
| Medium blink (100ms) or red flashing | Radio chip not detected |

On receivers and modules with an RGB LED, the color of a solid LED shows the packet rate.

More: [LED Status](quick-start/led-status.md)

</div>

<div class="faq-item" markdown>

### The receiver LED is solid, but I have no link. Why?

If the LED is solid while your radio is **off**, the receiver is not bound. It is in bootloader mode. Receivers with an RGB LED show no light at all in bootloader mode. Check these:

1. The boot button is not being pressed. Heat shrink can press it.
2. The boot pad is not connected to ground.
3. The flight controller's RX pad is pulled low. UARTs intended for SBUS often do this. Disconnect the receiver's RX and TX wires and power it up: if the LED now blinks slowly, move the receiver to a different UART. If no other UART is free, wire a 300 Ohm to 1k Ohm resistor between that RX pad and a 3.3v or 5v pad.
4. With DJI air units, remove the SBUS/DJI HDL wire.

If the LED stays solid even with the wires disconnected, an update did not finish; see [the bricked receiver question](#i-updated-and-now-my-receiver-does-not-work-is-it-bricked).

More: [Receiver Wiring](quick-start/receivers/wiring-up.md#connecting-a-receiver)

</div>

<div class="faq-item" markdown>

### I'm bound, but the flight controller gets no stick inputs. Why?

Count the telemetry sensors on your radio (Model → Telemetry → Discover new sensors):

- **10 sensors or fewer:** the receiver is not talking to the flight controller. Check that the RX and TX wires are not swapped, that the Serial RX port and the CRSF provider are set, and that the UART is not inverted or half-duplex. Try another UART.
- **More than 10 sensors:** the wiring is fine. You most likely have a [Model Mismatch](#what-is-model-match-and-what-does-model-mismatch-mean); the receiver LED blinks three times, then pauses.

More: [Troubleshooting](quick-start/troubleshooting.md#general-troubleshooting) · [Configuring the FC](quick-start/receivers/configuring-fc.md)

</div>

<div class="faq-item" markdown>

### What is Model Match, and what does "Model Mismatch" mean?

Model Match stops a receiver from passing controls to the flight controller unless the Receiver ID of the model selected on your radio matches the ID stored in the receiver. It prevents you from flying a craft with the wrong model selected.

"Model Mismatch" means the two IDs differ. With the receiver connected, open the Lua script and either:

- **To use Model Match:** set `Model Match` to `Off`, then back to `On`. This stores the current Receiver ID in the receiver.
- **To not use it:** set `Model Match` to `Off`. If it already is `Off`, set it to `On`, wait a second, then set it back to `Off`. This clears the ID in the receiver.

ExpressLRS also keeps a separate set of settings (packet rate, power and so on) for each Receiver ID.

More: [Model Matching](software/model-config-match.md)

</div>

<div class="faq-item" markdown>

### How do I check everything is fine before my first flight?

Do the **bench test**: set the module to its lowest power, place the radio 1 m (3 ft) from the receiver with the antennas oriented the same way, and read `1RSS` or RSSI dBm. Around -20 dBm is good for 900 MHz, and -40 to -25 dBm for 2.4 GHz. Lower values point to an antenna or hardware problem.

Also:

- Put your arm switch on AUX1.
- Disable the ADC Filter on the radio (but **enable** it for PWM receivers).
- On Betaflight, apply the RC Link Preset for your packet rate.
- Do not heat-shrink or tuck away a new receiver before you have tested it.

More: [Before First Flight](quick-start/pre-1stflight.md)

</div>

<div class="faq-item" markdown>

### Can I use ExpressLRS with ArduPilot or MAVLink?

Yes. ArduPilot needs firmware 4.1 or newer to use the CRSF protocol. From ExpressLRS 3.5.0, the `Link Mode` option can also switch the link to native MAVLink for telemetry and control.

More: [ArduPilot Setup](quick-start/ardupilot-setup.md) · [MAVLink](software/mavlink.md)

</div>

## Channels, switches and outputs

<div class="faq-item" markdown>

### How many channels does ELRS support?

Up to 16, depending on the Switch Mode. Channels 1-4 (the sticks) are always sent at full 10-bit resolution.

| Switch Mode | Channels |
|---|---|
| Hybrid | AUX1 is 2-position (arm), AUX2-7 are 6-position, AUX8 is 16-position |
| Wide | AUX1 is 2-position (arm), AUX2-8 are 64-position (128-position on 3.x with most telemetry ratios) |
| Full Res 8ch | 8 channels, 10-bit, at the full packet rate |
| Full Res 12ch Mixed | CH1-4 at the full packet rate, the other 8 at half rate, all 10-bit |
| Full Res 16ch Rate/2 | 16 channels, 10-bit, at half the packet rate |

Hybrid and Wide are used with the normal packet rates. The Full Res modes are only available with the `Full` packet rates, such as 100Hz Full and 333Hz Full.

More: [Switch Configs](software/switch-config.md)

</div>

<div class="faq-item" markdown>

### Why do you keep saying "put arm on AUX1"?

For safety and performance. AUX1 (channel 5) is sent with **every** packet, so it is the most reliable way to tell your craft to disarm. A switch on any other AUX channel is only sent every few packets. ExpressLRS also uses the armed state itself: when armed, module buttons, VTX Admin and Bump to Share are locked, and Dynamic Power is fully active.

Set it up as ~1000 = disarmed and ~2000 = armed. A 3-position switch works if you remap it to two positions in the mixer. From ExpressLRS 4.0 with EdgeTX 2.11, `Arm using Switch` lets you choose any switch as the arm source and frees up channel 5 in the Full Res modes.

More: [Switch Configs: What's so important with Arming?](software/switch-config.md#whats-so-important-with-arming) · [Arming Options](quick-start/transmitters/tx-prep.md#version-40-arming-options)

</div>

<div class="faq-item" markdown>

### How do I use ExpressLRS without a flight controller?

Use a PWM receiver. It drives servos and ESCs directly.

- **Mapping:** channels map straight through by default (CH1 to output 1, and so on). Change the mapping in the receiver's Web UI or under `Output Mapping` in the Lua script.
- **Failsafe:** set the failsafe position of every output in the Web UI, or with `[Set Failsafe Pos]` in the Lua script.
- **Resolution:** with more than 4 channels, use one of the Full Res modes.
- **Channel 5:** on 3.x it is the 2-position arm channel, so map another channel to output 5. On 4.x, a Full Res mode with `Arm using Switch` makes channel 5 a normal proportional channel.
- **ADC Filter:** enable it on the radio for PWM receivers.

More: [PWM Receivers](hardware/pwm-receivers.md)

</div>

<div class="faq-item" markdown>

### Can a receiver output SBUS or another protocol instead of CRSF?

Yes. Receivers can output CRSF, SBUS, SUMD, DJI RS2 Pro, HoTT Telemetry, Tramp and SmartAudio. Select the protocol in the `Serial Protocol` section of the receiver's Web UI, or under `Other Devices` → `Protocol` in the Lua script.

Note that the `RCVR_INVERT_TX` firmware option does *not* output SBUS. It outputs inverted CRSF for flight controllers that only have an inverted pad, so the flight controller must still be set to CRSF.

More: [Receiver Serial Protocols](software/serial-protocols.md)

</div>

## Link quality, telemetry and range

<div class="faq-item" markdown>

### What do RQly, TQly, RSSI and SNR mean? { #what-does-rqly-tqly-rssi-x2-snr-x2-mean }

| Sensor | Description | Range | Info |
|---|---|---|---|
| RQly | Uplink - link quality (valid packets) | 0 - 100 | The number of successful packets out of the last 100 from TX. TX → RX |
| 1RSS | Uplink - received signal strength antenna 1 (RSSI) | -128 - 0 | First antenna RSSI dBm as reported by the RX. Values vary depending on mode, antenna quality, output power and distance. TX → RX |
| 2RSS | Uplink - received signal strength antenna 2 (RSSI) | | Second antenna RSSI dBm, for diversity receivers. TX → RX |
| ANT | RX active antenna | 0 - 1 | Active receiver antenna for diversity RX. |
| RSNR | Uplink - signal-to-noise ratio | | SNR reported by the RX. Value varies mostly by radio chip and gets lower with distance (once the automatic gain control hits its limit). TX → RX |
| RFMD | Uplink - packet rate | | [RF Mode Indexes](info/signal-health.md#rf-mode-indexes-rfmd) |
| TPWR | Uplink - transmitting power | | 50mW reported as 0, as CRSF/OpenTX do not have this option |
| TQly | Downlink - link quality (valid packets) | 0 - 100 | An LQ indicator of telemetry packets received by TX. RX → TX |
| TRSS | Downlink - received signal strength (RSSI) | | RSSI dBm of telemetry packets received by TX. RX → TX |
| TSNR | Downlink - signal-to-noise ratio | | SNR reported by the TX for telemetry packets. RX → TX |

More: [Signal Health](info/signal-health.md)

</div>

<div class="faq-item" markdown>

### LQ or RSSI: which one should I watch?

Both. **LQ** is the percentage of packets that arrive, and it is what ultimately matters. **RSSI dBm** tells you how close you are to the point where the receiver stops hearing packets at all (the sensitivity limit), and LQ can fall off a cliff very quickly once you reach it.

- The sensitivity limit depends on the packet rate. The Lua script shows it next to the rate, for example -108 dBm for 250Hz.
- Set your RSSI dBm alarm 5-10 dBm above that limit.
- `60` is a good starting value for the LQ alarm.

More: [Signal Health](info/signal-health.md) · [Before First Flight: RSSI and Link Quality](quick-start/pre-1stflight.md#rssi-and-link-quality)

</div>

<div class="faq-item" markdown>

### Why does my OSD show strange LQ or RSSI values?

- **`LQ 0:0` and RSSI at -130 dBm:** set `RSSI Channel` to Disabled and disable `RSSI_ADC` in the flight controller. ExpressLRS already sends LQ and RSSI through the protocol.
- **`27:100`, `7:100` and similar:** this is normal. The first number is the RF mode (packet rate) index and the second is the LQ in percent. 250Hz on 2.4 GHz is index 27 on ExpressLRS 4.x and index 7 on 3.x.
- **`LQ 3:1` or `3:9`:** the OSD element is cut off. Move it away from other elements and from the right edge.
- **Use the right elements:** `Link Quality` and `RSSI dBm value`, not `RSSI Value`.
- **DJI Goggles V1/V2:** only `RSSI Value` is available. Set `RSSI Channel` to AUX11 to show LQ, or to AUX12 to show RSSI.

More: [Signal Health: RF Mode Indexes](info/signal-health.md#rf-mode-indexes-rfmd) · [Before First Flight: RSSI and Link Quality](quick-start/pre-1stflight.md#rssi-and-link-quality)

</div>

<div class="faq-item" markdown>

### Why do I keep hearing "Telemetry Lost / Telemetry Recovered"?

On a current radio this should only happen when you fly very far with a receiver that has no amplifier for its telemetry signal. Otherwise, check:

- **Older FrSky radios:** the X9D(+) and QX7 have slow inverter chips and need a hardware mod, One Bit Sample Mode or a lower baud rate.
- **2018 R9M modules:** lower the baud rate to 115200 or do the resistor mod.
- **Module connection:** the module is loose in its bay, or the S.Port pin makes poor contact.

More: [Troubleshooting](quick-start/troubleshooting.md#general-troubleshooting) · [Troubleshooting the X9D(+)](hardware/x9d-troubleshooting.md)

</div>

<div class="faq-item" markdown>

### Why do I only get 10 telemetry sensors? Why are the Betaflight Lua and VTX Admin not working?

All three need telemetry from the flight controller to reach the radio:

1. Enable Telemetry in the flight controller.
2. Check that the receiver's RX pad is wired to the TX pad of the same UART on the flight controller.
3. Set `Telem Ratio` to anything but `Off`.
4. Delete the sensors on the radio and discover them again.

The Betaflight Lua script needs a fast telemetry link. Use a ratio of 1:4 or 1:2 while you work with it.

More: [Before First Flight: Telemetry](quick-start/pre-1stflight.md#telemetry) · [MSP](quick-start/pre-1stflight.md#msp)

</div>

<div class="faq-item" markdown>

### How much range can I expect? Will more power or Gemini increase it?

More than most pilots will ever need. With a clear line of sight, a tiny ceramic-antenna receiver at 250Hz and 100 mW can reach 5 km, and the 2.4 GHz record on the Long Range page is just over 100 km.

- **Packet rate:** lower rates are more sensitive and go further.
- **Power** helps less than you would expect. 1 W does not double the range of 500 mW (inverse-square law).
- **Gemini** does not increase range. It keeps LQ higher and more stable up to the point of failsafe.
- **Antennas** matter a lot: placement, orientation, and no carbon in the way.

More: [Long Range Competition](info/long-range.md) · [Signal Health](info/signal-health.md#rssi-sensitivity-limit) · [Gemini](software/gemini.md#will-gemini-increase-my-range)

</div>

<div class="faq-item" markdown>

### What is Dynamic Power, and should I use it?

With Dynamic Power the TX module lowers its output power while the signal is strong, and raises it again when LQ or signal drops. It saves energy when full power is not needed. Three things to know:

- It relies on telemetry, so `Telem Ratio` must not be `Off` or `Race`.
- Your craft must arm on AUX1.
- If telemetry is lost while armed, the power jumps to your configured `Max Power`.

More: [Dynamic Transmit Power](software/dynamic-transmit-power.md)

</div>

<div class="faq-item" markdown>

### What is Gemini?

Gemini sends every packet on two frequencies at the same time, using two radio chips on the transmitter and a true diversity receiver. The receiver has a better chance of receiving each packet, which gives a higher and more stable LQ in noisy environments. From ExpressLRS 4.0, the TX module falls back to a non-Gemini antenna mode on its own when the connected receiver cannot do Gemini.

More: [Gemini](software/gemini.md)

</div>

<div class="faq-item" markdown>

### What is a Backpack?

A Backpack is an add-on that lets your ExpressLRS module talk wirelessly to other devices, most often the video receiver on your goggles. Change the VTX channel in the Lua script and your goggles follow. Most ESP-based TX modules have a TX Backpack built in; the goggle side needs a VRX Backpack.

More: [Backpack Info](hardware/backpack/esp-backpack.md)

</div>

## Still stuck?

- Work through [Troubleshooting](quick-start/troubleshooting.md), which lists symptoms and their fixes.
- Look up unfamiliar terms in the [Glossary](info/glossary.md).
- Ask the community. Include your hardware, your ExpressLRS version and what the receiver LED is doing.

[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }
[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }
