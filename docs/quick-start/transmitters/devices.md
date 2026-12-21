---
template: main.html
description: What is different or extra when updating a specific ExpressLRS TX module or a radio with an internal module - switches, buttons, drivers and recovery procedures.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Update your TX module with the [Typical Updating Steps](updating.md). This page only lists what is different or extra for a specific module or radio. If yours is not in the table, nothing special is known about it and the typical steps apply as they are.

| Module or radio | What its section covers |
|---|---|
| [Axisflying Thor](#axisflying-thor) | Switch for UART flashing, use on a DX9 |
| [BetaFPV Micro and Nano TX](#betafpv-micro-nano) | Dip switches for UART flashing, fix for Nano modules that fail to flash |
| [Happymodel ES24TX](#es24tx) | Device to choose, dip switches and jumpers for UART flashing |
| [Happymodel ES900TX](#es900tx) | Dip switches for UART flashing |
| [HGLRC Hermes](#hglrc-hermes) | Button for UART flashing |
| [iFlight Commando 8](#iflight-commando) | Device to choose, access to the USB port |
| [Jumper T-Lite V2 Internal](#jumper-internal) | Device to choose, EdgeTX version, keys |
| [Jumper T-Pro Internal](#aion-internal) | Device to choose, recovery via ETX Passthrough or UART |
| [Jumper T14 and T15 Internal](#jumper-t14-t15-internal) | Devices to choose, keys |
| [Jumper T20 Internal](#jumper-t20-internal) | Devices to choose, keys |
| [NamimnoRC Flash OLED](#flash2400) | Switch for UART flashing |
| FrSky R9M, Happymodel ES915TX and ES868TX, ImmersionRC Ghost, NamimnoRC Flash (Non-OLED) and Voyager, SIYI FM30 | STM32-based, ExpressLRS 3.x only: see [STM32 TX Modules](stm32.md) |

The [Product Finder](../../product-finder.md) shows the Device Category and the name of each device in the ExpressLRS Configurator.

## Axisflying Thor { #axisflying-thor }

For flashing via UART, set the switch on the back of the module to the **leftmost** position.

<figure markdown>
![Thor Switches](../../assets/images/thor-switch.png){ style="width:30%;margin: 0 auto;display: inline-block;" }
</figure>

- Leftmost: flashing the TX module itself.
- Rightmost: flashing the TX Backpack.
- Centered: normal operation. Return the switch to the center after flashing.

### Using the module on a DX9

- Install the latest DX9 firmware with CRSF v2 support via Serial port.
- Wire up Power (VBAT & GND) as per Crossfire install instructions.
- Use Signal from DX9 to S.Port pin of the Thor TX module.
- Optional: Connect an external power source via XT30.
- Flash the TX module with `UART_INVERTED` **unchecked**.
- Adjust your Packet Rate to 250Hz using the Screen & Joystick.

This guide is contributed by discord user ChaserP.

## BetaFPV Micro and Nano TX { #betafpv-micro-nano }

This applies to the 2.4GHz and the 900MHz modules.

**Micro modules:** they have dip switches at the back. For flashing via UART, set switches 1 & 2 to On and the rest to Off.

<figure markdown>
![BetaFPV Micro Switches](https://user-images.githubusercontent.com/1081265/208266962-2e00a222-d44f-48b8-8ea0-e4a9a8433e64.png)
</figure>

After flashing, return the dip switches to the "Normal Operation" position: switches 1, 2, 5, 6 and 7 Off; 3 & 4 On.

**Nano modules:** if you followed the updating steps and still cannot get the module flashed, this video explains why and shows the fix.

<figure markdown>
<iframe width="688" height="387" src="https://www.youtube.com/embed/Pt5rMp7Zs8s" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## Happymodel ES24TX { #es24tx }

This applies to the ES24TX, ES24TX Lite, ES24TX Iron Man, ES24TX Slim Pro and ES24TX Pro Micro. Choose the device in the Configurator like this:

| Module | Device in the Configurator |
|---|---|
| ES24TX (non-Pro Micro), ES24TX Lite, ES24TX Slim | `HappyModel ES24 2.4GHz TX` |
| ES24TX Pro Micro | `HappyModel ES24 Pro 2.4GHz TX` |
| ES24TX Slim Pro | `HappyModel ES24 Slim Pro 2.4GHz TX` |

For flashing via UART, take off the front cover to get access to the USB port and the dip switches or jumper blocks. Set them to the position for "TX Module Flashing via UART". The tabs show it for the Full Size, Lite, Slim, Slim Pro and Pro 1W modules:

=== "Full Size"

    <figure markdown>
    ![JumperFS](../../assets/images/jumper-es24Micro.png)
    <figcaption>ES24TX Full Size, Non Pro</figcaption>
    </figure>

=== "Lite"

    <figure markdown>
    ![JumperLite](../../assets/images/jumper-es24Lite.png)
    <figcaption>ES24TX Lite, for Jumper T-Lite</figcaption>
    </figure>

=== "Slim"

    <figure markdown>
    ![DipswitchSlim](../../assets/images/dipswitch-es24slim.png)
    <figcaption>ES24TX Slim, Iron Man</figcaption>
    </figure>

=== "Slim Pro"

    <figure markdown>
    ![DipswitchSlimPro](../../assets/images/dipswitch-es24slimPro.png)
    <figcaption>ES24TX Slim Pro</figcaption>
    </figure>

=== "Pro 1W"

    <figure markdown>
    ![DipswitchPro](../../assets/images/dipswitch-Pro.png)
    <figcaption>ES24TX Pro 1W</figcaption>
    </figure>

After flashing, return them to the "Normal Operation" position and reattach the cover. Make sure no wires are pinched and the antenna pigtail is connected properly.

## Happymodel ES900TX { #es900tx }

The ES915TX and ES868TX are STM32-based: see [Happymodel ES915TX and ES868TX](stm32.md#es915tx).

For flashing via UART, disassemble the module to get access to the USB port and the dip switches. Set switches 5 & 6 to On and the others to Off.

<figure markdown>
![JumperES900](../../assets/images/Jumper-es900tx.png)
</figure>

After flashing, return the dip switches to the "Normal Operation" position (1 & 2 On; 3, 4, 5 and 6 Off) and reassemble the module. Make sure no wires are pinched and the antenna pigtail is connected properly.

## HGLRC Hermes { #hglrc-hermes }

For flashing via UART, press and hold the recessed button at the back of the module while you attach the USB cable.

<figure markdown>
![HermesTX Back](../../assets/images/HermesBack.png)
</figure>

## iFlight Commando 8 { #iflight-commando }

!!! warning "WARNING"
    Make sure you select the Device Category (2.4GHz or 900MHz) that matches the hardware you have. The two use different hardware, and flashing the firmware of the other band can damage it.

There are two hardware revisions per band: `iFlight 2.4GHz TX` and `iFlight 2.4GHz TX V2`, `iFlight 900MHz TX` and `iFlight 900MHz TX V2`.

For flashing via UART, unscrew the two screws that hold the TX module to the back of the radio. Carefully lift the module to get access to the USB-C port. Do not tug too much: wires connect the module to the mainboard of the radio, along with the antenna cable of the module. Reassemble the module into the radio after flashing.

<figure markdown>
![Commando Back](../../assets/images/iFlight-cmndoUSB.jpg)
<figcaption>TX Module and USB-C connection</figcaption>
</figure>

## Jumper T-Lite V2 Internal { #jumper-internal }

The device is called `Jumper AION T-Lite 2.4GHz TX` in the Configurator.

The EdgeTX firmware that comes with this radio is a pre-release version. Update it before you use ETX Passthrough; the minimum version is listed in the [ETX Passthrough steps](updating.md#via-etx-passthrough).

The keys of this radio work differently from the typical steps:

- Long-press the ++"SYS"++ Key to open the System Menu and the Tools page with the Lua Scripts.
- A short-press on the ++"SYS"++ Key is equivalent to ++"< PAGE"++, a short-press on the ++"MDL"++ Key is equivalent to ++"PAGE >"++.
- Use the ++"Down"++ and ++"Up"++ Keys to scroll to the Serial Ports settings, to highlight `USB-VCP` and to set it to `CLI` mode. Press ++enter++ to edit and to confirm.

## Jumper T-Pro Internal { #aion-internal }

!!! danger "Advisory"
    Not all Jumper T-Pros come with an internal ELRS transmitter. Some come with a "JP4in1 multi-protocol module" or "CC2500 multi-protocol module". This section does not apply to those. Check the page you bought it from to determine which unit you purchased.

The device is called `Jumper AION T-Pro 2.4GHz TX` in the Configurator.

Updating via WiFi works as in the typical steps. ETX Passthrough and UART are recovery methods on this radio, because both need the radio to be opened. The EdgeTX firmware that comes with this radio is a pre-release version; update it before you use ETX Passthrough (the minimum version is listed in the [ETX Passthrough steps](updating.md#via-etx-passthrough)).

### Opening the T-Pro

You need a small Philips screwdriver. Ten small Philips screws keep both halves of the radio together.

<figure markdown>
![tPro screws](../../assets/images/tpro_screws.jpg)
</figure>

!!! warning "Handle with Care"
    There are wires connecting the module to the main board of the radio, along with battery leads. Do not yank out the back cover of the radio from its front half. You don't need to disconnect the wires from the mainboard.

### Recovery via ETX Passthrough { #via-etx-passthrough-recovery }

For this method, a wire has to be soldered from the Boot pad of the module to one of the momentary switches of the radio.

??? info "Steps for the recovery via ETX Passthrough (click/tap to expand)"
    1. Open the radio and solder a piece of wire from the Boot pad to one of the momentary switches on the radio, as shown below.

        <figure markdown>
        ![tPro janky boot](../../assets/images/tpro_bootOnSwitch.jpg)
        </figure>

    2. Reassemble the radio and tighten the ten screws.
    3. Follow the [ETX Passthrough steps](updating.md#via-etx-passthrough) up to and including the click on the **Flash** button.
    4. Wait for the Passthrough Init or Passthrough Done section of the log, then press the switch you wired to the Boot pad and hold it until the script has connected. See the image below for the correct timing.

        <figure markdown>
        ![tPro press it](../../assets/images/tpro_viaETXPress.png)
        </figure>

    5. Wait for the process to finish. A Green Success bar will show up in the ExpressLRS Configurator. If you didn't get the timing right and it fails, just retry.

        <figure markdown>
        ![tPro flashed](../../assets/images/tpro_viaETXSuccess.png)
        </figure>

    6. Unplug the radio from USB and check with the [ExpressLRS Lua Script](lua-howto.md#running-the-lua-script) that the firmware is updated or recovered.

    If you plan to use the switch as an Aux channel, remove the wire afterward. Leaving it connected means the Aux channel will output a constant "High" signal.

### Recovery via UART { #via-uart-recovery }

For this method, the internal module has to be disconnected from the mainboard of the radio and connected to an FTDI dongle or USB to Serial Adapter.

??? info "Steps for the recovery via UART (click/tap to expand)"
    <figure markdown>
    ![via UART](../../assets/images/Method_intTX_UART.png)
    </figure>

    1. Open the radio.
    2. Disconnect the internal module from the mainboard of the radio. Identify which version of the board you have, because the pin-out is different:

        - T-PRO-ELRS-1W (older versions of the T-Pro): the white wire is RX, the yellow wire is TX, the red wire is 5V and the black wire is GND.

            <figure markdown>
            ![tPro duplex](../../assets/images/tproUART.jpg)
            </figure>

        - T-PRO-ELRS-1W-V2.0 (newer versions): the first pin is TX, the second pin is RX, the third pin is 5V and the fourth pin is GND.

            <figure markdown>
            ![tPro duplex v2.0](../../assets/images/tproUART-v2.0.jpg)
            </figure>

    3. Connect these four wires to your FTDI dongle or USB to Serial Adapter: RX pin into the TX pin, TX pin into the RX pin, 5V to 5V and GND to GND.

        <figure markdown>
        ![tPro on Serial](../../assets/images/tproUART-USB.jpg)
        </figure>

    4. Hold down the Boot button on the module before you connect the Serial Adapter to the USB port of your computer. Keep it pressed until the adapter is connected.
    5. Flash with the Flashing Method `UART`, as in the [UART steps](updating.md#via-uart) from the launch of the Configurator on.

        !!! info "Attention"
            Incorrect or loose connections can cause this method to fail. If it does, disconnect the Serial Adapter from the USB, ensure you have the proper connection, and repeat the process. Press and hold the boot button before connecting the Serial Adapter to the USB.

    6. Disconnect the Serial Adapter and reconnect the module to the radio mainboard, as shown below.

        <figure markdown>
        ![tPro Connection](../../assets/images/tproUART-AllSet.jpg)
        </figure>

    7. Reassemble the radio, but do not put in the screws yet. Run the [ExpressLRS Lua Script](lua-howto.md#running-the-lua-script) to verify that the module works, then replace the screws and tighten them.

## Jumper T14 and T15 Internal { #jumper-t14-t15-internal }

!!! warning "WARNING"
    Make sure you select the Device Category (2.4GHz or 900MHz) that matches the hardware you have. The two use different hardware, and flashing the firmware of the other band can damage it.

The devices are called `Jumper AION T-14 2.4GHz TX`, `Jumper AION T-15 2.4GHz TX` and `Jumper AION T-14 900M TX` in the Configurator.

The keys of these radios work differently from the typical steps:

- Long-press the ++"SYS"++ Key to open the Tools page with the Lua Scripts.
- Long-press the ++context-menu++ "Menu" Key to open the System Menu for the ETX Passthrough steps.
- Use the ++"Down"++ and ++"Up"++ Keys to scroll to the Serial Ports settings, to highlight `USB-VCP` and to set it to `CLI` mode. Press ++enter++ to edit and to confirm.

## Jumper T20 Internal { #jumper-t20-internal }

!!! warning "WARNING"
    Make sure you select the Device Category (2.4GHz or 900MHz) that matches the hardware you have. The two use different hardware, and flashing the firmware of the other band can damage it.

    The T20 Gemini firmware will ONLY work on the T20 Gemini. Do not flash this target on the other T20 variants.

The devices are called `Jumper Gemini T-20 2.4GHz TX`, `Jumper AION T-20 2.4GHz TX` and `Jumper AION T-20 900M TX` in the Configurator.

The keys of this radio work as on the [Jumper T14 and T15](#jumper-t14-t15-internal).

## NamimnoRC Flash OLED { #flash2400 }

The Flash without OLED screen is STM32-based: see [NamimnoRC Flash (Non-OLED)](stm32.md#flash-non-oled).

For flashing via UART, the switch inside the module must be in the right position, as shown. This is the default, so unless you have moved it before, there is no need to open the module.

<figure markdown>
![Uart Select Switch](../../assets/images/flash_backpack.png)
</figure>

The left position of the switch is for flashing the [backpack](../../hardware/backpack/backpack-tx-setup.md). The right position is for flashing the TX itself.
