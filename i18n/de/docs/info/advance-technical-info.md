---
template: main.html
description: Technische Debug-Referenz für LUA-Statuscodes und Debug-Logging-Defines.
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

Diese Seite erklärt die technischere Seite, um Dinge selbst zu debuggen.

## LUA-Status {#lua-status}
Im Normalzustand zeigt die obere rechte Ecke des LUA `-` oder `C` für den RX-Verbindungsstatus an. Bei Warning oder Critical Warning zeigt die obere rechte Ecke des LUA eine Zahl zum Debuggen an, da der LUA-Titel nur die derzeit kritischste Warnung anzeigt.

Wenn du die Zahl in der oberen rechten Ecke in Bits umwandelst, kannst du die laufenden Warnungen dekodieren.

| Bit | Status | Lösung |
| ---- | -------------------------------- | ----------------------------------------------------------------- |
0 | RX-Verbindungsstatus | Verbinde einen RX mit einer TLM-Ratio ungleich ``Off`` |
1 | Reservierter Status ||
2 | Model-Mismatch-Warnung | Setze ModelMatch auf Off oder wähle/setze die richtige Model ID |
3 | Armed-Status | LUA sollte geschlossen werden, um die gesendeten Stick-Kommandos zu maximieren |
4 | Reservierte Warnung | |
5 | Nicht während verbunden | Ändere diesen Parameter nicht, wenn du mit einem RX verbunden bist |
6 | Reservierte Critical-Warning | |
7 | Reservierte Critical-Warning | |

## DEBUG-Logging {#debug-logging}
| Defines | Beschreibung |
| -------------------------------- | ----------------------------------------------------------------- |
| `-DDEBUG_LOG` | Aktiviert Debug-Nachrichten, wenn deaktiviert sind alle Debugging-Optionen (beginnend mit DEBUG_) deaktiviert |
| `-DDEBUG_LOG_VERBOSE` | Verwende stattdessen DEBUG_LOG_VERBOSE (oder beides), um ausführliches Debug-Logging zu sehen (spammy stuff) |
| `-DDEBUG_RX_SCOREBOARD` | Druckt einen Buchstaben für jedes empfangene oder verpasste Paket (RX-Debugging) |
| `-DDEBUG_CRSF_NO_OUTPUT` | Sendet keine RC-Nachrichten über UART |
| `-DDEBUG_BF_LINK_STATS` | Diese Debugging-Optionen senden zusätzliche Informationen an Betaflight im LinkStatistics-Paket |
