---
template: main.html
description: Configuración de VSCode, PlatformIO y Git para el desarrollo de firmware ExpressLRS.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)


!!! note Nota
    La siguiente sección está dirigida a usuarios avanzados que quieren trastear directamente con el código fuente.

## Configuración de la toolchain (avanzado) {#toolchain-setup-advanced}

`ExpressLRS` está escrito en C++ usando el framework Arduino.

 * En lugar de usar el IDE de Arduino (seamos sinceros: 🗿 es poco manejable), usamos [PlatformIO](https://platformio.org/)
 * Para facilitar el uso de `pio` recomendamos usar la [extensión ](https://platformio.org/install/ide?install=vscode) para `Visual Studio Code`

### PlatformIO {#platformio}

1. 🔽 **Descarga** una copia de [VSCode](https://code.visualstudio.com/) para tu ordenador
2. 📂 **Abre** VSCode, y haz clic en el icono "__Extensions__" en la barra de herramientas de la derecha (consulta [Managing Extensions](https://code.visualstudio.com/docs/editor/extension-gallery) 📘)
3. 🔎 En el cuadro de búsqueda, escribe `platformio`, e **instala** la **extensión** (consulta [la documentación de `pio install`](https://platformio.org/install/ide?install=vscode) 📚)

### Configuración de Git {#git-setup}

Recomendamos usar el cliente Git integrado de VSCode, ya que necesita el menor software de terceros posible 🤖.

1. 🔽 **Descarga** una copia de [git](https://git-scm.com/downloads) (esto también se necesita para `PlatformIO`)
2. Instala `git`, haz clic en **yes** en las opciones predeterminadas (hay **MUCHAS** 💯)

!!! important
    Asegúrate de seleccionar esta opción durante la instalación, añade git al PATH, lo cual es necesario para que VSCode clone (el paso siguiente).

<figure markdown>
![instalación de git](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/git_path_option.png)
</figure>

### Clonar el repo {#cloning-the-repo}
* En VSCode abre la `command palette` (usando `Cmd+Shift+P` en MacOS o `Ctrl+Shift+P` en Windows)
* Enter `Git: Clone`

<figure markdown>
![clonar el repositorio](../assets/images/gitclone.png)
</figure>

* ¡Haz clic en eso! 👈
* Después, introduce la URL del repo de ExpressLRS -> `https://github.com/ExpressLRS/ExpressLRS.git` 💻
* Elige una carpeta para ExpressLRS. 📂

### Seleccionar la última release {#selecting-the-latest-release}
Antes de poder compilar algo, necesitas seleccionar una release de compilación de ELRS. Por ejemplo, la release [0.1.0-RC1](https://github.com/ExpressLRS/ExpressLRS/releases/tag/0.1.0-RC1). En Visual Studio Code selecciona ese tag. La ubicación del selector se muestra abajo. 🖱️

<figure markdown>
![última versión](../assets/images/src.png)
</figure>

<figure markdown>
![Selección de rama](../assets/images/selector.png)
</figure>

Haz clic en el selector, y después escribe el nombre del tag, en este caso `0.1.0-RC1`.

### Compilación con PlatformIO {#platformio-building}

Cuando hayas pasado un momento único configurando tu toolchain 🧰 estarás **listo** para flashear ⚡ ExpressLRS al [hardware](https://github.com/ExpressLRS/ExpressLRS/wiki/Supported-Off-The-Shelf-Hardware) compatible.

### Compilar targets usando PlatformIO {#building-targets-using-platformio}

1. 📂 Cuando lances `Visual Studio Code` por primera vez, deberías ver la `PlatformIO Home Page` en una pestaña.
Haz clic en el botón `Open Project`. Navega al directorio del repo `ExpressLRS`. Navega a la carpeta `src` (p. ej. `./ExpressLRS/src/`). Finalmente, pulsa el botón `Open`.
2. ✏️ Edita el archivo [`./src/user_defines.txt`](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/user_defines.txt) para definir variables específicas de usuario. 😈 ¡Por favor asegúrate de editar el archivo según __tus__ necesidades!
3. 📊 En la barra de herramientas de la izquierda, haz clic en el icono de PlatformIO, que mostrará la lista de tareas. Ahora, selecciona Project Tasks, expande tu target deseado y selecciona Build/Upload (según el método). Deberías ver el resultado en el terminal.
4. 🙃 Si algo salió mal - comprueba también el `Terminal`. Contendrá al menos una pista de cuál es el problema. ¡Pide más ayuda a la [comunidad](https://github.com/ExpressLRS/ExpressLRS/wiki#community) 🧑‍🔧!

## Actualizar tu repo local {#updating-your-local-repo}

Has clonado el repositorio y ahora te preguntas cómo conseguir nuevas actualizaciones más adelante. ¡Entonces este documento es para ti!
Aquí hay una introducción sobre cómo mantener tu copia local del repositorio actualizada.

### Método 1: La manera limpia - Fetch & Reset {#method-1-the-clean-way-fetch-reset}

Probablemente el **método más fácil y menos problemático**, sin embargo, sobrescribirá cualquier cambio que hayas hecho en tu copia local. :warning:

1. Abre el terminal

    Puedes abrir directamente `bash/cmd` y navegar a la carpeta de tu proyecto, o abrir un terminal integrado en VSCode:

    - Abre la `command palette` (usando `Cmd+Shift+P` en MacOS o `Ctrl+Shift+P` en Windows)
    - Enter: `Create New Integrated Terminal`

        <figure markdown>
        ![Terminal](../assets/images/vscodeTerminal.png)
        </figure>

2. En el terminal, escribe: `git fetch -pu && git reset --hard origin/master`

    Esto te traerá la última versión y destruirá cualquier cambio local que hayas hecho.

### Método 2: La manera perezosa - Commit, Pull & Merge {#method-2-the-lazy-way-commit-pull-merge}

La ventaja que este método tiene sobre el primer método es que todos tus cambios en el user_defines.txt (o en cualquier otro archivo, de hecho) se fusionarán con cualquier nueva actualización. Hay una posibilidad de que, si los cambios son demasiado grandes, puedas terminar con un conflicto de fusión. Si eso no te apetece, quédate con el primer método.

1. Haz commit de tus cambios a tu repositorio local

    - En VSCode abre la `command palette` (usando `Cmd+Shift+P` en MacOS o `Ctrl+Shift+P` en Windows)
    - Enter: `Git: Commit`

        VSCode te dirá que hay cambios sin preparar y preguntará si quieres añadirlos al commit. ¡Confírmalo! Esto solo hará commit de tus cambios en el user_defines.txt a tu repositorio local. Sin problemas, ¡no estás sobrescribiendo nada en GitHub! :octocat:

2. Abre el terminal, el cómo se detalla en el método 1

3. En el terminal, escribe: `git pull -f`

    Esto traerá una nueva revisión del repositorio remoto a tu repositorio local y la fusionará automáticamente con tus cambios.

## Evita que user_defines.txt acabe en un commit o sea sobrescrito {#avoid-user_definestxt-ending-up-in-a-commit-or-getting-overwritten}

No modifiques ``user_defines.txt`` para configurar tu configuración local. En su lugar, crea un nuevo archivo de texto ``super_defines.txt` en la misma ubicación que `user_defines.txt` para definir tu configuración de compilación local. `super_defines.txt` será ignorado por git y no será parte de ningún commit ni será sobrescrito por los pulls. Ejemplo de `super_defines.txt`:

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

Nota: el flag `!` se llama flag de eliminación. Elimina otros flags que coincidan completamente con el texto después del `!`.

## Configuración de la toolchain (avanzado) para usuarios de Linux {#toolchain-setup-advanced-for-linux-users}

!!! note Nota
    Estas instrucciones están pensadas como una guía de inicio rápido para quienes desarrollan en Linux.
    Típicamente los desarrolladores en Linux no necesitan mucha explicación y simplemente buscan los comandos correctos para la toolchain.
    Esto es lo que esta guía proporcionará, sin ningún empujón para usar el IDE Microsoft VSCode.


### Clonar el repo {#cloning-the-repo_1}
Abre un Shell (Bash) en tu espacio de trabajo habitual y clona el repo recursivamente como siempre, y cámbiate a ese directorio.
Se asume que los usuarios de Linux saben usar git.

```
git clone --recursive https://github.com/ExpressLRS/ExpressLRS.git
cd ExpressLRS
```

### PlatformIO {#platformio_1}
PlatformIO está disponible como paquete de Python y puede instalarse vía Pip.
Siguiendo las mejores prácticas, primero crearemos un entorno virtual en el directorio del repo.

1. Instala virtual-env (por si acaso no está instalado por defecto)

```
pip install virtual-env
```

2. Configura un entorno virtual para no contaminar la instalación de python de tu sistema.
No importa dónde lo crees, pero tiene sentido crearlo en el directorio del proyecto, porque la mejor práctica es tener un venv separado para cada proyecto de python.

```
python -m venv .venv
source .venv/bin/activate
```

3. Instala los paquetes de python requeridos. `empy` y `pexpect` se listan porque módulos como `dronecan` no especifican correctamente
sus dependencias para que pip las instale automáticamente.

```
pip install platformio dronecan setuptools empy==3.3.4 pexpect
```

### Compilación de targets usando PlatformIO {#building-targets-using-platformio_1}

El paquete platformio viene con el ejecutable [pio](https://docs.platformio.org/en/latest/core/userguide/cmd_run.html).
Es el comando de compilación de la toolchain.
`pio` espera un archivo `platformio.ini` en el directorio donde se invoca, así que cámbiate primero al directorio src.

Ahí busca y abre el archivo `user_defines.txt` en tu editor favorito.
Este archivo contiene los build flags que conoces del ELRS Configurator.
Como mínimo, descomenta la línea de tu dominio regulatorio. Ese es el requisito mínimo para que la compilación funcione.
También puede que quieras establecer tu binding phrase y todo lo demás que normalmente establecerías en el ELRS Configurator.

Para verificar que tu entorno de compilación funciona, empieza a compilar el firmware para un target 900Mhz común. Obviamente necesita una configuración de dominio regulatorio correspondiente.

```
cd src
pio run --environment Unified_ESP32_900_RX_via_BetaflightPassthrough
```

En algún punto al final de la compilación se te pedirá seleccionar alguna configuración entre diferentes fabricantes y productos.
Esto establece parámetros para aprovisionar un binario de software unificado con información sobre el hardware del dispositivo, p. ej. si el dispositivo tiene un amplificador de potencia, diversidad, etc. .

Cuando llegues a ese punto, esto indica que todo funcionó. Ahora puedes abortar con Ctrl-C y Enter.

### Encontrar la configuración correcta para tu target {#finding-the-right-configuration-for-your-target}

Esta es la parte más complicada y oscura del proyecto ELRS.
Navegar por el archivo `platformio.ini` ya da pistas sobre el entorno correcto, pero típicamente necesitas mirar en los [targets](https://github.com/ExpressLRS/targets) y en los [devices](https://github.com/ExpressLRS/ExpressLRS-Configurator/tree/master/devices) para rastrear qué seleccionaría el configurador para tu dispositivo.
Otra opción es mirar en los logs del ELRS Configurator después de que flashee tu dispositivo. Deberías encontrar la llamada a pio junto con los argumentos ahí.

### Flasheo {#flashing}

Cuando seleccionas `--target upload` y proporcionas un `--upload-port`, pio flashearán el dispositivo como paso final de la compilación, preguntándote de nuevo sobre fabricante / dispositivo. Detrás de escena, pio entonces invoca [esptool](https://github.com/espressif/esptool).

```
pio run --target upload --environment Unified_ESP32_900_RX_via_BetaflightPassthrough --upload-port /dev/ttyUSB0
```

