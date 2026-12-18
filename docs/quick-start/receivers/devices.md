---
template: main.html
description: How to tell hardware variants of specific ExpressLRS receivers apart, and which device to choose for them in the Configurator.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Every receiver is set up with the same three pages: [Receiver Wiring](wiring-up.md), [Configuring FC](configuring-fc.md) and [Typical Updating Steps](updating.md). This page only adds what is different or extra for specific receivers: how to tell hardware variants apart, and which device to choose in the Configurator. If your receiver is not listed here, nothing special is known about it and the three pages apply as they are.

The [Product Finder](../../product-finder.md) shows the Device Category and the name of each device in the ExpressLRS Configurator.

STM32-based receivers only run ExpressLRS 3.x and have a page of their own: [STM32 Receivers](stm32.md).

## BetaFPV Nano, Lite and AIO 2.4GHz { #betafpv2400 }

Choose the device in the Configurator like this:

| Receiver | Device in the Configurator |
|---|---|
| Nano | `BETAFPV 2.4GHz Nano RX` |
| Lite, Tower and Flat | `BETAFPV 2.4GHz Lite RX` |
| AIO boards with a UART-based receiver | `BETAFPV 2.4GHz AIO RX` |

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

## GEPRC Nano 2.4GHz { #geprc2400 }

!!! warning "Identify your receiver and flash the correct target"
    You MUST flash the correct firmware target to your receiver in order for it to work properly. Look closely at your receiver and make sure you select the correct firmware target. Flashing the wrong target will result in extremely poor range or failure to connect.

<figure markdown>
![GEPRC Receiver Identification](../../assets/images/GEPRC_24_Receivers.png)
<figcaption>How to identify the correct GEPRC 2.4GHz receiver target</figcaption>
</figure>

## Happymodel ES900RX, ES915RX and ES868RX { #hmes900 }

The ES900RX and the ES900 Dual are ESP-based and are set up like every other receiver. The ES915RX and ES868RX are STM32-based and only run ExpressLRS 3.x: see [Happymodel ES915RX and ES868RX](stm32.md#es915rx).

## iFlight 2.4GHz { #iflight2400 }

!!! warning "Identify your receiver and flash the correct target"
    You MUST flash the correct firmware target to your receiver in order for it to work properly. Look closely at your receiver and make sure you select the correct firmware target. Flashing the wrong target will result in extremely poor range or failure to connect.

<figure markdown>
![iFlight 2.4GHz Receiver Identification](../../assets/images/iflight-2400ident.png)
<figcaption>How to identify the correct iFlight 2.4GHz receiver target</figcaption>
</figure>

The devices are `iFlight 2.4GHz RX`, `iFlight 2.4GHz Nano RX` (the smaller one), `iFlight 2.4GHz 500mW RX` and `iFlight 2.4GHz 250mW Diversity RX` (two antennas).

## iFlight 900MHz { #iflight900 }

!!! warning "Identify your receiver and flash the correct target"
    You MUST flash the correct firmware target to your receiver in order for it to work properly. Look closely at your receiver and make sure you select the correct firmware target. Flashing the wrong target will result in extremely poor range or failure to connect.

<figure markdown>
![iFlight 900MHz Receiver Identification](../../assets/images/iflight-900ident.png)
<figcaption>How to identify the correct iFlight 900MHz receiver target</figcaption>
</figure>

The devices are `iFlight 900MHz RX`, `iFlight 900MHz Nano RX` (the smaller one), `iFlight 900MHz 500mW RX` and `iFlight 900MHz 500mW Diversity RX` (two antennas).

## Jumper Aion Mini and Nano { #jumper-aion }

The two are different devices in the Configurator: `Jumper AION Mini 2.4GHz RX` and `Jumper AION Nano 2.4GHz RX`. To tell them apart: the Aion Mini has its antenna near the center, beside the boot button. The Aion Nano has its antenna near the edge, with another chip beside it.

## NamimnoRC Flash and Voyager { #flash2400 }

The Flash (2.4GHz) and the Voyager (900MHz) receivers exist in an ESP8285-based and in an STM32-based version. The ESP-based ones support WiFi updating and are set up like every other receiver. The STM32-based ones only run ExpressLRS 3.x: see [NamimnoRC Flash and Voyager (STM32)](stm32.md#namimno-stm).

The simplest way to tell them apart: if on the rear of the receiver (the side without the U.fl/SMD antenna) there is a large white component with the label **RainSun** (pictured below), you have an ESP-based receiver. If it is not there, you have an STM32-based one.

<figure markdown>
![RainSun Antenna](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/antenna.jpg){ width=30% }
<figcaption>RainSun Antenna</figcaption>
</figure>

New versions of the receiver have a PCB WiFi antenna instead of the RainSun SMD antenna. These are ESP-based as well.

In the Configurator, the ESP-based receivers are `NamimnoRC Flash ESP 2.4GHz RX`, `NamimnoRC Flash 100mW Diversity 2.4GHz RX` and `NamimnoRC Voyager ESP 900MHz RX`.
