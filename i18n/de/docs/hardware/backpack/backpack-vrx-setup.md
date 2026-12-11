---
template: main.html
description: Wie du deinen ExpressLRS-Brillen-VRX-Backpack verbindest, einrichtest, flashst und aktualisierst.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Flash-Methoden für Backpack-Gerät: {#flashing-methods-for-backpack-device}

Bevor du deinen VRX-Backpack in dein VRX-Modul verdrahtest, MUSST du zuerst die VRX-Backpack-Firmware flashen, entweder via WiFi oder UART/FTDI.

Gute VRX-Backpack-Kandidaten sind die EP1- oder EP2-Empfänger von Happymodel, da diese Boot-Pads statt Boot-Tasten haben. Das Boot-Pad wird für das SPI-Clock-Signal vom VRX-Modul zweckentfremdet.

Die VRX-Firmware, die du in dein Backpack-Gerät flashst, hängt davon ab, welches VRX-Modul du damit verbinden willst. Wenn du nicht die richtige Firmware flashst, wird sie nicht richtig funktionieren.

### Flashen via WiFi (ESP-basierte ExpressLRS-Empfänger) {#flashing-via-wifi-esp-based-expresslrs-receivers}

Schalte dein ausgewähltes VRX-Backpack-Gerät ein (verbinde die 5V- und GND-Pads mit einer beliebigen 5V-Stromquelle). Lass es in den WiFi-Update-Modus gehen (schnell blinkende LED) und lade die WiFi-Update-Seite. Füge in der Adressleiste deines Browsers `?force=true` hinzu, um sicherzustellen, dass sie die VRX-Backpack-Firmware annimmt. Die resultierende URL sollte lauten `http://10.0.0.1/?force=true` (wenn du über Access Point verbunden bist) oder `http://elrs_rx.local/?force=true` (wenn sich dein Gerät mit deinem lokalen WiFi-Netzwerk verbunden hat).

!!! note Hinweis
    Das `?force=true` ist für ESP-basierte Empfänger mit Factory-Firmware nicht nötig. Es ist nur erforderlich, wenn du den Empfänger zuvor geflasht hast und ihn als VRX-Backpack zweckentfremden willst.

Gehe zum Assets-Abschnitt des [Backpack-Release](https://github.com/ExpressLRS/Backpack/releases) auf GitHub, `Download` die für dein VRX-Modul passende Binärdatei. Lade diese Binärdatei mit der Web-Update-Seite in das VRX-Gerät hoch. Warte (~30s), bis die LED auf dem VRX-Gerät wieder angegangen ist.

Alternativ kannst du den ExpressLRS-Configurator verwenden, um die Binärdateien für dich zu erstellen. **Build**e deine Binärdatei, mit der gesetzten `binding phrase` (Optional) sowie Heimnetzwerk-SSID und -Passwort (Optional; verfügbar ab 0.2.0). Lade die resultierende Binärdatei wie oben beschrieben auf der WiFi-Update-Seite hoch.

### Flashen via UART/FTDI {#flashing-via-uartftdi}

!!! note Hinweis
    Diese Methode eignet sich am besten für die DIY-ESP01F-VRX-Backpacks, da diese Geräte ab Werk keine Firmware haben. 

Verbinde deinen FTDI-RX-Pin mit dem TX-Pad deines VRX-Geräts und den FTDI-TX-Pin mit dem RX-Pad des VRX-Geräts; dann die 5V- und GND-Pads. Das Boot-Pad muss mit dem Ground-Pad gebrückt werden. Verbinde deinen FTDI mit dem angeschlossenen VRX-Gerät in einen freien USB-Port (die LED des VRX-Geräts sollte DURCHGÄNGIG leuchten). Wähle mit dem ExpressLRS-Configurator dein VRX-Modul, wähle die Methode `via UART` und setze deine `binding phrase` (Optional) sowie die Heimnetzwerk-SSID und das Passwort (Optional; verfügbar ab 0.2.0). Klicke auf **Build and Flash**, und das Kompilieren und Flashen sollte beginnen. Wenn richtig gemacht, erscheint die Success-Leiste und dein VRX-Backpack sollte jetzt bereit sein, in dein ausgewähltes VRX-Modul verdrahtet zu werden.

### TBS Fusion zum ersten Mal flashen {#flashing-tbs-fusion-for-the-first-time}

Du brauchst einen FTDI-Dongle (USB-zu-UART-Bridge), um die VRX-Backpack-Firmware zum ersten Mal in dein TBS-Fusion-Modul zu flashen. Du musst auch dem TBS-Fusion-[WiFi-Module-Unbricking-Guide](https://team-blacksheep.freshdesk.com/support/solutions/articles/4000153255-tbs-cloud-unbrick-the-wifi-module?fbclid=IwAR0LlQEbzJ0kd7iG-W6yli3Ng90PlYGFLlkun7lFB5pcNIfGGNFvYFUuY5Q) folgen, aber anstelle der WiFi-Firmware-Datei von TBS lädst du die VRX-Backpack-Firmware hoch, die der ExpressLRS-Configurator aus **Build** kompiliert hat.

Alle weiteren Firmware-Updates können via WiFi erfolgen.

## Ab 0.2.0 kannst du auch über dein Heim-WiFi aktualisieren {#starting-with-020-you-can-also-update-via-your-home-wifi}

Mit gesetzter Heimnetzwerk-SSID und -Passwort wird der Backpack versuchen, sich mit deinem Heim-WiFi-Netzwerk zu verbinden, wenn du den WiFi-Modus über das Lua-Script aktivierst (`WiFi Connectivity` -> `Enabled VRX WiFi`). Sobald verbunden, kannst du über http://elrs_vrx.local/ auf die Web-Update-Seite zugreifen und dort deine Firmware hochladen.

Der ExpressLRS-Configurator erkennt das Gerät ebenfalls, nachdem es verbunden wurde. Es wird im Abschnitt "Device List" gelistet sein, und du kannst `SELECT` drücken, damit das richtige Target automatisch für **Build** ausgewählt wird.

Alternativ kannst du auch **Build and Flash** über den Configurator via WiFi machen, ohne auf die Web-Update-Seite zugreifen zu müssen (genau wie bei jedem ESP-basierten ExpressLRS-Empfänger).

## VRX-Modul-Setup, bevor du alles verdrahtest {#vrx-module-setup-before-wiring-it-all-up}

**WICHTIG:** Du musst dein VRX-Modul auf das höchste Band und den höchsten Kanal stellen, den es gehen kann, normalerweise Race 8 (5917MHz), bevor du einen VRX-Backpack verdrahtest. Dies stellt sicher, dass der VRX-Backpack weiß, "wo er ist", in den wählbaren Kanälen.

## Verbinden des VRX-Backpacks mit deinem VRX-Modul {#connecting-the-vrx-backpack-to-your-vrx-module}

Derzeit unterstützte VRX-Module sind:

* ImmersionRC Rapidfire  
* SkyZone SteadyView
* Generic RX5808 Module
* FENIX Module
* Shark Byte RX5.1 HDZero Module

VRX-Backpacks kommunizieren mit diesen Modulen via SPI und brauchen 3 Signalleitungen: `CLK`, `DATA`, `CS`. Zusätzlich brauchen sie je nach deinem VRX-Backpack entweder `5v` (ExpressLRS-ESP-basierter Empfänger) oder `3.3v` (ESP01F-Modul) und natürlich die `GND`-Leitung.

<figure markdown>
![Backpack EP](../../assets/images/backpackEP.png)
</figure>

<figure markdown>
![Verdrahtet](https://github.com/ExpressLRS/Backpack/raw/master/img/ep1-install-rapidfire/EP1-wired-boot0.JPG)
</figure>

Für das ESP01F-Modul musst du einen Spannungsregulator wie einen `AMS1117` (1A Low-Drop-out-Spannungsregulator) besorgen, der die 5V-Spannung vom VRX-Modul auf die nötigen `3.3v` senkt.

<figure markdown>
![ESP01f-Verdrahtung](https://github.com/ExpressLRS/Backpack/raw/master/img/esp-wiring-diagram.jpg)
</figure>

<figure markdown>
![Alles verdrahtet](https://github.com/ExpressLRS/Backpack/raw/master/img/heat-shrink.jpg)
</figure>

### Rapidfire-Backpack-Verbindung {#rapidfire-backpack-connection}

Folge dem Verdrahtungsguide unten für das Rapidfire-Modul. Stelle sicher, dass das VRX-Modul auf R8 (5917) gesetzt ist, damit dies richtig funktioniert.

<figure markdown>
![Rapidfire-Verbindung](https://github.com/ExpressLRS/Backpack/raw/master/img/rf-wiring0diagram.jpg)
</figure>

<figure markdown>
![Rapidfire-Backpack](https://github.com/ExpressLRS/Backpack/raw/master/img/esp-on-rf.jpg)
</figure>

Der VRX-Backpack passt passgenau in die Modulbuchte. Weitere Modifikationen sind nicht nötig.

<figure markdown>
![Rapidfire in der Buchte](https://github.com/ExpressLRS/Backpack/raw/master/img/installed.jpg)
</figure>

<figure markdown>
![Rapidfire abgedeckt](https://github.com/ExpressLRS/Backpack/raw/master/img/front-cover.jpg)
</figure>

### SteadyView-Backpack-Verbindung {#steadyview-backpack-connection}

Du musst 3 Pins vom Modul ablöten oder abschneiden. 

Folge der Verdrahtung, die auf dem Bild unten gezeigt wird:

<figure markdown>
![Steadyview-Verdrahtung](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Wiring.jpg)
</figure>

* Das blaue Kabel ist der CLK-Pin (Pin 1; verbunden mit dem Boot-Pad, wenn ein ExpressLRS-Empfänger verwendet wird).
* Das grüne Kabel ist der DATA-Pin (Pin 2; verbunden mit dem RX-Pad, wenn ein ExpressLRS-Empfänger verwendet wird).
* Das gelbe Kabel ist der CS-Pin (Pin 3; verbunden mit dem TX-Pad, wenn ein ExpressLRS-Empfänger verwendet wird).

Die Stromversorgungskabel sind wie folgt verbunden:

* Das schwarze Kabel ist GND und verbunden mit Pin 7 des VRX-Moduls.
* Das rote Kabel ist die 5V-Versorgung und ist mit dem letzten Pin des Moduls (Pin 9) verbunden.

<figure markdown>
![Aufräumen](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Assembled.jpg)
</figure>

<figure markdown>
![Abgedeckt](https://github.com/ExpressLRS/Backpack/wiki/SkyZone-Lid-On.jpg)
</figure>

### Shark-Byte-RX5.1-HDZero-Modul-Verbindung {#shark-byte-rx51-hdzero-module-connection}

Das VRX hat einen leicht zugänglichen UART auf der Hauptplatine, auf den zugegriffen wird, indem die 4 Schrauben entfernt werden, die die Rückplatte sichern.
Verwende die Brillenbefestigung, um die Rückplatte aus dem Gehäuse zu ziehen.

Löte deinen VRX-Backpack wie unten zu sehen:

<figure markdown>
![RX5.1-Verdrahtungsdiagramm - GND-GND, TX-RX, RX-TX, 5V von der inneren Kante des Spannungsreglers "N"](../../assets/images/RX5.1-Backpack-wiring.jpg)
</figure>

Es ist unwahrscheinlich, dass du die Rückplatte schließen kannst, mit dem Backpack-Modul zwischen der Platte und der Hauptplatine. Es gibt zwei Lösungen:

* Führe die Kabel aus den Kühlluftschlitzen nach außen und montiere sie extern
* Montiere den Backpack in der Front-Lasche und führe die Kabel durch die Brillenbefestigung wie unten zu sehen:

<figure markdown>
![RX5.1-Backpack-Modul hinter den Front-Laschenlocated](../../assets/images/RX5.1-Backpack-patch-mounting.jpg)
</figure>

### Generic-RX5808-Verbindung {#generic-rx5808-connection}

Stelle sicher, dass dein RX5808 im SPI-Modus läuft. Verdrahte ihn dann wie unten zu sehen:
<figure markdown>
![Generic-RX5808-Verdrahtung](../../assets/images/GenericRX5808.jpg)
</figure>

## Wie überprüfst du, dass du die VRX-Backpack-Firmware aktualisiert hast? {#how-to-check-you-have-updated-the-vrx-backpack-firmware}

Navigiere zum Ordner `WiFi Connectivity` des ExpressLRS-v3-Lua-Scripts und wähle `Enable VRX WiFi`.
Die LED beginnt schnell zu blinken.
Scanne nach Access-Points und **ExpressLRS VRX Backpack** sollte erscheinen. Verbinde dich damit und richte deinen Browser auf http://10.0.0.1/.

Wenn du deine Heimnetzwerk-SSID und -Passwort gesetzt hast, richte deinen Browser auf http://elrs_vrx.local/.

Das Hauptbanner zeigt dir, was für ein Gerät es ist und die Firmware-Version, die hineingeflasht ist.

## Richte deinen TX-Backpack ein {#setup-your-tx-backpack}

Gehe zum Abschnitt [TX-Backpack-Setup](backpack-tx-setup.md), um deinen TX-Backpack einzurichten.

## Betrieb {#operation}

Der Abschnitt [Backpack-Nutzung](esp-backpack.md#backpack-usage) liefert weitere Details zum ExpressLRS-Backpack-Betrieb, einschließlich Binding, LED-Statuscodes und mehr.
