---
template: main.html
description: Das Binden von ExpressLRS ist einfach! Mit der Binding Phrase sind keine Knopfdrücke nötig! Manuelles Binding ist ebenfalls verfügbar, wenn du auf Knopfdruck stehst.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Kompatibilitätsprüfung {#compatibility-check}

Die erste Zahl in der Versions-Zeichenfolge sollte zwischen einem TX-Modul und einem Empfänger übereinstimmen. 
    
Examples:

- ein TX-Modul mit der Versions-Zeichenfolge 3.1.2 wird sich mit einem Empfänger mit Firmware-Version 3.0.1 synchronisieren und funktionieren
- ein TX-Modul mit der Versions-Zeichenfolge 3.2.0 wird sich NICHT mit einem Empfänger mit Firmware-Version 2.4.0 synchronisieren oder binden
- ein Empfänger mit der Versions-Zeichenfolge 3.1.2 wird sich mit einem TX-Modul mit Firmware-Version 3.0.1 synchronisieren und funktionieren
- ein Empfänger mit der Versions-Zeichenfolge 3.2.0 wird sich NICHT mit einem TX-Modul mit Firmware-Version 2.4.0 synchronisieren oder binden
- SPI-basierte Empfänger auf (offiziellem) Betaflight 4.3.1 und älter synchronisieren oder binden nur mit ExpressLRS-2.x-Firmware
- SPI-basierte Empfänger auf Betaflight 4.4.0 und neuer synchronisieren oder binden nur mit ExpressLRS-3.x-Firmware

Wenn deine Firmware-Versionen nicht kompatibel sind, wird KEINE der folgenden Methoden funktionieren. 

Siehe diese Seiten, um die Firmware-Version auf deinen ExpressLRS-Geräten zu prüfen:

- [TX-Module](../quick-start/transmitters/firmware-version.md)
- [Receivers](../quick-start/receivers/firmware-version.md)
- [SPI-Empfänger](../hardware/spi-receivers.md)


## Wie du ExpressLRS-Geräte Together bindest {#how-to-bind-expresslrs-devices-together}

Es gibt **ZWEI** Methoden, ein ExpressLRS-TX-Modul und einen Empfänger zu binden/synchronisieren:

1. [Verwenden einer einzigartigen Binding Phrase](#unique-phrase)
2. [Die traditionelle Binding-Methode](#traditional-binding)

Wenn du ohnehin deine ExpressLRS-Firmware aktualisieren oder neu flashen wirst, ist die Verwendung einer Binding Phrase eine no-brainer. 

Mit der Veröffentlichung von ExpressLRS v3.0 ist das Aktualisieren deiner Binding Phrase über die WebUI ein noch zwingenderer Grund, eine Binding Phrase zu verwenden.

Unten sind die verschiedenen Binding-Prozeduren für ExpressLRS.

## Einzigartige Phrase {#unique-phrase}
Du kannst eine kurze und einfache Binding Phrase für deine Geräte auswählen, bevor du flashst oder aktualisierst, indem du das Feld im [ExpressLRS-Configurator](installing-configurator.md) verwendest.

<figure markdown>
![Binding Phrase Field](../assets/images/bindingphrase-textfield.png)
<figcaption>Binding Phrase Field</figcaption>
</figure>

Alternativ kannst du die Binding Phrase auch über die WebUI ändern, wenn dein Gerät WiFi-Fähigkeiten hat und bereits auf ExpressLRS 3.0 oder neuer aktualisiert ist. Siehe diese [Seite](webui.md) für das WebUI-Benutzerhandbuch.

<figure markdown>
![Binding Phrase Field WebUI](../assets/images/bindingphrase-webui.png)
<figcaption>Binding Phrase Field in the WebUI</figcaption>
</figure>

Wir empfehlen, eine **einzigartige** Phrase mit mindestens 8 alphanumerischen Zeichen zu verwenden. Der beste Kandidat ist dein Pilot-Handle. Diese Phrase muss nicht kompliziert oder streng geheim sein, da sie kein Passwort oder Verschlüsselungsschlüssel ist. 

??? info "Ist meine Binding Phrase geheim? (klicken/antippen zum Erweitern)"
    Nein, genau wie es kein Geheimnis ist, auf welchem Kanal dein VTX ist. Die Binding Phrase dient nicht der Sicherheit, sondern der Kollisionsvermeidung. Wenn jeder seinen VTX-Kanal geheim hielte, wäre die Wahrscheinlichkeit hoch, dass du jemanden versehentlich vom Himmel schießt. Um die besten Chancen zu haben, andere Piloten nicht zu stören und umgekehrt, stelle sicher, dass du nicht dieselbe dumme Bind-Phrase wie jemand anderes verwendest. Zeige Stil und ein wenig Kreativität mit einer lustigen oder dreisten Bind-Phrase.

## Traditionelles Binding {#traditional-binding}

Damit traditionelles Binding funktioniert, darf keine Binding Phrase gesetzt sein, zumindest nicht für den Empfänger.

!!! info "Aktualisiert auf 3.4.0"
    Jeder Empfänger, der mit 3.4.0 oder neuer geflasht ist, kann in den Bind Mode versetzt werden, selbst mit gesetzter Binding UID.

!!! warning "Hinweis"
    Ein Empfänger, der mit einer Binding Phrase geflasht oder gesetzt wurde, wird NIEMALS den manuellen Binding-Modus starten, wie oft du auch die unten stehende Prozedur versuchst. Du musst den Empfänger zuerst neu flashen, mit deaktiviertem und/oder nicht gesetztem Binding-Phrase-Feld. Warum sollte man aber keine Bind-Phrase verwenden, wenn man ohnehin schon den RX flashen muss? :grin:

Die Empfänger-LED sollte ebenfalls blinken, wenn er eingeschaltet ist.

<figure markdown>
![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
</figure>

??? danger "Empfänger-LED blinkt nicht (klicken/antippen zum Erweitern)"
    Hier sind die Dinge, die du tun kannst, wenn sich der Empfänger im Bootloader-Modus befindet:

    1. Prüfe, ob der Boot-Knopf am Empfänger gedrückt wird oder ob er beschädigt ist.
        - Wenn der Knopf gedrückt oder gezwängt wird, behebe die Ursache des Drückens oder Zwängens. Schrumpfschlauch kann manchmal einen Knopf am Empfänger drücken.
        - Wenn der Knopf beschädigt ist, entferne den Knopf oder ersetze den Empfänger durch einen besseren. Ziehe in Betracht, den Verkäufer um einen Ersatz zu bitten.

    2. Wenn der Empfänger keinen Boot-Knopf hat sondern einen Boot-Pad, prüfe, ob der Boot-Pad nicht mit einem Ground-Pad verbunden ist.
        - Wenn der Boot-Pad mit einem Ground-Pad verbunden ist, trenne oder entferne die Verbindung.

    3. Trenne die RX- und TX-Drähte des Empfängers vom Flugcontroller. Verbinde die Stromversorgung der Drohne oder des Flugzeugs erneut an. Beobachte die LED am Empfänger noch einmal.
        - Wenn sie langsam zu blinken beginnt (500ms-Blink-Muster), musst du die Empfänger-Verdrahtung auf einen anderen UART verlegen.
        - Wenn der andere UART von einem anderen Peripheriegerät belegt ist, trenne es und tausche die Plätze mit dem Empfänger.
        - Wenn es keinen anderen Full-UART gibt, kannst du versuchen, einen Pull-up-Widerstand zu verdrahten: Schließe einen Widerstand (300 Ohm bis 1k Ohm; ein niedrigerer Wert ist wirksamer) zwischen den RX-Pad dieses UARTs und einen 5v- oder 3.3v-Pad an, wie unten gezeigt:

        <figure markdown>
        ![ExpressLRS Pull-up](../assets/images/pull-up.png)
        </figure>

    4. Wenn du eines der Digital-FPV-Systeme wie die DJI-FPV-Air-Unit, Caddx Vista oder DJI-O3-Air-Unit verwendest und du alle sechs Drähte an deinen Flugcontroller verdrahtet oder angeschlossen hast, musst du den SBUS-/DJI-HDL-Draht entfernen.

Die Prozedur ist wie folgt:

1. Schalte deinen Sender bzw. dein Radio aus.
2. Mache 3 Power-Cycles am Empfänger. 
    - Versorge den Empfänger mit Strom.
    - Die Empfänger-LED leuchtet auf.
    - Schalte ihn innerhalb von 2 Sekunden aus.
    - Wiederhole es 2 weitere Male.

    !!! warning VORSICHT
        Dieser Schritt wird am besten mit einem LiPo-Flight-Pack durchgeführt, daher stelle sicher, dass du deinen Flugcontroller richtig verdrahtet hast und auf Kurzschlüsse geprüft hast. Du willst den blauen Rauch nicht lassen!

3. Stelle sicher, dass die LED ein schnelles Doppelblinken macht, was anzeigt, dass sich der Empfänger im Bind-Modus befindet.

    <figure markdown>
    ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
    </figure>

4. Schalte deinen Sender bzw. dein Radio ein und benutze die ++"[BIND]"++-Schaltfläche auf dem ExpressLRS-Lua-Script, die einen Binding-Puls aussendet. Das Popup wird kurz angezeigt und dann verschwinden.

    <figure markdown>
    ![Bind Mode](../assets/images/lua/bind-bw.png)
    </figure>

5. Wenn die Empfänger-LED in ein fixes Licht übergegangen ist, ist er gebunden!

    <figure markdown>
    ![CONNECTED](../assets/images/LED_ON.gif)
    </figure>

## Aktualisierte Binding-Prozedur seit ExpressLRS 3.4.0 {#updated-binding-procedure-since-expresslrs-340}

Mit [PR#2542](https://github.com/ExpressLRS/ExpressLRS/pull/2542), das Teil des 3.4.0-Updates ist, haben Nutzer nun die folgenden Methoden, einen ExpressLRS-Empfänger mit einem TX-Modul zu binden:

1. Binding Phrase, in beide Geräte geflasht oder gesetzt (via WebUI).
2. 3x Power-Cycle.
3. `Bind Receiver`-Schaltfläche im Receiver-Tab von Betaflight Configurator 10.10 (oder neuer) (`bind_rx`-CLI-Befehl funktioniert ebenfalls). Dies funktioniert NUR, wenn dein Flugcontroller mit Betaflight 4.5.0 oder neuer geflasht ist. 
4. 1,5s langer Knopfdruck am Empfänger selbst (oder Boot-Pad, der gegen Ground kurzgeschlossen wird).

Bei den letzten 3 Methoden blinkt die Empfänger-LED zweimal, macht eine Pause und wiederholt dies, bis das Binding durch ein fixes LED-Licht etabliert ist. Das Drücken von `[Bind]` im ExpressLRS-Lua-Script sollte das Binding etablieren, gemäß der obigen traditionellen Binding-Prozedur.

<figure markdown>
![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
</figure>

Nachdem ein Empfänger mit einer der obigen Methoden gebunden wurde, können Nutzer den Empfänger jederzeit nach einer der letzten 3 obigen Methoden wieder in den Bind Mode versetzen. Das Binding bleibt am Empfänger erhalten, bis eine andere Binding-Prozedur mit einer der obigen Methoden eingeleitet wird.

Um den Bind-Modus abzubrechen, ist ein Neustart oder Power-Cycle nötig, oder das Binden des Empfängers mit einem Sender. Die alte Binding-Info wird verwendet, wenn der Empfänger ohne das neue Binding neu gestartet wird.

Eine Lua-Script- oder WebUI-Option kann umgeschaltet werden, um das Bindung bei Power-Cycle oder Neustart flüchtig zu machen. Flüchtiges Binding bedeutet, dass das Binding nur gültig ist, solange der Empfänger mit Strom versorgt ist. Sobald der Empfänger einen Power-Cycle oder Neustart durchmacht, wird die Binding-Information gelöscht und der Empfänger bootet im Bind-Modus hoch. 

## Verbindungsprüfung {#connection-check}

Suche mit dem [ExpressLRS-Lua-Script](transmitters/lua-howto.md) in der oberen rechten Ecke des Bildschirms nach einem `C`, was anzeigt, dass TX-Modul und Empfänger verbunden sind und kommunizieren.

1. Drücke die ++"SYS"++-Taste auf deinem Radio.
    - Ältere Radios oder solche mit nur einer Menü-Taste müssen die ++context-menu++-Taste lange gedrückt halten, um auf das System-Menü zuzugreifen.
    - Im Benutzerhandbuch deines Radios steht, wie du auf das System-Menü zugriffst.

2. Du bist jetzt im Tools-Menü, wo sich die Lua-Scripts befinden. Scrolle nach unten und wähle das `ExpressLRS` Lua Script.

    <figure markdown>
    ![Lua Script]
    </figure>

    - Wenn das Script nirgendwo zu finden ist, lade es von [dieser Seite](transmitters/lua-howto.md) herunter und speichere es in den Scripts/Tools/-Ordner auf der SD-Karte deines Radios.

3. Drücke ++enter++, um es zu laden.
            
    <figure markdown >
    ![Lua Running]
    </figure> 

    - Wenn das Script auf einem "Loading..."-Bildschirm hängt, gehe zurück zur [Radio-Preparation](transmitters/tx-prep.md)-Seite und stelle sicher, dass du dein Radio für die ExpressLRS-Nutzung richtig konfiguriert hast.

4. Ein `C` in der oberen rechten Ecke sollte sichtbar sein und anzeigen, dass TX-Modul und Empfänger verbunden sind und kommunizieren.

    <figure markdown>
    ![Lua Loaded](../assets/images/tx-internalLuaCheck.jpg)
    </figure>

??? tip "Model Mismatch (klicken/antippen zum Erweitern)"
    Wenn das ExpressLRS-Lua-Script zwar ein `C` in der oberen rechten Ecke anzeigt, aber dann diese Zeile verschwindet und durch eine Zeile ersetzt wird, die "Model Mismatch" sagt, mache dir keine Sorgen. ExpressLRS hat erkannt, dass die gesetzte Model ID im Empfänger von der Receiver ID abweicht, die im aktuellen Modell in deiner Radio-Modellkonfiguration gesetzt ist.

    Dies wird auch durch die Empfänger-LED als 3 schnelles Blinken und dann eine Pause angezeigt:
    
    <figure markdown>
    ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif)
    </figure>

    Wenn du Model Matching absichtlich gemäß [dieser Seite](../software/model-config-match.md) eingerichtet hast, stelle sicher, dass deine Einstellungen korrekt sind.

    Wenn der Model-Match-Punkt im ExpressLRS-Lua auf On gesetzt ist und du die Model-Matching-Funktion nutzen willst, setze ihn kurz auf Off und dann wieder auf On, um den aktuellen Empfänger und die Model ID dem Empfänger zuzuweisen.

    Andernfalls setze den Model-Match-Punkt einfach auf Off.

    Wenn Model Match auf Off gesetzt ist, setze ihn kurz auf On und stelle ihn nach etwa einer Sekunde wieder auf Off. Dies sollte die Model-Match-ID im Empfänger löschen.

    Dies muss geschehen, während TX-Modul und Empfänger beide eingeschaltet und verbunden/gebunden sind.

[Lua Script]: ../assets/images/lua1.jpg
[Lua Running]: ../assets/images/lua/config-bw.png
