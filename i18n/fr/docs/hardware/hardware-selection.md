---
template: main.html
description: Quel matériel ExpressLRS (ELRS) acheter ? Quelle est la différence entre le matériel ExpressLRS ?
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

ExpressLRS est #blessé avec le bénéfice qu'il y a beaucoup d'options d'émetteurs et de récepteurs disponibles d'une variété de fabricants. Ceci pose la question "quel est le meilleur ?" Il n'y a pas d'option meilleure pour le matériel, seulement celle qui a les fonctionnalités que vous voulez pour le prix que vous voulez payer dans la taille que vous la voulez. ExpressLRS ne recommande pas une marque ou un modèle spécifique, mais fournit les informations pour vous aider à sélectionner le bon matériel ELRS pour vos besoins. La page suivante listera les fabricants et les fonctionnalités à surveiller sur leur matériel.

!!! note "Matériel supporté"
    L'équipe ExpressLRS (ELRS) travaille en étroite collaboration avec les fabricants de matériel pour réviser et tester les appareils. Un target spécifique est ajouté à l'ExpressLRS Configurator seulement après que ce processus de validation est complet.
	
    Si le matériel n'est pas listé dans le Configurator, il n'a soit pas répondu aux exigences du projet soit le fabricant a choisi de ne pas collaborer avec le projet ELRS. Dans ces cas, le support devrait être cherché directement auprès du fabricant.
	
    À retenir : Vérifiez toujours l'ExpressLRS Configurator pour le matériel supporté, et considérez supporter les fabricants qui contribuent activement au développement open-source et au projet ExpressLRS 💪

## Sélection du récepteur {#receiver-selection}
Cette section existe pour lister quelques fonctionnalités communes des récepteurs et donnera quelques exemples de récepteurs avec ces fonctionnalités.

Chaque build est différent, mais ceci sont des choses recommandées à chercher quand on sélectionne un récepteur :

  * **Whoops / Toothpicks / Aéronefs légers :** La taille est probablement la fonctionnalité la plus importante, avec un récepteur léger et petit et une antenne embarquée étant le meilleur choix.
  * **Quads de course :** La taille est encore la plus importante. Les antennes céramiques pourraient être moins facilement endommagées, et la portée réduite de les glisser à l'intérieur du cadre est correcte à cause de la courte portée de vol. Une antenne dipôle externe 2.4GHz est encore assez facile à monter et peut être rangée au chaud pour une petite amélioration sur la céramique, mais vient avec une chance de Choppage.
  * **Quads freestyle :** La taille minimale n'est plus un problème alors les récepteurs de taille Nano sont le meilleur pari ici. Un LNA va vous donner une meilleure réception derrière les obstacles. Les antennes externes sont un bénéfice aussi, mais vous devez arbitrer entre la façon dont l'antenne sera dégagée versus la faire couper. La diversité peut être d'un bénéfice majeur dans les scénarios de portée moyenne pour empêcher les nuls d'antenne de pointer vers les émetteurs et du carbone ou du béton de bloquer une antenne.
  * **Longue portée :** Pour sûr vous avez besoin d'un LNA, d'une antenne externe, et d'un PA pour étendre la portée de télémétrie. Ceci ne veut pas dire que ceux-ci sont requis pour la longue portée, 5km est atteignable sur un récepteur à antenne céramique sans LNA/PA à 250Hz/100mW avec une ligne de vue dégagée. La diversité peut être utile pour les quads de plus longue portée, pour empêcher le carbone de bloquer les antennes ou les nuls d'antenne de pointer vers l'émetteur dans certaines orientations de vol. Pour les avions sans contrôleur de vol, les récepteurs PWM fonctionneront très bien. Pour la portée maximale absolue, le 900MHz peut faire plus mais le 2.4GHz peut encore faire 50+km.

??? info "Fréquence"

    ExpressLRS offre à la fois les systèmes 2.4GHz et 900MHz, chacun ne fonctionnant qu'avec des récepteurs et émetteurs de la même fréquence. 2.4GHz est la fréquence actuellement la plus populaire étant donné sa légalité, ses fonctionnalités et son coût. Les liens 2.4GHz offrent les débits de paquets les plus rapides permettant une sensation plus locked-in tout en pilotant et offrent encore d'immenses quantités de portée. 900MHz est la fréquence longue portée originale et peut encore être génial pour les environnements de forte pollution wifi avec une pénétration légèrement meilleure.

    Pour les nouveaux utilisateurs, à moins que vous ne planifiez voler des centaines de kilomètres ou dans un environnement de bruit élevé nous recommandons le matériel 2.4GHz tel que :

      * Happymodel EP Series
      * Radiomaster RP Series
      * NamimnoRC Flash Series

    Si vous avez un système R9 ou similaire ou planifiez voler au-delà des portées raisonnables, quelques excellents récepteurs 900MHz incluent :

      * BetaFPV Nano900
      * Happymodel ES900RX
      * GEPRC Nano 900MHz

