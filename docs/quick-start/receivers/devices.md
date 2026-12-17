---
template: main.html
description: Pinouts of specific ExpressLRS receivers and what is different or extra when wiring and updating them.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Every receiver is set up with the same three pages: [Receiver Wiring](wiring-up.md), [Configuring FC](configuring-fc.md) and [Typical Updating Steps](updating.md). This page only adds the pinout of specific receivers and what is different or extra for them. If your receiver is not listed here, nothing special is known about it and the three pages apply as they are.

The [Product Finder](../../product-finder.md) shows the name of each device in the ExpressLRS Configurator and the flashing methods it supports.

## Axisflying Thor { #axisflying-thor }

<figure markdown>
![Axis Thor RX connection](../../assets/images/rx-axis-thor.jpg)
<figcaption>Axis Thor</figcaption>
</figure>

## BetaFPV Nano, Lite and AIO 2.4GHz { #betafpv2400 }

<figure markdown>
![BetaFPV RX connection](../../assets/images/betaFPVrx2400.png)
<figcaption>BetaFPV Nano</figcaption>
</figure>

<figure markdown>
![BetaFPV RX Lite connection](../../assets/images/betaFPVrxLite.png)
<figcaption>BetaFPV Lite (Flat & Tower)</figcaption>
</figure>

Choose the device in the Configurator like this:

| Receiver | Device in the Configurator |
|---|---|
| Nano | `BETAFPV 2.4GHz Nano RX` |
| Lite, Tower and Flat | `BETAFPV 2.4GHz Lite RX` |
| AIO boards with a UART-based receiver | `BETAFPV 2.4GHz AIO RX` |

## BetaFPV Nano 900MHz { #betafpv900 }

<figure markdown>
![BetaFPV RX connection](../../assets/images/betaFPVrx900.png)
<figcaption>BetaFPV Nano</figcaption>
</figure>

## BetaFPV SuperD { #betafpv-superd }

This applies to the 2.4GHz and the 900MHz SuperD.

<figure markdown>
![betafpv SuperD](../../assets/images/BetaFPVSuperD.png)
<figcaption>BetaFPV SuperD Diversity Receiver, ESP-based</figcaption>
</figure>

- This receiver uses an RGB LED as indicator. In Bootloader Mode the firmware that drives the LED is not running, so the receiver looks as if it is off. This also happens when a Flight Controller pulls the RX pad `LOW` and puts the receiver into Bootloader Mode unintentionally: see [Receiver Wiring](wiring-up.md).
- For a manual upload via WiFi, use the `firmware.bin` file. Since ExpressLRS 3.3.0 and ExpressLRS Configurator 1.6.0 it is the only file that shows up for this receiver.

## DIY Receivers { #diy }

For building these receivers, see [DIY Hardware](../../hardware/special-targets/diy.md) and the [Hardware Repository](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB).

| Receiver | Method | Target |
|---|---|---|
| 2.4GHz, ESP8285 | Passthrough | `DIY_2400_RX_ESP8285_SX1280_via_BetaflightPassthrough` |
| 2.4GHz, ESP8285 | WiFi | `DIY_2400_RX_ESP8285_SX1280_via_WIFI` |
| 2.4GHz, ESP8285 | FTDI | `DIY_2400_RX_ESP8285_SX1280_via_UART` |
| 2.4GHz, STM32 (ExpressLRS 3.x) | Passthrough | `DIY_2400_RX_STM32_CCG_Nano_v0_5_via_BetaflightPassthrough` |
| 2.4GHz, STM32 (ExpressLRS 3.x) | STLink | `DIY_2400_RX_STM32_CCG_Nano_v0_5_via_STLINK` |
| 900MHz, ESP8285 | Passthrough | `DIY_900_RX_ESP8285_SX127x_via_BetaflightPassthrough` |
| 900MHz, ESP8285 | FTDI | `DIY_900_RX_ESP8285_SX127x_via_UART` |

## Foxeer LNA and Lite 2.4GHz { #foxeer2400 }

<figure markdown>
![Foxeer ELRS](../../assets/images/FoxeerWiring.png)
<figcaption>Foxeer LNA and Lite ELRS 2.4GHz</figcaption>
</figure>

## GEPRC Nano 2.4GHz { #geprc2400 }

<figure markdown>
![GEPRC Nano 2.4GHz](../../assets/images/GEPRC-Nano2400.png)
<figcaption>GEPRC Nano</figcaption>
</figure>

<figure markdown>
![GEPRC NanoSE 2.4GHz](../../assets/images/GEPRC-NanoSE.png)
<figcaption>GEPRC Nano SE</figcaption>
</figure>

