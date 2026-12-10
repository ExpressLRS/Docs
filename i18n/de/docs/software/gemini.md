---
template: main.html
description: ExpressLRS Gemini ist ein Dual-Kanal-System für 2,4GHz und/oder 900MHz.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Was ist Gemini? {#what-is-gemini}

Gemini ist ein Dual-Kanal-Übertragungsmodus für 2,4GHz und/oder 900MHz (und möglicherweise andere Low-Band-Frequenzen), der echtes Diversity-Hardware nutzt, um die LQ zu maximieren.

Es gibt Single-Band-Gemini, was Diversity-Hardware nutzt, um in mehreren Kanälen innerhalb desselben Bands (2,4GHz oder 900MHz) zu senden, und es gibt auch Gemini Xrossband (Crossband; d. h. Dual-Band), das gleichzeitig in den 2,4GHz- und 900MHz-Bändern senden kann, wofür zwei LR1121-Transceiver verwendet werden.

Im Single-Band-Gemini-Modus sendet ein TX-Modul gleichzeitig ein Paket auf zwei Frequenzen, die bei 2,4GHz 40MHz und bei 900MHz-Nutzern ~10MHz auseinanderliegen. Die verwendete Paket-Trennung ist die Hälfte des gewählten Frequenzbereichs und variiert etwas.

Im Dual-Band-GemX-Modus (z. B. X150 oder X100 Full Res) sendet ein TX-Modul ein Paket in SubGHz (900MHz) über Antenne 1 und in 2,4GHz über Antenne 2. 

Ein echtes-Diversity-Empfänger wird verwendet, um beide Pakete gleichzeitig zu empfangen.

Das Senden auf 2 getrennten Frequenzen bietet bessere Interferenz-Vermeidung und/oder -Minderung, in ähnlicher Weise wie DVDA, indem es Wiederholungspakete sequenziell auf verschiedenen Frequenzen sendet. Das bedeutet, dass der Empfänger eine erhöhte Chance hat, das Paket zu empfangen. Dies resultiert in einer viel höheren und stabilen LQ.

## Setup {#setup}

**Setze über Lua deine TX- UND RX-Antennenmodi auf Gemini.**

Verwende [Model Config Matching](model-config-match.md), um den richtigen Antennenmodus basierend auf dem aktiven Modell im Radio einzustellen.
z. B. verwende Modell 5 für Ein-Antennen-Empfänger, Modell 6 für Gemini-fähige Empfänger.

## Einführungs-Video und Tests {#introductory-video-and-testing}

<figure markdown>
<iframe width="640" height="390" src="https://www.youtube.com/embed/VcC50cX3a7E?si=qao7AO_M5Ykbn2jI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</figure>

## Wie ist es mit der Verwendung von Gemini mit DVDA? {#what-about-using-gemini-with-dvda}

Gemini verdoppelt die Redundanz der DVDA-Modi. Zum Beispiel sendet D500 2 Wiederholungspakete auf 2 verschiedenen Frequenzen. Wenn du D500 mit einem Gemini-TX verwendest, hast du jetzt 4 Pakete, die über 4 verschiedene Frequenzen gesendet werden.

Wenn du D250 verwendest, das 4 Wiederholungspakete über 3 Frequenzen sendet. Mit Gemini hast du jetzt 8 Wiederholungspakete über 6 verschiedene Frequenzen.

## Was sind die Vorteile? {#what-are-the-benefits}

### Freestyler {#freestylers}

Fliegst du in städtischen Umgebungen mit viel RF-Rauschen? Gemini hilft, der Interferenz auszuweichen und einen starken Link zu erhalten.

### Rennfahrer {#racers}

Das Fliegen bei Events mit 6 bis 8 fliegenden Rennfahrern, plus weiß der Geier wie viele Handsets in den Boxen eingeschaltet gelassen wurden, kann deinen wertvollen Link treffen. Gemini ist die offensichtliche Wahl für diese Umgebungen, wenn jedes Paket zählt.

### Telemetrie-Liebhaber {#lovers-of-telemetry}

Ein Gemini-TX hat den Vorteil, nicht nur gleichzeitige Pakete zu senden, sondern auch gleichzeitige Pakete zu empfangen. Oder wenn er im Ein-Antennen-Modus (oder Schaltermodus) verwendet wird, lauschen beide Antennen auf das selbe TLM-Paket, in der gleichen Weise wie ein Diversity-RX auf RC-Pakete lauscht. So wird dein TLM-Link stärker mit weniger verpassten Paketen, auch wenn er nicht im Gemini-Modus und mit Ein-Antennen-Empfängern verwendet wird.

### AirPort- und MAVLink-Nutzer {#airport-and-mavlink-users}

Bei Datenverbindungen kann ein einzelnes verpasstes Paket mehr als 1 verpasstes Paket bedeuten. Wenn ein einzelnes Paket verpasst wird, bedeutet das, dass der Rest der Daten, die für dieses MAVLink-Paket empfangen wurden, nun verschwendet sind. Da das MAVLink-Paket über mehrere OTA-Pakete verteilt sein kann und nicht vollständig sein wird. Das einzelne verpasste Paket kann zu 10 verpassten Paketen werden. Gemini hilft dabei, sicherzustellen, dass du die höchste mögliche MAVLink-Paketraten bekommst!

## Erhöht Gemini meine Reichweite? {#will-gemini-increase-my-range}

Nein. Die Paket-Empfindlichkeit bleibt die gleiche für den verwendeten RF-Modus (oder Paketrate). Gemini hilft, eine höhere LQ bis zum Punkt des Failsafe zu erhalten. Failsafe wird jedoch immer noch bei etwa der gleichen Distanz eintreten, z. B. bis zum Mond.

## Vergleich mit anderen Antennenmodi {#comparison-with-other-antenna-modes}

<figure markdown>
![Gemini-Info](../assets/images/gemini-sunjun.png)
</figure>

## Gemini Xrossband {#gemini-xrossband}

Gemini Xrossband oder GemX kann gleichzeitig in den 2,4GHz- und 900MHz-Bändern senden. Es ist für ExpressLRS-Geräte mit 2 LR1121-RF-Chipsätzen verfügbar. In X-Modi (X100 Full Res oder X150) arbeitet ein RF-Kreis (typischerweise als Antenne 1 bezeichnet) in SubGHz (hauptsächlich 900MHz) und der andere (typischerweise als Antenne 2 bezeichnet) in 2,4GHz. In X-Modi wird die Antenna-Mode-Option auf `Gemini` gesperrt, da beide RF-Pfade gleichzeitig arbeiten müssen. 

Für diesen Modus ist ein GemX-fähiger Empfänger erforderlich, und jeder Single-Band-Empfänger bekommt keinen Sync.

## Gibt es Antennen-Umschaltung mit Gemini? Kann Antenne 1 des Empfängers mit Antenne 2 des TX kommunizieren, wenn sie während eines Flugs die gleiche Polarisation haben? {#is-there-antenna-switching-with-gemini-can-antenna-1-of-receiver-talk-with-antenna-2-of-tx-if-they-are-in-the-same-polarization-during-a-flight}

Ja, es gibt Antennen-Umschaltung.

## Was passiert, wenn ich einen Gemini-TX im Gemini-Modus mit einem Ein-Antennen-Empfänger verwende? {#what-happens-if-i-use-a-gemini-tx-in-gemini-mode-with-a-single-antenna-receiver}

Der Gemini-TX funktioniert wie entworfen, im Gemini-Modus. Der Empfänger erhält nur das Signal vom TX, mit dem er synchronisiert ist. Der andere TX sendet weiterhin nutzlos in der anderen Frequenz.

In ExpressLRS 4.0 wird dies automatisch vom TX-Modul verwaltet, das den Modus ändert, abhängig von dem Empfänger, der in Sync ist.

## Was passiert, wenn ich einen Gemini-TX im Gemini-Modus mit Diversity-Empfängern verwende, die Gemini nicht können? {#what-happens-if-i-use-a-gemini-tx-in-gemini-mode-with-gemini-incapable-diversity-receivers}

Wie oben, mit den Empfängerantennen, die nur von einem TX Sync bekommen. Wir empfehlen, den TX auf Nicht-Gemini-Modi einzustellen.

## Wie verhält sich ein Gemini-RX, wenn er mit einem Nicht-Gemini-TX gepaart wird? {#how-does-a-gemini-rx-behave-when-paired-with-a-non-gemini-tx}

Der Empfänger lauscht weiterhin auf beiden Antennen, bekommt aber nur auf einer Sync. Beide RX senden Telemetrie, aber nur eine von ihnen wird verwendet.
