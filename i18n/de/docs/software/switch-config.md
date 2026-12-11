---
template: main.html
description: Um die Leistung von ExpressLRS zu optimieren, gibt es verschiedene Schaltermodi, die hier im Detail erläutert werden.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! warning WARNUNG 
    WENN du `Arm using CH5` verwendest, **lege deinen Arming-Schalter auf AUX1** und stelle ihn als **~1000 ist disarmed, ~2000 ist armed** ein.

## Zusammenfassung der Schalterkonfigurationsmodi {#summary-of-switch-configuration-modes}

Diese Tabelle fasst die Schalterkonfigurationsmodi, verfügbare Kanalschalterstellungen und Auflösungen, Kanal-Aktualisierungsrate und Paketrate zusammen, wie sie für jeden Kanal oder Hilfskanal (Aux) des Flugcontrollers gelten. Unter der Tabelle sind Beschreibungen für jede Option.

| Kanal | Flug-<br/>controller | Hybrid | Wide | Full Res <br/>8ch | Full Res <br/>16ch Rate/2 | Full Res <br/>12ch Mixed |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1   | Sticks | **Normal<br/>Range** | **Normal<br/>Range** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 2   | Sticks | **Normal<br/>Range** | **Normal<br/>Range** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 3   | Sticks | **Normal<br/>Range** | **Normal<br/>Range** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 4   | Sticks | **Normal<br/>Range** | **Normal<br/>Range** | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | **CRSF Ext<br/>Limits** |
| 5 | Aux 1 | **2-pos<br/>Arm** | **2-pos<br/>Arm** | **CRSF Ext<br/>Limits<br/>Arm*** | CRSF Ext<br/>Limits<sup>H</sup><br/>**Arm*** | CRSF Ext<br/>Limits<sup>H</sup><br/>**Arm*** |
| 6   | Aux 2 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 7   | Aux 3 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 8   | Aux 4 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | **CRSF Ext<br/>Limits** | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 9   | Aux 5 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 10  | Aux 6 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 11  | Aux 7 | *6-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 12  | Aux 8 | *16-pos*<sup>RR</sup> | *64-pos*<sup>RR</sup> | - | CRSF Ext<br/>Limits<sup>H</sup> | CRSF Ext<br/>Limits<sup>H</sup> |
| 13  | Aux 9 | - | - | - | CRSF Ext<br/>Limits<sup>H</sup> | - |
| 14  | Aux 10 | **2-pos<br/>Arm*** | **2-pos<br/>Arm*** | **2-pos<br/>Arm*** | CRSF Ext<br/>Limits<sup>H</sup> | **2-pos<br/>Arm*** |
| 15  | Aux 11 | LQ% | LQ% | LQ% | CRSF Ext<br/>Limits<sup>H</sup> | LQ% |
| 16  | Aux 12 | RSSI% | RSSI% | RSSI% | CRSF Ext<br/>Limits<sup>H</sup> | RSSI% |
|  | Paket-<br/>raten | 50 thru <br/>F1000 | 50 thru <br/>F1000 | Nur Full Res <br/> | Nur Full Res <br/> | Nur Full Res <br/> |

<small>* v4.0-Änderungen mit der Einführung der neuen Arming-Methoden</small>
 
### Schalterstellung / Kanalauflösung {#switch-position-channel-resolution}

| Label | Beschreibung |
|:---:| --- |
| **Normal Range** | 10-Bit oder 1024 Stellungen, gemappt auf PWM 988us bis 2012us (1 Bit = 1us) |
| **CRSF Ext Limits** | 10-Bit oder 1024 Stellungen, gemappt auf PWM 885us bis 2115us (1 Bit = 1,23046875us) |
| **64-pos** | 6 Bit, was gut für Flugmodi, Klappen, Fahrwerk usw. ist |
| **16-pos** | 4 Bit, was gut für Flugmodi, Klappen, Fahrwerk usw. ist |
| **6-pos** | 3 Bit, was gut für Flugmodi, Klappen, Fahrwerk usw. ist |
| **2-pos** | 1 Bit für Arm, ~1000us ist der **disarmed**-Zustand und ~2000us ist der **armed**-Zustand (siehe die Erklärungen unten, warum der armed-Zustand sehr wichtig für Sicherheit und Leistung ist) |
| **LQ%** | Link-Qualität % (RQly), ausgedrückt als Wert 988us bis 2012us |
| **RSSI%** | RSSI dBm % (1RSS/2RSS), ausgedrückt als Wert 988us bis 2012us |


