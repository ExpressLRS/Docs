---
template: main.html
description: Qu'est-ce que le Bench Test ? Comment définir Aux1 pour l'Arming ? RSSI dBm et Link Quality dans l'OSD ? Configurer la télémétrie ExpressLRS ? Vous êtes au bon endroit !
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

Avant votre premier vol ExpressLRS, vous pourriez vouloir faire quelques réglages à votre configuration pour assurer une expérience ExpressLRS agréable et sans accroc !

## Modes {#modes}

Par défaut, ExpressLRS utilise des bits limités pour les switches AUX (1 bit pour AUX1, et 3-4 bits pour les autres canaux AUX), ce qui résulte en des résolutions très grossières jusqu'à 8 ou 16 positions pour Betaflight/INAV sur les canaux AUX. Dans la plupart des cas, c'est suffisant (surtout sur un multirotor), mais si vous avez besoin d'une résolution plus fine, activer l'option de mode Switch **Wide** étend la résolution de AUX2-AUX8 jusqu'à 128 positions. Pour plus d'informations, lisez la [page des modes de switch](../software/switch-config.md).

Une chose importante à garder en tête est que Aux1 devrait être utilisé comme votre switch d'Arming, avec LOW (~1000us) comme `disarmed` et HIGH (~2000us) comme `armed`. AUX1 est le switch à basse latence, envoyé avec chaque paquet, et ne supporte que le fonctionnement on/off (2 positions). ExpressLRS utilise AUX1 pour déterminer si votre modèle est armé et c'est la façon la plus fiable de pouvoir dire à votre modèle de désarmer. Si votre switch d'armement est sur un autre canal aux, il peut y avoir plusieurs paquets avant que ce switch soit transmis, et il n'y a aucune garantie que le récepteur reçoive ce paquet.

!!! warning AVERTISSEMENT 
    Veuillez vous assurer que votre **mode ARM est sur le canal AUX1, et que l'état armé est réglé sur ~2000.**

<figure markdown>
![Modes](../assets/images/Modes.jpg)
</figure>

## RSSI et Link Quality {#rssi-and-link-quality}

Pour avoir le RSSI et le Link Quality affichés dans l'OSD, définissez à la fois **RSSI Channel** et **RSSI_ADC** sur {==Disabled==}. Les deux paramètres peuvent être trouvés dans l'onglet Receiver.

<figure markdown>
![Conf Tab](../assets/images/ConfigurationTab.png)
</figure>

<figure markdown>
![INAV Config](../assets/images/FC-rxconfig-INAV.png)
</figure>

Dans l'onglet OSD, utilisez les éléments **Link Quality** et **RSSI dBm value** (pas "RSSI Value"). INAV a mis ceci dans la section `CRSF RX Statistics`.

<figure markdown>
![OSD](../assets/images/OSD.jpg)
</figure>

