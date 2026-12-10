---
template: main.html
description: Festgefahren bei deinem ExpressLRS-Setup? Lass uns dir dabei helfen! Hier sind ein paar Troubleshooting-Tipps, damit du wieder vorankommst.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Allgemeines Troubleshooting {#general-troubleshooting}
    
### <span class="custom-heading" data-id="1">Mein RX und TX sind gebunden, aber der FC reagiert nicht auf Eingaben, und ich sehe nur 10 Telemetrie-Sensoren</span> {#my-rx-and-tx-are-bound-but-fc-is-not-responding-to-inputs-and-i-can-only-see-10-telemetry-sensors}

??? Note "Mein RX und TX sind gebunden, aber der FC reagiert nicht auf Eingaben, und ich sehe nur 10 Telemetrie-Sensoren"
    Prüfe, ob du den Empfänger richtig verdrahtet hast und dass die RX- und TX-Drähte nicht vertauscht sind.
    
    Prüfe außerdem, dass du die richtige SerialRX-Konfiguration hast. Möglicherweise möchtest du die [FC-Preparation](receivers/configuring-fc.md#serial-rx-setup)-Seite für das Flugcontroller-Setup noch einmal durchgehen.
    
    Stelle außerdem sicher, dass der UART, an dem du den Empfänger angeschlossen hast, keine Inversion hat und sich im Full-Duplex-Modus befindet. Du kannst auch einen anderen UART versuchen.

### <span class="custom-heading" data-id="2">Mein RX und TX sind gebunden, und ich erhalte mehr als 10 Telemetrie-Sensoren auf meinem Radio, aber ich erhalte keine Stick-Eingaben</span> {#my-rx-and-tx-are-bound-and-im-getting-more-than-10-telemetry-sensors-on-my-radio-but-im-not-getting-stick-inputs}

??? Note "Mein RX und TX sind gebunden, und ich erhalte mehr als 10 Telemetrie-Sensoren auf meinem Radio, aber ich erhalte keine Stick-Eingaben"
    Dies liegt an einer [Model-Abweichung](../software/model-config-match.md) zwischen dem Empfänger und dem TX-Modul. Die LED am Empfänger macht 3 kurze Blinke und dann eine 1s-Pause, was die Abweichung anzeigt.
    
    Um dies zu "beheben", möchtest du vielleicht Model Matching einschalten. Siehe [Model Matching](../software/model-config-match.md) für weitere Hinweise.
    
    Eine andere Sache zum Prüfen ist, ob du die Option **RCVR_INVERT_TX** für deine Empfänger-Firmware aktiviert hast. Diese Option ist für FCs gedacht, die keine anderen UARTs verfügbar haben (z. B. AIOs) außer einem SBUS-Pad. Siehe diesen Abschnitt für mehr Details: [Output Inverting](firmware-options.md#output-inverting).
    
    Für die R9mm/mini-Empfänger stelle sicher, dass du **USE_R9MM_R9MINI_SBUS** nicht in deiner Firmware-Option aktiviert hast. Siehe [Output Inverting](firmware-options.md#output-inverting), was diese Option tut.

### <span class="custom-heading" data-id="3">Mein RX und TX sind gebunden, und ich erhalte Stick-Eingaben, aber ich bekomme nur 10 Telemetrie-Sensoren</span> {#my-rx-and-tx-are-bound-and-im-getting-stick-inputs-but-i-can-only-get-10-telemetry-sensors}

??? Note "Mein RX und TX sind gebunden, und ich erhalte Stick-Eingaben, aber ich bekomme nur 10 Telemetrie-Sensoren"
    Prüfe, ob du die Telemetrie-Funktion in deiner FC-Konfiguration aktiviert hast.

    Verifiziere außerdem, dass der RX-Pad vom Empfänger richtig mit einem TX-Pad im FC im selben UART wie der TX-Draht vom Empfänger verbunden ist.

    Stelle außerdem sicher, dass du die Sensoren gelöscht und neu entdeckt hast. Es ist gut, die TLM-Ratio zu erhöhen, damit die Erfassung der Sensoren schneller geht.

    Dies könnte auch bedeuten, dass du deine FC-Firmware auf eine neuere Version aktualisieren musst, die mindestens das CRSFv2-Protokoll unterstützt.

### <span class="custom-heading" data-id="4">Ich denke, mein Empfänger und Sender sind gebunden, da die LED am Empfänger fix ist. Aber ich habe keine Stick-Eingaben oder RSSI auf dem Radio.</span> {#i-think-my-receiver-and-transmitter-are-bound-as-the-led-on-the-receiver-is-solid-but-i-do-not-have-stick-inputs-or-rssi-on-the-radio}

??? Note "Ich denke, mein Empfänger und Sender sind gebunden, da die LED am Empfänger fix ist. Aber ich habe keine Stick-Eingaben oder RSSI auf dem Radio."
    Du bist nicht gebunden. Dein Empfänger befindet sich wahrscheinlich im Bootloader-Modus.

    * Stelle sicher, dass du die Boot-Pads wieder voneinander getrennt hast, wenn du ihn via Passthrough geflasht hast.

    * Schalte dein Radio aus, und wenn die LED trotzdem fix ist, aber die Boot-Pads nicht überbrückt sind, versetzt der UART, an dem der Empfänger liegt, ihn versehentlich in den Bootloader-Modus. Dies wird hauptsächlich durch den Pull-down-Widerstand auf dem RX-Pad zur Unterstützung der SBUS-Leitungsinversion verursacht. Um zu überprüfen, ob dies am UART liegt, trenne die RX- und TX-Drähte vom FC-UART, und er sollte langsam zu blinken beginnen; nach dem eingestellten Intervall (standardmäßig 20s - 30s) blinkt er schnell und zeigt an, dass er im WiFi-Modus ist. Um das Problem zu "beheben", hast du zwei Optionen:

        - Verschiebe den Empfänger in einen anderen freien UART.
        - Wenn es keinen anderen UART gibt, verdrahte einen Widerstand mit einem Wert zwischen 300 Ohm und 1k Ohm zwischen einem 3.3v-Pad und dem RX-Pad des FCs (wo der TX vom Empfänger angeschlossen ist).

    * Wenn die LED trotzdem fix ist, obwohl du die TX- und RX-Drähte ausgelötet hast, hast du wahrscheinlich einen soft-gebrickten Empfänger aufgrund eines fehlgeschlagenen WiFi-Flashs, weil der Empfänger nicht normal neu gestartet wurde. Folge der [Unbricking-Prozedur](../quick-start/unbricking.md), um den Empfänger wiederherzustellen.

### <span class="custom-heading" data-id="5">Mein OSD zeigt LQ 0:0 und RSSI dBm bei -130 dBm, aber ich habe Stick-Eingaben und mehr als 10 Telemetrie-Sensoren</span> {#my-osd-is-showing-lq-00-and-rssi-dbm-at-130-dbm-but-i-have-stick-inputs-and-more-than-10-telemetry-sensors}

??? Note "Mein OSD zeigt LQ 0:0 und RSSI dBm bei -130 dBm, aber ich habe Stick-Eingaben und mehr als 10 Telemetrie-Sensoren"
    Prüfe, ob du RSSI Channel auf Aux11 oder Aux12 gesetzt hast. Falls ja, setze es auf disabled.

    Wenn es damit immer noch nicht behoben ist, prüfe, ob du RSSI ADC aktiviert hast. Falls ja, setze es auf disabled.

### <span class="custom-heading" data-id="6">Mein OSD zeigt manchmal LQ 3:1, manchmal LQ 3:9</span> {#my-osd-is-showing-lq-31-sometimes-lq-39}

??? Note "Mein OSD zeigt manchmal LQ 3:1, manchmal LQ 3:9"
    Verschiebe dein LQ-OSD-Element herum, da es von einem anderen Element verdeckt sein könnte oder zu weit rechts in der Vorschau ist.

### <span class="custom-heading" data-id="7">Ich erhalte Telemetrie Lost/Recovered und es wird nervig</span> {#i-am-getting-telemetry-lostrecovered-and-is-getting-annoying}

??? Note "Ich erhalte Telemetrie Lost/Recovered und es wird nervig"
    Es gibt eine Handvoll Gründe, warum dies auftritt, und wenn du ein neueres Handset/Radio hast, sollte es überhaupt nicht passieren, es sei denn, du fliegst sehr weit entfernt mit einem Empfänger ohne Verstärker für sein Telemetrie-Signal (z. B. die EP-Empfänger).

    - Du bist auf einem X9D(+) oder QX7 mit minderen Inverter-Chips. Siehe [diese Seite](../hardware/x9d-troubleshooting.md), wie du es behebst.
    - Du bist auf einer frühen Version des Happymodel Slim Pro. Siehe [diesen FB-Post](https://www.facebook.com/groups/636441730280366/permalink/835603713697499/) nach dem Fix vom Hersteller.
    - Du verwendest einen 2018er ACCST R9M und gleichzeitig ein Radio mit 400k oder höherer Baudrate. Du musst entweder die Baudrate auf deinem Radio auf 115200 senken (QX7) oder den Resistor-Modifikations-am Modul wie [hier](../hardware/inverter-mod.md) beschrieben durchführen.
    - Dein Modul lockert sich in seinem Gehäuse, am häufigsten bei den ersten Chargen des Happymodel ES24TX (weißes 3D-gedrucktes Gehäuse; obwohl das schwarze nur minimal besser ist, mit 4 Schraubpunkten statt 2). Du musst entweder dein Gehäuse drucken (suche auf Thingiverse nach "expresslrs") oder einen Weg finden, das Gehäuse mit der Modulplatine festzuziehen oder einzupassen.
    - Prüfe den S.Port-Pin und die Verbindung in deinem Modul und Modulfach und stelle sicher, dass sie eine feste physikalische Verbindung haben. Bei den DIY-Modulen, insbesondere dem Full-Size-Modul, hat das runde Loch/die Via für den Flachstift des Molex-Connectors möglicherweise keine gute Verbindung aufgrund einer kalten Lötverbindung oder unzureichendem Lötzinn.


### <span class="custom-heading" data-id="8">Ich muss meinen FC ein zweites/drittes Mal einstecken, bevor ich ein Binding bekomme. Die LED am Empfänger ist schwach, wenn ich ihn einschalte</span> {#i-need-to-plug-my-fc-a-secondthird-time-before-i-get-a-bind-the-led-on-the-receiver-is-dim-when-i-power-it-up}

??? Note "Ich muss meinen FC ein zweites/drittes Mal einstecken, bevor ich ein Binding bekomme. Die LED am Empfänger ist schwach, wenn ich ihn einschalte"
    Aktualisiere so bald wie möglich auf die neueste Firmware. Eine Charge von HM-Empfängern ist mit Spannungsreglern (markiert SDG) auf den Markt gekommen, die unzureichend waren und den höheren Stromverbrauch beim Hochfahren nicht bewältigen konnten. Erfahre mehr über dieses Problem und den Fix in diesem [PR](https://github.com/ExpressLRS/ExpressLRS/pull/928).

### <span class="custom-heading" data-id="9">Mein Blackbox-Log hat Steppe auf der RC-Spur</span> {#my-blackbox-log-has-stepping-on-the-rc-trace}

??? Note "Mein Blackbox-Log hat Steps auf der RC-Spur"
    Stelle sicher, dass du den ADC-Filter in deinen Radio-Hardware-Einstellungen deaktiviert hast.

## Troubleshooting des Lua Scripts {#troubleshooting-the-lua-script}

### <span class="custom-heading" data-id="10">Das ExpressLRS-Lua-Script hängt bei `Loading...`</span> {#expresslrs-lua-script-is-stuck-at-loading}

??? Note "Das ExpressLRS-Lua-Script hängt bei `Loading...`"
    Gehe zurück zur [Radio-Setup-Anleitung](transmitters/tx-prep.md) und stelle sicher, dass dein Radio für ExpressLRS vorbereitet ist.

    Außerdem stelle sicher, dass dein Modul mit v3.0-Firmware geflasht wurde. V3-Lua für V3.0-geflashte Module, V2-Lua für v2.x-geflashte Module (einschließlich einiger Module frisch ab Werk).

    Für neu erworbene ExpressLRS-Module ist das Flashen über USB die empfohlene Update-Methode.

### <span class="custom-heading" data-id="11">Betaflight-Lua hängt bei `Initializing`</span> {#betaflight-lua-is-stuck-at-initializing}

??? Note "Betaflight-Lua hängt bei `Initializing`"
    Erhöhe die TLM-Ratio über das ExpressLRS-Lua-Script auf Werte wie 1:4 oder sogar 1:2 und versuche das Betaflight-Lua-Script erneut.

    Außerdem musst du sicherstellen, dass du mehr als zehn (10) Telemetrie-Sensoren erhältst, bevor du das Script startest.

    Siehe [MSP-Abschnitt](pre-1stflight.md#msp) für mehr Infos.

### <span class="custom-heading" data-id="12">Ich kann den Schaltermodus nicht ändern!</span> {#i-cannot-change-the-switch-mode}

??? Note "Ich kann den Schaltermodus nicht ändern!"
    Das Wechseln der Schaltermodi erfordert, dass das TX-Modul und der Empfänger nicht miteinander verbunden sind (kein C in der oberen rechten Ecke des Lua Scripts). Schalte zuerst den Empfänger aus, ändere den Schaltermodus im Lua-Script und schalte dann den Empfänger ein. Der Schaltermodus sollte dann angewendet werden.

### <span class="custom-heading" data-id="13">Ich kann meine Paketrate nicht auf F1000 ändern!</span> {#i-cannot-change-my-packet-rate-to-f1000}

??? Note "Ich kann meine Paketrate nicht auf F1000 ändern!"
    F1000 erfordert höhere Baudraten als 400K. Aktualisiere zuerst deine Baudrate-Einstellung entweder im Model-Setup-Menü oder im System-Menü -> Hardware, starte dein Radio neu, um sicherzustellen, dass die Baudrate-Einstellung angewendet wurde, und ändere dann die Paketrate.

    Beachte, dass nicht jedes Handset fähig ist, höhere Baudraten als 400K zu bewältigen. Siehe die [Radio-Setup-Anleitung](transmitters/tx-prep.md) für die Details.

### <span class="custom-heading" data-id="14">Ich kann nicht zu Full-Resolution-Raten wechseln!</span> {#i-cannot-change-to-full-resolution-rates}

??? Note "Ich kann nicht zu Full-Resolution-Raten wechseln!"
    Da Full-Resolution-Raten einen völlig anderen Schaltermodus erfordern, musst du zuerst den Empfänger und das TX-Modul voneinander trennen, so wie du es tun würdest, um Schaltermodi zu ändern. Schalte den Empfänger aus, ändere die Paketrate in die Full-Resolution-Modi, wähle dein Schaltermodus-Schema und schalte dann den Empfänger oder das Flugzeug ein.

### <span class="custom-heading" data-id="15">VTX Admin funktioniert nicht, aber ich kann VTX-Kanäle über das OSD-Menü ändern.</span> {#vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu}

??? Note "VTX Admin funktioniert nicht, aber ich kann VTX-Kanäle über das OSD-Menü ändern."
    Da VTX Admin von MSP abhängt, das dann von Telemetrie abhängt, stelle sicher, dass du Telemetrie in deiner FC-Konfiguration aktiviert hast und dass du mehr als 10 Telemetrie-Sensoren auf deinem Radio erhältst (Model Setup -> Telemetrie-Seite; Lösche und Discover New, um die Sensorliste zu aktualisieren.)
    Außerdem stelle sicher, dass Telem Ratio nicht Off ist.

### <span class="custom-heading" data-id="16">Es ist kein C in der oberen rechten Ecke, und ich erhalte keine Telemetrie in meinem Radio!</span> {#there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio}

??? Note "Es ist kein C in der oberen rechten Ecke, und ich erhalte keine Telemetrie in meinem Radio!"

    Stelle sicher, dass Telem Ratio nicht auf `Off` gesetzt ist.
    Setze es auf `Std` oder einen anderen Wert außer `Off`.

### <span class="custom-heading" data-id="17">Auf v1.x kann ich auf dem Lua 2W wählen, aber ich kann das nicht mehr. Worum geht's?</span> {#on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives}

??? Note "Auf v1.x kann ich auf dem Lua 2W wählen, aber ich kann das nicht mehr. Worum geht's?"
    Dies bedeutet, dass dein Modul nicht so hoch oder so niedrig gehen kann. Die Leistungsstufen, die du im neuen Lua-Script wählen kannst, basieren auf den Leistungsstufen, die dein Modul unterstützt.
    Dies gilt auch für andere Optionen wie `Enable Backpack WiFi` oder `BLE Joystick`. Wenn dein Modul keine dieser Funktionen unterstützt, wird sie im Lua-Script nicht angezeigt.

## Flashing/Updating {#flashingupdating}

!!! Attention
    Individuelle Hardware-Flash- und Aktualisierungsanleitungen findest du über das Menü in der linken Sidebar. Du kannst auch die Suchleiste oben auf der Seite verwenden, um schneller zur Flash-Anleitung deines Geräts zu gelangen.

### <span class="custom-heading" data-id="18">Ungültige serielle RX-Konfiguration erkannt</span> {#invalid-serial-rx-configuration-detected}

??? Note "Ungültige serielle RX-Konfiguration erkannt"
    Dies wird oft durch das falsche serielle RX-Protokoll (sollte CRSF sein) oder `serialrx_inverted = on` (sollte off sein) oder `serialrx_halfduplex=on` (sollte off sein) verursacht. Der Abschnitt **Passthrough Init** des Logs zeigt dir, welche Einstellung korrigiert werden sollte. Siehe die [FC-Preparation-Anleitung](receivers/configuring-fc.md) für die richtigen Einstellungen.

### <span class="custom-heading" data-id="19">RX-Seriell nicht gefunden !!</span> {#rx-serial-not-found}

??? Note "RX-Seriell nicht gefunden !!"
    Stelle sicher, dass dein Serial RX im Ports-Tab deines FC-Firmware-Configurators auf den richtigen UART gesetzt ist. Siehe die [FC-Preparation-Anleitung](receivers/configuring-fc.md) für die richtigen Einstellungen.

### <span class="custom-heading" data-id="20">Keine CLI verfügbar</span> {#no-cli-available}

??? Note "Keine CLI verfügbar"
    Diese Nachricht kann im ExpressLRS-Configurator-Log beim Verwenden der Passthrough-Methode sichtbar sein und durch einen belegten COM-Port verursacht werden. Stelle sicher, dass alle anderen Configurator-Apps geschlossen wurden und ziehe deinen FC vom USB ab und stecke ihn wieder an. Möglicherweise möchtest du auch einen anderen USB-Port oder ein anderes Kabel verwenden.

    Dies könnte auch bedeuten, dass der FC vom Script nicht erkannt werden kann. Dies könnte auch darauf beruhen, dass der FC im DFU-Modus ist, was für das Passthrough-Flashen nicht benötigt wird.

    Einige Apps laufen im Hintergrund, die dies verursachen könnten. Eine davon ist Cura Slicer. Wenn solche Apps vorhanden sind, schließe sie zuerst, bevor du einen weiteren Build und Flash versuchst. 

    Ziehe das USB des FC vor einem weiteren Versuch ab und stecke es wieder an.

### <span class="custom-heading" data-id="21">10 Retries aber kein Success</span> {#10-retries-but-no-success}

??? Note "10 Retries aber kein Success"
    Dies kann an mehreren Dingen liegen:

    - Ein falscher Bootloader ist geflasht oder er wurde nicht richtig geflasht. Dies passiert hauptsächlich bei den R9-Empfängern. Siehe die [Bootloader-Flash-Anleitung](receivers/r9.md#bootloaders).
    - Falsche Verdrahtung. Stelle sicher, dass RX im Empfänger mit einem TX-Pad im FC verbunden ist und TX im Empfänger mit einem RX-Pad im FC verbunden ist. Stelle außerdem sicher, dass der Empfänger ausreichende Spannung (min 4v5) vom FC oder der Spannungsversorgung erhält. Die Verdrahtungsanleitung ist [hier](receivers/wiring-up.md)
    - Der Empfänger ist AUS. Prüfe, ob die LED am Empfänger leuchtet, was anzeigt, dass er mit Strom versorgt und in einem Arbeitszustand ist.
    - Der UART hat Hardware-Inversion. Stelle sicher, dass der UART, an dem du den Empfänger angeschlossen hast, kein SBUS-UART ist, der normalerweise Hardware-Inversion hat (am häufigsten bei F4-Flugcontrollern). Es gibt Flugcontroller, die erfordern, dass du ein Pad-Paar überbrückst, um die Hardware-Inversion eines RX-Pads zu aktivieren oder zu deaktivieren. Du kannst einfach einen anderen UART versuchen.
    - Die LED am Empfänger ist FIX, während das Radio AUS ist, was nur bedeuten kann, dass der RX-Pad im FC auf LOW gezogen wird und den ESP-basierten Empfänger (EPs, ES900RX usw.) versehentlich in den Bootloader-Modus versetzt, was normale Passthrough-Operationen behindert. Versuche gerne einen anderen UART.

### <span class="custom-heading" data-id="22">Verbindung zu ESP8266 fehlgeschlagen: Zeitüberschreitung beim Warten auf Paket-Header.</span> {#failed-to-connect-to-esp8266-timed-out-waiting-for-packet-header}

??? Note "Verbindung zu ESP8266 fehlgeschlagen: Zeitüberschreitung beim Warten auf Paket-Header."
    Dies kann an mehreren Dingen liegen:

    - Der Empfänger ist falsch verdrahtet. Bitte prüfe, ob die RX- und TX-Drähte nicht vertauscht sind und RX an RX und TX an TX am FC angeschlossen sind. Gehe die Receiver-Wiring-Anleitung [hier](receivers/wiring-up.md) noch einmal durch.
    - Die "Boot"-Pads des Empfängers sind nicht überbrückt (oder der Knopf wurde beim Hochfahren nicht gedrückt und gehalten) für das Passthrough-Flashen. Dies ist für das Passthrough-Flashen erforderlich, wenn der Empfänger frisch aus der Packung kommt und eine Firmware-Version vor 1.0.0-RC6 hat.
    - Der Empfänger-UART versetzt ihn in den Bootloader-Modus und stört das Passthrough-Flashen. Verschiebe ihn in einen anderen UART.

    Du kannst auch versuchen, das Update via UART mit einem FTDI-Adapter (oder einer USB-zu-UART-Brücke) durchzuführen.

    Bitte siehe die Flash-Anleitung für deinen speziellen Empfänger über die Sidebar links.

### <span class="custom-heading" data-id="23">Ich habe über WiFi aktualisiert, aber jetzt funktioniert der Empfänger nicht und hat eine FIXE LED</span> {#i-updated-via-wifi-but-now-the-receiver-wont-work-and-has-solid-led}

??? Note "Ich habe über WiFi aktualisiert, aber jetzt funktioniert der Empfänger nicht und hat eine FIXE LED"
    Dies ist ein Zeichen, dass das WiFi-Flashen aufgrund einem vorzeitigen Power-Cycle nicht ordnungsgemäß durchgelaufen ist. Um dies zu beheben, musst du die Boot-Pads überbrücken (siehe [hier](receivers/wiring-up.md)) und mit der Passthrough-Methode neu flashen (**Telemetrie**-Option auf Betaflight/iNav auf `OFF` setzen. Das ist wichtig!) oder einen FTDI-Adapter verwenden.

    Dieses Video zeigt die Schritte, allerdings in einer VSCode-Entwicklungsumgebung, aber der ExpressLRS-Configurator funktioniert genauso gut. 

    <iframe width="560" height="315" src="https://www.youtube.com/embed/SShMaLnqZr8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

    Um sicherzustellen, dass das WiFi-Flashen ordnungsgemäß fertig ist, **warte, bis die LED am Empfänger langsam blinkt** (was anzeigt, dass er nach einem TX-Binding sucht), bevor du die Stromversorgung trennst.

Wenn du andere Fragen oder Bedenken hast oder weitere Hilfe brauchst, die von dieser Anleitung nicht abgedeckt wird, besuche unseren Discord-Kanal oder unsere Facebook-Gruppe!

<span style="padding-left:10%; display:inline; text-align:center">[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }</span>
<span style="padding-left:10%; display:inline; text-align:center">[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }</span>

<script src="../../assets/javascripts/admonition-enhancement.js"></script>
