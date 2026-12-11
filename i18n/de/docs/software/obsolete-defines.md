---
template: main.html
description: Archiv entfernter oder ersetzeneter Firmware-Defines mit Entfernungsversionen und Ersatzarten.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note
    Diese Seite enthält alte user_defines.txt, die entfernt oder durch neue Defines ersetzt wurden.

Neue Einträge sollten oben an die Liste angefügt werden, damit der letzte Eintrag hier der älteste ist. Die Reihenfolge jedes Eintrags sollte `[code]definename[/code]` sein, gefolgt vom Originaltext der Dokumentation, endend mit einem eigenen Absatz "**REMOVED** [version] [replacement or reason for removal]".

## Veraltete Defines {#obsolete-defines}

```
USE_DIVERSITY
```
Aktiviert Antennen-Umschalt-Diversity für RX, die sie unterstützen. Kann für Hardware ohne Diversity eingeschaltet bleiben, außer bei DIY-Bauten, die den RF-Schalter nicht bestückt haben.

{++**ENTFERNT** 3.0. Diversity ist jetzt eine Empfänger-Option, die über Lua für Geräte geändert wird, die sie in der Hardware unterstützen.++}

```
DYNPOWER_THRESH_UP=15
DYNPOWER_THRESH_DN=21
```
Ändert die RSSI-Schwellen, die vom Dynamic-Power-Algorithmus verwendet werden. Wenn der RSSI-Gleitdurchschnitt unterhalb von `DYNPOWER_THRESH_UP` dBm von der Empfindlichkeitsgrenze liegt, erhöht der Algorithmus die Leistungsausgabe um eine Stufe. Ebenso wird die Leistung um eine Stufe verringert, wenn der RSSI oberhalb von `DYNPOWER_THRESH_DN` von der Empfindlichkeitsgrenze liegt.

{++**ENTFERNT** 3.0. Der Dynamic-Power-Algorithmus verwendet SNR, das pro Rate definiert ist, daher sind die Schwellen komplizierter als 2 Defines.++}

```
NO_SYNC_ON_ARM
```
**no sync on arm** überträgt keine Sync-Pakete, während scharfgeschaltet ist. Dies ist nützlich für Rennen, da weniger Zeit und Pakete 🗑️ mit dem Senden von Sync-Paketen verschwendet werden (ein Paket alle 5 Sekunden, wenn verbunden). **ABER** wenn du ernsthaft Long Range betreibst ⛰️, lass dies deaktiviert, denn im Fall eines anhaltenden Failsafe kann der Link während des Armed-Seins nicht wiedererlangt werden.

AUX1 ist der Kanal, den ExpressLRS verwendet, um "ARMED" zu erkennen, und diese Funktion geht davon aus, dass ein **niedriger Wert des Arming-Schalters disarmed bedeutet und ein hoher Wert armed**. OpenTX kann deinen Schalter invertieren, wenn du möchtest, dass er mechanisch invertiert ist. Es ist am besten, no sync on arm nicht zu aktivieren, wenn du ExpressLRS zuerst einrichtest, da es eine Quelle der Verwirrung sein kann.

{++**ENTFERNT** 3.0. Ersetzt durch den "Race"-Telemetriemodus, der ebenfalls das Senden von SYNC beim Armed-Sein deaktiviert.++}

```
FEATURE_OPENTX_SYNC
FEATURE_OPENTX_SYNC_AUTOTUNE
```

Diese Funktionen ermöglichen **niedrigere Latenz** 🏃‍♂️ und **Offset** vom OpenTX-Radio zum TX. Die erste ist niedrigere Latenz, die aktiviert bleiben sollte. Die zweite ist experimenteller und kann den Offset vom Radio verringern, indem sie ihn so nah wie möglich an `0` abstimmt, ist aber experimentell (sogar in 1.0) und sollte deaktiviert bleiben.

