---
template: main.html
description: Le Backpack ExpressLRS peut transmettre des données de télémétrie à des systèmes tiers via ESPNOW.
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Introduction {#introduction}
La version 3.4+ d'ELRS introduit une nouvelle option dans la section Backpack du script Lua ELRS appelée "Telemetry." Cette fonctionnalité permet à un émetteur ELRS équipé Backpack de transmettre des trames de télémétrie CRSF à n'importe quel pair qui est capable de recevoir des messages ESPNOW. Ces trames peuvent être consommées par n'importe quels récepteurs Backpack qui sont binés avec votre bind phrase.

<figure markdown>
![Sentinel Integration](../assets/images/backpack-telemetry.png)
<figcaption>Sentinel Integration</figcaption>
</figure>

Cette capacité est particulièrement utile pour des appareils comme le Sentinel Antenna Tracker, qui peut s'abonner aux paquets de télémétrie ESPNOW et lire les données GPS depuis le flux de télémétrie. Voir [la page produit du Sentinel](https://www.virtualpilot.co.uk/)

## Prérequis {#prerequisites}
- Émetteur et récepteur ELRS avec le dernier firmware.
- Récepteur compatible Backpack (p. ex., dans le Sentinel Antenna Tracker).
- Script Lua ELRS configuré sur votre émetteur.

## Configuration de la fonctionnalité Backpack Telemetry {#setting-up-the-backpack-telemetry-feature}

### Étape 1 : Mettre à jour le firmware {#step-1-update-firmware}
Assurez-vous que votre émetteur et votre récepteur utilisent le dernier firmware. Suivez le [guide de mise à jour du firmware](https://www.expresslrs.org/quick-start/getting-started/) pour des instructions détaillées. Cette fonctionnalité est disponible depuis v3.4.0.

### Étape 2 : Activer la Backpack Telemetry dans le script Lua ELRS {#step-2-enable-backpack-telemetry-in-elrs-lua-script}
1. **Accédez au script Lua :**
      - Allumez votre émetteur et naviguez vers le menu System.
      - Exécutez le script Lua ELRS.

2. **Naviguez vers la section Backpack :**
      - Faites défiler pour trouver la section "Backpack" dans le script Lua.
      - Sélectionnez l'option "Telemetry".

3. **Activez la télémétrie Backpack :**
      - Réglez l'option "Telemetry" sur `ESPNOW`.
      - Sortez du script.

      **NOTE :** La télémétrie Backpack est transmise sur la bande WiFi 2.4G, via ESPNOW (cela devrait avoir un impact très limité sur tout signal LoRa, car il est modulé via OFDM comme un hotspot WiFi normal). Chaque message de télémétrie que votre émetteur reçoit depuis l'aéronef sera re-transmis via ESPNOW. Vous voudrez peut-être désactiver la Backpack Telemetry pour réduire votre empreinte sur le plancher de bruit RF quand vous ne l'utilisez pas, particulièrement si vous êtes à quelque chose comme un jour de course, où il y a souvent de la contention sur le spectre RF. Pour désactiver la Backpack Telemetry :

      - Exécutez le script Lua ELRS.
      - Faites défiler pour trouver la section "Backpack" dans le script Lua.
      - Sélectionnez l'option "Telemetry".
      - Définissez l'option "Telemetry" à `Off`.
      - Sortez du script.

### Étape 3 : Binader les récepteurs Backpack {#step-3-bind-backpack-receivers}
Assurez-vous que vos récepteurs Backpack (p. ex., celui dans le Sentinel Antenna Tracker) sont binés en utilisant votre Binding Phrase. Ceci leur permet de recevoir les données de télémétrie envoyées via ESPNOW. Voir [le guide de configuration ELRS du Sentinel](https://github.com/aat-sentinel/Documentation/blob/main/Sentinel%20AAT%20lite%20User%20Guide%20-%20ELRS%20setup.pdf)

## Utilisation de la fonctionnalité Télémétrie avec le Sentinel Antenna Tracker {#using-the-telemetry-feature-with-sentinel-antenna-tracker}

### Configuration du Sentinel {#sentinel-configuration}
Le Sentinel Antenna Tracker inclut un récepteur ESP12 compatible Backpack qui peut consommer des trames de télémétrie ESPNOW. Assurez-vous que le tracker est correctement configuré pour s'abonner aux paquets de télémétrie ESPNOW. Voir [le guide de configuration ELRS du Sentinel](https://github.com/aat-sentinel/Documentation/blob/main/Sentinel%20AAT%20lite%20User%20Guide%20-%20ELRS%20setup.pdf)

### Visualisation des données de télémétrie {#viewing-telemetry-data}
Une fois configuré, allumez votre aéronef équipé GPS et établissez le lien entre votre émetteur et récepteur ELRS. Assurez-vous que la télémétrie GPS est en train d'être reçue sur votre radiocommande (allez au menu Model dans EdgeTX, et inspectez la page Telemetry pour vous assurer que vous obtenez des coordonnées GPS). Le Sentinel Antenna Tracker sera capable de lire les données GPS et d'autres informations de télémétrie depuis le flux de télémétrie fourni par l'émetteur ELRS.

## Cas d'usage avancés {#advanced-use-cases}
Cette nouvelle fonctionnalité de télémétrie peut être étendue pour diverses applications, p. ex. :

- Surveillance de données de vol en temps réel.
- Intégration avec d'autres appareils compatibles ESP Backpack.

N'importe quel microcontrôleur Espressif basé ESP, comme l'ESP32 ou l'ESP8266 (et plusieurs variantes) est capable de recevoir des trames ESPNOW. Un firmware personnalisé pourrait être écrit pour décoder la télémétrie CRSF et la consommer dans votre propre solution personnalisée. Voir [ce guide ESPNOW](https://randomnerdtutorials.com/esp-now-esp32-arduino-ide/) pour un exemple de développement utilisant ESPNOW.

## Dépannage {#troubleshooting}
Si vous rencontrez des problèmes :

- **Pas de données de télémétrie :** Assurez-vous que l'option "Telemetry" est définie à `ESPNOW` dans la section Backpack du script Lua et que le firmware est à jour. Vérifiez aussi que votre Telemetry Ratio est défini à une valeur qui est capable de fournir des paquets de télémétrie fréquents. Comme règle de pouce, un ratio quelque part entre 1:2 et environ 1:16 (dépendamment de votre débit de paquets) suffira. Voir ["Packet Rate and Telemetry Ratio"](https://www.expresslrs.org/quick-start/transmitters/lua-howto/#packet-rate-and-telemetry-ratio) et [Télémétrie](https://www.expresslrs.org/quick-start/pre-1stflight/#telemetry)

- **Problèmes de binding :** Vérifiez que la bind phrase est correctement définie et correspond entre le Backpack sur votre émetteur et le récepteur Sentinel.

- **Interférence :** La fonctionnalité Backpack Telemetry utilise un lien basé WiFi point à point pour transmettre la télémétrie. Le tracker Sentinel (ou autre type de récepteur Backpack) devrait être dans les 10m de l'émetteur ELRS (idéalement 5m ou moins) pour un bon signal WiFi. Certains émetteurs ELRS ont de meilleures antennes WiFi Backpack que d'autres, alors votre résultat pourrait varier dépendamment de votre matériel. Si vous êtes en train d'expérimenter des chutes dans le lien entre ELRS et le tracker Sentinel (ou autre type de récepteur Backpack), essayez de rapprocher les deux, ou déplacez-vous vers une zone avec moins de bruit WiFi.
