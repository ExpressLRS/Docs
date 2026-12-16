---
template: main.html
description: ExpressLRS kann eine pro-Modell-Konfiguration beibehalten, sodass du deine Einstellungen nicht jedes Mal anpassen musst, wenn du im Radio das Modell wechselst.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Modellkonfiguration {#model-configuration}

ExpressLRS speichert separate Konfigurationen für jede CRSF-Empfängernummer, die in OpenTX/EdgeTX konfiguriert ist. Dies kann mit oder ohne Model Matching verwendet werden.

Wenn zum Beispiel (ohne Model Match) eine einzelne Drohne für Long-Range und Freestyle verwendet wird, können ihre RF-Parameter schnell gewechselt werden, indem das Modell im Radio geändert wird. 

Umgekehrt stellt das Aktivieren von Model Match sicher, dass der Empfänger nur dann Steuersignale ausgibt, wenn die Empfänger-Nummer und die Model-Match-Nummer übereinstimmen, was versehentliche Steuerung des falschen Modells verhindert. 

Der Wert ist unten hervorgehoben auf einem TX16s zu sehen.

<figure markdown>
![Modellkonfiguration](../assets/images/modelcfg.jpg){ width=80% }
</figure>

Die pro Empfänger-Nummer gespeicherten Parameter sind:

| Einstellung | Beschreibung |
|---|---|
| Paketrate | Die RC-Aktualisierungsfrequenz (500Hz, 250Hz usw.) |
| Telem Ratio | Telemetrie-Ratio (Off, 1:128, 1:64 usw.) |
| Schaltermodus | Methode zum Senden der Schalter an den Empfänger |
| Model Match | Aktiviert die Model-Match-Funktion (siehe unten) |
| Max Power | Sendeleistungslevel des Senders |
| Dynamic Power | Aktiviert das Dynamic-Power-Schalten |

Alle anderen Konfigurationsparameter sind global über alle Empfänger-Nummern hinweg. Hinweis: nicht "pro Empfänger" sondern "pro Empfänger-Nummer". Für Details über die konfigurierbaren Parameter siehe [Lua-Konfiguration](../quick-start/transmitters/lua-howto.md#understanding-and-using-the-lua-script).

## Model Match {#model-match}

ExpressLRS verwendet eine Binding Phrase, was bedeutet, dass sich der Sender mit jedem Empfänger verbindet, der mit dieser Binding Phrase gebaut wurde. Model Match ist eine Funktion, die eine vollständige Verbindung verhindert, wenn die Model-Match-Nummer nicht übereinstimmt. In diesem Modus verbindet sich der Empfänger mit dem Handset, aber es werden keine Daten vom Empfänger an den Flugcontroller gesendet. Dies erlaubt es einem Nutzer, zu erzwingen, dass das in OpenTX ausgewählte Modell nur mit einem bestimmten Empfänger verbunden ist,=z. B. die Verwendung einer Quad-OpenTX-Modelldefinition mit einem Starre-Flügel-Modell zu verhindern.

Die Begriffe Empfänger-Nummer (gesetzt in OpenTX/EdgeTX) und Model-Match-Nummer (gesetzt im Empfänger) werden hier synonym verwendet-- sie sind dieselben.

Wenn die Option `Model Match` **Off** ist, können nur Empfänger ohne Model-Match-Nummer (255) verbunden werden. Wenn die Option `Model Match` **On** ist, muss die in der externen Modulkonfiguration konfigurierte Empfänger-Nummer (wie im Bild oben gezeigt) mit der am Empfänger-Modul gespeicherten Model-Match-Nummer übereinstimmen, damit sich Empfänger und Sender vollständig verbinden.

Die Implementierung folgt dieser Reihe von Regeln für die Handhabung von halben/fullen Verbindungen

| TX-ModelMatch | TX-Empfänger-ID | RX-Modell-ID | Ergebnis |
|---|---|---|---|
| Off | Beliebig | Off | **Verbindet / kommuniziert wie üblich** |
| Off | Beliebig | A | Verbindet, aber kommuniziert nicht mit dem FC |
| On | Beliebig | Off | Verbindet, aber kommuniziert nicht mit dem FC |
| On | A | A | **Verbindet / kommuniziert wie üblich** |
| On | B | A | Verbindet, aber kommuniziert nicht mit dem FC |

### Setzen der Model Match-Nummer {#setting-model-match-number}

* Setze die Empfänger-Nummer, die verwendet werden soll, in OpenTX Model Setup -> External Module -> Receiver
* Stelle sicher, dass der zuzuweisende Empfänger verbunden ist und eine hohe LQ hat
* Verwende das ExpressLRS-Lua, um die Model-Match-Option auf "On" zu setzen
* Der Empfänger hat jetzt seine Model-Match-Nummer gesetzt, damit sie der Empfänger-Nummer entspricht, und verbindet sich nur vollständig, wenn diese Empfänger-Nummer verwendet wird.

**_Alternativ_**

* Für WiFi-fähige RX-Module, verwende die WebUI, um den Model Match direkt zu setzen. "Model Match" muss in der Lua-Konfiguration weiterhin auf "On" gesetzt sein.

<figure markdown>
![Model-Match-WebUI](../assets/images/modelmatchwebui.png)
</figure>

### Löschen der Model Match-Nummer {#clearing-model-match-number}

* Stelle sicher, dass der zuzuweisende Empfänger verbunden ist und eine hohe LQ hat
* Verwende das ExpressLRS-Lua, um die Model-Match-Option auf "Off" zu setzen
* Der Empfänger hat jetzt seine Model-Match-Nummer gelöscht und verbindet sich mit jedem Konfigurationsprofil, bei dem Model Match auf "Off" gesetzt ist

**_Alternativ_**

* Für WiFi-fähige RX-Module, verwende die WebUI, um den Model Match auf 255 zu setzen, um das Matching zu deaktivieren. "Model Match" muss in der Lua-Konfiguration weiterhin auf "Off" gesetzt sein.
