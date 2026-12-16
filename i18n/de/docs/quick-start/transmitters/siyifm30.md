---
template: main.html
description: Flash-Anleitung für das SIYI-FM30-STM32-basierte-TX-Modul über STLink.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "ACHTUNG"
    ExpressLRS 4.x unterstützt STM32-basierte Hardware nicht mehr. Dies umfasst die Happymodel PP, ES915 Tx und Rx, frühe NamimnoRC Flash und Voyager, FrSky R9-, SIYI- und ImmersionRC-Hardware.

    Die begrenzten Rechenressourcen und Funktionslücken (WiFi, Bluetooth, Backpacks) der STM32-Plattform ergaben eine minderwertige Version von ExpressLRS, die für das Dev-Team eine unverhältnismäßige Wartungslast erforderte.

## FM30 {#fm30}

### Flashen via STLink {#flashing-via-stlink}

- Target: `FM30_TX_via_STLINK`

!!! note
    Der einzige Weg, die FM30-Serie zu flashen, ist die Verwendung von STLINK. Zum Glück sind ihre Pads am TX recht großzügig und einfach anzuschließen. Dies ist ein Einwegprozess - es gibt keine Rückkehr zur Werksfirmware nach dem Flashen. 

<figure markdown>
![TX Unwired](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-4.JPG)
</figure>

* Das TX-Modul wird geöffnet, indem die vier Schrauben an den Ecken des Gehäuses mit einem kleinen Phillips-Schraubendreher entfernt werden, dann zwei weitere Schrauben, um die Platine zu entfernen, sobald man im Inneren ist.
* Schließe Drähte an SWDIO, SWCLK, NRST und GND an die oben am TX rot gezeigten Header-Punkte an. Schließe 5V an den VCC-Pad an, nicht an den 3.3V-Pad!
* Schließe die andere Seite an einen STLINK-Programmierer an
* Flashe mit dem `FM30_TX_via_STLINK`-Target
* Nach der Flash-Prozedur ist es sicher, das STLINK-Gerät anschlossen zu lassen, um zu testen, dass die Firmware funktionsfähig ist, aber ziehe die USB-Verbindung ab, bevor du das Modul zum Testen in dein Handset einsetzt.
* Stelle sicher, dass dein Handset den External-Module-Typ auf CRSF gesetzt hat. Siehe den allgemeinen Troubleshooting-Abschnitt für andere Wege herauszufinden, dass dein Modul geflasht und flugbereit ist.

### Aktualisieren via DFU {#updating-via-dfu}

- Target: `FM30_TX_via_DFU`

Das Aktualisieren des TX ist viel einfacher und kann via DFU ohne einen STLINK erledigt werden.

* Entferne das Modul aus deinem Handset. ⚠️ STECKE auf keinen Fall das USB ein, während sich das Modul noch im Handset befindet. Es gibt keinen Schutz, der verhindert, dass die USB-Stromversorgung direkt an dein Handset gelangt.
* Halte die auf dem FM30-TX beschriftete "Bind"-Taste gedrückt. Schließe das USB an. Es sollte ein "ExpressLRS DFU bootloader"-Gerät im Windows-Geräte-Manager auftauchen. Falls nicht, müssen möglicherweise die STM32-DFU-Treiber installiert werden.
* Flashe mit dem `FM30_TX_via_DFU`-Target
* Beachte, dass der Prozess **immer einen Fehler meldet**, dies aber nach dem Flashen passiert, überprüfe also die Nachricht "File downloaded successfully" und nicht, was danach folgt:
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

## FR-Mini-RX als TX {#fr-mini-rx-as-tx}

Der RX hat die gleichen RF-Komponenten wie der TX, was ihn zu einem möglichen Kandidaten für ein kleines ~200mW-TX-Modul macht. Die Verdrahtung zur JR-Modul-Bucht erfordert nur 3 Pins (JR-Pins beginnend von oben nach unten)

JR-Modul-Pin | FR-Mini-Pin | Beschreibung
|--|--|--|
| CPPM | None | |
| Heartbeat | None | |
| VMain | VIN | Verwende den VIN-Pin am Pin-Header (mittlerer Pin), 3.3-3.4V. Verbinde nicht direkt mit der Handset-Batteriespannung-- dies wird den 3.3V-Regler verbrennen, sogar bei 10mW-Ausgabe. Verwende entweder einen 3.3V-Boost-Wandler (um die Spannung von der vom Handset bereitgestellten 1S zu erhöhen) oder einen 3.3V-Buck-Wandler (um die 2S- oder 3S-Handset-Spannung zu senken). Der LDO hat eine sehr kleine Dropout-Spannung, daher gibt es keinen großen Vorteil, dies zu umgehen und direkt an den VDD-Pad am Programmier-Header zu löten. Erwarte in der Praxis über 250mA Stromverbrauch bei 100mW. |
| GND | GND | Verwende entweder den GND-Pin am Pin-Header (äußerster Pin) oder den GND-Pad am Programmier-Header.
| SPORT | TX2 | Verwende den TX2-Pad am Empfänger und entferne den 4.7K-Pull-up-Widerstand. Ohne Entfernen des Widerstands wird das Modul ganz okay als Sender funktionieren, aber Firmware-Updates über OpenTX werden mit NoSync fehlschlagen

<figure markdown>
![FR Mini RX as TX Wiring](../../assets/images/frmini-rx-as-tx-wiring.jpg)
</figure>

### Flashen via STLink {#flashing-via-stlink_1}

- Target: `FM30_RX_MINI_AS_TX_via_STLINK`

