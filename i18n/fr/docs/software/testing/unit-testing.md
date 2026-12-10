---
template: main.html
description: Exécution des tests unitaires ExpressLRS avec PlatformIO et la plateforme native.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Outils {#tools}

En supposant que vous avez Visual Studio Code et PlatformIO installé

## Prérequis Windows {#windows-prerequisite}

* Installez mingw-w64 depuis [sourceforge.net](https://sourceforge.net/projects/mingw-w64/files/Toolchains%20targetting%20Win32/Personal%20Builds/mingw-builds/installer/mingw-w64-install.exe/download)
* Dans la barre de recherche windows tapez `env` et sélectionnez __Edit the system environment variables__
* Cliquez le bouton `Environment Variables...` et dans la section `System variables` double-cliquez `Path` et cliquez `New` puis collez `C:\Program Files (x86)\mingw-w64\i686-8.1.0-posix-dwarf-rt_v6-rev0\mingw32\bin`. Ce chemin pourrait être différent sur votre système, mais c'est le chemin où mingw-w64 a été installé précédemment et où `g++.exe` est situé.

## Exécution des tests {#running-the-tests}

* Dans VSCode avec le projet ExpressLRS ouvert, cliquez sur le bouton `New Terminal` dans la barre de statut
* Assurez-vous que la plateforme native est installée en entrant `pio platform install native` dans la fenêtre du terminal.
* Maintenant vous pouvez entrer `pio test -e native` pour exécuter les tests.
* Il est aussi possible d'utiliser le module PlatformIO et de sélectionner Native/Advanced/Test dans la liste de sélection du target.
