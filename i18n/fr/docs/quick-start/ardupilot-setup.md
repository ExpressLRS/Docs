---
template: main.html
description: ExpressLRS peut être utilisé avec ArduPilot ! Ce guide vous couvre avec les bons paramètres ArduPilot.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

## Configuration série ArduPilot {#ardupilot-serial-setup}

Le firmware ArduPilot doit être en 4.1 ou plus pour exécuter le protocole CRSF.
Comme pour tout récepteur basé série, vous devez attacher les pads TX/RX à un UART de votre contrôleur de vol, puis activer Serial RX dans l'UART correspondant dans ArduPilot.
Dans mission planner, vous aurez besoin d'aller dans ```config tab -> parameter tree```
```
SERIALx_PROTOCOL = 23 (RCIN)
RSSI_TYPE = 3 (ReceiverProtocol)
```
Notre débit de paquets est différent du débit de paquets CRSF d'ArduPilot, et ArduPilot continuera de signaler la non-correspondance, mais ils ont récemment une option pour supprimer le signalement. Actuellement ArduPilot fournit un moyen de supprimer cette notification avec le paramètre ci-dessous. (cela n'aura aucun effet sur le lien RC ou le lien de télémétrie.)
```
RC_OPTIONS turn on Bit 9th which is  "Suppress CRSF mode/rate message for ELRS systems".
```
Un autre bit que vous devriez activer sur RC_Options est l'utilisation du débit de 420K baud. Les récepteurs ExpressLRS utilisent un débit de 420K baud pour parler aux contrôleurs de vol.

<figure markdown>
![RC_Options Bitmask](../assets/images/ArduRCOPTIONS.png)
</figure>

Une fois que vous avez défini le paramètre ci-dessus, redémarrez le contrôleur de vol en déconnectant et reconnectant votre batterie et l'USB. ArduPilot devrait automatiquement fonctionner avec ELRS, mais si cela échoue, mettez le 9e bit du paramètre ``RC_PROTOCOL`` à 1 (option CRSF)
 et définissez l'autre paramètre comme ci-dessous:
```
SERIALx_PROTOCOL = 23 (RCIN)
SERIALx_BAUD = 115
RSSI_TYPE = 3 (ReceiverProtocol)
```

## Modes de vol ArduPilot {#ardupilot-flight-modes}
Le canal par défaut des modes de vol d'ArduPilot est le canal 8, mais le canal 8 positions d'ELRS est sur le canal 12 (en mode switch hybrid). Vous aurez besoin de configurer votre radiocommande pour utiliser le canal 12 comme modes de vol et de définir le paramètre ArduPilot :
```
FLTMODE_CH=12
```
si vous utilisez le mode Wide Switch (seulement disponible dans ELRS V2 et au-dessus), vous pouvez utiliser n'importe quel canal pour votre sélection de 8 modes de vol (à l'exception du canal 15 qui est le LQ et du canal 16 qui est le RSSI).
## RSSI et Link Quality d'ArduPilot {#ardupilot-rssi-and-link-quality}
Pour avoir le RSSI et le LQ affichés dans l'OSD (en %) définissez :
```
RSSI_TYPE = 3 (ReceiverProtocol)
```

et allez dans votre onglet OSD, et placez vos éléments RSSI et LQ où vous voulez qu'ils soient.

Si vous ressentez un délai ou du lag dans le contrôle, vérifiez la connexion RX au contrôleur de vol.
Sur certains contrôleurs de vol vous devez utiliser une broche d'entrée entièrement supportée par DMA.

Bon vol ! :airplane:
