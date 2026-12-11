---
template: main.html
description: Configurando VSCode, PlatformIO e Git para desenvolvimento de firmware ExpressLRS.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)


!!! note "Nota"
    A seção a seguir é destinada a usuários avançados que pretendem mexer no código fonte diretamente.

## Configuração da Toolchain (Avançado) {#toolchain-setup-advanced}

`ExpressLRS` é escrito em C++ usando o framework Arduino.

 * Ao invés de usar o Arduino IDE (o que, vamos encarar, 🗿 é meio truncado), nós usamos o [PlatformIO](https://platformio.org/)
 * Para facilitar o uso do `pio`, recomendamos usar a [extensão](https://platformio.org/install/ide?install=vscode) para o `Visual Studio Code`

### PlatformIO {#platformio}

1. 🔽 **Baixe** uma cópia do [VSCode](https://code.visualstudio.com/) para o seu computador
2. 📂 **Abra** o VSCode, e clique no ícone "__Extensions__" na barra de ferramentas à direita (veja [Managing Extensions](https://code.visualstudio.com/docs/editor/extension-gallery) 📘)
3. 🔎 Na caixa de pesquisa, digite `platformio`, e **instale** a **extensão** (veja [a documentação do `pio install`](https://platformio.org/install/ide?install=vscode) 📚)

### Configuração do Git {#git-setup}

Recomendamos usar o cliente Git embutido do VSCode, pois ele requer o mínimo de software de terceiros 🤖.

1. 🔽 **Baixe** uma cópia do [git](https://git-scm.com/downloads) (isto também é necessário para o `PlatformIO`)
2. Instale o `git`, clique **yes** nas opções padrão (há um **MUITO** 💯 delas)

!!! important
    Certifique-se de selecionar esta opção durante a instalação; ela adiciona o git ao PATH, o que é necessário para o clone do VSCode (o próximo passo).

<figure markdown>
![instalação do git](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/git_path_option.png)
</figure>

### Clonando o Repositório {#cloning-the-repo}
* No VSCode, abra o `command palette` (usando `Cmd+Shift+P` no MacOS ou `Ctrl+Shift+P` no Windows)
* Digite `Git: Clone`

<figure markdown>
![clonar repositório](../assets/images/gitclone.png)
</figure>

* Clique nisso! 👈
* Então, digite a URL do Repositório ExpressLRS -> `https://github.com/ExpressLRS/ExpressLRS.git` 💻
* Escolha uma pasta para o ExpressLRS. 📂

### Selecionando o Lançamento Mais Recente {#selecting-the-latest-release}
Antes que possamos fazer qualquer build, você precisa selecionar um build de lançamento do ELRS. Por exemplo, o lançamento [0.1.0-RC1](https://github.com/ExpressLRS/ExpressLRS/releases/tag/0.1.0-RC1). No Visual Studio Code, selecione essa tag. A localização do seletor é mostrada abaixo. 🖱️

<figure markdown>
![lançamento mais recente](../assets/images/src.png)
</figure>

<figure markdown>
![seleção de branch](../assets/images/selector.png)
</figure>

Clique no seletor, e depois digite o nome da tag; neste caso, `0.1.0-RC1`.

### Build no PlatformIO {#platformio-building}

Depois de você ter tido a vida que sempre sonhou configurando sua toolchain 🧰, você está **pronto** para Flashear ⚡ o ExpressLRS no [hardware](https://github.com/ExpressLRS/ExpressLRS/wiki/Supported-Off-The-Shelf-Hardware) suportado.

### Fazendo Builds de Targets usando o PlatformIO {#building-targets-using-platformio}

1. 📂 Quando você iniciar o `Visual Studio Code` pela primeira vez, você deve ver a `PlatformIO Home Page` em uma aba.
Clique no botão `Open Project`. Navegue até o diretório do repositório `ExpressLRS`. Navegue até a pasta `src` (ou seja, `./ExpressLRS/src/`). Finalmente, pressione o botão `Open`.
2. ✏️ Edite o arquivo [`./src/user_defines.txt`](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/user_defines.txt) para definir variáveis específicas do usuário. 😈 Por favor, certifique-se de editar o arquivo de acordo com __suas__ necessidades!
3. 📊 Na barra de ferramentas à esquerda, clique no ícone do PlatformIO, que mostrará a lista de tarefas. Agora, selecione Project Tasks, expanda o target desejado e selecione Build/Upload (dependendo do método). Você deve ver o resultado no terminal.
4. 🙃 Se algo deu errado - por favor, verifique o `Terminal` também. Ele conterá pelo menos uma pista do que o problema é. Por favor, peça ajuda adicional à [comunidade](https://github.com/ExpressLRS/ExpressLRS/wiki#community)🧑‍🔧!

## Atualizando o seu Repositório Local {#updating-your-local-repo}

Você clonou o repositório e agora está se perguntando como obter novas atualizações mais adiante. Então este documento é para você!
Aqui está uma introdução sobre como manter a sua cópia local do repositório atualizada.

### Método 1: O Jeito Limpo - Fetch & Reset {#method-1-the-clean-way-fetch-reset}

Provavelmente o **método mais fácil e menos problemático**; contudo, ele vai sobrescrever quaisquer alterações que você tenha feito na sua cópia local. :warning:

1. Abra o terminal

    Você pode simplesmente abrir `bash/cmd` e navegar até a pasta do seu projeto ou abrir um terminal integrado no VSCode:

    - Abra o `command palette` (usando `Cmd+Shift+P` no MacOS ou `Ctrl+Shift+P` no Windows)
    - Digite: `Create New Integrated Terminal`

        <figure markdown>
        ![Terminal](../assets/images/vscodeTerminal.png)
        </figure>

2. No terminal, digite: `git fetch -pu && git reset --hard origin/master`

    Isto vai lhe dar a versão mais recente e destruir quaisquer alterações locais que você tenha feito.

### Método 2: O Jeito Preguiçoso - Commit, Pull & Merge {#method-2-the-lazy-way-commit-pull-merge}

A vantagem deste método sobre o primeiro método é que todas as suas alterações no user_defines.txt (ou em qualquer outro arquivo, aliás) serão mescladas com quaisquer novas atualizações. Há a possibilidade de que, se as alterações forem grandes demais, você possa acabar com um conflito de merge. Se isso não agradar você, fique com o primeiro método.

1. Faça commit das suas alterações no seu repositório local

    - No VSCode, abra o `command palette` (usando `Cmd+Shift+P` no MacOS ou `Ctrl+Shift+P` no Windows)
    - Digite: `Git: Commit`

        O VSCode vai lhe dizer que há alterações não preparadas e perguntar se você quer adicioná-las ao commit. Confirme isto! Isto vai apenas fazer commit das suas alterações no user_defines.txt para o seu repositório local. Fique tranquilo, você não está sobrescrevendo nada no GitHub! :octocat:

2. Abra o terminal; o como-fazer está detalhado no método 1

3. No terminal, digite: `git pull -f`

    Isto vai puxar uma nova revisão do repositório remoto para o seu repositório local e automaticamente mesclá-la com as suas alterações.

## Evite que o user_defines.txt Acabe em um Commit ou seja Sobrescrito {#avoid-user_definestxt-ending-up-in-a-commit-or-getting-overwritten}

Não altere o ``user_defines.txt`` para configurar a sua configuração local. Ao invés disso, crie um novo arquivo de texto ``super_defines.txt` no mesmo local que o `user_defines.txt` para definir a sua configuração de build local. O `super_defines.txt` será ignorado pelo git e não fará parte de nenhum commit e não será sobrescrito por pulls. Exemplo de `super_defines.txt`:

    #-DRegulatory_Domain_EU_CE_2400
    -DRegulatory_Domain_ISM_2400
    #-DRegulatory_Domain_FCC_915
    #-DRegulatory_Domain_EU_868

    -DMY_BINDING_PHRASE="bindphrase"
    -DHOME_WIFI_SSID="ssid"
    -DHOME_WIFI_PASSWORD="password"
    -DLOCK_ON_FIRST_CONNECTION

    -DUART_INVERTED

    !-DAUTO_WIFI_ON_INTERVAL=60
    -DAUTO_WIFI_ON_INTERVAL=40

Nota: a flag `!` é chamada de flag de remoção. Ela remove outras flags que correspondam completamente ao texto após o `!`.

## Configuração da Toolchain (Avançado) para Usuários Linux {#toolchain-setup-advanced-for-linux-users}

!!! note "Nota"
    Estas instruções são destinadas como um guia de início rápido para aqueles que desenvolvem no Linux.
    Tipicamente, desenvolvedores no Linux não precisam de muita explicação e apenas procuram os comandos certos para a toolchain.
    É o que este guia fornecerá, sem nenhuma insistência para usar a IDE Microsoft VSCode.


### Clonando o Repositório {#cloning-the-repo_1}
Abra um Shell (Bash) no seu espaço de trabalho regular e clone o repositório recursivamente como sempre e entre nesse diretório.
Presume-se que usuários Linux saibam como usar o git.

```
git clone --recursive https://github.com/ExpressLRS/ExpressLRS.git
cd ExpressLRS
```

### PlatformIO {#platformio_1}
O PlatformIO está disponível como um pacote Python e pode ser instalado via Pip.
Seguindo as melhores práticas, vamos criar um ambiente virtual no diretório do repositório primeiro.

1. Instale o virtual-env (apenas no caso de não estar instalado por padrão)

```
pip install virtual-env
```

2. Configure um ambiente virtual para não contaminar a instalação do python do seu sistema.
Não importa onde você o crie, mas faz sentido criá-lo no diretório do projeto, porque a melhor prática é ter um venv separado para cada projeto python.

```
python -m venv .venv
source .venv/bin/activate
```

3. Instale os pacotes python necessários. `empy` e `pexpect` estão listados porque módulos como `dronecan` falham em especificar corretamente
as suas dependências para o pip instalá-las automaticamente.

```
pip install platformio dronecan setuptools empy==3.3.4 pexpect
```

### Fazendo Builds de Targets usando o PlatformIO {#building-targets-using-platformio_1}

O pacote platformio vem com o executável [pio](https://docs.platformio.org/en/latest/core/userguide/cmd_run.html).
Ele é o comando de build da toolchain.
O `pio` espera um arquivo `platformio.ini` no diretório onde é invocado, então entre no diretório src primeiro.

lá, encontre e abra o arquivo `user_defines.txt` no seu editor favorito.
Este arquivo contém as flags de build que você conhece do ELRS Configurator.
Pelo menos descomente a linha para o seu domínio regulatório. Este é o requisito mínimo para o build funcionar.
Você também pode querer definir a sua frase de bind e tudo mais que você normalmente definiria no ELRS Configurator.

Para verificar se o seu ambiente de build funciona, comece a construir o firmware para um target 900Mhz comum. Obviamente, ele precisa de uma configuração de domínio regulatório correspondente.

```
cd src
pio run --environment Unified_ESP32_900_RX_via_BetaflightPassthrough
```

Em algum ponto no final do build, você será solicitado a selecionar alguma configuração entre diferentes fabricantes e produtos.
Isto define parâmetros para provisionar um binário de software unificado com informações sobre o hardware do dispositivo, ex.: se o dispositivo tem um amplificador de potência, diversidade, etc. .

Quando você chegar a esse ponto, isto indica que tudo funcionou. Você pode abortar com Ctrl-C e Enter agora.

### Encontrando a configuração certa para o seu target {#finding-the-right-configuration-for-your-target}

Esta é a parte mais complicada e obscura do projeto ELRS.
Navegar pelo arquivo `platformio.ini` já dá pistas sobre o ambiente correto, mas tipicamente você precisa olhar nos [targets](https://github.com/ExpressLRS/targets) e nos [devices](https://github.com/ExpressLRS/ExpressLRS-Configurator/tree/master/devices) para rastrear o que o configurador selecionaria para o seu dispositivo.
Outra opção é olhar nos logs do ELRS Configurator depois que ele flasheou o seu dispositivo. Você deve encontrar a chamada ao pio junto com os argumentos lá.

### Flashing {#flashing}

Quando você seleciona `--target upload` e fornece um `--upload-port`, o pio vai flashear o dispositivo como o passo final do build, novamente perguntando sobre fabricante / dispositivo. Por baixo dos panos, o pio então invoca o [esptool](https://github.com/espressif/esptool).

```
pio run --target upload --environment Unified_ESP32_900_RX_via_BetaflightPassthrough --upload-port /dev/ttyUSB0
```

