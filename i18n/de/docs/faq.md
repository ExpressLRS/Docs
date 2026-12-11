---
template: main.html
description: Wir beantworten hier die am häufigsten gestellten Fragen.
hide:
  - navigation
---

![FAQ-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/faq.png)

## <span class="custom-heading" data-id="1">Warum ExpressLRS?</span> {#why-expresslrs}

??? faq "Warum ExpressLRS?"
    ExpressLRS ist ein leistungsstarkes, Open-Source-Funkfernsteuer-Protokoll, das von Grund auf als extrem schnelles (<strong>E</strong>xpress), extrem empfindliches (<strong>L</strong>ong <strong>R</strong>ange) <strong>S</strong>ystem gebaut wurde. ELRS verwendet Semtech-`SX12xx`- oder `LR1121`-Transceiver und ein leichtgewichtiges, hochoptimiertes Over-the-Air-(OTA)-Protokoll, um überlegene Leistung im Vergleich zu herkömmlichen RC-Links zu liefern. Während ExpressLRS mit DIY und zweckentfremdeter Hardware begann, stellen jetzt eine große Zahl von Herstellern hochqualitative, kostengünstige Sender und Empfänger her, um es jedem leicht zu machen, anzufangen!
## <span class="custom-heading" data-id="2">Wie schneidet ExpressLRS im Vergleich zu anderen Systemen ab?</span> {#how-does-expresslrs-compare-to-other-systems}

??? faq "Wie schneidet ExpressLRS im Vergleich zu anderen Systemen ab?"
    ExpressLRS ist fähig zu extrem hohen Paketraten (bis zu 1000 Hz) und extremer Empfindlichkeit (Reichweiten weit über 100+ km wurden mit 2,4-GHz-Hardware erreicht), was es extrem wettbewerbsfähig mit jedem kommerziell erhältlichen System macht. Und da ExpressLRS Open-Source ist, kostet es auch viel weniger als andere Systeme!
## <span class="custom-heading" data-id="3">Welche OpenTX/EdgeTX-Version brauche ich und warum sollte ich aktualisieren?</span> {#which-opentxedgetx-version-do-i-need-and-why-should-i-update}

