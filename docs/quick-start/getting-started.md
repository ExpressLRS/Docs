---
template: main.html
description: Start your ExpressLRS experience here! This is the most comprehensive guide to get you flying on ExpressLRS.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Welcome to the Quick Start Guide

### Prerequisites

You should be comfortable navigating through your Radio Handset firmware (OpenTX/EdgeTX) and setting up models, as the guide on this website mainly covers setting up your radio for you to be able to use ExpressLRS.
    
Likewise, you should also be comfortable with your Flight Controller firmware (Betaflight, INAV, etc), as the guide only covers setting up your ExpressLRS receiver to work with your flight controller firmware.

### What should I do first?

Before you start:

1. Find your hardware in the [Product Finder](../product-finder.md). It shows the name to select when you flash.
2. [Install the ExpressLRS Configurator](installing-configurator.md), and read which [Firmware Options](firmware-options.md) you can set.
3. Choose a [Binding Phrase](binding.md#unique-phrase). Use the same one, and the same Regulatory Domain, for the TX module and all your receivers.
4. Plan to run the same major version on both sides. A 4.x TX module does not connect to a 3.x receiver. See the [Compatibility Check](binding.md#compatibility-check).

Then set up both sides:

=== "Transmitter Side"
    1. [Setup your Radio](transmitters/tx-prep.md)
    2. [Check the TX Firmware Version](transmitters/firmware-version.md)
    3. [Update the TX Module](transmitters/updating.md)
    4. [Install the ExpressLRS Lua Script](transmitters/lua-howto.md#installing-the-lua-script)

=== "Receiver Side"
    1. [Wire your Receiver](receivers/wiring-up.md)
    2. [Configure your Flight Controller](receivers/configuring-fc.md)
    3. [Check the Receiver Firmware Version](receivers/firmware-version.md)
    4. [Update the Receiver Firmware](receivers/updating.md)

After both of these, you can then proceed with the following:

- [Bind](binding.md)
- Do the [Bench Test](pre-1stflight.md#bench-test)
- Other [Radio and Flight Controller Configuration](pre-1stflight.md)
- Fly!

### Need Help?

If you have other questions or concerns, or maybe you need further help that isn't covered by this Guide, head over to our Discord Channel!

[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button .md-button--primary .center-block }

For known problems and their fixes, see [Troubleshooting](troubleshooting.md). For general questions, see the [FAQ](../faq.md).

!!! warning "Be informed!"
    The ExpressLRS team works closely with manufacturers to review and test hardware.  It isn't until after testing that a specific ExpressLRS Configurator Target is added.

    Hardware not found in the ExpressLRS Configurator means the hardware did not pass requirements, or the manufacturer has chosen not to collaborate.  In this case, the manufacturer should be contacted for tech support.

    Generic targets are meant for pre-production or DIY hardware. Off-the-shelf Hardware should be using Hardware-specific targets.

    TL;DR: Check the Configurator before purchasing, and support manufacturers that support open source and the ExpressLRS project.
