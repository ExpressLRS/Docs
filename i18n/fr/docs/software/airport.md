---
template: main.html
description: ExpressLRS peut être configuré comme un lien de données série transparent bi-directionnel, via les airs.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTE"
    Avec l'ajout du support [MAVLink](mavlink.md) dans ELRS 3.5, il n'est plus recommandé d'utiliser Airport pour la télémétrie MAVLink. Veuillez voir la page [MAVLink](mavlink.md) pour plus d'infos.
	
## Description {#description}

AirPort fournit une option de firmware qui vous permet de transformer une paire émetteur et récepteur ExpressLRS régulière en un lien de données série transparent bi-directionnel, via les airs.
Un module TX peut se connecter via USB à un laptop, et les modules RX (ou ceux flashés utilisant RX-as-TX) peuvent se connecter à un UART libre sur votre appareil, comme d'habitude. Ceci permet un lien de données série sans fil entre TX et RX, comme s'ils étaient connectés directement via série. Notez qu'à cause de la taille de paquet et des paramètres de modulation LoRa sensibles utilisés par ELRS, le [débit de données](#data-rate-vs-baud-rate) est relativement lent. Aussi, comme le protocole n'a aucune connaissance des données étant transportées, il n'y a pas d'ACK ou de retransmission ce qui peut résulter en des paquets perdus.

!!! warning AVERTISSEMENT
    L'option AirPort remplace complètement le lien RC, et le repurpose en tant que lien de données. Si vous avez l'intention de retenir le contrôle RC via ELRS, vous aurez besoin de faire tourner 2x TXs et 2x RXs au sol et dans les airs, respectivement. Une paire TX+RX envoie vos données de lien RC normales, tout comme ça fait maintenant, et l'autre paire TX+RX envoie les données série.

## Matériel requis {#required-hardware}

<figure markdown>
![Airport Hardware](../assets/images/airport-hardware.png)
<figcaption>Airport Hardware</figcaption>
</figure>

