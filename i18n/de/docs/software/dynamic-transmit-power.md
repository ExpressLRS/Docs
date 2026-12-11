---
template: main.html
description: ExpressLRS kann seine Sendeleistung auf das Level begrenzen, das es braucht, um eine gute Signalqualität zu erhalten.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Beschreibung {#description}

Dynamic Power ermöglicht es dem TX-Modul, seine Ausgangsleistung vom konfigurierten Leistungsniveau mit Signalinformationen vom RX zu senken. Das TX senkt die Leistung, wenn der Signalpegel über einem Schwellenwert liegt (siehe unten), und erhöht sie, wenn nicht, wenn eine niedrige LQ vorliegt oder die LQ plötzlich abfällt. Da Dynamic Power auf Telemetrie beruht, muss Telemetrie aktiviert sein. Das heißt, "Telem Ratio" muss auf etwas außer "Off" oder "Race" eingestellt sein.

!!! warning WARNUNG
    Während armed keine Telemetrie empfangen wird, wird das Leistungsniveau auf das maximal konfigurierte Leistungsniveau hochgekickt.

### So konfigurierst du Dynamic Power {#how-to-configure-dynamic-power}

Wähle im ELRS-Lua-Script `> TX Power`. Es gibt drei konfigurierbare Elemente.

* `Max Power`: Die Ausgangsleistung wird in keiner Situation dieses Leistungsausgabelevel überschreiten.
* `Dynamic`: Drei Optionen sind verfügbar.
    - `Off`: Feste Leistung, Leistung immer auf die konfigurierte `Max Power`-Ausgabe gesetzt.
    - `Dyn`: Dynamic Power ist aktiviert.
    - `AUX9`-`AUX12`: Dynamic Power ist nur aktiviert, wenn dieser AUX-Kanal `high` ist, und die Leistung ist bei `low` auf die `Max Power` fixiert. [Demo-Video](https://www.youtube.com/watch?v=wdPWw2xu8Ig)
* `Fan Thresh`: Lüfterschwelle. Wenn das Modul einen Lüfter hat, wird er ab diesem Leistungsniveau nach einer kurzen Verzögerung aktiviert.

Eine andere wichtige Einstellung ist, sicherzustellen, dass dein Modell auf AUX1=`high` (~2000us) **armed** ist. Siehe [Schaltermodi](switch-config.md) für weitere Informationen über AUX-Kanäle.

## Details {#details}

### Startleistung {#starting-power}

Beim Hochfahren des Moduls mit aktiviertem Dynamic Power wird die Sendeleistung auf die minimale unterstützte Leistung gesetzt.

### Senken der Leistung {#lowering-power}

Für Nicht-FLRC-Modi verwendet Dynamic Power das vom Empfänger gemeldete durchschnittliche Signal-Rausch-Verhältnis (SNR). Wenn der SNR über einem Schwellenwert liegt, wird die Leistung um eine Stufe gesenkt. SNR wird verwendet, weil es Interferenz berücksichtigt (das "Rauschen" in Signal-Rausch) und nicht von Empfängern mit LNAs beeinflusst wird, die RSSI dBm boosten. Die Schwellen für das Senken der Leistung sind spezifisch für jede Paketrate. Zum Beispiel senkt 250Hz (LoRa) die Leistung, wenn SNR >= 9,5 ist, aber 150Hz (LoRa) senkt die Leistung, wenn SNR >= 8,5 ist.

Für FLRC-Modi (Paketraten, die mit `F` oder `D` beginnen) bildet Dynamic Power den Durchschnitt der letzten wenigen RSSI-dBm-Messwerte vom RX. Wenn RSSI >= -83dBm ist, wird die Sendeleistung um eine Stufe gesenkt.

Bei beiden Algorithmen wird die Leistung nur gesenkt, wenn die Link-Qualität (LQ) 95% oder höher ist.

### Erhöhen der Leistung {#raising-power}

Verwendet wird auch das Gegenteil des "Leistung senken"-Algorithmus, um die Leistung bei Bedarf langsam zu erhöhen, z. B. wenn man bei einem Long-Range-Flug wegfliegt. Die Algorithmen sind dieselben wie beim Senken der Leistung, nur mit anderen Schwellenwerten. Beispiele:

  * 250Hz (LoRa) erhöht die Leistung, wenn SNR <= 3,0
  * 150Hz (LoRa) erhöht die Leistung, wenn SNR <= 0,0
  * F500 (FLRC) erhöht die Leistung, wenn RSSI <= -89 dBm. Beachte, dass alle FLRC-Modi denselben Grenzwert verwenden.

Um proaktiv zu sein, wenn Telemetrie nicht empfangen wird, erhöht Dynamic Power auch die Leistung um eine Stufe für jedes verpasste Telemetrie-Paket, beginnend, wenn zwei hintereinander verpasst werden.

  * TX verpasst erstes Telemetrie-Paket: keine Aktion, Leistungsniveau beibehalten
  * TX verpasst zweites Telemetrie-Paket: Leistung um 1 Stufe erhöhen
  * TX verpasst drittes Telemetrie-Paket: Leistung um 1 Stufe erhöhen
  * ...
  * TX empfängt Telemetrie-Paket: normale Anheb-/Senk-Bedingungen gelten

Neben dem langsamen Ansteigen der Leistung erhöhen drei LQ-basierte Bedingungen die Leistung sofort auf den maximal konfigurierten Wert.

1. Wenn die LQ jemals unter die harte Grenze (50% LQ) fällt, springt die Leistung auf max.
2. Wenn die LQ in einem einzelnen Telemetrie-Update im Vergleich zum gleitenden Durchschnitt plötzlich abfällt. Dies soll auf das Fliegen hinter einer Struktur reagieren, wo die LQ plötzlich einen Schlag erleidet und erwartet wird, dass sie weiter fällt. Beispiel: LQ läuft bei 100% (wie ExpressLRS unter den meisten Bedingungen tut) und das TX empfängt ein Telemetrie-Paket mit 80% LQ, springt die Leistung auf max.
3. Wenn die Telemetrie komplett verloren geht, während der Arming-Schalter auf high ist. Wann immer das TX im Armed-Zustand "getrennt" ist, springt die Leistung auf max.

Schließlich, wenn die gemeldete LQ unter 85% liegt und in diesem Zeitraum keine andere Bedingung erfüllt wurde, erhöht die Leistung eine Stufe.

## Hinweise {#notes}

### Minimal empfohlenes Telemetrie-Ratio {#minimum-recommended-telemetry-ratio}

Verweil dynamic power auf Informationen angewiesen ist, die vom RX zurückkommen, um zu wissen, wie die Leistung angepasst werden soll, ist dynamic power nur verfügbar, wenn das "Telemetry Ratio" nicht auf Off / Race eingestellt ist. Jedes Ratio lässt es betreiben, aber der Algorithmus ist darauf optimiert, mindestens 2x Link-Statistics-Telemetrie-Pakete pro Sekunde zu haben, was mit der Telemetrie-Option "Std" bereitgestellt wird. Wenn du ein manuelles Telemetrie-Ratio verwendest, wird empfohlen, **mindestens** das unten vorgeschlagene Ratio zu verwenden.

| Paket-Luft-Rate | Telemetrie-Ratio |
|---|---|
| 1000Hz | 1:128 |
| 500Hz | 1:128 |
| 250Hz | 1:64 |
| 200Hz | 1:64 |
| 150Hz | 1:32 |
| 100Hz | 1:32 |
| 50Hz | 1:16 |

Beim Start wird die Ausgangsleistung auf den niedrigstmöglichen Wert gesetzt. Wenn die Telemetrie im disarmed-Zustand verloren geht, bleibt die Ausgangsleistung beim aktuellen Wert, bis wieder Telemetrie empfangen wird. Dies soll verhindern, dass der TX jedes Fliegers beim Batteriewechsel auf max. Leistung hochpeitscht.

### OSD-Leistungsanzeige {#osd-power-display}

Um die aktuelle Ausgangsleistung in deinem FPV-OSD zu sehen, aktiviere das OSD-Element `TX Uplink Power` und setze `Switch Mode` im ELRS-Lua auf `Wide`. `TX Uplink Power` ist nicht verfügbar, wenn `Switch Mode` auf `Hybrid` gesetzt ist, oder bei älteren Betaflight- (<4.3.0) und iNav-Versionen (<2.6.0). 

### EdgeTX / OpenTX-Leistungsanzeige {#edgetx-opentx-power-readout}

Alternativ kann eine Sondersfunktion des Handsets verwendet werden, um eine Audio-Benachrichtigung zu erzeugen, wenn sich das TX-Leistungsniveau ändert.

* Setze einen logischen Schalter auf `|Δ|>x` / `TPWR` / `1mW` wie unten in L04 gezeigt. Der logische Schalter löst aus, wenn sich die Leistung um mindestens 1mW ändert.

<figure markdown>
![OpenTX-Seite für logische Schalter, L04 ist auf absolutes Delta gleich oder größer als x, TPWR, 1mW eingestellt](../assets/images/IMG_9220.png)
</figure>

* Für eine Ansage, wenn sich die Leistung ändert, setze eine Sondersfunktion, die vom logischen Schalter ausgelöst wird, und weise `Play Value` / `TPWR` / `1x` zu (SF10 im Bild). Wenn du stattdessen möchtest, dass die Leistung regelmäßig angesagt wird, wähle einen Schalter, um die Sondersfunktion zu aktivieren, und weise `Play Value` / `TPWR` / zu (SF11 im Bild, mit 10s-Intervall).

<figure markdown>
![OpenTX-Seite für Sondersfunktion, SF10 ist auf L04, Play Value, TPWR, 1x eingestellt. SF11 ist auf SB1 down, Play Value, TPWR, 10s eingestellt](../assets/images/IMG_9221.png)
</figure>

!!! note Hinweis
    OpenTX hat keinen Wert für 50mW im CRSF-Telemetrie-Protokoll und wird stattdessen als 0mW gelesen. EdgeTX-Versionen 2.5.0 und neuer haben die korrekte 50mW-Anzeige.
