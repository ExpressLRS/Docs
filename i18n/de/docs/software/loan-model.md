---
template: main.html
description: Leihe deine ExpressLRS-Modelle deinen Freunden, ohne jedes Mal die Binding Phrase neu flashen zu müssen.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "Szenario"
    Du fliegst mit deinen Kumpels und dein Freund hat all seine Modelle abgestürzt. Du möchtest ihm eines von deinen leihen können, aber du
    kannst nicht, weil es eine Binding Phrase verwendet, also muss er den Rest des Tages abgestürzte Modelle holen!

    Er muss nicht mehr zum Crash-Platz und zurück rennen, um abgestürzte Quads zu bergen. Du kannst die "Loan Model"-Funktion verwenden und ihm eines deiner Modelle leihen!

    **Dies ist veraltet und wurde in ExpressLRS 3.4.0 zugunsten der neuen Binding-Prozeduren entfernt. Siehe die [Binding](../quick-start/binding.md)-Seite für Details.**

## Wie man ein "Modell leiht" {#how-to-loan-model}

### Auf dem Handset des Verleihers {#on-the-lenders-handset}

* Verbinde dich mit dem Modell, das du mit deinem Handset verleihen möchtest
* Gehe in den LUA-Bildschirm und wähle unten in der Liste "Other Devices"

<figure markdown>
![Other Devices](../assets/images/loan-other-devices.png)
</figure>

* Wähle den RX aus der Liste

<figure markdown>
![RX auswählen](../assets/images/loan-rx-select.png)
</figure>

* Wähle den "Loan Model"-Eintrag

<figure markdown>
![Loan Model](../assets/images/loan-rx-menu.png)
</figure>

* Die LED des Empfängers sollte zu blinken beginnen (Bind-Modus)

<figure markdown>
![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
</figure>

### Auf dem Handset des Entleihers {#on-the-borrowers-handset}
* Wähle auf dem Haupt-ExpressLRS-LUA-Bildschirm `[Bind]`
* Die LED des Empfängers sollte dauerhaft leuchten und das Handset sollte sich mit dem Empfänger verbinden

<figure markdown>
![CONNECTED](../assets/images/LED_ON.gif)
</figure>

## Zurückgeben eines "geliehenen" Modells {#returning-a-loaned-model}

Es gibt ein paar Möglichkeiten, ein Modell dem Besitzer zurückzugeben. 

Die erste Methode besteht darin, dass der Entleiher es über das LUA-Script zurückgibt, wie folgt:

* Verbinde dich auf dem Handset des Entleihers mit dem "geliehenen" Modell
* Gehe in den LUA-Bildschirm und wähle unten in der Liste "Other Devices"

<figure markdown>
![Other Devices](../assets/images/loan-other-devices.png)
</figure>

* Wähle den RX aus der Liste

<figure markdown>
![RX auswählen](../assets/images/loan-rx-select.png)
</figure>

* Wähle den "Return Model"-Eintrag

<figure markdown>
![Return Model](../assets/images/loan-return.png)
</figure>

Die zweite Methode, die verwendet wird, wenn der Entleiher vergisst, das Modell zurückzugeben, ist wie folgt:

1. Schalte das Modell 3 Mal in schneller Folge aus und wieder ein, dabei jedes Mal aus, nachdem die LED kurz an- und wieder ausgegangen ist.
2. Wenn es richtig gemacht wurde, kehrt das Modell in den Zustand zurück, in dem es an deinen Sender gebunden ist.

!!! note
    Wenn die LED zwischen den Neustarts zu normalem Blinken zurückkehrt, wird der Zähler auf 0 zurückgesetzt und du musst den Prozess neu starten.


## Bump to Loan {#bump-to-loan}

Auf Sendermodulen mit Beschleunigungssensor (wie dem Axis Thor) kannst du ein Modell ausleihen und zurückgeben, indem du es mit einem anderen Sender anstößst. 

Der Prozess ist einfach - halte einfach beide Sender, den des Verleihers und den des Entleihers, senkrecht, während ein Modell verbunden und nicht scharfgeschaltet ist, und stoße sie zusammen. 

!!! note
    Wenn der Entleiher keinen Beschleunigungssensor hat, muss er manuell in den Binding-Modus gehen.