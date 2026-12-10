---
template: main.html
description: Connectons votre récepteur ExpressLRS à votre contrôleur de vol.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! tip "Astuce"
    Les UARTs de récepteur suggérés par le fabricant, ou les UARTs alloués aux récepteurs, ont généralement une résistance de pull-down pour faciliter le SBUS (inversion du pad RX), ce qui résultera en des LED FIXES sur les récepteurs ExpressLRS basés ESP. Il est préférable d'éviter ces UARTs à moins que vous ne connaissiez vos UARTs.

!!! tip "Astuce !"
    Les FC KISS peuvent labelliser leurs UARTs différemment. Vous pourriez devoir câbler la broche RX dans un pad RX, et la broche TX dans un pad TX. Vérifiez toujours le guide/manual de câblage de votre FC.

## Introduction {#introduction}

Les récepteurs ExpressLRS basés UART utilisent le protocole série CRSF pour communiquer avec un contrôleur de vol. Ce protocole utilise deux broches : une pour les signaux de contrôle et l'autre pour les signaux de télémétrie. Pensez-y comme une autoroute à deux voies, sans flux en sens inverse.

Voici un pinout typique d'un récepteur ExpressLRS indiquant auquel pad du contrôleur de vol chaque broche doit être connectée :

<figure markdown>
![HM2400 connection](../../assets/images/EPWiring.png)
</figure>

La broche TX d'un récepteur ExpressLRS envoie ou transmet les signaux de contrôle qu'il a reçus de la radiocommande au contrôleur de vol. Pendant ce temps, la broche RX d'un récepteur ExpressLRS accepte ou reçoit les données de télémétrie (comme la tension de la batterie, la consommation de courant, les coordonnées GPS et/ou l'attitude de l'aéronef) du contrôleur de vol pour les renvoyer à la radiocommande.

??? Tip "Qu'est-ce qu'un UART ? (cliquez/tapez pour développer)"
    Un UART est une paire de pads RX et TX sur le contrôleur de vol. Il est courant de le comparer aux ports USB de votre contrôleur de vol où vous pouvez connecter différents périphériques comme un GPS ou un récepteur. Un seul périphérique peut occuper un UART et il ne peut faire qu'une seule fonction.

    R3 et T3 appartiennent à UART3 ; RX2 et TX2 appartiennent à UART2. Les fabricants de contrôleurs de vol labellisent leurs UARTs différemment. Certains utilisent simplement "R" et "T" suivis du numéro d'UART. D'autres utilisent "RX" et "TX" suivis du numéro d'UART.

    __UART__ est un acronyme pour Universal Asynchronous Receiver/Transmitter

## Connexion d'un récepteur {#connecting-a-receiver}

Maintenant que vous avez quelques informations de base, connectez votre récepteur à n'importe quel UART libre de votre contrôleur de vol. Consultez le manuel de câblage de votre contrôleur de vol pour savoir quels UARTs vous pouvez utiliser.

- Le pad GND ou G doit être connecté à n'importe quel pad Ground du contrôleur de vol (FC)
- Le pad VCC ou 5 doit être connecté à n'importe quel pad 5v (ou 4v5) du contrôleur de vol (FC)
- Le pad TX ou T doit être connecté à un pad RX du même numéro d'UART où se trouve le fil RX ou R sur le contrôleur de vol (FC)
- Le pad RX ou R doit être connecté à un pad TX du même numéro d'UART où se trouve le fil TX ou T sur le contrôleur de vol (FC)

<figure markdown>
![Receiver-to-FC Wiring](../../assets/images/receiver-wiring-to-FC.png)
</figure>

Vérifiez les courts-circuits entre les pads et nettoyez le flux ou tout résidu de soudure si vous avez soudé le récepteur vous-même. 

!!! warning "Pas si vite !"
    Ne recouvrez pas le récepteur de shrink wrap ni ne le rangez pour l'instant. Nous devons d'abord faire quelques tests préliminaires !

Assurez-vous qu'il n'y a pas de courts-circuits sur votre câblage et allumez le récepteur.

- Il est préférable d'alimenter le contrôleur de vol avec une LiPo pour assurer que le récepteur fonctionnera normalement dans des conditions prêtes pour le vol. 
- Il est important de s'assurer qu'il n'y a pas de courts-circuits sur votre câblage AVANT d'alimenter le système.

