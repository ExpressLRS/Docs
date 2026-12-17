---
template: main.html
description: What is different or extra when updating a specific ExpressLRS TX module or a radio with an internal module - switches, buttons, drivers and recovery procedures.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Update your TX module with the [Typical Updating Steps](updating.md). This page only lists what is different or extra for a specific module or radio. If yours is not listed here, nothing special is known about it and the typical steps apply as they are.

The [Product Finder](../../product-finder.md) shows the name of each device in the ExpressLRS Configurator and the flashing methods it supports.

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

## BetaFPV Lite Radio 3 Pro { #betafpvlr3pro }

Not every Lite Radio 3 Pro has an internal ExpressLRS module. A sticker at the bottom of the box the radio came in shows the barcode, the stick mode and the type of the radio.

The EdgeTX firmware that comes with this radio is a pre-release version. Update it before you use ETX Passthrough; the minimum version is listed in the [ETX Passthrough steps](updating.md#via-etx-passthrough).

## DIY TX Modules { #diy }

For building these modules, see [DIY Hardware](../../hardware/special-targets/diy.md).

Plug the ESP32 or the TTGo of the DIY TX into the USB of your computer. Then select the target that matches your RF chip or board version and press **Build & Flash**. Further updates can be performed by building and flashing the `.bin` file to the external module using OpenTX.

| Module | Targets |
|---|---|
| 2.4GHz, ESP32 | `DIY_2400_TX_ESP32_SX1280_E28_via_UART`<br />`DIY_2400_TX_ESP32_SX1280_LORA1280F27_via_UART`<br />`DIY_2400_TX_ESP32_SX1280_Mini_via_UART` |
| 900MHz, ESP32 | `DIY_900_TX_ESP32_SX127x_E19_via_UART`<br />`DIY_900_TX_ESP32_SX127x_RFM95_via_UART` |
| 900MHz, TTGo | `DIY_900_TX_TTGO_V1_SX127x_via_UART`<br />`DIY_900_TX_TTGO_V2_SX127x_via_UART` |

## EMAX Nano and OLED TX { #emax }

The 2.4GHz and the 900MHz modules come with a 3.x-ready firmware installed. You don't need to reflash them. You can use the [Web UI](../webui.md) to change the Binding Phrase or any of the firmware options.

## Happymodel ES24TX { #es24tx }

This applies to the ES24TX, ES24TX Lite, ES24TX Iron Man, ES24TX Slim Pro and ES24TX Pro Micro. Choose the device in the Configurator like this:

| Module | Device in the Configurator |
|---|---|
| ES24TX (non-Pro Micro), ES24TX Lite, ES24TX Slim | `HappyModel ES24 2.4GHz TX` |
| ES24TX Pro Micro | `HappyModel ES24 Pro 2.4GHz TX` |
| ES24TX Slim Pro | `HappyModel ES24 Slim Pro 2.4GHz TX` |

For flashing via UART, take off the front cover to get access to the USB port and the dip switches or jumper blocks. Set them to the position for "TX Module Flashing via UART":

<figure markdown>
![JumperFS](../../assets/images/jumper-es24Micro.png)
<figcaption>ES24TX Full Size, Non Pro</figcaption>
</figure>

<figure markdown>
![JumperLite](../../assets/images/jumper-es24Lite.png)
<figcaption>ES24TX Lite, for Jumper T-Lite</figcaption>
</figure>

<figure markdown>
![DipswitchSlim](../../assets/images/dipswitch-es24slim.png)
<figcaption>ES24TX Slim, Iron Man</figcaption>
</figure>

<figure markdown>
![DipswitchSlimPro](../../assets/images/dipswitch-es24slimPro.png)
<figcaption>ES24TX Slim Pro</figcaption>
</figure>

<figure markdown>
![DipswitchPro](../../assets/images/dipswitch-Pro.png)
<figcaption>ES24TX Pro 1W</figcaption>
</figure>

After flashing, return them to the "Normal Operation" position and reattach the cover. Make sure no wires are pinched and the antenna pigtail is connected properly.

## Happymodel ES900TX { #es900tx }

The ES915TX and ES868TX are STM32-based: see [Happymodel ES915TX and ES868TX](#es915tx).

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

## Jumper Aion Nano { #jumper-aion }

Jumper has switched to a different USB-to-UART chip on some of these modules. They are detected as "USB-Enhanced Serial CH9102" and need the [CH9102 driver](https://sparks.gogo.co.nz/ch340.html) instead of the `CP210x` driver.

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

The Flash without OLED screen is STM32-based: see [NamimnoRC Flash (Non-OLED)](#flash-non-oled).

For flashing via UART:

- The module is detected as a "USB-SERIAL CH340" device. Windows users need the [CH340 Drivers](https://sparks.gogo.co.nz/assets/_site_/downloads/CH34x_Install_Windows_v3_4.zip): unzip the file and run the installer. For other operating systems, download the drivers from [this site](http://www.wch-ic.com/downloads/CH341SER_ZIP.html).
- The switch inside the module must be in the right position, as shown. This is the default, so unless you have moved it before, there is no need to open the module.

<figure markdown>
![Uart Select Switch](../../assets/images/flash_backpack.png)
</figure>

The left position of the switch is for flashing the [backpack](../../hardware/backpack/backpack-tx-setup.md). The right position is for flashing the TX itself.

## RadioMaster Bandit and Ranger { #rm-bandit-ranger }

The Bandit (900MHz) and Ranger (2.4GHz) modules, including the Micro and Nano versions, come with a 3.x-ready firmware installed. You don't need to reflash them. You can use the [Web UI](../webui.md) to change the Binding Phrase or any of the firmware options.

## RadioMaster Internal Modules { #rm-internal }

This applies to the Zorro, TX16S, TX12, Boxer, Pocket and MT12.

These radios are also sold without an internal ExpressLRS module. The "ELRS" sticker on the packaging and on the JR module bay looks like this:

<figure markdown>
![Internal ELRS Marking](../../assets/images/ELRS-variant-Box.jpg)
<figcaption>Example Sticker On RadioMaster Handset/Radios</figcaption>
</figure>

## Vantac Lite { #vantac-lite }

For flashing via UART, the module needs the CH340 driver. Windows users download the [CH340 Windows Drivers](https://sparks.gogo.co.nz/assets/_site_/downloads/CH34x_Install_Windows_v3_4.zip). For other operating systems, download the drivers from [this site](http://www.wch-ic.com/downloads/CH341SER_ZIP.html).

## STM32-based TX Modules (ExpressLRS 3.x) { #stm32 }

!!! warning "Attention"
    ExpressLRS 4.x no longer supports STM32-based hardware. This includes the Happymodel PP, ES915 Tx and Rx, early NamimnoRC Flash and Voyager, FrSky R9, SIYI and ImmersionRC hardware.

    The STM32 platform's limited compute resources and feature gaps (WiFi, Bluetooth, Backpacks) made for an inferior version of ExpressLRS that necessitated disproportionate maintenance burden for the Dev Team.

These modules have no WiFi and are not covered by the [Typical Updating Steps](updating.md). The two methods below are the same for all of them, except the SIYI FM30. Read the section of your module first: it says which method you can use, what to do before, and where to connect an STLink.

=== "via Stock_BL"

    <figure markdown>
    ![via BL](../../assets/images/Method_TX_StockBL.png)
    </figure>

    !!! info
        This method requires OpenTX 2.3.12 or newer; or EdgeTX 2.4.0 or newer.

    1. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
        - Make sure `Official Releases` is active from the horizontal tab.
        - Ensure you select the Released version you want to flash into your TX module.
    2. Select the Device Category and Device target matching your hardware.
    3. Set the Flashing Method to `Stock_BL`
    4. Set the [firmware options](../firmware-options.md) for your device.
        - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
        - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
    5. Click the ++"Build"++ button.
    6. Wait for the process to finish. A Green Success bar will show up in the ExpressLRS Configurator.
    7. A Temp folder will open up with the **firmware.elrs** file. Copy-paste the firmware.elrs file into your Radio's SD Card (preferably to the `/FIRMWARE` folder for easy access).
    8. On your radio, open the System Menu.
        - On newer radios, you can press the ++"SYS"++ key to open the System Menu
        - On older radios, or radios that only have a menu key, long-press the ++context-menu++ key to open the System Menu
    9. Using the ++"Page"++ key/s, navigate to the `SD-HC Card` page, scroll-down and open the `FIRMWARE` folder where you can find the **firmware.elrs** file.
    10. Highlight the file and press-hold the ++"Enter"++ button and select "Flash External ELRS". Wait for the firmware to be written.

        ??? tip "No Sync (click/tap to expand)"
            - Make sure you have updated the OpenTX/EdgeTX firmware of your radio to a newer version
            - Make sure the current model selected on the radio is set up for ExpressLRS Use. See the [Radio Preparation](tx-prep.md) guide.

    11. With the [ExpressLRS Lua Script](lua-howto.md#running-the-lua-script) in the Tools page, verify if the firmware version has been updated.

=== "via STLink"

    <figure markdown>
    ![via STLink](../../assets/images/Method_TX_STLink.png)
    </figure>

    1. Carefully disassemble your TX Module to get access to the mainboard.
    2. Connect your STLink V2 dongle to the pads shown in the section of your module below.
    3. Connect your STLink V2 dongle to your Computer's USB Port. Make sure it is being detected correctly.
    4. If the section of your module says so, disable 'Readout Protection' before flashing. To do this, download the [ST-LINK Utility](https://www.st.com/en/development-tools/stsw-link004.html) and follow this quick [how to video](https://youtu.be/SEYQ1HpRmk0). After that, disconnect (Target -> Disconnect) and close the ST-Link Utility.
    5. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
        - Make sure `Official Releases` is active from the horizontal tab.
        - Ensure you select the Released version you want to flash into your TX module.
    6. Select the Device Category and Device target matching your hardware.
    7. Set the Flashing Method to `STLink`
    8. Set the [firmware options](../firmware-options.md) for your device.
        - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
        - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
    9. Click the ++"Flash"++ button.
    10. Wait for the process to finish. A Green Success bar will show up in the ExpressLRS Configurator.
    11. Disconnect the STLink V2 dongle from the TX Module PCB and reassemble the module.
    12. Reattach your TX Module into your Radio and, using the [ExpressLRS Lua Script](lua-howto.md#running-the-lua-script), verify if the firmware version has been updated.

### FrSky R9M, R9M Lite and R9M Lite Pro { #frsky-r9modules }

Devices in the Configurator: Device Category `FrSky 900 MHz`; `FrSky R9M 900MHz TX`, `FrSky R9M Lite 900MHz TX` and `FrSky R9M Lite Pro 900MHz TX`.

!!! warning
    The R9M Lite Pro **can not** be flashed via OpenTX or EdgeTX (Stock_BL method), and therefore requires an STLink V2 to flash.

**via Stock_BL (R9M and R9M Lite):** before the first flash, the ExpressLRS bootloader has to be flashed to the module.

1. Download and save [`r9m_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9m_elrs_bl.frk?raw=true) (14kB) onto the SD card of your radio, in the `/FIRMWARE` folder.
2. Open the System Menu on your radio and navigate to the `SD-HC Card` page with the ++"Page"++ key/s.
3. Scroll down and open the `FIRMWARE` folder, where you can find the `r9m_elrs_bl.frk` file.
4. Flash the file by holding the ++"Enter"++ key and selecting "Flash external module".

You only need to flash the bootloader ONCE. After it's flashed into the module, you **don't** have to reflash it in every update.

Video Guide:

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/DG3f-lnNlms" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

**via STLink:** this method is **irreversible**. You will not be able to go back to FrSky firmware with it. Disable 'Readout Protection' before flashing. Connect the STLink V2 dongle to these pads:

<figure markdown>
![R9M-stlink](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/FrSky%20R9M%20(2018%20model)%20st%20link%20connection.png)
<figcaption>R9M STLink Connection</figcaption>
</figure>

<figure markdown>
![R9M Lite](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS/de61d9f59d5b606ccd5b92ceb5f666d33646c938/img/stlink_connection_r9m_lite.JPG)
<figcaption>R9M Lite STLink Connection</figcaption>
</figure>

<figure markdown>
![R9M Lite Pro](../../assets/images/R9LitePro-STLINK.jpg)
<figcaption>R9M Lite Pro STLink Connection</figcaption>
</figure>

### Happymodel ES915TX and ES868TX { #es915tx }

Devices in the Configurator: Device Category `Happymodel 900 MHz`; `HappyModel ES915 TX`.

Both methods can be used. For STLink, connect the dongle to these pads:

<figure markdown>
![ES915tx](../../assets/images/ES915tx.jpg)
</figure>

### ImmersionRC Ghost { #ghost2400 }

Devices in the Configurator: Device Category `ImmersionRC 2.4 GHz`; `Ghost 2.4GHz TX` and `Ghost Lite 2.4GHz TX`.

**via STLink:** the first flash has to be done with an STLink. This method is **irreversible**. You will not be able to go back to ImmersionRC Ghost firmware with it. Disable 'Readout Protection' before flashing.

Video Guide (10 min):

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/fHxx2Cc3Hz0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

Wire `3.3v`, `GND`, `CLK`, and `DIO` to their respective pins on the STLink. You can power the module with the STLink; in the second image, the radio is used to power the module.

<figure markdown>
![STLink Wiring Guide](https://i.imgur.com/58wxHZe.png){ width=45% }
![STLink Radio-powered](https://i.imgur.com/vztruRj.png){ width=45% }
</figure>

**via Stock_BL:** this method can only be used to UPDATE the firmware on an already-converted Ghost module.

### NamimnoRC Flash (Non-OLED) { #flash-non-oled }

Devices in the Configurator: Device Category `NamimnoRC 2.4 GHz`; `NamimnoRC Flash 2.4GHz TX`.

Update via Stock_BL. Only use STLink if the firmware has been corrupted. The STLink connection is the same as on the [NamimnoRC Voyager](#voyager900).

### NamimnoRC Voyager { #voyager900 }

Devices in the Configurator: Device Category `NamimnoRC 900 MHz`; `NamimnoRC Voyager 900MHz TX`.

Update via Stock_BL. Only use STLink if the firmware has been corrupted. Disassemble the module to get access to the mainboard:

<figure markdown>
![NamimnoRC Voyager Backside](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnoback.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
</figure>

<figure markdown>
![NamimnoRC Voyager cable](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/cable.jpg){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
</figure>

Connect the STLink V2 dongle to these pads:

<figure markdown>
![NamimnoRC Pinout](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/namimnopinout.png){ style="width:40%;display: inline-block; margin:0 auto;" class="center-img" }
</figure>

### SIYI FM30 { #siyifm30 }

The FM30 does not use the two methods above. Build and flash with the target named in each step.

#### Flashing via STLink { #fm30-via-stlink }

- Target: `FM30_TX_via_STLINK`

The only way to flash the FM30 series for the first time is using STLINK. Luckily, their pads are pretty generous on the TX and easy to connect. This is a one-way process, there is no returning to the stock firmware after flashing.

<figure markdown>
![TX Unwired](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-4.JPG)
</figure>

* The TX module is opened by removing the four screws on the corners of the case using a small phillips screwdriver, then two further screws to remove the circuit board once inside.
* Connect wires to SWDIO, SWCLK, NRST, and GND to the header points shown in red above on the TX. Attach 5V to the VCC pad, not the 3.3V pad!
* Connect the other side to a STLINK programmer
* Flash using the `FM30_TX_via_STLINK` target
* After the flashing procedure, it is safe to leave the STLINK device connected to test that the firmware is operational, but unplug the USB connection before inserting the module into your handset for testing.
* Be sure your handset has the External Module type set to CRSF. See the [Troubleshooting](../troubleshooting.md) page for other ways to determine your module is flashed and ready for flying.

#### Updating via DFU { #fm30-via-dfu }

- Target: `FM30_TX_via_DFU`

Updating the TX is a lot easier and can be done via DFU without needing a STLINK.

* Remove the module from your handset. ⚠️ DO NOT plug in the USB while the module is still in the handset. There is no protection to prevent connecting the USB's power directly to your handset.
* Hold the button labeled "Bind" on the FM30 TX. Plug in the USB. There should be an "ExpressLRS DFU bootloader" device in Windows Device Manager. If not, the STM32 DFU drivers may need to be installed.
* Flash using the `FM30_TX_via_DFU` target
* Note that the process **always reports failure** but this occurs after flashing, so check for the message "File downloaded successfully", not what follows it:

```
Download        [======================== ]  97%        46080 bytes
Download        [=========================] 100%        47340 bytes
Download done.
File downloaded successfully
Invalid DFU suffix signature
A valid DFU suffix will be required in a future dfu-util release!!!
Error during download get_status
*** [upload] Error 74
```

#### FR Mini RX as TX { #fr-mini-rx-as-tx }

The FR Mini receiver has the same RF components as the TX does, making it a possible candidate for a small ~200mW TX module. Wiring to the JR Module Bay requires only 3 pins (JR pins are starting from the top down)

JR Module Pin | FR Mini Pin | Description
|--|--|--|
| CPPM | None | |
| Heartbeat | None | |
| VMain | VIN | Use the VIN pin on the pin header (middle pin), 3.3-3.4V. Do not connect directly to handset battery voltage-- this will burn out the 3.3V regulator even at 10mW output. Use either a 3.3V boost converter (to raise voltage from 1S provided by the handset) or 3.3V buck converter (to lower 2S or 3S handset voltage). The LDO has a very small dropout voltage, so there's not much benefit to bypassing this soldering directly to the VDD pad on the programming header. Expect over 250mA current draw in practice at 100mW. |
| GND | GND | Use either the GND pin on the pin header (outermost pin) or the GND pad on the programming header.
| SPORT | TX2 | Use the TX2 pad on the receiver and remove the 4.7K pull-up resistor. Without removing the resistor, the module will work okay-ish as a transmitter, but firmware updates through OpenTX will fail with NoSync

<figure markdown>
![FR Mini RX as TX Wiring](../../assets/images/frmini-rx-as-tx-wiring.jpg)
</figure>

- First flash via STLink, target: `FM30_RX_MINI_AS_TX_via_STLINK`. The only way to flash the FR Mini for the first time is using STLINK. This is a one-way process, there is no returning to the stock firmware after flashing. The flashing procedure is similar to the FM30 TX module flashing listed above, but using these pads on the receiver:

<figure markdown>
![FR Mini Pads](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-12.JPG)
</figure>

- Updating via UART, target: `FM30_RX_MINI_AS_TX_via_UART`. Updates are done through OpenTX's built-in firmware flashing tool:

    * Build the firmware using Configurator and selecting the `FM30_RX_MINI_AS_TX_via_UART` target. The build process will generate a `firmware.elrs` file.
    * Copy this file to the handset `FIRMWARE/` directory on the SD card.
    * Hold the MENU/SYS button on the handset to open the system menu
    * Press PAGE to navigate to the SD card browser
    * Scroll down to the FIRMWARE directory, and press ENTER
    * Find `firmware.elrs` and long press the ENTER key to open the context menu
    * Select `Flash Ext. ELRS` from the menu

#### Unable to connect to the target device { #unable-to-connect-to-the-target-device }

If the flash fails with "Unable to connect to target device" (not "No STLINK found!") it is likely your STLINK clone does not have the RST line connected, but you can trigger the needed reset manually with a little more effort. The reason this is needed is that SIYI has disabled "Software Reset" to protect you from stealing their firmware binary.

* Verify your wiring
* Make sure the TX board is powering up (the LEDs light up)
* Use the [STM32CubeProgrammer](https://www.st.com/content/st_com/en/products/development-tools/software-development-tools/stm32-software-development-tools/stm32-programmers/stm32cubeprog.html) or [STLINK GUI](https://www.st.com/en/development-tools/stsw-link004.html) to connect see next step.
* Before you press CONNECT. Short the RST line from the TX to GND. Press CONNECT and quickly remove the wire from the GND pad.
* If it works, the GUI will tell you that the board is readout protected and must be disabled. Do this.

#### Flash loader run error { #flash-loader-run-error }

Before both the TX and RX can be flashed using the `st-flash` utility used by PlatformIO on Linux, the STM32 chip must have its "Readout Protection" (RDP) disabled, which was set by SIYI at the factory to make our lives more difficult. The windows flashing utility usually automatically disables this, but the Linux utility does not. If you do not disable readout protection you'll get this cryptic error when flashing:

```
2021-07-06T21:08:42 ERROR flash_loader.c: flash loader run error
2021-07-06T21:08:42 ERROR common.c: stlink_flash_loader_run(0x8000000) failed! == -1
stlink_fwrite_flash() == -1
```

The only way I know of to disable the RDP is to use the STM32CubeProgrammer for Linux, or use a Windows VM / machine to use the ST-LINK.exe GUI / CLI to clear the RDP.

<figure markdown>
![STM32CubeProgrammerSteps](../../assets/images/stm32cubesteps.png)
</figure>

* Click the "Connect" button to connect to the ST-LINK device. You'll probably get a popup error **Error: Data read failed**. That's normal. If it says it can't connect or no device is present, you'll have to figure that out first.
* Click the "OB" button on the left.
* Expand the "Read Out Protection" section.
* Select RDP = "AA"
* Click the "Apply" button at the bottom.
* You should get a message indicating the "Option bytes successfully programmed". If so you're good to go. Click "Disconnect" at the top and flash from PlatformIO now. You can also flash directly from this GUI if you have the binaries and know their target addresses.
