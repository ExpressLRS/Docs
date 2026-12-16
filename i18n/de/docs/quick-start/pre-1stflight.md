---
template: main.html
description: Was ist der Bench-Test? Wie man Aux1 für Arming einstellt? RSSI dBm und Link-Qualität im OSD? Einrichten der ExpressLRS-Telemetrie? Du bist am richtigen Ort!
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Vor deinem ersten ExpressLRS-Flug möchtest du vielleicht ein paar Anpassungen an deinem Setup vornehmen, um eine angenehme und problemfreie ExpressLRS-Erfahrung sicherzustellen!

## Modi {#modes}

Standardmäßig verwendet ExpressLRS begrenzte Bits für AUX-Schalter (1 Bit für AUX1 und 3-4 Bits für andere AUX-Kanäle), was auf den AUX-Kanälen zu Betaflight/INAV sehr grobe Auflösungen von bis zu 8 oder 16 Positionen ergibt. In den meisten Fällen ist das genug (besonders bei einem Multirotor), aber wenn du eine feinere Auflösung brauchst, erweitert das Aktivieren der **Wide**-Schaltermodus-Option die Auflösung von AUX2-AUX8 auf bis zu 128 Positionen. Für mehr Informationen lies die [Schaltermodus-Seite](../software/switch-config.md).

Eine wichtige Sache, die du im Kopf behalten solltest, ist, dass Aux1 als dein Arming-Schalter verwendet werden sollte, mit LOW (~1000us) als `disarmed` und HIGH (~2000us) als `armed`. AUX1 ist der niedriglatente Schalter, der mit jedem Paket gesendet wird, und unterstützt nur ein/aus-Betrieb (2-Stellung). ExpressLRS verwendet AUX1, um zu bestimmen, ob dein Modell scharfgeschaltet ist, und dies ist die zuverlässigste Möglichkeit, deinem Modell zu sagen, dass es disarmschen soll. Wenn dein Arming-Schalter in einem anderen Aux-Kanal liegt, können mehrere Pakete vergehen, bis dieser Schalter übertragen wird, und es gibt keine Garantie, dass der Empfänger dieses Paket erhält.

!!! warning WARNUNG 
    Stelle bitte sicher, dass sich dein **ARM-Modus auf dem AUX1-Kanal befindet und der armed-Zustand auf ~2000 gesetzt ist.**

<figure markdown>
![Modes](../assets/images/Modes.jpg)
</figure>

## RSSI und Link-Qualität {#rssi-and-link-quality}

Um RSSI und Link-Qualität im OSD angezeigt zu bekommen, setze sowohl **RSSI Channel** als auch **RSSI_ADC** auf {==Disabled==}. Beide Einstellungen findest du im Receiver-Tab.

<figure markdown>
![Conf Tab](../assets/images/ConfigurationTab.png)
</figure>

<figure markdown>
![INAV Config](../assets/images/FC-rxconfig-INAV.png)
</figure>

Benutze im OSD-Tab die Elemente **Link Quality** und **RSSI dBm value** (nicht "RSSI Value"). INAV hat dies in den Abschnitt `CRSF RX Statistics` gelegt.

<figure markdown>
![OSD](../assets/images/OSD.jpg)
</figure>

Wenn du die RSSI-dBm-Warnung aktivieren willst, musst du die Alarmstufe mit `set osd_rssi_dbm_alarm = -100` in der CLI ändern. Ein sinnvoller Wert ist 5-10 höher als die Empfindlichkeit, die in der ELRS.lua für die Paketrate angezeigt wird (z. B. 250Hz=-108, also -103 bis -98 für den Alarm).

Ebenso kannst du, wenn du die LQ-Alarmstufe ändern willst, den CLI-Befehl `set osd_link_quality_alarm = x` mit `x` als deiner LQ-Alarmstufe verwenden. `60` ist ein guter Startwert.

Wenn du DJI-Brillen V1 oder V2 verwendest (ungerootet/unmodded), musst du "RSSI Value" als OSD-Element verwenden. Du musst dich also zwischen LQ oder RSSI entscheiden, indem du AUX11 (LQ) oder AUX12 (RSSI) als RSSI Channel auf dem Receiver-Tab auswählst (siehe Bilder oben).