!!! warning WARNUNG 
    WENN du `Arm using CH5` verwendest, **lege deinen Arming-Schalter auf AUX1** und stelle ihn als **~1000 ist disarmed, ~2000 ist armed** ein.

!!! note "ExpressLRS-3.x-PWM-Ausgang 5"
    Wenn du einen Empfänger mit PWM-Ausgängen verwendest und den PWM-Ausgang 5 am Empfänger für einen Servo, Fahrwerk usw. nutzen möchtest, gehe in die WiFi-Oberfläche des Empfängers und mappe einen der anderen Kanäle auf PWM-Output 5. Mixer-Kanal 5 wird weiterhin zum Arming des TX-Moduls verwendet und ist ein 2-Stellung-Kanal.

    Ab ExpressLRS 4.x nicht mehr erforderlich. Wähle einen der Full-Res-Modi, und Kanal 5 wird zu einem vollwertigen Proportional-Kanal wie die anderen.

### Kanal-Aktualisierungsrate gegenüber Paketrate {#channel-update-rate-versus-packet-rate}

| Label | Beschreibung |
|:---:| --- |
| **Fett gedruckt** | Dieser Kanal wird in jedem Paket mit der gewählten Paketrate einbezogen (Eine 150Hz-Paketrate ist also = 150Hz-Kanal-Aktualisierungsrate) |
| H <br/> Halbe Rate | Die Hälfte der Kanäle ist in jedem Paket enthalten - Rate/2 (Eine 100Hz-Paketrate, halbiert, ist also = 50Hz-Kanal-Aktualisierungsrate) |
| RR <br/> Round Robin | Diese Kanäle warten auf ihre Reihe, in einem Paket gesendet zu werden (Eine 150Hz-Paketrate sendet also einen Kanal jedes 7. Paket = 22Hz-Kanal-Aktualisierungsrate) |
| 50 thru<br/>F1000 | Die **Hybrid-** und **Wide**-Schaltermodi sind nur bei Paketraten von 50Hz, 150Hz, 250Hz, 500Hz, D250Hz, D500Hz, F500Hz und F1000Hz verfügbar |
| 100&333<br/>Nur | Die **Full-Resolution**-Schaltermodi (**8ch**, **16ch Rate/2**, **12ch Mixed**) sind nur bei Paketraten von 100Hz Full und 333Hz Full verfügbar |
 
## Detaillierte Beschreibung der Schalterkonfigurationsmodi {#detailed-description-of-switch-configuration-modes}

!!! note
    Der Schalterkonfigurationsmodus kann nur geändert werden, wenn ein Empfänger nicht mit dem Sender verbunden ist und wenn der Sender nicht scharfgeschaltet ist. Der Modus wird über die LUA-Konfiguration in EdgeTX / OpenTX oder über Tasten, Joystick, Bildschirm usw. direkt am Sender geändert. 

ExpressLRS hat einige Optionen, wie Schalter übertragen werden: Hybrid, Wide, Full Res 8ch, Full Res 16ch Rate/2, Full Res 12ch Mixed.

### Hybrid- und Wide-Schalterkonfigurationsmodi {#hybrid-and-wide-switch-configuration-modes}

Diese beiden Schaltermodi sind nur verfügbar, wenn Paketraten von 50Hz, 150Hz, 250Hz, 500Hz, D250Hz, D500Hz, F500Hz und F1000Hz ausgewählt sind.

Die Stick-Eingaben (Kanal 1-4) werden mit jedem Paket mit der Normal-Range-Auflösung von 10 Bit oder 1024 Stellungen, gemappt auf ein PWM von 988us bis 2012us (1 Bit = 1us), gesendet, was -100% und 100% in EdgeTX / OpenTX entspricht.

<figure markdown>
![Normal Range](../assets/images/channelrange-normal.png)
</figure>

Der erste Schalter (Kanal 5 / AUX 1) wird mit jedem Paket gesendet. **LEGE DEINEN ARMING-SCHALTER AUF DIESEN KANAL / AUX 1**. Er wird verwendet, um Sicherheitsvorkehrungen und Leistungseinstellungen in der Software und Hardware zu aktivieren. Siehe die FAQ unten. Dieser Schalter ist 1 Bit / 2-Stellung und wird auf ein PWM von **~1000us für disarmed und ~2000us für armed** gemappt.

