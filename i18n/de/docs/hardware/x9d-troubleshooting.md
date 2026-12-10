---
template: main.html
description: Wenn du Probleme mit deinem FrSky X9D oder QX7 bei der Verwendung von ExpressLRS hast, schau dir diese Seite an!
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

Längere Zeit hatten wir den Eindruck, dass das X9D(+)-Radio gut mit den hohen Baudraten funktioniert, die für ExpressLRS nötig sind. Einige Nutzer berichten jedoch, dass es mit ExpressLRS nicht funktioniert wie es soll. Zum Beispiel:

- Das ExpressLRS-Lua-Script zeigt nur `Loading...`
- Das ExpressLRS-Lua-Script zeigt instabiles Verhalten, besonders bei den höheren Paketraten, und zeigt Werte an, die von `0/[SELECTED PACKET RATE]` abweichen
- Ständige Telemetry-Lost-/Telemetry-Recovered-Benachrichtigung.

## Mögliches Problem {#potential-problem}

Es ist möglich, dass das X9D(+)-Radio ebenfalls unter einem langsamen Inverter-Kreis leidet, der die 400000-Baud-UART-Signale durcheinanderbringt.

Wie du vielleicht weißt, kannst du für die Taranis QX7(S) den [Crossfire-Inverter-Mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/) machen oder eine niedrigere Baudrate im Hardware-Menü (Seite 6/7) von OpenTX wählen, um das Problem zu beheben.

## Troubleshooting {#troubleshoot}

Nun, das endgültige Urteil steht noch aus, aber das Folgende könnte helfen, das Problem zu lösen:

- Mache auch an deinem X9D(+) einen Hardware-Mod, wie du hier alles über [PR# 59](https://github.com/EdgeTX/edgetx/pull/59) für EdgeTX lesen kannst. **Dies erfordert das Ändern des 10k-Widerstands `R82` in einen 1k-Widerstand**.
- Lade eine OneBit_Status-Firmware mit [dieser OpenTX-Version](https://heatermeter.com/dl/elrs/) herunter, basiert auf OpenTX(2.3.12 oder 2.3.14), und aktiviere den `ONEBIT`-Sample-Modus (System-Menü -> Hardware). Der One-Bit-Sample-Modus ist auch auf EdgeTX verfügbar.

<figure markdown>
![normaler Sample-Modus](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/SampleMode_Normal.jpg){ width=45% }
<figcaption>Sample-Modus: Normal</figcaption>
![One-Bit-Sample-Modus](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/SampleMode_OneBit.jpg){ width=45% }
<figcaption>Sample-Modus: OneBit</figcaption>
</figure>

* Wähle `115200 baud` mit der obigen OpenTX-Version. (ExpressLRS schließt dich bei 2,4GHz von der 500Hz-Paketrate aus, aber jede Paketrate darunter sollte jetzt stabil sein.)

Das Schöne an dem obigen OpenTX-Build ist, dass er auch zwei zusätzliche `Sync`-Zeilen hinzufügen, um das aktuelle OpenTX/UART-Verhalten zu zeigen.
Dies wird in deinem Model Setup (Seite 2/11) angezeigt, wo du den externen Modultyp auswählst (wo du CRSF gewählt hast, um ELRS zu aktivieren):

<figure markdown>
![Sync-Zeile](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki/Sync.jpg){ width=60% }
</figure>

- Die erste `Sync`-Zeile zeigt etwas wie `L00002R04000u`. `L` und `R` zeigen die Mikrosekunden von Lag und Rate an.
    - Das `L` ist, wie stark OpenTX versucht zu kompensieren, um die von dir gewählte Rate zu treffen. (Je näher an 0, desto besser)
    - Das `R` ist einfach die Paketrate, die du mit dem ExpressLRS-Lua-Script gewählt hast.
- Die zweite `Sync`-Zeile zeigt etwas wie `G11 C00 F00`. Dies steht für `G` (gute Pakete), `C` (CRC-Fehler), `F` (Framing-Fehler). Das Ziel ist, hier null Fehler zu haben. (Vergiss nicht, deinen Empfänger mit Strom zu versorgen, damit ein Link hergestellt wird!)

**Wenn dies dir mit deinem X9D(+)-Radio in irgendeiner Weise (gut oder schlecht) geholfen hat, lass es uns auf dem [ExpressLRS-Discord](https://discord.gg/dS6ReFY) wissen!**
