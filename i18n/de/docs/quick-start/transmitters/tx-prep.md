---
template: main.html
description: Bereite dein Radio-Handset mit dieser Einrichtungsanleitung für ExpressLRS vor.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Externe ExpressLRS-Module {#external-expresslrs-modules}

Stecke oder befestige dein externes ExpressLRS-Sender-Modul in die Radio-Modulbay und stelle sicher, dass keine Pins verbogen oder fehlen. Externe ExpressLRS-Module brauchen drei (3) Pins, um zu arbeiten: VCC/VBAT, GND und S.Port/Data/Signal.

<figure markdown>
![Pinout des Micro-External-Bays](../../assets/images/pinout-extmicro.jpg)
<figcaption>Pinout des Micro-External-Bays</figcaption>
</figure>

<figure markdown>
![Pinout des Nano-External-Bays](../../assets/images/pinout-extnano.jpg)
<figcaption>Pinout des Nano-External-Bays</figcaption>
</figure>

## Interne ExpressLRS-Module {#internal-expresslrs-modules}

Stelle sicher, dass du ein internes ExpressLRS-Modul an deinem nagelneuen Radio hast. Die folgenden Handsets gibt es sowohl in ELRS- (ExpressLRS-) als auch in 4-in-1-Varianten; manche kommen mit einer dritten (CC2500). Nur die ELRS-Variante funktioniert mit ExpressLRS. Die anderen funktionieren nicht, da sie eine andere, mit ExpressLRS inkompatible Hardware haben.

- RadioMaster TX16S Mark II (ELRS, 4-in-1 CC2500) - Die ExpressLRS-Variante hat einen ELRS-Aufkleber auf der Box.
- RadioMaster TX12 Mark II (ELRS, 4-in-1, CC2500) - Die ExpressLRS-Variante hat einen ELRS-Aufkleber auf der Box und einen blauen ELRS-Aufkleber in der JR-Modulbay.
- RadioMaster Zorro (ELRS, 4-in-1, CC2500) - Die ExpressLRS-Variante hat einen ELRS-Aufkleber auf der Box.
- RadioMaster Boxer (ELRS, 4-in-1, CC2500) - Die ExpressLRS-Variante hat einen ELRS-Aufkleber auf der Box und einen blauen ELRS-Aufkleber in der Batterybay.
- RadioMaster Pocket (ELRS, CC2500) - Die ExpressLRS-Variante hat einen ELRS-Aufkleber auf der Box und einen blauen ELRS-Aufkleber im Inneren des Radios.
- RadioMaster MT12 (ELRS, 4-in-1) - Die ExpressLRS-Variante hat einen ELRS-Aufkleber auf der Box und einen blauen ELRS-Aufkleber in der Batterybay.
- Jumper T-Lite V2 (ELRS, 4-in-1, CC2500) 
- Jumper T-Pro V1/V2 (ELRS, 4-in-1)
- BetaFPV Lite Radio 3 Pro (ELRS, CC2500) - Ein Aufkleber mit dem Barcode an der Unterseite der Box sollte dir sagen, ob es eine ELRS- oder die CC2500-Variante ist.

<figure markdown>
![Interne ELRS-Kennzeichnung](../../assets/images/ELRS-variant-Box.jpg)
<figcaption>Beispiel-Aufkleber auf RadioMaster-Handset/Radios</figcaption>
</figure>

FlySky bietet ebenfalls jetzt Handsets mit einem ExpressLRS-kompatiblen internen Modul wie dem PA01 an. Frühe Chargen des Radios kommen mit AFHDS3-Firmware und können über FlySkins [Online-Tool](https://firmwareswitcher.flyskytech.com/en) unter dem RF-Firmware-Tab oder einfach durch Flashen über den ExpressLRS-Configurator oder Webflasher zu ExpressLRS konvertiert werden.

## Radio-Betriebssystem {#radio-operating-system}

ExpressLRS **benötigt** CRSFShot oder Mixer Sync, um volle Unterstützung für hohe Paketraten sicherzustellen. Du solltest [OpenTX 2.3.12](https://www.open-tx.org/2021/06/14/opentx-2.3.12) oder neuer oder [EdgeTX 2.4.0](https://github.com/EdgeTX/edgetx/releases/tag/v2.4.0) oder neuer haben; Diese Versionen haben volle CRSFShot/Mixer-Sync-Unterstützung.

!!! note "EdgeTX 3.0 Update"
    EdgeTX 3.0 wird Änderungen daran bringen, wie Radios mit Farbbildschirm navigiert werden. Bitte siehe das EdgeTX-Benutzerhandbuch für diese Änderungen.

Um deine Radio-Betriebssystem-Version zu bestimmen, lade die Versions-Seite aus dem System-Menü deines Radios:

1. Drücke die ++"SYS"++-Taste.
    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
    - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.
2. Drücke die ++"PAGE"++-Taste, bis du die Versions-Seite erreichst.

<figure markdown>
![System-Taste](../../assets/images/SystemKey.jpg)
<figcaption>System-Taste; Kurzes Drücken, um auf das System-Menü zuzugreifen</figcaption>
</figure>

<figure markdown>
![Menü-Taste](../../assets/images/MenuKey.jpg)
<figcaption>Menü-Taste; Lange gedrückt halten, um auf das System-Menü zuzugreifen</figcaption>
</figure>

Wenn du eine ältere Version hast, aktualisiere bitte zuerst dein Radio OS auf mindestens die genannten Versionen. Siehe deine Radio-Betriebssystem-Aktualisierungsprozedur, wenn du nicht weißt, wie.

ExpressLRS empfiehlt [EdgeTX](https://github.com/EdgeTX/edgetx/releases) für das beste Erlebnis und die beste Kompatibilität dringend. EdgeTX hat Optionen eingeführt, von denen alte und neue Radio-Handsets profitieren, wie One Bit Sample Mode (hauptsächlich für alte FrSky-Radios wie den X9D und den QX7) und Mega Bauds (Baudraten höher als 400K).

??? Tip "Einfachste EdgeTX-Aktualisierungsprozedur (klicken/antippen zum Erweitern)"
    1. Besuche http://buddy.edgetx.org/.
    2. Wähle die EdgeTX-Version und das Radio-Modell, das du aktualisieren willst, aus der Spalte auf der linken Seite.
    3. Klicke auf die ++"Download .bin"++-Schaltfläche am unteren Rand der Seite.
    4. Speichere die Firmware-Datei auf der SD-Karte deines Radios, im Ordner `Firmware`.
    5. Starte das Radio in den DFU-/Bootloader-Modus neu.
        - Beginne damit, dein Radio auszuschalten.
        - Halte die zwei horizontalen Trim-Schalter gedrückt und drücke dann die Power-Taste. Der Bildschirm sollte aufleuchten. Lasse die Tasten frei.
        - Einige Radios haben eine andere Prozedur, wie das BetaFPV Lite Radio 3 Pro. Siehe das Handbuch für die Schritte, um es in diesen DFU-/Bootloader-Modus zu bringen.
    6. Select `Write Firmware`.
    7. Navigiere zu der EdgeTX-Firmware-Datei, die du gerade heruntergeladen hast.
    8. Folge den Anweisungen auf dem Bildschirm.
    9. Sobald das Schreiben abgeschlossen ist, starte das Radio neu.
    10. Prüfe die Versions-Seite des Radios, um zu verifizieren, dass du die Version hast, die du brauchst.

Prüfe [diese Seite](https://manual.edgetx.org/installing-and-updating-edgetx) für die EdgeTX-Installationsanweisungen, wenn du von OpenTX kommst oder von einer früheren EdgeTX-Version aktualisierst.

## Radio-Einstellungen {#radio-settings}

### Serielle Baudrate {#serial-baud-rate}

Die Baudrate ist die Geschwindigkeit, mit der (in diesem Fall) das Sender-Modul und das Radio-Handset kommunizieren. Sie wird in Bits pro Sekunde gemessen. Gängige Baudraten sind 115200bps (manchmal als 115K angezeigt) und 400000bps (manchmal als 400K angezeigt).

Eine schnellere oder höhere Baudrate bedeutet, dass Modul und Radio viel schneller kommunizieren können, was die End-to-End-Latenz des Systems weiter senkt. Nicht alle Radio-Handsets oder Sender-Module sind jedoch in der Lage, höhere Baudraten zu bewältigen, da dies stark von der Hardware abhängt.

Abhängig von der Firmware, die auf deinem Radio-Handset läuft, kannst du die Baudrate-Einstellung ändern, um sie besser an dein Setup anzupassen. 

So gelangst du zur Baudrate-Einstellung auf deinem Radio:

=== "EdgeTX, Internal Module"

    1. Drücke die ++"SYS"++-Taste. 
        - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
        - Im Benutzerhandbuch deines Radios steht, wie du zum System-Menü gelangst.
    2. Drücke die ++"PAGE"++-Taste, bis du zur Hardware-Seite gelangst.
    3. Scrolle nach unten, bis du die `Baudrate`-Einstellung erreichst.
    4. Drücke die ++enter++-Taste.
    5. Benutze das Scrollrad, um die `Baudrate` zu ändern und die auszuwählen, die du verwenden willst.
    6. Drücke einmal die ++enter++-Taste, um die Änderungen anzuwenden.
    7. Starte das Radio neu (schalte es AUS, dann wieder EIN).

    <figure markdown>
    ![Baudrate](../../assets/images/txprep-clr-hardware.jpg)
    <figcaption>Baudrate-Einstellung auf EdgeTX für interne ExpressLRS-Module</figcaption>
    </figure>

=== "EdgeTX, External Module"

    1. Drücke die ++"MDL"++-Taste. 
        - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste kurz drücken, um auf das Modell-Menü zuzugreifen.
        - Im Benutzerhandbuch deines Radios steht, wie du zum Modell-Menü gelangst.
    2. Drücke die ++"PAGE"++-Taste, bis du zur Modell-Setup-Seite gelangst. Bei Radios mit Farbbildschirm sollte dies nicht nötig sein.
    3. Scrolle nach unten, bis du die External-RF-Einstellungen erreichst.
    4. Wähle die `Baudrate`-Einstellung.
    5. Drücke die ++enter++-Taste.
    6. Benutze das Scrollrad, um die `Baudrate` zu ändern und die auszuwählen, die du verwenden willst.
    7. Drücke einmal die ++enter++-Taste, um die Änderungen anzuwenden.
    8. Starte das Radio neu (schalte es AUS, dann wieder EIN).

    <figure markdown>
    ![ExternalRF Farbe](../../assets/images/txprep-clr-externalRF.jpg)
    <figcaption>Baudrate-Einstellung auf EdgeTX für externe ExpressLRS-Module</figcaption>
    </figure>

=== "OpenTX"

    1. Drücke die ++"SYS"++-Taste. 
        - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
        - Im Benutzerhandbuch deines Radios steht, wie du zum System-Menü gelangst.
    2. Drücke die ++"PAGE"++-Taste, bis du zur Hardware-Seite gelangst.
    3. Scrolle nach unten, bis du die `Baudrate`-Einstellung erreichst.
        - Wenn du diese Einstellung nicht siehst, bedeutet das, dass dein Radio das Ändern der Baudrate in dieser Firmware nicht unterstützt und bei 400000 gesperrt ist.
    4. Drücke die ++enter++-Taste.
    5. Benutze das Scrollrad, um die `Baudrate` zu ändern und die auszuwählen, die du verwenden willst.
    6. Drücke einmal die ++enter++-Taste, um die Änderungen anzuwenden.
    7. Starte das Radio neu (schalte es AUS, dann wieder EIN).

    <figure markdown>
    ![Baudrate](https://fpvfrenzy.com/wp-content/uploads/2017/11/baud-rate.jpg)
    <figcaption>Baudrate-Einstellung auf älteren Radios</figcaption>
    </figure>

<hr />

#### Empfohlene Baudraten {#recommended-baud-rates}

Die minimal erforderliche Baudrate hängt von der höchsten Paketrate ab, die du ausführen willst. Die Baudrate sollte gesetzt sein auf:

- 400K (400000bps): für Paketraten von 250Hz und niedriger. Diese Einstellung sollte auf den meisten Radios und TX-Modulen funktionieren.
- 921k (921000bps): für Paketraten von 500Hz und niedriger.
- 1.87M (1870000bps): für Paketraten F1000 und niedriger.

Es gibt jedoch einige Ausnahmen:

- Der FrSky Taranis QX7 ACCST, Horus X12S und Horus X10S können die 400K-Baudrate nicht zuverlässig ausführen ohne den [Crossfire-Mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/).

- Der FrSky Taranis X9D hat sich als zickig erwiesen, sogar mit der Standard-400K-Baudrate, und wird von der One-Bit-Sample-Mode-Einstellung und einem Hardware-Mod profitieren. Siehe [Troubleshooting des X9D](../../hardware/x9d-troubleshooting.md) für mehr Details.

Auf anderen Radios kannst du die Baudrate höher als 400K setzen, aber es hängt stark davon ab, welches TX-Modul du damit verwenden wirst.

#### Maximal nutzbare Baudraten {#max-usable-baud-rates}

| Internes TX-Modul | Max. Baudrate | Hinweise |
| ---- | ---- | ---- |
| RadioMaster TX16S | 5.25M | |
| RadioMaster Zorro | 5.25M | |
| RadioMaster Boxer | 5.25M | |
| RadioMaster Pocket | 5.25M | |
| RadioMaster MT12 | 5.25M | |
| RadioMaster TX12 | 5.25M | |
| RadioMaster GX12 | 5.25M | Extern bei 1.87M |
| RadioMaster TX15 | 5.25M | |
| RadioMaster TX16MK3 | 5.25M | |
| Jumper T-Lite V2 | 1.87M | Durch Handset begrenzt |
| Jumper T-Pro | 1.87M | Durch Handset begrenzt |
| Jumper T20 | 1.87M | Durch Handset begrenzt |
| Jumper T14 | 5.25M | |
| Jumper T15/Pro | 5.25M | |
| Jumper T12 Max | 5.25M | |
| BetaFPV Lite Radio 3 Pro | 1.87M | Durch Handset begrenzt |
| HelloRadio V16/R | 5.25M | |
| HelloRadio V14 | 5.25M | |
| HelloRadio V12 | 5.25M | |
| FlySky PA01 | 5.25M | |

| Externes TX-Modul | Max. Baudrate | Hinweise |
| ---- | ---- | ---- |
| Happymodel ES24TX (inc. slim, nano, etc) | 3.75M | |
| Happymodel ES24TX Pro/Slim Pro | 3.75M | |
| Happymodel ES900TX | 3.75M | |
| BetaFPV Micro & Nano (V1 & V2) | 3.75M| |
| BetaFPV SuperG | 3.75M | |
| RadioMaster Ranger (Micro & Nano included) | 3.75M | |
| RadioMaster Bandit (Micro & Nano included) | 3.75M | |
| RadioMaster Nomad | 3.75M | |
| Axisflying Thor | 3.75M | |
| EMAX Aeris OLED & Nano | 3.75M | |
| GEPRC LinkFlow | 3.75M | |
| BAYCK Dual-Band Gemini Micro & Nano | 3.75M | |
| BAYCK Dual-Band Nano | 3.75M | |
| Runcam Sirius | 3.75M | |
| NamimnoRC Flash/Voyager OLED | 3.75M | |
| Vantac Lite | 1.87M | |
| Jumper Aion Nano | 1.87M | |
| iFlight Command 8 | 3.75M | Verdrahtet als externes Modul |
| HGLRC Hermes | 3.75M | |
| HGLRC T ONE OLED | 3.75M | |
| Happymodel ES915/868TX | 1.87M | STM-basiert; Ab ELRS 4.0 nicht mehr unterstützt |
| NamimnoRC Flash/Voyager (no OLED) | 3.75M | STM-basiert; Ab ELRS 4.0 nicht mehr unterstützt |
| FrSky R9M/R9M Lite/R9M Lite Pro | 1.87M | STM-basiert; Ab ELRS 4.0 nicht mehr unterstützt |
| FrSky R9M 2018 (non-ACCESS) | 115K | [Resistor-Mod](../../hardware/inverter-mod.md) für 400K; <br />STM-basiert; Ab ELRS 4.0 nicht mehr unterstützt |
| QuadKopters JR & Slim | 3.75M | STM-basiert; Ab ELRS 4.0 nicht mehr unterstützt |
| SIYI FM30 | 1.87M | STM-basiert; Ab ELRS 4.0 nicht mehr unterstützt |
| ImmersionRC GHOST | 1.87M | STM-basiert; Ab ELRS 4.0 nicht mehr unterstützt |

!!! note Hinweis
    Die max. Baudrate für externe Module wird immer noch von den Fähigkeiten des Radio-Handsets abhängen. 

    Wie oben erwähnt, benötigen ältere Radios wie der QX7 und X9D(+) Hardware-Mods und Software-Tweaks, wie den One-Bit-Sampling-Modus, um bei höheren Baudraten zuverlässig zu arbeiten. Wir empfehlen, auf diesen Radios nicht höher als 400K zu gehen. Setze sie höher auf eigenes Risiko.

    F4-basierte EdgeTX-Radios werden auf 3.75M-Baudraten für externe Module begrenzt. Neuere H7-basierte EdgeTX-Radios können auf 5.25M für externe Module gesetzt werden, aber wir empfehlen 3.75M zu verwenden, wenn du nicht weißt, welche MCU dein Radio verwendet.

??? question "Mein TX-Modul ist nicht in dieser Liste! (klicken/antippen zum Erweitern)"
    Nimm es nicht krumm. Das bedeutet nur, dass die Maintainer mit den Updates spät sind. Neuere veröffentlichte TX-Module sind alle ESP-basiert. Wenn dein TX-Modul WiFi- oder Bluetooth-Konnektivität hat, dann sind sie ESP-basiert und sollten daher fähig sein, 3.75M-Baudrate zu bewältigen (je nach Handset).

### ADC-Filter {#adc-filter}

Der ADC-Filter ist in OpenTX standardmäßig aktiviert und ist dafür bekannt, Probleme mit RC-Command-Daten zu verursachen. Dies kann zu \"zackigen\" RC-Command-Antworten in Blackbox-Logs führen, verursacht durch aufeinanderfolgende RC-Pakete, die den gleichen Command-Wert haben (die vom ADC-Filter \"geglättet\" wurden). Wir empfehlen, den ADC-Filter in [OpenTX/EdgeTX](https://www.youtube.com/watch?v=ESr2H_EZ89Q) für Anwendungen mit einem Flugcontroller, der die Kanaldaten glätten oder filtern kann (wie Betaflight usw.), auszuschalten.

Um diese Einstellung zu prüfen und zu ändern, folge diesen Schritten:

1. Drücke die ++"SYS"++-Taste.
    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
    - Im Benutzerhandbuch deines Radios steht, wie du zum System-Menü gelangst.
2. Drücke die ++"PAGE"++-Taste, bis du zur Hardware-Seite gelangst.
3. Scrolle nach unten, bis du die `ADC Filter`-Einstellung erreichst.
4. Drücke die ++enter++-Taste, um sie ein- oder auszuschalten.

??? info "EdgeTX 2.7.0 (und neuer) Modelleinstellungen (klicken/antippen zum Erweitern)"

    Mit EdgeTX 2.7 oder neuer kannst du dies pro Modell setzen (Global, On, Off), da dies bei Fixed-Wing-Modellen mit PWM-Empfängern, die an langsamere Servos angeschlossen sind, hilfreich ist.

    1. Drücke die ++"MDL"++-Taste.
        - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste kurz drücken, um auf das Modell-Menü zuzugreifen.
        - Im Benutzerhandbuch deines Radios steht, wie du zum Modell-Menü gelangst.
    2. Drücke die ++"PAGE"++-Taste, bis du zur Modell-Setup-Seite gelangst. Bei Radios mit Farbbildschirm sollte dies nicht nötig sein.
    3. Scrolle nach unten, bis du die `ADC Filter`-Einstellung erreichst.
    4. Drücke einmal die ++enter++-Taste.
    5. Benutze das Scrollrad, um zwischen Global (verwendet die Einstellung von der Hardware-Seite im System-Menü), On oder Off zu wählen.
    6. Drücke noch einmal die ++enter++-Taste, um sie zu setzen.

!!! note "PWM-Empfänger"
    Du **MUSST** `ADC Filter` auf Modellen aktivieren, die du mit ExpressLRS-PWM-Empfängern (oder beliebigen PWM-Empfängern) verwendest, um zu helfen, Jitter von den Kanalausgängen zu lindern.

## Modell-Setup {#model-setup}

### RF-Protokoll {#rf-protocol}

!!! Note
    Wenn du ein externes ExpressLRS-Modul verwendest, stelle sicher, dass das Internal-RF-Modul **AUS** ist.

    Wenn dein Radio ein internes ExpressLRS-Modul hat und du es anstelle eines externen Moduls verwenden willst, setze dann das External-RF-Modul auf **OFF** und setze dann das Internal-RF-Modul auf das Protokoll **CRSF**.

ExpressLRS verwendet das CRSF-Serielle-Protokoll, um zwischen dem Sender und dem TX-Modul zu kommunizieren. Folge der folgenden Prozedur, um es auf dem aktuell gewählten Modell einzurichten:

=== "External ExpressLRS Modules"

    1. Drücke die ++"MDL"++-Taste.
        - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste kurz drücken, um auf das Modell-Menü zuzugreifen.
        - Im Benutzerhandbuch deines Radios steht, wie du zum Modell-Menü gelangst.
    2. Drücke die ++"PAGE"++-Taste, bis du zur Modell-Setup-Seite gelangst. Bei Radios mit Farbbildschirm sollte dies nicht nötig sein.
    3. Scrolle nach unten, bis du die Internal-RF-Einstellungen erreichst. Setze dies auf `Off`.
    3. Scrolle nach unten, bis du die External-RF-Einstellungen erreichst.
    4. Setze den Mode auf `CRSF`.
        - Du kannst die Baudrate-Einstellung an dieser Stelle auch ändern.
    5. (Optional) Setze die Receiver-ID auf eine eindeutige Nummer.
    6. Drücke die ++"RTN"++-Taste oder verlasse das Modell-Menü

    <figure markdown>
    ![ExternalRF BW](../../assets/images/txprep-bw-externalRF.jpg)
    </figure>

    <figure markdown>
    ![ExternalRF Farbe](../../assets/images/txprep-clr-externalRF.jpg)
    </figure>

=== "Internal ExpressLRS Modules"

    1. Drücke die ++"MDL"++-Taste.
        - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste kurz drücken, um auf das Modell-Menü zuzugreifen.
        - Im Benutzerhandbuch deines Radios steht, wie du zum Modell-Menü gelangst.
    2. Drücke die ++"PAGE"++-Taste, bis du zur Modell-Setup-Seite gelangst. Bei Radios mit Farbbildschirm sollte dies nicht nötig sein.
    3. Scrolle nach unten, bis du die Internal-RF-Einstellungen erreichst.
    4. Setze den Mode auf `CRSF`.
    5. (Optional) Setze die Receiver-ID auf eine eindeutige Nummer.
    6. Scrolle nach unten, bis du die External-RF-Einstellungen erreichst. Setze dies auf Off.
    7. Drücke die ++"RTN"++-Taste oder verlasse das Modell-Menü

    ??? info "Keine CRSF-Mode-Option? (klicken/antippen zum Erweitern)"
        Wenn du aus irgendeinem Grund das CRSF-Protokoll unter den Internal-RF-Modes nicht finden kannst, setze den `Internal Module Type` über die `System Menu -> Hardware`-Seite deines Radios auf CRSF.

        1. Drücke die ++"SYS"++-Taste. 
            - Radios ohne eine dedizierte ++"SYS"++-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
            - Im Benutzerhandbuch deines Radios steht, wie du zum System-Menü gelangst.
        2. Drücke die ++"PAGE"++-Taste, bis du zur Hardware-Seite gelangst.
        3. Scrolle nach unten, bis du die Internal-RF-Einstellungen erreichst.
        4. Setze den Typ auf `CRSF`.
            - Du kannst die Baudrate an dieser Stelle auch setzen.
        5. Drücke die ++"RTN"++-Taste oder verlasse das Hardware-Menü und gehe zurück, um dein Internal-RF-Modul zu setzen.

    <figure markdown>
    ![InternalRF S/W](../../assets/images/txprep-bw-internalRF.jpg)
    </figure>

    <figure markdown>
    ![InternalRF Farbe](../../assets/images/txprep-clr-internalRF.jpg)
    </figure>

!!! Note
    Der iFlight Commando 8 verwendet für seine ExpressLRS-Einheiten KEIN internes RF-Modul, im Gegensatz zum RadioMaster Zorro, RadioMaster TX16S MK2/MK3, RadioMaster TX12 MK2, Jumper T-lite V2, Jumper T-pro oder dem BetaFPV Lite Radio 3 Pro.

    Setze das Internal-RF-Modul auf Off und setze das External-RF-Modul auf das CRSF-Protokoll, wie es jedes External-RF-Modul erfordert.

### Arming-Optionen der Version 4.0 {#version-40-arming-options}

Ab ExpressLRS v4.0.0 wird eine zusätzliche Arming-Methode eingeführt.

!!! info "Was ist so wichtig am Arming?"
    ExpressLRS prüft eine Schalterposition, um zu bestimmen, welche Schutzmechanismen oder Leistungsboosts aktiv sein werden, um Trennungen zu verhindern, besonders wenn sich der Empfänger an einem fliegenden/fahrenden RC-Flugzeug oder Fahrzeug befindet. Siehe [Die Bedeutung des Armings](../../software/switch-config.md#whats-so-important-with-arming) für eine eingehende Erklärung.

Die traditionelle Arming-Methode, die Channel 5 (Aux1) verwendet, die von EdgeTxs Mixer Channel 5 gesteuert wird, ist der Standard und wird immer noch von der Mehrheit der FPV-Piloten empfohlen, die Betaflight, INAV oder Ardupilot (und ihre jeweiligen Derivate wie Emuflight, Rotorflight usw.) verwenden, besonders bei Verwendung von Nicht-Full-Res-Modes. Dies liegt daran, dass du weiterhin einen Modus für das Arming über einen Aux-Kanal benötigen. Dies wird nun **Arm using CH5** genannt und ist bei EdgeTX (2.11 oder neuer) standardmäßig gesetzt.

<figure markdown>
![Arming Farbe](../../assets/images/armingSwitch01.png)
</figure>

Siehe den [nächsten Abschnitt](#switches-and-aux-channels), wie du deine Kanal-Mixe konfigurierst.

!!! Tip "**Anforderungen für Arm using Switch**"
    Arm using Switch **benötigt** EdgeTX-Version 2.11 oder neuer und ExpressLRS-Version 4.0 oder neuer. Wenn du die Option "Arm using" nicht finden kannst, musst du deine EdgeTX- und/oder ExpressLRS-Firmware aktualisieren.

Die alternative Arming-Methode, **Arm using switch**, eignet sich besser für Nutzer, die mit dem drohnen-seitigen Arming-Konzept nicht vertraut sind, oder hauptsächlich für jene, die PWM-Empfänger verwenden. **Arm using Switch** wird von nutzer gewählten Quellen ausgeführt, z. B. physischen oder logischen Schaltern, alles, was EdgeTX als Quelle anbietet. Es funktioniert in allen Paketraten und Schaltermodi, mit unterschiedlichen Kanalreaktionen, unten erklärt. 

In Full-Res-Modes verhält sich Kanal 5 wie einer der anderen voll proportionalen Kanäle. Das bedeutet:

- Keine Notwendigkeit, Output 5 mit anderen Kanal-Eingangsquellen neu zuzuweisen.
- Keine Notwendigkeit, Output 5 an deinen PWM-Empfängern zu überspringen, wenn du nicht weißt, wie man Outputs neu zuweist.
- SBUS-abhängige Stabilizer-Verstärkungsregelung, die Kanal 5 erfordert, wird jetzt funktionieren.
- Flugmodi, die Kanal 5 erfordern, werden ebenfalls funktionieren.

Wenn du nicht im Full-Res-Modus bist, verhält sich Kanal 5 wie ein 2-Stellung-Schalter, aber er wird den konfigurierten Mix für Kanal 5 nicht verwenden und stattdessen den konfigurierten Arming-Schalter als Kanalquelle verwenden.

!!! Note "Hybrid- und Wide-Schaltermodi"
    Wenn **Arm using Switch** ausgewählt ist, kommen die min- und max-Werte für Kanal 5 immer noch vom Schalter, den du für das Arming ausgewählt hast, und er wird immer noch als 2-Stellung-Schalter funktionieren. Er wird die Kanal-5-Mix-Konfiguration des Modells überschreiben.

!!! info "Verhalten von Kanal 14"
    Um Empfängern zu helfen, den Armed-Zustand zu bestimmen, erhält Kanal 14 die Kanalwerte für den Schalter, der im Hybrid-, Wide- und 8ch/12ch-Full-Res-Schaltermodus für das Arming konfiguriert ist.

**Arm using Switch** kann im EdgeTX Internal/External-RF-Modell-Setup-Menü aktiviert werden, indem du "Arm using" zu "Switch" änderst.

<figure markdown>
![Arming](../../assets/images/v4Arming.png)
</figure>

#### Einrichten des Arming-Modus-Schalters: {#how-to-set-up-arming-mode-switch}

1. Drücke die ++"MDL"++-Taste.
    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste kurz drücken, um auf das Modell-Menü zuzugreifen.
    - Im Benutzerhandbuch deines Radios steht, wie du zum Modell-Menü gelangst.
2. Drücke die ++"PAGE"++-Taste, bis du zur Modell-Setup-Seite gelangst.
    - Bei Radios mit Farbbildschirmen sollte dies die erste Seite sein, wenn du das Modell-Menü aktivierst.
    - Bei Radios mit Monochrombildschirmen sollte dies die zweite Seite beim Aktivieren des Modell-Menüs sein.
3. Scrolle nach unten, bis du die Internal- oder External-RF-Einstellungen erreichst, je nachdem, welches Modul du für dieses Modell verwenden willst.
    - Radios mit Farbbildschirm bieten dafür separate Seiten.
    - Auf Monochrombildschirmen sind die Optionen alle auf einer Seite. 
4. Drücke kurz den Scrollrad-Knopf oder die ++enter++-Taste und ändere die Einstellung zu "Switch". Diese Option wird für External RF nicht angezeigt, außer das Handset erkennt ein externes ExpressLRS-Modul.
    <figure markdown>
    ![Arming Farbe](../../assets/images/armingSwitch01.png)
    </figure>

    <figure markdown>
    ![Arming Farbe](../../assets/images/armingSwitch02.png)
    </figure>

5. Drücke die ++enter++-Taste, um deine Auswahl anzuwenden.

    <figure markdown>
    ![Arming Farbe](../../assets/images/armingSwitch03.png)
    </figure>

6. Wähle die nächste Option, um deinen Arming-Schalter zu setzen.
6. Drücke die ++enter++-Taste und benutze das Scrollrad, um deinen neuen Arming-Schalter zu setzen. Es kann jeder Schalter am Radio, ein Logical Switch oder jede Quelle sein. Du kannst auch den physischen Schalter am Radio umlegen, um ihn zu setzen.

    <figure markdown>
    ![Arming Farbe](../../assets/images/armingSwitch04.png)
    </figure>

7. Drücke noch einmal die ++enter++-Taste, um den Schalter zu setzen.
8. Drücke die ++"RTN"++-Taste, wenn du mit dem Rest deiner Änderungen fertig bist.

### Schalter und Aux-Kanäle {#switches-and-aux-channels}

Standardmäßig hat ein frisches Modell keine Aux-Kanäle konfiguriert (Aux-Kanäle beginnen bei Ch5, wobei die ersten 4 Kanäle deinen Joysticks/Gimbals zugewiesen sind). Wenn das Bewegen irgendeines Schalters in deinem Radio deine Modi in Betaflight oder INAV nicht beeinflusst, ist dies einer der Hauptgründe. Also lasst uns das ausmerzen!

1. Drücke die ++"MDL"++-Taste.
    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste kurz drücken, um auf das Modell-Menü zuzugreifen.
    - Im Benutzerhandbuch deines Radios steht, wie du zum Modell-Menü gelangst.
2. Drücke die ++"PAGE"++-Taste, bis du zur Mixes-Seite gelangst.
3. Scrolle nach unten und wähle den Kanal, den du konfigurieren willst.
4. Halte ++enter++ lange gedrückt, wähle Edit und drücke ++enter++ noch einmal.
5. (Optional) Du kannst diesen Kanal beliebig benennen, um dich an seinen Zweck zu erinnern.
6. Wähle Source. Drücke die ++enter++-Taste.
7. Aktiviere oder lege den Schalter um, den du für diesen Kanal verwenden willst. 
    - Ein Beispiel wäre für CH5, das dein Arming-Schalter sein kann - du möchtest einen 2-Stellung-Schalter wählen.
8. Drücke die ++enter++-Taste noch einmal, um den Schalter zu setzen.
9. Drücke einmal die ++"RTN"++-Taste, um den Kanal-Mix-Editor zu verlassen.
10. Wiederhole die Schritte 3-9, bis du alle Schalter konfiguriert hast, von denen du denkst, dass du sie brauchst.

=== "Mono-Screen Radio"

    <figure markdown>
    ![mixes S/W](../../assets/images/txprep-bw-mixes.jpg)
    </figure>
    
    <figure markdown>
    ![mixesAux S/W](../../assets/images/txprep-bw-mixAux.jpg)
    </figure>

=== "Colored-Screen Radio"

    <figure markdown>
    ![mixes Farbe](../../assets/images/txprep-clr-mixes.jpg)
    </figure>

    <figure markdown>
    ![mixesAux Farbe](../../assets/images/txprep-clr-mixAux.jpg)
    </figure>

### Kanal-Mischung {#channel-mixing}

Dies ist wichtig für jene, die PWM-Empfänger verwenden und keine Flugcontroller nutzen. Du möchtest mindestens eine grundlegende Kanal-Mischung für deine Anwendung konfigurieren. Siehe die [EdgeTX-Dokumentation](https://manual.edgetx.org/) für einige einfache Mixes oder benutze ihren Model Wizard für das grundlegende Setup.

Sobald dein PWM-Empfänger mit deinem TX-Modul oder Radio synchronisiert ist, überprüfe deinen Mix, um zu bestätigen, dass deine Steuerflächen so arbeiten, wie sie sollen, und passe deinen Mix bei Bedarf an, **BEVOR** du deinen ersten Flug versuchst.