??? info "Type d'antenne"

    Les antennes sont là où les ondes radio vont et viennent du récepteur. ExpressLRS offre beaucoup de types d'antennes différents, avec les dipôles et les antennes céramiques (voir [Antennes SMD](../hardware/smd-antenna.md)) étant les types les plus communs d'antennes de récepteur. En termes de portée : Antenne céramique < Mini Dipôle (style "Minimortal-T") < Dipôle gainé < Dipôle demi-onde. Un diagramme des antennes et de leurs tailles pour la bande 2.4GHz est montré ci-dessous :

    <figure markdown>
      ![antenna type](../assets/images/hw-selection/antennas.png)
    </figure>

    À moins d'indication contraire, la plupart des récepteurs auront un connecteur U.FL/IPEX qui supporte les antennes externes. Certains récepteurs avec des antennes céramiques sont :

      * Happymodel EP2 
      * Radiomaster RP2
      * MatekSys R24-S

??? info "Diversité"

    La diversité améliore la réception comparée aux récepteurs standards en utilisant plusieurs antennes. Un récepteur standard a une antenne unique, tandis que la diversité d'antenne utilise deux antennes et un switch pour router le signal de l'une ou l'autre. La true diversity va un pas plus loin en utilisant deux puces radio, chacune connectée à une antenne différente, et en choisissant celle avec la réception la plus forte à n'importe quel moment donné. Ceci fournit un niveau de redondance qui est particulièrement bénéfique pour le vol où les nuls d'antenne peuvent pointer vers le pilote (p. ex. vol freestyle)

    <figure>
      ![diversity](../assets/images/hw-selection/diversity.png)
    </figure>

    Certains récepteurs avec diversité d'antenne incluent :
      
      * Radiomaster RP3
      * Namimno Flash Diversity
      * Matek R24-D

    Certains récepteurs avec true diversity incluent :

      * Happymodel EP1 Dual
      * BetaFPV SuperD

??? info "PWM"

    Le PWM est utilisé pour les aéronefs qui n'ont pas de contrôleurs de vol et permettent le contrôle direct des ESCs et servos. Voir la page sur le [PWM](../hardware/pwm-receivers.md) pour plus d'informations approfondies sur l'utilisation du PWM.

    Certains récepteurs PWM incluent :

      * MatekSys R24-P6
      * Happymodel EPW6
      * Radiomaster ER5A/C

??? info "PA/LNA"

    Un Low Noise Amplifier (LNA) ajoute directement à votre RSSI entrant. Les gains typiques sont dans le ballpark de +12dBm qui sera observé dans le RSSI comme étant 12dBm plus haut que ce qu'il aurait été sans le LNA. Ceci est parce que le LNA amplifie le signal entrant venant de l'antenne avant d'aller à la puce RF, ce qui augmente la sensibilité du récepteur en boostant le signal entrant. Un LNA booste aussi le bruit de la même quantité alors la limite de sensibilité sera probablement plus basse que la valeur citée par le Lua.

    Un Power Amplifier (PA) booste la force du signal sortant et étend la portée de télémétrie retour au TX. Sans un PA, la sortie de puissance est limitée par la sortie de puissance max de la puce RF elle-même (autour de +13dBm 20mW). Ça fonctionne de la même façon que tourner la sortie de puissance sur le module d'émission, cependant ce n'est pas ajustable. La sortie du récepteur peut être fait tourner à des niveaux de puissance ajustables selon les besoins de portée. La plupart des PA sont 20dBm/100mW, signifiant que la puissance de transmission de télémétrie peut être ajustée à 10, 25, 50 ou 100mW.

    Les récepteurs avec un PA/LNA auront une puissance de sortie de télémétrie listée en dBm ou mW

    Certains récepteurs avec un PA & LNA sont les suivants :
    
      * Radiomaster RP3 (100mW)
      * Skystars Nano SS24D (20dBm)
      * MatekSys R24-D (23dBm)
      * BetaFPV SuperD (20dBm)