!!! warning "Identify your receiver and flash the correct target"
    You MUST flash the correct firmware target to your receiver in order for it to work properly. Look closely at your receiver and make sure you select the correct firmware target. Flashing the wrong target will result in extremely poor range or failure to connect.

<figure markdown>
![GEPRC Receiver Identification](../../assets/images/GEPRC_24_Receivers.png)
<figcaption>How to identify the correct GEPRC 2.4GHz receiver target</figcaption>
</figure>

## GEPRC Nano and True Diversity 900MHz { #geprc900 }

<figure markdown>
![GEPRC 900MHz](../../assets/images/GEPRC-Nano900.png)
<figcaption>GEPRC Nano 900MHz</figcaption>
</figure>

<figure markdown>
![GEPRC New 900MHz](../../assets/images/geprc-new900.png)
<figcaption>GEPRC Nano PA500 900MHz and True Diversity 900MHz</figcaption>
</figure>

## Happymodel EP1, EP2 and EP Dual { #hmep2400 }

<figure markdown>
![HM2400 connection](../../assets/images/EPWiring.png)
</figure>

The EP1 and EP2 share the device `HappyModel EP1/EP2 2.4GHz RX`; the EP Dual is `HappyModel EP Dual 2.4GHz RX`.

For a manual upload via WiFi, since ExpressLRS 3.3.0 and ExpressLRS Configurator 1.6.0 only one file shows up:

- EP1 and EP2: `firmware.bin.gz`. Use this file as is, without extracting or unzipping.
- EP Dual: `firmware.bin`.

## Happymodel ES900RX and ES900 Dual { #hmes900 }

