---
template: main.html
description: General Guidelines for ExpressLRS Receiver firmware updating.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Some receivers come in hardware variants that need different firmware. Check [Notes per Receiver](devices.md) for yours before you start. STM32-based receivers only run ExpressLRS 3.x and are covered in [STM32 Receivers](stm32.md).

## ESP-based Receiver Updating Methods

!!! note "Updating from 3.x to 4.x"
    Update your TX module too: 4.x and 3.x do not connect to each other.

    Only if you changed the hardware layout yourself (`hardware.html` in the Web UI): download `hardware.json` there before you update, and upload it on the `Hardware Layout` page afterwards. The update erases your changes.

??? danger "Updating via WiFi from 2.x (click/tap to expand)"
    If this is the first time you're flashing/updating your receiver or you're updating it from a previous 2.x firmware via WiFi, first ensure that it has version 2.5.2. Once it has the 2.5.2 flashed, you can then update it to 3.x via WiFi.

    If you're flashing it straight to 3.x and you're getting "Not Enough Space" popup during WiFi flashing, flash the receiver to 2.5.2 first, and then flash it to 3.x.

    If receiver firmware is already 3.x, and you're still getting the "Not Enough Space" error when flashing via WiFi, make sure you are selecting the correct method in the Configurator (via WiFi, in this case).

    You can update straight to 3.x via Passthrough or via UART.

    The Repartitioner is for **TX only**.

=== "via Passthrough"

    <figure markdown>
    ![via Passthrough](../../assets/images/Method_RX_Passthrough.png)
    </figure>

    1. Make sure you have done your [Receiver Wiring] properly and that your Flight Controller is [Configured].

        !!! Warning "Important Step!"
            This is an important step and guarantees updating success. If you haven't done these, GO BACK to those pages.

        - Disconnect and close your FC Configurator app (Betaflight Configurator, INAV Configurator, etc).
        - Power-cycle the Flight Controller.
            - If you plugged in LiPo, unplug it.
            - Unplug-replug the USB Cable from your Flight Controller or Computer.
            - Plug in a LiPo if your receiver **doesn't** power up with just USB connected into the Flight Controller. Make sure you have some airflow blowing over your Video Transmitter (VTX) to keep it cool. You can also temporarily unplug the VTX from the Flight Controller.

    2. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
        ![Configurator Release]{ align=right }

        - Make sure `Official Releases` is active from the horizontal tab.
        - Ensure you select the Released version you want to flash into your Receiver.

        <br clear="right" />
    3. Select the Device Category and Device target matching your hardware.

    4. Set the Flashing Method to `BetaflightPassthrough`

        <figure markdown>
        ![via Passthrough](../../assets/images/Method_RX_Passthrough.png)
        </figure>

    5. Set the [firmware options] for your device.
        - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
        - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
        - Local WiFi Network Credentials (Optional. Will be used the next time the device goes into WiFi mode).
    6. Click the ++"Flash"++ button.

        <figure markdown>
        ![Flash]
        </figure>
        
    7. Wait for the process to finish. A Green Success bar will show up in the ExpressLRS Configurator.

    8. The LED on the Receiver should return to Slow Blinking LED pattern after a few seconds.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure> 

