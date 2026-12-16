---
template: main.html
description: Executando os testes unitários do ExpressLRS com PlatformIO e a plataforma nativa.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Ferramentas {#tools}

Assumindo que você tem o Visual Studio Code e o PlatformIO instalados

## Pré-requisito do Windows {#windows-prerequisite}

* Instale o mingw-w64 de [sourceforge.net](https://sourceforge.net/projects/mingw-w64/files/Toolchains%20targetting%20Win32/Personal%20Builds/mingw-builds/installer/mingw-w64-install.exe/download)
* Na barra de pesquisa do windows, digite `env` e selecione __Edit the system environment variables__
* Clique no botão `Environment Variables...` e na seção `System variables` clique duas vezes em `Path` e clique em `New` e depois cole `C:\Program Files (x86)\mingw-w64\i686-8.1.0-posix-dwarf-rt_v6-rev0\mingw32\bin`. Este caminho pode ser diferente no seu sistema, mas é o caminho onde o mingw-w64 foi instalado previamente e onde `g++.exe` está localizado.

## Executando os testes {#running-the-tests}

* No VSCode com o projeto ExpressLRS aberto, clique no botão `New Terminal` na barra de status
* Garanta que a plataforma nativa está instalada digitando `pio platform install native` na janela do terminal.
* Agora você pode digitar `pio test -e native` para executar os testes.
* Também é possível usar o módulo PlatformIO e selecionar Native/Advanced/Test na lista de seleção de target.
