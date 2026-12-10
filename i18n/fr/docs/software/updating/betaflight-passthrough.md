---
template: main.html
description: Mise à jour des récepteurs ExpressLRS via passthrough série Betaflight.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Instructions générales {#general-instructions}

Une fois que vous avez Flashé ELRS sur vos récepteurs ils peuvent être mis à jour commodément en utilisant la fonctionnalité passthrough de Betaflight (et FW de FC similaire). Ceci est un processus relativement simple.
  
1. Ouvrez VS Code ou le configurateur et préparez-vous à compiler et uploader.  
2. Branchez votre FC à votre ordinateur, mais ne vous connectez PAS au configurateur betaflight.  
3. Sélectionnez `env:YOUR_RX_via_Betaflight_Passthrough` et appuyez sur upload.  
4. C'est tout !

## Instructions spécifiques ESP {#esp-specific-instructions}

Depuis 1.0.0, les récepteurs ESP peuvent être mis à jour via passthrough sans utiliser le boot button tant que le firmware n'est pas corrompu. Si vous n'arrivez pas à le faire fonctionner, votre firmware pourrait être corrompu, dans quel cas vous aurez besoin de temporairement désactiver la fonctionnalité de télémétrie dans betaflight. Si ça ne fonctionne toujours pas, le bootloader pourrait être mangé et les étapes suivantes devraient fonctionner.

1. Ouvrez VS Code ou le configurateur et préparez-vous à compiler et uploader.  
2. Branchez votre FC à votre ordinateur, mais ne vous connectez PAS au configurateur betaflight et n'alimentez PAS le RX. Si votre RX est alimenté depuis l'USB, déssoudez le fil d'alimentation afin que vous puissiez le manuellement alimenter indépendamment du contrôleur de vol.  
3. Maintenez le boot button du RX ou pontifiez le boot jumper.  
4. Sélectionnez `env:YOUR_RX_via_Betaflight_Passthrough` et appuyez sur upload.  
5. Attendez que la ligne de commande montre `.....-----`.  
6. Branchez une batterie ou autrement allumez le RX.

## Dépannage {#troubleshooting}

- Si ça échoue à flasher (peut afficher un message de succès mais a des erreurs qui apparaissent au-dessus de la sortie de succès finale), vérifiez si ça flash le COM correct. Parfois un adaptateur ethernet sur votre carte mère va peupler un port COM, ce qui va confondre le script et ça va tenter de flasher à ce COM. 
   
      - La solution qui pourrait fonctionner serait d'éditer manuellement les fichiers `UARTUpload.py` et `BetaflightinitPassthrough.py` dans `src/python`.
      - Une autre solution possible pourrait être [changer le COM à un numéro plus élevé](http://www.co2meters.com/Documentation/AppNotes/AN134-Change-COM-Ports.pdf) pour les COM inutiles 

- Parfois le boot jumper ou bouton doit être utilisé pendant l'allumage du récepteur.

## Instructions ArduPilot (contribution communautaire, non testé) {#ardupilot-instructions-community-contribution-untested}

- Connectez l'autopilote à un PC en utilisant un câble USB et connectez avec une Ground Station (c.-à-d. Mission Planner, QGC, etc).
- Définissez `SERIAL_PASSTIMO` à une longueur de temps (en secondes) qui vous donne assez de temps pour vous connecter avec le logiciel de configuration du capteur. 30 à 60 secondes est un bon choix
- Définissez `SERIAL_PASS2` au numéro du port série connecté au capteur. C.-à-d. “2” si le capteur est connecté à Telem2/Serial2.
- Assurez-vous de définir le débit baud de chaque port de façon appropriée en utilisant le paramètre `SERIALx_BAUD`. Les débits pourraient être différents pour chaque port. ArduPilot fera le buffering.
- Appuyez sur le bouton “Disconnect” sur la ground station mais laissez le câble USB du PC à l'autopilote connecté.
- Ouvrez le logiciel de configuration du capteur et connectez-vous au port COM de l'autopilote. Si tout se passe bien le logiciel de configuration devrait fonctionner comme quand le PC est directement connecté au capteur
- Si la configuration échoue à se connecter il y a quelques choses à essayer :
- Certain logiciels de configuration ne permettront pas de se connecter au port COM de l'autopilote par défaut mais pourraient avoir une option pour afficher tous les ports COM disponibles
- Si aucun message série n'est reçu du PC le timeout expirera et SERIAL_PASS2 reviendra à -1

   Vous pouvez aussi vous référer aux [docs officielles ArduPilot](https://ardupilot.org/plane/docs/common-serial-passthrough.html) pour le passthrough série.
