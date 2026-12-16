---
template: main.html
description: Le Nuclear RX — un récepteur DIY 2.4GHz ultra-compact avec montage 20x20.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

## Nuclear RX {#nuclear-rx}
### Aperçu {#overview}

Le Nuclear RX est conçu pour être aussi petit que possible, utilisant le même target logiciel que le DIY Nano RX, et assemblé par JLCPCB. Il utilise la bande 2400MHz et le firmware ExpressLRS.

### Fonctionnalités {#features}
 
- Montage de stack 20x20 avec onglets cassables pour les applications compactes  
- [Antenne SMD](../smd-antenna.md)
- [Mise à jour WiFi](../../software/updating/wifi-updating.md)
- Débit de paquets jusqu'à 500Hz  

<figure markdown>
![nuke rx](../../assets/images/IMG_0665.jpg){ width=50% class="center-img" }
</figure>

À réception de votre Nuclear RX, il sera probablement sous le firmware de la dernière release. Vous devrez probablement le mettre à jour pour qu'il fonctionne avec votre TX. Pour mettre à jour, suivez les étapes dans la page [Mise à jour WiFi](../../software/updating/wifi-updating.md). Alternativement, vous pouvez utiliser le [betaflight passthrough](../../software/updating/betaflight-passthrough.md) devrait fonctionner, mais le jumper de boot doit être ponté pendant l'application d'alimentation au RX.

Pour la construction, utilisez l'un des targets `DIY_2400_RX_ESP8285_SX1280_via_X`. Pour utiliser `via_wifi`, mettez votre RX en mode binding, connectez votre ordinateur au WiFi du RX, et tapez upload.

| LED | Status |
| --- | ------ |
| Clignotement lent | En attente de connexion  |
| Double clignotement rapide | Mode Binding  |
| Clignotement super rapide | Mode mise à jour WiFi  |
| Allumé fixe | Connecté  |

Si pour quelque raison le RX doit être en mode boot, pontez les jumpers comme illustré ici :

<figure markdown>
![boot pads](../../assets/images/Capture.png){ width="50%" class="center-img" }
</figure>

## Nuclear TX {#nuclear-tx}
### Aperçu {#overview_1}

Le Nuclear TX est conçu pour être de la même taille qu'un module FrSky slim et utiliser le même target logiciel que le DIY Slim TX. Il utilise la bande 2400MHz et le firmware ExpressLRS. Il y a aussi un boîtier qui s'ajuste à une baie de module JR pleine taille avec le même PCB.

### Avant le vol {#before-flight}

Si vous avez commandé un Nuclear TX qui n'était pas entièrement assemblé, ces étapes devraient vous aider à le finir.

#### Imprimer un boîtier {#print-a-case}

La dernière version des fichiers STL du Nuclear TX peut être trouvée [ici](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim/stl). Imprimez les pièces dans l'orientation dans l'image et utilisez du support. Le support arborescent dans Cura fonctionne très bien. Gardez à l'esprit que le PLA peut fondre s'il est laissé dans une voiture chaude ou en plein soleil.  

<figure markdown>
![nucleartx case](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/printlayout.png){ width=50% }
</figure>

#### Assembler {#assemble}

Claquez-le ensemble comme vu ci-dessous. Soudez les fils au pin header dans l'ordre dans la photo, puis glissez-le depuis l'extérieur. Le header devrait s'enfoncer avec un peu de force. Ajoutez de la colle à l'intérieur pour l'empêcher de glisser dehors quand vous le retirez de votre radiocommande. Mettez le pigtail SMA dans le trou dans le haut et vissez-le. Utilisez une clé pour assurer que ça ne se desserre pas quand vous vissez votre antenne. Branchez le U.FL dans le module et acheminez-le en dessous, et bouclez-le vers le haut autour du côté.  

<figure markdown>
![nucleartx assembly](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/exploded.jpg){ width=50% }
</figure>

#### Uploader le firmware {#upload-firmware}

Quand vous recevez votre Nuclear TX, il sera probablement sur le firmware de la dernière release. Vous aurez probablement à le mettre à jour pour fonctionner avec le TX que vous avez. Pour mettre à jour, suivez les étapes dans la page [Mise à jour WiFi](../../software/updating/wifi-updating.md). Si votre module d'émission devient un jour brické d'un mauvais upload, connectez-le à un adaptateur série comme illustré ici. **ASSUREZ-VOUS QUE L'ADAPTATEUR EST DÉFINI À 3.3V ; 5V TUERA LE MODULE !** Utilisez des pinces ou de la soudure pour ponter le jumper de boot pendant que vous allumez le module pour le mettre en mode boot. Utilisez le target `DIY_2400_TX_ESP32_SX1280_E28_via_UART`.  

<figure markdown>
![nuclearTX firmware upload](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/TX_SX1280_Super_Slim/img/ftdi.png){ width=50% }
</figure>

!!! note "Note"
    La version des cartes avec l'agencement 6 pads pour la programmation a le TX et le RX nommés à l'envers. L'ordre réel des pins est TX, RX, 3V3, GND, GND.
