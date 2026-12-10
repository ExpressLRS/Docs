---
template: main.html
description: Préparez votre radiocommande pour ExpressLRS avec ce guide de configuration.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Modules ExpressLRS externes {#external-expresslrs-modules}

Insérez ou attachez votre module d'émission ExpressLRS externe dans la bahée de module de votre radio, en vous assurant qu'aucune broche n'est tordue ou manquante. Les modules ExpressLRS externes requièrent trois (3) broches pour fonctionner : VCC/VBAT, GND et S.Port/Data/Signal.

<figure markdown>
![Pinout ExternalRF Micro](../../assets/images/pinout-extmicro.jpg)
<figcaption>Pinout de la bahée externe Micro</figcaption>
</figure>

<figure markdown>
![Pinout ExternalRF Nano](../../assets/images/pinout-extnano.jpg)
<figcaption>Pinout de la bahée externe Nano</figcaption>
</figure>

## Modules ExpressLRS internes {#internal-expresslrs-modules}

Assurez-vous d'avoir bien un module ExpressLRS interne sur votre radio flambant neuve. Les radiocommandes suivantes existent en variantes ELRS (ExpressLRS) ou 4-en-1 ; certaines avec une troisième (CC2500). Seule la variante ELRS fonctionne avec ExpressLRS. Les autres ne fonctionneront pas car elles ont un matériel différent incompatible avec ExpressLRS.

- RadioMaster TX16S Mark II (ELRS, 4-en-1 CC2500) - La variante ExpressLRS aura un sticker ELRS sur la boîte.
- RadioMaster TX12 Mark II (ELRS, 4-en-1, CC2500) - La variante ExpressLRS aura un sticker ELRS sur la boîte et un sticker ELRS bleu dans la bahée de module JR.
- RadioMaster Zorro (ELRS, 4-en-1, CC2500) - La variante ExpressLRS aura un sticker ELRS sur la boîte.
- RadioMaster Boxer (ELRS, 4-en-1, CC2500) - La variante ExpressLRS aura un sticker ELRS sur la boîte et un sticker ELRS bleu à l'intérieur de la bahée de batterie.
- RadioMaster Pocket (ELRS, CC2500) - La variante ExpressLRS aura un sticker ELRS sur la boîte et un sticker ELRS bleu à l'intérieur de la radio.
- RadioMaster MT12 (ELRS, 4-en-1) - La variante ExpressLRS aura un sticker ELRS sur la boîte et un sticker ELRS bleu dans la bahée de batterie.
- Jumper T-Lite V2 (ELRS, 4-en-1, CC2500) 
- Jumper T-Pro V1/V2 (ELRS, 4-en-1)
- BetaFPV Lite Radio 3 Pro (ELRS, CC2500) - Un sticker avec le code-barres au bas de la boîte devrait vous indiquer si c'est une variante ELRS ou la variante CC2500.

<figure markdown>
![Marquage ELRS interne](../../assets/images/ELRS-variant-Box.jpg)
<figcaption>Exemple de sticker sur radiocommande RadioMaster</figcaption>
</figure>

FlySky offre aussi maintenant des radiocommandes avec un module interne compatible ExpressLRS comme le PA01. Les premiers lots de la radio viennent avec le firmware AFHDS3 et peuvent être convertis en ExpressLRS via l'[outil en ligne](https://firmwareswitcher.flyskytech.com/en) de FlySky sous l'onglet RF Firmware ou simplement en flashant via le ExpressLRS Configurator ou le Webflasher.

## Système d'exploitation de la radio {#radio-operating-system}

ExpressLRS **requiert** CRSFShot ou Mixer Sync pour assurer le support complet des débits de paquets élevés. Vous devriez avoir [OpenTX 2.3.12](https://www.open-tx.org/2021/06/14/opentx-2.3.12) ou plus récent, ou [EdgeTX 2.4.0](https://github.com/EdgeTX/edgetx/releases/tag/v2.4.0) ou plus récent ; Ces versions ont le support complet CRSFShot/Mixer Sync.

!!! note "Mise à jour EdgeTX 3.0"
    EdgeTX 3.0 apportera des changements dans la façon dont les radios à écran couleur sont naviguées. Veuillez vous référer au manuel utilisateur d'EdgeTX pour ces changements.

Pour déterminer la version de votre système d'exploitation de radio, chargez la page Version depuis le menu Système de votre radio :

1. Appuyez sur la touche ++"SYS"++.
    - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
    - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
2. Appuyez sur la touche ++"PAGE"++ jusqu'à atteindre la page Version.

<figure markdown>
![System Key](../../assets/images/SystemKey.jpg)
<figcaption>Touche Système ; appui court pour accéder au menu Système</figcaption>
</figure>

<figure markdown>
![Menu Key](../../assets/images/MenuKey.jpg)
<figcaption>Touche Menu ; appui long pour accéder au menu Système</figcaption>
</figure>

Si vous avez une version plus ancienne, veuillez d'abord mettre à jour le système d'exploitation de votre radio au moins aux versions mentionnées. Veuillez consulter votre procédure de mise à jour du système d'exploitation de la radio si vous ne savez pas comment faire.

ExpressLRS recommande vivement [EdgeTX](https://github.com/EdgeTX/edgetx/releases) pour la meilleure expérience et compatibilité. EdgeTX a introduit des options dont bénéficieront les radiocommandes anciennes et nouvelles, comme le mode d'échantillonnage One Bit (principalement pour les anciennes radios FrSky comme la X9D et la QX7) et les Méga Bauds (débits baud supérieurs à 400K).

??? Tip "Procédure de mise à jour EdgeTX la plus simple (cliquez/tapez pour développer)"
    1. Visit http://buddy.edgetx.org/.
    2. Sélectionnez la version EdgeTX et le modèle de radio que vous voulez mettre à jour depuis la colonne de gauche.
    3. Cliquez sur le bouton ++"Download .bin"++ au bas de la page.
    4. Enregistrez le fichier firmware dans la carte SD de votre radio, dans le dossier `Firmware`.
    5. Redémarrez la radio en mode DFU/Bootloader.
        - Commencez par éteindre votre radio.
        - Appuyez et maintenez les deux interrupteurs Trim horizontaux puis appuyez sur le bouton Power. L'écran devrait s'allumer. Relâchez les boutons.
        - Certaines radios ont une procédure différente, comme la BetaFPV Lite Radio 3 Pro. Consultez le manuel pour les étapes permettant de l'obtenir dans ce mode DFU/Bootloader.
    6. Sélectionnez `Write Firmware`.
    7. Naviguez jusqu'au fichier firmware EdgeTX que vous venez de télécharger.
    8. Suivez les invites à l'écran.
    9. Une fois l'écriture terminée, redémarrez la radio.
    10. Vérifiez la page Version de la radio pour vérifier que vous avez la version dont vous avez besoin.

Consultez [cette page](https://manual.edgetx.org/installing-and-updating-edgetx) pour les instructions d'installation d'EdgeTX si vous venez d'OpenTX ou mettez à jour depuis une version EdgeTX antérieure.

## Paramètres de la radio {#radio-settings}

### Débit baud série {#serial-baud-rate}

Le débit baud est la vitesse à laquelle (dans ce cas) le module d'émission et la radiocommande communiquent. Il est mesuré en bits par seconde. Les débits baud communs incluent 115200bps (parfois affiché comme 115K) et 400000bps (parfois affiché comme 400K).

Un débit baud plus rapide ou plus élevé signifie que le module et la radio peuvent communiquer beaucoup plus vite, abaissant davantage la latence de bout en bout du système. Cependant, toutes les radiocommandes ou modules d'émission ne sont pas capables de débits baud plus élevés car cela dépend fortement du matériel.

Selon le firmware qui fonctionne sur votre radiocommande, vous pouvez changer le paramètre de débit baud pour mieux convenir à votre configuration. 

Pour accéder au paramètre de débit baud sur votre radio :

=== "EdgeTX, Internal Module"

    1. Appuyez sur la touche ++"SYS"++. 
        - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
        - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
    2. Appuyez sur la touche ++"PAGE"++ jusqu'à arriver à la page Hardware.
    3. Faites défiler vers le bas jusqu'à atteindre le paramètre `Baudrate`.
    4. Appuyez sur la touche ++enter++.
    5. Utilisez la molette de défilement pour changer et sélectionner le `Baudrate` que vous voulez utiliser.
    6. Appuyez une fois sur la touche ++enter++ pour appliquer les changements.
    7. Redémarrez la radio (éteignez-la, puis rallumez-la).

    <figure markdown>
    ![Baudrate](../../assets/images/txprep-clr-hardware.jpg)
    <figcaption>Paramètre Baudrate sur EdgeTX pour les modules ExpressLRS internes</figcaption>
    </figure>

=== "EdgeTX, External Module"

    1. Appuyez sur la touche ++"MDL"++. 
        - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer brièvement sur la touche ++context-menu++ pour accéder au menu Modèle.
        - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Modèle.
    2. Appuyez sur la touche ++"PAGE"++ jusqu'à arriver à la page Model Setup. Sur les radios à écran couleur, ceci ne devrait pas être nécessaire.
    3. Faites défiler vers le bas jusqu'à atteindre les paramètres External RF.
    4. Sélectionnez le paramètre `Baudrate`.
    5. Appuyez sur la touche ++enter++.
    6. Utilisez la molette de défilement pour changer et sélectionner le `Baudrate` que vous voulez utiliser.
    7. Appuyez une fois sur la touche ++enter++ pour appliquer les changements.
    8. Redémarrez la radio (éteignez-la, puis rallumez-la).

    <figure markdown>
    ![ExternalRF Color](../../assets/images/txprep-clr-externalRF.jpg)
    <figcaption>Paramètre Baudrate sur EdgeTX pour les modules ExpressLRS externes</figcaption>
    </figure>

=== "OpenTX"

    1. Appuyez sur la touche ++"SYS"++. 
        - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
        - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
    2. Appuyez sur la touche ++"PAGE"++ jusqu'à arriver à la page Hardware.
    3. Faites défiler vers le bas jusqu'à atteindre le paramètre `Baudrate`.
        - Si vous ne voyez pas ce paramètre, cela signifie que votre radio ne supporte pas le changement de débit baud dans ce firmware et est verrouillée à 400000.
    4. Appuyez sur la touche ++enter++.
    5. Utilisez la molette de défilement pour changer et sélectionner le `Baudrate` que vous voulez utiliser.
    6. Appuyez une fois sur la touche ++enter++ pour appliquer les changements.
    7. Redémarrez la radio (éteignez-la, puis rallumez-la).

    <figure markdown>
    ![Baud Rate](https://fpvfrenzy.com/wp-content/uploads/2017/11/baud-rate.jpg)
    <figcaption>Paramètre Baudrate sur les radios plus anciennes</figcaption>
    </figure>

<hr />

#### Débits baud recommandés {#recommended-baud-rates}

Le débit baud minimal requis dépend du débit de paquets le plus élevé que vous avez l'intention de faire fonctionner. Le débit baud devrait être défini sur :

- 400K (400000bps) : pour les débits de paquets de 250Hz et moins. Ce paramètre devrait fonctionner sur la plupart des radios et modules TX.
- 921k (921000bps) : pour les débits de paquets de 500Hz et moins.
- 1.87M (1870000bps) : pour les débits de paquets F1000 et moins.

Cependant, il y a quelques exceptions :

- La FrSky Taranis QX7 ACCST, Horus X12S et Horus X10S ne peuvent pas faire fonctionner de façon fiable le débit baud 400K sans le [Crossfire Mod](https://blog.seidel-philipp.de/fixed-inverter-mod-for-tbs-crossfire-and-frsky-qx7/).

- La FrSky Taranis X9D s'est révélée capricieuse même avec le débit baud par défaut de 400K et bénéficiera du paramètre de mode d'échantillonnage One Bit et d'un mod matériel. Consultez [le dépannage du X9D](../../hardware/x9d-troubleshooting.md) pour plus de détails.

Sur d'autres radios, vous pouvez définir le débit baud au-dessus de 400K mais cela dépendra fortement du module TX que vous utiliserez avec.

#### Débits baud utilisables max {#max-usable-baud-rates}

| Module TX interne | Débit baud max | Notes |
| ---- | ---- | ---- |
| RadioMaster TX16S | 5.25M | |
| RadioMaster Zorro | 5.25M | |
| RadioMaster Boxer | 5.25M | |
| RadioMaster Pocket | 5.25M | |
| RadioMaster MT12 | 5.25M | |
| RadioMaster TX12 | 5.25M | |
| RadioMaster GX12 | 5.25M | Externe à 1.87M |
| RadioMaster TX15 | 5.25M | |
| RadioMaster TX16MK3 | 5.25M | |
| Jumper T-Lite V2 | 1.87M | Limité par la radiocommande |
| Jumper T-Pro | 1.87M | Limité par la radiocommande |
| Jumper T20 | 1.87M | Limité par la radiocommande |
| Jumper T14 | 5.25M | |
| Jumper T15/Pro | 5.25M | |
| Jumper T12 Max | 5.25M | |
| BetaFPV Lite Radio 3 Pro | 1.87M | Limité par la radiocommande |
| HelloRadio V16/R | 5.25M | |
| HelloRadio V14 | 5.25M | |
| HelloRadio V12 | 5.25M | |
| FlySky PA01 | 5.25M | |

| Module TX externe | Débit baud max | Notes |
| ---- | ---- | ---- |
| Happymodel ES24TX (inc. slim, nano, etc) | 3.75M | |
| Happymodel ES24TX Pro/Slim Pro | 3.75M | |
| Happymodel ES900TX | 3.75M | |
| BetaFPV Micro & Nano (V1 & V2) | 3.75M| |
| BetaFPV SuperG | 3.75M | |
| RadioMaster Ranger (Micro & Nano included) | 3.75M | |
| RadioMaster Bandit (Micro & Nano included) | 3.75M | |
| RadioMaster Nomad | 3.75M | |
| Axisflying Thor | 3.75M | |
| EMAX Aeris OLED & Nano | 3.75M | |
| GEPRC LinkFlow | 3.75M | |
| BAYCK Dual-Band Gemini Micro & Nano | 3.75M | |
| BAYCK Dual-Band Nano | 3.75M | |
| Runcam Sirius | 3.75M | |
| NamimnoRC Flash/Voyager OLED | 3.75M | |
| Vantac Lite | 1.87M | |
| Jumper Aion Nano | 1.87M | |
| iFlight Command 8 | 3.75M | câblé comme module externe |
| HGLRC Hermes | 3.75M | |
| HGLRC T ONE OLED | 3.75M | |
| Happymodel ES915/868TX | 1.87M | Basé STM ; N'est plus supporté à partir d'ELRS 4.0 |
| NamimnoRC Flash/Voyager (sans OLED) | 3.75M | Basé STM ; N'est plus supporté à partir d'ELRS 4.0 |
| FrSky R9M/R9M Lite/R9M Lite Pro | 1.87M | Basé STM ; N'est plus supporté à partir d'ELRS 4.0 |
| FrSky R9M 2018 (non-ACCESS) | 115K | [Mod résistance](../../hardware/inverter-mod.md) pour 400K ; <br />Basé STM ; N'est plus supporté à partir d'ELRS 4.0 |
| QuadKopters JR & Slim | 3.75M | Basé STM ; N'est plus supporté à partir d'ELRS 4.0 |
| SIYI FM30 | 1.87M | Basé STM ; N'est plus supporté à partir d'ELRS 4.0 |
| ImmersionRC GHOST | 1.87M | Basé STM ; N'est plus supporté à partir d'ELRS 4.0 |

!!! note "Note"
    Le débit baud max pour les modules externes dépendra toujours des capacités de la radiocommande. 

    Comme indiqué ci-dessus, les radios plus anciennes comme la QX7 et X9D(+) requerront des mods matériels et des ajustements logiciels, comme le mode d'échantillonnage One Bit, pour fonctionner de façon fiable à des débits baud plus élevés. Nous recommandons de ne pas dépasser 400K sur ces radios. Définissez-les plus haut à vos risques.

    Les radios EdgeTX basées F4 seront limitées à des débits baud de 3.75M pour les modules externes. Les radios EdgeTX plus récentes basées H7 peuvent être définies à 5.25M pour les modules externes mais nous recommandons d'utiliser 3.75M si vous ne savez pas quel MCU votre radio utilise.

??? question "Mon module TX n'est pas dans cette liste ! (cliquez/tapez pour développer)"
    Ne soyez pas aigri. Cela signifie simplement que les mainteneurs sont en retard avec les mises à jour. Les modules TX plus récents qui sortent sont tous basés sur ESP maintenant. Si votre module TX a la connectivité WiFi ou Bluetooth, alors ils sont basés sur ESP, et donc, devraient être capables d'un débit baud de 3.75M (selon la radiocommande).

### Filtre ADC {#adc-filter}

Le filtre ADC est activé par défaut dans OpenTX et est connu pour causer des problèmes avec les données RC Command. Cela peut résulter en des réponses de commande RC « dentelées » dans les logs black box, causées par des paquets RC séquentiels qui ont la même valeur de commande (qui étaient « lissés » par le filtre ADC). Nous recommandons de désactiver le filtre ADC dans [OpenTX/EdgeTX](https://www.youtube.com/watch?v=ESr2H_EZ89Q) pour les applications impliquant un contrôleur de vol qui peut lisser ou filtrer les données de canal (comme Betaflight, etc.).

Pour vérifier et changer ce paramètre, suivez ces étapes :

1. Appuyez sur la touche ++"SYS"++.
    - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
    - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
2. Appuyez sur la touche ++"PAGE"++ jusqu'à atteindre la page Hardware.
3. Faites défiler vers le bas jusqu'à atteindre le paramètre `ADC Filter`.
4. Appuyez sur la touche ++enter++ pour le basculer sur On ou Off.

??? info "Paramètres par modèle EdgeTX 2.7.0 (et plus récent) (cliquez/tapez pour développer)"

    Avec EdgeTX 2.7 ou plus récent, vous pouvez définir ceci par modèle (Global, On, Off) car cela est utile sur les modèles ailes fixes équipés de récepteurs PWM connectés à des servos plus lents.

    1. Appuyez sur la touche ++"MDL"++.
        - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer brièvement sur la touche ++context-menu++ pour accéder au menu Modèle.
        - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Modèle.
    2. Appuyez sur la touche ++"PAGE"++ jusqu'à atteindre la page Model Setup. Sur les radios à écran couleur, ceci ne devrait pas être nécessaire.
    3. Faites défiler vers le bas jusqu'à atteindre le paramètre `ADC Filter`.
    4. Appuyez une fois sur la touche ++enter++.
    5. Utilisez la molette de défilement pour sélectionner entre Global (utilise le paramètre de la page Hardware dans le menu Système), On ou Off.
    6. Appuyez une fois de plus sur la touche ++enter++ pour le définir.

!!! note "Récepteurs PWM"
    Vous **DEVEZ** activer `ADC Filter` sur les modèles que vous utilisez avec des récepteurs PWM ExpressLRS (ou tout récepteur PWM) pour aider à alléger les soubresauts des sorties de canal.

## Configuration du modèle {#model-setup}

### Protocole RF {#rf-protocol}

!!! Note
    Si vous utilisez un module ExpressLRS externe, assurez-vous que le module RF interne est sur **OFF**.

    Si votre radio a un module ExpressLRS interne, et que vous voulez l'utiliser au lieu d'un module externe, alors définissez le module RF externe sur **OFF**, puis définissez le module RF interne sur le protocole **CRSF**.

ExpressLRS utilise le protocole série CRSF pour communiquer entre l'émetteur et le module TX. Suivez la procédure suivante pour le configurer sur le modèle actuellement sélectionné :

=== "External ExpressLRS Modules"

    1. Appuyez sur la touche ++"MDL"++.
        - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer brièvement sur la touche ++context-menu++ pour accéder au menu Modèle.
        - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Modèle.
    2. Appuyez sur la touche ++"PAGE"++ jusqu'à atteindre la page Model Setup. Sur les radios à écran couleur, ceci ne devrait pas être nécessaire.
    3. Faites défiler vers le bas jusqu'à atteindre les paramètres Internal RF. Définissez ceci sur `Off`.
    3. Faites défiler vers le bas jusqu'à atteindre les paramètres External RF.
    4. Définissez le Mode sur `CRSF`.
        - Vous pouvez aussi changer le paramètre de débit baud à ce point.
    5. (Optionnel) Définissez le Receiver ID sur un numéro unique.
    6. Appuyez sur la touche ++"RTN"++ ou quittez le menu Modèle

    <figure markdown>
    ![ExternalRF BW](../../assets/images/txprep-bw-externalRF.jpg)
    </figure>

    <figure markdown>
    ![ExternalRF Color](../../assets/images/txprep-clr-externalRF.jpg)
    </figure>

=== "Internal ExpressLRS Modules"

    1. Appuyez sur la touche ++"MDL"++.
        - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer brièvement sur la touche ++context-menu++ pour accéder au menu Modèle.
        - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Modèle.
    2. Appuyez sur la touche ++"PAGE"++ jusqu'à atteindre la page Model Setup. Sur les radios à écran couleur, ceci ne devrait pas être nécessaire.
    3. Faites défiler vers le bas jusqu'à atteindre les paramètres Internal RF.
    4. Définissez le Mode sur `CRSF`.
    5. (Optionnel) Définissez le Receiver ID sur un numéro unique.
    6. Faites défiler vers le bas jusqu'à atteindre les paramètres External RF. Définissez ceci sur Off.
    7. Appuyez sur la touche ++"RTN"++ ou quittez le menu Modèle

    ??? info "Pas d'option de mode CRSF ? (cliquez/tapez pour développer)"
        Si pour une raison quelconque, vous ne trouvez pas le protocole CRSF sous les modes Internal RF, définissez le `Internal Module Type` sur CRSF via la page `System Menu -> Hardware` de votre radio.

        1. Appuyez sur la touche ++"SYS"++. 
            - Les radios sans touche ++"SYS"++ dédiée devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
            - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.
        2. Appuyez sur la touche ++"PAGE"++ jusqu'à arriver à la page Hardware.
        3. Faites défiler vers le bas jusqu'à atteindre les paramètres Internal RF.
        4. Définissez le Type sur `CRSF`.
            - Vous pouvez aussi définir le Baudrate à ce point.
        5. Appuyez sur la touche ++"RTN"++ ou quittez le menu Hardware, et revenez à la configuration de votre module RF interne.

    <figure markdown>
    ![InternalRF BW](../../assets/images/txprep-bw-internalRF.jpg)
    </figure>

    <figure markdown>
    ![InternalRF Color](../../assets/images/txprep-clr-internalRF.jpg)
    </figure>

!!! Note
    Le iFlight Commando 8 n'utilise PAS un module RF interne pour ses unités ExpressLRS, contrairement à la RadioMaster Zorro, RadioMaster TX16S MK2/MK3, RadioMaster TX12 MK2, Jumper T-lite V2, Jumper T-pro ou la BetaFPV Lite Radio 3 Pro.

    Définissez le module RF interne sur Off, et définissez le module RF externe sur le protocole CRSF, comme n'importe quel module RF externe l'exige.

### Options d'armement de la version 4.0 {#version-40-arming-options}

À partir d'ExpressLRS v4.0.0, une méthode d'armement supplémentaire est introduite.

!!! info "Qu'y a-t-il de si important avec l'armement ?"
    ExpressLRS vérifie une position d'interrupteur pour déterminer quelles protections ou améliorations de performance seront actives pour empêcher les déconnexions, surtout quand le récepteur est sur un aéronef ou véhicule RC en vol/en mouvement. Consultez [L'importance de l'armement](../../software/switch-config.md#whats-so-important-with-arming) pour une explication approfondie.

La méthode d'armement traditionnelle, utilisant le canal 5 (Aux1) piloté par le canal 5 du Mixer EdgeTX est la valeur par défaut et est toujours encouragée à être utilisée par la majorité des pilotes FPV utilisant Betaflight, INAV ou Ardupilot (et leurs dérivés respectifs comme Emuflight, Rotorflight, etc.) d'autant plus quand on utilise des modes non-Full Res. Cela est parce que vous avez toujours besoin d'avoir un mode pour l'armement utilisant un canal Aux. Ceci sera maintenant appelé **Arm using CH5** et est défini par EdgeTX (2.11 ou plus récent) par défaut.

<figure markdown>
![Arming Color](../../assets/images/armingSwitch01.png)
</figure>

Consultez la [section suivante](#switches-and-aux-channels) sur la façon de configurer vos Mixes de canal.

!!! Tip "Requêtes de **Arm using Switch**"
    Arm using Switch **requiert** la version EdgeTX 2.11 ou plus récente et la version ExpressLRS 4.0 ou plus récente. Si vous ne trouvez pas l'option « Arm using » vous devez mettre à jour votre firmware EdgeTX et/ou ExpressLRS.

La méthode d'armement alternative, **Arm using switch** est plus adaptée aux utilisateurs qui ne sont pas familiers avec le concept d'armement côté drone, ou principalement à ceux utilisant des récepteurs PWM. **Arm using Switch** est effectué par des sources sélectionnées par l'utilisateur, p. ex. des interrupteurs physiques ou logiques, tout ce qu'EdgeTX offre comme source. Cela fonctionne à tous les débits de paquets et modes de switch, avec des réactions de canal variables, expliquées ci-dessous. 

En modes Full Res, le canal 5 se comportera comme n'importe quel autre canal proportionnel complet. Cela signifie :

- Pas besoin de remapper la sortie 5 avec d'autres sources d'entrée de canal.
- Pas besoin d'ignorer la sortie 5 sur vos récepteurs PWM si vous ne savez pas comment remapper les sorties.
- Le contrôle de gain du stabilisateur dépendant de SBUS nécessitant le canal 5 fonctionnera maintenant.
- Les modes de vol nécessitant le canal 5 fonctionneront aussi.

Quand on n'est pas en mode Full Res, le canal 5 se comportera comme un interrupteur 2 positions, mais il n'utilisera pas le Mix configuré pour le canal 5 et utilisera à la place l'interrupteur d'armement configuré comme source du canal.

!!! Note "Modes de switch Hybrid et Wide"
    Avec **Arm using Switch** sélectionné, les valeurs min et max pour le canal 5 viendront toujours de l'interrupteur que vous avez sélectionné pour l'armement, et fonctionnera toujours comme un interrupteur 2 positions. Cela remplacera la configuration des Mixes du canal 5 du modèle.

!!! info "Comportement du canal 14"
    Pour aider les récepteurs à déterminer l'état Armed, le canal 14 reçoit les valeurs de canal pour l'interrupteur configuré pour l'armement dans les modes de switch Hybrid, Wide et Full Res 8ch/12ch.

**Arm using Switch** peut être activé dans le menu Model Setup Internal/External RF d'EdgeTX en changeant « Arm using » en « Switch ».

<figure markdown>
![Arming](../../assets/images/v4Arming.png)
</figure>

#### Comment configurer l'interrupteur de mode d'armement : {#how-to-set-up-arming-mode-switch}

1. Appuyez sur la touche ++"MDL"++.
    - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer brièvement sur la touche ++context-menu++ pour accéder au menu Modèle.
    - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Modèle.
2. Appuyez sur la touche ++"PAGE"++ jusqu'à atteindre la page Model Setup.
    - Sur les radios à écrans couleur, ceci devrait être la première page quand vous activez le menu Modèle.
    - Sur les radios à écrans monochromes, ceci devrait être la deuxième page en activant le menu Modèle.
3. Faites défiler vers le bas jusqu'à atteindre les paramètres Internal ou External RF, selon le module que vous voulez utiliser pour ce modèle.
    - Les radios à écran couleur fournissent des pages séparées pour ceux-ci.
    - Sur les écrans monochromes, les options sont toutes dans une seule page. 
4. Appuyez brièvement sur le bouton de la molette ou appuyez sur la touche ++enter++ et changez le paramètre en "Switch". Cette option n'apparaîtra pas pour External RF à moins qu'un module ExpressLRS externe ne soit détecté par la radiocommande.
    <figure markdown>
    ![Arming Color](../../assets/images/armingSwitch01.png)
    </figure>

    <figure markdown>
    ![Arming Color](../../assets/images/armingSwitch02.png)
    </figure>

5. Appuyez sur la touche ++enter++ pour appliquer votre sélection.

    <figure markdown>
    ![Arming Color](../../assets/images/armingSwitch03.png)
    </figure>

6. Sélectionnez l'option suivante pour définir votre interrupteur d'armement.
6. Appuyez sur la touche ++enter++ et utilisez la molette pour définir votre nouvel interrupteur d'armement. Cela peut être n'importe quel interrupteur sur la radio, un interrupteur logique ou n'importe quelle source. Vous pouvez aussi actionner l'interrupteur physique sur la radio pour le définir.

    <figure markdown>
    ![Arming Color](../../assets/images/armingSwitch04.png)
    </figure>

7. Appuyez une fois de plus sur la touche ++enter++ pour définir l'interrupteur.
8. Appuyez sur la touche ++"RTN"++ une fois que vous avez terminé le reste de vos changements.

### Interrupteurs et canaux Aux {#switches-and-aux-channels}

Par défaut, un modèle neuf n'a aucun canal Aux configuré (les canaux Aux commencent à Ch5, les 4 premiers canaux étant assignés à vos joysticks/gimbals). Si bouger n'importe lequel des interrupteurs de votre radio n'affecte pas vos Modes dans Betaflight ou INAV, ceci est l'une des raisons principales. Alors rangeons ça !

1. Appuyez sur la touche ++"MDL"++.
    - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer brièvement sur la touche ++context-menu++ pour accéder au menu Modèle.
    - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Modèle.
2. Appuyez sur la touche ++"PAGE"++ jusqu'à atteindre la page Mixes.
3. Faites défiler vers le bas et sélectionnez le canal que vous voulez configurer.
4. Appuyez longuement sur ++enter++ et sélectionnez Edit et appuyez une fois de plus sur ++enter++.
5. (Optionnel) Vous pouvez nommer ce canal comme vous voulez pour vous rappeler son but.
6. Sélectionnez Source. Appuyez sur la touche ++enter++.
7. Activez ou actionnez l'interrupteur que vous voulez utiliser pour ce canal. 
    - Un exemple serait pour CH5, qui peut être votre interrupteur d'armement, vous voudriez choisir un interrupteur 2 positions.
8. Appuyez une fois de plus sur la touche ++enter++ pour définir l'interrupteur.
9. Appuyez une fois sur la touche ++"RTN"++ pour quitter l'éditeur de Mix de canal.
10. Répétez les étapes 3-9 jusqu'à ce que vous ayez configuré tous les interrupteurs que vous pensez avoir besoin.

=== "Mono-Screen Radio"

    <figure markdown>
    ![mixes BW](../../assets/images/txprep-bw-mixes.jpg)
    </figure>
    
    <figure markdown>
    ![mixesAux BW](../../assets/images/txprep-bw-mixAux.jpg)
    </figure>

=== "Colored-Screen Radio"

    <figure markdown>
    ![mixes Color](../../assets/images/txprep-clr-mixes.jpg)
    </figure>

    <figure markdown>
    ![mixesAux Color](../../assets/images/txprep-clr-mixAux.jpg)
    </figure>

### Mixage de canaux {#channel-mixing}

Ceci est important pour ceux utilisant des récepteurs PWM, et qui n'utilisent pas de contrôleurs de vol. Vous voudriez configurer au moins un mixage de canal basique pour votre application. Consultez la [documentation EdgeTX](https://manual.edgetx.org/) pour quelques mixages simples ou utilisez leur Assistant modèle pour la configuration de base.

Une fois que votre récepteur PWM est synchronisé avec votre module TX ou votre radio, revisitez votre mix pour confirmer que vos surfaces de contrôle fonctionnent comme elles devraient et ajustez votre mix au besoin, **AVANT** de tenter votre premier vol.
