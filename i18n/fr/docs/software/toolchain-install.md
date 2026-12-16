---
template: main.html
description: Configuration de VSCode, PlatformIO, et Git pour le développement du firmware ExpressLRS.
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)


!!! note "Note"
    La section suivante est destinée aux utilisateurs avancés qui ont l'intention de bidouiller le code source directement.

## Configuration de la toolchain (Avancé) {#toolchain-setup-advanced}

`ExpressLRS` est écrit en C++ utilisant le framework Arduino.

 * Plutôt que d'utiliser l'Arduino IDE (avouons-le, 🗿 est assez peu maniable), nous utilisons [PlatformIO](https://platformio.org/)
 * Pour faciliter l'utilisation de `pio` nous recommandons d'utiliser l'[extension ](https://platformio.org/install/ide?install=vscode) pour `Visual Studio Code`

### PlatformIO {#platformio}

1. 🔽 **Téléchargez** une copie de [VSCode](https://code.visualstudio.com/) pour votre ordinateur
2. 📂 **Ouvrez** VSCode, et cliquez sur l'icône "__Extensions__" dans la barre d'outils à droite (voir [Managing Extensions](https://code.visualstudio.com/docs/editor/extension-gallery) 📘)
3. 🔎 Dans la boîte de recherche, entrez `platformio`, et **installez** l'**extension** (voir [la documentation `pio install`](https://platformio.org/install/ide?install=vscode) 📚)

### Configuration de Git {#git-setup}

Nous recommandons d'utiliser le client Git intégré de VSCode, car cela nécessite le moins de logiciels tiers possible 🤖.

1. 🔽 **Téléchargez** une copie de [git](https://git-scm.com/downloads) ( ceci est aussi nécessaire pour `PlatformIO`)
2. Installez `git`, cliquez **oui** aux options par défaut (et il y en a **BEAUCOUP** 💯)

!!! important
    Assurez-vous de sélectionner cette option pendant l'installation, elle ajoute git au PATH ce qui est nécessaire pour le clonage VSCode (l'étape suivante).

<figure markdown>
![git install](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/git_path_option.png)
</figure>

### Cloner le dépôt {#cloning-the-repo}
* Dans VSCode ouvrez la `command palette` (en utilisant `Cmd+Shift+P` sur MacOS ou `Ctrl+Shift+P` sur Windows)
* Enter `Git: Clone`

<figure markdown>
![clone repo](../assets/images/gitclone.png)
</figure>

* Click that! 👈
* Ensuite, entrez l'URL du dépôt ExpressLRS -> `https://github.com/ExpressLRS/ExpressLRS.git` 💻
* Choisissez un dossier pour ExpressLRS. 📂

### Sélectionner la dernière version {#selecting-the-latest-release}
Avant de pouvoir compiler quoi que ce soit, vous devez sélectionner une version de release d'ELRS. Par exemple, la release [0.1.0-RC1](https://github.com/ExpressLRS/ExpressLRS/releases/tag/0.1.0-RC1). Dans Visual Studio Code sélectionnez ce tag. L'emplacement du sélecteur est montré ci-dessous. 🖱️

<figure markdown>
![latest release](../assets/images/src.png)
</figure>

<figure markdown>
![Sélection de la branche](../assets/images/selector.png)
</figure>

Cliquez le sélecteur, puis tapez le nom du tag, dans ce cas `0.1.0-RC1`.

### Construction PlatformIO {#platformio-building}

Après avoir passé une vie entière à configurer votre toolchain 🧰, vous êtes **prêt** à Flasher ⚡ ExpressLRS sur le [matériel](https://github.com/ExpressLRS/ExpressLRS/wiki/Supported-Off-The-Shelf-Hardware) supporté.

### Construction des targets avec PlatformIO {#building-targets-using-platformio}

1. 📂 Quand vous lancez pour la première fois `Visual Studio Code`, vous devriez voir la `PlatformIO Home Page` dans un onglet.
Cliquez le bouton `Open Project`. Naviguez vers le répertoire du dépôt `ExpressLRS`. Naviguez dans le dossier `src` (c.-à-d. `./ExpressLRS/src/`). Enfin, appuyez sur le bouton `Open`.
2. ✏️ Éditez le fichier [`./src/user_defines.txt`](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/user_defines.txt) pour définir des variables spécifiques utilisateur. 😈 Veuillez vous assurer d'éditer le fichier selon __vos__ besoins !
3. 📊 Dans la barre d'outils à gauche, cliquez l'icône PlatformIO, qui montrera la liste des tâches. Maintenant, sélectionnez Project Tasks, dévelopez votre target désiré et sélectionnez Build/Upload (selon la méthode). Vous devriez voir le résultat dans le terminal.
4. 🙃 Si quelque chose a mal tourné - veuillez vérifier le `Terminal`, aussi. Il contiendra au moins un indice de ce que le problème est. Veuillez demander à la [communauté](https://github.com/ExpressLRS/ExpressLRS/wiki#community) plus d'aide 🧑‍🔧 !

## Mise à jour de votre dépôt local {#updating-your-local-repo}

Vous avez cloné le dépôt et vous vous demandez maintenant comment obtenir les nouvelles mises à jour plus tard. Alors ce document est pour vous !
Voici un primer sur comment garder votre copie locale du dépôt à jour.

### Méthode 1 : La façon propre - Fetch & Reset {#method-1-the-clean-way-fetch-reset}

Probablement la méthode **la plus facile et la moins encombrante**, cependant, ça écrasera tous les changements que vous avez faits à votre copie locale. :warning:

1. Ouvrez le terminal

    Vous pouvez soit tout simplement ouvrir `bash/cmd` et naviguer vers votre dossier de projet soit ouvrir un terminal intégré dans VSCode :

    - Ouvrez la `command palette` (en utilisant `Cmd+Shift+P` sur MacOS ou `Ctrl+Shift+P` sur Windows)
    - Enter: `Create New Integrated Terminal`

        <figure markdown>
        ![Terminal](../assets/images/vscodeTerminal.png)
        </figure>

2. Dans le terminal, tapez : `git fetch -pu && git reset --hard origin/master`

    Ceci vous obtiendra la dernière version et détrira tous les changements locaux que vous avez faits.

### Méthode 2 : La façon fainéante - Commit, Pull & Merge {#method-2-the-lazy-way-commit-pull-merge}

L'avantage que cette méthode a sur la première méthode est que tous vos changements au user_defines.txt (ou n'importe quel autre fichier, d'ailleurs) seront fusionnés avec toutes les nouvelles mises à jour. Il y a une possibilité que, si les changements sont trop gros, vous pourriez finir avec un conflit de fusion. Si ça ne vous attire pas, tenez-vous à la première méthode.

1. Committez vos changements à votre dépôt local

    - Dans VSCode ouvrez la `command palette` (en utilisant `Cmd+Shift+P` sur MacOS ou `Ctrl+Shift+P` sur Windows)
    - Enter: `Git: Commit`

        VSCode vous dira qu'il y a des changements non stagés et demandera si vous voulez les ajouter au commit. Confirmez ceci ! Ceci va juste committer vos changements au user_defines.txt à votre dépôt local. Pas de soucis, vous n'écrasez rien sur GitHub ! :octocat:

2. Ouvrez le terminal, le mode d'emploi est détaillé dans la méthode 1

3. Dans le terminal, tapez : `git pull -f`

    Ceci va tirer une nouvelle révision du dépôt distant à votre dépôt local et automatiquement la fusionner avec vos changements.

## Éviter que user_defines.txt se retrouve dans un commit ou se fasse écraser {#avoid-user_definestxt-ending-up-in-a-commit-or-getting-overwritten}

Ne modifiez pas ``user_defines.txt`` pour configurer votre configuration locale. Créez plutôt un nouveau fichier texte ``super_defines.txt` dans le même dossier que `user_defines.txt` pour définir votre configuration de compilation locale. `super_defines.txt` sera git-ignoré et ne fera pas partie d'aucun commit et ne sera pas écrasé par les pulls. Exemple `super_defines.txt` :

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

Note : le flag `!` est appelé le flag de suppression. Il retire les autres flags qui correspondent complètement au texte après le `!`.

## Configuration de la toolchain (Avancé) pour les utilisateurs Linux {#toolchain-setup-advanced-for-linux-users}

!!! note "Note"
    Ces instructions sont destinées comme un guide de démarrage rapide pour ceux qui développent sur Linux.
    Typiquement les développeurs sur Linux n'ont pas besoin de beaucoup d'explication et cherchent juste les bonnes commandes pour la toolchain.
    C'est ce que ce guide va fournir, sans aucune incitation à utiliser l'IDE Microsoft VSCode.


### Cloner le dépôt {#cloning-the-repo_1}
Ouvrez un Shell (Bash) dans votre espace de travail régulier et cloner le dépôt récursivement comme toujours et changez dans ce répertoire.
Il est supposé que les utilisateurs Linux savent comment utiliser git.

```
git clone --recursive https://github.com/ExpressLRS/ExpressLRS.git
cd ExpressLRS
```

### PlatformIO {#platformio_1}
PlatformIO est disponible comme un paquet Python et peut être installé via Pip.
En suivant les meilleures pratiques nous créerons un environnement virtuel dans le répertoire du dépôt d'abord.

1. Installez virtual-env (au cas où ce ne serait pas installé par défaut)

```
pip install virtual-env
```

2. Configurez un environnement virtuel pour ne pas entacher l'installation python de votre système.
Cela n'importe où vous le créez mais ça a du sens de le créer dans le répertoire du projet, parce que la meilleure pratique est d'avoir un venv séparé pour chaque projet python.

```
python -m venv .venv
source .venv/bin/activate
```

3. Installez les paquets python requis. `empy` et `pexpect` sont listés parce que des modules comme `dronecan` échouent à spécifier correctement
leurs dépendances pour que pip les installe automatiquement.

```
pip install platformio dronecan setuptools empy==3.3.4 pexpect
```

### Construction des targets avec PlatformIO {#building-targets-using-platformio_1}

Le paquet platformio vient avec l'exécutable [pio](https://docs.platformio.org/en/latest/core/userguide/cmd_run.html).
C'est la commande de compilation de la toolchain.
`pio` attend un fichier `platformio.ini` dans le répertoire où il est invoqué, alors changez d'abord dans le répertoire src.

Là trouvez et ouvrez le fichier `user_defines.txt` dans votre éditeur favori.
Ce fichier contient les build flags que vous connaissez de ELRS Configurator.
Au moins décommentez la ligne pour votre domaine réglementaire. C'est le minimum requis pour que le build fonctionne.
Vous pourriez aussi vouloir définir votre binding phrase et tout le reste que vous définiriez normalement dans le ELRS Configurator.

Pour vérifier que votre environnement de compilation fonctionne, lancez la compilation du firmware pour un target 900MHz courant. Il a évidemment besoin d'un réglage de domaine réglementaire correspondant.

```
cd src
pio run --environment Unified_ESP32_900_RX_via_BetaflightPassthrough
```

À un certain point à la fin du build vous serez demandé de sélectionner quelques configurations entre différents fabricants et produits.
Ceci définit les paramètres pour provisionner un binaire logiciel unifié avec des informations sur le matériel de l'appareil, p. ex. si l'appareil a un amplificateur de puissance, la diversité, etc. .

Quand vous atteignez ce point, ceci indique que tout a fonctionné. Vous pouvez annuler avec Ctrl-C et Enter maintenant.

### Trouver la bonne configuration pour votre target {#finding-the-right-configuration-for-your-target}

Ceci est la partie la plus piègeuse et obscure du projet ELRS.
Parcourir le fichier `platformio.ini` donne déjà des indices sur l'environnement correct, mais typiquement vous devez regarder dans les [targets](https://github.com/ExpressLRS/targets) et dans les [devices](https://github.com/ExpressLRS/ExpressLRS-Configurator/tree/master/devices) pour remonter à ce que le configurateur sélectionnerait pour votre appareil.
Une autre option est de regarder dans les logs du ELRS Configurator après qu'il ait flashé votre appareil. Vous devriez trouver l'appel à pio avec les arguments là.

### Flashage {#flashing}

Quand vous sélectionnez `--target upload` et fournissez un `--upload-port`, pio flashera l'appareil comme la étape finale du build, vous demandant à nouveau à propos du fabricant / appareil. Sous le capot pio invoque alors [esptool](https://github.com/espressif/esptool).

```
pio run --target upload --environment Unified_ESP32_900_RX_via_BetaflightPassthrough --upload-port /dev/ttyUSB0
```