Beide erfordern [OpenTX `2.3.12`](https://www.open-tx.org/) oder höher. Um es zu installieren, musst du die OpenTX-Companion-Anwendung verwenden.

Nutzer von Deviation-Radios wie etwa jene mit dem T8SG v2/v3 sollten diese Funktion deaktivieren.

Du kannst auch [EdgeTX](https://github.com/EdgeTX/edgetx) verwenden.

{++**ENTFERNT** Nach 2.2.0. Sync-Pakete wurden immer gesendet, unabhängig davon, ob dies aktiviert war, aber der Sync-Offset wäre einfach falsch gewesen, wenn es nicht definiert wäre.++}

```
USE_ESP8266_BACKPACK
```
Dies aktiviert die Kommunikation mit dem **[ESP-Backpack](../hardware/backpack/esp-backpack.md)** für Over-the-Air-Updates (`env:FrSky_TX_R9M_via_WiFi`) 🖥️ und Debugging über WebSocket 🔍. Standardmäßig auskommentiert, muss nicht geändert werden.

{++**ENTFERNT** 2.0-Entwicklung. Ersetzt durch USE_TX_BACKPACK.++}

```
#-DHYBRID_SWITCHES_8
```
Ändert, wie die AUX-Kanäle über die Luft gesendet werden. Die Standardoption ist der Normal-Modus mit 8x 2-Stellung-Niedriglatenz-Schaltern. Das Aktivieren von `HYBRID_SWITCHES_8` ändert dies zu 1x 2-Stellung + 6x 7-Stellung + 1x 16-Stellung, wobei nur die 2-Stellung niedriglatenz ist. Im Normal-Modus werden alle Schalter mit jedem Paket gesendet, im Hybrid-Modus wird nur AUX1 mit jedem Paket gesendet und der Rest wird rotierend durchgeschaltet. Hinweis: Der Schaltermodus muss zwischen RX und TX übereinstimmen. Eine detaillierte Erklärung der Unterschiede zwischen den beiden Optionen findest du unter [Schaltermodi](switch-config.md), aber
  1. Wenn nur Zwei-Stellung-Schalter benötigt werden und sie so schnell wie möglich aktualisiert werden müssen: Normal-Modus
  2. Fast jeder: Hybrid-Modus (ARM auf AUX1 legen)

{++**ENTFERNT** 2.0-Entwicklung, alle Schaltermodi sind über die Lua-Konfiguration verfügbar. HYBRID_SWITCHES_8 ist immer aktiviert/verfügbar.++}

```
#-DENABLE_TELEMETRY
```
Aktiviert erweiterte Telemetrie-Unterstützung. Diese Option muss sowohl auf **TX** als auch auf **RX** aktiviert werden. Die folgenden Telemetrie-Nachrichten werden unterstützt:

* GPS
* BATTERY_SENSOR
* ATTITUDE
* DEVICE_INFO
* FLIGHT_MODE
* MSP_RESP

!!! note
    Erhöhe die Telemetrierate mit dem ExpressLRS-Lua-Script. Erhöhe die Rate, bis die sensor-lost-Warnungen verschwinden. Es ist normal, es auf 1:16 mit 200-Hz-Update-Rate einzustellen.

!!! note
    Es muss zusammen mit **HYBRID_SWITCHES_8** aktiviert werden.

{++**ENTFERNT** 2.0-Entwicklung, ENABLE_TELEMETRY ist immer aktiviert. Erweiterte Telemetrie wird nur gesendet, wenn Telemetrie-Nachrichten vom FC empfangen werden.++}

```
-DUSE_500HZ
```
Dies aktiviert den 500Hz-Modus für 2,4-GHz-Empfänger und -Sender. Der Nachteil ist, dass du den 25Hz-Modus aufgeben musst, um den 500Hz-Modus hinzuzufügen. Es erfordert [OpenTX 2.3.12 oder neuer](https://www.open-tx.org/2021/06/14/opentx-2.3.12), [EdgeTX](https://github.com/EdgeTX/edgetx) oder eine Radio-Firmware, die CRSFShot oder Mixer Sync hat.

{++**ENTFERNT** 1.0.0-RC9, diese Option ist jetzt immer aktiviert und wiederum wurde 25Hz gestrichen/entfernt.++}

```
-DUSE_UART2
```
Dies aktiviert die Integration mit Jyes **[FENIX-rx5805-pro-diversity-Modul](https://github.com/JyeSmith/FENIX-rx5808-pro-diversity)**

{++**ENTFERNT** Irgendwo im 1.0.0-RC-Zyklus. Funktion entfernt.++}

```
-DFAST_SYNC
```
Eine Option, die schnelleres initiales Synchronisieren hinzufügt, indem sie ändert, wie lange der Empfänger in jedem Modus auf eine Verbindung wartet, während er nicht verbunden ist. Diese Option ist jetzt der Standard, aber das Deaktivieren kann helfen, bei niedrigeren Paketraten (50Hz und darunter) zu synchronisieren.

{++**ENTFERNT** 1.0.0-RC2 initiale Sync ersetzt durch eine vollständige FHSS-Perioden-Wartezeit++}

````
#-DR9M_UNLOCK_HIGHER_POWER
````
{++**ENTFERNT** 1.0.0-RC1 ersetzt durch generisches `-DUNLOCK_HIGHER_POWER`++}

```
#-DARM_CHANNEL=AUX1
```
Wenn du einen anderen Kanal als den Standard verwendest, musst du 🔥 bearbeiten (oder du kannst möglicherweise den Sync nicht sicher erlangen - der Standard ist in `#DARM_CHANNEL` als AUX1 aufgeführt, was Kanal 5 ist).

HINWEIS Diese Funktion geht davon aus, dass ein niedriger Wert des Arming-Schalters disarmed bedeutet und ein hoher Wert armed. Wenn du den Arming-Schalter umgekehrt hast, funktioniert sie nicht korrekt und der Link wird nicht hergestellt. Aus diesem Grund ist es vielleicht am besten, no sync on arm nicht zu aktivieren, wenn du ExpressLRS zuerst einrichtest, da es eine Quelle der Verwirrung sein kann.

{++**ENTFERNT** 1.0.0-RC1 AUX1 ist jetzt **immer** der Arming-Schalter, nicht mehr konfigurierbar++}

```
#-DLOCK_ON_50HZ
```
`LOCK_ON_50HZ` sperrt den RX ab dem Hochfahren im `50Hz`-Modus. (Nur für Long Range empfohlen und teilweise überflüssig mit der vorherigen Funktion.) In [Pull 143](https://github.com/ExpressLRS/ExpressLRS/pull/143) zusammengeführt

{++**ENTFERNT** 1.0.0-RC1 nicht sicher, warum dies entfernt wurde++}

```
-DAUTO_WIFI_ON_BOOT
```
{++**ENTFERNT** 1.0.0-RC1 ersetzt durch `-DAUTO_WIFI_ON_INTERVAL=X`++}
