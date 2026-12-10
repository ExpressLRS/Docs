---
template: main.html
description: Voici un simple guide du script Lua ExpressLRS expliquant les différentes options.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Installation du script Lua {#installing-the-lua-script}

Téléchargez le [script Lua ExpressLRS](https://github.com/ExpressLRS/ExpressLRS/blob/master/src/lua/elrs.lua?raw=true) (vous pouvez simplement faire un clic droit, enregistrer sous) dans la carte SD de votre radio sous le dossier `Scripts/Tools`.

!!! note "ExpressLRS 4.0"
    À partir d'ExpressLRS 4.0, le script Lua ExpressLRS reviendra une fois de plus à utiliser simplement `elrs.lua` et ne sera plus lié à une version de firmware spécifique.

<figure markdown>
![Dossier Lua](../../assets/images/LuaFolder.jpg)
</figure>

## Exécution du script Lua {#running-the-lua-script}

Accédez au script en naviguant vers le menu Système de votre radio.

!!! note "Mise à jour EdgeTX 3.0"
    EdgeTX 3.0 apportera des changements dans la façon dont les radios à écran couleur sont naviguées. Veuillez vous référer au manuel utilisateur d'EdgeTX pour ces changements.

1. Appuyez sur la touche ++"SYS"++ de votre radio.
    - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
    - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
2. Vous êtes maintenant dans le menu Outils où les scripts Lua peuvent être trouvés. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.
        
     Voici à quoi cela ressemble dans le menu Outils (écrans Noir et Couleur) :

    <figure markdown>
    ![Script Lua Noir](../../assets/images/lua1.jpg)
    </figure>

    <figure markdown>
    ![Script Lua Couleur](../../assets/images/lua2.jpg)
    </figure>

3. Appuyez sur ++enter++ pour le charger.

??? failure "Bloqué à `Loading...` (cliquez/tapez pour développer)"
    Revenez au [guide de préparation de la radio](tx-prep.md) et assurez-vous que le modèle actuel est configuré pour l'utilisation d'ExpressLRS.

    Définissez aussi votre débit baud RF interne ou externe à une valeur plus élevée si le script ne se charge toujours pas après une configuration correcte de votre modèle.  
    
    As of 3.3.0:

    - Les débits de paquets de 333Hz ou plus rapide requièrent >400K de débit baud pour les modules ELRS externes.
    - 250Hz est le débit de paquets le plus rapide que vous pouvez utiliser avec 400K de débit baud sur les modules externes.
    - Mieux vaut rester au débit baud le plus rapide que votre radio peut gérer. Consultez la table [Débit baud](tx-prep.md#serial-baud-rate).

## Comprendre et utiliser le script Lua {#understanding-and-using-the-lua-script}

### L'en-tête {#the-header}

La première ligne, "Header", vous montrera quelques informations sur votre lien ExpressLRS.  

<figure markdown>
![En-tête Lua](../../assets/images/lua/lua-header.jpg)
</figure>

**Module Identifier**

:   Montre le nom du module d'émission ou de l'appareil actif actuel.

**Packet Counter**

:   Montre le nombre de paquets Mauvais et Bons que le module TX reçoit de la radio. Le second ensemble de nombres devrait correspondre à votre débit de paquets sélectionné. p. ex. Si vous avez défini votre débit de paquets sur 500Hz, le compteur de paquets devrait montrer 0/500, ce qui signifie que vous ne recevez aucun paquet Mauvais ( 0 Mauvais Paquets ) et seulement des Bons Paquets ( 500 Bons Paquets ). Toute petite fluctuation est normale et revient souvent à 100% de Bons Paquets, surtout quand vous changez un paramètre et qu'il est commité en mémoire.  

:   Si l'indicateur commence à montrer des paquets Mauvais, et que les Bons Paquets descendent, ce n'est pas une bonne situation. Assurez-vous que votre module ne surchauffe pas et qu'il a toujours une bonne connexion avec la radio. C'est le plus dangereux quand vous êtes armé et que vous volez à plusieurs kilomètres/miles, car cela pourrait signifier un Failsafe soudain.

**Connection Indicator**

:   Montre le statut actuel du lien RC. Quand il n'est connecté à aucun récepteur, il montrera un tiret (`-`); tandis qu'un `C` apparaît quand bindé et connecté.

Le message `Model Mismatch` apparaîtra aussi pour indiquer que vous êtes connecté à un récepteur, mais que le modèle sélectionné sur votre radio est incorrect. Consultez la page [Model Match](../../software/model-config-match.md) pour plus d'infos sur le Model Matching.

<figure markdown>
![Model Mismatch Lua](../../assets/images/lua/lua-mismatch.jpg)
</figure>

Le message `Armed` apparaîtra si vous avez le switch d'armement actif (High, ~2000us). Ceci est destiné à avertir les utilisateurs que changer des paramètres pourrait résulter en une désynchronisation ou une déconnexion avec un récepteur, résultant en un FAILSAFE.

Si vous ne vouliez pas avoir votre système Armé et prêt pour le vol, assurez-vous de basculer ce switch à la position Disarmé (Low, ~1000us). Mettez à jour vos paramètres CH5 sur la radio de sorte que la sortie de ce switch soit correcte (Low = disarmé; High = armé). Consultez [Switch Configs](../../software/switch-config.md).

<figure markdown>
![Lua Armed](../../assets/images/lua/lua-armed.jpg)
</figure>

!!! warning "AVERTISSEMENT"
	Ne changez pas les paramètres pendant ARMED. Quand un paramètre est changé, le module entre en mode Parameter Commit, interrompant la boucle normale. Cela pourrait résulter en une désynchronisation sur certaines combinaisons de matériel ce qui résulterait en un FAILSAFE.

### Ligne de version {#version-line}

La ligne de version, trouvée près du bas du script Lua, indique la version de firmware flashée dans l'appareil. Ceci est présent à la fois sur les modules TX et les récepteurs.

<figure markdown>
![Version Lua Couleur](../../assets/images/lua/lua-other.png)
</figure>

<figure markdown>
![Version Lua Noir](../../assets/images/lua/lua-version-bw.jpg)
</figure>

<figure markdown>
![Version Lua Récepteur](../../assets/images/lua/lua-otherRX-gemini.png)
</figure>

De ces exemples :

* `3.3.0` - Le numéro de version numérique, sous la forme `Majeur.Mineur.Correctif`.
    - Consultez le [schéma de versionnage sémantique](https://semver.org/) pour les origines de ces nombres.

* `ISM2G4` - Le domaine réglementaire défini dans l'appareil. Les domaines réglementaires TX et RX devraient correspondre.

* `ae9df3` - Le hash de commit Git pour la version ou la branche.

### Titres de dossiers {#folder-titles}

Les éléments avec `>` avant le nom sont un dossier qui quand sélectionné montre un autre niveau de personnalisation. `TX Power`, `VTX Administrator`, `Wifi Connectivity` sont des exemples de ces éléments.

Ces éléments montreront maintenant ce qui est actuellement défini pour les éléments à l'intérieur. Un exemple serait sur `TX Power`, qui montrera la puissance actuelle définie, et si la puissance dynamique est activée, elle montrera la puissance Max actuelle définie, suivie de l'indicateur `Dyn`.

### Bande RF {#rf-band}

Cette option n'est disponible que pour les modules RF capables d'opération Double-Bande.

Les options suivantes seront disponibles :

- X-Band

    * Gemini X-Band (Crossband) ou mode GemX; opération simultanée dans les bandes 900MHz et 2.4GHz. Disponible uniquement pour les modules avec puces RF Double LR1121 comme le Nomad, le module interne GX12 GemX, les modules externes Bayck Dual-Band Gemini, etc. Ne se synchronisera ou ne se connectera qu'avec des récepteurs capables GemX comme le XR4, DBR4, GEPRC Gemini Xrossband, Bayck Dual Band, etc.

- 2.4GHz

- 900MHz

### Débit de paquets et ratio de télémétrie {#packet-rate-and-telemetry-ratio}

<figure markdown>
![Lua Couleur Plein](../../assets/images/lua/lua-color-full.jpg)
</figure>

<figure markdown>
![Lua Noir Plein](../../assets/images/lua/lua-bw-full.jpg)
</figure>

Ce sont montrés comme `Packet Rate` et `Telem Ratio` dans le script Lua, ce qui vous permet de changer vos paramètres de performance.  

* `Packet Rate` définis à quelle vitesse les paquets de données sont envoyés, les débits plus élevés envoient les paquets plus fréquemment et ont une latence plus basse.

	Les options suivantes sont disponibles pour `2.4GHz` :

	- `50Hz, 150Hz, 250Hz & 500Hz` : options basées Lora. Plus élevé signifie une latence plus basse au détriment de la sensibilité. Depuis la v1.0.
	- `F500 & F1000` : FLRC pur pour la latence la plus basse, portée réduite comparée au LoRa, 500Hz et 1000Hz. [Détails](https://github.com/ExpressLRS/ExpressLRS/pull/1277)
	- `D250 & D500` : modes FLRC à transmission redondante. `D` signifie `Déjà Vu`, 250Hz et 500Hz. Latence plus élevée, jitter de paquets réduit et LQ plus élevé. Même portée que les autres modes FLRC. [Détails](https://github.com/ExpressLRS/ExpressLRS/pull/1527)
	- `100Hz Full & 333Hz Full` : Lora-based 10-bit Full Resolution avec les options de mode Switch 8ch/12ch/16. [Détails](https://github.com/ExpressLRS/ExpressLRS/pull/1572)
  - `K1000` :new: : les modes K pour 2.4GHz sont FSK+FEC (Forward Error Correction aussi appelé paquets auto-cicatrisants) et seulement disponibles sur le matériel LR1121. Les modes K sont très similaires au FLRC dans leurs propriétés sur le lien radio et conçus pour les environnements bruités tels que les événements de course. [Détails FSK](https://github.com/ExpressLRS/ExpressLRS/pull/2789) [Détails FEC](https://github.com/ExpressLRS/ExpressLRS/pull/2832)
  - `DK250 & DK500` :new: : ces modes offrent la même redondance que les modes D mais avec les modes K (FSK+FEC).
	
	Les options suivantes sont disponibles pour `900MHz` :

	- `25Hz, 50Hz, 100Hz & 200Hz` : options basées LoRa. Plus élevé signifie une latence plus basse au détriment de la sensibilité. Depuis la v1.0.
	- `100Hz Full` : Lora-based 10-bit Full Resolution avec les options de mode Switch 8ch/12ch/16. [Détails](https://github.com/ExpressLRS/ExpressLRS/pull/1572)
  - `D50Hz` : mode de transmission redondante basé Lora via DVDA. [Détails](https://github.com/ExpressLRS/ExpressLRS/pull/2089)
  - `250Hz` : Seulement disponible pour les appareils GemX. [Détails](https://github.com/ExpressLRS/ExpressLRS/pull/2540)
  - `200Hz Full` :new: : Seulement disponible pour les appareils GemX. [Détails](https://github.com/ExpressLRS/ExpressLRS/pull/2540)
  - `K1000 Full` :new: : les modes K pour SubGHz sont FSK et seulement disponibles sur le matériel LR1121. Ce mode est conçu pour le débit de données le plus élevé quand on utilise des protocoles tels que MAVLink. [Détails](https://github.com/ExpressLRS/ExpressLRS/pull/2789)

    Les options suivantes sont disponibles pour `GemX` :

    - `X150Hz`:new: : mode Crossband, combinant 900MHz et 2.4GHz en mode Gemini.
    - `X100Hz Full` :new: : mode Crossband, combinant 900MHz et 2.4GHz en mode Gemini, Full Resolution avec les options de mode Switch 8ch/12ch/16

    !!! info "GemX est une fonctionnalité de la 3.4.0"
        Gemini Crossband (GemX) est disponible sur du matériel sélectionné, requérant la puce RF LR1121. GemX est une fonctionnalité d'ExpressLRS 3.4.0. [Détails ici.](https://github.com/ExpressLRS/ExpressLRS/pull/2540)

	Le nombre suivant le débit entre parenthèses (p. ex. -105dBm pour 500Hz) est la limite de sensibilité pour le débit, la valeur RSSI dBm la plus basse où les paquets seront encore reçus. Consultez [Signal Health](../../info/signal-health.md) pour plus d'informations sur la limite de sensibilité.

!!! warning "AVERTISSEMENT"
	Ne changez jamais le débit de paquets en vol car cela **FORCE UNE DÉCONNEXION** entre le TX et le RX.  

* `Telem Ratio` définit le ratio de télémétrie ou combien du débit de paquets est utilisé pour envoyer la télémétrie. Les options, en ordre de taux de télémétrie croissant, sont : `Off, 1:128, 1:64, 1:32, 1:16, 1:8, 1:4, 1:2`. Un ratio de télémétrie de 1:64 signifie qu'un paquet sur 64 est utilisé pour les données de télémétrie.
	- la v3.0 vient avec les options `Std` et `Race`. `Std` change le ratio en fonction du débit de paquets, et `Race` est le même que Std, mais désactivera la télémétrie et la synchronisation pendant Armed.

	Pour des informations sur la configuration de la télémétrie, consultez [Premier vol : Télémétrie](../pre-1stflight.md#telemetry) et [Bande passante de télémétrie](../../info/telem-bandwidth.md).

### Mode Switch {#switch-mode}

Le paramètre Switch Mode contrôle comment les canaux AUX1-AUX8 sont envoyés au récepteur (les 4 canaux principaux sont toujours en 10-bit). Les options sont `Hybrid & Wide`. Le mode **Hybrid** est 6x 2, 3 ou 6 positions + 1x 16 positions, et **Wide** est 7x 64 ou 128 positions. Pour le détail des différences, consultez la documentation [Switch Configs](../../software/switch-config.md).

Dans les modes full resolution, le paramètre Switch Mode sélectionne le nombre de canaux à utiliser. [Modes Switch Full Resolution](../../software/switch-config.md#full-resolution-switch-configuration-modes)  

!!! hint "Astuce"
	Le Switch Mode ne peut être changé que quand on n'est pas connecté à un récepteur. Le coin supérieur droit du script Lua montrera un `-` si vous n'êtes pas connecté.

### Mode antenne {#antenna-mode}

Cette option n'est disponible que pour les modules TX capables Gemini. Consultez la [page Gemini](../../software/gemini.md) pour plus de détails.

Options disponibles :

- `Gemini`

    * Émettre sur deux antennes TX simultanément à des fréquences différentes 40MHz espacées (pour 2.4GHz) ou ~10MHz espacées (pour 900MHz).

- `Ant 1/Ant 2`

    * Émettre seulement sur une antenne.

- `Switch`

    * Alterner entre les deux antennes. Consultez [PR 2002](https://github.com/ExpressLRS/ExpressLRS/pull/2002) pour plus de détails.

!!! warning "AVERTISSEMENT"
	Quand vous utilisez un TX Gemini avec un récepteur non-Gemini, vous devriez définir le TX en mode Switch ou Antenne unique (Ant1/Ant2).

    La raison est que comme le récepteur ne reçoit le signal que du TX avec lequel il s'est synchronisé, l'autre TX émettra des signaux inutilement sur l'autre fréquence et augmentera à la fois le plancher de bruit et la consommation d'énergie.

    À partir d'ExpressLRS 4.0 :
    
    - X-Band ou les modes X (X150 ou X100 Full Res) verrouilleront ceci sur `Gemini`, puisque les deux chemins RF seront utilisés dans ces modes.
    - Si un récepteur bindé/connecté/synchronisé n'est pas capable du mode Gemini (récepteurs à antenne unique ou à diversité d'antenne), le mode antenne sera défini sur `Switch`.

### Mode de lien {#link-mode}

Introduit dans la 3.5.0, `Link Mode` change le protocole principal et la fonction du module TX.

* `Normal` - Ceci est la configuration par défaut. Le module TX envoie simplement les commandes depuis la radiocommande, et reçoit la télémétrie du récepteur et l'envoie à la radiocommande.  

* `MAVLink` - Cette option active la liaison descendante de télémétrie MAVLink native et la liaison montante de contrôle radio, faisant du module TX et de la radiocommande un intermédiaire entre un GCS et un aéronef capable MAVLink. Consultez la page [MAVLink](../../software/mavlink.md) pour plus de détails.

### Model Match {#model-match}

ExpressLRS supporte plusieurs profils de configuration, et le profil de configuration est sélectionné en définissant la propriété "Receiver ID" dans la configuration Modèle de la radiocommande -> Internal/External RF -> Receiver (numéro).

<figure markdown>
![Config modèle](../../assets/images/modelcfg.jpg)
</figure>

Model Match est utilisé pour empêcher de sélectionner accidentellement le mauvais modèle dans la radiocommande et de voler avec une radiocommande ou une configuration ELRS inattendue. Définir ceci sur `On` pendant qu'un récepteur est connecté fera que ce récepteur ne se connecte qu'avec le Receiver ID actuel. Le définir sur `Off` permettra une connexion avec n'importe quel récepteur bindé (incluant ceux utilisant une Binding Phrase). Les deux côtés de la connexion doivent être d'accord sur leur paramètre Model Match. Pour une explication détaillée de comment ceci restreint les connexions, consultez [Model Match](../../software/model-config-match.md).

Le Receiver ID du modèle actif est montré après la valeur de l'option.

### Puissance TX {#tx-power}

<figure markdown>
![Paramètres puissance Couleur](../../assets/images/lua/pwrrm.png)
</figure>

<figure markdown>
![Paramètres puissance Noir](../../assets/images/lua/power-bw.png)
</figure>

Le dossier `TX Power` est où vous pouvez changer les paramètres de puissance de transmission de votre module TX. Appuyez sur ++enter++ une fois pour accéder aux paramètres et appuyez sur la touche ++"RTN"++ pour revenir à la page précédente.

* `Max Power` définit le niveau de puissance maximal auquel votre TX émettra. Sélectionner un niveau de puissance plus élevé ou plus bas que ce que votre TX supportera reviendra au niveau supporté le plus proche. Les options sont `10, 25, 50, 100, 250, 500, 1000 & 2000` mW. Si la puissance dynamique est définie sur `Off` ceci est le niveau de puissance que votre TX utilise toujours.  

* `Dynamic` active la fonctionnalité de puissance dynamique. `Off` signifie que le TX émettra à la puissance Max en tout temps. `Dyn` signifie que le TX _abaissera_ dynamiquement la puissance pour économiser de l'énergie quand la puissance maximale n'est pas nécessaire. Les options `AUX9, AUX10, AUX11, AUX12` indiquent que le TX peut être changé de puissance max à puissance dynamique en changeant la position d'un switch. où switch HIGH (>1500us) = puissance dynamique, switch LOW (<1500us) = puissance max. Pour plus d'informations, [Puissance de transmission dynamique](../../software/dynamic-transmit-power.md) offre une plongée plus profonde dans l'algorithme et l'utilisation.

* `Fan Thresh` définit le niveau de puissance où le ventilateur devrait s'activer, p. ex. si défini à 100mW, alors le ventilateur devrait accélérer si vous définissez `Max Power` à 100mW avec `Dynamic` défini sur OFF après un court délai. Le ventilateur continuera de tourner pendant un moment même après que le niveau de puissance passe sous le seuil. Tous les modules n'ont pas un header de ventilateur qui bénéficie du paramètre. Le seuil de ventilateur par défaut est 250mW.

### VTX Administrator {#vtx-administrator}

<figure markdown>
![Paramètres VTX](../../assets/images/lua/vtxrm.png)
</figure>

<figure markdown>
![Paramètres VTX Noir](../../assets/images/lua/vtx-bw.png)
</figure>

VTX Administrator vous permet de changer vos paramètres VTX directement depuis votre radio, et d'appliquer ces paramètres VTX à n'importe quel récepteur auquel vous vous connectez. Les paramètres VTX sont envoyés chaque fois qu'une nouvelle connexion est acquise, ou quand `[Send VTX]` est pressé.

!!! hint "Astuce"
    VTX Administrator enverra les paramètres VTX actuels au contrôleur de vol à chaque fois que le module TX détecte une connexion au RX. Cela signifie qu'il les renverra après télémétrie perdue/récupérée. Donc si vous avez utilisé toute autre méthode pour changer le niveau de puissance VTX (p. ex. OSD), alors cela sera remplacé si vous perdez/récupérez la télémétrie en vol.

* `Band` définit la bande VTX, les options sont `Off, A, B, E, F, R & L`, les bandes FPV analogiques standard. `Off` signifie que VTX Administrator n'ajustera aucun paramètre VTX.

* `Channel` définit le canal VTX, les options sont `1, 2, 3, 4, 5, 6, 7 & 8` qui sont les canaux standard dans les bandes ci-dessus.

* `Pwr Lvl` définit la puissance VTX par index, les options sont `-, 1, 2, 3, 4, 5, 6, 7, & 8` qui sont les niveaux de puissance que votre VTX peut faire. Référez-vous aux paramètres de votre table VTX sur le contrôleur de vol pour les niveaux de puissance exacts. Par exemple un VTX peut avoir 1 = 25mW, 2 = 100mW, 3 = 200mW, 4 = 500mW.

* `Pitmode` les options sont `On & Off` qui vous permettent de basculer rapidement en mode pit ou hors du mode pit

* Enfin, appuyer sur le bouton `[Send VTX]` envoie les paramètres configurés au récepteur puis au VTX. Ces paramètres sont aussi envoyés chaque fois qu'une connexion est établie.

### Connectivité WiFi {#wifi-connectivity}

<figure markdown>
![Paramètres connectivité WiFi](../../assets/images/lua/wifirm.png)
</figure>

<figure markdown>
![Paramètres connectivité WiFi Noir](../../assets/images/lua/wifi-bw.png)
</figure>

Cette section contient toutes les fonctions liées au WiFi.

* `Enable WiFi` activera le mode WiFi du module TX pour la mise à jour via WiFi (si le module TX a des capacités WiFi). Visitez [cette page](../../software/updating/wifi-updating.md) pour les instructions sur comment le processus de mise à jour fonctionne.

* `Enable RX WiFi` mettra le récepteur bindé et connecté en mode WiFi pour faciliter la mise à jour via WiFi (si le récepteur a des capacités WiFi).

* `Enable Backpack WiFi` mettra le backpack TX en mode WiFi (disponible uniquement pour les modules TX avec des backpacks connectés et mis à jour vers le nouveau firmware [Backpack](https://github.com/ExpressLRS/Backpack)).

* `Enable VRX WiFi` mettra le [Backpack](https://github.com/ExpressLRS/Backpack) VRX qui est bindé et connecté au backpack TX embarqué en mode WiFi pour faciliter la mise à jour via WiFi.

### Options du backpack {#backpack-options}

Les paramètres dans ce dossier vous permettent de changer les paramètres liés au backpack.

<figure markdown>
![Backpack Couleur](../../assets/images/lua/backpack-color.png)
</figure>

<figure markdown>
![Backpack Noir](../../assets/images/lua/backpack-bw.png)
</figure>

* `Backpack` - Mettez la fonction Backpack sur On ou Off.
* `DVR Rec` - Définissez quel canal Aux et quelle position de canal déclenchera l'enregistrement DVR sur les lunettes. Seulement possible sur les lunettes FPV avec intégration VRX Backpack.
* `DVR Srt Delay` - Dans combien de temps le DVR devrait-il commencer l'enregistrement upon activation du switch Aux ?
* `DVR Stp Delay` - Dans combien de temps le DVR devrait-il arrêter l'enregistrement upon désactivation du switch Aux ?
* `HT Enable` - Mettez le Headtracking sur On ou Off. Seulement disponible sur certaines lunettes FPV avec intégration VRX Backpack.
* `HT Start Channel` - Canal de départ pour envoyer les positions de Head Tracking.
* `Telemetry` - Permet au backpack d'envoyer les trames de télémétrie via ESPNOW. Consultez [Télémétrie du backpack](../../software/backpack-telemetry.md)
* `Version` - La version du firmware du backpack flashée dans le backpack TX.

Pour plus d'informations, consultez le [guide du backpack](../../hardware/backpack/esp-backpack.md).

### Bind {#bind}

!!! info "Prenez note !"
    Cette commande ne fonctionnera que sur les récepteurs qui sont déjà en `Bind Mode` (indiqué par un motif de deux clignotements de LED). Les récepteurs (avec la version 3.3.2 et antérieure) flashés ou définis avec une binding phrase N'entreront PAS dans ce Bind Mode, et ainsi cette commande ne fera rien.

    Les appareils avec la même binding phrase et des versions de firmware compatibles devraient automatiquement se synchroniser/se binder au démarrage.

<figure markdown>
![Binding](../../assets/images/lua/bindrm.png)
</figure>

<figure markdown>
![Binding Noir](./../../assets/images/lua/bind-bw.png)
</figure>

Appuyer sur le bouton `[Bind]` active le mode de binding pour le binding traditionnel. Ceci ne fait rien pour les utilisateurs qui ont configuré une binding phrase et n'est pas nécessaire. Pour plus d'informations, consultez cette page sur le [binding](../binding.md).

### BLE Joystick (TXes ESP32 seulement) {#ble-joystick-esp32-txes-only}

<figure markdown>
![BLE Joystick](../../assets/images/lua/blerm.png)
</figure>

<figure markdown>
![BLE Joystick Noir](../../assets/images/lua/blejoystick-bw.png)
</figure>

Appuyer sur la sélection `[BLE Joystick]` active le mode Joystick BluetoothLE qui permet la connexion à des simulateurs à travers le bluetooth de votre ordinateur. Redémarrez ou changez de modèles pour quitter ce mode.

## Autres appareils {#other-devices}

Le dossier Autres appareils, s'il est présent, permet de changer la configuration d'autres appareils connectés, tels que le récepteur actuel. Il est aussi utilisé pour revenir aux options du module TX.

<figure markdown>
![Autres appareils](../../assets/images/lua/lua-other.png)
</figure>

<figure markdown>
![Autres appareils](../../assets/images/lua/lua-otherRX.png)
</figure>

## Options du récepteur {#receiver-options}

<figure markdown>
![Récepteur Simple](../../assets/images/lua/lua-otherRX-single.png)
</figure>

Si le récepteur connecté est un récepteur PWM, vous aurez aussi des options pour définir le Output Mapping et la position de Failsafe. Appuyer sur le contrôle `Output Mapping` ouvrira le sous-menu de mapping de sortie.

<figure markdown>
![Récepteur Diversité](../../assets/images/lua/lua-otherRX-diversity.png)
</figure>

<figure markdown>
![Output Mapping](../../assets/images/lua/lua-otherRX-mapping.png)
</figure>

Les contrôles ici sont similaires à ce que vous voyez sur l'onglet Connections dans l'[interface Web](../webui.md#connections-tab). Donc,

* `Output Ch` - sélectionne le canal PWM réel que vous gérez. Quand vous changez cette valeur, les autres entrées seront changées aux valeurs actuelles configurées dans le récepteur pour ce canal et vous pouvez les voir ou les changer.
* `Input Ch` - sélectionne quel canal sur le lien radio router vers la sortie sélectionnée. Par exemple, si vous utilisez l'ARM traditionnel du canal 5 mais que vous ne voulez pas perdre l'usage de la sortie PWM 5, vous pouvez mapper le canal d'entrée 6 vers le canal de sortie 5.
* `Output Mode` - sélectionne le débit de trames de sortie. 50Hz est par défaut mais certains servos permettent 100Hz ou d'autres valeurs. Vous pouvez aussi sélectionner d'autres protocoles, tels que Serial (si le récepteur supporte la sortie Serial sur ce canal, DSHOT, etc.)
* `Invert` - sélectionne s'il faut inverser la sortie.

Appuyer sur le bouton `[Set Failsafe Pos]` fera apparaître le menu de paramètres de failsafe. Ceci vous permet de définir les positions auxquelles les canaux PWM se déplaceront si le récepteur perd le signal. Notez que, contrairement à l'interface Web, vous ne pouvez définir les valeurs de failsafe qu'aux positions de canal actuelles.

<figure markdown>
![Failsafe](../../assets/images/lua/lua-otherRX-failsafe.png)
</figure>

Si vous utilisez une version d'ExpressLRS antérieure à 4.0, vous verrez aussi un champ `Rx Mode` qui vous permettra de sélectionner le mode de diversité du récepteur. Dans la 4.0, ceci est négocié entre le module d'émission et le récepteur et ainsi le champ est manquant.

<figure markdown>
![Récepteur Gemini](../../assets/images/lua/lua-otherRX-gemini.png)
</figure>

### Protocole {#protocol}

Le paramètre `Protocol` contrôle la sortie du récepteur connecté. Les options suivantes sont disponibles :

* `CRSF` - La sortie de protocole CRSF régulière. Recommandée pour la plupart des applications.
* `Inverted CRSF` - Le protocole CRSF inversé pour l'utilisation dans des contrôleurs de vol qui n'ont pas d'autres UARTs disponibles et la seule option est de connecter la broche TX du récepteur dans un pad SBUS (RX inversé). Ceci est l'ancienne option `Invert TX Pin`.
* `SBUS` - Permet au récepteur de sortir le signal SBUS pour l'utilisation avec des appareils qui ne supportent pas le protocole CRSF, comme des stabilisateurs, contrôleurs d'hélicoptère, etc.
* `Inverted SBUS` - Comme ci-dessus, mais inversé.
* `SUMD` - Permet au récepteur de sortir le signal Graupner HoTT SUMD pour l'utilisation avec des appareils qui ne supportent pas le protocole CRSF, comme des stabilisateurs, contrôleurs d'hélicoptère, etc.
* `DJI RS2 Pro` - Principalement utilisé pour les gimbals RS2 Pro
* `DisplayPort` - Pour contrôler (primarily) les unités DJI Air pour les sortir du mode Low Power. Nouveau dans ExpressLRS 4.0.
* `HoTT Telemetry` - Permet d'utiliser des capteurs de télémétrie Graupner HoTT (Graupner et tiers)
* `MAVLINK` - Introduit sur ExpressLRS 3.5.0, il permet au récepteur de sortir du MAVLink natif vers un contrôleur de vol. Consultez la page [MAVLink](../../software/mavlink.md) pour plus de détails.

Pour plus d'informations, consultez [Protocoles série du récepteur](../../software/serial-protocols.md)

### Protocole 2 {#protocol-2}

Le paramètre `Protocol 2` n'est disponible que pour les récepteurs basés ESP32. Ceci inclut les True Diversity comme le RP4TD, Super D, Super P et EP Dual. Ces récepteurs ont un second UART qui peut être utilisé pour le même usage que l'UART principal. Notez que tous les récepteurs basés ESP32 n'ont pas les pads ou broches UART supplémentaires exposés pour une utilisation facile.

Il a les mêmes options que le paramètre ci-dessus avec celles-ci en plus :

* `Tramp` - Si vous voulez contrôler un VTX utilisant le protocole Tramp directement à travers le VTX Admin du script Lua ExpressLRS.
* `SmartAudio` - Si vous voulez contrôler un VTX utilisant le protocole SmartAudio directement à travers le VTX Admin du script Lua ExpressLRS.
* `Off` - Définissez quand l'UART auxiliaire n'est pas utilisé.

Ce paramètre est disponible sur ExpressLRS 3.5.0 et au-delà. Consultez [PR 2605](https://github.com/ExpressLRS/ExpressLRS/pull/2605) pour plus de détails.

### Failsafe SBUS {#sbus-failsafe}

`SBUS Failsafe` est utilisé pour définir le comportement d'un récepteur utilisant le protocole SBUS pour la sortie. Les options suivantes sont disponibles :

* `No Pulses` - Quand un failsafe se produit, le récepteur cessera d'envoyer tous les messages.
* `Last Pos` - Quand un failsafe se produit, le récepteur continuera d'envoyer les dernières positions de canal qu'il a reçues avec le bit Failsafe.

### Mode antenne {#antenna-mode_1}

Le paramètre `Antenna Mode` n'est disponible que pour les récepteurs avec diversité d'antenne. Ces options sont disponibles :

* `Diversity` - Les deux antennes seront actives. Le récepteur basculera vers l'antenne avec le meilleur RSSI.
* `Ant1/Ant2` - Seulement une antenne sera activée (pour la fois la réception des commandes RC et l'envoi de la télémétrie).

### Mode récepteur {#receiver-mode}

Le paramètre `Receiver Mode` n'est disponible que pour les récepteurs True Diversity. Ces options sont disponibles :

* `Gemini` - Réception sur deux antennes RX simultanément à des fréquences différentes 40MHz espacées (pour 2.4GHz) ou ~10MHz espacées (pour 900MHz). À utiliser de préférence quand vous avez un module TX capable Gemini.
* `Diversity` - Les deux antennes seront actives. Le récepteur basculera vers l'antenne avec le meilleur RSSI.

Dans ExpressLRS 4.x cette option a été retirée et le mode antenne du récepteur est géré par le paramètre du module TX et les capacités du récepteur pendant la synchronisation.

### Puissance de télémétrie {#tlm-power}

Le paramètre `Telemetry Power` est utilisé pour ajuster la puissance de transmission de la télémétrie du récepteur. Cette option n'est disponible que sur les récepteurs avec un amplificateur de puissance.

Le paramètre `MatchTX` changera automatiquement la puissance de sortie de la télémétrie pour correspondre à ce que l'émetteur rapporte utiliser. En mode MatchTX, le récepteur démarrera à la puissance de sortie par défaut (habituellement la puissance maximale) jusqu'à ce qu'une mise à jour de puissance soit reçue de l'émetteur, ce qui n'est disponible qu'en mode Switch Wide ou n'importe quel mode FullRes.

### Débit d'initialisation {#init-rate}

Retiré dans ExpressLRS 3.4, consultez [Init Rate](../../info/init-rate.md). Le paramètre `Initialization Rate` contrôle le débit de paquets auquel le récepteur commencera à chercher le paquet de synchronisation. Au démarrage, le récepteur écoutera le paquet de synchronisation en commençant par le mode RF ou débit de paquets le plus rapide, descendant vers le plus lent, puis cyclera, jusqu'à ce qu'il finisse par se synchroniser et se binder. Définir ce paramètre plus proche ou égal au débit de paquets que vous avez défini pour le module TX permettra au récepteur de se binder ou se connecter beaucoup plus rapidement.

### Team Race {#team-race}

Team Racing permet la sélection entre plusieurs modèles connectés, mettant en failsafe tous les modèles non sélectionnés. Consultez [Team Racing](../../software/teamracing.md)

* `Channel` (CH11 / AUX7 par défaut) Canal TeamRace - Le canal qui est vérifié sur le récepteur pour déterminer le modèle actuellement sélectionné. N'a aucun effet si la position TeamRace est définie sur Disabled.
* `Position` (Disabled par défaut) Position TeamRace - Quelle position du canal TeamRace active ce modèle. Les switches 6 positions sont supportés (1-6) ainsi que Low/Mid/High pour utiliser un switch 2 ou 3 positions.

### Loan Model/Return Model {#loan-modelreturn-model}

Ces commandes permettent à l'utilisateur de Prêter/Rendre le modèle. Pour plus d'informations, consultez le guide [Loan Model](../../software/loan-model.md).

Ceci est déprécié et retiré dans ExpressLRS 3.4.0 au profit des nouvelles procédures de binding. Consultez la page [binding](../binding.md) pour les détails ou la section **Bind Storage** ci-dessous.

### Output Mapping {#output-mapping}

<figure markdown>
![Récepteur Gemini](../../assets/images/lua/lua-otherRX-pwm.png)
</figure>

Ce dossier n'est disponible que pour les récepteurs PWM. Ceci permettra aux utilisateurs de définir des options pour chacune des broches de sortie de leurs récepteurs PWM.

* `Output Ch` - Sélectionnez le canal ou la broche dans le récepteur PWM pour laquelle changer les paramètres.
* `Input Ch` - Sélectionnez quel canal de votre Mix de radio enverra sa sortie vers le canal PWM du récepteur.
* `Output Mode` - Sélectionnez le débit de commande pour la broche de sortie. Mieux vaut définir ceci au taux de rafraîchissement du servo ou de l'appareil.
* `Invert` - Définissez cette option sur On ou Off pour basculer la direction du canal de sortie.

Pour plus d'informations, consultez la page [Récepteurs PWM](../../hardware/pwm-receivers.md).

### Stockage du binding {#bind-storage}

* `Persistent` - L'info de binding est conservée à travers les réalimentations.  
* `Volatile` - L'info de binding est oubliée après une réalimentation.

Cette option est disponible sur ExpressLRS 3.4.0 et plus récent. Consultez les détails [ici](https://github.com/ExpressLRS/ExpressLRS/pull/2542).

* `Returnable` - Introduit dans ExpressLRS 3.5.0. Il est utilisé pour permettre aux modèles d'être prêté en toute sécurité depuis une flotte si non-bindé OTA. Une Binding Phrase doit être définie pour que ceci fonctionne correctement. consultez [PR 2744](https://github.com/ExpressLRS/ExpressLRS/pull/2744) pour les détails.

### Commande Entrer en mode Bind {#enter-bind-mode-command}

Ceci mettra le récepteur en Bind Mode. Cela fonctionne même si le récepteur est déjà flashé avec une binding phrase ou déjà bindé traditionnellement.

Cette commande est disponible sur ExpressLRS 3.4.0 et plus récent. Consultez les détails [ici](https://github.com/ExpressLRS/ExpressLRS/pull/2542).

### Model ID {#model-id}

Cette ligne montre le Model ID actuellement défini pour le récepteur quand le Model Matching est activé. Ce nombre devrait correspondre au Receiver ID défini avec le modèle actif actuel sur la radiocommande, sinon, il y aura un Model Mismatch ! Consultez [Model Match](../../software/model-config-match.md) pour plus de détails.

### Recommandations {#recommendations}

* Pour la course où la performance maximale est un must, les modes `500Hz` ou plus rapides, avec le mode de télémétrie `Race`, est idéal. Le mode Switch `Hybrid` est aussi bon ici.

* Pour le freestyle et le vol quotidien général, vous pouvez utiliser les modes `250Hz` ou plus rapides, avec le mode de télémétrie `Std`. Le mode Switch compte moins ici. Sélectionnez ce qui est approprié pour vos paramètres de mode de vol.

* Pour les ailes fixes, nous recommandons d'utiliser `100Hz Full Res`, avec soit `Std` soit votre choix de ratio de télémétrie. Le mode Switch dépendra grandement du nombre de canaux full resolution que vous prévoyez d'utiliser.

* Pour les applications Long Range, consultez la page [Long Range Records](../../info/long-range.md) et essayez les paramètres que les pilotes ont utilisés pour atteindre la portée. Il n'est pas garanti que vous atteigniez la même portée qu'eux en raison de plusieurs facteurs tels que le bruit RF dans votre région, votre emplacement et position et l'orientation des antennes sur votre aéronef et vos modules d'émission. Observez les lois et réglementations locales.

### Dépannage du script Lua {#troubleshooting-the-lua-script}

### <span class="custom-heading" data-id="1">Le script Lua ExpressLRS est bloqué à `Loading...`</span> {#expresslrs-lua-script-is-stuck-at-loading}

??? Note "Le script Lua ExpressLRS est bloqué à `Loading...`"
    Revenez au [guide de configuration de la radio](tx-prep.md) et assurez-vous que votre radio est préparée pour ExpressLRS. Vérifiez que le module TX ExpressLRS est activé - sinon le script ne peut pas être chargé.

    Aussi, assurez-vous que votre module a été flashé avec le firmware v3.0. Lua V3 pour les modules flashés en V3.0, Lua V2 pour les modules flashés en v2.x (incluant certains modules sortant freshly de l'usine).

    Pour les modules ExpressLRS nouvellement acquis, le flashage via USB est la méthode de mise à jour recommandée.

### <span class="custom-heading" data-id="2">Je ne peux pas changer le Switch Mode !</span> {#i-cannot-change-the-switch-mode}

??? Note "Je ne peux pas changer le Switch Mode!"
    Changer les modes de switch requiert que le module TX et le récepteur ne soient pas connectés l'un à l'autre (pas de C dans le coin supérieur droit du script Lua). Éteignez d'abord le récepteur, changez le Switch Mode depuis le script Lua, puis rallumez le récepteur. Le Switch Mode devrait alors s'appliquer.

### <span class="custom-heading" data-id="3">Je ne peux pas changer mon débit de paquets vers F1000 !</span> {#i-cannot-change-my-packet-rate-to-f1000}

??? Note "Je ne peux pas changer mon débit de paquets vers F1000!"
    F1000 requiert des débits baud plus élevés que 400K. D'abord mettez à jour votre paramètre de débit baud soit dans le menu Model Setup soit dans le menu Système -> Hardware, redémarrez votre radio pour vous assurer que le paramètre de débit baud a été appliqué puis changez le débit de paquets.

    Notez que toutes les radiocommandes ne sont pas capables de débits baud plus élevés que 400K. Consultez le [guide de configuration de la radio](tx-prep.md) pour les détails.

### <span class="custom-heading" data-id="4">Je ne peux pas changer vers les débits Full Resolution !</span> {#i-cannot-change-to-full-resolution-rates}

??? Note "Je ne peux pas changer vers les débits Full Resolution!"
    Comme les débits Full Resolution requièrent des modes Switch entièrement différents, vous devez d'abord déconnecter le récepteur et le module TX l'un de l'autre, comme vous le feriez pour changer les modes Switch. Éteignez le récepteur, changez le débit de paquets vers les modes Full Resolution, sélectionnez votre schéma de mode Switch puis rallumez le récepteur ou l'aéronef.

### <span class="custom-heading" data-id="5">VTX Admin ne fonctionne pas mais je peux changer les canaux VTX via le menu OSD.</span> {#vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu}

??? Note "VTX Admin ne fonctionne pas mais je peux changer les canaux VTX via le menu OSD."
    Comme VTX Admin dépend de MSP qui dépend à son tour de la télémétrie, assurez-vous d'avoir la télémétrie activée dans votre configuration de FC et que vous recevez plus de 10 capteurs de télémétrie sur votre radio (page Model Setup -> Telemetry; Supprimez et Discover New pour rafraîchir la liste des capteurs.)
    Aussi, assurez-vous que Telem Ratio n'est pas sur Off.

### <span class="custom-heading" data-id="6">Il n'y a pas de C dans le coin supérieur droit, et je ne reçois pas de télémétrie dans ma radio !</span> {#there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio}

??? Note "Il n'y a pas de C dans le coin supérieur droit, et je ne reçois pas de télémétrie dans ma radio!"

    Assurez-vous que Telem Ratio n'est pas défini sur `Off`.
    Définissez-le sur `Std`, ou toute autre valeur autre que `Off`.

### <span class="custom-heading" data-id="7">Sur la v1.x, je peux choisir 2W sur le Lua, mais je ne peux plus le faire. Qu'est-ce qui se passe ?</span> {#on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives}

??? Note "Sur la v1.x, je peux choisir 2W sur le Lua, mais je ne peux plus le faire. Qu'est-ce qui se passe?"
    Cela signifie que votre module ne peut pas aller si haut ou si bas. Les niveaux de puissance que vous pouvez sélectionner sur le nouveau script Lua sont basés sur les niveaux de puissance que votre module supporte.
    Ceci s'applique aussi aux autres options comme `Enable Backpack WiFi` ou `BLE Joystick`. Si votre module ne supporte aucune de ces fonctions, elle n'apparaîtra pas sur le script Lua.

<script src="../../../assets/javascripts/admonition-enhancement.js"></script>