??? info "Taille"

    Le monde FPV a été secoué quand ELRS a sorti des récepteurs qui étaient la moitié de la taille des récepteurs de taille "nano", incluant l'antenne embarquée, et avaient encore des kilomètres de portée à 250Hz/100mW. Un petit récepteur peut tenir dans des endroits serrés, mais rappelez-vous que glisser l'antenne céramique d'un minuscule récepteur profondément à l'intérieur d'un stack derrière du carbone réduit sa performance, qui était déjà compromise par l'élimination d'amplificateurs pour le rendre si petit. Les récepteurs ELRS plus larges regagnent ces amplificateurs offrant une meilleure réception et portée de télémétrie au coût de la taille et du poids. Les classes de taille communes sont montrées ci-dessous, mais il y a d'autres récepteurs avec des tailles légèrement différentes :

    <figure>
      ![receiver size](../assets/images/hw-selection/sizes.png)
    </figure>

    Récepteurs de taille PP (absolument les plus petits, portée la plus basse indépendamment des antennes) :

      * Happymodel EP/PP
      * Radiomaster RP
      * BetaFPV Lite

    Récepteurs de taille Nano (taille moyenne, peuvent avoir PA/LNA mais tendent à manquer quelques fonctionnalités) :

      * BetaFPV Nano
      * iFlight RXes
      * Namimno Flash Diversity RX
      * Axisflying Thor RX
      * Namimno Flash RX

    Récepteurs plus larges (le plus riche en fonctionnalités mais aussi significativement plus larges)

      * Matek R24-D
      * Radiomaster RP3
      * BetaFPV SuperD

## Sélection de l'émetteur {#transmitter-selection}
Cette section liste quelques fonctionnalités communes des émetteurs et quelques exemples d'émetteurs avec ces fonctionnalités

Tout le monde a des besoins différents pour un émetteur mais les besoins principaux se résument à la taille, la portée et l'intégration.

??? info "Émetteurs intégrés"

    Certain fabricants ont fait des radiocommandes avec des modules ELRS intégrés, qui offrent une intégration plus serrée avec ELRS. Ceux-ci peuvent être mis à jour à travers la radiocommande ainsi que généralement via WiFi comme c'est standard.

    Quelques radiocommandes avec ELRS intégré incluent :

      * RadioMaster TX16S ELRS
      * RadioMaster Zorro ELRS
      * BetaFPV Lite Radio 3 Pro ELRS
      * Jumper T-Pro
      * Jumper T-Lite v2

    Une exception notable à cette liste est l'iFlight Commando, qui, tout en incluant un TX intégré dans la radiocommande est simplement câblé comme un module externe, et mis dans le boîtier. Il supporte un module externe et notoirement a les deux options 868/915MHz et 2.4GHz disponibles

??? info "Fréquence"

    ExpressLRS offre à la fois les systèmes 2.4GHz et 900MHz, chacun ne fonctionnant qu'avec des récepteurs et émetteurs de la même fréquence. 2.4GHz est la fréquence actuellement la plus populaire étant donné sa légalité, ses fonctionnalités et son coût. Les liens 2.4GHz offrent les débits de paquets les plus rapides permettant une sensation plus locked-in tout en pilotant et offrent encore d'immenses quantités de portée. 900MHz est la fréquence longue portée originale et peut encore être génial pour les environnements de forte pollution wifi avec une pénétration légèrement meilleure.

    Pour les nouveaux utilisateurs à moins que vous ne planifiez voler des centaines de kilomètres ou dans un environnement de bruit élevé nous recommandons le matériel 2.4GHz tel que :

      * Axisflying Thor
      * RadioMaster Ranger
      * HappyModel ES24TX Pro
      * Namimno Flash

    Si vous voulez pousser les limites de la portée, un système 900MHz pourrait correspondre à vos besoins. Quelques émetteurs 900MHz étagère incluent :

      * Namimno Voyager
      * Happymodel ES900TX
      * BetaFPV Micro 915/868MHz

??? info "Taille"

    La plupart des modules d'émission ExpressLRS rentrent dans une de deux classes - Micro et Nano. Il y a quelques exceptions qui rentrent dans plusieurs ou ont des fonctionnalités intéressantes qui pourraient les faire mieux fonctionner pour vos besoins.
    
    Les modules Micro rentreront dans le baie JR d'un émetteur standard tel qu'un TX16s ou QX7, avec quelques exemples incluant :

      * RadioMaster Ranger Micro
      * Namimno Flash
      * HappyModel ES24TX
    
    Les modules Nano rentreront dans une baie de module lite telle que celle sur un Zorro, T-Pro ou X-Lite avec quelques exemples incluant :

      * HappyModel ES24TX Slim Pro
      * RadioMaster Ranger Nano
      * Jumper AION Nano
      * BetaFPV Nano

    Quelques exceptions notables qui peuvent rentrer dans plusieurs ou des baies de module très spécifiques incluent :

      * HappyModel ES24TX Lite - Fits onto Jumper T-Lite
      * Axisflying Thor - Has a wire system to be able to plug into any radio with a CRSF output
      * Radiomaster Ranger - includes Micro & Nano mounts and wiring for any CRSF compatible radio

