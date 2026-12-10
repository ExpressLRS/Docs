---
template: main.html
description: Ausführen von ExpressLRS-Unit-Tests mit PlatformIO und der nativen Plattform.
---

![Software-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Tools {#tools}

Vorausgesetzt, du hast Visual Studio Code und PlatformIO installiert

## Windows-Voraussetzung {#windows-prerequisite}

* Installiere mingw-w64 von [sourceforge.net](https://sourceforge.net/projects/mingw-w64/files/Toolchains%20targetting%20Win32/Personal%20Builds/mingw-builds/installer/mingw-w64-install.exe/download)
* Gib in der Windows-Suchleiste `env` ein und wähle __Edit the system environment variables__
* Klicke auf die `Environment Variables...`-Schaltfläche und doppelklicke im Abschnitt `System variables` auf `Path` und klicke auf `New`, dann füge `C:\Program Files (x86)\mingw-w64\i686-8.1.0-posix-dwarf-rt_v6-rev0\mingw32\bin` ein. Dieser Pfad kann auf deinem System anders sein, aber es ist der Pfad, unter dem mingw-w64 zuvor installiert wurde und wo `g++.exe` liegt.

## Ausführen der Tests {#running-the-tests}

* Klicke in VSCode mit offenem ExpressLRS-Projekt auf die `New Terminal`-Schaltfläche in der Statusleiste
* Stelle sicher, dass die native-Plattform installiert ist, indem du `pio platform install native` in das Terminal-Fenster eingibst.
* Jetzt kannst du `pio test -e native` eingeben, um die Tests auszuführen.
* Es ist auch möglich, das PlatformIO-Modul zu verwenden und Native/Advanced/Test in der Target-Auswahlliste zu wählen.
