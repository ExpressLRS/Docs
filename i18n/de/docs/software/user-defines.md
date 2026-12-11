---
template: main.html
description: User Defines sind Firmware-Flags ähnlich den Firmware-Optionen. Du kannst diese Defines mit dem manuellen Modus im ExpressLRS-Configurator verwenden.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

Da kontinuierlich mehr Funktionen hinzukommen, ist [`./src/user_defines.txt`](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/user_defines.txt) kompliziert geworden 🤷‍♂️. Also werden wir es zerlegen! 🔨

!!! info

    Dies ist die vollständige Liste der derzeit unterstützten User Defines und hilft dir, falls du vor hast, die Firmware mit der [Toolchain](toolchain-install.md) oder im manuellen Modus im ExpressLRS-Configurator zu kompilieren.

## Einführung in die Defines {#defines-101}

- Wenn diese im Configurator-Manuellen-Modus oder in user_defines.txt verwendet werden, muss der Wert mit `-D` beginnen. Beispiel: `NO_SYNC_ON_ARM` wäre `-DNO_SYNC_ON_ARM`.
- Eine Benutzerdefinition, die mit `#` beginnt, ist "auskommentiert", d. h. nicht aktiv.

## Binding Phrase {#binding-phrase}

```
MY_BINDING_PHRASE="default ExpressLRS binding phrase"
```
!!! Important
    Dieser Schritt ist einfach aber **wichtig**. Sowohl TX als auch RX MÜSSEN die gleiche Binding Phrase haben, sonst **FUNKTIONIERT EXPRESSLRS NICHT**. Jeder, der die gleiche Binding Phrase wie du verwendet, kann dein Modell steuern, also sei einzigartig. Wähle etwas Einprägsames und beschränke dich auf alphanumerische Phasen, die dem lateinischen Alphabet entsprechen<sup>*</sup>.

Empfänger, die mit Firmware-Builds geflasht wurden, bei denen keine Binding Phrasen aktiviert sind, unterstützen und erfordern die traditionelle Binding-Methode. 📜 Für ESP/ESP32-Hardware kann dieser Wert auch über die WebUI geändert werden.