!!! note
    Der einzige Weg, den FR Mini zu flashen, ist die Verwendung von STLINK. Dies ist ein Einwegprozess - es gibt keine Rückkehr zur Werksfirmware nach dem Flashen. 
    
Die Flash-Prozedur ist ähnlich wie das obige Flashen des FM30-TX-Moduls, aber mit diesen Pads am Empfänger verwendet. Verwende das `FM30_RX_MINI_AS_TX_via_STLINK`-Target für das initiale Flashen.

<figure markdown>
![FR Mini Pads](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-12.JPG)
</figure>

### Aktualisieren via UART {#updating-via-uart}

- Target: `FM30_RX_MINI_AS_TX_via_UART`

Updates werden über das eingebaute Firmware-Flash-Tool von OpenTX erledigt.

* Baue die Firmware mit dem Configurator und wähle das `FM30_RX_MINI_AS_TX_via_UART`-Target. Der Build-Prozess erzeugt eine `firmware.elrs`-Datei.
* Kopiere diese Datei in das `FIRMWARE/`-Verzeichnis des Handsets auf der SD-Karte.
* Flashe die Firmware auf das Modul mit OpenTX
* Halte die MENU/SYS-Taste auf dem Handset gedrückt, um das System-Menü zu öffnen
* Drücke PAGE, um zum SD-Karten-Browser zu navigieren
* Scrolle zum FIRMWARE-Verzeichnis herunter und drücke ENTER
* Finde `firmware.elrs` und halte die ENTER-Taste lange gedrückt, um das Kontextmenü zu öffnen
* Wähle `Flash Ext. ELRS` aus dem Menü

## Flashen troubleshooting {#troubleshooting-flashing}

### <span class="custom-heading" data-id="1">Keine Verbindung zum Zielgerät möglich</span> {#unable-to-connect-to-the-target-device}

??? Note "Keine Verbindung zum Zielgerät möglich (klicken/antippen zum Erweitern)"
    Wenn das Flashen mit "Unable to connect to target device" fehlschlägt (nicht "No STLINK found!"), hat wahrscheinlich dein STLINK-Klon die RST-Leitung nicht angeschlossen, aber du kannst den benötigten Reset manuell mit etwas mehr Aufwand auslösen. Der Grund dafür ist, dass SIYI den "Software Reset" deaktiviert hat, um dich davor zu schützen, ihre Firmware-Binärdatei zu stehlen.

    * Überprüfe deine Verdrahtung
    * Stelle sicher, dass die TX-Platine mit Strom versorgt wird (die LEDs leuchten)
    * Verwende den [STM32CubeProgrammer](https://www.st.com/content/st_com/en/products/development-tools/software-development-tools/stm32-software-development-tools/stm32-programmers/stm32cubeprog.html) oder die [STLINK GUI](https://www.st.com/en/development-tools/stsw-link004.html), um zu verbinden - siehe nächsten Schritt.
    * Schließe die RST-Leitung vom TX zu GND kurz, bevor du CONNECT drückst. Drücke CONNECT und entferne schnell den Draht vom GND-Pad.
    * Wenn es funktioniert, wird dir die GUI sagen, dass die Platine readout-geschützt ist und dies deaktiviert werden muss. Mache dies.

### <span class="custom-heading" data-id="2">Flash loader run error</span> {#flash-loader-run-error}

??? Note "Fehler beim Ausführen des Flash-Loaders (klicken/antippen zum Erweitern)"
    Bevor sowohl der TX als auch der RX mit dem von PlatformIO auf Linux verwendeten `st-flash`-Tool geflasht werden können, muss der STM32-Chip seinen "Readout Protection" (RDP) deaktiviert haben, was von SIYI ab Werk gesetzt wurde, um uns das Leben schwerer zu machen. Das Windows-Flash-Tool deaktiviert dies normalerweise automatisch, aber das Linux-Tool nicht. Wenn du den Readout-Schutz nicht deaktivierst, erhältst du beim Flashen diesen kryptischen Fehler:
    ```
    2021-07-06T21:08:42 ERROR flash_loader.c: flash loader run error
    2021-07-06T21:08:42 ERROR common.c: stlink_flash_loader_run(0x8000000) failed! == -1
    stlink_fwrite_flash() == -1
    ```
    Der einzige Weg, den ich kenne, um den RDP zu deaktivieren, besteht darin, den STM32CubeProgrammer für Linux zu verwenden oder eine Windows-VM/Maschine zu verwenden, um die ST-LINK.exe-GUI/CLI zum Löschen des RDP zu verwenden.

    <figure markdown>
    ![STM32CubeProgrammerSteps](../../assets/images/stm32cubesteps.png)
    </figure>

    * Klicke auf die "Connect"-Schaltfläche, um dich mit dem ST-LINK-Gerät zu verbinden. Du wirst wahrscheinlich einen Popup-Fehler **Error: Data read failed** erhalten. Das ist normal. Wenn dort steht, dass es sich nicht verbinden kann oder kein Gerät vorhanden ist, musst du das zuerst herausfinden.
    * Klicke auf die "OB"-Schaltfläche links.
    * Erweitere den Abschnitt "Read Out Protection".
    * Wähle RDP = "AA"
    * Klicke auf die "Apply"-Schaltfläche unten.
    * Du solltest eine Nachricht erhalten, die anzeigt, dass die "Option bytes successfully programmed" wurden. Wenn ja, bist du bereit. Klicke oben auf "Disconnect" und flashe jetzt von PlatformIO aus. Du kannst auch direkt aus dieser GUI flashen, wenn du die Binärdateien hast und ihre Target-Adressen kennst.

<script src="../../../assets/javascripts/admonition-enhancement.js"></script>
