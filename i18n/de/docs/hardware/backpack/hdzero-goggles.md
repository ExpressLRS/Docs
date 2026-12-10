---
template: main.html
description: Wie du deinen HDZero-Goggles-ExpressLRS-Backpack einrichtest, flashst und aktualisierst.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Flaschen des HDZero-Goggles-Backpacks: {#flashing-the-hdzero-goggles-backpack}

Kopiere nach dem Bauen der VRX-Firmware die folgenden 4 Dateien in einen Ordner namens `ELRS` auf der Wurzel der SD-Karte:
- firmware.bin
- partitions.bin
- bootloader.bin
- boot_app0.bin

Stecke die SD-Karte in die Brille und fahre die Brille normal hoch.

Der erste Schritt besteht darin, sicherzustellen, dass du den Backpack auf der `Connections`-Seite in der Brille aktiviert hast.

![Connections](../../assets/images/hdzero/connections.png)

Scrolle zur `Firmware`-Seite herunter und wähle die Option `Update ESP32`.

![Firmware](../../assets/images/hdzero/firmwarepage.png)

Die 4 Firmware-Dateien werden auf den ESP32-Backpack geflasht, und du solltest einen Fortschrittsbalken mit dem Namen der aktuell geflashten Datei am Anfang sehen.

![Hochladen](../../assets/images/hdzero/uploading.png)

Wenn das Hochladen abgeschlossen ist, zeigt die Seite die Version (oder den Branch) der installierten Backpack-Firmware neben der Update-Schaltfläche an.

![Abgeschlossen](../../assets/images/hdzero/uploadcomplete.png)

## Starten des Backpack-WiFi {#starting-backpack-wifi}

Um den WiFi-Endpunkt auf dem Backpack zu starten, navigiere zur `Connections`-Seite der UI der Brille und wähle die Option `Start Backpack WiFi`. Wenn du deinen Backpack mit deinen Heim-WiFi-Zugangsdaten konfiguriert hast, wird versucht, sich dort zu verbinden, und es wird auf das Erstellen eines Access Points zurückgefallen, falls es keine Verbindung schaffen kann, mit dem Namen `ExpressLRS VRX Backpack` und dem Passwort `expresslrs`. Die Web UI ist als `http://elrs_vrx` oder `http://elrs_vrx.local` verfügbar.

## Binding an deinen Sender {#binding-to-your-transmitter}

!!! info "Achtung"
    Da die Brille einen Bind-Knopf auf der `Connections`-Seite in der UI hat, wurde die Option, den Bind-Modus durch 3xiges Stromlosschalten zu betreten, deaktiviert.

Wenn du beim Bauen der Backpack-Firmware der Brille dieselbe Binding Phrase wie an deinem TX-Modul und TX-Backpack eingegeben hast, wird sich dein Gerät automatisch verbinden. Du kannst dies überprüfen, indem du auf die UID neben der Schaltfläche `Start Backpack Binding` auf der `Connections`-Seite in der UI der Brille schaust.

Wenn du deine Binding Phrase beim Bauen deiner Backpack-Firmware NICHT in den ExpressLRS-Configurator eingegeben hast, kannst du die Option `Start Backpack Binding` auf der `Connections`-Seite in der UI verwenden. Sobald du diese Option ausgewählt hast, wartet die Brille auf eine Bind-Nachricht von deinem Sender. Um das Binding vom Sender aus durchzuführen, lade das ExpressLRS-Lua-Script auf deinem Radio-Handset und wähle dort die Option `[Bind]`. Wenn die Nachricht gesendet ist und die Brille die Bind-Nachricht empfangen hat, sollten sie `Success` anstelle des Schaltflächentexts anzeigen. Wenn sie keine Bind-Nachricht empfangen, läuft nach 2 Minuten ein Timeout ab und sie zeigen eine `Timeout`-Nachricht an.

Du kannst das Binding überprüfen, indem du zur `Connections`-Seite navigierst und prüfst, dass die richtige UID neben der Schaltfläche `Start Backpack Binding` angezeigt wird.
