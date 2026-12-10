---
template: main.html
description: Der ExpressLRS-Backpack eröffnet neue Möglichkeiten, wie etwa die Hand-free-Tuning deiner FPV-Brille.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Was ist ein Backpack? {#what-is-a-backpack}

Ein Backpack ist ein Add-on-Gerät, das die drahtlose Kommunikation zwischen einem ExpressLRS-Modul und einem anderen Gerät (z. B. einem Video-Empfänger an deiner Brille) mithilfe des ESPnow-Protokolls erleichtert.

<figure markdown>
![Backpack-Kommunikation](https://github.com/ExpressLRS/Backpack/raw/master/img/flow-diagram-backpack.jpg)
<figcaption>Kommunikation zwischen einem ExpressLRS-Modul und einem Video-Empfänger</figcaption>
</figure>

## Anwendungsszenario {#usage-scenario}

Du bereitest dich darauf vor, mit anderen zu fliegen, und dein lieber Video-Kanal ist bereits in Gebrauch. Du wirst gebeten, R2 zu verwenden, da dies der freie ist. Mit dem [ExpressLRS-Lua-Script](../../quick-start/transmitters/lua-howto.md#vtx-administrator) änderst du die Einstellung auf R2 (während dein Modell noch stromlos ist). Du schaltest deine mit einem VRX-Backpack ausgestattete Brille ein. Dann steckst du dein Modell ein. Sobald die Verbindung hergestellt ist, werden VTX und VRX automatisch auf R2 gesetzt. Du bist jetzt startbereit. Kein Herumfummeln an Kanälen im OSD oder an deiner Brille.

## Okay, ich bin überzeugt. Was brauche ich, um das zum Laufen zu bringen? {#okay-im-sold-what-do-i-need-to-get-this-working}

Du hast schon den Großteil der benötigten Hardware. Die meisten ESP-basierten ExpressLRS-Module kommen mit dem TX-Backpack. Für den VRX-Backpack kannst du jeden ESP-basierten ExpressLRS-Empfänger wiederverwenden (empfohlen sind die EP1/EP2-Empfänger, da sie Boot-Pads statt Boot-Knopf haben), oder für eine komplette DIY-Route brauchst du ein ESP-01F-Modul.

Ein fertiges VRX-Backpack ist auch von Happymodel erschienen: das [EP82](https://www.happymodel.cn/index.php/2021/11/10/ep82-vrx-backpack-module-for-control-rapidfire-vrx-with-elrs-tx-module/)

Siehe die Tabellen unten für eine teilweise Liste unterstützter Geräte:

!!! info "Backpack-Anforderung"
    Alle neuen ExpressLRS-TX-Veröffentlichungen nach dem 10. Oktober 2023 erfordern einen TX-Backpack, der in die Hardware integriert ist.

    Die Liste unten ist weder endgültig noch vollständig. 

### Unterstützte TX-Backpack-Targets {#supported-tx-backpack-targets}

| TX-Modul    | Support |
| ---------------------- | ---------------- |
| Happymodel ES24TX Pro | ✔️ Vollständig unterstützt  |
| Happymodel ES24TX  | ✔️ Vollständig unterstützt  |
| Happymodel Slim Pro  | ✔️ Vollständig unterstützt  |
| Happymodel Slim Ironman | ✔️ Vollständig unterstützt  |
| Happymodel Slim T-Lite| ✔️ Vollständig unterstützt  |
| Happymodel ES900TX  | ✔️ Vollständig unterstützt  |
| Happymodel ES915TX (STM32-Version)  | ❌ Nicht kompatibel  |
| FrSky R9M | ✔️ Unterstützt mit Hinzufügung eines ESP8285 |
| FrSky R9 (alle anderen)  | ❌ Nicht kompatibel  |
| NamimnoRC Flash (STM32-Version)  | ✔️ Vollständig unterstützt |
| NamimnoRC Flash OLED(ESP-Version)  | ✔️ Vollständig unterstützt |
| NamimnoRC Voyager (STM32-Version)  | ✔️ Vollständig unterstützt |
| NamimnoRC Voyager OLED(ESP-Version)  | ✔️ Vollständig unterstützt |
| Axis Flying THOR  | ✔️ Vollständig unterstützt |
| HGLRC Hermes | ❌ Nicht kompatibel  |
| BETAFPV 2.4 Micro TX 1W | ✔️ Vollständig unterstützt  |
| BETAFPV 2.4 Micro TX 500mW | ❌ Nicht kompatibel  |
| BETAFPV 900 Micro TX | ❌ Nicht kompatibel  |
| RadioMaster Zorro  | ✔️ Vollständig unterstützt |
| RadioMaster Pocket  | ✔️ Vollständig unterstützt |
| Jumper Aion T-Pro Internal | ❌ Nicht kompatibel  |
| Jumper Aion Nano | ❌ Nicht kompatibel  |
| Vantac Lite | ❌ Nicht kompatibel  |
| ImmersionRC Ghost TX | ❌ Nicht kompatibel  |
| QuadKopters 2.4 TX | ❌ Nicht kompatibel  |
| SIYI FM30 | ❌ Nicht kompatibel  |
| DIY TX  | ✔️ Vollständig unterstützt mit Hinzufügung eines ESP8285  |

!!! info "Empfangende Backpacks"
    Alle ESP-basierten ExpressLRS-Empfänger können in empfangende Backpacks umgewandelt werden.

    Die Liste unten ist weder endgültig noch vollständig.

### Unterstützte VRX-Backpack-Targets {#supported-vrx-backpack-targets}

| Backpack-Target | Kompatibilität | Getestet?|
| ---------------------- | ---------------- | ---------------- |
| Happymodel EP1/EP2 | ✔️ Kompatibel | Ja |
| Happymodel ES900RX | ✔️ Kompatibel | Ja |
| Happymodel EP82 | ✔️ Kompatibel | Ja |
| BETAFPV Nano 2.4 | ✔️ Kompatibel | Nein |
| Flywoo EL24E | ✔️ Kompatibel | Nein |
| Flywoo EL24P | ✔️ Kompatibel | Nein |
| Ghost ATTO | ❌ Nicht kompatibel | N/A |
| HappyModel PP | ❌ Nicht kompatibel | N/A |
| HGLRC 2400RX | ✔️ Kompatibel | Nein |
| JHEMCU / HiYOUNGER EP24S | ✔️ Kompatibel | Nein |
| JHEMCU / HiYOUNGER SP24S | ✔️ Kompatibel | Nein |
| JHEMCU / HiYOUNGER RX24T | ❓ Unsicher | Nein |
| Matek R24-S | ✔️ Kompatibel | Nein |
| Matek R24-D | ✔️ Kompatibel | Nein |
| Jumper Aion RX | ✔️ Kompatibel | Nein |
| Vantac 2.4GHz RX | ✔️ Kompatibel | Nein |
| Namimno Flash (ESP) | ✔️ Kompatibel | Nein |
| QuadKopters Nano | ✔️ Kompatibel | Nein |
| SIYI FR Mini | ❌ Nicht kompatibel | N/A |

### Derzeit unterstützte Video-Empfänger sind: {#video-receivers-currently-supported-include}

| VRX-Modul    | Support |
| ---------------------- | ---------------- |
| ImmersionRC Rapidfire  | ✔️ Vollständig unterstützt (Versionen 1.2.5 der rapidFIRE-Firmware und später)  |
| SkyZone SteadyView | ✔️ Vollständig unterstützt  |
| TBS Fusion  | ✔️ Vollständig unterstützt (FTDI nötig)  |
| Generic RX5808 Module (einige)  | ✔️ Vollständig unterstützt  |
| FENIX Module  | ✔️ Vollständig unterstützt  |
| HDZero VRX4  | ✔️ Vollständig unterstützt  |
| HDZero Goggles (eingebaut, keine Mods nötig)  | ✔️ Vollständig unterstützt  |

## Ich bin bereit fortzufahren. Was mache ich als Nächstes? {#im-ready-to-proceed-what-do-i-do-next}

Wenn dein TX-Modul bereits mit einem TX-Backpack ausgestattet ist (siehe Liste oben), besteht dein nächster Schritt darin, die Firmware des Backpacks zu aktualisieren. Gehe weiter zur [TX-Backpack-Setup-Seite](backpack-tx-setup.md) für weitere Details.

Wenn du ein DIY-TX-Modul verwendest und einen Backpack hinzufügen willst, gehe zum [Backpack-Wiki](https://github.com/ExpressLRS/Backpack/wiki).

Für den VRX-Backpack musst du zuerst die Firmware auf dem ESP-Gerät aktualisieren. Die Firmware hängt stark davon ab, welches VRX-Modul du darauf verwenden wirst. Gehe weiter zur [VRX-Backpack-Setup-Seite](backpack-vrx-setup.md) für mehr Infos.

## Backpack-Nutzung {#backpack-usage}

### LED-Statuscodes {#led-status-codes}

* Durchgehend - Der Backpack ist eingeschaltet und bereit, Pakete zu empfangen.
* Schnell Kontinuierliches Blinken - Der WiFi-Modus ist aktiv, und entweder ist der Access Point bereit für die Verbindung oder der Backpack hat sich mit deinem lokalen WiFi-Netzwerk verbunden (0.2.0; Heimnetzwerk-SSID und Passwort wurden gesetzt).
* Doppelblink, Pause - Der Backpack ist im Bind-Modus. Drücke mit dem ExpressLRS-Lua-Script `Bind`, und der TX-Backpack sollte sich mit dem VRX-Backpack binden.

### Tastenbedienung (falls vorhanden) {#button-operation-if-present}

* Das Gedrückthalten der Taste während des Hochfahrens versetzt das Gerät in den Bootloader-Modus. Von hier aus kannst du die Firmware via UART mit einem FTDI-Dongle (USB-zu-UART-Bridge) flashen. Die LED auf dem Backpack-Gerät ist in diesem Modus DURCHGÄNGIG.
* Ein einmaliges Drücken im Normal- oder Bind-Modus versetzt das Gerät in den WiFi-Modus.
* Ein einmaliges Drücken im WiFi-Modus versetzt das Gerät wieder in den Normal-Modus.

### Binding {#binding}

Genaus wie bei jedem ExpressLRS-Gerät kannst du eine **Binding Phrase** für sowohl den TX- als auch den VRX-Backpack setzen, damit sie sich beim Hochfahren automatisch miteinander binden. Diese Binding Phrase kann dieselbe sein wie die, die du für deine anderen ExpressLRS-Geräte verwendet hast, oder völlig anders sein. Das Konzept ist dasselbe.

Wenn du dich entscheidest, manuell zu binden, ist die Prozedur wie folgt:

1. Stelle sicher, dass du die VRX-Firmware nicht mit einer Binding Phrase geflasht hast.
2. Mache den VRX-Backpack alle ~30s 3 Mal stromlos. Dieses Intervall gibt deiner Brille und dem VRX-Modul reichlich Zeit, sanfter hoch- und runterzufahren. Wenn dein VRX-Backpack eine Taste hat, kann diese auch verwendet werden, um das Gerät stromlos zu schalten, indem es 3x zwischen WiFi-Modus und Normal-Modus gewechselt wird (da der WiFi-Modus das Gerät neu startet).
3. Die LED auf dem Backpack sollte jetzt zweimal blinken, gefolgt von einer kurzen Pause, und sich dann wiederholen, was anzeigt, dass sie sich im Bind-Modus befindet.
4. Navigiere mit dem ExpressLRS-Lua-Script zur Option `Bind`. Drücke sie einmal, und die LED auf beiden Backpacks sollte einmal blinken und danach DURCHGÄNGIG bleiben.
5. Deine Backpacks sind jetzt gebunden und verbunden, und du kannst jetzt **VTX Administrator** im ExpressLRS-Lua-Script verwenden, um deine VTX- und VRX-Module zu synchronisieren.

### Timeouts {#timeouts}

Wenn sich der Backpack im Bind-Modus befindet (Doppelblink & Pause) und innerhalb von 120s keine Bind-Pakete empfangen wurden, wechselt der VRX-Backpack in den WiFi-Modus. Dies gibt den Nutzern eine Möglichkeit, in den WiFi-Modus zu gelangen, wenn ihr VRX-Backpack keinen Knopf hat.