Für die restlichen 7 Schalter (Kanal 6 bis 12 / AUX 2 bis AUX 8) wird nur ein Schalter mit jedem Paket gesendet und bei jedem Paket rotiert (Round Robin).

Im **Hybrid**-Modus sind AUX2-AUX7 / Kanal6-11 3 Bit und können als 2-Stellungs-, 3-Stellungs- oder 6-Stellung-Schalter oder Wähltasten verwendet werden. Diese werden auf ein PWM von 1000us bis 2000us gemappt.

|2-Stellung<br/>Schalter |3-Stellung<br/>Schalter |6-Stellung<br/>Schalter | Ca. Kanal-<br/>Eingangs-PWM (us) | Kanal-<br/>Ausgang (us) | ArduPilot-Modus
|:--: | :--: | :--: | :--: | :--: | --
|1|1|1|988 | 1000 | Mode1 (obere Stellung für 2-Stellung / 3-Stellung)
|||2|1192 | 1275 | Mode2
|||3|1398 | 1425 | Mode3
||2|-|1500 | 1500 | Mode4 (mittlere Stellung in 3-Stellung)
|||4|1602 | 1575 | Mode4
|||5|1807 | 1725 | Mode5
|2|3|6|2012 | 2000 | Mode6 (untere Stellung für 2-Stellung / 3-Stellung)

Im **Hybrid**-Modus ist AUX8 / Kanal12 4 Bit / 16-Stellung und wird auf die PWM-Tabelle unten gemappt. Es dauert 7 Pakete, den vollständigen Satz an Schaltern zu senden, bevor es zurück zu AUX2 zyklisiert. Du kannst all deine Modi hier stapeln, Bardwell-Stil, oder etwas Low-Res-Kamerapan-Aktion bekommen (180 Grad / 16 = ~11 Grad pro Stellung, was nicht schlimm ist). Clevere Mathe-Köpfe könnten anmerken, dass es keine "mittlere Stellung" (1500us) in einem 16-Stellung-Schalter gibt, daher die Verwendung von AUX8 mit einem 3-Stellung-Schalter bedeutet, dass am Flugcontroller 1533 herauskommt.

| Switch Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Ca.&nbsp;Kanal-&nbsp;Eingangs-&nbsp;PWM&nbsp;(us) | 988 | 1056 | 1125 | 1193 | 1261 | 1329 | 1398 | 1466 | 1534 | 1602 | 1671 | 1739 | 1807 | 1875 | 1944 | 2012 | 
| Kanal-&nbsp;Ausgangs-&nbsp;PWM&nbsp;(us) | 1000 | 1066 | 1133 | 1200 | 1266 | 1333 | 1400 | 1467 | 1533 | 1600 | 1666 | 1733 | 1800 | 1866 | 1933 | 2000 |

Im **Wide**-Modus sind AUX2-AUX8 / Kanal6-12 6 Bit / 64-Stellung. Es dauert 8 Pakete, den vollständigen Satz an Schaltern zu senden, bevor es zurück zu AUX2 zyklisiert (eines mehr als **Hybrid**). **Wide** verwendet den 8. Slot, um dem Empfänger zusätzliche Daten zu übertragen, einschließlich der aktuellen Senderleistung. Beachte, dass der Wide-Schaltermodus in ExpressLRS 3.x 64-Stellung für Telemetrie-Ratios 1:2 und 1:4 ist, aber 128-Stellung für alle anderen Telemetrie-Ratios.

Wenn du ArduPilot im **Wide**-Modus verwendest, wirst du sehen, dass die Kanalausgänge nicht gut mit dem standardmäßigen -100% (988us) bis +100% (2012us)-Ausgangsbereich in EdgeTX / OpenTX übereinstimmen, wenn ein 6-Stellungs-Wähler als Eingang verwendet wird. Beide, die ersten zwei und die letzten zwei Stellungen, werden entsprechend in Mode 1 und Mode 6 einsortiert. Um die vollen 6 ArduPilot-Modi zu bekommen, gehe zur Outputs-Seite im OpenTX-Modellsetup und setze das min/max für die Kanäle auf -75% / +75%.

### Full-Resolution-Schalterkonfigurationsmodi :new: {#full-resolution-switch-configuration-modes}

Diese Schaltermodi gibt es in drei Varianten basierend auf der Anzahl der Ausgangskanäle, die du möchtest, und sie sind nur bei Paketraten von 100Hz Full und 333Hz Full verfügbar.

