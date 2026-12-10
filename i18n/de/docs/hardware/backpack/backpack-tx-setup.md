---
template: main.html
description: Wie du deinen ExpressLRS-Sender-Backpack einrichtest, flashst und aktualisierst.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Sender-Backpack-Firmware-Leitfaden {#transmitter-backpack-firmware-guide}

<figure markdown>
![Backpack-Configurator](../../assets/images/backpackconf.png)
<figcaption>Backpack-Configurator</figcaption>
</figure>

Die meisten ESP-basierten ExpressLRS-Module kommen mit dem TX-Backpack. Ein "TX-Backpack" bezeichnet einen zusätzlichen WiFi-fähigen Mikrocontroller im TX-Modul, der drahtlos mit "Backpack-Empfängern" kommunizieren kann. Dies erlaubt dem TX, mit anderen Geräten wie deiner Brille (um den VRX-Kanal zu ändern), Renn-Timern, Antennen-Trackern, Bodenstationen usw. zu kommunizieren.

### Setup {#setup}

- Öffne den ExpressLRS-Configurator und wähle `Backpack` in der linken Menüleiste.
- Wähle die neueste Backpack-Release-Version aus dem `Releases`-Dropdown.
- Wähle dein Geräte-Target. Wenn es ein Target gibt, das zu deiner Hardware passt, verwende es. Wenn du kein Target finden kannst, das zu deinem TX-Modul passt, verwende die `Generic backpack for any TX module`-Targets.
- Gib deine Binding Phrase und deine Home-WiFi-SSID und -Passwort ein (optional).
- Wähle deine `Flashing Method` basierend auf deiner Hardware (wähle aus den Optionen unten):

### Flaschen via USB/UART (für ältere TX-Module mit DIP-Schaltern / Jumper-Pins) {#flashing-via-usbuart-for-older-tx-modules-with-dip-switches-jumper-pins}

Gilt für: Ältere TX-Module, die DIP-Schalter oder Jumper-Pins haben, z. B. `Happymodel TX modules`. Neuere Sendermodule benötigen keine Vorbereitung, bevor die TX-Backpack-Firmware geflasht wird. Wenn dein TX-Modul keine DIP-Schalter oder Jumper-Pins hat, kannst du diesen Schritt überspringen und weiter zum Flashen via Passthrough oder WiFi übergehen.

Für ältere TX-Module wie die Happymodel-TX-Module musst du die Jumper oder DIP-Schalter vor dem Flashen der Firmware in die richtige Position bringen. Bitte siehe den USB/UART-Flashen-Abschnitt deines konkreten TX-Moduls für die Jumper- oder DIP-Schalter-Position.

- [ES24TX-Jumper](../../quick-start/transmitters/es24tx.md#via-uart)
- [ES900TX-Jumper](../../quick-start/transmitters/es900tx.md#via-uart)

Du musst den `Backpack Flashing`-Jumper oder DIP-Schalter aktivieren (mittleres Paar). Das Öffnen des Modulgehäuses ist ebenfalls nötig, um auf die Tasten an den Modulen zuzugreifen. Stelle sicher, dass dein Computer dein TX-Modul als `USB to UART Bridge` erkennt. Windows-Treiber sind in den Flashing-Guides verlinkt.

Für die NamimnoRC-Flash- und Voyager-TX-Module ohne OLED-Bildschirm (Gen 1 STM-basiert) stelle sicher, dass du über WiFi auf die Backpack-Web-Update-Seite zugreifen kannst (siehe [Flashing-Guide](../../quick-start/transmitters/flash2400.md)).

Verbinde dich bei den Happymodel-TX-Modulen per USB mit deinem Computer. Wie oben angegeben, sollte das Modul als `USB to UART Bridge` erkannt werden und die Jumper/DIP-Schalter in der richtigen Position sein (mittlere Pins/Schalter sollten On sein).

**Button-Tanz:** Es müssen ein paar Tasten an dem Modul gedrückt werden, während die Firmware kompiliert wird. Drücke und halte die `GPI0`-Taste, dann die `RST`-Taste (GPIO ist weiterhin gedrückt), dann lass die `RST`-Taste los und danach die `GPIO`-Taste.

<figure markdown>
![Modultasten](../../assets/images/backpackbuttons.jpg)
<figcaption>Modultasten</figcaption>
</figure>

- Wähle im Configurator die Option `UART` unter `Flashing Method`.
- Stelle sicher, dass du die Schritte im Setup-Abschnitt oben abgeschlossen hast, und klicke dann auf `Flash` im ExpressLRS-Configurator.
- Warte, bis der Prozess abgeschlossen ist, und du solltest die grüne `Success`-Benachrichtigung sehen.
- Zieh das USB ab und ändere die Position der Jumper/DIP-Schalter für den `Normal Operation` (siehe die Flashing-Guide-Seite des Moduls für die richtige Position).
- Bringe die Abdeckung des Moduls wieder an und befestige es in deiner Modulbuchte.

### Flaschen via Passthrough {#flashing-via-passthrough}

Gilt für: Neuere TX-Module, die KEINE DIP-Schalter / Jumper-Pins haben, z. B. `Radiomaster Ranger Series`

- Stecke ein USB-Datenkabel in das TX-Modul.
- Wähle im Configurator die Option `Passthrough` unter `Flashing Method`.
- Stelle sicher, dass du die Schritte im Setup-Abschnitt oben abgeschlossen hast, und klicke dann auf `Flash` im ExpressLRS-Configurator.
- Warte, bis der Prozess abgeschlossen ist, und du solltest die grüne `Success`-Benachrichtigung sehen.

### Flaschen via WiFi {#flashing-via-wifi}

Gilt für: Alle TX-Module, die einen Backpack haben (diese Methode setzt voraus, dass die Backpack-Firmware in der Vergangenheit geflasht wurde und funktionsfähig ist).

- Navigiere mit dem ExpressLRS-Lua-Script zu `WiFi Connectivity` und wähle `Enable Backpack WiFi`.
- Das LUA-Script zeigt kurz `Sending` und kehrt dann zum WiFi-Menü zurück.
- Der Backpack-WiFi-Access-Point (oder Heim-WiFi, falls du es aktiviert hast) wird aktiv.

!!! info "Heim-WiFi"
    Mit gesetzter Heimnetzwerk-SSID und -Passwort wird der Backpack versuchen, sich mit deinem Heim-WiFi-Netzwerk zu verbinden, wenn du den WiFi-Modus über das Lua-Script aktivierst (`WiFi Connectivity` -> `Enabled Backpack WiFi`). Sobald verbunden, kannst du über http://elrs_txbp.local/ auf die Web-Update-Seite zugreifen und dort deine Firmware hochladen.

- Wenn du KEIN Heim-WiFi verwendest, verbinde dich mit dem `ExpressLRS TX Backpack`-WiFi-Access-Point (Passwort ist `expresslrs`) und navigiere deinen Browser zu http://10.0.0.1/.
- Wenn du Heim-WiFI VERWENDEST, navigiere deinen Browser zu http://elrs_txbp.local/.
- Wähle im Configurator die Option `WIFI` unter `Flashing Method`.
- Stelle sicher, dass du die Schritte im Setup-Abschnitt oben abgeschlossen hast, und klicke dann auf `Flash` im ExpressLRS-Configurator.
- Warte, bis der Prozess abgeschlossen ist, und du solltest die grüne `Success`-Benachrichtigung sehen.

- Alternativ kannst du die Firmware-Datei bauen und sie dann in die WebUI ziehen. Stelle dafür sicher, dass du die Schritte im Setup-Abschnitt oben abgeschlossen hast, und klicke dann auf `Build` im ExpressLRS-Configurator.
- Hol die gebaute `firmware.bin.gz` ( NICHT entpacken) und ziehe sie per Drag-and-Drop in den File-Upload-Abschnitt der Webseite. Wenn du einen ESP32-basierten Backpack verwendest, kann der Dateiname `firmware.bin` sein. Ziehe sie per Drag-and-Drop in den File-Upload-Abschnitt der Webseite.
- Klicke auf `Update`. Warte kurz (~10s) auf "Update Success! Rebooting...". Der AP sollte automatisch verschwinden und die Verbindung trennen.

<figure markdown>
![WiFi ESP](../../assets/images/backpackwifiESP.png)
<figcaption>WiFi ESP</figcaption>
</figure>

### Flaschen via WiFi (ältere NamimnoRC-Gen1-TX-Module) {#flashing-via-wifi-older-namimnorc-gen1-tx-modules}

Für die TX-Module der ersten Generation NamimnoRC (kein OLED) musst du zuerst die Backpack-Firmware `Build`en. Sobald gebaut, hol die `backpack.bin`-Datei aus dem Ordner, den der ExpressLRS-Configurator geöffnet hat. Öffne die URL http://elrs_tx.local in deinem Browser und scrolle herunter, wo der Abschnitt **WiFi Backpack Firmware Update** ist (wie auf dem Bild unten gezeigt). Wenn die Seite nicht lädt, stelle sicher, dass du den Wifi-Flashing-Guide für diese Module befolgt hast (siehe [Flashing-Guide](../../quick-start/transmitters/flash2400.md#via-wifi)).

<figure markdown>
![Wifi Backpack](../../assets/images/backpackwifi.png)
<figcaption>Wifi Backpack</figcaption>
</figure>

Warte kurz (~10s), nachdem die Nachricht "Update Success! Rebooting..." erscheint, bevor du das Modul stromlos machst. Dein TX-Backpack sollte jetzt bereit sein.

### Flaschen via ETX-Passthrough {#flashing-via-etx-passthrough}

Gilt für: Interne ExpressLRS-TX-Module, z. B. `RadioMaster Zorro TX Backpack`, `RadioMaster TX16S Backpack` usw.

!!! info Zur Info
    Diese Methode ist das Ergebnis der Zusammenarbeit zwischen EdgeTX, RadioMaster und ExpressLRS.

- Verbinde ein USB-Datenkabel mit dem USB-Datenport des Radios, während dein Handset eingeschaltet ist.
- Wähle `USB Serial(Debug)` oder `USB Serial(VCP)` in dem Optionsfenster, das erscheint.

<figure markdown>
![usb picture](../../assets/images/tx-internalUSBPlugged.jpg)
</figure>

<figure markdown>
![Debug-Option](../../assets/images/tx-internalSerialDebug.jpg)
</figure>

- Wähle im Configurator die Option `EdgeTXPassthrough` unter `Flashing Method`.
- Stelle sicher, dass du die Schritte im Setup-Abschnitt oben abgeschlossen hast, und klicke dann auf `Flash` im ExpressLRS-Configurator.
- Warte, bis der Prozess abgeschlossen ist, und du solltest die grüne `Success`-Benachrichtigung sehen.
- Zieh das USB vom Handset ab und du bist fertig!

## Wie überprüfst du, dass du die TX-Backpack-Firmware aktualisiert hast? {#how-to-check-you-have-updated-the-tx-backpack-firmware}

Stelle sicher, dass du die Jumper oder DIP-Schalter an deinen Modulen (falls erforderlich, z. B. bei den Happymodel-TX-Modulen) auf die Position `Normal Operation` stellst (siehe oben auf dieser Seite). Dies erlaubt dem Haupt-ESP32-Chip, mit dem Backpack-Chip zu reden. Der Backpack wird **NICHT** richtig funktionieren, wenn sich die DIP-Schalter oder Jumper-Pins nicht in der Position `Normal Operation` befinden.

!!! info "Achtung"
    Ändere die Position der DIP-Schalter oder Jumper-Pins in `Normal Operation`, falls es für dein Modul erforderlich ist (z. B. Happymodel-TX-Module).

Navigiere zum Ordner `WiFi Connectivity` des ExpressLRS-Lua-Scripts und wähle `Enable Backpack WiFi`. Scanne nach Access-Points, und **ExpressLRS TX Backpack** sollte erscheinen. Verbinde dich damit und richteten deinen Browser auf http://10.0.0.1/.

Wenn du deine Heimnetzwerk-SSID und -Passwort gesetzt hast, richte deinen Browser auf http://elrs_txbp.local/.

Das Hauptbanner zeigt dir, was für ein Gerät es ist und die Firmware-Version, die hineingeflasht ist.

## Richte deinen VRX-Backpack ein {#setup-your-vrx-backpack}

Gehe zum Abschnitt [VRX-Backpack-Setup](backpack-vrx-setup.md), um deinen VRX-Backpack einzurichten, wenn gewünscht.

## Betrieb {#operation}

Der Abschnitt [Backpack-Nutzung](esp-backpack.md#backpack-usage) liefert weitere Details zum ExpressLRS-Backpack-Betrieb, einschließlich Binding, LED-Statuscodes und mehr.
