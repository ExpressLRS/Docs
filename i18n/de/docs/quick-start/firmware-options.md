---
template: main.html
description: Richte deine ExpressLRS-Geräte ein, wie es für dich passt! Passe deine Empfänger und Sender-Module mit den Firmware-Optionen an deine Bedürfnisse an.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

Diese Seite erklärt nur die wichtigsten Optionen im ExpressLRS-Configurator, die du für deine Ersteinrichtung brauchen könntest. Für eine vollständige Beschreibung **aller** verfügbaren Optionen siehe die [User-Defines-Seite](../software/user-defines.md).

Einige dieser Optionen sind sowohl auf TX- als auch auf RX-Targets vorhanden. Es ist wichtig, dass diese Optionen sowohl am TX-Modul als auch am Empfänger übereinstimmen, damit sie binden können. `team2400` und `team900` teilen sich ebenfalls einige Optionen, und einige Optionen sind einzigartig für dieses Frequenzband. Unten sind die gängigen Optionen dargestellt, die auf den `team2400`- bzw. `team900`-Sendern verfügbar sind.

<figure markdown>
![2400 TX-Optionen](../assets/images/ConfigurationOptions2400tx.png)
</figure>

<figure markdown>
![900 TX-Optionen](../assets/images/ConfigurationOptions900tx.png)
</figure>

## Regulatory Domains {#regulatory-domains}
```
Regulatory_Domain_AU_915
Regulatory_Domain_EU_868
Regulatory_Domain_IN_866
Regulatory_Domain_FCC_915

Regulatory_Domain_ISM_2400
Regulatory_Domain_EU_CE_2400
```
Dies ist eine relativ einfache - aktiviere die Regulatory Domain, in der du dich befindest, um den zu verwendenden Frequenzbereich auszuwählen.

EU-Regulatory-Domains sind jetzt LBT-konform!

## Binding Phrase {#binding-phrase}

Das Eingeben einer Binding-Phrase erlaubt dir, den Binding-Schritt mit deinen Empfängern zu überspringen-- du möchtest dies gesetzt haben. Jeder Sender, der die gleiche Binding-Phrase verwendet, verbindet sich mit jedem Empfänger mit der gleichen Binding-Phrase, also sei einzigartig. Beschränke dich auf alphanumerische Phrasen, die dem lateinischen Alphabet entsprechen. Empfänger, die mit Firmware-Builds geflasht wurden, bei denen die Binding-Phrase nicht aktiviert ist, erfordern das Binding mit der traditionellen [Binding-Methode](binding.md).

## Netzwerk-Optionen {#network-options}

```
HOME_WIFI_SSID
HOME_WIFI_PASSWORD
```
Setze diese, damit der "WiFi Update"-Modus versucht, sich mit diesen Zugangsdaten mit einem bestehenden WiFi-Netzwerk zu verbinden. Konfiguriere sie mit den WiFi-Einstellungen für den Ort, an dem du deine Firmware flashen wirst, um den Schritt des Wechselns der WiFi-Netzwerke auf deinem Computer oder Handy während des Flash-Prozesses zu sparen. Wenn das Gerät nicht mit diesem Netzwerk verbinden kann, erstellt es sein eigenes Netzwerk.

## Andere Optionen {#other-options}

```
UNLOCK_HIGHER_POWER 
```
Aktiviert höhere Sendeleistung für Geräte, die sie unterstützen - aber sie könnten sich dabei vielleicht selbst durchbrennen, um dir die Leistung zu geben. Aktiviere es nicht, ohne zuerst deine Kühlkonfiguration zu verbessern oder zu überprüfen, dass das Gerät nicht überhitzt, wenn es mit deiner gewählten Leistung läuft.

```
UART_INVERTED
```
Dies funktioniert **nur** mit ESP32-basierten Sendern. **Fast alle Handsets** erfordern `UART_INVERTED` aktiviert, wie z. B. den FrSky QX7, TBS Tango 2 und RadioMaster TX16S. Für T8SG V2 oder Deviation-Firmware schalte diese Einstellung aus.

## Nur-Empfänger-Optionen {#receiver-only-options}

<figure markdown>
![2400 RX-Optionen](../assets/images/ConfigurationOptions2400rx.png)
</figure>

<figure markdown>
![900 RX-Optionen](../assets/images/ConfigurationOptions900rx.png)
</figure>

!!! attention Hinweis
    Die Konfiguration der Empfänger sollte mit der Konfiguration des Sender-Moduls übereinstimmen, damit Sync/Binding zwischen den Geräten stattfinden kann.

Die meisten der oben für die Sender-Module aufgeführten Optionen gelten auch für Empfänger. Die folgenden sind Optionen, die spezifisch für Empfänger sind und die du brauchen könntest.

### Ausgangsinvertierung {#output-inverting}

```
RCVR_INVERT_TX
```
Wenn du einen Flugcontroller verwendest, der **nur** einen RXI-/SBUS-Pad (RX invertiert) hat, schalte diese Option ein, um den CRSF-Ausgang des Empfängers zu invertieren, um diesen Pad verwenden zu können. Dies konvertiert den Ausgang nicht zu SBUS, es ist invertiertes CRSF, daher sollte CRSF weiterhin das im Flugcontroller-Software gewählte Empfängerprotokoll sein. Nur ESP-basierte Empfänger.

```
USE_R9MM_R9MINI_SBUS
```
Nur beim R9MM/R9Mini ändert dies den Pin, der für den CRSF-Ausgang des Empfängers verwendet wird, von den zwei seitlichen Pins (A9 und A10) zu dem auf dem RX mit "SBUS" beschrifteten Pin, der invertiert ist. Ähnlich wie `RCVR_INVERT_TX` konvertiert dies den Ausgang nicht zum SBUS-Protokoll, daher sollte CRSF weiterhin das im Flugcontroller-Software gewählte Empfängerprotokoll sein.

## Soll ich diese ein/aus schalten? {#should-i-turn-these-offon}

```
NO_SYNC_ON_ARM
```
Sync-Pakete sind ein Paket alle 5 Sekunden, wenn scharfgeschaltet (armed). Lasse dies aus, außer der Telemetrie-Ratio ist Off, denn du kannst dich nach einem Failsafe während des Armens nicht wieder verbinden, wenn dies aktiv ist.

```
LOCK_ON_FIRST_CONNECTION
```
Hält den Empfänger auf der letzten Paketrate, auf der er war, wenn er failsafert, anstatt zur Wiederverbindung jede Paketrate zu versuchen. Sollte aktiviert bleiben.

## Vollständige Liste {#full-list}

Für eine vollständige Liste der User Defines gehe zur [User-Defines-Seite](../software/user-defines.md).

**Fertig! Es ist Zeit, die Firmware auf deinem Sender zu flashen**
