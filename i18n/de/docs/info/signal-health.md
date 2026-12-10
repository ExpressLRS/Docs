---
template: main.html
description: Lerne, was deine LQ- und RSSI-dBm-Werte bedeuten. Verhindere einen Failsafe, indem du weißt, wann du umkehren solltest!
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

RSSI ist zu einem etwas generischen Begriff dafür geworden, wie gut ein Signal ist, und jeder Hersteller kann seine eigene Skala haben, wobei die meisten sich darauf einigen, dass "100" am besten ist, weniger davon schlecht, und mit RXLOSS bei ??? rechnen. Dies ist eine Erklärung der von ExpressLRS bereitgestellten Signal-Metriken und wie man ihre Werte versteht.

## Zwei Arten der Signalqualität {#two-types-of-signal-health}

Es gibt zwei Hauptarten von Signalinformationen, die von ExpressLRS verfügbar sind: RSSI und LQI

* RSSI - Received Signal Strength Indicator, dieser Wert zeigt an, wie **laut** 🎺 der Empfang ist. RSSI muss über dem Empfindlichkeitslevel liegen, um verstanden zu werden. Einheiten sind dBm und starten bei 0 und gehen runter, wenn die Lautstärke niedriger wird (-130dBm harte Grenze).
* LQI - Link Quality Indicator, dieser Wert zeigt an, wie viel der Konversation verstanden wird, und letzlich ist das alles, was zählt. Einheiten sind Prozent, wobei 100% bedeutet, dass jedes Paket empfangen wird, und 0% bedeutet, dass keine Pakete empfangen werden.

Betrachte, wie du eine Konversation in einem ruhigen Raum führst. Dein Partner spricht laut genug, damit du ihn hören kannst, also liegt der RSSI seiner Stimme über der Empfindlichkeit deiner Ohren. Du wirst die Konversation verstehen, weil du jedes Wort hörst. Das ist ein 100% LQI-- du empfängst 100% der Wörter. Stell dir nun vor, jemand bläst ein Luft-Horn mitten in einen Satz. Der RSSI ist auf demselben Level, du hörst immer noch, was du bei derselben Lautstärke erkennen konntest, du hast ein Wort verpasst, also ist der LQI niedriger. Je näher die Lautstärke der Konversation am Hintergrundrauschlevel im Raum ist, desto größer ist die Chance, dass du ein Wort verpasst, weil es mit dem Hintergrundrauschen vermischt wird und deinen LQI senkt. Denk daran: LQI ist das, was zählt. Dein Partner könnte schreien, so laut er will, aber wenn du jedes Wort ohnehin hören konntest, spielt die Lautstärke keine Rolle, du hast immer jedes Wort gehört.

## Worum kümmere ich mich? {#which-do-i-care-about}

Beides eigentlich. LQI ist am wichtigsten, weil du nicht fliegen kannst, wenn du keine Pakete bekommst. RSSI ist wichtig, weil es dir sagt, wie nah du daran bist, dass der Funkempfänger überhaupt keine Pakete mehr empfangen kann. Ich würde sagen, wenn du nur eines hast, nimm LQI, weil es dir sagt, welcher Prozentsatz der Pakete durchkommt und du die Entscheidung triffst, ob es nicht genug ist. Was du allein aus LQI nicht sehen kannst, ist, wann diese Zahl von der Klippe fällt, und es kann *extrem* schnell passieren, weil du die RSSI-Empfindlichkeitsgrenze triffst.

## RSSI-Empfindlichkeitsgrenze {#rssi-sensitivity-limit}

Dies ist der niedrigste theoretische RSSI-Wert, der vom Funkempfänger unterschieden werden kann. Er wird neben der Paketrate im ELRS.lua-Script angezeigt, da verschiedene Paketraten und Frequenzbänder verschiedene Empfindlichkeitsgrenzen haben. Niedrigere Raten sind empfindlicher, -123dBm für 25Hz 915MHz bis -105dBm für 500Hz 2400MHz. Dies gibt dir die Grenze, unter der du weißt, dass du nicht fliegen kannst.