Für Digital-FPV-Systeme mit "Canvas Mode" oder vollständiger nativer OSD-Unterstützung über MSP DisplayPort (Walksnail Avatar, HDZero, DJI O3) kannst du die Konfiguration wie jedes analoge FPV-Setup behandeln. Du musst RSSI Channel also NICHT setzen (lass ihn auf disabled). 

Mehr Informationen über Signal-Metriken findest du in diesem großartigen [Artikel über Signalqualität](../info/signal-health.md).

## Bench-Test {#bench-test}

<figure markdown>
![ExpressLRS Bench Test](../assets/images/BenchTest.jpg)
<figcaption>ExpressLRS-Bench-Test</figcaption>
</figure>

Oben ist ein Bench-Test gezeigt, um zu bestimmen, ob du ein gutes Signal von deinem Radio erhältst. Dies soll dir Informationen darüber geben, ob du deine Antennen (insbesondere die Super 8 des R9) prüfen solltest oder ob du insgesamt gute Hardware hast. 

- Setze dein ExpressLRS-Modul mit dem Lua-Script auf die niedrigste Leistungsstufe. Die Paketrate ist hier nicht so wichtig.
- Platziere dein Radio 1m (3ft) von deinem Empfänger entfernt und schalte ihn ein. Stelle sicher, dass die Antennen von Empfänger und TX-Modul gleich ausgerichtet sind. (Du möchtestvielleicht deine VTX/Air Unit vorübergehend trennen, die VTX in den Pit-Modus versetzen oder einen Lüfter darauf richten).
- Notiere mit deinem OSD oder der Telemetrie-Seite deines Radios die RSSI-dBm- oder die 1RSS-Telemetriedaten.

Auf der 900MHz-Hardware ist ein Wert von -20dBm oder ähnliches ein gutes Zeichen, dass deine Hardware in Ordnung ist. Auf der 2.4GHz-Hardware sollten etwa -40dBm bis -25dBm gut sein. Wenn du niedrigere Zahlen als diese erhältst (näher an 0 ist höher und besser), gibt es ein paar Dinge, die du prüfen könntest:

- Die Antenne des ExpressLRS-Moduls könnte locker sein. Bei einigen 3D-gedruckten Modulen-Gehäusen kann es an der Stelle, wo das RP-SMA/SMA-Ende des Pigtails angebracht wird, zu dick gedruckt sein; wenn ja, ziehe die Mutter am RP-SMA/SMA fester an, um der Antenne mehr Platz zum Festziehen zu geben.
- Der Antennen-Pigtail könnte beschädigt sein oder nicht richtig mit der Hauptplatine des Moduls verbunden sein.
- Erwarte bei Empfängern mit SMD-Antennen niedrigere Werte als bei solchen mit Drahtantennen. Wenn der Empfänger mit der SMD-Antenne Schrumpfschlauch hat, in einer Whoop-Kabine eingeschlossen, von Carbon-Teilen umgeben oder in einem Flugzeug/Fixed-Wing vergraben ist, erwarte etwas mehr Dämpfung des Signals.
- Die Super-8-Antenne von FrSky, mit der die meisten R9M kamen, ist notorisch dafür bekannt, fehlerhaft zu sein oder schon nach ein paar Wochen Nutzung zu degradiern. Ersetze sie oder löte als vorübergehende Lösung rund um die Stelle, an der die Coax-Abschirmung und der RP-SMA zusammentreffen. Ein weiterer Ausfallpunkt ist die Verbindung der Coax zu den aktiven Elementen selbst. Sie würde in Ordnung aussehen, aber durch das Verdrehen der Antenne könnte die Verbindung unterbrochen sein.

<figure markdown>
![NotSuper8](../assets/images/super8notsuper.jpg)
</figure>

<figure markdown>
![Auf jeden Fall keine Super8](../assets/images/super8notsuper2.jpg)
<figcaption>Häufige Fehlerquellen der Super8-Antenne</figcaption>
</figure>

- Prüfe, ob deine Empfänger keine fehlenden Komponenten haben, wie den RF-Filter (in der Nähe der Antenne oder UFL zu finden). Prüfe auch, ob die SMD-Antenne nicht gebrochen oder beschädigt ist und richtig angelötet ist.

<figure markdown>
![Fehlender Filter](../assets/images/missingfilter.png)
</figure>