=== "via UART"

    <figure markdown>
    ![via UART](../../assets/images/Method_RX_UART.png)
    </figure>

    1. Connect your Receiver to your UART Adapter as shown in the image below.

        <figure markdown>
        ![FTDI Wiring](../../assets/images/FTDIConn.png)
        </figure>

        - YES, you will need to disconnect your Receiver from your Flight Controller and connect it to a UART/FTDI Adapter.

    2. If your Receiver has Boot Pads instead of a Boot Button, solder the Boot Pads together or connect it to Ground. If your Receiver has a Boot Button, locate it, then press & hold it. 

    3. Plug in your UART Adapter into a USB Port on your Computer.
        - The LED on the Receiver should light up Solid. If it's Blinking, repeat the previous step.
        - Once the LED on the Receiver is lit up Solid, release/de-press the button on the receiver if it has one.

        ??? Warning "Receiver LED already Solid (click/tap to expand)"
            If the Receiver LED has become Solid from a failed update, and you're reflashing through this method, you still need to do the previous step: Manually putting the receiver into Bootloader Mode. This ensures the Receiver is indeed in a Bootloader state rather than some random boot loop.
        
    4. Determine whether your UART Adapter is being detected correctly as a USB-to-UART Device.

        ![CP210x]{ align=right }

        - Windows Users can check via Device Manager, Ports device grouping.
        - Drivers will be needed if the UART Adapter is not being detected correctly. This is indicated by a Yellow Caution Triangle :material-alert-outline: in Device Manager.
        - Common USB-to-UART Adapter chip include: [CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers?tab=downloads), [FTDI FT232](https://ftdichip.com/drivers/vcp-drivers/), [CH340](https://sparks.gogo.co.nz/ch340.html) and the [CH9102](https://sparks.gogo.co.nz/ch340.html) (driver download pages linked).

        <br clear="right" />

    5. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
        ![Configurator Release]{ align=right }

        - Make sure `Official Releases` is active from the horizontal tab.
        - Ensure you select the Released version you want to flash into your Receiver.

        <br clear="right" />
    6. Select the Device Category and Device target matching your hardware.

    7. Set the Flashing Method to `UART`

        <figure markdown>
        ![via UART](../../assets/images/Method_RX_UART.png)
        </figure>

    8. Set the [firmware options] for your device.
        - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
        - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
        - Local WiFi Network Credentials (Optional. Will be used the next time the device goes into WiFi mode).

    9. Click the ++"Flash"++ button.

        <figure markdown>
        ![Flash]
        </figure>
        
    10. Wait for the process to finish. A Green Success bar will show up in the ExpressLRS Configurator.

    11. If your receiver has a boot pad instead of a boot button, make sure to disconnect it from ground or remove the solder bridge you made on step 2.

    12. The LED on the Receiver should return to Slow Blinking LED pattern after a few seconds.

        <figure markdonw>
        ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
        </figure>

=== "via WiFi"

    <figure markdown>
    ![via WiFi](../../assets/images/Method_RX_WiFi.png)
    </figure>

    === "Manual Upload via AP"

        !!! Info "Heads up!"
            This option is only possible if you haven't previously flashed or configured your Receiver with your Home WiFi SSID and Password or it's unable to connect to said WiFi Network because the router is Off or unreachable.

        1. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
            ![Configurator Release]{ align=right }

            - Make sure `Official Releases` is active from the horizontal tab.
            - Ensure you select the Released version you want to flash into your Receiver.

            <br clear="right" />

        2. Select the Device Category and Device target matching your hardware.
        3. Set the Flashing Method to `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Set the [firmware options] for your device.
            - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
            - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
            - Local WiFi Network Credentials (Optional. Will be used the next time the device goes into WiFi mode).
        5. Click the ++"Build"++ button.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Once the Build process is done, a Temp folder window containing your firmware binaries should pop up.

            ![Temp RX]{ align=right }

            - Do not close this Temp folder because this is where you will take your firmware from in the later steps. If you are planning on using your phone or tablet to upload the firmware file later, copy the firmware file into your device.

            !!! tip "NOTICE"
                With the release of ExpressLRS 3.3.0 and ExpressLRS Configurator 1.6.0, only one file will show up. For ESP8285-based receivers it is in a gzip format (`firmware.bin.gz`): use this file as is, without extracting or unzipping. For ESP32-based receivers it is `firmware.bin`.

            <br clear="right" />
            
        7. Put your Receiver into WiFi mode.

            === "using Auto WiFi mode"

                1. Power up your Receiver. 
                            
                    - If you will have to plug in LiPo to power up your Receiver:

                        - make sure you've already checked the wiring from the [Receiver Wiring] step.
                        - make sure you have some airflow blowing over your Video Transmitter (VTX). You can also temporarily unplug it from the Flight Controller.

                    - If it's already powered and connected or in-sync with a TX Module, power Off the Radio & TX Module first, then power-cycle (Turn Off, then Turn back On) the Receiver.

                2. Let it be for at least 60s and the LED will turn into either a Rapid Blinking pattern or a Green Breathing LED pattern(for Receivers using an RGB LED) indicating it is now in WiFi Mode.

                    - The Auto WiFi On Interval setting controls how long the device will wait to initiate WiFi Mode when it's powered up and it's not getting valid CRSF packets.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    This method only works if your Receiver is already in sync and bound with your TX Module.

                1. Press the ++"SYS"++ Key on your Radio.
                    - Older Radios or those with only one Menu Key will need to long-press the ++context-menu++ Key to access the System Menu.
                    - Consult your Radio User's Manual on how to access the System Menu.
                2. You are now in the Tools Menu where Lua Scripts can be found. Scroll down and select `ExpressLRS` Lua Script.
                    - If the script is nowhere to be found, install it as described in [Installing the Lua Script](../transmitters/lua-howto.md#installing-the-lua-script).
                3. Press ++enter++ to Load it.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - If the script is stuck on a "Loading..." screen, return to the [Radio Preparation](../transmitters/tx-prep.md) Page and make sure you have configured your radio properly for ExpressLRS use.
                4. Scroll down and select `Wifi Connectivity` and press ++enter++.
                5. Select `Enable RX WiFi` and press ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. The Receiver LED will turn into either a Rapid Blinking pattern or a Green Breathing LED pattern(for Receivers using an RGB LED) indicating it is now in WiFi Mode.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "My Receiver has Solid LED and won't go into WiFi Mode! (click/tap to expand)"
                Go back to the [Receiver Wiring] step.
                
                If you have previously attempted updating your receiver, there's a possibility it was soft-bricked. Go over the [Unbricking] procedure to recover it.

        8. Using a WiFi-capable device such as your smartphone or laptop, scan for the `ExpressLRS RX` Access Point. Connect to this Access Point.

            ![WiFi Hotspot](../../assets/images/WifiHotspot.png){ align=right }

            - If your Receiver is flashed or configured with your Home WiFi SSID and Password, and can connect to that WiFi Network, then the Access Point will not appear.
            - `expresslrs` is the Password for this Access Point.

            ??? question "Where's the Access Point? (click/tap to expand)"
                If you cannot find the Access Point, make sure the device you're using is capable of connecting to 2.4GHz WiFi Networks. Also try putting the devices closer together.

                If you still cannot find the Access Point, chances are that you have set it with your WiFi SSID and Password before, and it has connected to your WiFi Network.

            <br clear="right" />

        9. Once you have connected to the `ExpressLRS RX` Access Point, open up a Browser window and type in the IP Address `10.0.0.1` on the Address Bar and press ++enter++. The ExpressLRS Web UI will load.
        10. Activate the `Update` Tab.

            <figure markdown>
            ![Web UI Banner]
            </figure>

            - If your Receiver is still on an earlier firmware version, then there's no Update Tab, and instead, you will need to scroll down to find the Firmware Update section.

            <figure markdown>
            ![Old File Upload]
            </figure>

        11. Drag and drop the Firmware file from the Temp folder into the File Upload field.
            - You can also use the Browse or Choose File button and browse for the file yourself, especially if you've copied/moved it somewhere else on an earlier step.
        12. Click the ++"Update"++ button to start the Updating procedure.
        13. Wait for the firmware file to get uploaded and flashed into your device. It only takes a minute or two, and you will see the Success Popup Message. Do not unplug or power off the device yet: wait until the next step shows that it has rebooted.

            <figure markdown>
            ![Success WiFi]
            </figure>

        14. The LED on the Receiver should return to Slow Blinking LED pattern after a few seconds.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Manual Upload via Local WiFi"

        !!! Info "Heads up!"
            This option is only possible if you have previously flashed or configured your Receiver with your Home WiFi SSID and Password and the device is able to connect to said WiFi Network.

        1. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
            ![Configurator Release]{ align=right }

            - Make sure `Official Releases` is active from the horizontal tab.
            - Ensure you select the Released version you want to flash into your Receiver.

            <br clear="right" />
        2. Select the Device Category and Device target matching your hardware.
        3. Set the Flashing Method to `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        4. Set the [firmware options] for your device.
            - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
            - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
            - Local WiFi Network Credentials (Optional. Will be used the next time the device goes into WiFi mode).
        5. Click the ++"Build"++ button.
            
            <figure markdown>
            ![Build]
            </figure>
            
        6. Once the Build process is done, a Temp folder window should popup containing your firmware binaries.
            ![Temp RX]{ align=right }

            - Do not close this Temp folder because this is where you will take your firmware from in the later steps. If you are planning on using your phone or tablet to upload the firmware file later, copy the firmware file into your device.

            !!! tip "NOTICE"
                With the release of ExpressLRS 3.3.0 and ExpressLRS Configurator 1.6.0, only one file will show up. For ESP8285-based receivers it is in a gzip format (`firmware.bin.gz`): use this file as is, without extracting or unzipping. For ESP32-based receivers it is `firmware.bin`.

            <br clear="right" />

        7. Put your Receiver into WiFi mode.

            === "using Auto WiFi mode"

                1. Power up your Receiver. 
                            
                    - If you will have to plug in LiPo to power up your Receiver:

                        - make sure you've already checked the wiring from the [Receiver Wiring] step.
                        - make sure you have some airflow blowing over your Video Transmitter (VTX). You can also temporarily unplug it from the Flight Controller.

                    - If it's already powered and connected or in-sync with a TX Module, power Off the Radio & TX Module first, then power-cycle (Turn Off, then Turn back On) the Receiver.

                2. Let it be for at least 60s and the LED will turn into either a Rapid Blinking pattern or a Green Breathing LED pattern(for Receivers using an RGB LED) indicating it is now in WiFi Mode.

                    - The Auto WiFi On Interval setting controls how long the device will wait to initiate WiFi Mode when it's powered up and it's not getting valid CRSF packets.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    This method only works if your Receiver is already in sync and bound with your TX Module.

                1. Press the ++"SYS"++ Key on your Radio.
                    - Older Radios or those with only one Menu Key will need to long-press the ++context-menu++ Key to access the System Menu.
                    - Consult your Radio User's Manual on how to access the System Menu.
                2. You are now in the Tools Menu where Lua Scripts can be found. Scroll down and select `ExpressLRS` Lua Script.
                    - If the script is nowhere to be found, install it as described in [Installing the Lua Script](../transmitters/lua-howto.md#installing-the-lua-script).
                3. Press ++enter++ to Load it.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - If the script is stuck on a "Loading..." screen, return to the [Radio Preparation](../transmitters/tx-prep.md) Page and make sure you have configured your radio properly for ExpressLRS use.
                4. Scroll down and select `Wifi Connectivity` and press ++enter++.
                5. Select `Enable RX WiFi` and press ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. The Receiver LED will turn into either a Rapid Blinking pattern or a Green Breathing LED pattern(for Receivers using an RGB LED) indicating it is now in WiFi Mode.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "My Receiver has Solid LED and won't go into WiFi Mode! (click/tap to expand)"
                Go back to the [Receiver Wiring] step.
                
                If you have previously attempted updating your receiver, there's a possibility it was soft-bricked. Go over the [Unbricking] procedure to recover it.

        8. With your receiver now in WiFi Mode and it was able to connect to your Local WiFi Network, open a Browser window on any WiFi-capable device that is also connected to the same Local WiFi Network. Type in the Address http://elrs_rx.local on your browser's Address Bar. The ExpressLRS Web UI should load.
            - If your browser cannot resolve this address and it cannot load the ExpressLRS Web UI, this means that MDNS is not working on your device or network.

            ??? tip "MDNS is not working! (click/tap to expand)"
                === "The `arp` Command"

                    1. Open up a Command Prompt window on your computer.
                    2. Execute the command `arp -a`, which will list all the devices in the Network.
                    3. Use each of the IP Addresses marked as `Dynamic` as a URL in your Browser until you get to the ExpressLRS Web UI.

                === "Router DHCP List"
                    1. Log in into your Router dashboard.
                    2. Check the DHCP List and look for the "elrs" device.
                    3. Take note of the IP Address given by your router.
                    4. Use this IP address in your Browser as the URL.

        9. Activate the `Update` Tab.

            <figure markdown>
            ![Web UI Banner]
            </figure>

            - If your Receiver is still on an earlier firmware version, then there's no Update Tab, and instead, you will need to scroll down to find the Firmware Update section.

            <figure markdown>
            ![Old File Upload]
            </figure>

        10. Drag and drop the Firmware file from the Temp folder into the File Upload field.
            - You can also use the Browse or Choose File button and browse for the file yourself, especially if you've copied/moved it somewhere else on an earlier step.
        11. Click the ++"Update"++ button to start the Updating procedure.
        12. Wait for the firmware file to get uploaded and flashed into your device. It only takes a minute or two, and you will see the Success Popup Message. Do not unplug or power off the device yet: wait until the next step shows that it has rebooted.

            <figure markdown>
            ![Success WiFi]
            </figure>

        13. The LED on the Receiver should return to Slow Blinking LED pattern after a few seconds.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

    === "Auto Upload"

        !!! Info "Heads up!"
            This option is only possible if you have previously flashed or configured your Receiver with your Home WiFi SSID and Password and the device is able to connect to said WiFi Network. 
            
            MDNS must also be working so your browser can resolve the address http://elrs_rx.local and load the ExpressLRS Web UI from said address.

        1. Put your Receiver into WiFi mode.

            === "using Auto WiFi mode"

                1. Power up your Receiver. 
                            
                    - If you will have to plug in LiPo to power up your Receiver:

                        - make sure you've already checked the wiring from the [Receiver Wiring] step.
                        - make sure you have some airflow blowing over your Video Transmitter (VTX). You can also temporarily unplug it from the Flight Controller.

                    - If it's already powered and connected or in-sync with a TX Module, power Off the Radio & TX Module first, then power-cycle (Turn Off, then Turn back On) the Receiver.

                2. Let it be for at least 60s and the LED will turn into either a Rapid Blinking pattern or a Green Breathing LED pattern(for Receivers using an RGB LED) indicating it is now in WiFi Mode.

                    - The Auto WiFi On Interval setting controls how long the device will wait to initiate WiFi Mode when it's powered up and it's not getting valid CRSF packets.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            === "using the ExpressLRS Lua Script" 

                !!! Note
                    This method only works if your Receiver is already in sync and bound with your TX Module.

                1. Press the ++"SYS"++ Key on your Radio.
                    - Older Radios or those with only one Menu Key will need to long-press the ++context-menu++ Key to access the System Menu.
                    - Consult your Radio User's Manual on how to access the System Menu.
                2. You are now in the Tools Menu where Lua Scripts can be found. Scroll down and select `ExpressLRS` Lua Script.
                    - If the script is nowhere to be found, install it as described in [Installing the Lua Script](../transmitters/lua-howto.md#installing-the-lua-script).
                3. Press ++enter++ to Load it.
            
                    <figure markdown >
                    ![Lua Running]
                    </figure> 

                    - If the script is stuck on a "Loading..." screen, return to the [Radio Preparation](../transmitters/tx-prep.md) Page and make sure you have configured your radio properly for ExpressLRS use.
                4. Scroll down and select `Wifi Connectivity` and press ++enter++.
                5. Select `Enable RX WiFi` and press ++enter++.
            
                    <figure markdown>
                    ![Lua WiFi]
                    </figure>
            
                6. The Receiver LED will turn into either a Rapid Blinking pattern or a Green Breathing LED pattern(for Receivers using an RGB LED) indicating it is now in WiFi Mode.

                    <figure markdown>
                    ![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)
                    </figure>

            ??? Warning "My Receiver has Solid LED and won't go into WiFi Mode! (click/tap to expand)"
                Go back to the [Receiver Wiring] step.
                
                If you have previously attempted updating your receiver, there's a possibility it was soft-bricked. Go over the [Unbricking] procedure to recover it.

        2. Launch the [ExpressLRS Configurator](../installing-configurator.md) on your Computer.
            ![Configurator Release]{ align=right }

            - Make sure `Official Releases` is active from the horizontal tab.
            - Ensure you select the Released version you want to flash into your Receiver.

            <br clear="right" />
        3. Select the Device Category and Device target matching your hardware.

        4. Set the Flashing Method to `WiFi`.

            <figure markdown>
            ![via WiFi](../../assets/images/Method_RX_WiFi.png)
            </figure>

        5. Set the [firmware options] for your device.
            - Regulatory Domain (Mandatory. Choose the domain appropriate for the location or country you're flying).
            - Binding Phrase (Optional, but Highly Recommended. Note this phrase as it should be the same on your other devices, or they will not bind or sync).
            - Local WiFi Network Credentials (Optional. Will be used the next time the device goes into WiFi mode).
        6. Click the ++"Flash"++ button.

            <figure markdown>
            ![Flash]
            </figure>
        
        7. Wait for the upload to finish. A Green Success bar will show up in the ExpressLRS Configurator. Do not unplug or power off the device yet: wait until the next step shows that it has rebooted.

            <figure markdown>
            ![Wifi Update Log](../../assets/images/WifiUpdateLog.png)
            </figure>

        8. The LED on the Receiver should return to Slow Blinking LED pattern after a few seconds.

            <figure markdonw>
            ![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
            </figure>

## Downgrading

Flashing an older firmware version uses the same methods as updating, but the receiver's settings need extra care. The settings are stored separately from the firmware and stay on the receiver when you flash.

- If the older firmware uses an older settings format, the receiver notices this when it starts and resets all settings to defaults.
- If the older firmware uses the same settings format, it keeps the settings as they are. Any setting the older version doesn't have, such as an output mode added later, is read as something else. See [What can happen if the settings aren't reset](#what-can-happen-if-the-settings-arent-reset).

You usually can't tell which of the two applies, so follow these steps for every downgrade:

1. **Before flashing:** set every output that uses a mode the older version doesn't have back to a plain PWM mode, on the Connections page of the Web UI or with the ExpressLRS Lua script. If you are not sure, set all serial and I2C outputs to PWM and disconnect the devices attached to them.
    - The older firmware starts the outputs as soon as it boots, before you can reset anything, so this step protects the attached devices until then.
2. **Flash** the older version with one of the methods above.
3. **Reset the settings:**
    - If your receiver has a button, power it up with the transmitter off, then hold the button for about 12 seconds until the receiver restarts. This resets all settings, including the runtime options and any custom hardware configuration.
        - The button is ignored while the receiver is connected to a transmitter.
        - On some receivers the button shares its pin with an output. Unplug whatever is connected to that output first. If the receiver doesn't restart, use one of the other methods.
    - In the Web UI, the `Reset to defaults` button on the Connections page resets the settings too. It is only shown once runtime options have been saved in the Web UI.
    - Flashing with a full chip erase clears everything. In the ExpressLRS Configurator, select the `UART` or `BetaflightPassthrough` flashing method first. Then check `Erase before flash`, which only appears for these two methods. WiFi flashing can't erase. You can also do the erase while flashing the older version in step 2.
    - Step 1 only covers the outputs. Other settings can also have been added or changed meaning since the older version, and they don't show up as anything unusual in the Lua script or the Web UI. Resetting is the only way to be sure the older firmware doesn't misread any of them.
4. **Set the receiver up again**: outputs, serial protocols and model match. If you flashed it without a binding phrase, bind it again.

### What can happen if the settings aren't reset

When the older firmware keeps settings it doesn't fully understand, the receiver can look normal on the bench and still behave differently from what you set:

- **Outputs:** an output mode the older version doesn't have can be read as a PWM or another output mode. The receiver then drives a pin that a serial device, GPS or I2C device is connected to. The device receives servo pulses instead of data. If the device also drives that wire, for example the TX wire of a GPS connected to an output that is now a PWM output, both sides drive the same wire, which can damage the receiver or the device.
- **Serial protocols:** a protocol the older version doesn't have can start no protocol, or a different one. The flight controller then receives nothing, or data in a format it doesn't expect, and doesn't see the control link.
- **Failsafe and other settings:** values the older version reads differently can give wrong failsafe positions or other behaviour that only shows when it's needed, such as on a lost link in the air.
- **Upgrading again later:** settings the older version ignores can stay stored and come back when you upgrade again, even though you never set them up on the older version.

!!! Warning "Before you fly"
    Check every output and serial device after a downgrade, the same as on a new receiver.

[Lua Running]: ../../assets/images/lua/config-bw.png
[Lua WiFi]: ../../assets/images/lua/wifi-bw-rx.png
[Configurator Release]: ../../assets/images/ConfiguratorRelease.png
[Temp RX]: ../../assets/images/build-temp-rx.png
[Flash]: ../../assets/images/BuildFlash.png
[Build]: ../../assets/images/Build.png
[CP210x]: ../../assets/images/device-mngr-cp210x.png
[Web UI Banner]: ../../assets/images/web-update-rx.png
[Success WiFi]: ../../assets/images/receiverWiFiUpdateSuccess.jpg
[Old File Upload]: ../../assets/images/web-firmwareupdate.png
[Receiver Wiring]: wiring-up.md#connecting-a-receiver
[Unbricking]: ../unbricking.md
[Configured]: ../receivers/configuring-fc.md
[firmware options]: ../firmware-options.md
