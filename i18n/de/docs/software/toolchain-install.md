---
template: main.html
description: Einrichten von VSCode, PlatformIO und Git für die ExpressLRS-Firmware-Entwicklung.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)


!!! note Hinweis
    Der folgende Abschnitt ist für fortgeschrittene Nutzer gedacht, die direkt im Source Code herumbasteln möchten.

## Toolchain-Setup (Fortgeschritten) {#toolchain-setup-advanced}

`ExpressLRS` ist in C++ geschrieben und verwendet das Arduino-Framework.

 * Anstelle der Arduino IDE (sei der Wahrheit ins Gesicht, 🗿 ist sie ziemlich sperrig) verwenden wir [PlatformIO](https://platformio.org/)
 * Um die Verwendung von `pio` zu erleichtern, empfehlen wir die [Extension](https://platformio.org/install/ide?install=vscode) für `Visual Studio Code`

### PlatformIO {#platformio}

1. 🔽 **Lade** eine Kopie von [VSCode](https://code.visualstudio.com/) für deinen Computer herunter
2. 📂 **Öffne** VSCode und klicke auf das "__Extensions__"-Symbol in der Symbolleiste rechts (siehe [Verwalten von Extensions](https://code.visualstudio.com/docs/editor/extension-gallery) 📘)
3. 🔎 Gib in die Suchbox `platformio` ein und **installiere** die **Extension** (siehe [die `pio install`-Dokumentation](https://platformio.org/install/ide?install=vscode) 📚)

### Git-Setup {#git-setup}

Wir empfehlen, den eingebauten Git-Client von VSCode zu verwenden, da er am wenigsten 3rd-Party-Software erfordert 🤖.

1. 🔽 **Lade** eine Kopie von [git](https://git-scm.com/downloads) herunter (dies wird auch für `PlatformIO` benötigt)
2. Installiere `git` und klicke bei den Standardoptionen auf **yes** (von denen gibt es jede **Menge** 💯)

!!! important
    Stelle sicher, dass du diese Option während der Installation auswählst; sie fügt git zu PATH hinzu, was für das Klonen mit VSCode (der nächste Schritt) erforderlich ist.

<figure markdown>
![git-Installation](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/git_path_option.png)
</figure>

### Klonen des Repo {#cloning-the-repo}
* Öffne in VSCode die `command palette` (mit `Cmd+Shift+P` auf MacOS oder `Ctrl+Shift+P` auf Windows)
* Gib `Git: Clone` ein

<figure markdown>
![Repo klonen](../assets/images/gitclone.png)
</figure>

* Klicke darauf! 👈
* Gib dann die ExpressLRS-Repo-URL ein -> `https://github.com/ExpressLRS/ExpressLRS.git` 💻
* Wähle einen Ordner für ExpressLRS. 📂

### Auswählen der neuesten Release {#selecting-the-latest-release}
Bevor wir bauen können, musst du ein Release-Build von ELRS auswählen. Zum Beispiel Release [0.1.0-RC1](https://github.com/ExpressLRS/ExpressLRS/releases/tag/0.1.0-RC1). Wähle diesen Tag in Visual Studio Code aus. Die Position des Selectors ist unten gezeigt. 🖱️

<figure markdown>
![neueste Release](../assets/images/src.png)
</figure>

<figure markdown>
![Branch-Auswahl](../assets/images/selector.png)
</figure>

Klicke auf den Selector und gib dann den Namen des Tags ein, in diesem Fall `0.1.0-RC1`.

### PlatformIO-Build {#platformio-building}

Nachdem du deine Toolchain 🧰 eingerichtet hast, bist du **bereit**, ExpressLRS mit ⚡ auf unterstützte [Hardware](https://github.com/ExpressLRS/ExpressLRS/wiki/Supported-Off-The-Shelf-Hardware) zu flashen.

### Targets mit PlatformIO bauen {#building-targets-using-platformio}

1. 📂 Wenn du `Visual Studio Code` zum ersten Mal startest, solltest du die `PlatformIO Home Page` in einem Tab sehen.
Klicke auf die `Open Project`-Schaltfläche. Navigiere zum `ExpressLRS`-Repo-Verzeichnis. Navigiere in den `src`-Ordner (d. h. `./ExpressLRS/src/`). Drücke schließlich die `Open`-Schaltfläche.
2. ✏️ Bearbeite die Datei [`./src/user_defines.txt`](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/user_defines.txt), um benutzerspezifische Variablen zu definieren. 😈 Stelle bitte sicher, dass du die Datei gemäß __deinen__ Bedürfnissen bearbeitest!
3. 📊 Klicke in der Symbolleiste links auf das PlatformIO-Symbol, was die Liste der Tasks anzeigt. Wähle jetzt Project Tasks, erweitere dein gewünschtes Target und wähle Build/Upload (je nach Methode). Das Ergebnis sollte im Terminal sichtbar sein.
4. 🙃 Wenn etwas schiefging, prüfe bitte auch das `Terminal`. Es enthält mindestens einen Hinweis darauf, worin das Problem liegt. Bitte frage die [Community](https://github.com/ExpressLRS/ExpressLRS/wiki#community) um weitere Hilfe 🧑‍🔧!

## Aktualisieren deines lokalen Repo {#updating-your-local-repo}

Du hast das Repo geklont und fragst dich jetzt, wie du künftig neue Updates erhältst. Dann ist dieses Dokument für dich!
Hier ist eine Einführung, wie du deine lokale Kopie des Repo auf dem neuesten Stand hältst.

### Methode 1: Der saubere Weg - Fetch & Reset {#method-1-the-clean-way-fetch-reset}

Wahrscheinlich die **einfachste und problemsüdeste Methode**, allerdings werden damit alle Änderungen überschrieben, die du an deiner lokalen Kopie vorgenommen hast. :warning:

1. Öffne das Terminal

    Du kannst entweder direkt `bash/cmd` öffnen und zu deinem Projektordner navigieren oder ein integriertes Terminal in VSCode öffnen:

    - Öffne die `command palette` (mit `Cmd+Shift+P` auf MacOS oder `Ctrl+Shift+P` auf Windows)
    - Enter: `Create New Integrated Terminal`

        <figure markdown>
        ![Terminal](../assets/images/vscodeTerminal.png)
        </figure>

2. Gib im Terminal ein: `git fetch -pu && git reset --hard origin/master`

    Dies holt dir die neueste Version und zerstört alle lokalen Änderungen, die du vorgenommen hast.

### Methode 2: Der faule Weg - Commit, Pull & Merge {#method-2-the-lazy-way-commit-pull-merge}

Der Vorteil dieser Methode gegenüber der ersten ist, dass all deine Änderungen an der user_defines.txt (oder einer anderen Datei) mit neuen Updates zusammengeführt werden. Es besteht die Möglichkeit, dass du bei zu großen Änderungen in einen Merge-Konflikt gerätst. Wenn dich das nicht anspricht, bleib bei der ersten Methode.

1. Commite deine Änderungen in dein lokales Repo

    - Öffne in VSCode die `command palette` (mit `Cmd+Shift+P` auf MacOS oder `Ctrl+Shift+P` auf Windows)
    - Enter: `Git: Commit`

        VSCode wird dir sagen, dass ungestagte Änderungen vorhanden sind und fragen, ob du sie zum Commit hinzufügen willst. Bestätige dies! Dies commited nur deine Änderungen an der user_defines.txt in dein lokales Repo. Keine Sorge, du überschreibst nichts auf GitHub! :octocat:

2. Öffne das Terminal; die Vorgehensweise ist in Methode 1 im Detail beschrieben

3. Gib im Terminal ein: `git pull -f`

    Dies zieht eine neue Revision des Remote-Repos in dein lokales Repo und führt sie automatisch mit deinen Änderungen zusammen.

## Vermeiden, dass user_defines.txt in einem Commit landet oder überschrieben wird {#avoid-user_definestxt-ending-up-in-a-commit-or-getting-overwritten}

Ändere nicht ``user_defines.txt``, um deine lokale Konfiguration einzurichten. Erstelle stattdessen eine neue Textdatei ``super_defines.txt` am selben Ort wie `user_defines.txt`, um deine lokale Build-Konfiguration zu definieren. `super_defines.txt` wird von git ignoriert, ist nicht Teil von Commits und wird durch Pulls nicht überschrieben. Beispiel `super_defines.txt`:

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

Hinweis: Das `!`-Flag nennt man removal flag. Es entfernt andere Flags, die vollständig mit dem Text nach dem `!` übereinstimmen.

## Toolchain-Setup (Fortgeschritten) für Linux-Nutzer {#toolchain-setup-advanced-for-linux-users}

!!! note Hinweis
    Diese Anweisungen sind als Schnellstart-Anleitung für jene gedacht, die unter Linux entwickeln.
    Entwickler unter Linux brauchen typischerweise wenig Erklärung und suchen nur nach den richtigen Befehlen für die Toolchain.
    Das wird dieser Leitfaden bereitstellen, ohne jeden Anstoß, Microsoft VSCode IDE zu verwenden.


### Klonen des Repo {#cloning-the-repo_1}
Öffne eine Shell (Bash) in deinem regulären Arbeitsbereich und klone das Repo wie immer rekursiv und wechsle in dieses Verzeichnis.
Es wird vorausgesetzt, dass Linux-Nutzer wissen, wie man git verwendet.

```
git clone --recursive https://github.com/ExpressLRS/ExpressLRS.git
cd ExpressLRS
```

### PlatformIO {#platformio_1}
PlatformIO ist als Python-Package verfügbar und kann über Pip installiert werden.
Den Best Practices folgend erstellen wir zuerst eine virtuelle Umgebung im Repo-Verzeichnis.

1. Installiere virtual-env (für den Fall, dass es nicht standardmäßig installiert ist)

```
pip install virtual-env
```

2. Richte eine virtuelle Umgebung ein, um die Python-Installation deines Systems nicht zu verfälschen.
Es ist egal, wo du dies erstellst, aber es ist sinnvoll, es im Projektverzeichnis zu erstellen, denn Best Practice ist, für jedes Python-Projekt ein separates venv zu haben.

```
python -m venv .venv
source .venv/bin/activate
```

3. Installiere die erforderlichen Python-Pakete. `empy` und `pexpect` sind aufgeführt, weil Module wie `dronecan` versäumen, ihre Abhängigkeiten korrekt anzugeben,
damit pip sie automatisch installieren kann.

```
pip install platformio dronecan setuptools empy==3.3.4 pexpect
```

### Targets mit PlatformIO bauen {#building-targets-using-platformio_1}

Das PlatformIO-Package wird mit der [pio](https://docs.platformio.org/en/latest/core/userguide/cmd_run.html)-Executable geliefert.
Es ist der Build-Befehl der Toolchain.
`pio` erwartet eine `platformio.ini`-Datei in dem Verzeichnis, in dem es aufgerufen wird, wechsle also zuerst in das src-Verzeichnis.

Finde dort die `user_defines.txt`-Datei und öffne sie in deinem Lieblingseditor.
Diese Datei enthält die Build-Flags, die du vom ELRS-Configurator kennst.
Mindestens die Zeile für deine Regulatory Domain auskommentieren. Das ist die Mindestanforderung, damit der Build funktioniert.
Du möchtest vielleicht auch deine Binding Phrase und alles andere setzen, was du normalerweise im ELRS-Configurator setzen würdest.

Um zu überprüfen, dass deine Build-Umgebung funktioniert, starte den Build der Firmware für ein gängiges 900MHz-Target. Es benötigt offensichtlich eine entsprechende Regulatory-Domain-Einstellung.

```
cd src
pio run --environment Unified_ESP32_900_RX_via_BetaflightPassthrough
```

Irgendwann am Ende des Builds wirst du aufgefordert, eine Konfiguration zwischen verschiedenen Herstellern und Produkten auszuwählen.
Dies setzt Parameter, um eine einheitliche Software-Binärdatei mit Informationen über die Hardware des Geräts zu versehen, z. B. ob das Gerät einen Leistungsverstärker, Diversity usw. hat.

Wenn du diesen Punkt erreichst, zeigt das, dass alles funktioniert hat. Du kannst jetzt mit Ctrl-C und Enter abbrechen.

### Finden der richtigen Konfiguration für dein Target {#finding-the-right-configuration-for-your-target}

Dies ist der verwirrendste und undurchsichtigste Teil des ELRS-Projekts.
Das Durchblättern der `platformio.ini`-Datei gibt bereits Hinweise auf die richtige Umgebung, aber typischerweise musst du in die [Targets](https://github.com/ExpressLRS/targets) und in die [Devices](https://github.com/ExpressLRS/ExpressLRS-Configurator/tree/master/devices) schauen, um nachzuvollziehen, was der Configurator für dein Gerät auswählen würde.
Eine andere Option ist, in die Logs des ELRS-Configurators zu schauen, nachdem er dein Gerät geflasht hat. Dort solltest du den Aufruf von pio zusammen mit den Argumenten finden.

### Flashen {#flashing}

Wenn du `--target upload` auswählst und einen `--upload-port` angibst, wird pio das Gerät als letzten Schritt des Builds flashen und dich wieder nach Hersteller/Gerät fragen. Unter der Haube ruft pio dann [esptool](https://github.com/espressif/esptool) auf.

```
pio run --target upload --environment Unified_ESP32_900_RX_via_BetaflightPassthrough --upload-port /dev/ttyUSB0
```