- Die meisten DIY-Module erfordern, dass der 0-Ohm-Widerstand auf dem E28 von der PCB-Antennenseite zur UFL-Seite bewegt wird. Eine Lötzbrücke funktioniert ebenfalls gut, aber stelle sicher, dass sie auf den richtigen Pads ist.
- Tausche die Antennen am Empfänger und/oder am TX-Modul aus; die meisten ExpressLRS-Empfänger-Antennen verwenden IPEX-1/UFL-Stecker und solange die Frequenzabstimmung der Antenne für die Frequenz, in der du fliegst, passt, sollte sie funktionieren. Du kannst auch alte 2.4GHz-Wifi-Router-Antennen für deine 2.4GHz-Module verwenden, aber vermeide duale Antennen. Stelle außerdem sicher, dass der Stecker an der Antenne der passende ist (RP-SMA auf R9-Modulen; SMA auf den meisten handelsüblichen ExpressLRS-Modulen)

## RC-Link-Preset (NUR BETAFLIGHT) {#rc-link-preset-betaflight-only}
Für Flugcontroller, die auf Betaflight basieren, gibt es "RC-Link-Presets", die Feedforward-Glättung und zugehörige Link-Einstellungen basierend auf deiner Paketrate und deinem Anwendungsfall konfigurieren.

!!! Warning
    Ohne Link-Preset oder mit dem falschen für deine Paketrate kann es zu unerwünschtem Rauschen und Jitter im Feedforward kommen, was die Sollwertverfolgung und damit die Flugeigenschaften beeinflussen kann.

Um das richtige "RC-Link-Preset" zu installieren, folge diesen Schritten im **Betaflight-Configurator**:

