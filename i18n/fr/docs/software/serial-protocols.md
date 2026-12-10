---
template: main.html
description: Protocole série de récepteur pour les récepteurs PWM et série réguliers.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Description {#description}

Les récepteurs ExpressLRS peuvent communiquer en utilisant une variété de protocoles série :

- CRSF (Crossfire) + Inverted
- SBUS + Inverted
- SUMD
- DJI RS2 Pro (SBUS modifié avec des limites pré-configurées)
- HoTT Telemetry
- Tramp
- SmartAudio

## Sélection du protocole de récepteur {#receiver-protocol-selection}

!!! note "Note"
    Pour les récepteurs R9MM et R9-Mini les protocoles `SBUS`, `DJI RS2 Pro` et `CRSF Inverted` seront en sortie sur le pad SBUS (A2).
    Ceci est une limitation matérielle de ces récepteurs, car ils n'ont pas d'inverseurs contrôlables par logiciel.

Sur un récepteur basé série ou un récepteur PWM avec des broches de sortie configurées pour la communication série (comme montré ci-dessous), le protocole utilisé pour la communication série peut être sélectionné depuis le WebUI du récepteur dans la section `Serial Protocol`.

<figure markdown>
![Protocoles série PWM](../assets/images/pwm-serial-protocol.png)
</figure>

Alternativement, dans le script Lua, entrez `> Other Devices` et changez la valeur du champ `Protocol`.

<figure markdown>
![Sélection de protocole Lua](../assets/screenshots/receiver-protocol.png)
</figure>

## Sélection des broches série du récepteur PWM {#pwm-receiver-serial-pin-selection}

Un récepteur PWM peut aussi être configuré pour communiquer via série sur deux de ses broches. Les broches exactes varieront dépendamment du récepteur. Ceci peut être configuré soit dans le WebUI du récepteur soit dans le script Lua du récepteur.

!!! note "Note"
    Toutes les broches ne supportent pas la communication série. Seules les broches qui supportent le série auront l'option dans le menu déroulant `Mode` dans le WebUI ou le champ `Output Mode` dans le script Lua.

### WebUI {#webui}

Démarrez le WebUI sur le récepteur et allez à l'onglet `Model`. De là vous serez capable de sélectionner `Serial TX` ou `Serial RX` sur une broche de sortie qui supporte la communication série.

<figure markdown>
![sélection de protocole webui](../assets/images/receiver-serial.png)
</figure>

Une fois que vous avez configuré les broches de sortie pour permettre les communications Serial vous serez présenté avec une nouvelle section, `Serial Protocol`, sous la section `PWM Output`. Dans cette section vous pouvez choisir le protocole série que vous souhaitez utiliser.

### Script Lua {#lua-script}

Quand connecté au récepteur avec l'émetteur, entrez dans le script Lua ExpressLRS et sélectionnez `> Other Devices` puis sélectionnez
`> Output Mapping`. Dans cet écran sélectionnez le canal/broche de sortie qui supporte le série (soit Serial TX ou RX) et définissez cela comme le mode de sortie. Définir un active automatiquement l'autre broche assortie pour les communications série.

<figure markdown>
![mapping de sortie série](../assets/screenshots/receiver-serial.png)
</figure>

## Seconde interface série sur les récepteurs ESP32 non-PWM et PWM {#second-serial-interface-on-esp32-non-pwm-and-pwm-receivers}

À partir de la version de firmware 3.5 une interface série additionnelle (Serial2) peut être assignée sur n'importe quelle PWM Output avec cette fonctionnalité ou les broches exposées de certains récepteurs non-PWM pour exécuter n'importe lequel des protocoles série disponibles. Les deux interfaces série peuvent être utilisées simultanément. Ceci permet des configurations comme faire tourner une unité de stabilisation d'aile CRSF et la télémétrie HoTT, Tramp ou SmartAudio en même temps. Serial2 peut aussi être utilisé pour simplifier le câblage de p. ex. une connexion SBUS sur les récepteurs qui ont la première interface série sur des connecteurs séparés (p. ex. les récepteurs RM avec des connecteurs JST).

### Assignation de Serial2 TX versus Serial2 RX et Serial2 TX {#assigning-serial2-tx-vs-serial2-rx-and-serial2-tx}

La plupart des protocoles série supportés sont uni-directionnels (seulement envoyer des données) ou sont bi-directionnels (envoyer et recevoir des données) sur un seul fil (half duplex). Pour ces protocoles il est seulement nécessaire d'assigner une broche TX. Les protocoles série vrais (full duplex) requièrent l'assignation de RX et TX. La liste suivante montre les exigences de configuration pour les protocoles supportés :

- CRSF et MAVLINK : requièrent Serial2 TX et additionnellement Serial2 RX si l'appareil retourne des données (p. ex. télémétrie) 
- tous les autres : requièrent seulement Serial2 TX

### Configuration de Serial2 sur les récepteurs ESP32 PWM {#configuring-serial2-on-esp32-pwm-receivers}

Serial2 est mieux configuré en utilisant le WebUI mais peut aussi être configuré en utilisant le script LUA.

Ouvrez le WebUI comme décrit dans la section "Comment arriver au Web UI" et faites défiler jusqu'à la table PWM Output. Toute PWM Output avec le tag de fonctionnalité Serial2 bleu peut être utilisée pour assigner Serial2 TX ou Serial2 RX. 

<figure markdown>
![Flags de fonctionnalité](../assets/images/Serial2-1.png)
</figure>

Assignez Serial2 TX. Si nécessaire pour le protocole série que vous avez l'intention de faire tourner assignez aussi Serial2 RX. Dans cet exemple nous voulons faire tourner un protocole qui requiert seulement Serial2 TX (voir la section ci-dessus). Choisissez Serial2 TX en utilisant la liste déroulante Mode sur la PWM Output désirée.

<figure markdown>
![Sélection de mode](../assets/images/Serial2-2.png)
</figure>

Faites défiler un peu plus bas. Une nouvelle ligne nommée Serial2 protocol est maintenant disponible pour choisir le protocole désiré.

<figure markdown>
![Protocole Serial2](../assets/images/Serial2-3.png)
</figure>

Sauvez la configuration en utilisant le bouton SAVE au bas de la page.

Redémarrez le récepteur et connectez votre appareil série à la PWM Output configurée.

### Configuration de Serial2 sur les récepteurs ESP32 non-PWM {#configuring-serial2-on-esp32-non-pwm-receivers}

Certain récepteurs non-PWM comme le RadioMaster RP4TD ont des broches de rechange exposées. Les broches sont configurées pour Serial2 par défaut. Pour la sélection du protocole Serial2 utilisez le script LUA ELRS et suivez la section Protocol 2 de ["Other Devices"](https://www.expresslrs.org/quick-start/transmitters/lua-howto/?h=2+protocol#other-devices).

<figure markdown>
![récepteur non-PWM](../assets/images/Serial2-4.png)
</figure>

## Notes SBUS {#sbus-notes}

Si votre matériel a le support du protocole CRSF, utilisez le protocole CRSF. La plupart des firmwares de contrôleur de vol ont le support du protocole CRSF.

SBUS a été ajouté pour le matériel legacy qui ne supporte pas CRSF ou les stabilisateurs de vol requérant une entrée SBUS. Le protocole n'a que des paquets de contrôle et n'a pas de Télémétrie de Contrôleur de Vol. Différents fabricants utilisant SBUS comme leur protocole de contrôle utilisent leurs propres Protocoles de Télémétrie.

## Notes SUMD {#sumd-notes}

SUMD est le protocole de bus Graupner HoTT utilisé pour transmettre des données multi-canaux sur une seule ligne série. Il transporte jusqu'à 16 canaux full res à un taux de 100Hz et est principalement utilisé pour fournir des données de canaux numériques aux Systèmes de Contrôle Flybarless pour les hélicoptères et les contrôleurs de vol plus anciens.

Comme déjà énoncé plusieurs fois dans ce manuel, ExpressLRS attend AUX1 (canal 5) pour contrôler l'état d'armement. Ceci peut mener à un conflit en utilisant des protocoles série comme SUMD en conjonction avec des appareils ayant des assignations de canaux fixes. Pour contourner le problème, SUMD implémente un remapping de canaux en permutant les canaux 5 et 8 dans sa sortie série :

<figure markdown>
![sumd](../assets/images/sumd1.png)
</figure>

Ceci ouvre la possibilité d'assigner un ordre de canaux de sortie linéaire pour les canaux 1 à 7 en utilisant une configuration mixer OpenTX/EdgeTX appropriée.

Exemple : contrôleur flybarless Microbeast sans gouverneur RPM. (Suivez le manuel Microbeast pour configurer le mode récepteur ligne unique.)

Ordre de canaux attendu par Microbeast pour SRXL/SUMD :

<figure markdown>
![ordre des canaux sumd](../assets/images/sumd2.png)
</figure>

Configuration mixer OpenTX/EdgeTX requise pour satisfaire l'ordre de canaux attendu par Microbeast :

<figure markdown>
![mixer sumd](../assets/images/sumd3.png)
</figure>

## Notes DJI RS2 Pro {#dji-rs2-pro-notes}

Voici quelques choses à savoir quand vous utilisez ce mode Récepteur :

- Le TX ELRS devrait être défini à 100Hz Full, et Switch Mode à 8ch.
- Les canaux 1, 2, 4 sont Pan, Tilt, Roll
- Aux1/CH5 est inutilisé mais devrait être défini comme un switch d'armement et laissé dans la position désarmée (Low).
- Aux2/CH6 devrait être un switch 3 positions. Depuis la position centrale du switch vers high/low, Rec start/stop ou des photos peuvent être capturées.
- Aux3/CH7 devrait être un switch 3 positions. Chacune des 3 positions correspond aux Modes 1, 2 ou 3.
- Aux4/CH8 devrait être un switch 3 positions. Depuis la position centrale du switch vers high/low, Selfie ou Recenter peut être activé.
- Rec, photos, recenter, et selfies sont faits en basculant le switch depuis la position centrale vers high/low, et retour à la centrale en un mouvement rapide de 0.4s. Avec un peu de magie ETX et mixer ces fonctions peuvent être améliorées et mappées à des boutons etc.
- Les Outputs ETX pour les canaux devraient être -100 à 100.

Pour plus d'informations, veuillez voir [PR 2140](https://github.com/ExpressLRS/ExpressLRS/pull/2140)

## Notes télémétrie HoTT {#hott-telemetry-notes}

Le Protocole Série Télémétrie HoTT permet de connecter plusieurs appareils Télémétrie HoTT Graupner et entend supporter la communauté croissante d'enthousiastes ELRS volant des modèles aile fixe ou hélicoptère en fournissant l'accès à des appareils de télémétrie externes commercialement disponibles sans l'utilisation de contrôleurs de vol ou de data hubs DIY.

Un cas d'usage typique pour un modèle aile fixe électrique pourrait utiliser le couteau suisse électrique SM Unisens-E pour la liaison descendante de données de batterie de vol comme la tension, le courant, la capacité consommée et des données de vol comme l'altitude, la vélocité verticale tandis qu'un pilote de planeur électrique pourrait choisir un ESC YGE ou Graupner Telemetry pour la liaison descendante de données de batterie de vol et un GPS/Vario pour la liaison descendante de données de vol comme la position GPS, la vitesse GPS, l'altitude GPS (MSL) ensemble avec la vélocité verticale barométrique et l'altitude barométrique.

Exemple de configuration Télémétrie HoTT - GPS/Vario et Module Voltage connectés à un récepteur RadioMaster ER6 :

<figure markdown>
![Exemple de configuration Télémétrie HoTT - GPS/Vario et Module Voltage connectés à ER6](../assets/images/HoTT-TLM-P1.png)
</figure>

Récepteurs testés :

Plateforme ESP8285

- BetaFPV Nano RX 2.4 GHz
- Happymodel EPW6

Plateforme ESP32

- BetaFPV SuperD 900MHz
- BetaFPV SuperP 14ch
- RM ER6 (G and V variants too)
- RM ER8 (G and V variants too)

Appareils Télémétrie HoTT testés (OEM et tiers) :

- Graupner 33600 GPS/Vario
- Graupner 336001 Vario
- Graupner 33631 Voltage Module
- Graupner S3046 ESC +T50 (tous les autres ESC +T fonctionneront aussi)
- SM GPSLogger 3
- SM Unisens-E
- SM Microvario (avec support TEK)
- YGE 35LVT. ESC (tous les autres ESC Télémétrie YGE fonctionneront aussi)
- VSpeak Vario Pro
- X-Vario 2
- Télémétrie de turbine VSpeak (exigence minimale firmware ExpressLRS V4, firmware EdgeTX 2.11.0)

Le protocole Télémétrie HoTT tourne sur un bus single wire half duplex capable multi-appareils et requiert un bus master pour orchestrer la communication entre le bus master et les appareils connectés. Le récepteur ELRS agit comme le bus master communiquant avec les appareils. Le bus master reçoit des données Télémétrie HoTT sélectionnées pour être transmises à la liaison descendante de télémétrie over-the-air basée sur le protocole CRSF ELRS. La liste des capteurs de télémétrie additionnels fournis montre les capteurs de télémétrie disponibles pour EdgeTX dépendamment des appareils Télémétrie HoTT connectés au bus Télémétrie HoTT :

- Altitude barométrique (AGL)
- Vitesse verticale barométrique (Vario)
- Latitude GPS
- Longitude GPS
- Vitesse sol GPS
- Cap GPS
- Altitude GPS (MSL)
- Nombre de satellites GPS
- Distance GPS - possible si ajoutée comme capteur calculé EdgeTX
- Distance parcourue GPS - possible avec le script LUA
- Tension batterie
- Courant batterie
- Capacité batterie
- Batterie restante
- capteurs Temp, Volt et RPM additionnels dépendamment des appareils Télémétrie HoTT connectés

Capteurs de télémétrie de turbine ESC VSpeak supportés :

- ESC ASpd Airspeed 1 = 1km/h (seulement si l'ECU le fournit)
- ESC VOLT0 ECU 1 = 0.1V
- ESC VOLT1 Pump voltage/PWM 1 = 0.1V ou 100PWM dépendamment de l'ECU
- ESC RPM0 RPM	1 = 10 RPM
- ESC RPM2 Fuel in ml 1 = 1ml
- ESC RPM3 Fuel flow in ml/min 1 = 1ml/min
- ESC TEMP2 EGT 1 = 10C
- ESC TEMP5 Throttle 1 = 1%
- ESC TEMP6 Status index de table de statut spécifique ECU

Exigences pour utiliser la Télémétrie HoTT :

- Le port Serial doit être activé. Le port Serial est activé par défaut sur certains récepteurs, p. ex. les récepteurs RadioMaster ER6x/ER8x. Sur d'autres récepteurs le port Serial doit être activé en utilisant le WebUI ou le script LUA, voir la section ci-dessus WebUI et Script Lua.
- Le Serial Protocol doit être défini à HoTT Telemetry, voir la section ci-dessus WebUI et Script Lua.
- Sur certains récepteurs des câbles adaptateurs sont requis.

Adapter cables

Si un câble adaptateur est requis dépend de la plateforme sur laquelle le récepteur est basé (ESP8285 ou ESP32) et de la façon dont le port série est conçu sur le récepteur spécifique. RadioMaster utilise un connecteur JST dédié, sur d'autres récepteurs incluant le BetaFPV SuperP un ou deux des connecteurs servo PWM sont utilisés.

Récepteurs basés ESP32 avec le Serial sur des connecteurs servo PWM dédiés comme le BetaFPV SuperP 14ch :

- Aucun câble adaptateur n'est requis. Les capteurs HoTT peuvent être directement connectés au connecteur servo PWM de n'importe laquelle des broches PWM configurées pour Serial2 TX (voir la section ci-dessus).

Récepteurs basés ESP32 avec le Serial sur le connecteur JST.

- Les RadioMaster ER6x/ER8x ont besoin d'un adaptateur JST vers JR. Le pigtail JST inclus dans le paquet par RadioMaster peut être utilisé.
- Caveat : le SuperP 14ch a aussi un connecteur JST mais il ne peut pas être utilisé comme un port Serial, voir la première catégorie ESP32.
- Alternativement utilisez n'importe laquelle des broches PWM configurées pour Serial2 (voir la section 2 ci-dessus).

<figure markdown>
![RM ER6 et ER8](../assets/images/HoTT-TLM-P5.png)
</figure>
<figure markdown>
![Câble adaptateur sans diode](../assets/images/HoTT-TLM-P7.png)
</figure>

Récepteurs basés ESP8285 :

- Requièrent une diode Schottky entre Serial RX et Serial TX :  

<figure markdown>
![Câble adaptateur](../assets/images/HoTT-TLM-P2.png)
</figure>

Exemple de réalisation d'un câble adaptateur avec diode pour les récepteurs ESP8285 non-PWM comme le BetaFPV Nano RX :

<figure markdown>
![Réalisation du câble adaptateur](../assets/images/HoTT-TLM-P3.png)
</figure>

Exemple de configuration de câble adaptateur pour les récepteurs PWM ESP8285 comme le Happymodel EPW6 :

<figure markdown>
![SuperP 2](../assets/images/HoTT-TLM-P6.png)
</figure>
