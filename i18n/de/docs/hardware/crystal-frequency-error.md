---
template: main.html
description: Eine kurze Anleitung, um den Frequenzfehler des Kristalloszillators im tolerierbaren Rahmen zu steuern.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Prinzip {#principle}

ExpressLRS-TX- und -RX-Module erzeugen RF-Signale basierend auf einer externen Taktquelle, wie einem Kristalloszillator (XO). Zum Beispiel hat ein ExpressLRS-2,4GHz-Modul einen SX1280/1281-RF-Transceiver-Chip mit einem 52-MHz-XO. Theoretisch wäre das XO exakt 52 MHz, um ein präzises 2,4GHz-RF-Signal zu erzeugen. Ein reales XO weicht jedoch aus verschiedenen Gründen ab, wie Fertigungsfehler und Umgebungstemperatur.

Reale TX- und RX-Module weichen von der Referenzfrequenz ab, abhängig von der Qualität des verwendeten XO und dem Schaltungsdesign. Trotzdem können sie miteinander kommunizieren, wenn die Frequenzdifferenz innerhalb einer bestimmten Schwelle liegt (`funktionierende Paare #1 und #2` auf dem Bild). Das letzte fehlerhafte TX/RX-Paar wird jedoch nicht kommunizieren. In ELRS 2,4GHz@500Hz liegt die Schwelle bei etwa 190 kHz.

<figure markdown>
![TX/RX-Frequenz-Abweichung](https://user-images.githubusercontent.com/12195507/155923027-7eda810e-d874-432e-ac87-7833870f50f9.png)
</figure>

Dieses Problem kann sowohl 2,4GHz- als auch 900MHz-Einheiten betreffen. Um dies zu kompensieren, führen 900MHz-Module eine Online-Frequenzkorrektur durch, die die RX-Frequenz nach dem Verbinden automatisch auf die TX-Einheit abstimmt. Selbst in diesem Fall hilft die Frequenzkorrektur nicht, wenn der TX/RX-Frequenzfehler zu groß ist, um eine Verbindung herzustellen. 2,4GHz-Module sind anfälliger für Frequenzfehler, da sie aus technischen Problemen heraus keine Frequenzkorrektur durchführen können, was Risiken für einen Verbindungsabbruch durch Frequenzdrift bei Temperaturänderung der Einheit birgt.

### Empfehlung an ELRS-Hardware-Hersteller {#recommendation-to-elrs-hardware-manufacturers}

 - Verwende für SX1280/1281 **EIN 52-MHZ-XO MIT 10-PPM-TOLERANZ, 10-PF-LASTKAPAZITÄN.**
 - Füge keine unnötigen zusätzlichen Lastkondensatoren hinzu. Wenn du zusätzliche Caps für das Feintuning der Frequenz hinzufügst, **PRÜFE BITTE DIE FREQUENZGENAUIGKEIT DEINES FINALEN PRODUKTS** (für jede neue Charge). Das detaillierte Vorgehen ist in diesem Dokument beschrieben.

### Die ultimative Lösung -- TCXO {#the-ultimate-solution-tcxo}
TCXO (Temperature Compensated Crystal Oscillator) ist eine spezielle Art von Kristalloszillator, die über eine im Package integrierte Temperaturschaltung zur Kompensation verfügt. Leider kann ein TCXO kein Drop-in-Ersatz für ein normales XO sein, da sie zusätzliche Schaltungen erfordert und eine Neugestaltung des Moduls braucht. Siehe SX1280-Referenzdesign (Teil 15.2, "Application Design with optional TCXO") zur Anwendung.

Der Vorteil eines TCXO gegenüber einem normalen XO ist seine Frequenzgenauigkeit und -stabilität. Üblicherweise liegt die Frequenztoleranz eines TCXO bei <2 ppm, während der Fehler eines *guten* XO auf etwa 10 ppm begrenzt ist. Ein gutes XO ist für ELRS-Betrieb völlig in Ordnung (es toleriert bis zu 50 ppm relative Fehler), aber ein TCXO könnte die Patentlösung sein, um das Frequenz-Offset-Problem völlig zu beseitigen.

## Fehlermessung der Frequenz {#frequency-error-measurement}

Bisher haben wir zwei Arten etabliert, den XO-Frequenzfehler zu messen: 

- Absolut 
- Relativ

### Messen des absoluten XO-Fehlers (nicht für jeden) {#measuring-absolute-xo-error-not-for-everyone}

!!! note Hinweis
    Dieses Vorgehen erfordert ein spezielles Instrument, was von einem regulären ELRS-Nutzer nicht erwartet wird.

Der aktuelle ELRS-`master`-Branch (nach PR #1785) bietet einen Test-Ton-Modus. Flashe eine TX/RX-Einheit mit dem `master`-Branch, gehe in den WiFi-Update-Modus und greife auf `http://10.0.0.1/cw.html` zu, was so aussehen sollte wie die Abbildung unten:

<figure markdown>
![Eine WebUI-Seite für den Continuous-Wave-Testmodus](https://user-images.githubusercontent.com/512740/185773219-9e2488d1-f889-4b93-b616-5060e1a14020.png){ width=90% }
</figure>

Indem du auf die Schaltfläche `START CONTINUOUS WAVE` klickst, erzeugt die Einheit eine kontinuierliche Welle bei 2440 MHz. Indem du die Ausgangsfrequenz mit einem Spektralanalysator (z. B. HackRF SDR) misst, kannst du bestimmen, wie stark das XO von der Referenzfrequenz (2440 MHz) abweicht. Bei einer guten Einheit wird eine absolute Abweichung innerhalb von 20 ppm (=~50 kHz) über die gesamte Arbeitstemperatur (von -20 bis 85 Grad C) erwartet. Bis zu 40 ppm Fehler (=~100 kHz) sind akzeptabel.

Achtung: Verwende den Continuous-Wave-Modus nicht für längere Zeiträume, um eine übermäßige Erwärmung der RF-Einheit zu vermeiden.

### Messen des relativen XO-Fehlers zwischen einem TX-RX-Paar {#measuring-relative-xo-error-between-a-tx-rx-pair}

Du musst den "Manual Mode" im Configurator verwenden, um einen speziellen Debug-Modus zu aktivieren. Zusätzlich zu diesem Debug-Modus-Flag solltest du alle anderen User Defines hinzufügen, die du brauchst, damit sich dein TX/RX verbindet (prüfe den [User-Defines-Abschnitt](https://www.expresslrs.org/3.0/software/user-defines/)).

Zum Beispiel könnte es so aussehen (was im Allgemeinen bedenkenlos kopiert werden kann):

<figure markdown>
![Configurator manual_mode mit freq_correction](https://user-images.githubusercontent.com/12195507/186746505-208589a7-9aae-479f-99c8-014d0514cdf7.png)
<figcaption>Configurator-Manual-Modus</figcaption>
</figure>

```
-DMY_BINDING_PHRASE="frequency_test"
-DRegulatory_Domain_ISM_2400
-DLOCK_ON_FIRST_CONNECTION
-DUART_INVERTED
-DAUTO_WIFI_ON_INTERVAL=60
-DDEBUG_FREQ_CORRECTION
```

#### Vorgehensweise {#procedure}

 - Nutze den Configurator und User Defines, um das `-DDEBUG_FREQ_CORRECTION`-Define für **BEIDE TX- UND RX-**Builds jeder ELRS-Version jenseits von v3.0.0 einzubeziehen (d. h. V3.0.0 RC2)
 - Gehe nach dem Laden der neuen Firmware auf TX und RX zum Telemetrie-Bildschirm in deinen Modelleinstellungen auf der TX-Seite. Notiere den "RSNR"-Wert. Dies ist der relative Unterschied zwischen deinen TX- und RX-Takten.
 - *Je näher dieser Wert an 0 liegt, desto besser!*. Negativ bedeutet, dass der RX-Takt langsamer ist als der TX, und positiv bedeutet, dass er schneller ist.
 - +/- 20 Ticks (~30 kHz Offset) ist fast perfekt. +/-60 Ticks (~95 kHz) sind wahrscheinlich immer noch völlig in Ordnung, wenn auch nicht ideal. +/-70 Ticks und darüber ist grenzwertig und könnte in Ordnung sein, aber du solltest vorsichtig sein.
 - Das TX-RX-Paar kann bis zu etwa 110 Ticks (~170 kHz) kommunizieren. Da du aber eine gewisse Sicherheitsmarge willst, VERWENDE NICHT die Gears mit +/-90 Ticks Fehler.

#### Messen der Ticks {#measuring-ticks}

Der Tick-Wert, der im RSNR-Feld erschien, ist ein skalierter Wert des Frequenz-Offsets, und hier ist die Umrechnungsformel:

> $Freq_{kHz} = Tick \times 1.575$

Wenn du zum Beispiel den Tick-Wert 30 bekommen hast, beträgt der Frequenz-Offset zwischen deinem TX und RX $30 \times 1,575 = +47,25_{kHz}$, was bedeutet, dass dein Empfänger eine 47,25 kHz höhere Frequenz erzeugt als dein TX.

#### Messen des absoluten Fehlers {#measuring-absolute-error}

Wenn eine Einheit im gemessenen Paar einen TCXO mit guter Fehlertoleranz (wünschenswert <1 ppm) als SX1280-Taktquelle verwendet, repräsentieren die gemessenen Ticks den absoluten Fehler der Gegenstelle.

## ELRS-TX/RX-Fehlermessungs-Beispiele {#elrs-txrx-error-measurement-samples}

Wir haben die Frequenzabweichung von RX-Modulen verschiedener Hersteller und Beispiele mit der oben erwähnten absoluten Methode gemessen. Im Graph ist 0 die Referenzfrequenz, und die Menge der Frequenzabweichung wird als Balken gezeigt. Näher an null ist besser. Mehr als 200 kHz Abweichung gelten als *außer Toleranz*. 
Beachte bitte, dass es nur einige wenige Proben sind, die von den Devs gesammelt wurden, die möglicherweise die gesamten Produktcharge nicht repräsentieren.

<figure markdown>
![Ein Balkendiagramm der Frequenzfehler von verschiedenen TX- und RX-Modulen](https://user-images.githubusercontent.com/12195507/163925580-58e2366f-e2ff-4cf5-aa56-9feb324f1086.png)
</figure>

Es gibt ein paar interessante Punkte im Graph.

1 Alle drei Proben von JHEMCU weichen deutlich stärker ab als andere Hersteller. Ein TX-Modul auf der Referenzfrequenz wird sich nicht mit `JHEMCU #3 (gelbe Balken)` binden. Außerdem wird sich ein TX-Modul mit einer leichten positiven Frequenzabweichung ebenfalls nicht mit `JHEMCU #1 und #2` binden.
2 Die Umgebungstemperatur ändert die Betriebsfrequenz eines Moduls. Im Graph wurden `Jumper Aion RX (blaue Balken)` und `JHEMCU #3 (gelbe Balken)` gekühlt und erhitzt, und ihre Betriebsfrequenzen änderten sich um etwa +- 50 kHz.
3 Ein paar Hersteller haben zusätzliche Lastkondensatoren am XO hinzugefügt, was ihre Betriebsfrequenzen senkte. In diesem Graph wurden Matek (pinke und grüne Balken) und Jumper (blaue Balken) Module mit den zusätzlichen Last-Caps ausgeliefert. Das Entfernen verschob die Frequenz zur höheren Seite.
4 Insgesamt neigen Frequenzfehler dazu, zur negativen Seite zu wandern. Dies könnte durch die Verwendung eines für 8pF-Last konstruierten XO verursacht werden, während die interne Lastkapazität des SX1280 10 pF beträgt.

Zusammenfassend ist der XO-Frequenzfehler unvermeidbar. Ein sorgfältiges Schaltungsdesign und hochwertige Teile können den Fehler jedoch innerhalb der tolerierbaren Menge halten.

Zur Notiz haben wir einige Fehlfunktionsfälle wie folgt gehabt:

 * **JHEMCU** (die auch unter **Flywoo, HiYounger** rebondet und verkauft werden) SP24S- und EP24S-Einheiten haben häufig gemeldet, sich nicht binden zu können. (Ihre hier geprüften Einheiten sind auch schlecht)
 * Es wurden ein paar Fälle gemeldet, dass **Matek R24-D, R24-S** und **Jumper Aion RX Mini** Einheiten sich nicht mit einigen TXen binden konnten (z. B. HappyModel ES24TX Pro). Das Entfernen der zusätzlichen Caps um das 52-MHz-XO hat das Problem gelöst.

<figure markdown>
![Die Position der zwei zu entfernenden Caps](https://user-images.githubusercontent.com/45789971/148380518-4cf323d7-7741-4081-83c8-5e438a97b62d.png)
<figcaption>Zu entfernende Caps</figcaption>
![jumper_aion_caps](https://user-images.githubusercontent.com/12195507/157823663-4f2f8982-0b6d-4626-b4c6-15ba4c24ffed.png)
<figcaption>Jumper-Aion-Caps</figcaption>
![flywoo_caps](../assets/images/SimoneFrascarelli.jpg){ width=40% }
<figcaption>Flywoo-Caps</figcaption>
</figure>

### How-to-Video {#how-to-video}

Du kannst auch dem folgenden Video folgen, das hilft, ELRS-RX-Frequenzfehler durch Entfernen zusätzlicher Caps zu beheben.

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/gLLw2dC4Vt8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## Danksagung {#acknowledgment}

Die Dokumentation zum Kristalloszillator-Fehler wäre ohne die Arbeit und den enormen Aufwand von [@SunjunKim](https://github.com/SunjunKim) nicht möglich gewesen
