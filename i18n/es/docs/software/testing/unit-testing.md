---
template: main.html
description: Ejecutar las pruebas unitarias de ExpressLRS con PlatformIO y la plataforma nativa.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Herramientas {#tools}

Asumiendo que tienes Visual Studio Code y PlatformIO instalados

## Prerrequisito de Windows {#windows-prerequisite}

* Instala mingw-w64 desde [sourceforge.net](https://sourceforge.net/projects/mingw-w64/files/Toolchains%20targetting%20Win32/Personal%20Builds/mingw-builds/installer/mingw-w64-install.exe/download)
* En la barra de búsqueda de windows escribe `env` y selecciona __Edit the system environment variables__
* Haz clic en el botón `Environment Variables...` y en la sección `System variables` haz doble clic en `Path` y haz clic en `New` y luego pega `C:\Program Files (x86)\mingw-w64\i686-8.1.0-posix-dwarf-rt_v6-rev0\mingw32\bin`. Esta ruta puede ser diferente en tu sistema, pero es la ruta donde mingw-w64 fue instalado previamente y donde se encuentra `g++.exe`.

## Ejecutar las pruebas {#running-the-tests}

* En VSCode con el proyecto ExpressLRS abierto, haz clic en el botón `New Terminal` en la barra de estado
* Asegúrate de que la plataforma nativa está instalada introduciendo `pio platform install native` en la ventana del terminal.
* Ahora puedes introducir `pio test -e native` para ejecutar las pruebas.
* También es posible usar el módulo PlatformIO y seleccionar Native/Advanced/Test en la lista de selección de target.
