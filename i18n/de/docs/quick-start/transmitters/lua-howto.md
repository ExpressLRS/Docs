---
template: main.html
description: Hier ist eine einfache ExpressLRS-Lua-Script-Anleitung, die die verschiedenen Optionen erklärt.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Installieren des Lua Scripts {#installing-the-lua-script}

Lade das [ExpressLRS-Lua-Script](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/lua/elrs.lua?raw=true) herunter (du kannst einfach Rechtsklick, speichern unter machen) auf die SD-Karte deines Radios in den Ordner `Scripts/Tools`.

!!! note "ExpressLRS 4.0"
    Ab ExpressLRS 4.0 kehrt das ExpressLRS-Lua-Script wieder dazu zurück, nur `elrs.lua` zu verwenden, und ist nicht mehr an eine bestimmte Firmware-Version gebunden.

<figure markdown>
![Lua Folder](../../assets/images/LuaFolder.jpg)
</figure>

## Ausführen des Lua Scripts {#running-the-lua-script}

Greife auf das Script zu, indem du zu deinem System-Menü navigierst.

!!! note "EdgeTX 3.0 Update"
    EdgeTX 3.0 wird Änderungen daran bringen, wie Radios mit Farbbildschirm navigiert werden. Bitte siehe das EdgeTX-Benutzerhandbuch für diese Änderungen.

1. Drücke die ++"SYS"++-Taste auf deinem Radio.
    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
    - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.
2. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.
        
     So sieht es im Tools-Menü aus (S/W- und Farbbildschirme):

    <figure markdown>
    ![Lua Script B&W](../../assets/images/lua1.jpg)
    </figure>

    <figure markdown>
    ![Lua Script Colored](../../assets/images/lua2.jpg)
    </figure>

3. Drücke ++enter++, um es zu laden.

??? failure "Hänged bei `Loading...` fest (klicken/antippen zum Erweitern)"
    Gehe zurück zur [Radio-Vorbereitungsanleitung](tx-prep.md) und stelle sicher, dass das aktuelle Modell für die ExpressLRS-Nutzung konfiguriert ist.

    Setze auch deine Internal- oder External-RF-Baudrate auf einen höheren Wert, wenn das Script nach ordnungsgemäßer Konfiguration deines Modells immer noch nicht lädt. 
    
    As of 3.3.0:

    - 333Hz oder schnellere Paketraten erfordern >400K-Baudrate für externe ELRS-Module.
    - 250Hz ist die schnellste Paketrate, die du mit 400K-Baudrate auf externen Modulen verwenden kannst.
    - Am besten bleibst du bei der schnellsten Baudrate, die dein Radio bewältigen kann. Siehe die [Baudrate](tx-prep.md#serial-baud-rate)-Tabelle.

## Verstehen und Verwenden des Lua Scripts {#understanding-and-using-the-lua-script}

### Der Header {#the-header}

Die erste Zeile, "Header", zeigt dir einige Informationen über deinen ExpressLRS-Link. 

<figure markdown>
![Lua Header](../../assets/images/lua/lua-header.jpg)
</figure>

**Module Identifier**

:   Zeigt den Namen des aktuell aktiven Sender-Moduls oder Geräts.

**Packet Counter**

:   Zeigt die Anzahl der Schlechten und Guten Pakete, die das TX-Modul vom Radio empfängt. Der zweite Satz Zahlen sollte deiner gewählten Paketrate entsprechen. z. B. Wenn du deine Paketrate auf 500Hz gesetzt hast, sollte der Paket-Zähler 0/500 anzeigen, was bedeutet, dass du keine Schlechten Pakete erhältst (0 Schlechte Pakete) und nur Gute Pakete erhältst (500 Gute Pakete). Jede kleine Schwankung ist normal und geht oft wieder auf 100% Gute Pakete zurück, besonders wenn du eine Einstellung änderst und sie in den Speicher committed wird. 

:   Sollte der Indicator anfangen, Schlechte Pakete anzuzeigen, und Gute Pakete sinken, ist das keine gute Situation. Stelle sicher, dass dein Modul nicht überhitzt und es noch eine gute Verbindung zum Radio gibt. Dies ist am gefährlichsten, wenn du scharfgeschaltet (armed) bist und mehrere Kilometer/Meilen entfernt fliegst, da dies einen plötzlichen Failsafe bedeuten könnte.

**Connection Indicator**

:   Zeigt den aktuellen RC-Link-Status. Wenn es nicht mit einem Empfänger verbunden ist, wird ein Bindestrich (`-`) angezeigt; während ein `C` erscheint, wenn gebunden und verbunden.

Die `Model Mismatch`-Nachricht wird ebenfalls angezeigt, um anzuzeigen, dass du mit einem Empfänger verbunden bist, aber das auf deinem Radio gewählte Modell falsch ist. Siehe die [Model-Match](../../software/model-config-match.md)-Seite für mehr Infos über Model Matching.

<figure markdown>
![Lua Model Mismatch](../../assets/images/lua/lua-mismatch.jpg)
</figure>

Die `Armed`-Nachricht wird angezeigt, wenn du den Arming-Schalter aktiv hast (High, ~2000us). Dies soll Nutzer warnen, dass das Ändern von Parametern zu einem Desync oder einer Trennung mit einem Empfänger führen könnte, was zu einem FAILSAFE führt.

Wenn du nicht beabsichtigt hast, dass dein System scharfgeschaltet (Armed) und flugbereit ist, schalte diesen Schalter unbedingt in die disarmed-Position (Low, ~1000us). Aktualisiere deine CH5-Einstellungen auf dem Radio, damit die Ausgabe dieses Schalters korrekt ist (Low = disarmed; High = armed). Siehe [Switch-Configs](../../software/switch-config.md).

<figure markdown>
![Lua Armed](../../assets/images/lua/lua-armed.jpg)
</figure>

!!! warning WARNUNG
	Ändere keine Parameter, während du ARMED bist. Wenn ein Parameter geändert wird, geht das Modul in den Parameter-Commit-Modus und unterbricht die normale Schleife. Dies könnte auf manchen Hardware-Kombinationen zu einem Desync führen, was zu einem FAILSAFE führen würde.

### Versionszeile {#version-line}

Die Versionszeile, ganz unten im Lua Script zu finden, zeigt die Firmware-Version, die in das Gerät geflasht ist. Dies ist sowohl auf TX-Modulen als auch auf Empfängern vorhanden.

<figure markdown>
![Lua Version Color](../../assets/images/lua/lua-other.png)
</figure>

<figure markdown>
![Lua Version B&W](../../assets/images/lua/lua-version-bw.jpg)
</figure>

<figure markdown>
![Lua Version Receiver](../../assets/images/lua/lua-otherRX-gemini.png)
</figure>

Aus diesen Beispielen:

* `3.3.0` - Die numerische Versionsnummer, in der Form `Major.Minor.Patch`.
    - Siehe das [semantische Versionierungsschema](https://semver.org/) für die Ursprünge dieser Zahlen.

* `ISM2G4` - Die Regulatory Domain, die in das Gerät gesetzt ist. TX- und RX-Regulatory-Domains sollten übereinstimmen.

* `ae9df3` - Der Git-Commit-Hash für die Version oder den Branch.

### Ordnertitel {#folder-titles}

Elemente mit `>` vor dem Namen sind ein Ordner, der bei Auswahl eine weitere Ebene der Anpassung zeigt. `TX Power`, `VTX Administrator`, `Wifi Connectivity` sind Beispiele für diese Elemente.

Diese Elemente zeigen jetzt an, was für die Elemente darin gerade gesetzt ist. Ein Beispiel wäre `TX Power`, wo die aktuell gesetzte Leistung gezeigt wird, und wenn Dynamic Power aktiviert ist, wird die aktuell gesetzte Max Power gezeigt, gefolgt vom Indicator `Dyn`.

### RF-Band {#rf-band}

Diese Option ist nur für RF-Module verfügbar, die Dual-Band-Betrieb können.

Die folgenden Optionen sind verfügbar:

- X-Band

    * Gemini-X-Band (Crossband) oder GemX-Modus; gleichzeitiger Betrieb im 900MHz- und 2.4GHz-Band. Nur für Module mit Dual-LR1121-RF-Chips verfügbar, wie den Nomad, das interne GX12-GemX-Modul, Bayck-Dual-Band-Gemini-externe Module usw. Synchronisiert oder verbindet sich nur mit GemX-fähigen Empfängern wie dem XR4, DBR4, GEPRC Gemini Xrossband, Bayck Dual Band usw.

- 2.4GHz

- 900MHz

### Paketrate und Telemetrie-Ratio {#packet-rate-and-telemetry-ratio}

<figure markdown>
![Lua Color Full](../../assets/images/lua/lua-color-full.jpg)
</figure>

<figure markdown>
![Lua B&W Full](../../assets/images/lua/lua-bw-full.jpg)
</figure>

Diese werden im Lua-Script als `Packet Rate` und `Telem Ratio` angezeigt, was dir erlaubt, deine Leistungsparameter zu ändern. 

* `Packet Rate` setzt, wie schnell Datenpakete gesendet werden; höhere Raten senden Pakete häufiger und haben eine niedrigere Latenz.

	Die folgenden Optionen sind für `2.4GHz` verfügbar:

	- `50Hz, 150Hz, 250Hz & 500Hz`: LoRa-basierte Optionen. Höher bedeutet niedrigere Latenz auf Kosten der Empfindlichkeit. Ab v1.0.
	- `F500 & F1000`: Reines FLRC für niedrigste Latenz, reduzierte Reichweite im Vergleich zu LoRa, 500Hz und 1000Hz. [Details](https://github.com/ExpressLRS/ExpressLRS/pull/1277)
	- `D250 & D500`: Redundante Sende-FLRC-Modi. `D` steht für `Déjà Vu`, 250Hz und 500Hz. Höhere Latenz, reduzierter Paket-Jitter und höhere LQ. Gleiche Reichweite wie andere FLRC-Modi. [Details](https://github.com/ExpressLRS/ExpressLRS/pull/1527)
	- `100Hz Full & 333Hz Full`: LoRa-basierte 10-Bit-Full-Resolution mit 8ch/12ch/16-Schaltermodus-Optionen. [Details](https://github.com/ExpressLRS/ExpressLRS/pull/1572)
  - `K1000` :new: : K-Modi für 2.4GHz sind FSK+FEC (Forward Error Correction, auch selbstheilende Pakete genannt) und nur auf LR1121-Hardware verfügbar. K-Modi sind ihren Übertragungseigenschaften nach sehr ähnlich zu FLRC und für laute Umgebungen wie Rennveranstaltungen konzipiert. [FSK-Details](https://github.com/ExpressLRS/ExpressLRS/pull/2789) [FEC-Details](https://github.com/ExpressLRS/ExpressLRS/pull/2832)
  - `DK250 & DK500` :new: : Diese Modi bieten die gleiche Redundanz wie D-Modi, aber mit K-Modi (FSK+FEC).
	
	Die folgenden Optionen sind für `900MHz` verfügbar:

	- `25Hz, 50Hz, 100Hz & 200Hz`: LoRa-basierte Optionen. Höher bedeutet niedrigere Latenz auf Kosten der Empfindlichkeit. Ab v1.0.
	- `100Hz Full`: LoRa-basierte 10-Bit-Full-Resolution mit 8ch/12ch/16-Schaltermodus-Optionen. [Details](https://github.com/ExpressLRS/ExpressLRS/pull/1572)
  - `D50Hz`: LoRa-basierter redundanter Sende-Modus über DVDA. [Details](https://github.com/ExpressLRS/ExpressLRS/pull/2089)
  - `250Hz`: Nur für GemX-Geräte verfügbar. [Details](https://github.com/ExpressLRS/ExpressLRS/pull/2540)
  - `200Hz Full` :new: : Nur für GemX-Geräte verfügbar. [Details](https://github.com/ExpressLRS/ExpressLRS/pull/2540)
  - `K1000 Full` :new: : K-Modi für SubGHz sind FSK und nur auf LR1121-Hardware verfügbar. Dieser Modus ist für den höchsten Datendurchsatz bei Verwendung von Protokollen wie MAVLink konzipiert. [Details](https://github.com/ExpressLRS/ExpressLRS/pull/2789)

    Die folgenden Optionen sind für `GemX` verfügbar:

    - `X150Hz`:new: : Crossband-Modus, der 900MHz und 2.4GHz im Gemini-Modus kombiniert.
    - `X100Hz Full` :new: : Crossband-Modus, der 900MHz und 2.4GHz im Gemini-Modus kombiniert, Full-Resolution mit 8ch/12ch/16-Schaltermodus-Optionen

    !!! info "GemX ist ein 3.4.0-Feature"
        Gemini-Crossband (GemX) ist auf ausgewählter Hardware verfügbar und erfordert den LR1121-RF-Chip. GemX ist ein ExpressLRS-3.4.0-Feature. [Details hier.](https://github.com/ExpressLRS/ExpressLRS/pull/2540)

	Die Zahl nach der Rate in Klammern (z. B. -105dBm für 500Hz) ist die Empfindlichkeitsgrenze für die Rate, der niedrigste RSSI-dBm-Wert, bei dem Pakete noch empfangen werden. Siehe [Signal Health](../../info/signal-health.md) für mehr Informationen über die Empfindlichkeitsgrenze.

!!! warning WARNUNG
	Ändere die Paketrate niemals während des Fliegens, da dies einen **ERZWUNGENEN TRENNUNG** zwischen TX und RX **bewirkt**. 

* `Telem Ratio` setzt die Telemetrie-Ratio oder wie viel von der Paketrate zum Senden von Telemetrie verwendet wird. Die Optionen, in aufsteigender Reihenfolge der Telemetrierate, sind: `Off, 1:128, 1:64, 1:32, 1:16, 1:8, 1:4, 1:2`. Eine Telem-Ratio von 1:64 bedeutet, dass eines von jedem 64 Paketen für Telemetriedaten verwendet wird.
	- v3.0 kommt mit den Optionen `Std` und `Race`. `Std` ändert die Ratio abhängig von der Paketrate, und `Race` ist das Gleiche wie Std, deaktiviert aber Telemetrie und Sync, während du Armed bist.

	Für Informationen zur Telemetrie-Einrichtung siehe [Erster Flug: Telemetrie](../pre-1stflight.md#telemetry) und [Telemetrie-Bandbreite](../../info/telem-bandwidth.md).

### Schaltermodus {#switch-mode}

Die Schaltermodus-Einstellung steuert, wie die Kanäle AUX1-AUX8 an den Empfänger gesendet werden (die 4 Hauptkanäle sind immer 10-Bit). Die Optionen sind `Hybrid & Wide`. Der **Hybrid**-Modus ist 6x 2, 3- oder 6-Stellung + 1x 16-Stellung, und **Wide** ist 7x 64- oder 128-Stellung. Für Details über die Unterschiede siehe die [Switch-Configs](../../software/switch-config.md)-Dokumentation.

In Full-Resolution-Modi wählt der Schaltermodus-Parameter die Anzahl der zu verwendenden Kanäle. [Full-Resolution-Schaltermodi](../../software/switch-config.md#full-resolution-switch-configuration-modes) 

!!! hint "Heißer Tipp"
	Der Schaltermodus kann nur geändert werden, wenn keine Verbindung zu einem Empfänger besteht. Die obere rechte Ecke des Lua-Scripts zeigt ein `-`, wenn du nicht verbunden bist.

### Antennenmodus {#antenna-mode}

Diese Option ist nur für Gemini-fähige TX-Module verfügbar. Siehe die [Gemini-Seite](../../software/gemini.md) für mehr Details.

Available Options:

- `Gemini`

    * Sendet gleichzeitig auf zwei TX-Antennen auf verschiedenen Frequenzen, 40MHz auseinander (für 2.4GHz) oder ~10MHz auseinander (für 900MHz).

- `Ant 1/Ant 2`

    * Sendet nur auf einer Antenne.

- `Switch`

    * Wechselt zwischen den zwei Antennen. Siehe [PR 2002](https://github.com/ExpressLRS/ExpressLRS/pull/2002) für mehr Details.

!!! warning WARNUNG
	Wenn du einen Gemini-TX mit einem Nicht-Gemini-Empfänger verwendest, solltest du den TX im Switch- oder Single-Antenna-(Ant1/Ant2)-Modus setzen.

    Der Grund ist, dass der Empfänger das Signal nur vom TX erhält, mit dem er synchronisiert ist; der andere TX wird sinnlos Signale auf der anderen Frequenz aussenden und sowohl die Noise-Floor als auch den Stromverbrauch erhöhen.

    Ab ExpressLRS 4.0:
    
    - X-Band- oder X-Modi (X150 oder X100 Full Res) sperren dies auf `Gemini`, da in diesen Modi beide RF-Pfade verwendet werden.
    - Wenn ein gebundener/verbundener/synchronisierter Empfänger nicht fähig ist, den Gemini-Modus zu nutzen (Single-Antenna- oder Antenna-Diversity-Empfänger), wird der Antennenmodus auf `Switch` gesetzt.

### Link-Modus {#link-mode}

In 3.5.0 eingeführt, ändert `Link Mode` das Hauptprotokoll und die Funktion des TX-Moduls.

* `Normal` - Dies ist die Standardkonfiguration. Das TX-Modul sendet einfach die Befehle vom Radio-Handset und empfängt Telemetrie vom Empfänger und sendet sie an das Handset. 

* `MAVLink` - Diese Option aktiviert native MAVLink-Telemetrie-Downlink und Funksteuerung-Uplink und macht das TX-Modul und Radio-Handset zu einem Vermittler zwischen einer GCS und einem MAVLink-fähigen Fahrzeug. Siehe die [MAVLink](../../software/mavlink.md)-Seite für mehr Details.

### Model Match {#model-match}

ExpressLRS unterstützt mehrere Konfigurationsprofile, und das Konfigurationsprofil wird ausgewählt, indem du die "Receiver ID"-Eigenschaft im Model Setup -> Internal/External RF -> Receiver (Nummer) des Radio-Handsets setzt.

<figure markdown>
![Model Config](../../assets/images/modelcfg.jpg)
</figure>

Model Match wird verwendet, um zu verhindern, dass versehentlich das falsche Modell im Handset ausgewählt wird und mit einem unerwarteten Handset oder einer unerwarteten ELRS-Konfiguration geflogen wird. Dies auf `On` zu setzen, während ein Empfänger verbunden ist, bewirkt, dass dieser Empfänger sich nur mit der aktuellen Receiver ID verbindet. `Off` zu setzen erlaubt eine Verbindung mit jedem gebundenen Empfänger (einschließlich jener, die eine Bind-Phrase verwenden). Beide Seiten der Verbindung müssen sich über ihre Model-Match-Einstellung einig sein. Für eine detaillierte Erklärung, wie dies Verbindungen einschränkt, siehe [Model Match](../../software/model-config-match.md).

Die Receiver ID des aktiven Modells wird nach dem Optionswert angezeigt.

### TX-Leistung {#tx-power}

<figure markdown>
![Power Settings Color](../../assets/images/lua/pwrrm.png)
</figure>

<figure markdown>
![Power Settings BW](../../assets/images/lua/power-bw.png)
</figure>

Der Ordner `TX Power` ist, wo du die Sendeleistungs-Einstellungen deines TX-Moduls ändern kannst. Drücke einmal ++enter++, um auf die Einstellungen zuzugreifen, und drücke die ++"RTN"++-Taste, um zurück zur vorherigen Seite zu gehen.

* `Max Power` setzt die maximale Leistungsstufe, auf der dein TX senden wird. Das Auswählen einer Leistungsstufe höher oder niedriger, als dein TX unterstützt, kehrt zur nächstgelegenen unterstützten Stufe zurück. Die Optionen sind `10, 25, 50, 100, 250, 500, 1000 & 2000` mW. Wenn Dynamic Power auf `Off` gesetzt ist, ist dies die Leistungsstufe, die dein TX immer verwendet. 

* `Dynamic` aktiviert die Dynamic-Power-Funktion. `Off` bedeutet, dass der TX jederzeit mit Max Power senden wird. `Dyn` bedeutet, dass der TX die Leistung dynamisch _senkt_, um Energie zu sparen, wenn maximale Leistung nicht benötigt wird. Die Optionen `AUX9, AUX10, AUX11, AUX12` zeigen an, dass der TX von Max-Power zu Dynamic-Power geändert werden kann, indem die Position eines Schalters geändert wird, wobei Schalter HIGH (>1500us) = dynamic power und Schalter LOW (<1500us) = max power ist. Für mehr Informationen bietet [Dynamic Transmit Power](../../software/dynamic-transmit-power.md) einen tieferen Einblick in den Algorithmus und die Verwendung.

* `Fan Thresh` setzt die Leistungsstufe, auf der der Lüfter aktiviert werden soll, z. B. wenn auf 100mW gesetzt, dann sollte der Lüfter hochdrehen, wenn du `Max Power` auf 100mW setzt, während `Dynamic` auf OFF ist, nach einer kurzen Verzögerung. Der Lüfter wird noch eine Weile weiterlaufen, auch nachdem die Leistungsstufe unter die Schwelle gefallen ist. Nicht alle Module haben einen Lüfter-Header, der von der Einstellung profitiert. Standard-Lüfterschwelle ist 250mW.

### VTX Administrator {#vtx-administrator}

<figure markdown>
![VTX Settings](../../assets/images/lua/vtxrm.png)
</figure>

<figure markdown>
![VTX Settings BW](../../assets/images/lua/vtx-bw.png)
</figure>

VTX Administrator erlaubt dir, deine VTX-Einstellungen direkt von deinem Radio aus zu ändern und diese VTX-Einstellungen auf jeden Empfänger anzuwenden, mit dem du dich verbindest. Die VTX-Einstellungen werden jedes Mal gesendet, wenn eine neue Verbindung hergestellt wird, oder wenn `[Send VTX]` gedrückt wird.

!!! hint "Heißer Tipp"
    VTX Administrator sendet die aktuellen VTX-Einstellungen an den Flugcontroller, wann immer das TX-Modul eine Verbindung zum RX erkennt. Das bedeutet, dass sie nach Telemetrie-Verlust/Wiederherstellung erneut gesendet werden. Wenn du also eine andere Methode verwendet hast, um die VTX-Leistungsstufe zu ändern (d. h. OSD), wird diese überschrieben, wenn du im Flug Telemetrie verlierst/wiedererlangst.

* `Band` setzt das VTX-Band, die Optionen sind `Off, A, B, E, F, R & L`, die standardmäßigen analogen FPV-Bänder. `Off` bedeutet, dass VTX Administrator keine VTX-Einstellungen anpasst.

* `Channel` setzt den VTX-Kanal, die Optionen sind `1, 2, 3, 4, 5, 6, 7 & 8`, was die standardmäßigen Kanäle in den obigen Bändern sind.

* `Pwr Lvl` setzt die VTX-Leistung nach Index, die Optionen sind `-, 1, 2, 3, 4, 5, 6, 7, & 8`, was die Leistungsstufen sind, die dein VTX kann. Siehe deine VTX-Tabellen-Einstellungen auf dem Flugcontroller für die genauen Leistungsstufen. Zum Beispiel kann ein VTX 1 = 25mW, 2 = 100mW, 3 = 200mW, 4 = 500mW haben.

* `Pitmode` Die Optionen sind `On & Off`, die es dir erlauben, schnell in oder aus den Pit-Modus zu wechseln

* Das Drücken der Schaltfläche `[Send VTX]` sendet schließlich die konfigurierten Einstellungen an den Empfänger und weiter an den VTX. Diese Einstellungen werden auch jedes Mal gesendet, wenn eine Verbindung hergestellt wird.

### WiFi-Konnektivität {#wifi-connectivity}

<figure markdown>
![WiFi Connectivity Settings](../../assets/images/lua/wifirm.png)
</figure>

<figure markdown>
![WiFi Connectivity Settings BW](../../assets/images/lua/wifi-bw.png)
</figure>

Dieser Abschnitt enthält alle WiFi-bezogenen Funktionen.

* `Enable WiFi` aktiviert den WiFi-Modus des TX-Moduls für das Update über WiFi (wenn das TX-Modul WiFi-Fähigkeiten hat). Besuche [diese Seite](../../software/updating/wifi-updating.md) für Anweisungen, wie der Aktualisierungsprozess funktioniert.

* `Enable RX WiFi` versetzt den gebundenen und verbundenen Empfänger in den WiFi-Modus, um das Update über WiFi zu erleichtern (wenn der Empfänger WiFi-Fähigkeiten hat).

* `Enable Backpack WiFi` versetzt den TX-Backpack in den WiFi-Modus (nur für TX-Module verfügbar, mit angeschlossenen und auf die neue [Backpack](https://github.com/ExpressLRS/Backpack)-Firmware aktualisierten Backpacks).

* `Enable VRX WiFi` versetzt den VRX-[Backpack](https://github.com/ExpressLRS/Backpack), der gebunden und mit dem Bord-TX-Backpack verbunden ist, in den WiFi-Modus, um das Update über WiFi zu erleichtern.

### Backpack-Optionen {#backpack-options}

Die Parameter in diesem Ordner erlauben dir, die Backpack-bezogenen Parameter zu ändern.

<figure markdown>
![Backpack Color](../../assets/images/lua/backpack-color.png)
</figure>

<figure markdown>
![Backpack B&W](../../assets/images/lua/backpack-bw.png)
</figure>

* `Backpack` - Schaltet die Backpack-Funktion ein oder aus.
* `DVR Rec` - Legt fest, welcher Aux-Kanal und welche Kanalposition die DVR-Aufnahme auf der Brille auslöst. Nur möglich auf FPV-Brillen mit VRX-Backpack-Integration.
* `DVR Srt Delay` - Wie schnell soll die DVR-Aufnahme bei Aktivierung des Aux-Schalters starten?
* `DVR Stp Delay` - Wie schnell soll die DVR-Aufnahme bei Deaktivierung des Aux-Schalters stoppen?
* `HT Enable` - Schaltet Headtracking ein oder aus. Nur auf einigen FPV-Brillen mit VRX-Backpack-Integration verfügbar.
* `HT Start Channel` - Startkanal, an den Head-Tracking-Positionen gesendet werden.
* `Telemetry` - Erlaubt dem Backpack, die Telemetrie-Frames über ESPNOW zu senden. Siehe [Backpack-Telemetrie](../../software/backpack-telemetry.md)
* `Version` - Die Backpack-Firmware-Version, die in den TX-Backpack geflasht ist.

Für mehr Informationen siehe die [Backpack-Anleitung](../../hardware/backpack/esp-backpack.md).

### Bind {#bind}

!!! info "Hinweis!"
    Dieser Befehl funktioniert nur auf Empfängern, die sich bereits im `Bind Mode` befinden (angezeigt durch ein zwei-blitzendes-LED-Muster). Empfänger (mit Version 3.3.2 und früher), die mit einer Binding-Phrase geflasht oder gesetzt wurden, GEHEN NICHT in diesen Bind Mode, und daher wird dieser Befehl nichts tun.

    Geräte mit der gleichen Binding-Phrase und kompatiblen Firmware-Versionen sollten beim Hochfahren automatisch synchronisieren/binden.

<figure markdown>
![Binding](../../assets/images/lua/bindrm.png)
</figure>

<figure markdown>
![Binding BW](./../../assets/images/lua/bind-bw.png)
</figure>

Das Drücken der Schaltfläche `[Bind]` aktiviert den Binding-Modus für traditionelles Binding. Dies tut für Nutzer, die eine Bind-Phrase konfiguriert haben, nichts und wird nicht benötigt. Für mehr Informationen siehe diese Seite über [Binding](../binding.md).

### BLE Joystick (nur ESP32-TX) {#ble-joystick-esp32-txes-only}

<figure markdown>
![BLE Joystick](../../assets/images/lua/blerm.png)
</figure>

<figure markdown>
![BLE Joystick BW](../../assets/images/lua/blejoystick-bw.png)
</figure>

Das Drücken der Auswahl `[BLE Joystick]` aktiviert den BluetoothLE-Joystick-Modus, der eine Verbindung zu Simulatoren über das Bluetooth deines Computers erlaubt. Starte neu oder wechsle die Modelle, um diesen Modus zu verlassen.

## Andere Geräte {#other-devices}

Der Ordner Andere Geräte, falls vorhanden, erlaubt das Ändern der Konfiguration anderer verbundener Geräte, wie des aktuellen Empfängers. Er wird auch verwendet, um zu den TX-Modul-Optionen zurückzukehren.

<figure markdown>
![Other Devices](../../assets/images/lua/lua-other.png)
</figure>

<figure markdown>
![Other Devices](../../assets/images/lua/lua-otherRX.png)
</figure>

## Empfänger-Optionen {#receiver-options}

<figure markdown>
![Receiver Single](../../assets/images/lua/lua-otherRX-single.png)
</figure>

Wenn der verbundene Empfänger ein PWM-Empfänger ist, hast du auch Optionen, um Output Mapping und Failsafe-Position zu setzen. Das Drücken der `Output Mapping`-Steuerung öffnet das Output-Mapping-Untermenü.

<figure markdown>
![Receiver Diversity](../../assets/images/lua/lua-otherRX-diversity.png)
</figure>

<figure markdown>
![Output Mapping](../../assets/images/lua/lua-otherRX-mapping.png)
</figure>

Die Steuerungen hier sind ähnlich zu dem, was du auf dem Connections-Tab in der [Web-UI](../webui.md#connections-tab) siehst. Also,

* `Output Ch` - wählt den tatsächlichen PWM-Kanal, den du verwaltest. Wenn du diesen Wert änderst, werden die anderen Eingänge in die aktuellen Werte geändert, die für diesen Kanal im Empfänger konfiguriert sind, und du kannst sie anzeigen oder ändern.
* `Input Ch` - wählt, welcher Übertragungskanal an den gewählten Ausgang weitergeleitet wird. Wenn du zum Beispiel herkömmliches Channel-5-ARM verwendest, aber die Nutzung von PWM-Output 5 nicht verlieren willst, kannst du Eingangskanal 6 auf Ausgangskanal 5 mappen.
* `Output Mode` - wählt die Ausgangsbildrate. 50Hz ist Standard, aber einige Servos erlauben 100Hz oder andere Werte. Du kannst auch andere Protokolle wählen, wie Serial (wenn der Empfänger Serial-Out auf diesem Kanal unterstützt), DSHOT usw.
* `Invert` - wählt, ob der Ausgang invertiert werden soll.

Das Drücken der Schaltfläche `[Set Failsafe Pos]` öffnet das Failsafe-Einstellungsmenü. Dies erlaubt dir, die Positionen zu setzen, in die sich die PWM-Kanäle bewegen, wenn der Empfänger das Signal verliert. Beachte, dass du - anders als in der Web-UI - die Failsafe-Werte nur auf die aktuellen Kanalpositionen setzen kannst.

<figure markdown>
![Failsafe](../../assets/images/lua/lua-otherRX-failsafe.png)
</figure>

Wenn du eine Version von ExpressLRS vor 4.0 verwendest, siehst du auch ein `Rx Mode`-Feld, das dir erlaubt, den Diversity-Modus des Empfängers zu wählen. In 4.0 wird dies zwischen Sender-Modul und Empfänger ausgehandelt, daher fehlt das Feld.

<figure markdown>
![Receiver Gemini](../../assets/images/lua/lua-otherRX-gemini.png)
</figure>

### Protokoll {#protocol}

Die `Protocol`-Einstellung steuert die Ausgabe des verbundenen Empfängers. Die folgenden Optionen sind verfügbar:

* `CRSF` - Die reguläre CRSF-Protokoll-Ausgabe. Empfohlen für die meisten Anwendungen.
* `Inverted CRSF` - Das invertierte CRSF-Protokoll zur Verwendung in Flugcontrollern, die keine anderen UARTs verfügbar haben und die einzige Option ist, den TX-Pin des Empfängers an einen SBUS-Pad anzuschließen (Inverted RX). Dies ist die alte `Invert TX Pin`-Option.
* `SBUS` - Lässt den Empfänger ein SBUS-Signal ausgeben zur Verwendung mit Geräten, die das CRSF-Protokoll nicht unterstützen, wie Stabilizer, Heli-Controller usw.
* `Inverted SBUS` - Wie oben, aber invertiert.
* `SUMD` - Lässt den Empfänger ein Graupner-HoTT-SUMD-Signal ausgeben zur Verwendung mit Geräten, die das CRSF-Protokoll nicht unterstützen, wie Stabilizer, Heli-Controller usw.
* `DJI RS2 Pro` - Hauptsächlich für die RS2-Pro-Gimbals verwendet
* `DisplayPort` - Zur Steuerung (hauptsächlich) von DJI-Air-Einheiten, um sie aus dem Low-Power-Modus zu holen. Neu in ExpressLRS 4.0.
* `HoTT Telemetry` - Erlaubt die Verwendung von Graupner-HoTT-aktivierten Telemetriesensoren (Graupner und Drittanbieter)
* `MAVLINK` - In ExpressLRS 3.5.0 eingeführt, erlaubt es dem Empfänger, natives MAVLink an einen Flugcontroller auszugeben. Siehe die [MAVLink](../../software/mavlink.md)-Seite für mehr Details.

Für mehr Informationen siehe [Empfänger-Serielle-Protokolle](../../software/serial-protocols.md)

### Protokoll 2 {#protocol-2}

Die `Protocol 2`-Einstellung ist nur für ESP32-basierte Empfänger verfügbar. Dies umfasst die True-Diversity-Empfänger wie RP4TD, Super D, Super P und EP Dual. Diese Empfänger haben einen zweiten UART, der für denselben Zweck wie der Haupt-UART verwendet werden kann. Beachte, dass nicht alle ESP32-basierten Empfänger die zusätzlichen UART-Pads oder Pins für einfache Verwendung freigelegt haben.

Es hat die gleichen Optionen wie die obige Einstellung mit diesen zusätzlichen:

* `Tramp` - Wenn du einen VTX direkt über die VTX-Admin-Funktion des ExpressLRS-Lua-Scripts mit dem Tramp-Protokoll steuern willst.
* `SmartAudio` - Wenn du einen VTX direkt über die VTX-Admin-Funktion des ExpressLRS-Lua-Scripts mit dem SmartAudio-Protokoll steuern willst.
* `Off` - Setze, wenn der auxiliary UART nicht verwendet wird.

Diese Einstellung ist ab ExpressLRS 3.5.0 verfügbar. Siehe [PR 2605](https://github.com/ExpressLRS/ExpressLRS/pull/2605) für mehr Details.

### SBUS-Failsafe {#sbus-failsafe}

`SBUS Failsafe` wird verwendet, um das Verhalten eines Empfängers zu setzen, der das SBUS-Protokoll für die Ausgabe verwendet. Die folgenden Optionen sind verfügbar:

* `No Pulses` - Wenn ein Failsafe auftritt, stellt der Empfänger das Senden von Nachrichten ein.
* `Last Pos` - Wenn ein Failsafe auftritt, wird der Empfänger die letzten Kanalpositionen, die er empfangen hat, zusammen mit dem Failsafe-Bit weiter senden.

### Antennenmodus {#antenna-mode_1}

Die `Antenna Mode`-Einstellung ist nur für Empfänger mit Antenna Diversity verfügbar. Diese Optionen sind verfügbar:

* `Diversity` - Beide Antennen sind aktiv. Der Empfänger wechselt zur Antenne mit dem besseren RSSI.
* `Ant1/Ant2` - Nur eine Antenne ist aktiviert (sowohl für den RC-Command-Empfang als auch das Senden von Telemetrie).

### Empfänger-Modus {#receiver-mode}

Die `Receiver Mode`-Einstellung ist nur für True-Diversity-Empfänger verfügbar. Diese Optionen sind verfügbar:

* `Gemini` - Empfang auf zwei RX-Antennen gleichzeitig auf verschiedenen Frequenzen, 40MHz auseinander (für 2.4GHz) oder ~10MHz auseinander (für 900MHz). Am besten verwendet, wenn du ein Gemini-fähiges TX-Modul hast.
* `Diversity` - Beide Antennen sind aktiv. Der Empfänger wechselt zur Antenne mit dem besseren RSSI.

In ExpressLRS 4.x wurde diese Option entfernt und der Antennenmodus des Empfängers wird während des Syncs durch die Einstellung des TX-Moduls und die Fähigkeiten des Empfängers verwaltet.

### Tlm-Leistung {#tlm-power}

Die `Telemetry Power`-Einstellung wird verwendet, um die Telemetrie-Sendeleistung des Empfängers anzupassen. Diese Option ist nur auf Empfängern mit einem Leistung Verstärker verfügbar.

Die `MatchTX`-Einstellung ändert die Telemetrie-Ausgangsleistung automatisch, um dem anzupassen, was der Sender als verwendet meldet. Im MatchTX-Modus bootet der Empfänger mit der Standard-Ausgangsleistung (meistens maximale Leistung), bis eine Leistungsaktualisierung vom Sender empfangen wird, was nur im Wide-Schaltermodus oder einem FullRes-Modus verfügbar ist.

### Init-Rate {#init-rate}

In ExpressLRS 3.4 entfernt, siehe [Init Rate](../../info/init-rate.md). Die `Initialization Rate`-Einstellung steuert die Paketrate, mit der der Empfänger zu prüfen beginnt, ob das Sync-Paket ankommt. Beim Booten lauscht der Empfänger auf das Sync-Paket, beginnend mit dem schnellsten RF-Modus oder Paketrate, bis zur langsamsten, und zyklisiert dann, bis er endlich synchronisiert und bindet. Diese Parameter näher an oder gleich der Paketrate zu setzen, die du für das TX-Modul gesetzt hast, erlaubt dem Empfänger, much schneller zu binden oder zu verbinden.

### Team Race {#team-race}

Team Racing erlaubt die Auswahl zwischen mehreren verbundenen Modellen und failsafet alle nicht gewählten Modelle. Siehe [Team Racing](../../software/teamracing.md)

* `Channel` (Standard CH11 / AUX7) TeamRace-Kanal - Der Kanal, der am Empfänger geprüft wird, um das aktuell gewählte Modell zu bestimmen. Hat keine Wirkung, wenn die TeamRace-Position auf Disabled gesetzt ist.
* `Position` (Standard Disabled) TeamRace-Position - Welche Position des TeamRace-Kanals dieses Modell aktiviert. 6-Stellung-Schalter werden unterstützt (1-6) sowie Low/Mid/High zur Verwendung eines 2- oder 3-Stellung-Schalters.

### Loan Model/Return Model {#loan-modelreturn-model}

Diese Befehle erlauben dem Nutzer, das Modell zu leihen/zurückzugeben. Für mehr Informationen siehe die [Loan-Model](../../software/loan-model.md)-Anleitung.

Dies ist veraltet und wurde in ExpressLRS 3.4.0 zugunsten der neuen Binding-Prozeduren entfernt. Siehe die [Binding](../binding.md)-Seite für Details oder den Abschnitt **Bind Storage** unten.

### Output Mapping {#output-mapping}

<figure markdown>
![Receiver Gemini](../../assets/images/lua/lua-otherRX-pwm.png)
</figure>

Dieser Ordner ist nur für PWM-Empfänger verfügbar. Dies erlaubt Nutzern, Optionen für jeden der Ausgangspins ihrer PWM-Empfänger zu setzen.

* `Output Ch` - Wähle den Kanal oder Pin im PWM-Empfänger, für den Einstellungen geändert werden sollen.
* `Input Ch` - Wähle, welcher Kanal in deinem Radio-Mix seine Ausgabe an den Empfänger-PWM-Kanal sendet.
* `Output Mode` - Wähle die Commanderate für den Ausgangspin. Am besten setzt du dies auf die Update-Rate des Servos oder Geräts.
* `Invert` - Setze diese Option auf On oder Off, um die Richtung für den Ausgangskanal umzuschalten.

Für mehr Informationen siehe die [PWM-Empfänger](../../hardware/pwm-receivers.md)-Seite.

### Bind-Speicher {#bind-storage}

* `Persistent` - Binding-Informationen bleiben über Power-Cycles hinweg erhalten. 
* `Volatile` - Binding-Informationen werden nach einem Power-Cycle vergessen.

Diese Option ist ab ExpressLRS 3.4.0 verfügbar. Siehe die Details [hier](https://github.com/ExpressLRS/ExpressLRS/pull/2542).

* `Returnable` - In ExpressLRS 3.5.0 eingeführt. Es wird verwendet, um Modellen zu erlauben, sicher von einer Flotte geliehen zu werden, wenn sie OTA entbunden werden. Eine Binding-Phrase muss gesetzt sein, damit dies richtig funktioniert. Siehe [PR 2744](https://github.com/ExpressLRS/ExpressLRS/pull/2744) für Details.

### Bind-Modus-Befehl eingeben {#enter-bind-mode-command}

Dies versetzt den Empfänger in den Bind Mode. Es funktioniert, auch wenn der Empfänger bereits mit einer Binding-Phrase geflasht oder bereits traditionell gebunden ist.

Dieser Befehl ist ab ExpressLRS 3.4.0 verfügbar. Siehe die Details [hier](https://github.com/ExpressLRS/ExpressLRS/pull/2542).

### Model ID {#model-id}

Diese Zeige zeigt die aktuell gesetzte Model ID für den Empfänger, wenn Model Matching aktiviert ist. Diese Zahl sollte mit der Receiver ID übereinstimmen, die mit dem aktuell aktiven Modell auf dem Radio-Handset gesetzt ist, andernfalls gibt es einen Model Mismatch! Siehe [Model Match](../../software/model-config-match.md) für mehr Details.

## Empfehlungen {#recommendations}

* Für Rennen, wo maximale Leistung ein Muss ist, sind die `500Hz`-Modi oder schneller, mit dem `Race`-Telemetriemodus, ideal. Der `Hybrid`-Schaltermodus ist hier auch gut.

* Für Freestyle und allgemeines Alltagsfliegen kannst du die `250Hz`-Modi oder schneller mit dem `Std`-Telemetriemodus verwenden. Der Schaltermodus ist hier nicht so wichtig. Wähle, was für deine Flugmodus-Einstellungen angemessen ist.

* Für Fixed Wings empfehlen wir die Verwendung von `100Hz Full Res`, zusammen mit entweder `Std` oder deiner Wahl der Telemetrie-Ratio. Der Schaltermodus hängt stark davon ab, wie viele Full-Resolution-Kanäle du vor hast zu verwenden.

* Für Long-Range-Anwendungen siehe die [Long-Range-Rekorde](../../info/long-range.md)-Seite und probiere die Einstellungen, die die Piloten zur Erzielung der Reichweite verwendet haben. Es ist nicht garantiert, dass du die gleiche Reichweite erzielst, da mehrere Faktoren wie RF-Noise in deiner Gegend, dein Standort und deine Position und die Antennenausrichtung an deinem Flugzeug und Sender-Modulen eine Rolle spielen. Beachte lokale Gesetze und Vorschriften.

## Troubleshooting des Lua Scripts {#troubleshooting-the-lua-script}

### <span class="custom-heading" data-id="1">Das ExpressLRS-Lua-Script hängt bei `Loading...`</span> {#expresslrs-lua-script-is-stuck-at-loading}

??? Note "Das ExpressLRS-Lua-Script hängt bei `Loading...`"
    Gehe zurück zur [Radio-Setup-Anleitung](tx-prep.md) und stelle sicher, dass dein Radio für ExpressLRS vorbereitet ist. Prüfe, dass das ExpressLRS-TX-Modul aktiviert ist - sonst kann das Script nicht geladen werden.

    Außerdem stelle sicher, dass dein Modul mit v3.0-Firmware geflasht wurde. V3-Lua für V3.0-geflashte Module, V2-Lua für v2.x-geflashte Module (einschließlich einiger Module frisch ab Werk).

    Für neu erworbene ExpressLRS-Module ist das Flashen über USB die empfohlene Update-Methode.

### <span class="custom-heading" data-id="2">Ich kann den Schaltermodus nicht ändern!</span> {#i-cannot-change-the-switch-mode}

??? Note "Ich kann den Schaltermodus nicht ändern!"
    Das Wechseln der Schaltermodi erfordert, dass das TX-Modul und der Empfänger nicht miteinander verbunden sind (kein C in der oberen rechten Ecke des Lua Scripts). Schalte zuerst den Empfänger aus, ändere den Schaltermodus im Lua-Script und schalte dann den Empfänger ein. Der Schaltermodus sollte dann angewendet werden.

### <span class="custom-heading" data-id="3">Ich kann meine Paketrate nicht auf F1000 ändern!</span> {#i-cannot-change-my-packet-rate-to-f1000}

??? Note "Ich kann meine Paketrate nicht auf F1000 ändern!"
    F1000 erfordert höhere Baudraten als 400K. Aktualisiere zuerst deine Baudrate-Einstellung entweder im Model-Setup-Menü oder im System-Menü -> Hardware, starte dein Radio neu, um sicherzustellen, dass die Baudrate-Einstellung angewendet wurde, und ändere dann die Paketrate.

    Beachte, dass nicht jedes Handset fähig ist, höhere Baudraten als 400K zu bewältigen. Siehe die [Radio-Setup-Anleitung](tx-prep.md) für die Details.

### <span class="custom-heading" data-id="4">Ich kann nicht zu Full-Resolution-Raten wechseln!</span> {#i-cannot-change-to-full-resolution-rates}

??? Note "Ich kann nicht zu Full-Resolution-Raten wechseln!"
    Da Full-Resolution-Raten einen völlig anderen Schaltermodus erfordern, musst du zuerst den Empfänger und das TX-Modul voneinander trennen, so wie du es tun würdest, um Schaltermodi zu ändern. Schalte den Empfänger aus, ändere die Paketrate in die Full-Resolution-Modi, wähle dein Schaltermodus-Schema und schalte dann den Empfänger oder das Flugzeug ein.

### <span class="custom-heading" data-id="5">VTX Admin funktioniert nicht, aber ich kann VTX-Kanäle über das OSD-Menü ändern.</span> {#vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu}

??? Note "VTX Admin funktioniert nicht, aber ich kann VTX-Kanäle über das OSD-Menü ändern."
    Da VTX Admin von MSP abhängt, das dann von Telemetrie abhängt, stelle sicher, dass du Telemetrie in deiner FC-Konfiguration aktiviert hast und dass du mehr als 10 Telemetrie-Sensoren auf deinem Radio erhältst (Model Setup -> Telemetrie-Seite; Lösche und Discover New, um die Sensorliste zu aktualisieren.)
    Außerdem stelle sicher, dass Telem Ratio nicht Off ist.

### <span class="custom-heading" data-id="6">Es ist kein C in der oberen rechten Ecke, und ich erhalte keine Telemetrie in meinem Radio!</span> {#there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio}

??? Note "Es ist kein C in der oberen rechten Ecke, und ich erhalte keine Telemetrie in meinem Radio!"

    Stelle sicher, dass Telem Ratio nicht auf `Off` gesetzt ist.
    Setze es auf `Std` oder einen anderen Wert außer `Off`.

### <span class="custom-heading" data-id="7">Auf v1.x kann ich auf dem Lua 2W wählen, aber ich kann das nicht mehr. Worum geht's?</span> {#on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives}

??? Note "Auf v1.x kann ich auf dem Lua 2W wählen, aber ich kann das nicht mehr. Worum geht's?"
    Dies bedeutet, dass dein Modul nicht so hoch oder so niedrig gehen kann. Die Leistungsstufen, die du im neuen Lua-Script wählen kannst, basieren auf den Leistungsstufen, die dein Modul unterstützt.
    Dies gilt auch für andere Optionen wie `Enable Backpack WiFi` oder `BLE Joystick`. Wenn dein Modul keine dieser Funktionen unterstützt, wird sie im Lua-Script nicht angezeigt.

<script src="../../../assets/javascripts/admonition-enhancement.js"></script>
