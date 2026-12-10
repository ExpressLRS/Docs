---
template: main.html
description: Recevoir des données de canaux depuis des sources externes.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Aperçu {#overview}

Le backpack TX ExpressLRS a la capacité de recevoir des données de canaux depuis des sources/backpacks externes p. ex. le backpack HDZero VRX.
Ces données de canaux peuvent être renvoyées à EdgeTX comme des entrées trainer, qui peuvent ensuite être mixées dans des canaux de sortie ou peuvent être configurées
pour écraser directement des canaux avant qu'ils ne soient envoyés à un récepteur.

## Exigences {#requirements}

- ExpressLRS V4 (minimum)
- TX Backpack 1.5.2 ou plus tardif
- EdgeTX 2.11 ou plus tardif

## Configuration de la radiocommande {#handset-setup}

Dans le script Lua ExpressLRS, allez sélectionner l'entrée de menu "> Backpack"

![Entrée de menu Backpack](../assets/screenshots/backpack-menu.png)

Assurez-vous que le Backpack est allumé

![Backpack activé](../assets/screenshots/backpack-on.png)


Faites défiler jusqu'à "HT Enable" et définissez ceci à "On"

![HT Enable](../assets/screenshots/ht-enable.png)

### Sortie de canal directe {#direct-channel-output}

Comme mentionné ci-dessus ExpressLRS peut écraser directement les canaux étant envoyés au récepteur.
Pour atteindre ceci, définissez "HT Start Channel" à une valeur de "Aux1" à "Aux10".

![HT Start Aux6](../assets/screenshots/ht-aux6.png)

Par exemple si vous choisissez AUX6 alors les écrasements de canaux seront les canaux 10 vers le haut, dépendamment
du nombre de canaux envoyés via le backpack. Les lunettes HDZero sortent 3 canaux pour un head tracker Pan/Tilt/Roll
de head tracker alors si "Aux6" est sélectionné pour le "HT Start Channel", les canaux 10, 11 et 12 seront écrasés quand
envoyés au récepteur.

!!! note "NOTE"
    Il est important de se souvenir que vous devez aussi sélectionner un débit de paquets et un mode de switch qui enverra effectivement tous les
    canaux dont vous avez besoin au récepteur. p. ex. si vous sélectionnez "Aux6" alors vous aurez besoin d'utiliser soit 12ch soit 16/2
    channel modes.

### Entrée Trainer EdgeTX {#edgetx-trainer-input}

Pour passer les informations de canaux depuis le backpack à EdgeTX comme données de port trainer, définissez "HT Start Channel" à
"EdgeTX" comme dans la capture d'écran ci-dessous.

![HT Start EdgeTX](../assets/screenshots/ht-edgetx.png)

Pour rendre les données de canaux trainer disponibles à EdgeTX pour utilisation dans les mixes allez à "Model Setup" et sélectionnez "Trainer" et définissez
le Mode à "Master/CRSF".

![Trainer](../assets/screenshots/trainer.png)
![Master CRSF](../assets/screenshots/master-crsf.png)

Une fois ceci fait vous pouvez aller à l'onglet Mixes et définir la source comme une entrée trainer telle que TR1, TR2 etc.

![Mixes](../assets/screenshots/mixes.png)

Avec tout ceci configuré, le canal 1 arrivant à travers le backpack devrait être mappé au canal 10 sur le récepteur.

!!! note "NOTE"
    Encore, il est important de se souvenir que vous devez aussi sélectionner un débit de paquets et un mode de switch qui enverra effectivement
    tous les canaux dont vous avez besoin au récepteur. p. ex. si vous mappez TR1 au canal, TR2 au canal 11 etc., alors vous
    aurez besoin d'utiliser soit les modes de canaux 12ch soit 16/2.

## Utilisation exemple {#example-usage}

### Head-tracking des lunettes HDZero {#hdzero-goggle-head-tracking}

Ceci s'applique aux lunettes HDZero, HDZero Goggle 2 et HDZero BoxPro+ (pas le BoxPro car il n'a pas le backpack)

- Assurez-vous que le backpack des lunettes est mis à jour avec la dernière version du firmware backpack HDZero VRX
  ![Backpack On](../assets/screenshots/hdzero-backpack-version.png)
- Dans le système de menu des lunettes, allez à la section "ELRS" et assurez-vous que le Backpack est "On"
  ![Mixes](../assets/screenshots/hdzero-backpack-on.png)
- Dans le menu "Head Tracker" assurez-vous que "Tracking" est défini à "On"
  ![Mixes](../assets/screenshots/hdzero-headtracker-on.png)

Ceci devrait être tout ce qui est requis pour obtenir le head-tracking avec les lunettes HDZero.

### Pédale Boost {#boost-pedal}

Une pédale sans fil facile à construire qui peut envoyer un simple canal high/low à travers le backpack ExpressLRS.
Ceci est utilisé pour les fonctionnalités de course RPM BOOST de Street League et Underground Drone League, ou un déclencheur d'armes de combat Velocidrone
Déclencheur d'armes de combat.

Pour plus de détails, voir le PR backpack https://github.com/ExpressLRS/Backpack/pull/201.