Observez la LED du récepteur. Elle devrait avoir l'un de ces comportements :

|| Indication LED | Statut |
|---|---|---|
|![LEDSEQ_DISCONNECTED](../../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)| Clignotement lent 500ms on/off | En attente de connexion de l'émetteur |
|![LEDSEQ_BINDING](../../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)| Double clignotement puis pause | Le mode de binding est actif |
|![LEDSEQ_WIFI_UPDATE](../../assets/images/LEDSEQ_WIFI_UPDATE_2_3.gif)| Clignotement rapide 25ms on/off | Le mode WiFi a démarré. Démarre après 60s. |
|![CONNECTED](../../assets/images/LED_ON.gif)| Allumé fixe | Le mode Bootloader est actif |

Si le récepteur utilise une LED RGB (p. ex. Foxeer LNA, BetaFPV SuperD, Happymodel EP Dual), ce qui suit peut être observé :

| Indication LED | Statut |
|---|---|
| Rainbow fade effect | Démarrage |
| Clignotement lent 500ms on/off | En attente de connexion de l'émetteur |
| Orange double clignotement puis pause | Mode de binding activé |
| Green heartbeat | Le mode WiFi a démarré. Démarre après 60s  |

Si la LED du récepteur ne s'allume pas du tout, déconnectez rapidement l'alimentation et vérifiez votre câblage.

Si votre récepteur a la LED RGB (p. ex. Foxeer LNA, BetaFPV SuperD, Happymodel EP Dual), et que la LED du récepteur ne s'allume pas malgré vous être assuré qu'il est correctement câblé, cela pourrait signifier que le récepteur est en Bootloader Mode.

Si la LED de votre récepteur s'allume mais qu'il s'agit juste d'une lumière fixe (Solid), il est en mode Bootloader comme l'indique le tableau ci-dessus.

??? danger "Mon récepteur est en Bootloader Mode ! (cliquez/tapez pour développer)"

    Voici les choses que vous pouvez faire si le récepteur est en Bootloader Mode :

    1. Vérifiez si le Boot button du récepteur est enfoncé ou s'il est endommagé.
        - Si le bouton est enfoncé ou pincé, retirez la cause de l'enfoncement ou du pincement. Le heatshrink peut parfois appuyer sur un bouton du récepteur.
        - Si le bouton est endommagé, retirez le bouton ou remplacez le récepteur par un meilleur. Envisagez de demander un remplacement au vendeur.

    2. Si le récepteur n'a pas de Boot button et a plutôt un Boot pad, vérifiez que le Boot pad n'est pas connecté à un pad Ground. 
        - Si le Boot pad est connecté à un pad Ground, déconnectez ou retirez la connexion.

    3. Déconnectez les fils RX et TX du récepteur du contrôleur de vol. Reconnectez l'alimentation du drone ou de l'aéronef. Observez une fois de plus la LED du récepteur.
        - Si elle commence à clignoter lentement (Blink Pattern 500ms), vous devrez déplacer le câblage du récepteur vers un autre UART.
        - Si l'autre UART est occupé par un autre périphérique, déconnectez-le et échangez les places avec le récepteur.
        - S'il n'y a pas d'autre Full UART, vous pouvez essayer de câbler une résistance de Pull-up : connectez une résistance (valeur de 300 Ohm à 1k Ohm ; une valeur plus basse est plus efficace) entre le pad RX de cet UART et un pad 5v ou 3.3v comme montré ci-dessous:        

        <figure markdown>
        ![ExpressLRS Pull-up](../../assets/images/pull-up.png)
        </figure>

    4. Si vous utilisez l'un des systèmes FPV numériques comme le DJI FPV Air Unit, Caddx Vista ou DJI O3 Air Unit, et que vous avez câblé ou connecté les six fils à votre contrôleur de vol, vous devrez retirer le fil SBUS/DJI HDL.

Si votre récepteur se comporte normalement (c.-à-d. pas en Bootloader Mode), alors vous pouvez éteindre votre aéronef et passer à l'étape suivante : [Configuration de votre contrôleur de vol](../receivers/configuring-fc.md)
