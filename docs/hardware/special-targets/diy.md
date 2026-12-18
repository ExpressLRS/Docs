---
template: main.html
description: Building and flashing DIY ExpressLRS receivers and transmitters, including the Nuclear RX and TX.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

Possibly one of the biggest benefits of using `ExpressLRS` is custom hardware! The designs are in the [ExpressLRS-Hardware](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) repository.

## DIY Receivers

### Custom ESP 2.4 GHz RX

<figure markdown>
![20x20 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_20x20/v2.0/img/top.PNG){ width=40% }
<figcaption markdown>[20x20 RX](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_20x20)</figcaption>
</figure>

- 20x20 footprint and uses 0805 size SMD components. SMD components have been positioned on the PCB in a soldering iron friendly way. 🚸

<figure markdown>
![RX Nano](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_Nano/img/front.jpg){ width=40% }
<figcaption markdown>[ELRS Nano](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_Nano)</figcaption>
</figure>

- The `ELRS Nano` RX is 18mm x 11mm and uses the same pinout as the `Crossfire Nano` RX. This allows for direct mounting to compatible flight controllers. ⚠️ This PCB uses 0402 SMD components and will require a hot air rework station and probably a microscope. 🔬

### Custom ESP 900 MHz RX

<figure markdown>
![900 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_Mini_v0.1/img/front.jpg){ width=25% }
![20x20 900 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_20x20_0805_SMD/img/populated_side_1.jpg){ width=25% }
![esp01F 900 RX](https://images-na.ssl-images-amazon.com/images/I/51BwxcbSjoL._AC_SL1440_.jpg?raw=true){ width=25% }
</figure>

* Uses the `ESP-01F` for WiFi and a `RFM95` for our business 🕴️
* Requires ordering PCBs from Gerber files, a regulator chip, a few passives, a `ESP-01F` and a `RFM95` (915/868MHz)
* Multiple RX PCB designs [are available](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) ✅
    * [`20x20 RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0603_SMD)
        * discrete SMD antenna for Wifi and RF directly soldered to PCB
    * [`20x20 RX 0805`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0805_SMD) - easier to build due to bigger SMD parts. PCB antenna for Wifi and `u.fl` connector for RF
    * [`Mini RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_Mini_v1.1) - the smallest form factor, lightest weight and lowest cost per PCB
* If you need help soldering, please check out [this video](https://www.youtube.com/watch?v=fqHleZjTaH8)

### Nuclear RX

The Nuclear RX is designed to be as small as possible, using the same software target as the DIY Nano RX, and assembled by JLCPCB. It uses the 2400MHz band and the ExpressLRS firmware.

#### Features
 
- 20x20 stack mounting with break-off tabs for compact applications  
- [SMD Antenna](../smd-antenna.md)
- [WiFi updating](../../quick-start/receivers/updating.md#via-wifi)
- Up to 500Hz packet rate  

<figure markdown>
![nuke rx](../../assets/images/IMG_0665.jpg){ width=50% class="center-img" }
</figure>

When you get your Nuclear RX, you'll probably have to update it to work with your TX. Update the receiver [via WiFi](../../quick-start/receivers/updating.md#via-wifi) or [via Passthrough](../../quick-start/receivers/updating.md#via-passthrough). For Passthrough, the boot jumper must be bridged while applying power to the receiver.

For the device to select, see [Flashing Custom RX](#flashing-custom-rx). To use the `via_WIFI` target, put your RX in binding mode, connect your computer to the RX WiFi, and hit upload.

For the meaning of the LED patterns, see [LED Status](../../quick-start/led-status.md).

If for some reason the RX needs to be in boot mode, bridge the jumpers as shown here:

<figure markdown>
![boot pads](../../assets/images/Capture.png){ width="50%" class="center-img" }
</figure>

### Flashing Custom RX

Since ExpressLRS 3.0.0 the DIY receivers have no build targets of their own. They are flashed with the unified targets, and the device selects the pinout:

| Receiver | Device Category in the Configurator | Device | PlatformIO targets |
|---|---|---|---|
| 2.4GHz, ESP8285 (20x20, Nano, Nuclear RX) | `Generic targets used as a base 2.4 GHz` | `Generic ESP8285 2.4Ghz RX` | `Unified_ESP8285_2400_RX_via_UART`<br />`Unified_ESP8285_2400_RX_via_WIFI`<br />`Unified_ESP8285_2400_RX_via_BetaflightPassthrough` |
| 900MHz, ESP8285 | `Generic targets used as a base 900 MHz` | `Generic ESP8285 SX127x 900MHz RX` | `Unified_ESP8285_900_RX_via_UART`<br />`Unified_ESP8285_900_RX_via_WIFI`<br />`Unified_ESP8285_900_RX_via_BetaflightPassthrough` |
| 2.4GHz, STM32 (ExpressLRS 3.x only) | `Generic targets used as a base 2.4 GHz` | `Generic STM32 PP 2.4Ghz RX` | `DIY_2400_RX_STM32_CCG_Nano_v0_5_via_STLINK`<br />`DIY_2400_RX_STM32_CCG_Nano_v0_5_via_BetaflightPassthrough` |

With the Configurator, the procedure is the same as in the [Typical Updating Steps](../../quick-start/receivers/updating.md). The steps below are for the first flash with PlatformIO.

#### Before you start

* The steps for building are in each individual [`README.md`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) for the RX of your choice
* If you are using an `ESP-12F` instead of `ESP-01F` it is recommended to follow [this tutorial](https://github.com/ExpressLRS/ExpressLRS/wiki/ESP-Backpack-Addon#board-esp12f) but use the appropriate RX target 🧑‍🏫

#### Get it flashed

* Connect the serial adapter to `GND`, `TX`, `RX`, and the appropriate `3V3` or `5V`.
* Additionally, connect `IO0` to `GND` to activate the bootloader and enable flashing
* Quite some serial adapters have `TX` and `RX` swapped, mislabeled, or both 😸. Please double-check!
* Finally, select the appropriate RX target, make sure your user defines are correct, and press `Upload` in PlatformIO

## DIY Transmitters

### Custom ESP 2.4 GHz TX (for JR module bay)

All of the info on this topic can be found [here](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280)

<figure markdown>
![custom tx](../../assets/images/diytx0.jpg){ width=50% }
</figure>

### Custom Super Slim ESP 2.4 GHz TX (for lite module bay)

The super slim is an evolution of the slim. It uses the same base hardware as the JR size one. It's the same size as an R9M Lite, and fits in all handsets with a lite module bay such as the X-Lite, X9 Lite, and Tango 2 (with the proper adapter). The rest of the info can be found [here](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim)

<figure markdown>
![custom tx slim](../../assets/images/diytx1.jpg){ width=50% }
</figure>

### Custom 900 MHz TX (not built anymore)

In the beginning, 900 MHz transmitters were sometimes built DIY. Today they're not. If you have one, the max output power defaults to 100mW, but with `UNLOCK_HIGHER_POWER`, that can be increased to 250mW.

### Flashing Custom TX

Since ExpressLRS 3.0.0 the DIY TX modules have no build targets of their own. They are flashed with the unified targets, and the device selects the pinout:

| Module | Device Category in the Configurator | Device |
|---|---|---|
| 2.4GHz, ESP32 with `E28` (including the Nuclear TX) | `DIY devices 2.4 GHz` | `DIY ESP32 E28 2.4GHz TX` |
| 2.4GHz, ESP32 with `LORA1280F27` | `DIY devices 2.4 GHz` | `DIY ESP32 F27 2.4GHz TX` |
| 2.4GHz, ESP32 Mini | `DIY devices 2.4 GHz` | `DIY Mini ESP32 SX1280 2.4GHz TX` |
| 900MHz, ESP32 with `E19` | `DIY devices 900 MHz` | `DIY ESP32 E19 900MHz TX` |
| 900MHz, ESP32 with `RFM95` | `DIY devices 900 MHz` | `DIY ESP32 RFM95 900MHz TX` |
| 900MHz, TTGo V1 and V2 | `DIY devices 900 MHz` | `DIY TTGO V1 900MHz TX`<br />`DIY TTGO V2 900MHz TX` |

Plug the ESP32 or the TTGo of the DIY TX into the USB of your computer and flash it [via UART](../../quick-start/transmitters/updating.md#via-uart). Further updates can be done [via WiFi](../../quick-start/transmitters/updating.md#via-wifi). With PlatformIO, the targets are `Unified_ESP32_2400_TX_via_UART` and `Unified_ESP32_900_TX_via_UART`.

### Nuclear TX

The Nuclear TX is designed to be the same size as a FrSky slim module and use the same software target as the DIY Slim TX. It uses the 2400MHz band and the ExpressLRS firmware. There is also a case that fits a full size JR module bay with the same PCB.

#### Before Flight

If you ordered a Nuclear TX that wasn't fully assembled, these steps should help you finish it.

##### Print a case

The latest version of the Nuclear TX STL files can be found [here](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim/stl). Print the pieces in the orientation in the image and use support. Tree support in Cura works great. Keep in mind that PLA may melt if left in a hot car or in direct sunlight.  

<figure markdown>
![nucleartx case](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/printlayout.png){ width=50% }
</figure>

##### Assemble

Slap it together as seen below. Solder the wires to the pin header in the order in the picture, then slide it in from the outside. The header should press in with a little force. Add some glue on the inside to keep it from sliding out when removing it from your handset. Put the SMA pigtail in the hole in the top and screw it down. Use a wrench to make sure it doesn't come loose when you screw on your antenna. Plug the U.FL into the module and route it under, and loop up around the side.  

<figure markdown>
![nucleartx assembly](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/exploded.jpg){ width=50% }
</figure>

##### Upload firmware

Update the module [via WiFi](../../quick-start/transmitters/updating.md#via-wifi). If your transmitter module ever becomes bricked from a bad upload, connect it with a serial adapter as shown here. **MAKE SURE THE ADAPTER IS SET TO 3.3V; 5V WILL KILL THE MODULE!** Use tweezers or solder to bridge the boot jumper while you power on the module to put it in boot mode. Flash it via UART as the device `DIY ESP32 E28 2.4GHz TX`.

<figure markdown>
![nuclearTX firmware upload](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/ftdi.png){ width=50% }
</figure>

!!! note "Note"
    The version of the boards with the 6-pad layout for programming has the TX and RX named backward. The actual order of the pins is TX, RX, 3V3, GND, GND.

## Custom Hardware's Firmware Guide

[PlatformIO](https://platformio.org/) is a prerequisite for developing custom hardware.

The hardware pinouts for ExpressLRS are kept at [ExpressLRS/targets](https://github.com/ExpressLRS/targets/). Clone this repo within `src/` of your [`ExpressLRS/ExpressLRS`](https://github.com/ExpressLRS/ExpressLRS) repo - or, if you run a build, it'll happen automatically.

In the `RX` and `TX` directories, you can find the pinouts and configuration for different layouts stored as JSON files.

Within [`targets.json`](https://github.com/ExpressLRS/targets/blob/master/targets.json), there are listed all the possible build targets for ExpressLRS.

To access your target's configuration, you must add a new entry to the `targets.json` file - mimic the closest existing one and change the values to match your hardware. It's critical the `firmware` field match your processor.

![](../../assets/images/targetsFirmwareSelection.png)

Select the matching build target from PlatformIO:

![](../../assets/images/platformioSetEnv.png)

After you run a build, you should be met with a hardware configuration selector and your new configuration!

![](../../assets/images/UnifiedConfigurationSelector.png)
