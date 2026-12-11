---
template: main.html
description: Welche ExpressLRS-(ELRS)-Hardware kaufen? Was ist der Unterschied zwischen ExpressLRS-Hardware?
---

![HW-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

ExpressLRS hat das Glück, dass es viele Optionen an Sendern und Empfängern von einer Vielzahl von Herstellern gibt. Dies wirft die Frage auf: "Was ist der beste?" Es gibt keine beste Hardware-Option, nur eine, die die Funktionen hat, die du willst, für den Preis, den du zahlen willst, in der Größe, die du willst. ExpressLRS empfiehlt keine bestimmte Marke oder Modell, aber stellt die Informationen bereit, damit du die richtige ELRS-Hardware für deine Bedürfnisse auswählst. Die folgende Seite listet Hersteller und Funktionen auf, auf denen du bei ihrer Hardware achten solltest.

!!! note "Unterstützte Hardware"
    Das ExpressLRS-(ELRS)-Team arbeitet eng mit Hardware-Herstellern zusammen, um Geräte zu prüfen und zu testen. Ein spezifisches Target wird erst hinzugefügt, wenn dieser Validierungsprozess abgeschlossen ist.
	
    Wenn Hardware nicht im Configurator aufgeführt ist, hat sie entweder die Projektanforderungen nicht erfüllt oder der Hersteller hat sich entschieden, nicht mit dem ELRS-Projekt zusammenzuarbeiten. In diesen Fällen sollte der Support direkt beim Hersteller eingeholt werden.
	
    Fazit: Prüfe immer den ELRS-Configurator auf unterstützte Hardware und erwäge, Hersteller zu unterstützen, die aktiv zur Open-Source-Entwicklung und zum ExpressLRS-Projekt beitragen 💪

## Empfänger-Auswahl {#receiver-selection}
Dieser Abschnitt existiert, um einige gängige Funktionen von Empfängern aufzulisten und ein paar Beispiele für Empfänger mit diesen Funktionen zu geben.

Jeder Build ist unterschiedlich, aber dies sind empfohlene Dinge, auf die du beim Auswählen eines Empfängers achten solltest:

  * **Whoops / Toothpicks / Leichte Fluggeräte:** Die Größe ist wahrscheinlich die wichtigste Funktion, wobei ein leichter kleiner Empfänger mit eingebauter Antenne die beste Wahl ist.
  * **Renn-Quads:** Die Größe ist wieder am wichtigsten. Keramikantennen könnten weniger leicht beschädigt werden, und die verringerte Reichweite, wenn sie im Rahmen versteckt werden, ist wegen der kurzen Flugreichweite in Ordnung. Eine externe 2,4GHz-Dipol-Antenne ist immer noch ziemlich einfach anzubringen und kann für eine kleine Verbesserung gegenüber der Keramik weggepackt werden, bringt aber eine Chance auf Choppage mit.
  * **Freestyle-Quads:** Die Mindestgröße ist nicht mehr ein Problem, also sind nano-große Empfänger hier die beste Wahl. Ein LNA gibt dir einen besseren Empfang hinter Hindernissen. Externe Antennen sind auch von Vorteil, aber du musst abwägen, wie unbehindert die Antenne sein wird, gegenüber dem Abhacken. Diversity kann in mittleren-Reichweiten-Szenarien von großem Nutzen sein, um zu verhindern, dass Antennen-Nullen auf Sender zeigen und Carbon oder Beton eine Antenne blockiert.
  * **Long Range:** Auf jeden Fall brauchst du einen LNA, eine externe Antenne und einen PA, um die Telemetriereichweite zu erweitern. Dies soll nicht heißen, dass diese für Long Range erforderlich sind; 5km sind mit einem Keramikantennen-Empfänger ohne LNA/PA bei 250Hz/100mW mit freier Sicht erreichbar. Diversity kann für weiterreichende Quads nützlich sein, um zu verhindern, dass Carbon Antennen blockiert oder Antennen-Nullen in bestimmten Flugorientierungen auf den Sender zeigen. Für Flugzeuge ohne Flugcontroller funktionieren PWM-Empfänger großartig. Für absolute maximale Reichweite kann 900MHz mehr leisten, aber 2,4GHz kann immer noch 50+km schaffen.

??? info "Frequenz"

    ExpressLRS bietet sowohl 2,4GHz- als auch 900MHz-Systeme, wobei jedes nur mit Empfängern und Sendern der gleichen Frequenz funktioniert. 2,4GHz ist die derzeit beliebteste Frequenz, gegeben ihre Legalität, Funktionen und Kosten. 2,4GHz-Links bieten die schnellsten Paketraten, was ein eher fest verankertes Gefühl beim Fliegen erlaubt und trotzdem massive Mengen an Reichweite bietet. 900MHz ist die ursprüngliche Long-Range-Frequenz und kann immer noch großartig für Umgebungen mit hoher WiFi-Verschmutzung sein, mit etwas besserer Durchdringung.

    Für neue Nutzer empfehlen wir 2,4GHz-Hardware wie folgt, außer du planst, Hunderte von Kilometern oder in einer lauten Umgebung zu fliegen:

      * Happymodel EP Series
      * Radiomaster RP Series
      * NamimnoRC Flash Series

    Wenn du ein R9-System oder Ähnliches hast oder planst, über angemessene Reichweiten hinauszugehen, sind einige großartige 900MHz-Empfänger:

      * BetaFPV Nano900
      * Happymodel ES900RX
      * GEPRC Nano 900MHz

??? info "Antennentyp"

    Antennen sind die Stellen, an denen die Funkwellen vom Empfänger kommen und gehen. ExpressLRS bietet viele verschiedene Antennentypen, wobei Dipoles und Keramikantennen (siehe [SMD-Antennen](../hardware/smd-antenna.md)) die gängigsten Typen von Empfängerantennen sind. In Bezug auf Reichweite: Keramikantenne < Mini-Dipol ("Minimortal-T"-Stil) < gemantelter Dipol < Halbwellen-Dipol. Ein Diagramm der Antennen und ihrer Größen für das 2,4GHz-Band ist unten gezeigt:

    <figure markdown>
      ![Antennentyp](../assets/images/hw-selection/antennas.png)
    </figure>

    Sofern nicht anders angegeben, haben die meisten Empfänger einen U.FL/IPEX-Anschluss, der externe Antennen unterstützt. Einige Empfänger mit Keramikantennen sind:

      * Happymodel EP2 
      * Radiomaster RP2
      * MatekSys R24-S

??? info "Diversity"

    Diversity verbessert den Empfang im Vergleich zu Standard-Empfängern durch die Verwendung mehrerer Antennen. Ein Standard-Empfänger hat eine einzelne Antenne, während Antennen-Diversity zwei Antennen und einen Schalter verwendet, um das Signal von der einen oder der anderen weiterzuleiten. True Diversity geht einen Schritt weiter, indem zwei Funk-Chips verwendet werden, die jeweils mit einer anderen Antenne verbunden sind, und zur jeweiligen Zeit diejenige mit dem stärksten Empfang ausgewählt wird. Dies bietet eine Stufe der Redundanz, die besonders vorteilhaft für den Flug ist, wo die Antennen-Nullen auf den Piloten zeigen können (z. B. Freestyle-Flug)

    <figure>
      ![Diversity](../assets/images/hw-selection/diversity.png)
    </figure>

    Einige Empfänger mit Antennen-Diversity sind:
      
      * Radiomaster RP3
      * Namimno Flash Diversity
      * Matek R24-D

    Einige Empfänger mit True Diversity sind:

      * Happymodel EP1 Dual
      * BetaFPV SuperD

??? info "PWM"

    PWM wird für Modelle verwendet, die keine Flugcontroller haben, und erlaubt die direkte Steuerung von ESCs und Servos. Siehe die Seite über [PWM](../hardware/pwm-receivers.md) für weitere ausführliche Informationen zur Verwendung von PWM.

    Einige PWM-Empfänger sind:

      * MatekSys R24-P6
      * Happymodel EPW6
      * Radiomaster ER5A/C

??? info "PA/LNA"

    Ein Low-Noise-Amplifier (LNA) fügt direkt zu deinem eingehenden RSSI hinzu. Typische Verstärkungen liegen in der Größenordnung von +12dBm, was im RSSI als 12dBm höher beobachtet wird, als es ohne den LNA wäre. Dies liegt daran, dass der LNA das eingehende Signal, das von der Antenne kommt, verstärkt, bevor es zum RF-Chip geht, was die Empfindlichkeit des Empfängers erhöht, indem es das eingehende Signal boostet. Ein LNA boostet auch das Rauschen um den gleichen Betrag, daher wird die Empfindlichkeitsgrenze wahrscheinlich niedriger sein als der vom Lua angegebene Wert.

    Ein Leistungsverstärker (PA) boostet die ausgehende Signalstärke und erweitert die Telemetriereichweite zurück zum TX. Ohne einen PA wird die Leistungsausgabe durch die max. Leistungsausgabe des RF-Chips selbst begrenzt (um die +13dBm 20mW). Es funktioniert genauso wie das Hochdrehen der Leistungsausgabe am Sendermodul, allerdings ist es nicht einstellbar. Die Ausgabe des Empfängers kann bei angepassten Leistungsstufen betrieben werden, wenn es die Reichweiten-Anforderungen verlangen. Die meisten PAs sind 20dBm/100mW, was bedeutet, dass die Telemetrie-Sendeleistung auf 10, 25, 50 oder 100mW angepasst werden kann.

    Empfänger mit einem PA/LNA werden eine gelistete Telemetrie-Ausgangsleistung in dBm oder mW haben

    Einige Empfänger mit einem PA & LNA sind die folgenden:
    
      * Radiomaster RP3 (100mW)
      * Skystars Nano SS24D (20dBm)
      * MatekSys R24-D (23dBm)
      * BetaFPV SuperD (20dBm)

??? info "Größe"

    Die FPV-Welt war erschüttert, als ELRS Empfänger veröffentlichte, die halb so groß waren wie "nano"-große Empfänger, die die Antenne mit eingebaut hatten und trotzdem Kilometerreichweite bei 250Hz/100mW schafften. Ein kleiner Empfänger passt an enge Stellen, aber bedenke: Wenn du die Keramikantenne eines winzigen Empfängers tief in einem Stack hinter Carbonfaser versteckst, reduzieren sich dessen Leistungseigenschaften - und sie waren ohnehin schon durch den Wegfall der Verstärker beeinträchtigt, die nötig gewesen wären, um den Empfänger so klein zu bauen. Größere ELRS-Empfänger bringen diese Verstärker wieder mit und bieten besseren Empfang und mehr Telemetriereichweite, dafür kosten sie Größe und Gewicht. Die gängigen Größenklassen sind unten gezeigt, aber es gibt noch andere Empfänger in etwas anderen Größen:

    <figure>
      ![Empfänger-Größe](../assets/images/hw-selection/sizes.png)
    </figure>

    PP-Größe-Empfänger (absolut kleinst, geringste Reichweite, egal welche Antennen):

      * Happymodel EP/PP
      * Radiomaster RP
      * BetaFPV Lite

    Nano-Größe-Empfänger (mittlere Größe, können PA/LNA haben, fehlen ihnen aber manchmal einige Funktionen):

      * BetaFPV Nano
      * iFlight RXes
      * Namimno Flash Diversity RX
      * Axisflying Thor RX
      * Namimno Flash RX

    Größere Empfänger (am funktionsreichsten aber auch deutlich größer)

      * Matek R24-D
      * Radiomaster RP3
      * BetaFPV SuperD

## Sender-Auswahl {#transmitter-selection}
Dieser Abschnitt listet einige gängige Funktionen von Sendern und einige Beispiele für Sender mit diesen Funktionen auf

Jeder hat andere Bedürfnisse an einen Sender, aber die Hauptbedürfnisse kommen auf Größe, Reichweite und Integration hinaus.

??? info "Eingebaute Sender"

    Einige Hersteller haben Handsets mit eingebauten ELRS-Modulen gebaut, die eine engere Integration mit ELRS bieten. Diese können über das Handset sowie generell über WiFi wie üblich aktualisiert werden.

    Einige Handsets mit eingebautem ELRS sind:

      * RadioMaster TX16S ELRS
      * RadioMaster Zorro ELRS
      * BetaFPV Lite Radio 3 Pro ELRS
      * Jumper T-Pro
      * Jumper T-Lite v2

    Eine bemerkenswerte Ausnahme dieser Liste ist der iFlight Commando, der zwar einen in das Handset eingebauten TX enthält, dieser aber einfach als externes Modul verdrahtet ist und in das Gehäuse gelegt wurde. Er unterstützt ein externes Modul und bietet bemerkenswerterweise sowohl 868/915MHz- als auch 2,4GHz-Optionen

??? info "Frequenz"

    ExpressLRS bietet sowohl 2,4GHz- als auch 900MHz-Systeme, wobei jedes nur mit Empfängern und Sendern der gleichen Frequenz funktioniert. 2,4GHz ist die derzeit beliebteste Frequenz, gegeben ihre Legalität, Funktionen und Kosten. 2,4GHz-Links bieten die schnellsten Paketraten, was ein eher fest verankertes Gefühl beim Fliegen erlaubt und trotzdem massive Mengen an Reichweite bietet. 900MHz ist die ursprüngliche Long-Range-Frequenz und kann immer noch großartig für Umgebungen mit hoher WiFi-Verschmutzung sein, mit etwas besserer Durchdringung.

    Für neue Nutzer empfehlen wir 2,4GHz-Hardware wie folgt, außer du planst, Hunderte von Kilometern oder in einer lauten Umgebung zu fliegen:

      * Axisflying Thor
      * RadioMaster Ranger
      * HappyModel ES24TX Pro
      * Namimno Flash

    Wenn du die Grenzen der Reichweite ausreizen willst, könnte ein 900MHz-System in deine Bedürfnisse passen. Einige fertige 900MHz-Sender sind:

      * Namimno Voyager
      * Happymodel ES900TX
      * BetaFPV Micro 915/868MHz

??? info "Größe"

    Die meisten ExpressLRS-Sendermodule passen in eine von zwei Klassen - Micro und Nano. Es gibt einige Ausnahmen, die in mehrere passen oder interessante Funktionen haben, die sie für deine Bedürfnisse besser machen könnten.
    
    Micro-Pässe in die JR-Bucht eines Standard-Senders wie einem TX16s oder QX7, mit einigen Beispielen:

      * RadioMaster Ranger Micro
      * Namimno Flash
      * HappyModel ES24TX
    
    Nano-Module passen in eine Lite-Modul-Bucht, wie die auf einem Zorro, T-Pro oder X-Lite, mit einigen Beispielen:

      * HappyModel ES24TX Slim Pro
      * RadioMaster Ranger Nano
      * Jumper AION Nano
      * BetaFPV Nano

    Einige bemerkenswerte Ausnahmen, die in mehrere oder sehr spezifische Modulbuchten passen, sind:

      * HappyModel ES24TX Lite - Passt auf den Jumper T-Lite
      * Axisflying Thor - Hat ein Drahtsystem, um in jedes Radio mit CRSF-Ausgang eingesteckt zu werden
      * Radiomaster Ranger - enthält Micro- & Nano-Mounts und Verdrahtung für jedes CRSF-kompatible Radio

??? info "Leistung"

    Die meisten ELRS-Sender haben eine 250mW- oder 500mW-Leistungsobergrenze, aber wenn du etwas weiter gehen musst, gibt es eine auserlesene Anzahl von 1W-Modulen (siehe das [Inverse-Quadrat-Gesetz](https://en.wikipedia.org/wiki/Inverse-square_law) für Infos, warum 1W die Reichweite nicht gegenüber 500mW verdoppelt), was die nötige Punch einpackt, um noch weiter zu gehen. Diese Sender enthalten große Kühlkörper, Lüfter und manchmal Temperatursensorik, um die RF-Komponenten zu kühlen. Einige dieser 1W-Sender sind:

      * HappyModel ES24TX Pro
      * RadioMaster Ranger (Full Size, Micro and Nano all are 1W)
      * Axisflying Thor
      * BetaFPV Micro TX 1W
      * RadioMaster Boxer
      * Jumper T-Pro Internal
      * NamimnoRC Flash (both OLED & non-OLED models)

??? info "Bildschirme"

    Einige Sender enthalten einen kleinen Bildschirm, der nützliche Informationen anzeigt und mit einem kleinen Joystick gepaart wird, um unterwegs schnell Einstellungen zu ändern. Dies kann nützlich sein, wenn es mit Handsets gepaart wird, die Firmware laufen haben, die Lua-Scripts nicht unterstützen. Die zwei Haupttypen von Bildschirmen sind TFT und OLED:

    <figure>
      ![TX-Bildschirme](../assets/images/hw-selection//screens.png)
    </figure>

    Der einzige Sender mit einem TFT-Bildschirm auf dem Markt zum jetzigen Zeitpunkt ist der Axisflying Thor TX.

    Einige Sender mit einem OLED sind:

      * Namimno Flash OLED
      * RadioMaster Ranger
      * BetaFPV Micro TX
      * Jumper AION Nano

??? info "Backpack"

    Die meisten aktuellen Sender werden einen [Backpack](../hardware/backpack/esp-backpack.md) enthalten, der die Kommunikation mit Zubehör wie einem VRX ermöglicht und eine engere Integration mit dem Sender und der Drohne erlaubt. Sender mit eingebautem Backpack sind:

      * HappyModel ES24TX Pro
      * HappyModel Slim Pro
      * NamimnoRC Flash
      * AxisFlying Thor
      * RadioMaster Zorro
      * BetaFPV Micro TX 1W

??? info "Antennen"

    Abgesehen von handset-integrierten Sendern unterstützen alle ELRS-TX-Module viele Antennen, daher dient dies als Leitfaden zu Antennentypen und Steckern.

    ELRS-TX-Module haben zwei Anschlüsse, die visuell ähnlich sind - SMA und RP-SMA
    <figure>
      ![SMA vs RP-SMA](../assets/images/hw-selection/sma.png)
    </figure>

    Diese Anschlüsse montieren viele Typen von Antennen, die verschiedene Typen von Abstrahlungsmustern haben. Die erste Abbildung zeigt die Typen von Antennen, die üblicherweise mit Sendern verkauft werden:
    <figure>
      ![TX-Antenne](../assets/images/hw-selection/antenna-tx.png)
    </figure>

    Die gängigsten Antennen, die neben einfachen Dipoles verkauft werden, sind Moxons und Folded-Dipoles, die visuell ähnlich aussehen, was hilft, die beiden zu unterscheiden:
    <figure>
      ![TX-Moxon vs. Dipol](../assets/images/hw-selection/mox-v-dipole-pcb.png)
    </figure>

    Die Abstrahlungsmuster eines Moxons und Folded-Dipols sind unten in einer isotropen, lateralen und Top-Ansicht dargestellt
    <figure>
      ![Strahlungsdiagramm gefalteter Dipol](../assets/images/hw-selection/mox-folded-radiation.png)
      ![Strahlungsdiagramm gefaltet lateral](../assets/images/hw-selection/mox-folded-lateral.png)
      ![Strahlungsdiagramm gefaltet oben](../assets/images/hw-selection/mox-folded-top.png)
    </figure>   


??? info "Bling-Funktionen"

    Einige Sender haben "Bling-Funktionen", die weniger wichtig sind als die anderen gelisteten Funktionen. Dazu gehören RGB-LEDs, Temperatursensoren und G-Sensoren.

    [RGB-LEDs](../quick-start/led-status.md) sind in vielen modernen TXs enthalten und dienen auch als nützlicher Status-Indikator.

    Temperatursensoren sind nützlich für leistungsstärkere Sender, um den Lüfter nur einzuschalten, wenn er nötig ist, anstatt ständig während des Sendens zu laufen, was Lärm reduziert. Derzeit ist der einzige Sender mit dieser Funktion der Axisflying Thor.

    G-Sensoren/Bewegungssensoren verwenden einen 3-Achsen-Linealbeschleunigungsmesser, um die Ausrichtung des Senders zu erkennen, und können auch bump verwenden, um für [Loan Model](../software/loan-model.md) zu übergeben. Die Sender, die mit dieser Funktion ausgeliefert werden, sind der Axisflying Thor & RadioMaster Ranger
