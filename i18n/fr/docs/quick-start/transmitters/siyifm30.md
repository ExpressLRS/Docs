---
template: main.html
description: Guide de flashage du module TX SIYI FM30 basé STM32 via STLink.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Attention"
    ExpressLRS 4.x ne supporte plus le matériel basé STM32. Ceci inclut le Happymodel PP, ES915 Tx et Rx, les premiers NamimnoRC Flash et Voyager, le matériel FrSky R9, SIYI et ImmersionRC.

    Les ressources de calcul limitées de la plateforme STM32 et les lacunes de fonctions (WiFi, Bluetooth, Backpacks) ont fait une version inférieure d'ExpressLRS qui nécessitait une charge de maintenance disproportionnée pour l'équipe de développement.

## FM30 {#fm30}

### Flashage via STLink {#flashing-via-stlink}

- Target: `FM30_TX_via_STLINK`

!!! note
    La seule façon de flasher la série FM30 est d'utiliser STLINK. Heureusement, leurs pads sont assez généreux sur le TX et faciles à connecter. Ceci est un processus à sens unique, il n'y a pas de retour au firmware d'usine après le flashage.  

<figure markdown>
![TX sans câblage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-4.JPG)
</figure>

* Le module TX est ouvert en retirant les quatre vis aux coins du boîtier en utilisant un petit tournevis Philips, puis deux vis supplémentaires pour retirer la carte électronique une fois à l'intérieur.
* Connectez des fils à SWDIO, SWCLK, NRST et GND aux points de header montrés en rouge ci-dessus sur le TX. Attachez le 5V au pad VCC, pas au pad 3.3V !
* Connectez l'autre côté à un programmateur STLINK
* Flashez en utilisant le target `FM30_TX_via_STLINK`
* Après la procédure de flashage, il est sûr de laisser le périphérique STLINK connecté pour tester que le firmware est opérationnel, mais débranchez la connexion USB avant d'insérer le module dans votre radiocommande pour le test.
* Assurez-vous que votre radiocommande a le type de module externe défini sur CRSF. Consultez la section générale de dépannage pour d'autres façons de déterminer que votre module est flashé et prêt pour le vol.

### Mise à jour via DFU {#updating-via-dfu}

- Target: `FM30_TX_via_DFU`

Mettre à jour le TX est beaucoup plus facile et peut être fait via DFU sans avoir besoin d'un STLINK.

* Retirez le module de votre radiocommande. ⚠️ NE branchez PAS l'USB pendant que le module est encore dans la radiocommande. Il n'y a pas de protection pour empêcher de connecter l'alimentation de l'USB directement à votre radiocommande.
* Maintenez le bouton marqué "Bind" sur le FM30 TX. Branchez l'USB. Il devrait y avoir un périphérique "ExpressLRS DFU bootloader" dans le Gestionnaire de périphériques Windows. Sinon, les pilotes STM32 DFU peuvent devoir être installés.
* Flashez en utilisant le target `FM30_TX_via_DFU`
* Notez que le processus **signale toujours un échec** mais cela se produit après le flashage, alors vérifiez le message "File downloaded successfully", pas ce qui le suit :
```
Download        [======================== ]  97%        46080 bytes
Download        [=========================] 100%        47340 bytes
Download done.
File downloaded successfully
Invalid DFU suffix signature
A valid DFU suffix will be required in a future dfu-util release!!!
Error during download get_status
*** [upload] Error 74
```

## FR Mini RX comme TX {#fr-mini-rx-as-tx}

Le RX a les mêmes composants RF que le TX, ce qui en fait un candidat possible pour un petit module TX de ~200mW. Le câblage vers la bahée de module JR ne requiert que 3 broches (les broches JR commencent de haut en bas)

Broche module JR | Broche FR Mini | Description
|--|--|--|
| CPPM | None | |
| Heartbeat | None | |
| VMain | VIN | Utilisez la broche VIN sur le pin header (broche du milieu), 3.3-3.4V. Ne connectez pas directement à la tension de la batterie de la radiocommande -- cela brûlera le régulateur 3.3V même à 10mW de sortie. Utilisez soit un converteur boost 3.3V (pour élever la tension depuis la 1S fournie par la radiocommande) soit un converteur buck 3.3V (pour abaisser la tension 2S ou 3S de la radiocommande). L'LDO a une tension de dropout très petite, donc il n'y a pas beaucoup d'avantage à souder directement au pad VDD sur le header de programmation. Attendez-vous à plus de 250mA de consommation en pratique à 100mW. |
| GND | GND | Utilisez soit la broche GND sur le pin header (broche la plus externe) soit le pad GND sur le header de programmation.
| SPORT | TX2 | Utilisez le pad TX2 sur le récepteur et retirez la résistance de pull-up 4.7K. Sans retirer la résistance, le module fonctionnera à-peu-près comme émetteur, mais les mises à jour de firmware via OpenTX échoueront avec NoSync

<figure markdown>
![Câblage FR Mini RX comme TX](../../assets/images/frmini-rx-as-tx-wiring.jpg)
</figure>

### Flashage via STLink {#flashing-via-stlink_1}

- Target: `FM30_RX_MINI_AS_TX_via_STLINK`

