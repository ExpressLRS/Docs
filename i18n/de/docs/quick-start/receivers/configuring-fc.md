---
template: main.html
description: Konfiguriere deinen Flugcontroller für ExpressLRS mit Hilfe dieser Anleitung.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Serieller RX-Setup {#serial-rx-setup}

Sobald du deinen Empfänger mit deinem Flugcontroller [verdrahtet](wiring-up.md) hast, musst du den UART für Serial RX einrichten. Dies wird normalerweise auf dem Ports-Tab deines Flugcontroller-Configurators erledigt.

Im Beispiel unten ist der Empfänger an UART1 verdrahtet (TX1- und RX1-Pads), daher sollte die Serial-RX-Spalte auf UART1 im Ports-Tab aktiviert sein.

!!! note HINWEIS
    Dies ist NUR ein Beispiel. Setze deine Ports entsprechend, wie deine Peripheriegeräte, einschließlich des Empfängers, [verdrahtet](wiring-up.md) sind.

<figure markdown>
![Ports Tab](../../assets/images/PortsTab.png)
<figcaption>Beispielhafte Betaflight-Serial-RX-Konfiguration</figcaption>
</figure>

<figure markdown>
![INAV Ports](../../assets/images/FC-portsconfig-INAV.png)
<figcaption>Beispielhafte INAV-Serial-RX-Konfiguration</figcaption>
</figure>

## Serielles Empfängerprotokoll {#serial-receiver-protocol}

UART-basierte ExpressLRS-Empfänger verwenden das CRSF-Serielle-Protokoll, um mit einem Flugcontroller zu kommunizieren.

Folge den Schritten unten, um dein serieles Empfängerprotokoll einzurichten:

1. Navigiere zum ++"Receiver"++-Tab auf deinem Flugcontroller-Configurator.

2. Setze `Receiver Mode` oder `Receiver Type` auf {==Serial==}.

3. Setze `Serial Receiver Provider` auf {==CRSF==}.

4. Setze `Telemetry` auf {==Enabled==}.
    - Bei INAV findest du `Telemetry` unter dem ++"Configuration"++-Tab.

5. Stelle sicher, dass du `RSSI Channel` auf {==Disabled==} setzt, wenn du ein Analog-FPV-System oder ein FPV-System mit MSP-DisplayPort- oder "Canvas Mode"-Unterstützung verwendest.
    - Stelle außerdem sicher, dass `RSSI ADC` auf {==Disabled==} ist.


!!! Note
    Die Position oder Beschriftungen dieser Einstellungen können sich von Version zu Version deines Flugcontroller-Configurators ändern. Siehe die Benutzerhandbücher deines Flugcontroller-Configurators.

<figure markdown>
![Conf Tab](../../assets/images/ConfigurationTab.png)
</figure>

<figure markdown>
![INAV Config](../../assets/images/FC-rxconfig-INAV.png)
</figure>

<figure markdown>
![INAV Config](../../assets/images/FC-config-INAV.png)
</figure>

## Software-Inversion und Duplex-Modi {#software-inversion-and-duplex-modes}

Das CRSF-Protokoll erfordert ein vollständiges UART-Paar, uninvertiert und im Full-Duplex-Modus. Um diese Einstellungen zu prüfen, benutze den ++"CLI"++-Tab deines Flugcontroller-Configurators und führe `get serialrx` aus.

- `serialrx_inverted` sollte **OFF** sein; konfiguriere es mit `set serialrx_inverted = off`.
- `serialrx_halfduplex` sollte **OFF** sein; konfiguriere es mit `set serialrx_halfduplex = off`.
- Vergiss nicht, `save` zu verwenden, sobald du damit fertig bist, diese einzurichten.

!!! important
    Schließe deinen Flugcontroller-Configurator, sobald du ihn für ExpressLRS eingerichtet hast. Offen gelassen könnte er verhindern, dass die nächsten Schritte ordnungsgemäß abgeschlossen werden, insbesondere das Flashen über Passthrough. Du musst den FC auch vom USB trennen, bevor du mit den nächsten Schritten fortfährst, um die Verbindung zu aktualisieren.

Mit deinem konfigurierten Flugcontroller kannst du nun zum nächsten Schritt übergehen: [Prüfen der RX-Firmware-Version](./firmware-version.md).