??? info "Puissance"

    La plupart des émetteurs ELRS ont un plafond de puissance de 250mW ou 500mW, mais si vous avez besoin d'aller un peu plus loin, quelques modules 1W sélects existent (voir la [loi du carré inverse](https://en.wikipedia.org/wiki/Inverse-square_law) pour des infos sur pourquoi 1W ne double pas la portée au-delà de 500mW), packant ce punch nécessaire pour aller encore plus loin. Ces émetteurs incluent de grands radiateurs, des ventilateurs et parfois de la détection de température pour refroidir les composants RF. Certains de ces émetteurs 1W sont :

      * HappyModel ES24TX Pro
      * RadioMaster Ranger (Full Size, Micro and Nano all are 1W)
      * Axisflying Thor
      * BetaFPV Micro TX 1W
      * RadioMaster Boxer
      * Jumper T-Pro Internal
      * NamimnoRC Flash (both OLED & non-OLED models)

??? info "Écrans"

    Certain émetteurs incluent un petit écran qui affiche des informations utiles et s'associe avec un petit joystick pour rapidement changer les paramètres en déplacement. Ceci peut être utile quand associé avec des radiocommandes exécutant un firmware qui ne supporte pas les scripts lua. Les deux types principaux d'écrans sont TFT et OLED :

    <figure>
      ![tx screens](../assets/images/hw-selection//screens.png)
    </figure>

    Le seul émetteur avec un écran TFT sur le marché pour l'instant est l'Axisflying Thor TX.

    Certains émetteurs avec un OLED incluent :

      * Namimno Flash OLED
      * RadioMaster Ranger
      * BetaFPV Micro TX
      * Jumper AION Nano

??? info "Backpack"

    La plupart des émetteurs actuels incluront un [backpack](../hardware/backpack/esp-backpack.md), qui permet la communication avec des accessoires tels qu'un VRX permettant une intégration plus serrée avec l'émetteur et le drone. Les émetteurs avec un backpack intégré incluent :

      * HappyModel ES24TX Pro
      * HappyModel Slim Pro
      * NamimnoRC Flash
      * AxisFlying Thor
      * RadioMaster Zorro
      * BetaFPV Micro TX 1W

??? info "Antennes"

    À part les émetteurs intégrés aux radiocommandes, tous les modules TX ELRS supportent beaucoup d'antennes alors ceci sert comme un guide des types d'antennes et connecteurs.

    Les modules TX ELRS ont deux connecteurs, qui sont visuellement similaires - SMA et RP-SMA
    <figure>
      ![SMA vs RP-SMA](../assets/images/hw-selection/sma.png)
    </figure>

    Ces connecteurs montent beaucoup de types d'antennes qui ont des types différents de patrons de radiation. La première figure dépeint les types d'antennes communément vendus avec les émetteurs :
    <figure>
      ![TX antenna](../assets/images/hw-selection/antenna-tx.png)
    </figure>

    Les antennes les plus communes vendues à part les dipôles simples sont les moxons et les dipôles pliés, qui visuellement se ressemblent ce qui aide à distinguer les deux :
    <figure>
      ![TX moxon vs dipole](../assets/images/hw-selection/mox-v-dipole-pcb.png)
    </figure>

    Les patrons de radiation d'un moxon et d'un dipôle plié sont dépeints ci-dessous en une vue isotropique, latérale et de dessus
    <figure>
      ![rad pattern folded dipole](../assets/images/hw-selection/mox-folded-radiation.png)
      ![rad pattern folded lateral](../assets/images/hw-selection/mox-folded-lateral.png)
      ![rad pattern folded top](../assets/images/hw-selection/mox-folded-top.png)
    </figure>   


??? info "Fonctionnalités bling"

    Certains émetteurs ont des "fonctionnalités bling" qui sont moins importantes que les autres fonctionnalités listées. Quelques-unes de celles-ci incluent les LEDS RGB, capteurs de température et capteurs G.

    [Les LEDS RGB](../quick-start/led-status.md) sont incluses sur beaucoup de TXes modernes, et servent aussi comme un indicateur de statut utile.

    Les capteurs de température sont utiles pour les émetteurs de puissance plus haute, pour allumer le ventilateur seulement quand nécessaire au lieu de tourner constamment pendant la transmission ce qui réduit le bruit. Actuellement le seul émetteur avec cette fonctionnalité est l'Axisflying Thor.

    Les capteurs G/capteurs de mouvement utilisent un accéléromètre linéaire 3 axes pour détecter l'orientation de l'émetteur et peuvent aussi utiliser le bump pour handoff du [loan model](../software/loan-model.md). Les émetteurs qui sont livrés avec cette fonctionnalité sont l'Axisflying Thor & RadioMaster Ranger