=== "Version 4.0 Changes"
    1. **8ch** - Die Kanäle 1 bis 8 werden 10 Bit mit der gewählten Paketrate gesendet.

    2. **16ch Rate/2** - Alle Kanäle werden 10 Bit gesendet, aber mit halber Rate.

    3. **12ch Mixed** - Die Kanäle 1 bis 4 werden 10 Bit mit der gewählten Paketrate gesendet. Die Kanäle 5 bis 12 werden dann mit 10 Bit, aber mit halber Rate gesendet.

=== "Version 3.x"
    1. **8ch** - Die Kanäle 1 bis 4 und die Kanäle 6 bis 9 werden 10 Bit mit der gewählten Paketrate gesendet, zusammen mit Kanal 5 (AUX1) in 1 Bit (2-Stellung) für Arming.

    2. **16ch Rate/2** - Alle Kanäle werden 10 Bit gesendet, aber mit halber Rate.

    3. **12ch Mixed** - Die Kanäle 1 bis 4 werden mit Kanal 5 (AUX1) in 1 Bit (2-Stellung) für Arming mit der gewählten Paketrate 10 Bit gesendet. Die Kanäle 6 bis 13 werden dann mit 10 Bit, aber mit halber Rate gesendet.

Alle diese 10 Bit oder 1024 Stellungen werden auf PWM 885us bis 2115us gemappt, in dem, was als **"CRSF Extended Limits"** bezeichnet wird

<figure markdown>
![CRSF Extended Limits](../assets/images/channelrange-crsf.png)
</figure>

## FAQ {#faq}

### <span class="custom-heading" data-id="1">Was ist so wichtig am Arming?</span> {#whats-so-important-with-arming}

??? Note "Was ist so wichtig am Arming?"

    **SAFETY**

    Dein Sender und Empfänger verhalten sich unterschiedlich, wenn sie “armed” und wenn sie “disarmed” sind. Wenn disarmed, können Sender und Empfänger ihre Kommunikation frei anpassen, um die LUA und andere Konfigurationsoperationen reaktionsschneller zu machen. Wenn "disarmed", wird alles so so aussehen, als würde es angemessen funktionieren, aber keine der Sicherheitsvorkehrungen wird an Ort und Stelle sein und die Leistung wird nicht die sein, was du erwartest. 

    !!! warning inline end "Keine Sicherheitsvorkehrungen"
        Ohne diese Sicherheitsvorkehrungen können diese Aktionen die OTA-Übertragung unterbrechen, was Trennungen und letztlich Failsafe verursacht.

    Wenn `Armed` sind, werden diese Sicherheitsvorkehrungen angewendet:

    - Alle "Button"-Eingaben an externen TX-Modulen sind deaktiviert
    - Alle "Joystick"-Eingaben (5-Wege-Tasten) an externen TX-Modulen sind deaktiviert
    - Bump to Share ist deaktiviert
    - VTX Admin ist deaktiviert
    - Integrierter VTX-Kanalwechsel ist deaktiviert

    **PERFORMANCE**

    Wenn `Armed`, werden diese Leistungsmerkmale aktiviert:

    - Dynamic Power ist voll aktiviert
        - Das Verpassen eines Telemetrie-Pakets wird die Sendeleistung auf Max drücken
        - Plötzliche Trennung oder Failsafe wird die Sendeleistung auf Max drücken
    - Der Race-Telemetriemodus schaltet Telemetrie aus
        - Alle Pakete sind dann Kontrollpaketen gewidmet.
    - Einige thermobasierte Lüftersteuerungen sind aktiviert
        - Verfügbar auf ausgewählten TX-Modulen

### <span class="custom-heading" data-id="2">Warum sagst du immer "*put arm on AUX1*"?</span> {#why-do-you-keep-saying-put-arm-on-aux1}