The ES915RX and ES868RX are STM32-based: see [Happymodel ES915RX and ES868RX](#es915rx).

<figure markdown>
![HM2400 connection](../../assets/images/es900rx-conn.png)
<figcaption>Happymodel ES900RX</figcaption>
</figure>

For a manual upload via WiFi, since ExpressLRS 3.3.0 and ExpressLRS Configurator 1.6.0 only one file shows up:

- ES900RX: `firmware.bin.gz`. Use this file as is, without extracting or unzipping.
- ES900 Dual: `firmware.bin`.

## HGLRC Hermes and Gemini 2.4GHz { #hglrc-hermes2400 }

<figure markdown>
![HGLRC Hermes 2.4GHz](../../assets/images/Hermes-RxWiring.png)
<figcaption>HGLRC Hermes 2.4GHz</figcaption>
</figure>

## HGLRC Hermes and Gemini 900MHz { #hglrc-hermes900 }

<figure markdown>
![HGLRC Hermes RX 900MHz](../../assets/images/Hermes-RxWiring-900.png)
<figcaption>HGLRC Hermes 900MHz</figcaption>
</figure>

## iFlight 2.4GHz { #iflight2400 }

<figure markdown>
![iFlight Dipole](../../assets/images/iFlight-2400Dipole.png)
<figcaption>IFlight 2.4GHz</figcaption>
</figure>

<figure markdown>
![iFlight SMD](../../assets/images/iFlight-2400smd.png)
<figcaption>IFlight 2.4GHz</figcaption>
</figure>

!!! warning "Identify your receiver and flash the correct target"
    You MUST flash the correct firmware target to your receiver in order for it to work properly. Look closely at your receiver and make sure you select the correct firmware target. Flashing the wrong target will result in extremely poor range or failure to connect.

<figure markdown>
![iFlight 2.4GHz Receiver Identification](../../assets/images/iflight-2400ident.png)
<figcaption>How to identify the correct iFlight 2.4GHz receiver target</figcaption>
</figure>

The devices are `iFlight 2.4GHz RX`, `iFlight 2.4GHz Nano RX` (the smaller one), `iFlight 2.4GHz 500mW RX` and `iFlight 2.4GHz 250mW Diversity RX` (two antennas).

## iFlight 900MHz { #iflight900 }

<figure markdown>
![iFlight Dipole](../../assets/images/iFlight-2400Dipole.png)
<figcaption>IFlight 900MHz</figcaption>
</figure>

!!! warning "Identify your receiver and flash the correct target"
    You MUST flash the correct firmware target to your receiver in order for it to work properly. Look closely at your receiver and make sure you select the correct firmware target. Flashing the wrong target will result in extremely poor range or failure to connect.

<figure markdown>
![iFlight 900MHz Receiver Identification](../../assets/images/iflight-900ident.png)
<figcaption>How to identify the correct iFlight 900MHz receiver target</figcaption>
</figure>

The devices are `iFlight 900MHz RX`, `iFlight 900MHz Nano RX` (the smaller one), `iFlight 900MHz 500mW RX` and `iFlight 900MHz 500mW Diversity RX` (two antennas).

## Jumper Aion Mini and Nano { #jumper-aion }

<figure markdown>
![Jumper Aion RX](../../assets/images/JumperAionRX.png)
<figcaption>Jumper Aion Mini/Nano</figcaption>
</figure>

To tell the two apart: the Aion Mini has its antenna near the center, beside the boot button. The Aion Nano has its antenna near the edge, with another chip beside it.

## Matek R24-D and R24-S { #matek2400 }

<figure markdown>
![Matek R24-d](../../assets/images/ELRS-R24-D.jpg)
<figcaption>R24-D Diversity</figcaption>
</figure>

<figure markdown>
![Matek R24-d](../../assets/images/ELRS-R24-S.jpg)
<figcaption>R24-S SMD</figcaption>
</figure>

## NamimnoRC Flash { #flash2400 }

### ESP or STM32? { #check-your-target }

The Flash and the Voyager receivers exist in an ESP8285-based and in an STM32-based version. The ESP-based ones support WiFi updating and are set up like every other receiver. The STM32-based ones only run ExpressLRS 3.x: see [NamimnoRC Flash and Voyager (STM32)](#namimno-stm).

The simplest way to tell them apart: if on the rear of the receiver (the side without the U.fl/SMD antenna) there is a large white component with the label **RainSun** (pictured below), you have an ESP-based receiver. If it is not there, you have an STM32-based one.

<figure markdown>
![RainSun Antenna](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/antenna.jpg){ width=30% }
<figcaption>RainSun Antenna</figcaption>
</figure>

New versions of the receiver have a PCB WiFi antenna instead of the RainSun SMD antenna. These are ESP-based as well.

In the Configurator, the ESP-based receivers are `NamimnoRC Flash ESP 2.4GHz RX` and `NamimnoRC Flash 100mW Diversity 2.4GHz RX`.

### Pinouts

<figure markdown>
![NamimnoRC Flash](../../assets/images/Pinout-Flash.png){ width=80% }
<figcaption>Flash v1; ESP-based</figcaption>
![NamimnoRC Flash V2 SMD](../../assets/images/Namimno-Flash-RX-V2_S.png){ width=80% }
<figcaption>Flash V2 SMD; ESP-based</figcaption>
![NamimnoRC Flash V2 T](../../assets/images/Namimno-Flash-RX-V2_T.png){ width=80% }
<figcaption>Flash V2 T-Dipole; ESP-based</figcaption>
![NamimnoRC Flash V2 Diversity](../../assets/images/Namimno-Flash-RX-V2_D.png){ width=80% }
<figcaption>Flash V2 Diversity; ESP-based</figcaption>
</figure>

## NamimnoRC Voyager { #voyager900 }

Check first whether your receiver is ESP-based or STM32-based, as described for the [NamimnoRC Flash](#check-your-target). In the Configurator, the ESP-based receiver is `NamimnoRC Voyager ESP 900MHz RX`.

<figure markdown>
![NamimnoRC Voyager](../../assets/images/Pinout-Voyager.png){ width=80% }
</figure>

## RadioMaster RP1, RP2 and RP3 { #radiomaster-rp-2400 }

<figure markdown>
![RadioMaster RP1 2.4GHz wiring pinout](../../assets/images/RM-RP1.png)
<figcaption>RadioMaster RP1 2.4GHz</figcaption>
</figure>

<figure markdown>
![RadioMaster RP2 2.4GHz wiring pinout](../../assets/images/RM-RP2.png)
<figcaption>RadioMaster RP2 2.4GHz</figcaption>
</figure>

<figure markdown>
![RadioMaster RP3 2.4GHz wiring pinout](../../assets/images/RM-RP3.png)
<figcaption>RadioMaster RP3 2.4GHz</figcaption>
</figure>

## Vantac 2.4GHz { #vantac2400 }

<figure markdown>
![Vantac ELRS](../../assets/images/vantac-elrs2.4_rx.png)
<figcaption>Vantac ELRS 2.4GHz</figcaption>
</figure>

## STM32-based Receivers (ExpressLRS 3.x) { #stm32 }

!!! warning "Attention"
    ExpressLRS 4.x no longer supports STM32-based hardware. This includes the Happymodel PP, ES915 Tx and Rx, early NamimnoRC Flash and Voyager, FrSky R9, SIYI and ImmersionRC hardware.

    The STM32 platform's limited compute resources and feature gaps (WiFi, Bluetooth, Backpacks) made for an inferior version of ExpressLRS that necessitated disproportionate maintenance burden for the Dev Team.

These receivers have no WiFi and are not covered by the [Typical Updating Steps](updating.md). The two methods below are the same for all of them. Read the section of your receiver first: it says which method you can use, what to do before, and where to connect an STLink.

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

### FrSky R9 { #r9 }

Devices in the Configurator: Device Category `FrSky 900 MHz`; `FrSky R9MM/Mini 900MHz RX`, `FrSky R9MX 900MHz RX`, `FrSky R9 Slim 900MHz RX` (if already flashed via STLink), `FrSky R9 Slim Plus 900MHz RX` and `FrSky R9 Slim Plus OTA 900MHz RX`.

#### Bootloaders { #bootloaders }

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

#### Troubleshooting No Sync { #troubleshooting-no-sync }

- Setting the External RF module to `PPM` mode helps.
- Check if the receiver has its LED lit up or if it's powered.
- Check whether you've set your `Max Bauds` to `115200`, especially if you're using a **QX7** or an **X9D** (on OneBit Firmware or EdgeTX). If so, put it back to `400000` and try again.

#### Wiring and Updating

<figure markdown>
![FC Wiring](../../assets/images/FCWiringR9.jpg)
<figcaption>Wiring up receiver</figcaption>
</figure>

This will be the same wiring you'll use for flying and the subsequent firmware updates (via Passthrough). Forget the factory wiring guide! The R9Slim needs to be flashed via STLink first before you wire it up to your Flight Controller.

**via Passthrough:** make sure the bootloader is already flashed to your R9 receiver. When you hold the boot button and plug in the USB, release the button once the green and red LEDs blink alternately.

**via STLink:** the pads are shown below.

<figure markdown>
![r9mm_mini pinout](../../assets/images/r9mm_mini_pinout.png)
<figcaption>R9Mini/R9MM</figcaption>
</figure>

<figure markdown>
![r9MX STLink connection](../../assets/images/r9mxstlink.png)
<figcaption>R9MX</figcaption>
</figure>

<figure markdown>
![r9slim STLINK connection](../../assets/images/r9slim-stlink.jpg)
<figcaption>R9Slim/R9Slim+</figcaption>
</figure>

### Happymodel ES915RX and ES868RX { #es915rx }

Devices in the Configurator: Device Category `Happymodel 900 MHz`; `HappyModel ES915 RX`.

Both methods can be used. The pinout is the same as on the [Happymodel ES900RX](#hmes900).

### Happymodel PP { #hmpp2400 }

Devices in the Configurator: Device Category `Happymodel 2.4 GHz`; `HappyModel PP 2.4GHz RX`.

<figure markdown>
![HM2400 connection](../../assets/images/PPWiring.png)
<figcaption>Happymodel PP</figcaption>
</figure>

The PP doesn't have a `Boot` pad, so there's no need to bridge any pads for Passthrough.

**via STLink:** the pads are shown below.

<figure markdown>
![PP STLink](../../assets/images/ppSTLink.png)
</figure>

### ImmersionRC Ghost Atto and Zepto { #ghost2400 }

Devices in the Configurator: Device Category `ImmersionRC 2.4 GHz`; `Ghost Atto 2.4GHz RX`.

**via STLink:** the only way to flash the Ghost Atto/Zepto to ExpressLRS for the first time is by using STLink. This is a one-way process. There is no returning to the factory firmware after flashing.

<figure markdown>
![ghost atto](../../assets/images/GHST_ATTO_V1.1_PINOUT.png)
<figcaption>ImmersionRC Ghost</figcaption>
</figure>

**via Passthrough:** this method can only be used to UPDATE the ExpressLRS firmware on a Ghost Atto/Zepto.

### Jumper R9 Mini { #jumper900 }

Devices in the Configurator: Device Category `Jumper 900 MHz`; `Jumper 900 Mini RX`.

**via STLink:** the only way to flash the Jumper R9 Mini to ExpressLRS for the first time is by using STLink. This is a one-way process. There is no returning to the factory firmware after flashing.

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

**via Passthrough:** this method can only be used to UPDATE the ExpressLRS firmware on a Jumper R9 Mini.

### NamimnoRC Flash and Voyager (STM32) { #namimno-stm }

To find out whether your receiver is STM32-based, see [ESP or STM32?](#check-your-target).

Devices in the Configurator: `NamimnoRC Flash STM 2.4GHz RX` in the Device Category `NamimnoRC 2.4 GHz`, and `NamimnoRC Voyager STM 900MHz RX` in the Device Category `NamimnoRC 900 MHz`.

Both methods can be used.

### SIYI FR Mini { #siyifrmini }

Devices in the Configurator: Device Category `SIYI 2.4 GHz`; `SIYI FM30 Mini 2.4GHz RX`.

This is only guaranteed to work on the v3.0 of the receiver.

**via STLink:** the only way to flash the FR Mini to ExpressLRS for the first time is using STLink. This is a one-way process, there is no returning to the stock firmware after flashing.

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

**via Passthrough:** this method can only be used to UPDATE the ExpressLRS firmware on an FR Mini.
