---
template: main.html
description: ExpressLRS Init Rate oder die Paketrate, mit der der Empfänger beginnt, auf das Sync-Paket zu prüfen.
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

### Was ist mit der Lua-Init-Rate-Option passiert? {#what-happened-to-the-lua-init-rate-option}

Die `Init Rate`-Receiver-Lua-Option wurde in ExpressLRS 3.4 zugunsten der automatischen Init-Rate-Speicherung entfernt.

### Was ist die Init Rate? {#what-is-init-rate}

Beim Start lauscht der Empfänger auf das Sync-Paket, beginnend mit dem schnellsten RF-Modus oder der schnellsten Paketrate, hinunter zur langsamsten, dann zyklisiert er, bis er endlich synct und bindet.  Die `Initialization Rate` steuert die Paketrate, mit der der Empfänger zu prüfen beginnt, was eine fast sofortige Verbindung erlauben kann, wenn der Empfänger eingeschaltet wird.

Die Init Rate wird seit ExpressLRS 3.5.6 gespeichert, wenn eine Verbindung hergestellt wird, und es sind keine weiteren Schritte erforderlich. In ExpressLRS 3.4.x und den meisten 3.5.x wird die Init Rate jedoch stattdessen gespeichert, wenn eine Verbindung endet, und erfordert einen der zusätzlichen Schritte unten, um die Init Rate zu verankern.

### Setzen der Init Rate (nur vor ExpressLRS 3.5.6) {#setting-init-rate-before-expresslrs-356-only}

#### Methode 1: Zu Rate wechseln {#method-1-switch-to-rate}

* Schalte sowohl einen Empfänger als auch einen Sender ein und warte, bis sie sich mit einer beliebigen Paketrate verbinden.
* Wähle am Sender die Paketrate, auf die die Init Rate des Empfängers gesetzt werden soll.
  * **HINWEIS** Die Paketrate muss tatsächlich wechseln, damit die Einstellung gesendet wird. Dies bedeutet, von der gewünschten Paketrate wegzuwechseln und dann zurück, falls bereits mit der gewünschten Rate verbunden.
* Der Empfänger geht kurz in den Failsafe, wenn er den Paketmodus wechselt, und speichert die Zielrate.

Der Empfänger wird jetzt beim nächsten Start mit der gewählten Rate booten.

#### Methode 2: Sender aus {#method-2-transmitter-power-off}

* Schalte den Sender ein und wähle die Paketrate, auf die die Init Rate des Empfängers gesetzt werden soll.
* Schalte den Empfänger ein und warte, bis er sich verbindet. Die LED am Empfänger sollte dauerhaft an sein / nicht blinken.
* Schalte den Sender aus, während der Empfänger noch verbunden ist, und umgehe dabei alle EdgeTX-Warnungen.
* Der Empfänger sollte in den Failsafe gehen und die LED wird wieder zu blinken beginnen.

Der Empfänger wird jetzt beim nächsten Start mit der gewählten Rate booten.