??? Note "Warum sagst du immer *'put arm on AUX1'*?"
    Aus Sicherheits- und Leistungsgründen.

    AUX1 wird mit jedem ausgehenden Paket gesendet; dies ist die zuverlässigste Möglichkeit, deinem Modell zu sagen, dass es disarmschen soll. Wenn dein Arming-Schalter auf einem anderen Aux-Kanal liegt, können mehrere Pakete vergehen, bis dieser Schalter übertragen wird, und es gibt keine Garantie, dass der RX dieses Paket tatsächlich erhält. Es gibt eine nicht unerhebliche Chance, dass dein Modell **jemals nicht disarmschen**, wenn die Link-Qualität niedrig ist und es juste so kommt, dass das Paket mit dem Arming-Schalter jedes Mal verpasst wird. Wenn der Arming-Schalter erzwungenermaßen in jedem Paket auf AUX1 liegt, bedeutet das, dass ExpressLRS, wenn irgendein **Paket** empfängt, dein Modell disarmschen wird, nicht nur eine Chance von weniger als 1 zu 7.

    Es schützt auch vor unabsichtlichen Disarms, die durch ein beschädigtes Paket verursacht werden, das den Wert des Arming-Schalters auf disarmed ändert. Betaflight erfordert, dass 4x "disarm"-Befehle empfangen werden, bevor disarmed wird, um diese Möglichkeit abzusichern. Mit Arm auf AUX1 kann ein einzelnes beschädigtes Paket dein Modell nicht disarmschen. Mit Arm auf AUX2-8 wird der eine beschädigte Schalterwert 6 Mal gesendet, bevor der Wert aktualisiert wird, aber der Flugcontroller hätte zu diesem Zeitpunkt bereits disarmscht.

    Bitte verwende Aux 1 / Kanal 5 mit ~1000us als **disarmed**-Zustand und ~2000us als **armed**-Zustand.

### <span class="custom-heading" data-id="3">Ich verwende einen 3-Stellung-Schalter für Arm, ist diese Software unbenutzbar?</span> {#i-use-a-3-pos-switch-for-arm-this-software-is-unusable}

??? Note "Ich verwende einen 3-Stellung-Schalter für Arm, ist diese Software unbenutzbar?"
    Gute Nachricht, du kannst immer noch einen 3-Stellung-Schalter zum Arming verwenden! Du musst jedoch die Modell-Eingangs-/Mixer-Einstellungen für AUX1 in EdgeTX / OpenTX anpassen, um den Schalter als 2-Stellungs-/Ein-Aus-Schalter neu zu mappen. Wenn dein 3-Stellungs-Arming-Schalter auch eine zweite Funktion hatte, wie das Aktivieren der Blackbox, verwende einfach einen der anderen Kanäle, um denselben Schalter über einen zweiten Kanal mit den Modell-Eingangs-/Mixer-Einstellungen EdgeTX / OpenTX zu senden.

### <span class="custom-heading" data-id="4">Wie ist der "Normal"-Ein-Bit-Schaltermodus?</span> {#what-about-normal-one-bit-switch-mode}

??? Note "Wie ist der "Normal"-Ein-Bit-Schaltermodus?"
    In Version 1.0 von ExpressLRS gab es auch einen Schaltermodus namens "Normal", bei dem acht 1-Stellung-Schalter in jedem Paket gesendet wurden. Dieser Modus wurde in Version 2.0 wegen seiner Unbeliebtheit entfernt und der Flash-Speicher wurde für andere Funktionen verwendet. Bitte verwende Hybrid- oder Wide-Modi und alle hochleistungsfähigen Paketraten.

### <span class="custom-heading" data-id="5">Jedes Mal, wenn ich den Schaltermodus in Lua ändere, ändert er sich zurück! Ist mein Sender defekt?</span> {#every-time-i-change-switch-mode-in-lua-it-changes-back-is-my-transmitter-broken}

??? Note "Jedes Mal, wenn ich den Schaltermodus in Lua ändere, ändert er sich zurück! Ist mein Sender defekt?"
    Wenn das Lua lädt, weißt du, dass es mit deinem Sender kommuniziert. Der Schaltermodus kann jedoch nur geändert werden, wenn ein Empfänger nicht verbunden ist, was den Anschein erweckt, als würden die Änderungen nicht gespeichert. Dies geschieht, um die Konsistenz zwischen der RX- und TX-Interpretation der aktiv übertragenen Schalterdaten sicherzustellen. Dies ist eine Sicherheitsvorkehrung. Schalte deinen Empfänger aus, warte auf den "Telemetrie Lost"-Aufruf, und die Schaltermodus-Änderung bleibt haften/wird gespeichert. Der Empfänger spricht mit dem Sender, wenn er eingeschaltet ist, um den Handshake über die neuen Einstellungen durchzuführen.

<script src="../../assets/javascripts/admonition-enhancement.js"></script>