Si vous souhaitez activer l'avertissement RSSI dBm, vous devrez changer le niveau d'alarme en utilisant `set osd_rssi_dbm_alarm = -100` dans la CLI. Une valeur raisonnable est 5-10 plus haute que la sensibilité montrée dans le ELRS.lua pour le débit de paquets (p. ex. 250Hz=-108, donc -103 à -98 pour l'alarme).

De même, si vous voulez changer le niveau d'alarme LQ, vous pouvez utiliser la commande CLI `set osd_link_quality_alarm = x` avec `x` comme votre niveau d'alarme LQ. `60` est une bonne valeur pour commencer.

Si vous utilisez des lunettes DJI Goggles V1 ou V2 (non rootées/non modifiées), vous devez utiliser "RSSI Value" comme élément OSD. Donc vous devez décider entre LQ ou RSSI, en sélectionnant soit AUX11 (LQ) soit AUX12 (RSSI) comme RSSI Channel sur l'onglet Receiver (voir les images ci-dessus).

Pour les systèmes FPV numériques avec "Canvas Mode" ou support OSD natif complet via MSP DisplayPort (Walksnail Avatar, HDZero, DJI O3), vous pouvez traiter la config comme n'importe quelle configuration FPV analogique. Donc, vous ne DEVEZ PAS définir le RSSI Channel (laissez-le à disabled). 

Plus d'informations sur les métriques de signal peuvent être trouvées dans cet excellent [article sur la santé du signal](../info/signal-health.md).

## Test sur établi {#bench-test}

<figure markdown>
![Test sur établi ExpressLRS](../assets/images/BenchTest.jpg)
<figcaption>Test sur établi ExpressLRS</figcaption>
</figure>

Montré ci-dessus est un Bench Test pour déterminer si vous obtenez un bon signal de votre radiocommande. Ceci vise à vous fournir des informations sur s'il faut vérifier vos antennes (particulièrement le Super 8 du R9) ou si vous avez bon matériel globalement. 

- Réglez votre module ExpressLRS au niveau de puissance le plus bas en utilisant le script Lua. Le débit de paquets importe peu ici.
- Placez votre radiocommande à 1m (3ft) de votre récepteur et allumez-le. Assurez-vous que les antennes du récepteur et du module TX sont orientées de la même façon. (Vous pourriez vouloir déconnecter temporairement votre VTX/Air Unit, mettre le VTX en pit mode, ou avoir un ventilateur soufflant dessus).
- En utilisant votre OSD ou la page Télémétrie de votre radiocommande, notez la donnée de télémétrie RSSI dBm ou 1RSS.

Sur le matériel 900MHz, une valeur de -20dBm ou aux alentours est une bonne indication que votre matériel est en ordre de marche. Sur le matériel 2.4GHz, autour de -40dBm jusqu'à -25dBm devrait être bien. Si vous obtenez des nombres plus bas que ceux-ci (plus proche de 0 est plus haut et meilleur), voici quelques choses que vous pourriez vérifier :

- L'antenne du module ExpressLRS pourrait être desserrée. Sur certaines boîtes de modules imprimées en 3D, l'impression pourrait être trop épaisse à la partie où l'extrémité RP-SMA/SMA du pigtail serait attachée ; si c'est le cas, serrez l'écrou sur le RP-SMA/SMA pour donner à l'antenne un peu plus d'espace pour être serrée.
- Le pigtail de l'antenne pourrait être endommagé ou pas connecté correctement à la carte mère du module.
- Sur les récepteurs utilisant des antennes SMD, attendez-vous à des valeurs plus basses que ceux équipés d'antennes filaires. Si le récepteur avec l'antenne SMD a du heat shrink, enfermé dans un canopy de whoop, entouré de pièces en carbone ou enterré à l'intérieur d'un avion/aile fixe, attendez-vous à un peu plus d'atténuation du signal.
- L'antenne Super 8 de FrSky, avec laquelle la plupart des R9M sont venus, est notoire pour être défectueuse ou se dégrader dès quelques semaines d'utilisation. Remplacez-la ou, comme solution temporaire, soudez tout autour de la jonction où le blindage coaxial et le RP-SMA se rencontrent. Un autre point de défaillance est la connexion du coax aux éléments actifs eux-mêmes. Elle semblerait OK, mais à cause de la torsion de l'antenne, la connexion pourrait être coupée.

<figure markdown>
![NotSuper8](../assets/images/super8notsuper.jpg)
</figure>

<figure markdown>
![Pas Super8, pour sûr](../assets/images/super8notsuper2.jpg)
<figcaption>Points de défaillance courants de l'antenne Super8</figcaption>
</figure>

- Vérifiez qu'il n'y a pas de composants manquants dans vos récepteurs, comme le filtre RF (peut être trouvé près de l'antenne ou de l'UFL). Vérifiez aussi que l'antenne SMD n'est pas cassée ou endommagée et qu'elle est soudée correctement.

<figure markdown>
![missing filter](../assets/images/missingfilter.png)
</figure>

- La plupart des modules DIY requièrent de déplacer la résistance 0 ohm sur le E28 du côté antenne PCB vers le côté UFL. Un pont de soudure fonctionnera très bien aussi, mais assurez-vous qu'il est sur les bons pads.
- Échangez les antennes sur le récepteur et/ou le module TX ; La plupart des antennes de récepteur ExpressLRS utilisent des connecteurs IPEX 1/UFL et tant que l'accord de fréquence de l'antenne est approprié pour la fréquence où vous êtes, cela devrait fonctionner. Vous pouvez aussi utiliser de vieilles antennes de routeur WiFi 2.4GHz pour vos modules 2.4GHz, mais évitez celles qui sont bi-bandes. Aussi, assurez-vous que le connecteur sur l'antenne est le approprié (RP-SMA sur les modules R9 ; SMA sur la plupart des modules ExpressLRS du commerce)

## RC Link Preset (BETAFLIGHT UNIQUEMENT) {#rc-link-preset-betaflight-only}
Pour les contrôleurs de vol basés sur Betaflight, il y a des 'RC Link Presets' disponibles qui configurent le lissage feedforward et les paramètres de lien associés en fonction de votre débit de paquets et de votre cas d'usage.

!!! Warning
    Utiliser aucun lien preset, ou utiliser le incorrect pour votre débit de paquets, peut résulter en du bruit et du jitter indésirable dans le feedforward, ce qui peut affecter le suivi du setpoint et donc les caractéristiques de vol.

Pour installer le 'RC Link Preset' correct, suivez ces étapes dans **Betaflight Configurator** :

1. Sélectionnez l'onglet **Preset**
1. Dans l'onglet preset, sélectionnez **Save Backup** et sauvegardez une sauvegarde dans un endroit sûr avant d'appliquer n'importe quel preset.
1. Cherchez 'ExpressLRS' et sélectionnez le Link Preset qui correspond à votre [Packet Rate](transmitters/lua-howto.md#packet-rate-and-telemetry-ratio). Si aucune correspondance directe n'est disponible, choisissez le preset le plus proche en dessous de votre débit de paquets.

    ![Presets Home](../assets/images/preset_home.png)

1. Lisez à travers les options en sélectionnant la liste déroulante. NOTE : Celles-ci sont toutes optionnelles, si aucune ne s'applique à vos circonstances, il est OK de laisser tout décoché.

1. Sélectionnez 'Pick' pour préparer le preset :

    ![Presets Pick](../assets/images/preset_pick.png)
    
1. Sélectionnez **Save and Reboot** pour appliquer le preset :

    ![Presets Save](../assets/images/preset_save.png)

## Blackbox {#blackbox}

Blackbox est pratique pour évaluer la performance du lien RF pour un vol. Réglez votre BB en mode debug `RC_SMOOTHING_RATE`, qui capturera le taux que Betaflight reçoit de paquets RC du RX.

## Télémétrie {#telemetry}

Le RX transmet un sous-ensemble de la télémétrie qu'il reçoit du contrôleur de vol. Désactiver certains messages ne fonctionne que si le firmware du contrôleur de vol le supporte. Pour Betaflight ceci est possible avec les paramètres CLI telemetry_disabled_* :

```
# Désactiver l'élément de télémétrie Attitude
set telemetry_disabled_pitch = ON
set telemetry_disabled_roll = ON
set telemetry_disabled_heading = ON
# Désactiver l'élément de télémétrie Battery
set telemetry_disabled_voltage = ON
set telemetry_disabled_current = ON
set telemetry_disabled_fuel = ON
# Désactiver l'élément de télémétrie GPS
set telemetry_disabled_altitude = ON
set telemetry_disabled_lat_long = ON
set telemetry_disabled_ground_speed = ON
set telemetry_disabled_heading = ON
# Désactiver l'élément de télémétrie Flight Mode (BF >4.2.9)
set telemetry_disabled_mode = ON 
```

Comme les messages de télémétrie sont envoyés avec une basse priorité, il peut prendre un certain temps pour transmettre les données. Le taux de télémétrie dans le script de paramètres Lua contrôle à quelle fréquence un message de télémétrie devrait être envoyé. Donc un ratio de 1:2 signifie que chaque deuxième message est un message de télémétrie, donc les données de télémétrie sont transférées très vite. Un ratio de 1:64 signifie que seulement un sur 64 messages est un message de télémétrie et donc le transfert arrive beaucoup plus lentement.

Le taux de rafraîchissement impacte aussi la vitesse de transfert. 50 Hz est plus lent comparé à 200 Hz. Donc si vous avez besoin d'un taux de mise à jour de télémétrie rapide, choisissez un taux de rafraîchissement élevé, et un ratio qui favorise les messages de télémétrie p. ex. 200 Hz et 1:16 fonctionne généralement bien. Pour des informations détaillées sur la bande passante de télémétrie à différents taux et ratios, voir [cette page sur la bande passante de télémétrie](../info/telem-bandwidth.md).

Pour finir la configuration de télémétrie, ouvrez la page de télémétrie sur votre émetteur et sélectionnez "Discover new sensors" et attendez que la liste se remplisse. 

!!! hint "Indication : *"
    Notez qu'il y a un signe * pour chaque ligne. Cette étoile indique que ce capteur de télémétrie vient d'être mis à jour.  

!!! hint "Indication : [ ]"
    Si vous voyez une ligne qui ne change pas, et que le nom de la ligne est entre crochets carrés, cela signifie que ce capteur n'a pas été mis à jour depuis un certain temps.

Les premières valeurs (incluant RSSI et link quality) devraient toujours être mises à jour (étoiles flashantes). Si cela n'arrive pas plusieurs fois par seconde, l'émetteur émettra un "telemetry warning". Pour prévenir cet avertissement, utilisez le paramètre TLM_REPORT_INTERVAL_MS.

Devrait ressembler à ceci (et si ce n'est pas le cas il y a quelque chose d'incorrect avec votre configuration) :

<figure markdown>
![Link data update speed](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/link.gif)
</figure>

Les valeurs restantes sont mises à jour à un taux différent (dépendant du taux de rafraîchissement et du ratio de télémétrie). Donc si vous utilisez 50 Hz et 1:64 cela arrivera lentement, et la mise à jour prend plusieurs secondes pour chaque capteur :

<figure markdown>
![Slow update rate](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/slow.gif)
</figure>

Si vous utilisez 200Hz et 1:2 comme ratio Tlm les étoiles ne cligneront même pas parce que la mise à jour arrive si vite :

<figure markdown>
![Taux de mise à jour rapide](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/wiki-from-discord/fast.gif)
</figure>

## MSP {#msp}

Pour configurer Betaflight depuis votre émetteur il est possible d'utiliser les scripts lua Betaflight. Si vous avez des problèmes, assurez-vous d'exécuter la dernière [betaflight nightly lua](https://github.com/betaflight/betaflight-tx-lua-scripts-nightlies/releases). 
Ceci requiert la fonctionnalité de télémétrie activée pour le RX+TX. Si la page de télémétrie de votre radiocommande ne montre pas des mises à jour régulières pour tous les capteurs, le script Lua ne fonctionnera pas.

Pour obtenir une UI réactive, configurez ExpressLRS pour un transfert de données rapide. Utilisez quelque chose comme `200Hz/500Hz` avec un ratio Tlm `1:2` et un débit série d'au moins `400000`. Le téléchargement initial des tables VTX prend un certain temps - mais est mis en cache après cela. 

Si vous obtenez un message "retrying" pendant la sauvegarde des changements, cela signifie que le script Lua n'a pas reçu de réponse assez vite. Mais le changement passe généralement quand même, alors essayez de recharger la page pour vérifier si le changement a été sauvegardé. Avec les paramètres recommandés cela n'arrive pas, mais avec des paramètres plus lents, cela pourrait arriver.

## MAVLINK {#mavlink}

Voir le guide de configuration [MAVLink](../software/mavlink.md) pour plus d'infos.

**Fini. Allez voler !**