* **Module TX ExpressLRS** : Un module TX externe dédié est requis pour le lien de données. Le TX devrait idéalement avoir un port USB externe pour faciliter son attachement à un ordinateur (en supposant qu'un ordinateur est le point d'aboutissement désiré pour le lien de données). Il est aussi favorable d'utiliser un module avec un écran et un bouton 5-way, ce qui rend la sélection du débit de paquets et de la puissance plus facile. Le TX devrait utiliser un microcontrôleur basé ESP (pour l'accès au WebUI).
* **RX ExpressLRS** : Tout récepteur ExpressLRS basé ESP est compatible avec AirPort (techniquement les récepteurs basés STM peuvent aussi fonctionner, mais ça sera plus dur à configurer et donc n'est pas couvert dans ce guide). Les récepteurs avec une sortie de puissance de télémétrie plus haute (c.-à-d. 100mW de puissance de télémétrie) fourniront de meilleurs résultats.

!!! tip "Bande de fréquence" 
      Si vous planifiez utiliser deux liens ELRS côte à côte sur l'aéronef (un pour RC et un pour la télémétrie), il est FORTEMENT recommandé d'utiliser des fréquences différentes pour chaque lien. Par exemple, vous verrez de bons résultats avec RC sur 2.4GHz et AirPort sur 900MHz. La portée sera sévèrement réduite si RC et AirPort sont sur la même bande de fréquence.

## Débit de données versus débit baud {#data-rate-vs-baud-rate}

AirPort utilise un buffer de 64 octets pour mettre en file les octets qu'il reçoit du FC ou GCS, avant de les envoyer via les airs. Si le buffer déborde, les 64 octets entiers sont jetés. Pour cette raison, il est TRÈS important de sélectionner un débit baud série qui limite le flux d'octets série pour correspondre au débit de données maximum over-the-air (OTA).

Le débit de données OTA est déterminé par le débit de paquets sélectionné. Un débit de paquets plus rapide résultera en un débit de données plus haut aux dépens de la portée. Le tableau ci-dessous montre le débit baud que vous devriez utiliser quand vous configurez la fonctionnalité AirPort.

| Débit de paquets | Débit de données OTA maximum (octets/s) | Débit baud à sélectionner |
|---|---|---|
| 25Hz | 62 | 600 |
| 50Hz | 125 | 1200 |
| 100Hz | 250 | 2400 |
| 100Hz Full Res | 500 | 4800 |
| 150Hz | 375 | 2400 |
| 200Hz | 500 | 4800 |
| 200Hz Full Res | 1000 | 9600 |
| 250Hz | 625 | 4800 |
| 333Hz Full Res | 1665 | 14400 or 9600 |
| 500Hz | 1250 | 9600 |
| 1000Hz | 2500 | 19200 |
| 333Hz Full Res | 1665 | 14400 ou 9600 |

Une bonne baseline est :

  * 100Hz Full Res à 4800 baud pour 868/915MHz
  * 333Hz Full Res à 14400 ou 9600 baud pour 2.4GHz

## Configuration d'AirPort {#configuring-airport}

!!! warning AVERTISSEMENT
    Une fois qu'AirPort est activé, il n'y aura aucun moyen d'accéder aux paramètres RX depuis le script LUA. Avant d'activer l'option AirPort, il est recommandé que vous binadiez le TX et le RX normalement, et (en utilisant le LUA) définissiez la sortie de puissance de télémétrie RX au maximum. Si vous avez déjà AirPort activé, et avez besoin de changer la puissance RX, vous aurez besoin de désactiver la case AirPort en faisant l'inverse des étapes ci-dessous, changer la puissance en utilisant LUA, puis réactiver AirPort.

!!! warning "Binding Phrases"
    Utilisez une binding phrase qui est différente de ce que vous utilisez pour votre lien RC si vous avez l'intention de faire tourner RC + AirPort côte à côte d'UNE MANIÈRE QUELCONQUE.


=== "TX Modules"

      1. Flashez le module TX avec la dernière version de release ELRS (AirPort est disponible depuis `v3.3.0`). 

      2. Activez WiFi sur le module TX. Ceci peut être activé en insérant le TX dans une radiocommande, et dans le script LUA sélectionnez `WiFi Connectivity` -> `Enable WiFi`. WiFi peut aussi être activé via l'écran + 5-way si votre TX en a un (tout en étant alimenté via USB).

      3. En utilisant un ordinateur ou un appareil mobile, connectez-vous au WiFi TX en utilisant votre méthode préférée (hotspot ou WiFi domicile).

      4. Ouvrez le WebUI (`10.0.0.1` pour hotspot, ou `http://elrs_tx.local` pour WiFi domicile) dans un navigateur.

      5. Dans le WebUI ELRS, cochez la case `Use as AirPort Serial device`.

      6. Dans le champ `AirPort UART baud`, entrez votre débit baud désiré. IMPORTANT : Faites attention de près à la section "Data rate vs Baud rate" ci-dessus quand vous choisissez votre baud. Un bon défaut est `9600` baud pour 2.4GHz et `4800`` baud pour 868/900MHz.

      7. Click `SAVE & REBOOT`.

=== "RXes"

      1. Flashez le RX avec la dernière version de release ELRS (AirPort est disponible depuis `v3.3.0`). 

      2. Activez WiFi sur le RX. Ceci peut être activé en allumant le RX avec aucun TX allumé et en attendant le timeout WiFi.

      3. En utilisant un ordinateur ou un appareil mobile, connectez-vous au WiFi RX en utilisant votre méthode préférée (hotspot ou WiFi domicile).

      4. Ouvrez le WebUI (`10.0.0.1` pour hotspot, ou `http://elrs_rx.local` pour WiFi domicile) dans un navigateur.

      5. Dans le WebUI ELRS, cochez la case `Use as AirPort Serial device`.

      6. Dans le champ `UART baud`, entrez votre débit baud désiré. IMPORTANT : Faites attention de près à la section "Data rate vs Baud rate" ci-dessus quand vous choisissez votre baud. Un bon défaut est `9600` baud pour 2.4GHz et `4800`` baud pour 868/900MHz.

      7. Click `SAVE & REBOOT`.

### (Optionnel) Vérifications de fonctionnement pré-installation {#optional-pre-installation-operation-checks}

Une fois que vous avez activé le paramètre AirPort sur les deux TX et RX, ils devraient être prêts à envoyer des données série bi-directionnelles. Si vous avez un FTDI (adaptateur USB vers série) à portée de main, vous pouvez confirmer que le lien fonctionne comme attendu avant de l'installer dans un aéronef.

1. En utilisant un câble USB approprié, connectez votre module TX à un ordinateur.
2. Ouvrez un client terminal série, tel que PuTTY, et connectez-vous au port COM pour votre module TX en utilisant le débit baud que vous avez choisi dans la section ci-dessus.
3. Connectez votre FTDI à votre ordinateur, et connectez le RX au FTDI
4. Ouvrez une seconde instance de PuTTY, et connectez-vous au port COM pour votre FTDI en utilisant le débit baud que vous avez choisi dans la section ci-dessus.
5. Tapez des caractères dans chaque fenêtre PuTTY, et confirmez que vous pouvez les voir sur la session terminal opposée (c.-à-d. taper dans le PuTTY TX devrait résulter en les mêmes caractères apparaissant dans la fenêtre PuTTY RX). Si vous voyez des comms, tout fonctionne.

## Installation {#installation}

Connectez le RX à un UART de rechange sur votre contrôleur de vol, comme d'habitude :

<figure markdown>
![AirPort Receiver Wiring](../assets/images/betaFPVrx2400.png)
<figcaption>Example AirPort Receiver Wiring</figcaption>
</figure>

En utilisant l'outil Configurator approprié pour votre firmware FC, configurez votre UART sélectionné avec votre protocole de télémétrie désiré. Par exemple, si vous utilisez AirPort pour MAVLink dans ArduPilot, vous définiriez :

* `SERIALN_BAUD` au baud que vous avez entré dans la section ci-dessus,
* `SERIALN_OPTIONS` to `0`,
* `SERIALN_PROTOCOL` à `1` ou `2` (pour MAVLink v1 ou MAVLink v2).

Connectez le TX à un ordinateur via USB, ouvrez le programme que vous avez l'intention de visualiser la télémétrie dans, puis connectez-vous au port COM pour votre module TX au baud que vous avez entré ci-dessus. Par exemple, si vous utilisez AirPort pour MAVLink dans ArduPilot, vous ouvririez Mission Planner / QGC etc. et sélectionneriez le port COM TX, entreriez le baud, puis cliqueriez Connect.
