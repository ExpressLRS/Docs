---
template: main.html
description: Flashing and wiring STM32-based ExpressLRS receivers, which only run ExpressLRS 3.x - FrSky R9, Happymodel PP and ES915RX, ImmersionRC Ghost, Jumper R9 Mini, NamimnoRC and SIYI.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x no longer supports STM32-based hardware. This includes the Happymodel PP, ES915 Tx and Rx, early NamimnoRC Flash and Voyager, FrSky R9, SIYI and ImmersionRC hardware.

    The STM32 platform's limited compute resources and feature gaps (WiFi, Bluetooth, Backpacks) made for an inferior version of ExpressLRS that necessitated disproportionate maintenance burden for the Dev Team.

In the ExpressLRS Configurator, these devices are only listed while a 3.x release is selected. With a 4.x release selected they do not appear.

These receivers have no WiFi and are not covered by the [Typical Updating Steps](updating.md). Read the section of your receiver first: it says which method you can use, what to do before, and where to connect an STLink.

| Receiver | Flashing methods |
|---|---|
| [FrSky R9Mini/R9MM, R9MX and R9Slim+](#r9) | Passthrough, once the ExpressLRS bootloader is flashed; or STLink |
| [FrSky R9Slim](#r9) | STLink for the first flash, Passthrough for updates |
| [Happymodel ES915RX and ES868RX](#es915rx) | Passthrough or STLink |
| [Happymodel PP](#hmpp2400) | Passthrough or STLink |
| [ImmersionRC Ghost Atto and Zepto](#ghost2400) | STLink for the first flash, Passthrough for updates |
| [Jumper R9 Mini](#jumper900) | STLink for the first flash, Passthrough for updates |
| [NamimnoRC Flash and Voyager (STM32)](#namimno-stm) | Passthrough or STLink |
| [SIYI FR Mini](#siyifrmini) | STLink for the first flash, Passthrough for updates |

## Flashing Methods { #flashing-methods }

The steps of the two methods are the same for all of these receivers.

Wire the receiver as described in [Receiver Wiring](wiring-up.md) and set up the Flight Controller as described in [Configuring FC](configuring-fc.md): Serial RX on the UART of the receiver, the protocol `CRSF`, `serialrx_inverted = off` and `serialrx_halfduplex = off`. Passthrough flashing will not go through if any of these are set differently.

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough-stm.png)
    </figure>

    1. Make sure your receiver is wired and your Flight Controller is configured as described above.

        !!! Warning "Important Step!"
            This is an important step and guarantees updating success.

        - Disconnect and close your FC Configurator app (Betaflight Configurator, INAV Configurator, etc).
        - If your receiver powers up with just USB connected to your flight controller, unplug it. Press and Hold the boot button on the receiver (not the FC) and then plug in the USB. Release the button right after the LED turns solid.
        - If your receiver only powers up with a LiPo connected to your flight controller, unplug it. Then unplug-replug the USB cable to your flight controller. Do not replug LiPo yet. When you plug in the LiPo later, make sure you have some airflow blowing over your Video Transmitter (VTX), or temporarily unplug it from the Flight Controller.

    2. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
        - Make sure `Official Releases` is active from the horizontal tab.
        - Ensure you select the Released version you want to flash into your Receiver.
    3. Select the Device Category and Device target matching your hardware.
    4. Set the Flashing Method to `BetaflightPassthrough`
    5. Set the [firmware options](../firmware-options.md) for your device.
        - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
        - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
    6. Click the ++"Flash"++ button.
    7. Wait for the `Retry...` lines to appear in the Build Log. Connect the LiPo to power up the Receiver if it only powers up with a LiPo connected.
        - `Retry...` lines will not show up if your receiver is already in bootloader mode and gets powered up by USB.
    8. Wait for the process to finish. A Green Success bar will show up in the ExpressLRS Configurator.
    9. The LED on the Receiver should return to Slow Blinking LED pattern after a few seconds.

        <figure markdown>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_RX_STLink-stm.png)
    </figure>

    1. Disconnect the Receiver from your Flight Controller.
    2. Wire up the Receiver into an STLink V2 dongle. Find the `CLK`, `DIO`, `3v3` and `GND` pads, shown in the section of your receiver below, and wire them to the corresponding pins of the dongle.
    3. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
        - Make sure `Official Releases` is active from the horizontal tab.
        - Ensure you select the Released version you want to flash into your Receiver.
    4. Select the Device Category and Device target matching your hardware.
    5. Set the Flashing Method to `STLink`
    6. Set the [firmware options](../firmware-options.md) for your device.
        - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
        - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
    7. Click the ++"Flash"++ button.
    8. Wait for the process to finish. A Green Success bar will show up in the ExpressLRS Configurator.
    9. The LED on the Receiver should return to Slow Blinking LED pattern after a few seconds.

        <figure markdown>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>

    10. Rewire your receiver to your Flight Controller.

## FrSky R9 { #r9 }

Devices in the Configurator: Device Category `FrSky 900 MHz`; `FrSky R9MM/Mini 900MHz RX`, `FrSky R9MX 900MHz RX`, `FrSky R9 Slim 900MHz RX` (if already flashed via STLink), `FrSky R9 Slim Plus 900MHz RX` and `FrSky R9 Slim Plus OTA 900MHz RX`.

### Bootloaders { #bootloaders }

The R9Mini/R9MM, R9MX and R9Slim+ require ExpressLRS Bootloaders to be flashed before the ExpressLRS firmware. The R9Slim doesn't have a bootloader and its first flash requires STLink.

Download the bootloader `.frk` file for your respective receiver. The files are as follows:

- R9mm/mini: [`r9mm_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9mm_elrs_bl.frk?raw=true) (14kB) or [`r9mm_no_btn_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9mm_no_btn_elrs_bl.frk?raw=true) (14kB) (no_btn bootloader is only used if your bind/boot button on the receiver is faulty or has gone bad.)
- R9MX: [`r9mx_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9mx_elrs_bl.frk?raw=true) (20kB)
- R9Slim+ (ACCST): [`r9slim_plus_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9slim_plus_elrs_bl.frk?raw=true) (14kB)
- R9Slim+ (ACCESS/OTA): [`r9slim_plus_ota_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9slim_plus_ota_elrs_bl.frk?raw=true) (18kB)

Copy the relevant file to your handset's SD card (You can put it inside `/FIRMWARE` folder for easy access).

Wire the receiver to your radio's Smart Port, as shown:

<figure markdown>
![BL Flashing](../../assets/images/Bootloader-Flashing.jpg)
</figure>

Next, flash the `.frk` via the `S.port` flashing option in `OpenTX` or `EdgeTX` :zap: (It helps if the External RF module is set to `PPM` mode.)

- Open the System Menu on the Radio
    - For radio handsets with dedicated System Key, press the ++"SYS"++ Key.
    - For radio handsets with a single Menu Key, long-press the ++context-menu++ Key.
- Press the ++"Page"++ Key until you reach the `SD-HC Card` page.
- Select the `FIRMWARE` folder and press ++enter++.
- Select the `.frk` bootloader file then long-press the ++enter++ Key.
- Select **Flash external module** and press ++enter++
- Press ++enter++ once the Writing is complete.

Once done, unplug the receiver and your bootloader is flashed.

You only need to flash the Bootloader ONCE. After it's flashed into the receiver, you **don't** have to reflash it in every update.

### Troubleshooting No Sync { #troubleshooting-no-sync }

- Setting the External RF module to `PPM` mode helps.
- Check if the receiver has its LED lit up or if it's powered.
- Check whether you've set your `Max Bauds` to `115200`, especially if you're using a **QX7** or an **X9D** (on OneBit Firmware or EdgeTX). If so, put it back to `400000` and try again.

### Wiring and Updating

<figure markdown>
![FC Wiring](../../assets/images/FCWiringR9.jpg)
<figcaption>Wiring up receiver</figcaption>
</figure>

This will be the same wiring you'll use for flying and the subsequent firmware updates (via Passthrough). Forget the factory wiring guide! The R9Slim needs to be flashed via STLink first before you wire it up to your Flight Controller.

**[via Passthrough](#via-passthrough):** make sure the bootloader is already flashed to your R9 receiver. When you hold the boot button and plug in the USB, release the button once the green and red LEDs blink alternately.

**[via STLink](#via-stlink):** connect the dongle to the pads of your receiver:

=== "R9Mini/R9MM"

    <figure markdown>
    ![r9mm_mini pinout](../../assets/images/r9mm_mini_pinout.png)
    <figcaption>R9Mini/R9MM</figcaption>
    </figure>

=== "R9MX"

    <figure markdown>
    ![r9MX STLink connection](../../assets/images/r9mxstlink.png)
    <figcaption>R9MX</figcaption>
    </figure>

=== "R9Slim/R9Slim+"

    <figure markdown>
    ![r9slim STLINK connection](../../assets/images/r9slim-stlink.jpg)
    <figcaption>R9Slim/R9Slim+</figcaption>
    </figure>

## Happymodel ES915RX and ES868RX { #es915rx }

Devices in the Configurator: Device Category `Happymodel 900 MHz`; `HappyModel ES915 RX`.

Both [flashing methods](#flashing-methods) can be used.

<figure markdown>
![ES915RX connection](../../assets/images/es900rx-conn.png)
<figcaption>Happymodel ES915RX and ES868RX; the pinout is the same as on the ES900RX</figcaption>
</figure>

## Happymodel PP { #hmpp2400 }

Devices in the Configurator: Device Category `Happymodel 2.4 GHz`; `HappyModel PP 2.4GHz RX`.

<figure markdown>
![HM2400 connection](../../assets/images/PPWiring.png)
<figcaption>Happymodel PP</figcaption>
</figure>

The PP doesn't have a `Boot` pad, so there's no need to bridge any pads for Passthrough.

**[via STLink](#via-stlink):** the pads are shown below.

<figure markdown>
![PP STLink](../../assets/images/ppSTLink.png)
</figure>

## ImmersionRC Ghost Atto and Zepto { #ghost2400 }

Devices in the Configurator: Device Category `ImmersionRC 2.4 GHz`; `Ghost Atto 2.4GHz RX`.

**[via STLink](#via-stlink):** the only way to flash the Ghost Atto/Zepto to ExpressLRS for the first time is by using STLink. This is a one-way process. There is no returning to the factory firmware after flashing.

<figure markdown>
![ghost atto](../../assets/images/GHST_ATTO_V1.1_PINOUT.png)
<figcaption>ImmersionRC Ghost</figcaption>
</figure>

**[via Passthrough](#via-passthrough):** this method can only be used to UPDATE the ExpressLRS firmware on a Ghost Atto/Zepto.

## Jumper R9 Mini { #jumper900 }

Devices in the Configurator: Device Category `Jumper 900 MHz`; `Jumper 900 Mini RX`.

**[via STLink](#via-stlink):** the only way to flash the Jumper R9 Mini to ExpressLRS for the first time is by using STLink. This is a one-way process. There is no returning to the factory firmware after flashing.

Connect `+ to 3v3`, `- to GND`, `C to CLK` and `D to DIO`.

<figure markdown>
![Jumper R9 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/r900mini-rx/r900mini-side2-closeup.jpg){ style="display: block; margin-left: auto; margin-right: auto; width:70%;" }
<figcaption>Jumper R9 Mini</figcaption>
</figure>

Because those pins are so small one option is to only solder wires on the `CLK` and `DIO` pads, then power the receiver with the 5v pin with an external power source. Connect - (GND) to both power source and the STLink dongle.

Before flashing, disable 'Readout Protection'. To do this download the [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) and follow this quick how to video. Or alternatively under Linux you can use [OpenOCD](../../software/open-ocd.md).

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/SEYQ1HpRmk0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

After flashing, connect RX2 and TX2 to the flight controller. You will need to solder on the STM32 pins shown above.

**[via Passthrough](#via-passthrough):** this method can only be used to UPDATE the ExpressLRS firmware on a Jumper R9 Mini.

## NamimnoRC Flash and Voyager (STM32) { #namimno-stm }

To find out whether your receiver is STM32-based, see [NamimnoRC Flash and Voyager](devices.md#flash2400).

Devices in the Configurator: `NamimnoRC Flash STM 2.4GHz RX` in the Device Category `NamimnoRC 2.4 GHz`, and `NamimnoRC Voyager STM 900MHz RX` in the Device Category `NamimnoRC 900 MHz`.

Both [flashing methods](#flashing-methods) can be used.

## SIYI FR Mini { #siyifrmini }

Devices in the Configurator: Device Category `SIYI 2.4 GHz`; `SIYI FM30 Mini 2.4GHz RX`.

This is only guaranteed to work on the v3.0 of the receiver.

**[via STLink](#via-stlink):** the only way to flash the FR Mini to ExpressLRS for the first time is using STLink. This is a one-way process, there is no returning to the stock firmware after flashing.

Find the `CLK`, `DIO`, `RST`, `3v3` (VDD) and `GND` pads and wire them to the corresponding pins of the dongle.

!!! warning "NOTICE"
    VDD is 3.3v ONLY! Do not connect 5v here! :fire:

<figure markdown>
![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-12.JPG)
</figure>

<figure markdown>
![stlink](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-13.JPG)
<figcaption>SIYI FR Mini</figcaption>
</figure>

After flashing, wire the receiver to your Flight Controller like this:

| Flight Controller | FR Mini Receiver |
|---|---|
| 5V | VDD |
| GND | GND |
| RX | TX2 |
| TX | RX2 |

<figure markdown>
![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-16.JPG)
</figure>

<figure markdown>
![pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-17.JPG)
</figure>

Thanks to `@JupaCreations` ([website](http://www.jupacreations.com/)) for contributing.

**[via Passthrough](#via-passthrough):** this method can only be used to UPDATE the ExpressLRS firmware on an FR Mini.