1. Wähle den **Preset**-Tab
1. Wähle im Preset-Tab **Save Backup** und speichere ein Backup an einem sicheren Ort, bevor du ein Preset anwendest.
1. Suche nach "ExpressLRS" und wähle das Link-Preset, das deiner [Paketrate](transmitters/lua-howto.md#packet-rate-and-telemetry-ratio) entspricht. Wenn keine direkte Übereinstimmung verfügbar ist, wähle das nächstgelegene Preset unter deiner Paketrate.

    ![Presets Home](../assets/images/preset_home.png)

1. Lies die Optionen durch, indem du die Dropdown-Liste auswählst. HINWEIS: Diese sind alle optional; wenn keine davon auf deine Umstände zutrifft, ist es OK, alles nicht anzukreuzen.

1. Wähle "Pick", um das Preset vorzubereiten:

    ![Presets Pick](../assets/images/preset_pick.png)
    
1. Wähle **Save and Reboot**, um das Preset anzuwenden:

    ![Presets Save](../assets/images/preset_save.png)

## Blackbox {#blackbox}

Blackbox ist praktisch, um die Leistung des RF-Links für einen Flug zu bewerten. Setze deine BB in den Debug-Modus `RC_SMOOTHING_RATE`, der die Rate erfasst, mit der Betaflight RC-Pakete vom RX empfängt.

## Telemetrie {#telemetry}

Der RX überträgt eine Teilmenge der Telemetrie, die er vom Flugcontroller empfängt. Das Deaktivieren bestimmter Nachrichten funktioniert nur, wenn die Flugcontroller-Firmware es unterstützt. Für Betaflight ist dies mit den telemetry_disabled_*-CLI-Einstellungen möglich:

```
# Disable Attitude telemetry item
set telemetry_disabled_pitch = ON
set telemetry_disabled_roll = ON
set telemetry_disabled_heading = ON
# Disable Battery telemetry item
set telemetry_disabled_voltage = ON
set telemetry_disabled_current = ON
set telemetry_disabled_fuel = ON
# Disable GPS telemetry item
set telemetry_disabled_altitude = ON
set telemetry_disabled_lat_long = ON
set telemetry_disabled_ground_speed = ON
set telemetry_disabled_heading = ON
# Disable Flight Mode telemetry item (BF >4.2.9)
set telemetry_disabled_mode = ON 
```

Da Telemetrie-Nachrichten mit niedriger Priorität gesendet werden, kann es eine Weile dauern, bis die Daten übertragen werden. Die Telemetrierate im Lua-Settings-Script steuert, wie oft eine Telemetrie-Nachricht gesendet werden soll. Eine Ratio von 1:2 bedeutet also, dass jede zweite Nachricht eine Telemetrie-Nachricht ist, sodass die Telemetriedaten sehr schnell übertragen werden. Eine Ratio von 1:64 bedeutet, dass nur eine von 64 Nachrichten eine Telemetrie-Nachricht ist und die Übertragung deshalb viel langsamer stattfindet.

Die Update-Rate beeinflusst auch die Übertragungsgeschwindigkeit. 50 Hz ist langsamer als 200 Hz. Wähle also, wenn du eine schnelle Telemetrie-Aktualisierungsrate brauchst, eine hohe Update-Rate und eine Ratio, die Telemetrie-Nachrichten begünstigt, z. B. 200 Hz und 1:16 funktioniert normalerweise gut. Für detaillierte Informationen zur Telemetrie-Bandbreite bei verschiedenen Raten und Ratios siehe [diese Seite zur Telemetrie-Bandbreite](../info/telem-bandwidth.md).

Um die Telemetrie-Einrichtung abzuschließen, öffne die Telemetrie-Seite auf deinem Sender und wähle "Discover new sensors" und warte, bis sich die Liste füllt. 

!!! hint "*-Anzeige"
    Beachte, dass für jede Zeile ein *-Zeichen ist. Dieser Stern zeigt an, dass dieser Telemetrie-Sensor gerade aktualisiert wurde.  

!!! hint "[ ]-Anzeige"
    Wenn du eine Zeile siehst, die sich nicht ändert, und der Name der Zeile in eckigen Klammern steht, bedeutet das, dass dieser Sensor seit einiger Zeit nicht aktualisiert wurde.

Die ersten Werte (einschließlich RSSI und Link-Qualität) sollten immer aktualisiert werden (flimmernde Sterne). Wenn dies nicht mehrfach pro Sekunde geschieht, gibt der Sender eine "Telemetrie-Warnung" aus. Verwende zur Verhinderung dieser Warnung die Einstellung TLM_REPORT_INTERVAL_MS.

Es sollte so aussehen (und wenn nicht, ist etwas mit deinem Setup falsch):

<figure markdown>
![Aktualisierungsgeschwindigkeit der Link-Daten](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/link.gif)
</figure>

Die verbleibenden Werte werden mit einer anderen Rate aktualisiert (abhängig von Update-Rate und Telemetrie-Ratio). Wenn du also 50 Hz und 1:64 verwendest, geschieht dies langsam, und die Aktualisierung dauert mehrere Sekunden pro Sensor:

<figure markdown>
![Langsame Aktualisierungsrate](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/slow.gif)
</figure>

Wenn du 200Hz und 1:2 Tlm-Ratio verwendest, werden die Sterne nicht einmal blinken, weil die Aktualisierung so schnell geschieht:

<figure markdown>
![Schnelle Aktualisierungsrate](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/fast.gif)
</figure>

## MSP {#msp}

Um Betaflight von deinem Sender aus zu konfigurieren, ist es möglich, die Betaflight-Lua-Scripts zu verwenden. Wenn du Probleme hast, stelle sicher, dass du das neueste [Betaflight-Nightly-Lua](https://github.com/betaflight/betaflight-tx-lua-scripts-nightlies/releases) ausführst. 
Dies erfordert, dass die Telemetrie-Funktion für RX+TX aktiviert ist. Wenn die Telemetrie-Seite deines Radios keine regelmäßigen Aktualisierungen für alle Sensoren zeigt, wird das LUA-Script nicht funktionieren.

Um eine reaktionsfreudige UI zu bekommen, konfiguriere ExpressLRS für schnelle Datenübertragung. Verwende etwas wie `200Hz/500Hz` mit `1:2`-Tlm-Ratio und einer seriellen Baudrate von mindestens `400000`. Der initiale VTX-Tabellen-Download braucht einige Zeit - ist aber danach gecacht. 

Wenn du eine "retrying"-Nachricht beim Speichern von Änderungen erhältst, bedeutet das, dass das Lua-Script die Antwort nicht schnell genug erhalten hat. Aber die Änderung geht normalerweise trotzdem durch, versuche also, die Seite neu zu laden, um zu prüfen, ob die Änderung gespeichert wurde. Mit den empfohlenen Einstellungen geschieht dies nicht, aber mit langsameren Einstellungen könnte es passieren.

## MAVLINK {#mavlink}

Siehe die [MAVLink](../software/mavlink.md)-Setup-Anleitung für mehr Infos.

**Fertig. Los fliegen!**
