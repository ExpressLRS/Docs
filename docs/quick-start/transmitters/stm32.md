---
template: main.html
description: Flashing STM32-based ExpressLRS TX modules, which only run ExpressLRS 3.x - FrSky R9M, Happymodel ES915TX, ImmersionRC Ghost, NamimnoRC and SIYI FM30.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x no longer supports STM32-based hardware. This includes the Happymodel PP, ES915 Tx and Rx, early NamimnoRC Flash and Voyager, FrSky R9, SIYI and ImmersionRC hardware.

    The STM32 platform's limited compute resources and feature gaps (WiFi, Bluetooth, Backpacks) made for an inferior version of ExpressLRS that necessitated disproportionate maintenance burden for the Dev Team.

In the ExpressLRS Configurator, these devices are only listed while a 3.x release is selected. With a 4.x release selected they do not appear.

These modules have no WiFi and are not covered by the [Typical Updating Steps](updating.md). Read the section of your module first: it says which method you can use, what to do before, and where to connect an STLink.

| Module | Flashing methods |
|---|---|
| [FrSky R9M and R9M Lite](#frsky-r9modules) | Stock_BL, once the ExpressLRS bootloader is flashed; or STLink |
| [FrSky R9M Lite Pro](#frsky-r9modules) | STLink only |
| [Happymodel ES915TX and ES868TX](#es915tx) | Stock_BL or STLink |
| [ImmersionRC Ghost](#ghost2400) | STLink for the first flash, Stock_BL for updates |
| [NamimnoRC Flash (Non-OLED)](#flash-non-oled) | Stock_BL; STLink only if the firmware has been corrupted |
| [NamimnoRC Voyager](#voyager900) | Stock_BL; STLink only if the firmware has been corrupted |
| [SIYI FM30](#siyifm30) | Steps of its own: STLink for the first flash, DFU for updates |

## Flashing Methods { #flashing-methods }

The steps of the two methods are the same for all of these modules, except the SIYI FM30.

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

## FrSky R9M, R9M Lite and R9M Lite Pro { #frsky-r9modules }

Devices in the Configurator: Device Category `FrSky 900 MHz`; `FrSky R9M 900MHz TX`, `FrSky R9M Lite 900MHz TX` and `FrSky R9M Lite Pro 900MHz TX`.

!!! warning
    The R9M Lite Pro **can not** be flashed via OpenTX or EdgeTX (Stock_BL method), and therefore requires an STLink V2 to flash.

**[via Stock_BL](#via-stock_bl) (R9M and R9M Lite):** before the first flash, the ExpressLRS bootloader has to be flashed to the module.

1. Download and save [`r9m_elrs_bl.frk`](https://github.com/ExpressLRS/ExpressLRS/blob/3.x.x-maintenance/src/bootloader/r9m_elrs_bl.frk?raw=true) (14kB) onto the SD card of your radio, in the `/FIRMWARE` folder.
2. Open the System Menu on your radio and navigate to the `SD-HC Card` page with the ++"Page"++ key/s.
3. Scroll down and open the `FIRMWARE` folder, where you can find the `r9m_elrs_bl.frk` file.
4. Flash the file by holding the ++"Enter"++ key and selecting "Flash external module".

You only need to flash the bootloader ONCE. After it's flashed into the module, you **don't** have to reflash it in every update.

Video Guide:

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/DG3f-lnNlms" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

**[via STLink](#via-stlink):** this method is **irreversible**. You will not be able to go back to FrSky firmware with it. Disable 'Readout Protection' before flashing. Connect the STLink V2 dongle to the pads of your module:

=== "R9M"

    <figure markdown>
    ![R9M-stlink](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/FrSky%20R9M%20(2018%20model)%20st%20link%20connection.png)
    <figcaption>R9M STLink Connection</figcaption>
    </figure>

=== "R9M Lite"

    <figure markdown>
    ![R9M Lite](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS/de61d9f59d5b606ccd5b92ceb5f666d33646c938/img/stlink_connection_r9m_lite.JPG)
    <figcaption>R9M Lite STLink Connection</figcaption>
    </figure>

=== "R9M Lite Pro"

    <figure markdown>
    ![R9M Lite Pro](../../assets/images/R9LitePro-STLINK.jpg)
    <figcaption>R9M Lite Pro STLink Connection</figcaption>
    </figure>

## Happymodel ES915TX and ES868TX { #es915tx }

Devices in the Configurator: Device Category `Happymodel 900 MHz`; `HappyModel ES915 TX`.

Both [flashing methods](#flashing-methods) can be used. For STLink, connect the dongle to these pads:

<figure markdown>
![ES915tx](../../assets/images/ES915tx.jpg)
</figure>

## ImmersionRC Ghost { #ghost2400 }

Devices in the Configurator: Device Category `ImmersionRC 2.4 GHz`; `Ghost 2.4GHz TX` and `Ghost Lite 2.4GHz TX`.

**[via STLink](#via-stlink):** the first flash has to be done with an STLink. This method is **irreversible**. You will not be able to go back to ImmersionRC Ghost firmware with it. Disable 'Readout Protection' before flashing.

Video Guide (10 min):

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/fHxx2Cc3Hz0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

Wire `3.3v`, `GND`, `CLK`, and `DIO` to their respective pins on the STLink. You can power the module with the STLink; in the second image, the radio is used to power the module.

<figure markdown>
![STLink Wiring Guide](https://i.imgur.com/58wxHZe.png){ width=45% }
![STLink Radio-powered](https://i.imgur.com/vztruRj.png){ width=45% }
</figure>

**[via Stock_BL](#via-stock_bl):** this method can only be used to UPDATE the firmware on an already-converted Ghost module.

## NamimnoRC Flash (Non-OLED) { #flash-non-oled }

Devices in the Configurator: Device Category `NamimnoRC 2.4 GHz`; `NamimnoRC Flash 2.4GHz TX`.

Update [via Stock_BL](#via-stock_bl). Only use [STLink](#via-stlink) if the firmware has been corrupted. The STLink connection is the same as on the [NamimnoRC Voyager](#voyager900).

## NamimnoRC Voyager { #voyager900 }

Devices in the Configurator: Device Category `NamimnoRC 900 MHz`; `NamimnoRC Voyager 900MHz TX`.

Update [via Stock_BL](#via-stock_bl). Only use [STLink](#via-stlink) if the firmware has been corrupted. Disassemble the module to get access to the mainboard:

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

## SIYI FM30 { #siyifm30 }

The FM30 does not use the two [flashing methods](#flashing-methods) above. Build and flash with the target named in each step.

### Flashing via STLink { #fm30-via-stlink }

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

### Updating via DFU { #fm30-via-dfu }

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

### FR Mini RX as TX { #fr-mini-rx-as-tx }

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

### Unable to connect to the target device { #unable-to-connect-to-the-target-device }

If the flash fails with "Unable to connect to target device" (not "No STLINK found!") it is likely your STLINK clone does not have the RST line connected, but you can trigger the needed reset manually with a little more effort. The reason this is needed is that SIYI has disabled "Software Reset" to protect you from stealing their firmware binary.

* Verify your wiring
* Make sure the TX board is powering up (the LEDs light up)
* Use the [STM32CubeProgrammer](https://www.st.com/content/st_com/en/products/development-tools/software-development-tools/stm32-software-development-tools/stm32-programmers/stm32cubeprog.html) or [STLINK GUI](https://www.st.com/en/development-tools/stsw-link004.html) to connect see next step.
* Before you press CONNECT. Short the RST line from the TX to GND. Press CONNECT and quickly remove the wire from the GND pad.
* If it works, the GUI will tell you that the board is readout protected and must be disabled. Do this.

### Flash loader run error { #flash-loader-run-error }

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
