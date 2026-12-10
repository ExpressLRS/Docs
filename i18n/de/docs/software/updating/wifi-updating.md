---
template: main.html
description: Aktualisieren von ExpressLRS-Geräten über WiFi mit Hotspot-, Home-Netzwerk- oder Auto-Update-Methoden.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Flash-Methoden {#flashing-methods}

**Mit der Veröffentlichung von v2.0.0 gibt es insgesamt 3 verschiedene Methoden, um deine Geräte über WiFi zu flashen**

### Methode 1: Hotspot {#method-1-hotspot}

**Erstelle** deine Firmware-Datei entweder über den ExpressLRS-Configurator oder PlatformIO. Der ExpressLRS-Configurator öffnet einen Ordner für dich, in dem die richtige Firmware-Datei erstellt wurde und so benannt sein sollte wie `<target name>-<version>.bin` (z. B. für den Happymodel ES24TX ist die Datei `HappyModel_ES24TX_2400_TX-2.0.0.bin`). PlatformIO erstellt die Datei im Ordner `\src\.pio\build\<target name>\`.

Versetze dein Gerät in den WiFi-Update-Modus. Für TX-Module geschieht dies mit dem ExpressLRS-Lua-Script. Wähle im Script `WiFi Connectivity` gefolgt von `Enable WiFi` und es sollte in den WiFi-Modus eintreten. Bei Empfängern schalte den Empfänger ein und warte, bis die `AUTO_WIFI_ON_INTERVAL`-Zeit abgelaufen ist, oder halte die Boot-Taste 5 Sekunden lang gedrückt (halte sie auch über den "Binding-Modus" bei 1,5 Sekunden hinaus gedrückt). Sobald der Empfänger den WiFi-Modus erreicht hat, blinkt die LED am Empfänger schnell (einfarbige LED) oder pulsiert grün/gelb (RGB-LED). Beachte, dass bei manchen Empfängern die Boot-Taste fehlt oder nach dem Hochfahren des Empfängers eine andere Zweck hat. Siehe das Benutzerhandbuch des Empfängers.

Verbinde dich mit dem Hotspot, den das Gerät erstellt hat. Für TX-Module sollte dieser Hotspot als **ExpressLRS TX** erscheinen, während bei Empfängern der Hotspot einen Namen wie **ExpressLRS RX** hat. Sie haben das gleiche Passwort: `expresslrs`. 

??? Warning "Aktualisierung auf Smartphones (klicken/antippen zum Erweitern)"
    Falls dein Computer keine WiFi-Fähigkeiten hat, kannst du auch ein WiFi-fähiges Smartphone verwenden. Die meisten Smartphones zeigen nach einer erfolgreichen Verbindung eine Benachrichtigung an. Dies liegt daran, dass das Telefon keine Internetverbindung erkennt. Es wird empfohlen, diese Benachrichtigung zu bestätigen, da das Telefon sich sonst wieder trennen könnte.

    Unter iOS kann die WiFi-Update-Seite sofort öffnen. Du kannst sie über die "Cancel"-Schaltfläche oben rechts schließen und "Use without internet" wählen

    <figure markdown>
    ![iOS acknowledge](../../assets/images/WifiHotspotIosAcknowledge.jpg)
    </figure>

    Unter Android siehst du möglicherweise eine Benachrichtigung. Klicke auf die Benachrichtigung, um die WiFi-Update-Seite zu öffnen, und klicke dann oben rechts auf die drei Punkte und wähle "Use this network as is".
    
    <figure markdown>
    ![android acknowledge](../../assets/images/WifiHotspotAndroidAcknowledge.jpg)
    </figure>

    Fahre jetzt mit der Anleitung unten fort.

!!! Note
    Die Empfänger haben aufgrund ihrer jeweiligen Größen keine robusten WiFi-Antennen und du musst sie näher an das Gerät bringen, von dem aus du dich verbindest. Das Fenster, das sich öffnet, kann leicht geschlossen werden.

<figure markdown>
![ExpressLRS RX Hotspot](../../assets/images/WifiHotspot.png)
</figure>

<figure markdown>
![ExpressLRS TX Hotspot](../../assets/images/WifiHotspotTX.png)
</figure>

Navigiere deinen Browser zu `http://10.0.0.1/` und die WiFi-Update-Seite sollte erscheinen.

Navigationiere mit der `Choose File`-Schaltfläche zu dem Ordner, in dem sich die Firmware-Datei befindet. Du kannst die Datei auch per Drag-and-drop aus dem Ordnerfenster in das Choose-File-Feld ziehen.

<figure markdown>
![Web Firmware Update](../../assets/images/web-firmwareupdate.png)
</figure>

Klicke auf die `Update`-Schaltfläche neben dem Upload-Feld, und der Update-Prozess sollte beginnen. Es wird ein Fortschrittsbalken angezeigt, um den Status des Updates anzuzeigen.

<figure markdown>
![Web Update Progress](../../assets/images/web-firmwareupdateProgress.png)
</figure>

Sobald der Update-Prozess abgeschlossen ist, sollte ein Popup das Ergebnis des Updates anzeigen. Normalerweise wird die Success-Nachricht angezeigt. Andernfalls werden einige Infos zum Grund des Scheiterns angezeigt, wie eine falsche Firmware-Datei, alte Firmware oder ein falsches Firmware-Dateiformat.

<figure markdown>
![Web Update Success](../../assets/images/web-firmwareupdateSuccess.png)
</figure>

**Trenne/schalte das Gerät noch NICHT aus.** Warte bei TX-Modulen, bis das Lua-Script zu seinem Hauptbildschirm zurückkehrt, was anzeigt, dass das TX-Modul neu gestartet ist. Warte bei Empfängern, bis die LED wieder zu blinken beginnt, oder warte zur Sicherheit, bis es den WiFi-Modus wieder aktiviert.

Zusätzlich kannst du über dieselbe WiFi-Update-Seite auch den Empfänger konfigurieren, sich mit deinem lokalen WiFi-Netzwerk zu verbinden, als Vorbereitung für die anderen (besseren) Methoden.

<figure markdown>
![Web Update Join](../../assets/images/web-joinnetwork.png)
</figure>

### Methode 2: Home Network {#method-2-home-network}

Diese Methode funktioniert nur, wenn das Gerät so konfiguriert wurde, dass es sich mit dem lokalen WiFi-Netzwerk verbindet, entweder über den Join-Network-Abschnitt im Hotspot oder wenn es mit einer Firmware geflasht ist, bei der die Home-WiFi-Netzwerk-SSID- und Passwort-Optionen gesetzt sind.

**Erstelle** deine Firmware-Datei entweder über den ExpressLRS-Configurator oder PlatformIO. Der ExpressLRS-Configurator öffnet einen Ordner für dich, in dem die richtige Firmware-Datei erstellt wurde und so benannt sein sollte wie `<target name>-<version>.bin` (z. B. für den Happymodel ES24TX ist die Datei `HappyModel_ES24TX_2400_TX-2.0.0.bin`). PlatformIO erstellt die Datei im `\src\.pio\build\<target name>\`.

Versetze dein Gerät in den WiFi-Update-Modus. Für TX-Module geschieht dies mit dem ExpressLRS-Lua-Script. Wähle einfach `WiFi Update` im Script und es sollte sich mit deinem WiFi-Netzwerk verbinden. Bei Empfängern schalte den Empfänger ein und warte, bis die `AUTO_WIFI_ON_INTERVAL`-Zeit abgelaufen ist und die LED am Empfänger schnell blinkt.

Navigationiere mit deinem Browser zur WiFi-Update-Seite. Für TX-Module sollte dies `http://elrs_tx.local` sein, während die URL für Empfänger `http://elrs_rx.local` sein sollte.

Navigationiere mit der `Choose File`-Schaltfläche zu dem Ordner, in dem sich die Firmware-Datei befindet. Du kannst die Datei auch per Drag-and-drop aus dem Ordnerfenster in das Choose-File-Feld ziehen.

<figure markdown>
![Web Firmware Update](../../assets/images/web-firmwareupdate.png)
</figure>

Klicke auf die `Update`-Schaltfläche neben dem Upload-Feld, und der Update-Prozess sollte beginnen. Es wird ein Fortschrittsbalken angezeigt, um den Status des Updates anzuzeigen.

<figure markdown>
![Web Update Progress](../../assets/images/web-firmwareupdateProgress.png)
</figure>

Sobald der Update-Prozess abgeschlossen ist, sollte ein Popup das Ergebnis des Updates anzeigen. Normalerweise wird die Success-Nachricht angezeigt. Andernfalls werden einige Infos zum Grund des Scheiterns angezeigt, wie eine falsche Firmware-Datei, alte Firmware oder ein falsches Firmware-Dateiformat.

<figure markdown>
![Web Update Success](../../assets/images/web-firmwareupdateSuccess.png)
</figure>

**Trenne/schalte das Gerät noch NICHT aus.** Warte bei TX-Modulen, bis das Lua-Script zu seinem Hauptbildschirm zurückkehrt, was anzeigt, dass das TX-Modul neu gestartet ist. Warte bei Empfängern, bis die LED wieder zu blinken beginnt, oder warte zur Sicherheit, bis es den WiFi-Modus wieder aktiviert.

### Methode 3: "Build and Flash" {#method-3-build-and-flash}

Diese Methode funktioniert nur, wenn das Gerät so konfiguriert wurde, dass es sich mit dem lokalen WiFi-Netzwerk verbindet, entweder über den Join-Network-Abschnitt im Hotspot oder wenn es mit einer Firmware geflasht ist, bei der die Home-WiFi-Netzwerk-SSID- und Passwort-Optionen gesetzt sind.

Versetze dein Gerät in den WiFi-Update-Modus. Für TX-Module geschieht dies mit dem ExpressLRS-Lua-Script. Wähle einfach `WiFi Update` im Script und es sollte den Update-Hotspot starten. Bei Empfängern schalte den Empfänger ein und warte, bis die `AUTO_WIFI_ON_INTERVAL`-Zeit abgelaufen ist und die LED am Empfänger schnell blinkt. 

Setze deine User Defines oder Firmware-Optionen. Stelle sicher, dass du das richtige Target ausgewählt hast.

Wähle bei PlatformIO **Upload** mit dem WiFi-Target. Klicke bei dem ExpressLRS-Configurator auf **Build and Flash**. Warte, bis das Kompilieren fertig ist, und du solltest einen Abschnitt des Logs wie im Bild unten sehen:

<figure markdown>
![WiFi Update Log](../../assets/images/WifiUpdateLog.png)
</figure>

**Trenne/schalte das Gerät noch NICHT aus.** Warte bei TX-Modulen, bis das Lua-Script zu seinem Hauptbildschirm zurückkehrt, was anzeigt, dass das TX-Modul neu gestartet ist. Warte bei Empfängern, bis die LED wieder zu blinken beginnt, oder warte zur Sicherheit, bis es den WiFi-Modus wieder aktiviert.