!!! note
    La seule façon de flasher le FR Mini est d'utiliser STLINK. Ceci est un processus à sens unique, il n'y a pas de retour au firmware d'usine après le flashage.  
    
La procédure de flashage est similaire au flashage du module TX FM30 listé ci-dessus mais en utilisant ces pads sur le récepteur. Utilisez le target `FM30_RX_MINI_AS_TX_via_STLINK` pour le flashage initial.

<figure markdown>
![Pads FR Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/siyi/jupa/Siyi-12.JPG)
</figure>

### Mise à jour via UART {#updating-via-uart}

- Target: `FM30_RX_MINI_AS_TX_via_UART`

Les mises à jour sont faites à travers l'outil de flashage de firmware intégré d'OpenTX.

* Construisez le firmware en utilisant le Configurator et en sélectionnant le target `FM30_RX_MINI_AS_TX_via_UART`. Le processus de build générera un fichier `firmware.elrs`.
* Copiez ce fichier dans le répertoire `FIRMWARE/` de la radiocommande sur la carte SD.
* Flashez le firmware dans le module en utilisant OpenTX
* Maintenez le bouton MENU/SYS sur la radiocommande pour ouvrir le menu système
* Appuyez sur PAGE pour naviguer vers le navigateur de carte SD
* Faites défiler vers le bas jusqu'au répertoire FIRMWARE, et appuyez sur ENTER
* Trouvez `firmware.elrs` et appuyez longuement sur la touche ENTER pour ouvrir le menu contextuel
* Sélectionnez `Flash Ext. ELRS` depuis le menu

## Dépannage du flashage {#troubleshooting-flashing}

### <span class="custom-heading" data-id="1">Impossible de se connecter au périphérique cible</span> {#unable-to-connect-to-the-target-device}

??? Note "Impossible de se connecter au périphérique cible (cliquez/tapez pour développer)"
    Si le flashage échoue avec "Unable to connect to target device" (pas "No STLINK found !") il est probable que votre clone STLINK n'a pas la ligne RST connectée, mais vous pouvez déclencher la remise à zéro nécessaire manuellement avec un peu plus d'effort. La raison pour laquelle ceci est nécessaire est que SIYI a désactivé le "Software Reset" pour vous protéger du vol de leur binaire de firmware.

    * Vérifiez votre câblage
    * Assurez-vous que la carte TX s'alimente (les LEDs s'allument)
    * Utilisez le [STM32CubeProgrammer](https://www.st.com/content/st_com/en/products/development-tools/software-development-tools/stm32-software-development-tools/stm32-programmers/stm32cubeprog.html) ou la [STLINK GUI](https://www.st.com/en/development-tools/stsw-link004.html) pour connecter, voir l'étape suivante.
    * Avant d'appuyer sur CONNECT. Court-circuitez la ligne RST du TX à GND. Appuyez sur CONNECT et retirez rapidement le fil du pad GND.
    * Si cela fonctionne, la GUI vous dira que la carte est protégée en lecture et doit être désactivée. Faites-le.

### <span class="custom-heading" data-id="2">Erreur d'exécution du chargeur de flash</span> {#flash-loader-run-error}

??? Note "Erreur d'exécution du chargeur de flash (cliquez/tapez pour développer)"
    Avant que le TX et le RX puissent tous deux être flashés en utilisant l'utilitaire `st-flash` utilisé par PlatformIO sur Linux, la puce STM32 doit avoir sa "Readout Protection" (RDP) désactivée, qui a été définie par SIYI en usine pour nous compliquer la vie. L'utilitaire de flashage Windows désactive généralement ceci automatiquement, mais l'utilitaire Linux ne le fait pas. Si vous ne désactivez pas la protection en lecture vous obtiendrez cette erreur cryptique lors du flashage :
    ```
    2021-07-06T21:08:42 ERROR flash_loader.c: flash loader run error
    2021-07-06T21:08:42 ERROR common.c: stlink_flash_loader_run(0x8000000) failed! == -1
    stlink_fwrite_flash() == -1
    ```
    La seule façon que je connaisse pour désactiver le RDP est d'utiliser le STM32CubeProgrammer pour Linux, ou d'utiliser une VM / machine Windows pour utiliser la GUI / CLI ST-LINK.exe pour effacer le RDP.

    <figure markdown>
    ![Étapes STM32CubeProgrammer](../../assets/images/stm32cubesteps.png)
    </figure>

    * Cliquez sur le bouton "Connect" pour vous connecter au périphérique ST-LINK. Vous obtiendrez probablement une erreur popup **Error: Data read failed**. C'est normal. Si cela dit qu'il ne peut pas se connecter ou qu'aucun périphérique n'est présent, vous devrez d'abord régler ça.
    * Cliquez sur le bouton "OB" à gauche.
    * Développez la section "Read Out Protection".
    * Sélectionnez RDP = "AA"
    * Cliquez sur le bouton "Apply" en bas.
    * Vous devriez obtenir un message indiquant "Option bytes successfully programmed". Si c'est le cas, vous êtes bon. Cliquez sur "Disconnect" en haut et flashez depuis PlatformIO maintenant. Vous pouvez aussi flasher directement depuis cette GUI si vous avez les binaires et connaissez leurs adresses cibles.

<script src="../../../assets/javascripts/admonition-enhancement.js"></script>
