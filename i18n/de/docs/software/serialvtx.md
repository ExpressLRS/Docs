---
template: main.html
description: Serielle VTX-Steuerung
title: Serial VTX
---

![Software-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note HINWEIS
    SmartAudio/Tramp sind locker definierte Protokolle mit Edge Cases, Fehlauslegungen und schäbigen Klon-Implementierungen. ExpressLRS *beabsichtigt nicht*, die allermeisten VTX zu unterstützen. SmartAudio wurde auf einem TBS Unify Pro32 HV getestet und Tramp auf einem ImmersionRC Tramp HV, und beide wurden mit OpenVTX getestet. Es könnte auf anderer Hardware funktionieren, aber es ist nicht garantiert, und es werden keine Änderungen vorgenommen, um kaputte Implementierungen zu berücksichtigen.

!!! note HINWEIS
    ESP32 ist die einzige unterstützte Plattform für SmartAudio/Tramp zum jetzigen Zeitpunkt; ESP8266-Empfängern fehlt die notwendige UART-Funktionalität, um dies richtig zu tun, und sie werden nicht unterstützt.

## Beschreibung {#description}

ExpressLRS unterstützt jetzt die Steuerung eines externen Videosenders durch die SmartAudio/Tramp-Protokolle. Dies ist eine leistungsstarke Funktion für PWM+FPV-Nutzer, die keinen Flugcontroller haben, um ihre VTX-Einstellungen zu verwalten.

## Hardware-Anforderungen {#hardware-requirements}

Serielle VTX-Steuerung erfordert mindestens einen sekundären UART-TX-Pin, der an deinem ESP32-basierten Empfänger zugewiesen ist, wie zum Beispiel dem RadioMaster RP4TD oder dem BetaFPV SuperP. Du musst vielleicht einen Pin als Serial TX zuweisen, indem du den "Other devices"-Abschnitt des Lua-Scripts oder die [RX-Web-UI](../quick-start/webui.md) verwendest, falls noch nicht eingerichtet.

## Software-Anforderungen {#software-requirements}

Stelle sicher, dass dein Sendermodul und dein Empfänger auf dem neuesten Release-Stand sind; folge dem [Firmware-Update-Leitfaden](../quick-start/getting-started.md) für detaillierte Anweisungen.

Die Mindestversion für diese Funktion ist:
- Empfänger-Firmware: `3.5.0`

## Einrichten der seriellen VTX-Steuerung (via Lua) {#setting-up-serial-vtx-control-via-lua}

1. Öffne das ExpressLRS-LUA-Script, scrolle nach unten und wähle `Other Devices`, dann wähle deinen Empfänger.

1. Wähle `Output Map` und weise einen verfügbaren `Output Ch` als `Serial2 TX` zu.

1. Wähle "BACK", um zum Haupt-RX-Menü zurückzukehren

1. Wähle `Protocol2` und setze es auf `SmartAudio` oder `Tramp`. Dies konfiguriert den RX, SmartAudio oder Tramp auf dem zuvor gewählten Pin auszugeben.

1. Verdrahte den gewählten `Output Ch` mit dem SmartAudio- oder Tramp-Pin deines Videosenders

1. Wähle "BACK", um zum Haupt-Lua-Menü zurückzukehren

1. Du kannst jetzt die ExpressLRS-[VTX-Administrator](../quick-start/transmitters/lua-howto.md#vtx-administrator)-Funktion verwenden, um deinen VTX zu steuern

## Implementierungsdetails {#implementation-details}

ExpressLRS beabsichtigt nicht, vollständige VTX-Steuerung zu unterstützen, und insbesondere nicht die "VTX Table"-Funktionalität. Zu diesem Zweck sind hier einige der Implementierungsentscheidungen, die wir bei der Unterstützung von SmartAudio/Tramp getroffen haben

### Bänder/Kanäle {#bandschannels}

Nur die Bänder A/B/E/F/R/L und die Kanäle 1-8 werden unterstützt. Benutzerdefinierte Frequenzen und Nicht-5,8GHz-VTX funktionieren nicht, und wir haben kein Interesse daran, sie zum Laufen zu bringen.

### Bidirektionalität {#bidirectionality}

Diese Protokolle unterstützen Methoden, um die Einstellungen auf dem VTX zu bestätigen und sie auf dem steuernden Gerät (Flugcontroller, RX) zu aktualisieren. Unsere Implementierung ist nur einweg.

### SmartAudio-Leistungsstufen {#smartaudio-power-levels}

SmartAudio hat 3 verschiedene Möglichkeiten, eine Leistungsstufe anzugeben: einen rohen DAC-Ausgangswert, eine Leistungsausgabe in dBm oder eine "Leistungsstufe", beginnend bei 0. Wir haben uns entschieden, die dritte Option zu implementieren.

Hier ist das Ergebnis auf einem Unify Pro32 HV

| VTX-Administrator "Pwr Lvl" | Ausgangsleistung in dBm | Ausgangsleistung in mW |
|-----------------------------|---------------------|--------------------|
| 1                           | 14                  | 25                 |
| 2                           | 23                  | 200                |
| 3                           | 27                  | 500                |
| 4                           | 29                  | 800                |

### SmartAudio-Pit-Modus {#smartaudio-pit-mode}

SmartAudio hat wieder 3 verschiedene Möglichkeiten, etwas zu tun: Der Pit-Modus kann als "in-range", "out-range", **beides gleichzeitig** und ein running-oder-nicht-Flag angegeben werden (was genau umgekehrt dokumentiert ist, als es tatsächlich funktioniert). Es ist schwierig, den "richtigen" Weg zum Betreten/Verlassen des Pit-Modus zu bestimmen, und er hat sich im Test nie so verhalten, wie ich erwartet hatte. YMMV.

### Tramp-Leistungsstufen {#tramp-power-levels}

ImmersionRC Tramp geht einen völlig anderen Ansatz bei Leistungsstufen; sende einfach die Ausgangsleistung, die du in mW willst. Leider stimmt das nicht mit unserem "Pwr Lvl"-Ansatz aus dem VTX Administrator überein, also mussten wir willkürlich einige Ausgangsleistungsstufen bestimmen. ImmersionRC-Hardware unterstützt nur die ersten 5; die letzten 3 sind "YMMV"-Optionen für "andere" Videosender, die das Tramp-Protokoll unterstützen.

| VTX-Administrator "Pwr Lvl" | Ausgangsleistung in mW                   |
|-----------------------------|-------------------------------------------|
| 1                           | 10                                        |
| 2                           | 25                                        |
| 3                           | 200                                       |
| 4                           | 400                                       |
| 5                           | 600                                       |
| 6                           | 1000 (von ImmersionRC Tramp nicht unterstützt) |
| 7                           | 1600 (von ImmersionRC Tramp nicht unterstützt) |
| 8                           | 3000 (von ImmersionRC Tramp nicht unterstützt) |