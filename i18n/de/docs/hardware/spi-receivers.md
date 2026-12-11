---
template: main.html
description: All-in-one-Flugcontroller wurden mit ExpressLRS-Empfängern unter Verwendung einer SPI-Verbindung veröffentlicht.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

!!! note "Unterstützte RF-Modi"
    SPI-Empfänger unterstützen **NICHT** D(D250, D500), F(F500, F1000) und Full Res(100Hz Full Res, 333Hz Full Res) Modi (Paketraten) und werden sich daher in einem dieser Modi nicht binden oder mit einem TX-Modul synchronisieren.

    Du musst eine dieser Paketraten mit einem SPI-Empfänger verwenden: 50Hz, 150Hz, 250Hz, 500Hz.
	
	**Update** Betaflight 4.5.1 und neuer unterstützen jetzt FLRC-Modi (F500,F1000) für SPI-Empfänger. F1000 wird für FCs mit F411-MCUs *nicht* empfohlen. 

Ein paar Flugcontroller und AIOs wurden mit verbauten ExpressLRS-Empfängern veröffentlicht, die SPI statt eines regulären UART verwenden. Das bedeutet, dass du einen kompakteren und leichteren Whoop oder nano-Long-Range-Rig bauen kannst, ohne einen externen Empfänger zu brauchen. Weitere dieser Flugcontroller kommen in die Läden.

Da der ExpressLRS-Code "eingebacken" in die Flugcontroller-Firmware ist, anstatt einen zweiten Mikrocontroller zu verwenden, können diese nicht auf die gleiche Weise aktualisiert werden wie externe UART-basierte Empfänger. 

!!! info HINWEIS
    Du kannst den ExpressLRS-Configurator nicht verwenden, um diese FCs zu aktualisieren. Du musst die Flugcontroller-Software aktualisieren, z. B. Betaflight.

