---
template: main.html
description: Support MAVLink bi-directionnel ExpressLRS
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTE"
    Activer MAVLink force l'utilisation du mode de switch Hybrid ou 16ch/2. Le mode de switch Wide n'est pas supporté.
    Activer MAVLink force un ratio de télémétrie de 1:2

## Aperçu {#overview}

ExpressLRS fournit un support [MAVLink](https://mavlink.io/en/) bi-directionnel complet, permettant à la fois la liaison descendante de télémétrie MAVLink native **et** la liaison montante de contrôle RC sur un seul lien radio. Cette intégration vous permet d'utiliser le matériel ExpressLRS comme un remplacement complet des radios de télémétrie traditionnelles tout en maintenant la fonctionnalité de contrôle RC.

<figure markdown>
![Mavlink-RC Summary](../assets/images/mavlink_rc_summary.png)
</figure>

### Avantages clés {#key-benefits}

- **Un seul lien radio et UART** pour le contrôle RC et la télémétrie (aucune radio de télémétrie séparée nécessaire), et seulement un UART est nécessaire sur le contrôleur de vol pour le RC et la télémétrie
- **Meilleure portée** que les radios de télémétrie traditionnelles grâce aux modes LoRa
- **Stubborn sender** ELRS utilise son système d'envoi de télémétrie « stubborn » pour les messages MAVLink - ce système réessaie les paquets qui n'ont pas été livrés, gardant la qualité de lien MAVLink haute sur de plus longues distances et/ou avec des interférences. Ceci assure une livraison fiable des messages MAVLink, même dans les situations où il y a une perte de paquets significative
- **Édition complète de paramètres** et support de planification de mission
- **Compatible avec tous les logiciels GCS majeurs** (Mission Planner, QGroundControl, etc.)

## Exigences matérielles {#hardware-requirements}

Pour commencer à utiliser MAVLink, vous avez juste besoin d'un émetteur ELRS basé ESP, et d'un récepteur ELRS basé ESP. La majeure partie du matériel ELRS récent est basée sur ESP et sera compatible avec MAVLink. Un moyen facile de vérifier : si le RX/TX a du WiFi, il est alors basé sur ESP. Le matériel basé STM32 ne peut pas supporter l'exécution du mode MAVLink.

!!! note "NOTE : Performance"
    **Recommandation :** Utilisez le matériel 2.4GHz ou double-bande compatible (LR1121) pour MAVLink quand c'est possible. Si vous devez utiliser le plus vieux matériel 900MHz (SX127X), soyez préparé pour des transferts de données lents.

!!! note "NOTE : Modules TX internes"
    Si vous utilisez un module TX interne (p. ex. un TX16S avec ELRS interne), vous devrez utiliser le TX Backpack pour vous connecter à votre GCS via WiFi (le câble USB entre le TX et le PC n'est pas une option pour les modules internes). Voir Connectivité WiFi ci-dessous.

## Flasher ELRS pour MAVLink {#flashing-elrs-for-mavlink}

Assurez-vous que votre module d'émission, le TX-Backpack intégré (si vous utilisez le WiFi forwarding) et votre récepteur sont à jour avec les dernières versions de release :

- Pour le firmware ELRS principal, suivez le [Guide de mise à jour du firmware](https://www.expresslrs.org/quick-start/getting-started/) pour des instructions détaillées.
- Pour le TX-Backpack, suivez le [Guide de firmware du TX Backpack](https://www.expresslrs.org/hardware/backpack/backpack-tx-setup/) pour des instructions détaillées.

Les versions minimales pour utiliser cette fonctionnalité sont :
- Firmware émetteur / récepteur : `3.5.0`
- Firmware TX Backpack : `1.5.0`

## Configuration du TX & RX ELRS pour MAVLink {#configuring-elrs-tx-rx-for-mavlink}

1. Allumez le RX et le TX, et assurez-vous qu'ils sont binés, connectés, et communicants. Dans le script Lua ELRS cherchez un C dans le coin supérieur droit de l'écran qui indique que le module TX et le récepteur sont connectés et communicants.

1. Définissez le protocole sur l'UART RX à MAVLink.
    - Pour ELRS v3, avec le TX et le RX toujours connectés, dans le script Lua ELRS, sélectionnez `Other Devices`, sélectionnez votre récepteur, et définissez le `serial protocol` à `MAVLink`.
    - Pour ELRS v4, cette étape peut être sautée. Le protocole RX est maintenant configuré automatiquement quand on change le mode TX à MAVLink.
   
1. Éteignez votre récepteur, le mode de lien ne peut pas être changé quand connecté. Dans le menu principal sélectionnez l'option `Link Mode`. Changez-la de `Normal` à `MAVLink`. Ceci configure le module TX pour envoyer / recevoir du MAVLink.

1. Configurez votre puissance habituelle, débit de paquets, etc. Le ratio de télémétrie sera préréglé à 1:2 (et ne peut pas être modifié tant que le mode MAVLink est actif).

1. Allumez votre récepteur et vérifiez qu'il est connecté et communique avec l'émetteur. Comme ci-dessus cherchez le C en haut à droite.

1. Câblez le RX à un UART libre sur votre contrôleur de vol qui est approprié pour TLM + RC. Un UART capable DMA est recommandé.

## Configuration du contrôleur de vol {#flight-controller-setup}

=== "ArduPilot"
    Pour les étapes ci-dessous, quand une connexion UART est mentionnée, elle sera écrite comme `SERIALx`. Remplacez `x` par le numéro d'UART que vous utilisez.

    1. Configurez `SERIALx_PROTOCOL=2`, `SERIALx_BAUD=460`, et `RSSI_TYPE=5`
    1. Configurez tous les paramètres `SRx_` ou `MAVx_` correspondant à votre port série de récepteur pour être `1`, excepté `ADSB`, `PARAMS`, et `RAW_CTRL` qui devrait rester `0` (sinon yaapu ne verra que quelques capteurs et la GCS pourrait ne pas pouvoir se connecter) 
    1. Sauvez les paramètres et redémarrez le contrôleur de vol

=== "PX4"
    Pour les étapes ci-dessous, quand une connexion UART est mentionnée, elle sera écrite comme `SER_TELx`. Remplacez `x` par le numéro d'UART que vous utilisez.

    1. Configurez SER_TELx_BAUD à `460800 8N1`
    1. Configurez MAVLink avec MAV_0_CONFIG à `TELEM2`
    1. Configurez le taux d'envoi MAVLink avec MAV_0_RATE à `9600 B/s`
    1. Sauvez les paramètres et redémarrez le contrôleur de vol

=== "INAV"
    Les versions released d'INAV (depuis la version 8) peuvent utiliser MAVLink pour la surveillance de vol. Cependant, étant donné qu'INAV est principalement un contrôleur de vol MSP, la fonctionnalité et la configuration complètes via MAVLink ne devraient pas être attendues.

    Pour les étapes ci-dessous, quand une connexion UART est mentionnée, elle sera écrite comme `UARTx`. Remplacez `x` par le numéro d'UART que vous utilisez.

    1. Dans l'onglet Ports, définissez le `Telemetry Protocol` UARTx à `MAVLink`, et le débit baud à `460800`. Assurez-vous que `RX Serial` est désactivé.
    1. Dans l'onglet Receiver, définissez le type de récepteur à `SERIAL` et le `Serial Receiver Provider` à `MAVLink`. Laissez inverted & half-duplex `disabled`.
    1. Dans la CLI, entrez ```set mavlink_radio_type=ELRS``` pour obtenir les valeurs RSSI et LQ correctes sur l'OSD d'INAV.
    1. Sauvez et redémarrez le contrôleur de vol.

=== "Betaflight"

    Betaflight 2025.12.0-beta et plus tardif inclut un support MAVLink amélioré avec contrôle de flux logiciel (via le message RADIO_STATUS). Vous DEVEZ utiliser Betaflight 2025.12.0-beta ou plus tardif pour que MAVLink fonctionne avec ELRS.

    Pour les étapes ci-dessous, quand une connexion UART est mentionnée, elle sera écrite comme `UARTx`. Remplacez `x` par le numéro d'UART que vous utilisez.

    1. Dans l'onglet Ports, sur la ligne UARTx, assurez-vous que `RX Serial` est activé, définissez la `Telemetry Output` à `MAVLink`, et le débit baud à `460800`.
    1. Dans l'onglet Receiver, définissez le type de récepteur à `Serial (via UART)` et le `Serial Receiver Provider` à `MAVLINK`.
    1. Sauvez et redémarrez le contrôleur de vol.

## Configuration de la radiocommande {#handset-setup}

Une fois que votre contrôleur de vol et le matériel ExpressLRS sont configurés pour MAVLink, vous devriez avoir le contrôle RC de votre aéronef depuis votre radiocommande. Configurer vos canaux RC et de switch comme d'habitude dans les écrans de modèle EdgeTX.

### Télémétrie de la radiocommande {#handset-telemetry}

ELRS convertit la télémétrie MAVLink en format CRSF standard qui est compris par EdgeTX. Sur la page Telemetry dans EdgeTX, cliquez "Discover new" pour voir le GPS, les stats de batterie, le mode de vol, etc.

Le script Lua Yaapu ne fonctionne pas avec ELRS MAVLink en `v3.x.x` mais est supporté en `v4.x.x`.

## Connexion à la Ground Control Station {#connecting-to-the-ground-control-station}

Vous êtes maintenant prêt à connecter votre logiciel de Ground Control Station (GCS) au module TX. ExpressLRS supporte deux méthodes de connexion : **Serial (USB)** et **WiFi (UDP)**. Choisissez la méthode qui convient le mieux à votre configuration.

### Aperçu des méthodes de connexion {#connection-methods-overview}

| Méthode | Cas d'usage | Avantages | Inconvénients |
|--------|----------|------|------|
| **Serial (USB)** | Connexion filaire directe | Fiable et configuration facile, pas de WiFi nécessaire, fonctionne partout | Nécessite un câble USB entre le TX et le PC ce qui limite la mobilité, Ne fonctionne pas avec les modules internes (p. ex. module TX16S interne ou similaire) |
| **WiFi (UDP)** | Connexion sans fil via TX Backpack | Sans câble, opération GCS mobile, fonctionne avec les modules internes | Nécessite le TX Backpack, plus de configuration requise, limité par la portée WiFi |

### Connexion Serial (USB) {#serial-usb-connection}

La connexion Serial fournit un lien direct et fiable entre votre GCS et le module TX via câble USB. Ceci est la méthode recommandée pour la première configuration, en supposant que votre module TX la supporte (pas appropriée pour les modules internes).

### Configuration de Mission Planner (Serial) {#mission-planner-setup-serial}

1. **Connect Hardware**:
    - Connectez votre module TX à votre ordinateur via câble USB
    - Assurez-vous que le module TX est allumé et biné à votre récepteur
    - Allumez votre aéronef de sorte que le TX et le RX soient liés

1. **Configure Connection**:
    - Lancez Mission Planner
    - Dans le panneau de connexion en haut à droite, cliquez le menu déroulant à côté de "Connect"
    - Sélectionnez le port COM correspondant à votre module TX

1. **Définissez le débit baud** :
    - Sélectionnez `460800` dans le menu déroulant du débit baud
    - Ceci est le débit baud fixe pour ExpressLRS MAVLink

1. **Connect**:
    - Cliquez le bouton **Connect**
    - Mission Planner devrait se connecter et commencer à recevoir la télémétrie
    - Le HUD devrait afficher les données de vol, la position GPS, la tension de batterie, etc.

### Configuration de QGroundControl (Serial) {#qgroundcontrol-setup-serial}

Si vous êtes sur Windows, QGroundControl requiert un daily build récent pour supporter les réglages USB DTR nécessaires pour le matériel ExpressLRS.

1. **Téléchargez et installez** :
    - Téléchargez le dernier daily build depuis [QGroundControl Daily Builds](https://docs.qgroundcontrol.com/master/en/qgc-user-guide/releases/daily_builds.html)
    - Installez et lancez QGroundControl

1. **Désactivez l'auto-connexion** :
    - Cliquez l'**icône Q** (Application Settings) dans le coin supérieur gauche
    - Sélectionnez **Comm Links** dans la barre latérale
    - **Désactivez tous les toggles d'auto-connexion** en haut de la page
    - Ceci empêche QGC de se connecter avec les mauvais réglages USB

1. **Créez une nouvelle connexion** :
    - Cliquez le bouton **Add** (bas de l'écran) pour créer un nouveau comm link
    - Donnez-lui un nom descriptif comme "ExpressLRS TX Module"

1. **Configurez le lien Serial** :
    - Définissez **Type** à `Serial`
    - Connectez votre module TX via USB
    - Sélectionnez votre **port COM/Série** dans le menu déroulant :
        - **Windows** : numéro de port COM (p. ex., COM3, COM5)
        - **Linux** : `/dev/ttyUSB0` ou `/dev/ttyACM0`
        - **macOS**: `/dev/cu.usbserial-*`
    - Définissez **Baud Rate** à `460800`

1. **Configurez le DTR (étape critique)** :
    - Cliquez **Advanced Settings** pour étendre les options additionnelles
    - Configurez basé sur votre système d'exploitation :
        - **Windows** : ✅ Cochez la case `Force DTR Low`
        - **Linux** : ⬜ Laissez la case `Force DTR Low` **non cochée**
        - **macOS** : ⬜ Laissez la case `Force DTR Low` **non cochée**

    !!! danger "Utilisateurs Windows : le DTR DOIT être Low"
        Sur Windows, vous **devez** activer "Force DTR Low" sinon la connexion échouera et votre module TX redémarrera / se lockera. Ceci est dû à la façon dont Windows gère les signaux de contrôle de port série avec le matériel ESP32. Ce réglage est une addition récente à QGC c'est pourquoi les daily builds sont suggérés.

1. **Sauvez et connectez** :
    - Cliquez **OK** pour sauvegarder le comm link
    - Sélectionnez votre nouveau comm link dans le menu déroulant
    - Click **Connect**
    - QGroundControl devrait se connecter et afficher la télémétrie du véhicule

## Connectivité WiFi {#wifi-connectivity}

Pour les modules TX qui ont un Backpack embarqué, les données MAVLink peuvent être envoyées / reçues via WiFi à un PC ou une tablette etc. qui exécute le logiciel GCS. Ceci fournit une solution sans câble sur votre radiocommande, car ça retire le besoin d'un câble USB entre le TX et l'appareil GCS.

### Une note sur les modes de réseau WiFi {#a-note-on-wifi-network-modes}

Le Backpack supporte deux modes WiFi :

- **Mode Access Point (AP)** : Crée son propre réseau WiFi avec le SSID `ExpressLRS TX Backpack XXXXXX`
    - Idéal pour l'utilisation sur le terrain où aucun réseau WiFi existant n'est disponible
    - Portée limitée (typiquement 5-10m dépendamment de l'environnement)
    - Connexion WiFi directe entre l'appareil GCS et le TX Backpack

- **Mode Home WiFi (STA)** : Se connecte à votre réseau WiFi domicile
    - Idéal pour l'utilisation sur établi et en intérieur
    - Utilise votre infrastructure WiFi domicile existante pour une portée étendue
    - La GCS et le Backpack doivent être sur le même réseau

### Configurer le WiFi forwarding pour MAVLink {#setup-wifi-forwarding-for-mavlink}

1. Assurez-vous que le TX Backpack exécute la version `1.5.0` ou plus tardive

1. Dans le script Lua ELRS, sélectionnez `Backpack`, faites défiler jusqu'à l'option `Telemetry`, et changez la valeur à `WiFi`

    !!! danger "Attention !"
        NE METTEZ PAS manuellement le TX Backpack en mode WiFi via `WiFi Connectivity -> Enable Backpack WiFi`. Ce n'est pas dans les étapes ci-dessus pour une raison. 
        
        Quand vous définissez `Telemetry` au mode `WiFi` dans le script Lua ELRS, le Backpack automatiquement :
        
        - Démarre le mode WiFi
        - Configure le service WiFi pour le MAVLink forwarding
        - Configure les ports UDP correctement
        
        L'activation manuelle du WiFi met le Backpack en mode de mise à jour de firmware, pas en mode MAVLink !

1. Si vous n'utilisez PAS le Home WiFi sur le Backpack, un nouveau point d'accès WiFi sera disponible pour se connecter :
    - Format du SSID : `ExpressLRS TX Backpack XXXXXX` (où `XXXXXX` est une partie de l'UID de votre module)
    - Mot de passe WiFi : `expresslrs`
    - Le Backpack utilisera l'IP `10.0.0.1` en mode AP
    
    Alternativement, si vous utilisez le Home WiFi sur le Backpack, le Backpack démarrera automatiquement le WiFi et se connectera à votre routeur.

1. Connectez votre PC ou tablette au réseau WiFi du Backpack (ou au même réseau domicile)

1. Allumez l'aéronef de sorte que le TX et le RX aient un lien actif

1. Assurez-vous qu'aucun firewall ne bloque le trafic UDP (p. ex. Linux : désactivez `ufw`, Android : sélectionnez "use network as is")

1. Configurez votre logiciel GCS :

### Configuration de Mission Planner (UDP) {#mission-planner-setup-udp}

1. **Connectez-vous au WiFi du Backpack** :
    - Connectez votre ordinateur au réseau WiFi du TX Backpack
    - SSID : `ExpressLRS TX Backpack XXXXXX` (où XXXXXX est une partie de votre UID)
    - Password: `expresslrs`
    - Ou connectez-vous à votre réseau domicile si vous utilisez le mode STA

1. **Configurez la connexion UDP** :
    - Lancez Mission Planner
    - Dans le panneau de connexion en haut à droite, cliquez le menu déroulant et sélectionnez **UDP**
    - Cliquez le bouton **Connect**
    - Une boîte de dialogue apparaîtra demandant le numéro de port

1. **Set Port**:
    - Entrez `14550` (le port UDP MAVLink par défaut)
    - Click **OK**

### Configuration de QGroundControl (UDP) {#qgroundcontrol-setup-udp}

1. **Connectez-vous au WiFi du Backpack** :
    - Connectez votre appareil au réseau WiFi du TX Backpack
    - SSID: `ExpressLRS TX Backpack XXXXXX`
    - Password: `expresslrs`
    - Ou connectez-vous à votre réseau domicile si vous utilisez le mode STA

1. **Activez l'auto-connexion** :
    - Open QGroundControl
    - Cliquez l'**icône Q** (Application Settings)
    - Sélectionnez **Comm Links**
    - Activez le toggle d'auto-connexion pour UDP (il devrait être activé par défaut à moins que vous ne l'ayez désactivé)
    - QGroundControl devrait automatiquement se connecter et recevoir la télémétrie dès que votre Backpack commence à l'envoyer

## Bonnes pratiques et astuces {#best-practices-and-tips}

### Choisir les débits de paquets {#choosing-packet-rates}

Pour MAVLink, les débits de paquets plus hauts fournissent de meilleures vitesses de données de télémétrie.

Suggested settings:

- **2.4GHz** : Les meilleures vitesses seront atteintes avec le débit de paquets F1000. Nous recommandons d'utiliser F1000 ou 333Hz Full pour le téléchargement initial des paramètres et tout upload de mission. Quand vous êtes prêt à voler, basculez à 333Hz Full (ou 250Hz etc.) pour une plus longue portée à des débits de données plus lents.
- **Double bande** : Les meilleures vitesses seront atteintes avec le débit de paquets K1000. Nous recommandons d'utiliser K1000 pour le téléchargement initial des paramètres et tout upload de mission. Quand vous êtes prêt à voler, basculez à 200Hz Full (si vous voulez une bande 900MHz) pour une plus longue portée à des débits de données plus lents. Alternativement, basculez à 333Hz Full (si vous voulez une bande 2.4GHz).
- **Mono-bande 900MHz** : Les débits de paquets 900MHz legacy ne sont PAS recommandés. Si vous insistez pour utiliser ces débits / ce matériel, nous suggérons d'utiliser le débit de paquets maximum 200Hz.

### Débit par mode RF {#throughput-per-rf-mode}

Les tableaux ci-dessous donnent la capacité de données MAVLink estimée pour chaque débit de paquets, utilisant les noms de débits de paquets tels qu'ils apparaissent dans le script Lua ELRS. Les débits plus hauts et les modes *Full* (qui utilisent le paquet over-the-air plus gros de 13 octets) transportent plus de données MAVLink.

La colonne **Uplink (TX→RX)** suppose que les canaux RC sont aussi en train d'être envoyés (le cas normal), où MAVLink partage la liaison montante avec les paquets RC. La colonne **Uplink (no RC)** est le débit plus haut disponible quand on tourne en autonome sans radiocommande/RC, alors la liaison montante complète est disponible pour MAVLink.

#### 2.4GHz {#24ghz}

| Débit de paquets | Sensibilité RX | Paquet OTA | Downlink (RX→TX) | Downlink (Gemini)[^gemini] | Uplink (TX→RX) | Uplink (no RC) | Chip sets      |
|-------------|:--------------:|:----------:|:----------------:|:--------------------------:|:--------------:|:--------------:|----------------|
| 50Hz        |   -115 dBm     |    8 B     |    ~110 B/s      |         ~225 B/s           |    ~60 B/s     |    ~120 B/s    | SX128x, LR1121 |
| 100Hz Full  |   -112 dBm     |   13 B     |    ~435 B/s      |         ~870 B/s           |   ~220 B/s     |    ~445 B/s    | SX128x, LR1121 |
| 150Hz       |   -112 dBm     |    8 B     |    ~350 B/s      |         ~700 B/s           |   ~180 B/s     |    ~360 B/s    | SX128x, LR1121 |
| 250Hz       |   -108 dBm     |    8 B     |    ~590 B/s      |        ~1175 B/s           |   ~300 B/s     |    ~595 B/s    | SX128x, LR1121 |
| 333Hz Full  |   -105 dBm     |   13 B     |   ~1470 B/s      |        ~2935 B/s           |   ~735 B/s     |   ~1475 B/s    | SX128x, LR1121 |
| 500Hz       |   -105 dBm     |    8 B     |   ~1185 B/s      |        ~2370 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x, LR1121 |
| F500        |   -104 dBm     |    8 B     |   ~1185 B/s      |        ~2370 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x         |
| F1000       |   -104 dBm     |    8 B     |   ~2375 B/s      |        ~4755 B/s           |  ~1190 B/s     |   ~2385 B/s    | SX128x         |
| D250        |   -104 dBm     |    8 B     |    ~595 B/s      |        ~1190 B/s           |   ~300 B/s     |    ~595 B/s    | SX128x         |
| D500        |   -104 dBm     |    8 B     |   ~1190 B/s      |        ~2375 B/s           |   ~595 B/s     |   ~1190 B/s    | SX128x         |
| K1000       |   -103 dBm     |    8 B     |   ~2375 B/s      |        ~4755 B/s           |  ~1190 B/s     |   ~2385 B/s    | LR1121         |
| DK500       |   -103 dBm     |    8 B     |   ~1190 B/s      |        ~2375 B/s           |   ~595 B/s     |   ~1190 B/s    | LR1121         |
| DK250       |   -103 dBm     |    8 B     |    ~595 B/s      |        ~1190 B/s           |   ~300 B/s     |    ~595 B/s    | LR1121         |

#### 900MHz {#900mhz}

| Débit de paquets | Sensibilité RX | Paquet OTA | Downlink (RX→TX) | Downlink (Gemini)[^gemini] | Uplink (TX→RX) | Uplink (no RC) | Chip sets      |
|-------------|:--------------:|:----------:|:----------------:|:--------------------------:|:--------------:|:--------------:|----------------|
| 25Hz        |   -123 dBm     |    8 B     |     ~50 B/s      |         ~105 B/s           |    ~30 B/s     |     ~60 B/s    | SX127x, LR1121 |
| 50Hz        |   -120 dBm     |    8 B     |    ~110 B/s      |         ~225 B/s           |    ~60 B/s     |    ~120 B/s    | SX127x, LR1121 |
| D50Hz       |   -112 dBm     |    8 B     |    ~115 B/s      |         ~235 B/s           |    ~60 B/s     |    ~120 B/s    | SX127x, LR1121 |
| 100Hz       |   -117 dBm     |    8 B     |    ~230 B/s      |         ~460 B/s           |   ~120 B/s     |    ~240 B/s    | SX127x, LR1121 |
| 100Hz Full  |   -112 dBm     |   13 B     |    ~435 B/s      |         ~870 B/s           |   ~220 B/s     |    ~445 B/s    | SX127x, LR1121 |
| 200Hz       |   -112 dBm     |    8 B     |    ~470 B/s      |         ~940 B/s           |   ~240 B/s     |    ~475 B/s    | SX127x, LR1121 |
| 200Hz Full  |   -111 dBm     |   13 B     |    ~880 B/s      |        ~1760 B/s           |   ~445 B/s     |    ~885 B/s    | LR1121         |
| 250Hz       |   -111 dBm     |    8 B     |    ~590 B/s      |        ~1175 B/s           |   ~300 B/s     |    ~595 B/s    | LR1121         |
| K1000 Full  |   -101 dBm     |   13 B     |   ~4420 B/s      |        ~8845 B/s           |  ~2215 B/s     |   ~4430 B/s    | LR1121         |

#### Double bande (LR1121) {#dual-band-lr1121}

La double bande tourne toujours en Gemini (une radio par bande), alors les chiffres de downlink ci-dessous incluent déjà le doublement.

| Débit de paquets | Sensibilité RX | Paquet OTA | Downlink (RX→TX) | Uplink (TX→RX) | Uplink (no RC) | Chip sets      |
|-------------|:--------------:|:----------:|:----------------:|:--------------:|:--------------:|----------------|
| 100Hz Full  |   -112 dBm     |   13 B     |    ~870 B/s      |   ~220 B/s     |    ~445 B/s    | LR1121 (dual)  |
| 150Hz       |   -112 dBm     |    8 B     |    ~700 B/s      |   ~180 B/s     |    ~360 B/s    | LR1121 (dual)  |

??? info "Comment ces nombres sont calculés"
    Le mode MAVLink force un ratio de télémétrie 1:2, alors la moitié de tous les slots de paquets sont le downlink (télémétrie) et la moitié sont l'uplink. Sur l'uplink, les paquets de données MAVLink alternent avec les paquets de canaux RC, et les données uplink ne sont seulement acquittées sur les paquets de télémétrie — alors l'uplink obtient environ un quart des slots tandis que le downlink obtient la moitié.

    Par mode, avec le débit de paquets effectif `F = 1e6 / (interval_us × numOfSends)`, la charge OTA `P` = 5 octets (paquet 8 octets) ou 10 octets (paquet *Full* 13 octets), et la rafale de télémétrie `B = TLMBurstMaxForRateRatio(1e6/interval_us, 2)` :

    ```
    U(P)  = 62 / ceil(64 / P)                     # 2-byte message header + partial-chunk framing
    P_dl  = ((P - 4) + B·P) / (B + 1)             # one LinkStats frame (4 B) per B data frames

    Downlink [B/s]       = (F / 2) · U(P) · (P_dl / P)
    Downlink (Gemini)    = 2 · Downlink        # two radios send different halves
    Uplink [B/s]         = (F / 4) · U(P)     # shared with RC channel packets
    Uplink (no RC) [B/s] = (F / 2) · U(P)     # standalone, full uplink available
    ```

    L'acquittement est le bit `stubbornAck` unique transporté dans l'en-tête de chaque paquet (pas d'octets extra).

[^gemini] : Débit de downlink sur le matériel double-radio exécutant le mode **Gemini** (nécessite deux radios de même bande et le mode d'antenne Gemini). Les deux radios envoient des moitiés différentes du flux de télémétrie au lieu de copies redondantes, doublant le downlink. L'uplink n'est pas affecté. Les modes double bande tournent toujours en Gemini, alors leurs chiffres de downlink incluent déjà ceci.

## Fonctionnalités avancées {#advanced-features}

### System IDs MAVLink (Optionnel) {#mavlink-system-ids-optional}

MAVLink utilise les System IDs (SysID) pour identifier les différents appareils sur le réseau. ExpressLRS vous permet de configurer ces IDs pour correspondre à votre configuration :

- **Source SysID** : Le System ID que le récepteur ExpressLRS utilise quand il agit comme une GCS (Ground Control Station). Le défaut est `255`, qui est l'ID GCS standard.
- **Target SysID** : Le System ID de votre contrôleur de vol/véhicule. Le défaut est `1`, qui est l'ID véhicule standard.

    !!! info "Quand changer les System IDs"
        Dans la plupart des cas, les valeurs par défaut (Source : 255, Target : 1) fonctionnent parfaitement. Vous pourriez avoir besoin de les changer si :
        
        - Vous avez plusieurs véhicules sur le même réseau MAVLink
        - Votre contrôleur de vol utilise un System ID non-standard
        - Vous intégrez avec d'autres appareils MAVLink (ordinateurs compagnons, gimbals, etc.)

**Pour configurer les System IDs :**

1. Définissez le récepteur au mode MAVLink (comme décrit ci-dessus)
1. Allumez le TX et le RX de sorte qu'ils soient liés (LED fixe sur le RX)
1. Ouvrez le script Lua ELRS, naviguez vers `Other Devices` et sélectionnez votre récepteur
1. Définissez `Target SysID` pour correspondre au System ID de votre véhicule (typiquement `1`)
1. Définissez `Source SysID` à votre System ID GCS préféré (typiquement `255`)
1. Sauvez et redémarrez

Le récepteur utilisera maintenant ces IDs pour toute la communication MAVLink, assurant un routage de messages approprié dans les réseaux MAVLink complexes.

### Mode radio de télémétrie autonome {#standalone-telemetry-radio-mode}

Les modules TX ExpressLRS peuvent être utilisés comme des radios de télémétrie autonomes, similaires aux radios SiK traditionnelles, **sans requérir de connexion à une radiocommande**. Ce mode est utile pour :

- Les vols longue portée à aile fixe où vous avez juste besoin de télémétrie (contrôle RC séparé)
- Tests sur établi et configuration
- Les missions autonomes où le contrôle RC n'est pas nécessaire

### Comment utiliser le mode autonome {#how-to-use-standalone-mode}

1. Avant d'utiliser le module TX en autonome, vous aurez besoin de configurer le débit de paquets, la puissance RF, etc. en utilisant une radiocommande et le script Lua ELRS. Vous pouvez aussi définir l'option `Link Mode` à `MAVLink` si vous voulez, bien que ceci ne soit pas strictement nécessaire car le TX détectera MAVLink et changera ce réglage automatiquement.

    !!! danger "IMPORTANT !"
        Assurez-vous d'utiliser le Model ID 0 dans EdgeTX quand vous faites cette configuration. ELRS utilise les paramètres qui sont associés au Model ID 0 quand aucune radiocommande n'est connectée.

1. Connectez le module TX à votre ordinateur via USB (aucune radiocommande nécessaire)

1. Allumez votre aéronef avec le récepteur

1. Configurez votre logiciel GCS (Mission Planner, QGroundControl, etc.) pour utiliser le port COM du module TX à `460800` baud

1. Cliquez connect dans votre GCS. Le module TX **détectera automatiquement** les paquets MAVLink depuis votre logiciel GCS et démarrera le lien

    - Le module surveille la connexion USB pour le trafic MAVLink entrant
    - Quand des paquets MAVLink sont détectés, il démarre automatiquement le lien radio

1. Le module fonctionne maintenant comme une radio de télémétrie bi-directionnelle, transmettant le MAVLink entre votre GCS et l'aéronef

### Statistiques MAVLink du TX Backpack {#tx-backpack-mavlink-statistics}

Quand vous utilisez le WiFi forwarding à travers le TX Backpack, le Backpack suit des statistiques additionnelles et les affiche sur le WebUI du Backpack, sur l'onglet MAVLink (allez à `http://10.0.0.1`, ou `http://elrs_txbp.local/` si vous utilisez le WiFi domicile).

- **Paquets downlink** : Nombre de messages MAVLink de l'aéronef à la GCS
- **Paquets uplink** : Nombre de messages MAVLink de la GCS à l'aéronef  
- **Paquets perdus** : Nombre de messages avec des écarts de numéro de séquence (indique des problèmes de lien RF)
- **Débordements de buffer** : Nombre de fois où le buffer de 16 messages s'est rempli (indique trop de télémétrie pour la bande passante disponible)

Ces statistiques aident à diagnostiquer les problèmes de performance.