??? faq "Welche OpenTX/EdgeTX-Version brauche ich und warum sollte ich aktualisieren?"
    ExpressLRS erfordert [OpenTX 2.3.12](https://www.open-tx.org/downloads.html#Releases23-ref) oder neuer, da es von CRSFShot (auch mixer sync genannt) abhängt, um richtig zu funktionieren. Da OpenTX jedoch nicht mehr gewartet wird, wird dringend empfohlen, auf [EdgeTX](https://github.com/EdgeTX/edgetx) zu aktualisieren, um von den neuesten Leistungsverbesserungen und Bugfixes zu profitieren. 
	
	Klicke [hier](quick-start/transmitters/tx-prep.md), um mehr über die Funkfirmware-Anforderungen und das Setup zu lesen.

## <span class="custom-heading" data-id="4">Wie flashed/aktualisiere ich meinen Empfänger/mein Modul?</span> {#how-do-i-flashupdate-my-receivermodule}

??? faq "Wie flashen/aktualisiere ich meinen Empfänger/mein Modul?"
    Siehe [Erste Schritte](quick-start/getting-started.md) für einen Quick-Setup-Guide und detaillierte Anweisungen zu Flashen, Funktionen, Hardware und Troubleshooting.

## <span class="custom-heading" data-id="5">Funktioniert x Empfänger mit y TX-Modul von z Hersteller?</span> {#will-x-receiver-work-with-y-tx-module-from-z-manufacturer}

??? faq "Funktioniert x Empfänger mit y TX-Modul von z Hersteller?"
    Jeder Empfänger und jedes TX-Modul aus demselben Band (z. B. 2,4 GHz oder 900 MHz) wird zusammen funktionieren. Zum Beispiel wird ein 900-MHz-Empfänger von BetaFPV mit einem 900-MHz-TX-Modul von HappyModel funktionieren. Ebenso wird jeder 2,4-GHz-Empfänger mit jedem 2,4-GHz-TX-Modul von jedem Hersteller funktionieren (einschließlich DIY). Dies setzt natürlich voraus, dass die Hardware richtig funktioniert, mit derselben großen ELRS-Version geflasht ist (z. B. 3.x) und dieselbe Binding Phrase und dieselben Konfigurationsoptionen (z. B. Regulatory Domain) verwendet.

## <span class="custom-heading" data-id="6">Worin besteht der Unterschied zwischen den verschiedenen 2,4-GHz-Empfängern (PP, EP1/RP1, EP2/RP2, EP1 Dual, RP3, RP4TD, TCXO)?</span> {#whats-the-difference-between-the-different-24-ghz-receivers-pp-ep1rp1-ep2rp2-ep1-dual-rp3-rp4td-tcxo}

??? faq "Worin besteht der Unterschied zwischen den verschiedenen 2,4-GHz-Empfängern (PP, EP1/RP1, EP2/RP2, EP1 Dual, RP3, RP4TD, TCXO)?"
    Frühe ELRS-Empfänger wie der HappyModel PP verwendeten einen STM32-MCU, während spätere Designs EP1/EP2/usw. ESP-MCUs verwenden. Alle bieten Firmware-Updates via UART oder Betaflight-Passthrough, aber die ESP-basierte Hardware unterstützt auch Firmware-Update und Konfiguration über WiFi. Die EP1/RP1-Empfänger verwenden u.fl-(externe-)Antennen, während die EP2/RP2-Empfänger eingebaute Keramikantennen haben. Empfänger wie der RP3 und R24D haben zwei Antennen für Antennen-Diversity, während Empfänger wie der EP1 Dual, RP4TD und SuperD einen zweiten parallelen RF-Pfad hinzufügen, um vollständige Empfänger-Diversity bereitzustellen. 
	
	  Siehe [hier](software/gemini.md#comparison-with-other-antenna-modes) für mehr über verschiedene Antennenkonfigurationen. 

## <span class="custom-heading" data-id="7">Was ist nötig, um eine 1000-Hz-Aktualisierungsrate auf 2,4 GHz zu erreichen?</span> {#what-is-required-to-achieve-a-1000-hz-update-rate-on-24-ghz}

??? faq "Was ist nötig, um eine 1000-Hz-Paketrate auf 2,4 GHz zu erreichen?"
    Um die schnellste Paketrate zu erreichen, muss dein Radio eine unterstützte [Firmware](quick-start/transmitters/tx-prep.md#radio-operating-system) laufen haben, auf eine Mindest-[Hardware-Baudrate](quick-start/transmitters/tx-prep.md#serial-baud-rate) von 921000 gesetzt sein und mit einem seriellen ELRS-Empfänger verbunden sein (SPI-Empfänger unterstützen die erforderlichen FLRC-Modi nicht). Stelle außerdem absolut sicher, dass der [ADC-Filter](quick-start/transmitters/tx-prep.md#adc-filter) an deinem Radio deaktiviert ist und dass du in Betaflight das passende RC-Link-[Preset](https://betaflight.com/docs/wiki/configurator/presets-tab) angewendet hast. 

    Du kannst das ELRS-Lua verwenden, um deine aktuelle Paketrate zu prüfen und sicherzustellen, dass die Radio-Mixer-Sync richtig funktioniert. Siehe [Verwenden des Lua-Scripts](quick-start/transmitters/lua-howto.md) für weitere Details.

## <span class="custom-heading" data-id="8">Wie viele Kanäle unterstützt ELRS?</span> {#how-many-channels-does-elrs-support}

??? faq "Wie viele Kanäle unterstützt ELRS?"
    ELRS unterstützt bis zu 16 Kanäle*. Die Kanäle 1-4 werden immer in Full-Resolution (10 Bit) gesendet. Die Auflösung und Aktualisierungsrate der verbleibenden Kanäle kann wie folgt konfiguriert werden, basierend auf deinen Anforderungen:

      * 4x Full-Resolution-(10-Bit)-Kanäle für Sticks (CH1-4) mit entweder:
        * **HYBRID-Modus** 1x 2-Stellung-Kanal, AUX1 (CH5; Muss für Arming verwendet werden), 6x 2-Stellung/3-Stellung/6-Stellung (AUX2-7) und 1x 16-Stellung (AUX8), ODER
        * **WIDE-Modus** 1x 2-Stellung-Kanal, AUX1 (CH5; Muss für Arming verwendet werden), 7x 64- oder 128-Stellung-Kanäle (AUX2-8). Verfügbar via Lua-Script seit 2.0.
      * 8x Full-Resolution-(10-Bit, ext-limits) mit 1x 2-Stellung-Kanal, AUX1
      * 16x Full-Resolution-(10-Bit, ext-limits, alle halbe Rate) mit 1x 2-Stellung-Kanal, AUX1
      * 12x Full-Resolution-(10-Bit, ext-limits) mit 1x 2-Stellung-Kanal, AUX1, die Kanäle AUX2-9 laufen mit halber Rate.
        
      Siehe [Schaltermodi](software/switch-config.md) für weitere Details zu Schaltermodi und wie sie funktionieren.

## <span class="custom-heading" data-id="9">Ist meine Binding Phrase geheim?</span> {#is-my-binding-phrase-a-secret}

??? faq "Ist meine Binding Phrase geheim?"
    Nein, genau wie der Kanal, auf dem dein VTX ist, kein Geheimnis ist. Wenn jeder seinen VTX-Kanal geheim hielte, wäre die Chance hoch, dass du jemanden versehentlich vom Himmel schießt. Die Binding Phrase wird *nicht* für Sicherheit verwendet, sie wird verwendet, um Kollisionen zu verhindern. Genauer gesagt wird die Binding Phrase gehasht und verwendet, um den Zufallszahlengenerator zu starten, der das Frequenzhopping-Muster bestimmt. Somit ergibt jede Binding Phrase ein einzigartiges Hopping-Muster, was die Wahrscheinlichkeit von Kollisionen mit anderen Nutzern minimiert. Um die beste Chance zu haben, andere Piloten nicht zu stören und dass sie dich nicht stören, stell sicher, dass du nicht dieselbe dumme Bind-Phrase wie jemand anders verwendest. Drück deinen Stil mit einer lustigen oder frechen Bind-Phrase aus.

## <span class="custom-heading" data-id="10">Was bedeuten RQly, TQLY, RSSI x2, SNR x2?</span> {#what-does-rqly-tqly-rssi-x2-snr-x2-mean}

??? faq "Was bedeuten RQly, TQLY, RSSI x2, SNR x2?"

    | Datenpunkt| Beschreibung   |   Bereich | Info |
    |------|-----------------------------------------|---|---|
    | RQly | Uplink - Link-Qualität (gültige Pakete)                |  0 - 100  | Die Anzahl erfolgreicher Pakete der letzten 100 vom TX. TX → RX |
    | 1RSS | Uplink - empfangene Signalstärke Antenne 1 (RSSI)   | -128 - 0  | RSSI dBm der ersten Antenne, gemeldet vom RX. Werte variieren je nach Modus, Antennenqualität, Ausgangsleistung und Entfernung. TX → RX |
    | 2RSS | Uplink - empfangene Signalstärke Antenne 2 (RSSI)   |           | RSSI dBm der zweiten Antenne, für Diversity-Empfänger.  TX → RX |
    | ANT  | RX aktive Antenne                                    | 0 - 1     | Aktive Empfängerantenne für Diversity-RX.  |
    | RSNR | Uplink - Signal-zu-Rausch-Verhältnis                       |           | SNR, gemeldet vom RX. Wert variiert meistens nach Funkchip und wird mit Entfernung niedriger (sobald die agc ihr Limit erreicht). TX → RX |
    | RFMD | Uplink - Paketrate                                 | 0 - 7     | [RF-Modus-Indizes](info/signal-health.md#rf-mode-indexes-rfmd) |
    | TPWR | Uplink - Sendeleistung                          |           | 50mW wird als 0 gemeldet, da CRSF/OpenTX diese Option nicht haben |
    | TQly | Downlink - Link-Qualität (gültige Pakete)              |  0 - 100  | Ein LQ-Indikator der Telemetrie-Pakete, die vom TX empfangen wurden. RX → TX |
    | TRSS | Downlink - empfangene Signalstärke (RSSI)           |           | RSSI dBm der Telemetrie-Pakete, die vom TX empfangen wurden. RX → TX |
    | TSNR | Downlink - Signal-zu-Rausch-Verhältnis                     |           | SNR, gemeldet vom TX für Telemetrie-Pakete. RX → TX |

    Siehe die Seite [Signalqualität](info/signal-health.md) für mehr Infos zum Interpretieren von Link-Statistiken. 

Wenn du andere Fragen oder Bedenken hast oder weitere Hilfe brauchst, die von dieser Anleitung nicht abgedeckt wird, besuche unseren Discord-Kanal oder unsere Facebook-Gruppe!

<span style="padding-left:15%; display:inline; text-align:center">[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }</span>
<span style="padding-left:15%; display:inline; text-align:center">[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }</span>

<script src="../assets/javascripts/admonition-enhancement.js"></script>