SPI-Empfänger-Kompatibilität mit ExpressLRS v3.x *erfordert*, dass dein Flugcontroller mit [Betaflight 4.4.0](https://github.com/betaflight/betaflight/releases/tag/4.4.0) oder neuer geflasht ist. Wenn du [Betaflight 4.3.0](https://github.com/betaflight/betaflight/releases/tag/4.3.0) oder [Betaflight 4.3.1](https://github.com/betaflight/betaflight/releases/tag/4.3.1) laufen hast, wird dein Empfänger nur mit ExpressLRS v2.x funktionieren. Bitte aktualisiere auf Betaflight 4.4 oder neuer für ExpressLRS-v3.x-Kompatibilität. 


Als Vorbereitung für das Update solltest du eine Kopie deines `diff all`-Dumps speichern. Gehe einfach in den CLI-Tab des Betaflight-Configurators und führe den Befehl `diff all` aus, dann drücke enter. Ein Haufen Text erscheint auf dem Bildschirm. Klicke unten auf der Seite auf die Schaltfläche **Save to File** und navigiere zu dem Ordner, in dem die Datei gespeichert werden soll. Klicke schließlich auf `Save`, nachdem du Notizen zu Ordner und Dateinamen der Textdatei gemacht hast. Du wirst später zu dieser Datei navigieren müssen, außerdem wenn du deine Einstellungen auf dem Flugcontroller schon angepasst hast, wie Rates, PID-Tune, OSD.

Verwende den neuesten [Betaflight-Configurator](https://github.com/betaflight/betaflight-configurator/releases), navigiere zu `Firmware Flasher` und wähle das neueste [Betaflight-Release](https://github.com/betaflight/betaflight/releases/). Je nach deinem AIO-Board unterscheidet sich das Target. Betaflight-Targets für FCs mit SPI-Empfängern enden meistens auf `SX1280`. Beispiele:

* Happymodel AIO: `CRAZYBEEF4SX1280`
* BetaFPV AIO: `BETAFPVF4SX1280`

Wenn dein Flugcontroller-Modell nicht in der obigen Liste ist, frag deinen Flugcontroller-Hersteller nach Details.

!!! info HINWEIS
    Der Happymodel Mobula6 900MHz AIO mit dem CrazyF4 ELRS FC (Target: CRAZYBEEF4DX) verwendet keinen SPI-ExpressLRS-Empfänger. Prüfe stattdessen die Seite für [ES915RX](../quick-start/receivers/hmes900.md#updating-your-receiver-firmware-es915rxes868rx).
    
    Ebensowenig ist der [v2.0 BetaFPV F4 1S 5A](https://betafpv.com/collections/brushless-flight-controller/products/f4-1s-5a-aio-brushless-flight-controller-elrs-2-4g) mit einem UART-basierten ExpressLRS-Empfänger ausgestattet und verwendet nicht die SPI-ExpressLRS-Implementierung. Verwende das Device-Target `BETAFPV AIO 2400 RX`.

Wenn du Windows verwendest und das Flashen nicht zu starten scheint, musst du möglicherweise die Treiber mit einem Tool wie [ImpulseRC Driver Fixer](https://github.com/ImpulseRC/ImpulseRC_Driver_Fixer) korrigieren. Diese Tools und andere Treiber sind auch im Welcome-Tab des Betaflight-Configurators verlinkt.

<figure markdown>
![BF-Einstellungen](../assets/images/BetaflightConfiguratorTools.png)
</figure>

Sobald geflasht, musst du dich verbinden und die Einstellungen aus dem von dir gespeicherten `diff all` wiederherstellen. Gehe in den CLI-Tab des Betaflight-Configurators und drücke die Load-From-File-Schaltfläche. Wähle die `diff all`-Datei, die du zuvor erstellt hast, und drücke execute. Wenn Fehler auftraten, musst du manuell den Befehl `save` eingeben und enter drücken. Der Betaflight-Configurator sollte die Verbindung trennen. Nach dem Wiederverbinden überprüfe deine Betaflight-Einstellungen (zum Beispiel Receiver Type und Protocol im Receiver-Tab; sie sollte auf `SPI Receiver` gesetzt sein, mit Provider als `ExpressLRS`).

Seit Betaflight 4.4 (mit Betaflight-Configurator-Version 10.9.0 oder neuer) kann deine ExpressLRS-Binding-Phrase direkt auf dem Receiver-Tab im Betaflight-Configurator gesetzt werden.

<figure markdown>
![BF-Einstellungen](../assets/images/SPIReceiverSetupBF4.4.png)
</figure>
Richtige Konfiguration des Betaflight-Receiver-Tabs für ExpressLRS-SPI-Empfänger. Receiver Mode (1) sollte auf SPI RX gesetzt sein. SPI Bus Receiver Provider (2) sollte auf EXPRESSLRS gesetzt sein. Gib deine Binding Phrase in das Feld (3) ein und sie wird in UID-Bytes (4) konvertiert und in deine Betaflight-Konfiguration gespeichert. Du kannst diese Gelegenheit auch nutzen, um Telemetrie (5) zu aktivieren, wenn gewünscht, und sicherstellen, dass RSSI_ADC (6) und RSSI Channel (7) wie abgebildet deaktiviert sind. 

## Alternative Binding-Prozeduren {#alternate-binding-procedures}

Es gibt zwei Möglichkeiten, den Empfänger zu binden, wie unten zu sehen

### Button-Binding {#button-binding}

Versetze den Empfänger in den Bind-Modus mit einer dieser Prozeduren:

- "Bind"-Schaltfläche im Betaflight-Configurator, Receiver-Seite (wenn nicht zu finden, aktualisiere die Betaflight-Firmware).
- Gib mit der CLI `bind_rx` ein und drücke einmal enter.
- Drücke den Bind-Knopf auf dem Flugcontroller.
- Gib mit der CLI `set expresslrs_uid = 0` ein, drücke einmal enter, dann save und reboot

Sobald sich der SPI-Empfänger im Bind-Modus befindet (angezeigt durch zwei sofortige Blinks gefolgt von einer kurzen Pause), führe das [ExpressLRS-Lua-Script](../quick-start/transmitters/lua-howto.md) in deinem Handset aus und drücke die Option `Bind`. RX und TX sollten jetzt gebunden sein (angezeigt durch eine DURCHGÄNGIGE LED auf dem Flugcontroller).

**Bitte beachte die Reihenfolge: RX zuerst, TX zweites.**

Video-Tutorial (Dank an @JyeSmith):

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/U2sxqx2oT4k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

### Binding-Phrase via CLI {#binding-phrase-via-cli}

Die Binding Phrase wird zu 6 Bytes als Zahlen gehasht. Diese 6 Bytes werden als UID-Bytes bezeichnet. 
UID-Bytes werden für das Binding in die Betaflight-CLI eingegeben. Bitte [siehe unten](#setting-binding-phrase) für Anweisungen. 

!!! info HINWEIS
    Wenn du über den ExpressLRS-Configurator oder über VS Code baust, notiere die UID-Bytes aus dem Build-Log. Du kannst auch den [Generator unten](#uid-byte-generator) verwenden, um deine UID-Bytes aus deiner Binding Phrase zu erhalten.

<figure markdown>
![UID-String](../assets/images/UIDsource.png)
</figure>

#### UID-Byte-Generator {#uid-byte-generator}

Binding Phrase:

<div class="bp-wrapper">
  <input class="md-input bp-input" type="text" placeholder="expresslrs" />
</div>

!!! info "Wird nicht aktualisiert?"
    Wenn sich die Felder unten nicht aktualisieren, während du oben deine Binding Phrase eintippst, aktualisiere oder lade diese Seite in deinem Browser neu.

UID-Bytes
```
```

### Model ID {#model-id}

Um die aktuelle Model ID über Betaflight zu setzen oder abzurufen, musst du die CLI verwenden:
- Neue Model ID setzen: `set expresslrs_model_id = N`
- Aktuelle Model ID abrufen: `get expresslrs_model_id`

#### Setzen der Binding Phrase {#setting-binding-phrase}
Gehe zur Betaflight-CLI und gib die folgenden Befehle ein.
```
```

<script type="text/javascript" src="//unpkg.com/crypto-js@4.1.1/crypto-js.js"></script>
<script type="text/javascript">
  window.addEventListener("load", (event) => {
    initBindingPhraseGen();
  });
</script>

Wie oben zu sehen unterstützt der Betaflight-Configurator 10.9.0 auch das direkte Eingeben der Binding Phrase im Receiver-Tab. Er generiert die UID-Bytes für dich. Ein Klick auf `Save and Reboot` speichert die Binding Phrase in der Flugcontroller-Konfiguration.

!!! note "Unterstützte RF-Modi"
    SPI-Empfänger unterstützen **NICHT** D(D250, D500), F(F500, F1000) und Full Res(100Hz Full Res, 333Hz Full Res) Modi (Paketraten) und werden sich daher in einem dieser Modi nicht binden oder mit einem TX-Modul synchronisieren.

## Danksagungen {#acknowledgments}

Die SPI-ExpressLRS-Implementierung wäre ohne die Arbeit und den enormen Einsatz der folgenden Entwickler nicht möglich gewesen:

- Paweł Stefanski ([@phobos-](https://github.com/phobos-))
- Dominic Clifton ([@hydra](https://github.com/hydra))
- Hans Christian Olaussen ([@klutvott123](https://github.com/klutvott123))
- Steve Evans ([@SteveCEvans](https://github.com/SteveCEvans))
- ctzsnooze ([@ctzsnooze](https://github.com/ctzsnooze))
