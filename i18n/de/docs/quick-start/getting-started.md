---
template: main.html
description: Starte hier dein ExpressLRS-Erlebnis! Dies ist die umfassendste Anleitung, damit du mit ExpressLRS fliegen kannst.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Lass dich informieren!"
    Das ExpressLRS-Team arbeitet eng mit Herstellern zusammen, um Hardware zu prüfen und zu testen.  Erst nach dem Testing wird ein spezifisches ExpressLRS-Configurator-Target hinzugefügt.

    Hardware, die nicht im ExpressLRS-Configurator zu finden ist, bedeutet, dass die Hardware die Anforderungen nicht bestanden hat oder der Hersteller sich entschieden hat, nicht mitzuarbeiten.  In diesem Fall sollte der Hersteller für Technischen Support kontaktiert werden.

    Generische Targets sind für Pre-Production- oder DIY-Hardware gedacht. Off-the-shelf-Hardware sollte Hardware-spezifische Targets verwenden.

    TL;DR: Prüfe den Configurator vor dem Kauf, und unterstütze Hersteller, die Open Source und das ExpressLRS-Projekt unterstützen. 

## Willkommen zur Schnellstart-Anleitung {#welcome-to-the-quick-start-guide}

### Voraussetzungen {#prerequisites}

Du solltest dich damit auskennen, dich durch die Firmware deines Radio-Handsets (OpenTX/EdgeTX) zu bewegen und Modelle einzurichten, da die Anleitung auf dieser Website hauptsächlich die Einrichtung deines Radios abdeckt, damit du ExpressLRS nutzen kannst.
    
Ebenso solltest du dich mit deiner Flugcontroller-Firmware (Betaflight, INAV usw.) auskennen, da die Anleitung nur abdeckt, wie du deinen ExpressLRS-Empfänger für die Zusammenarbeit mit deiner Flugcontroller-Firmware einrichtest.

### Was sollte ich zuerst tun? {#what-should-i-do-first}

Du hast also deine ExpressLRS-Hardware bekommen, sei es ein neues Radio-Handset mit einem internen ExpressLRS-Modul oder ein externes ExpressLRS-Modul; und einen Satz ExpressLRS-Empfänger in einem Bundle oder eine BNF-Drohne mit bereits verdrahtetem Empfänger. Wo fängst du an?

Hier ist unsere Empfehlung:

=== "Transmitter Side"
    1. [Richte dein Radio ein](transmitters/tx-prep.md)
    2. [Prüfe die TX-Firmware-Version](transmitters/firmware-version.md)
    3. [Aktualisiere das TX-Modul](transmitters/updating.md)

=== "Receiver Side"
    1. [Verdrahte deinen Empfänger](receivers/wiring-up.md)
    2. [Konfiguriere deinen Flugcontroller](receivers/configuring-fc.md)
    3. [Prüfe die Empfänger-Firmware-Version](receivers/firmware-version.md)
    4. [Aktualisiere die Empfänger-Firmware](receivers/updating.md)

Nach beiden kannst du mit dem Folgenden fortfahren:

- [Binden](binding.md)
- Mache den [Bench-Test](pre-1stflight.md#bench-test)
- Andere [Radio- und Flugcontroller-Konfiguration](pre-1stflight.md)
- Flieg!

### So verwendest oder navigierst du durch die Anleitung {#how-to-use-or-navigate-through-the-guide}

![Anleitungstruktur](../assets/images/PageOrder.png){ align=right }

<br />
Diese Benutzeranleitung ist so organisiert, dass sie sowohl neuen als auch erfahrenen Nutzern des Systems gerecht wird. Das Navigationsmenü links beginnt damit, den ExpressLRS-Configurator zu installieren, gefolgt von einer Erklärung der verfügbaren Optionen, Schritten für Radio und TX-Modul, FC- und Empfänger-Einrichtung, einer "Bevor du fliegst"-Seite und einer Troubleshooting-Seite.

<br clear="right" />

Du kannst auch die unten gezeigte Footer-Navigation benutzen, um diese Schritte durchzugehen:

<figure markdown>
![Footer-Navigation](../assets/images/FooterNav.png)
</figure>

Für eine spezifische Hardware-Flash-Anleitung befinden sich die Seiten entweder in den Abschnitten Empfänger aktualisieren oder Sender aktualisieren, semi-alphabetisch organisiert. 

<figure markdown>
![Menü Empfänger aktualisieren](../assets/images/menusectionUpdatingReceivers.png)
</figure>

<figure markdown>
![Menü Sender aktualisieren](../assets/images/menusectionUpdatingTransmitters.png)
</figure>

Du kannst auch die Suchleiste für jedes Thema oder jede gesuchte Info verwenden:

<figure markdown>
![Suchleiste](../assets/images/SearchBar.png)
</figure>

Längere Seiten haben ein **Inhaltsverzeichnis**-Menü auf der rechten Seite der Seite.

![Suchleiste](../assets/images/website-tabbed.png){ align=right }

<br />

Jede für ein Gerät verfügbare Update-Methode kann durch Klicken auf ihren jeweiligen Tab erreicht werden.

<br clear="right">

Wir hoffen, diese Seiten helfen dir, mit ExpressLRS zu starten und eines der besten und innovativsten RC-Links im Hobby zu erleben.

Wenn du andere Fragen oder Bedenken hast oder weitere Hilfe brauchst, die nicht von dieser Anleitung abgedeckt wird, besuche unseren Discord-Kanal!

[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button .md-button--primary .center-block }

## Wo sind die Video-Anleitungen? {#where-are-the-video-guides}

Aufgrund des aktuellen schnellen Entwicklungstempos werden Video-Anleitungen oft schneller veraltet als beabsichtigt. Spezifische Hardware-Anleitungen verwenden manchmal Pre-Release-Firmware-Targets oder Targets, die für andere Hardware gedacht sind, was verwirren kann, wenn spezifische Firmware-Targets hinzugefügt werden. 

Bald werden wir einen separaten Video-Bereich hinzufügen, aber vorläufig bist du auf dich gestellt, bis wir hochqualitative, relevante und anwendbare Anleitungen finden. Bitte beachte das Veröffentlichungsdatum dieser Videos, um sicherzustellen, dass sie noch relevant sind.