Ein sinnvoller Warnwert ist 5-10dBm höher als die Empfindlichkeitsgrenze, die in den [RF-Modus-Indizes](#rf-mode-indexes-rfmd) gezeigt wird (z. B. 250Hz=-108dBm, also -103dBm bis -98dBm für den Alarm).

## RSSI-Kanal {#rssi-channel}

RSSI und LQI sind bereits in dem Protokoll enthalten, das zur Kommunikation mit dem Flugcontroller verwendet wird, daher sollte der "RSSI Channel" auf dem Receiver-Tab auf Disabled gesetzt sein. RSSI_ADC / "Analog RSSI input" auf dem Configuration-Tab sollte ebenfalls deaktiviert werden.

## Verfügbare RSSI-OSD-Felder {#available-rssi-osd-fields}

* **RSSI dBm** - Dies ist der wahre RSSI-Wert, über den wir hier gesprochen haben, und ist auf Betaflight nach 4.1 (?) und iNav nach 2.6 (?) verfügbar
* **Link Quality** - Dies ist das hier diskutierte LQI und hat dieselben Versionsanforderungen. Betaflight und iNav (LQ-TYPE2-Option) fügen den RF-Modus ebenfalls hinzu, z. B. bedeutet `7:100` Modus 7 = 250Hz und 100% LQI.
* **RSSI Value** - Oder manchmal einfach **RSSI**. Dies ist die alte undefinierte Einheit des Signalstärke-Werts, an die sich jeder gewohnt ist, ohne eine Ahnung zu haben, welcher Wert gut ist oder welcher zu schlecht ist. Welcher Wert du hier tatsächlich siehst, variiert, sogar bei ExpressLRS, und wird im Abschnitt [RSSI-Value-OSD-Feld](#rssi-value-osd-field) behandelt. Es wird nicht empfohlen, dieses Feld zu verwenden, außer du musst (z. B. DJI).

## RSSI-Value-OSD-Feld {#rssi-value-osd-field}

Was im RSSI-Value-Feld erscheint, basiert darauf, was als RSSI Channel ausgewählt ist, da ExpressLRS LQI und RSSI ebenfalls als Kanäle sendet (AUX11/ch15 und AUX12/ch16 beziehungsweise). Es ist besser, die dBm- oder LQ-OSD-Felder anstelle dieses zu verwenden, wenn du kannst. DJI-Nutzer sind gezwungen, dieses zu verwenden, da es das einzige Feld ist, das von ihrer OSD unterstützt wird. Änderungen am RSSI Channel in Betaflight erfordern einen Neustart, um wirksam zu werden.

* Disabled ist als das "RSSI Channel"-Feld in Betaflight gesetzt - Zeigt RSSI dBm als Prozentsatz von -130dBm bis 0dBm skaliert an. Nicht empfohlen, da: Welcher Prozentsatz von 130 ist die Empfindlichkeitsgrenze für deine gewählte Rate? Mathe!
* AUX11/ch15 ist als der "RSSI Channel" gesetzt - Einfach LQI, obwohl der Wert aufgrund von Rundung leicht abweichen könnte.
* AUX12/ch16 ist als der "RSSI Channel" gesetzt - Zeigt das RSSI dBm als Prozentsatz von der aktuellen Empfindlichkeitsgrenze bis -50dBm skaliert an und ist ein anständiger Indikator dafür, wie viel Reichweite übrig ist, bevor die LQI-Klippe kommt (0 hier = Empfindlichkeitsgrenze).

In iNav wird der RSSI Value auf dem OSD als RSSI (Signal Strength) bezeichnet und zeigt immer 0 an. Um ein (von iNav) gefiltertes LQI in diesem Feld anzuzeigen, setze den rssi_source mit der CLI auf protocol mit `set rssi_source = PROTOCOL`.

## RF-Modus-Indizes (RFMD) {#rf-mode-indexes-rfmd}
OSDs melden die Paketrate mit einem Index anstelle der tatsächlichen Rate an, entweder als `RATE:LQ%` oder mit der Rate in der Hunderterstelle wie `799`, wo 7 die RATE und 99 die LQ% ist. Handsets zeigen die Rate mit dem RFMD-Telemetrie-Item an.

![OSD RFMD](../assets/images/OSD_RFMD.png)

=== "ExpressLRS 4.x"
    | RFMD | Band | Lua | Packet Rate | Sensitivity <br/>Limit |
    |--|--|--|--|--|
    | 0 | 900 | 25Hz | 25Hz LoRa | -123dBm |
    | 1 | 900 | 50Hz | 50Hz LoRa | -120dBm |
    | 2 | 900 | 100Hz | 100Hz LoRa | -117dBm |
    | 3 | 900 | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa | -112dBm |
    | 5 | 900 | 200Hz | 200Hz LoRa | -112dBm |
    | 6 | 900 | 200Hz Full | 200Hz 8ch/12ch/16ch LoRa | -111dBm |
    | 7 | 900 | 250Hz | 250Hz LoRa | -111dBm |
    | 10 | 900 | D50 | 50Hz DVDA LoRa  | -112dBm |
    | 11 | 900 | K1000 Full | 1000Hz 8ch/12ch/16ch FSK | -101dBm |
    | 21 | 2.4 | 50Hz | 50Hz LoRa | -115dBm |
    | 23 | 2.4 | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa | -112dBm |
    | 24 | 2.4 | 150Hz | 150Hz LoRa | -112dBm |
    | 27 | 2.4 | 250Hz | 250Hz LoRa | -108dBm |
    | 28 | 2.4 | 333Hz Full | 333Hz 8ch/12ch/16ch LoRa | -105dBm |
    | 29 | 2.4 | 500Hz | 500Hz LoRa | -105dBm |
    | 30 | 2.4 | D250 | 250Hz DVDA FLRC | -104dBm |
    | 31 | 2.4 | D500 | 500Hz DVDA FLRC | -104dBm |
    | 32 | 2.4 | F500 | 500Hz FLRC | -104dBm |
    | 33 | 2.4 | F1000 | 1000Hz FLRC | -104dBm |
    | 34 | 2.4 | DK250 | 250Hz DVDA FSK | -103dBm |
    | 35 | 2.4 | DK500 | 500Hz DVDA FSK | -103dBm |
    | 36 | 2.4 | K1000 | 1000Hz FSK | -103dBm |
    | 100 | X-Band | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa Dual Band | -112dBm |
    | 101 | X-Band | 150Hz | 150Hz LoRa Dual Band | -112dBm |

=== "ExpressLRS 3.x"
    | RFMD | Lua | Packet Rate | Sensitivity <br/>Limit | TX Duration <br/>(us) | TX Interval <br/>(us) |
    |:---:|:---:|:---:|---:|---:|---:|
    | 19 | K1000 Full | 1000Hz | -101dBm | 658 | 1000 |
    | 16 | DK500 | 500Hz | -101dBm | 690 | 1000 |
    | 14 | D50 | 50Hz | -112dBm | 4640.0 | 5000 |
    | 13 | F1000 | 1000Hz | -104dBm | 388.8 | 1000 |
    | 12 | F500 | 500Hz | -104dBm | 388.8 | 2000 |
    | 11 | D500 | 500Hz | -104dBm | 388.8 | 1000 |
    | 10 | D250 | 250Hz | -104dBm | 388.8 | 1000 |
    | 9 | 500Hz | 500Hz | -105dBm | 1507.4 | 2000 |
    | 8 | 333Hz Full | 333Hz | -105dBm | 2374.4 | 3003 |
    | 7 | 250Hz | 250Hz | -108dBm | 3330.0 | 4000 |
    | 6 | 200Hz | 200Hz | -112dBm | 4640.0 | 5000 |
    | 5 | 150Hz | 150Hz | -112dBm | 5891.9 | 6666 |
    | 4 | 100Hz Full | 100Hz | -112dBm | 6690.0 (900) /<br />7605.9 (2.4) | 10000 |
    | 3 | 100Hz | 100Hz | -117dBm | 9280.0 | 10000 |
    | 2 | 50Hz | 50Hz | -120dBm (900) /<br /> -115dBm (2.4) | 19580 (900) /<br /> 10798 (2.4) | 20000 |
    | 1 | 25Hz | 25Hz | -123dBm | 30980 | 40000 |

## Was ist mit SNR? {#what-about-snr}
SNR steht für Signal-zu-Rausch-Verhältnis und vergleicht RSSI dBm mit dem RF-Hintergrundrauschlevel und ist in dB-Einheiten (nicht dBm), höher ist besser. Beachte, dass es das Hintergrundrauschlevel und nicht die Empfindlichkeitsgrenze vergleicht. Der gemeldete Wert ändert sich ziemlich stark von Paket zu Paket, und welche Werte gut sind, hängt davon ab, welche Paketrate verwendet wird. Der RF-Chip kann das Rauschlevel nur annähern und registriert nur einen Wert so hoch über dem Rauschboden, was dazu führt, dass dieser Wert abgeschnitten wird. Dazu kommt, dass LoRa-Modulation tatsächlich in einem gewissen Maße Daten unter dem Rauschboden empfangen kann.

* Alle FLRC-Modi (F1000, F500, D500, D250) melden immer 0 für SNR.
* TBS Crossfire _ich glaube_ meldet `SNR * 4`-- ihre Werte können viel höher sein.

ExpressLRS verwendet einen gemittelten SNR, um dynamische Leistung zu steuern, mit den folgenden niedrig/hohen Werten. Der niedrigste mögliche SNR, bei dem ein Paket noch empfangen werden kann, ist 5-10dB niedriger als das "Raise Power"-Limit.

### Team2.4 {#team24}
| Paketrate | "Raise Power" (schlecht) SNR | "Lower Power" (gut) SNR |
|--|--|--|
| 500Hz | 5.0dB | 9.5dB |
| 333Hz Full | 5.0dB | 9.5dB |
| 250Hz | 3.0dB | 8.5dB |
| 150Hz | 0.0dB | 8.5dB |
| 100Hz Full | 0.0dB | 8.5dB |
| 50Hz | -1.0dB | 6.5dB |

### Team900 {#team900}
| Paketrate | "Raise Power" (schlecht) SNR | "Lower Power" (gut) SNR |
|--|--|--|
| 200Hz | 1.0dB | 3.0dB |
| 100Hz Full | 1.0dB | 3.0dB |
| 100Hz | 1.0dB | 2.5dB |
| 50Hz | 1.0dB | 1.5dB |
| D50 | 1.0dB | 3.0dB |
| 25Hz | -3.0dB | 0.5dB |

## Wie weit kann ich mit X mW kommen? {#how-far-can-i-go-on-x-mw}

Sehr weit? Diese Frage wird normalerweise anstelle der eigentlichen Frage "Bekomme ich dort, wo ich fliege, ein gutes Signal?" verwendet, die unmöglich zu beantworten ist.

ExpressLRS 2,4GHz kann bei 250Hz 100mW mit omnidirektionalen Antennen und ausgezeichneter LQI über 40km gehen, oder es kann 400m mit weniger starker LQI gehen. Bei Weitem der größte Faktor bei der Bestimmung der max. Reichweite ist die direkte Sichtlinie. Das Blockieren der Sichtlinie reduziert RSSI dBm. Ein paar Bäume oder ein Gebäude werden dich wegen der ausgezeichneten Empfindlichkeit von ExpressLRS nicht am Fliegen hindern, selbst wenn keine Sichtlinie verfügbar ist, aber die Reichweite wird für jedes physische Objekt zwischen dir und dem Empfänger ein wenig reduziert. Das Fliegen von einer erhöhten Position kann einige Bodenhindernisse beseitigen und einen messbaren Schub bei der Reichweite bieten.

Der zweitgrößte Faktor ist Interferenz. Interferenz ist das Zerschlagen unserer Pakete von externen Quellen, wie WiFi auf 2,4GHz oder anderen ISM-Übertragungen auf 868/915MHz, und wird als Sinken der LQI weit vor der Empfindlichkeitsgrenze gesehen. Die TX-Leistungsausgabe zu erhöhen ist meistens nicht die Lösung, die du erwartest, wo jede Verdopplung der Ausgangsleistung wegen Interferenz möglicherweise nur 10% zur nutzbaren Reichweite hinzufügt.

## #Team868/#Team915 oder #Team2.4 {#team868team915-or-team24}

Leider gibt es ein Missverständnis über die 2,4GHz-Reichweite dank anderer Funkprotokolle auf dem Markt. ExpressLRS verwendet LoRa, was einige erstaunliche Ergebnisse auf 2,4GHz hatte. Nochmals, 40km auf 100mW 250Hz auf 2,4GHz. Die Vorteile von 2,4GHz sind, dass die Antennen 2,5x kleiner sind als 915MHz-Antennen und es mehr Spektrum gibt, in dem ExpressLRS herumhoppeln kann, was den Luftraum für mehr Piloten auf einmal öffnet. 868/915MHz hat tatsächlich erhöhte Durchdringung und ist der ultimative König des Long-Range-Fliegens, aber der Durchdringungsunterschied ist vielleicht nicht so groß wie du denkst. Die hohe Empfindlichkeit von ExpressLRS-Empfängern erlaubt ihnen, Orte zu fliegen, an die du nicht einmal an FSK-basierte 2,4-Empfänger wie FrSky ACCST/ACCESS, FlySky AFHDS2A, Spektrum DMX oder Redpine zu fliegen würdest.

## RF-Rauschen {#rf-noise}

Wir haben alle die Geschichten gehört von Rennfahrern, die ihr TBS-Crossfire-Vollmodul mit 2W hochfahren und Leute dazu bringen, während eines Rennens in den Failsafe zu geraten. Dies passiert, weil das 868/915MHz-Band begrenzte Bandbreite hat. Die Lösung dafür ist, einen Low-Power-Modus während Rennen zu verwenden, damit du niemanden vom Himmel schießt. 2,4GHz hat dieses Problem nicht. Flite Test hält einen Weltrekord für [179 RC-Flugzeuge](https://www.guinnessworldrecords.com/world-records/most-rc-model-aircraft-airborne-simultaneously#:~:text=The%20most%20RC%20model%20aircraft,USA%2C%20on%2016%20July%202016) in der Luft mit 2,4 GHz.

2,4GHz LoRa kann WiFi-Rauschen auch sehr gut standhalten. [Studien](https://link.springer.com/article/10.1007/s11235-020-00658-w) wurden mit der Koexistenz von WiFi- und LoRa-Bändern durchgeführt.

868/915 muss sich keine Sorgen um WiFi-Signale machen, aber es muss sich Sorgen um Funkmasten und anderes RF-Rauschen machen. Du kämpfst gegen Thermostate, Feuermelde-Systeme, Einbruchalarm-Systeme und jedes andere Gerät, das auf diesem Band läuft.