Diese Funktion kann, sollte aber nicht als Model-Match-Funktion verwendet werden (um einen einzelnen bestimmten Sender auf einen einzelnen bestimmten Empfänger zu sperren). Verwende dafür die [Model-Match-Option](model-config-match.md#model-match).

<small><sup>*</sup> Diese Phrase wird md5-gehasht und in die Binary eingebaut, die du flashen wirst.</small>

## Regulatory Domain {#regulatory-domain}

```
Regulatory_Domain_AU_915
Regulatory_Domain_EU_868
Regulatory_Domain_AU_433
Regulatory_Domain_EU_433
Regulatory_Domain_FCC_915
Regulatory_Domain_ISM_2400
```
Diese Option ist relativ einfach - aktiviere die Regulatory Domain, in der du dich befindest. `EU 868` 🇪🇺  entspricht der Frequenz, aber **ist nicht** LBT-konform 👂 . Jedes andere Band ist fast konform 👿 , aber möglicherweise nicht vollständig konform für deine Regulatory Domain.

```
TLM_REPORT_INTERVAL_MS=240LU
```
Das TX-Modul sendet die LinkStats-Telemetrie häufig an OpenTX, damit das Handset weiß, dass die Verbindung noch aktiv ist, und "Telemetrie Lost"-Warnungen reduziert. Das Senken dieses Werts kann Warnungen reduzieren, die durch Handset-Fehler bei höheren Baudraten verursacht werden. Dies betrifft nur die Verbindung vom TX-Modul zum Handset und hat nichts mit der Telemetrie-Verbindung vom Empfänger zu tun. Der Standardwert ist **240LU**. Wenn du diesen Wert änderst, hänge **LU** an deinen Millisekunden-Wert. Um z. B. eine 100ms-LinkStats-Aktualisierungsrate anzugeben, musst du es so eingeben: **100LU**.

## Ausleistungsgrenze {#output-power-limit}

````
UNLOCK_HIGHER_POWER
````
Standardmäßig ist die max. Leistung der Hardware auf das beschränkt, was sie ohne zusätzliche Kühlung sicher ausgeben kann. Einige Hardware unterstützt das Erhöhen der Leistung durch Aktivieren der folgenden Option. Prüfe die [unterstützte Hardware](../hardware/hardware-selection.md)-Seite, ob dies verfügbar ist und welche Kühlmodifikationen vorgenommen werden können. Durch das Aktivieren riskierst du dauerhafte Schäden an deiner Hardware, manchmal sogar dann, wenn du zusätzliche Kühlung hinzufügst. Zum Beispiel werden R9M-Module ohne Kühlung durchbrennen.

## Leistungsoptionen {#performance-options}

```
LOCK_ON_FIRST_CONNECTION
```
RF-Mode-Locking - Wenn der RX auf eine Verbindung wartet, durchläuft er alle verfügbaren Raten und wartet auf eine Verbindung bei jeder einzelnen. Standardmäßig geht ExpressLRS nach einer Trennung (Failsafe) wieder in diesen Modus zurück. Wenn `LOCK_ON_FIRST_CONNECTION` verwendet wird, zyklisiert ELRS nach einer Trennung nicht, sondern bleibt einfach bei der Rate, bei der die letzte Verbindung war. Dies macht den Wiederaufbau der Verbindung schnell, weil der RX immer mit der richtigen Rate lauscht. Dies ist allgemein das, was jeder möchte, aber es ist nützlich, den TX auf die niedrigste Rate schalten zu können, um mehr Reichweite zu erhalten, um eine Verbindung mit einem abgestürzten Modell wiederherzustellen, was nicht möglich ist, wenn der RX bei der vorherigen Rate gesperrt ist.

Beim Durchlaufen der Raten beginnt der RX mit der schnellsten Paketrate und arbeitet sich zur langsamsten hinunter, dann wiederholt er dies. Er wartet `PACKET_INTERVAL * PACKS_PER_HOP * HOP_COUNT * 1.1` bei jeder Rate. Beispiel: 4ms * 4 * 80 * 1.1 = 1,408s für 250Hz. Die Dauer wird 10x verlängert, wenn in dieser Zeit ein gültiges Paket empfangen wird. Selbst mit `LOCK_ON_FIRST_CONNECTION` kann die Rate geändert werden, indem die TX-Rate verbunden mit ELRS.lua geändert wird oder durch einen Power-Cycle des RX.

```
FAN_MIN_RUNTIME=30
```
Für TX-Geräte mit Lüftern hält FAN_MIN_RUNTIME den Lüfter am Laufen, auch nachdem die Leistungsstufe unter die konfigurierte Lüfterschwelle gefallen ist. Dies verhindert, dass der Lüfter alle paar Sekunden ein- und ausschaltet, wenn sich die Leistungsstufe ständig ändert. Der Standard ist 30 Sekunden, wenn nicht definiert; der Wert kann 0-254 sein. Es gibt immer eine kurze Verzögerung, bevor der Lüfter aktiviert wird, die nicht deaktiviert werden kann.

## Kompatibilitätsoptionen {#compatibility-options}

```
UART_INVERTED
```
Dies funktioniert **nur** mit `ESP32`-basierten TX (funktioniert nicht mit Modulen ohne eingebaute Inversion/Inversionslosigkeit), ermöglicht aber die Kompatibilität mit Radios, die invertiertes CRSF ausgeben, wie dem FrSky QX7, TBS Tango 2, RadioMaster TX16S. Du willst dies in den meisten Fällen aktiviert lassen. Wenn dein Radio ein T8SG V2 ist oder du Deviation-Firmware verwendest, schalte diese Einstellung aus.

```
RCVR_INVERT_TX
```
Dies funktioniert **nur** mit `ESP8266/ESP8285`-basierten RX. Invertiert den TX-Pin im Empfängercode, damit ein invertierter RX-Pad auf dem Flugcontroller verwendet werden kann (normalerweise als SBUS-Eingang oder RXI beschriftet). Invertierte CRSF-Ausgabe. RX-Pin (Telemetrie) ist nicht betroffen. Update via_BetaflightPassthrough wird nicht funktionieren, nur via_Wifi. Beachte, dass nur weil diese Beschreibung das Wort SBUS enthält, bedeutet das nicht, dass der RX SBUS ausgeben wird. Es ist immer noch ein CRSF-Protokoll, nur invertiert, daher sollte CRSF weiterhin das im Flugcontroller-Software gewählte Empfängerprotokoll sein.

```
RCVR_UART_BAUD=420000
```
Verwende eine benutzerdefinierte Baudrate am Empfänger anstelle der Standard-Baudrate 420000. Dies ist nützlich für einen KISS-v1-FC (der mit 400000 läuft) oder jede andere seltsame Baudrate, wie 115200 zur Schnittstelle zu einem Arduino.

```
USE_R9MM_R9MINI_SBUS
```
**Dies aktiviert nicht das SBUS-Protokoll**, es ändert lediglich den für die Kommunikation verwendeten Pin von diesen beiden Seitenpins (A9 und A10) zu dem am RX mit "SBUS" beschrifteten Pin, der invertiert ist. Dies ist nützlich für `F4-FCs`, die nur einen invertierten Empfänger-Eingangs-UART-RX haben. 🔼. Dies ist nur in eine Richtung, daher verlierst du auch den Telemetrie-Downlink zu deinem Radio sowie das Passthrough-Flashen. Das Aktivieren schaltet die CRSF-Protokoll-Ausgabe auf dem `S.BUS` 🚌-Pin an deinem `R9MM/R9Mini` ein. `set serialrx_inverted = ON` ist möglicherweise auch innerhalb von Betaflight 🐝 für die Kompatibilität erforderlich

## Netzwerkoptionen {#network-options}

```
AUTO_WIFI_ON_INTERVAL=30
```
⚠️ Muss definiert sein, wenn du vor hast, deinen RX über WiFi zu aktualisieren, ohne eine Taste am RX zu verwenden ⚠️ Dies schaltet das WiFi 📶 automatisch für **jedes Modul** ein, das einen `ESP8285` hat, wenn nach N Sekunden ab dem Booten keine TX-Verbindung hergestellt wurde (die 30 ist die Zeit). Dies ermöglicht das Einspielen von Firmware-Updates auf den RX, indem du dich mit seinem WiFi-Netzwerk verbindest und `http://10.0.0.1` besuchst.

```
HOME_WIFI_SSID
HOME_WIFI_PASSWORD
```

Diese Optionen legen den Home-Netzwerk-Zugriff für deine WiFi-fähige Hardware fest. Mit diesen Einstellungen werden die Geräte versuchen, sich mit deinem bestehenden WiFi-Netzwerk zu verbinden, wenn du auf "(WiFi) Update" im ExpressLRS-Lua-Script klickst (für einige TX-Module) oder automatisch nach deiner eingestellten Intervallzeit. Sobald sich die Geräte mit deinem Home WiFi verbinden, kann auf die Update-Seite von überall zugegriffen werden, von einem beliebigen Gerät im selben Netzwerk. Die WiFi-Update-Seite des TX-Moduls ist über die Adresse http://elrs_tx.local erreichbar, während die Update-Seite der Empfänger über http://elrs_rx.local erreichbar ist.

Der WiFi-Modus wird zuerst versuchen, sich mit dem angegebenen Netzwerk zu verbinden, bevor er zurückfällt und ein neues WiFi-Netzwerk erstellt. Das Home-Netzwerk kann auch von der Website aus geändert werden.

## Andere Optionen {#other-options}

```
JUST_BEEP_ONCE
MY_STARTUP_MELODY="<music string>|<bpm>|<semitone offset>" -or-
MY_STARTUP_MELODY="<rtttl string>"
```
Für TX wie den R9M legt dies fest, ob der TX nur einmal piept **oder** ein Startup-Lied abspielt. Derzeit ist er so eingestellt, dass er das Startup-Lied abspielt 🎼, aber wenn du es nicht möchtest, kommentiere dies aus, um es auszuschalten. ✖️

Verwende für all deine Anpassungsbedürfnisse `DMY_STARTUP_MELODY`, um deine eigene Startup-Melodie mit der BLHeli32- oder RTTTL-Syntax zu definieren. Für BLHeli32 sind die Parameter `music string` und `bpm` erforderlich, während `semitone offset` optional ist, um die gesamte Melodie um die definierte Anzahl von Halbtönen nach oben oder unten zu transponieren.

BLHeli32-Melodien sind zum Beispiel auf [Rox Wolfs YouTube-Kanal](https://www.youtube.com/playlist?list=PL_O0XT_1mZinetucKyuBUvkju8P7DEg-v) verfügbar, allerdings ist möglicherweise etwas Experimentieren erforderlich. :musical_note: Um deine eigene Melodie zu schreiben, sind **[dies (Notenlesen 101)](https://github.com/nseidle/AxelF_DoorBell/wiki/How-to-convert-sheet-music-into-an-Arduino-Sketch)** und **[dies (BLHeli Piano)](https://dra6n.github.io/blhelikeyboard.github.io/)** nützliche Ressourcen.

Der Build-Prozess unterstützt auch RTTTL-formatierte Klingelton-Zeichenfolgen. RTTTL-Melodien werden durch Doppelpunkte `:` getrennt und beginnen mit einer Beschreibung im Gegensatz zum BLHeli-Stil mit Pipes `|`. z. B. `Mario:d=4,o=5,b=100:32p,16e6,16e6,16p,16e6,16p,16c6,16e6,16p,16g6,8p,16p,16g`

```
DISABLE_STARTUP_BEEP
```
Deaktiviert die Piep-Sequenz beim Start des TX, aber der TX wird immer noch piepsen, wenn die CRSF-Verbindung hergestellt wird

```
DISABLE_ALL_BEEPS
```
Deaktiviert alle Buzzer-Pieptöne des TX in jedem Zustand

```
USE_TX_BACKPACK
```
Aktiviert Code zur Kommunikation mit einem angeschlossenen [ESP8266-Backpack](https://github.com/ExpressLRS/Backpack) auf dem TX-Modul sowie zugehörige Lua-Parameter. Das Device target sollte dies für Geräte, die dies eingebaut haben, automatisch aktivieren, aber es kann zu jedem Gerät hinzugefügt werden. Der TX-Backpack ermöglicht die drahtlose Integration mit VRX-Modulen und die geplante Telemetrie-Spiegelung über WiFi.

## Debug-Optionen {#debug-options}

```
DEBUG_LOG
```
Aktiviert Debug-Nachrichten, die an den TX-Backpack-UART gesendet werden, wenn verfügbar, sonst direkt aus dem Haupt-CRSF-UART (wie z. B. am Empfänger).

```
DEBUG_LOG_VERBOSE
```
Verwenden, um ausführliches Debug-Logging zu sehen (Zeugs, das spammt)

```
DEBUG_RX_SCOREBOARD
```
Gibt einen Buchstaben für jedes empfangene oder verpasste Paket aus (Empfänger-Debugging)

```
DEBUG_CRSF_NO_OUTPUT
```
Sendet keine CRSF-Nachrichten über den CRSF-UART (nur Empfänger). Verwendet, um nur Logging zu sehen und nicht mit CRSF gemischtes Logging.

```
DEBUG_RCVR_LINKSTATS
```
Gibt eine Log-Zeile für jedes Kanalpaket aus, das am RX empfangen wird: `ID,Antenna,RSSI,LQ,SNR,PWR,FHSS,TimingOffset`. Die ID wird auf der TX-Seite generiert und überschreibt CH1-CH4 und inkrementiert einmal für jedes Kanalpaket. Schreibt direkt in Serial und erfordert nicht DEBUG_LOG. Flashbeide TX und RX mit aktivierter Option, um sie zu verwenden, wenn die ID erforderlich ist.

```
DEBUG_FREQ_CORRECTION
```
Aktiviert die Meldung der RF-FreqCorrection in den SNR-LinkStatistics des Empfängers, reduziert auch die Paketrate auf Team2.4 wegen der zusätzlichen Zeit, die nötig ist, um den Paket-Header einzubeziehen / FreqCorrection zu aktivieren. Der aktuelle FreqCorrection-Wert wird in RSNR in den LinkStats-skaliert -127 bis +127 gemeldet, wobei 127 die maximal zulässige Abweichung ist. 200kHz für Team2.4, 100kHz für Team900. Dynamic Power muss OFF sein, sonst passt es sich basierend auf der in SNR gemeldeten FreqCorrection an. **Sowohl TX als auch RX müssen diese Definition aktiviert haben, sonst binden sie nicht.**

## Veraltete user_defines {#obsolete-user_defines}

Siehe [Veraltete user_defines](obsolete-defines.md)
