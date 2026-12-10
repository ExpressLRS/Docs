---
template: main.html
description: Nous répondons ici aux questions les plus couramment posées.
hide:
  - navigation
---

![FAQ-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/faq.png)

## <span class="custom-heading" data-id="1">Pourquoi ExpressLRS ?</span> {#why-expresslrs}

??? faq "Pourquoi ExpressLRS ?"
    ExpressLRS est un protocole de contrôle radio open-source haute performance construit depuis le sol pour être un système extrêmement rapide (<strong>E</strong>xpress), extrêmement sensible (<strong>L</strong>ong <strong>R</strong>ange) <strong>S</strong>ystem. ELRS utilise les transceivers Semtech `SX12xx` ou `LR1121` et un protocole over-the-air (OTA) léger et hautement optimisé pour fournir une performance supérieure comparée aux liens RC hérités. Tandis qu'ExpressLRS a commencé avec du DIY et du matériel détourné, un grand nombre de fabricants produisent maintenant des émetteurs et récepteurs de haute qualité et faible coût pour rendre ça facile à n'importe qui de démarrer !
## <span class="custom-heading" data-id="2">Comment ExpressLRS se compare-t-il aux autres systèmes ?</span> {#how-does-expresslrs-compare-to-other-systems}

??? faq "Comment ExpressLRS se compare-t-il aux autres systèmes ?"
    ExpressLRS est capable de débits de paquets extrêmement hauts (jusqu'à 1000 Hz) et d'une sensibilité extrême (des portées bien au-delà de 100+ km ont été atteintes avec du matériel 2.4 GHz), le rendant extrêmement compétitif avec n'importe quel système commercialement disponible. Et puisque ExpressLRS est open-source, il coûte aussi beaucoup moins cher que les autres systèmes !
## <span class="custom-heading" data-id="3">De quelle version OpenTX/EdgeTX ai-je besoin et pourquoi devrais-je mettre à jour ?</span> {#which-opentxedgetx-version-do-i-need-and-why-should-i-update}

??? faq "De quelle version OpenTX/EdgeTX ai-je besoin et pourquoi devrais-je mettre à jour ?"
    ExpressLRS requiert [OpenTX 2.3.12](https://www.open-tx.org/downloads.html#Releases23-ref) ou plus récent, car il dépend de CRSFShot (alias mixer sync) pour fonctionner correctement. Cependant, comme OpenTX n'est plus maintenu, il est fortement recommandé de mettre à jour vers [EdgeTX](https://github.com/EdgeTX/edgetx) afin de profiter des dernières améliorations de performance et corrections de bugs. 
	
	Cliquez [ici](quick-start/transmitters/tx-prep.md) pour lire plus à propos des exigences et configuration du firmware radio.

## <span class="custom-heading" data-id="4">Comment flasher/mettre à jour mon récepteur/module ?</span> {#how-do-i-flashupdate-my-receivermodule}

??? faq "Comment flasher/mettre à jour mon récepteur/module ?"
    Voir [Démarrage](quick-start/getting-started.md) pour un guide de configuration rapide et des instructions détaillées sur le flashage, les fonctionnalités, le matériel, et le dépannage.

## <span class="custom-heading" data-id="5">Est-ce que le récepteur x fonctionnera avec le module TX y du fabricant z ?</span> {#will-x-receiver-work-with-y-tx-module-from-z-manufacturer}

??? faq "Est-ce que le récepteur x fonctionnera avec le module TX y du fabricant z ?"
    N'importe quel récepteur et module TX de la même bande (p. ex. 2.4 GHz ou 900 MHz) fonctionnera ensemble. Par exemple, un récepteur 900 MHz de BetaFPV fonctionnera avec un module TX 900 MHz de HappyModel. De même, n'importe quel récepteur 2.4 GHz fonctionnera avec n'importe quels modules TX 2.4 GHz, de n'importe quel fabricant (incluant les DIY). Ceci suppose bien sûr que le matériel fonctionne correctement, flashé avec la même version majeure ELRS (p. ex. 3.x), et utilise la même binding phrase et options de configuration (p. ex. Regulatory Domain).

## <span class="custom-heading" data-id="6">Quelle est la différence entre les différents récepteurs 2.4 GHz (PP, EP1/RP1, EP2/RP2, EP1 Dual, RP3, RP4TD, TCXO) ?</span> {#whats-the-difference-between-the-different-24-ghz-receivers-pp-ep1rp1-ep2rp2-ep1-dual-rp3-rp4td-tcxo}

??? faq "Quelle est la différence entre les différents récepteurs 2.4 GHz (PP, EP1/RP1, EP2/RP2, EP1 Dual, RP3, RP4TD, TCXO) ?"
    Les premiers récepteurs ELRS comme le HappyModel PP utilisaient un MCU STM32, tandis que les designs plus tardifs EP1/EP2/etc utilisent des MCU ESP. Tous offrent les mises à jour de firmware via UART ou Betaflight Passthrough, mais le matériel basé ESP supporte aussi la mise à jour de firmware et la configuration sur WiFi. Les récepteurs EP1/RP1 utilisent des antennes u.fl (externes), tandis que les récepteurs EP2/RP2 utilisent des antennes céramiques embarquées. Des récepteurs comme le RP3 et R24D ont deux antennes pour la diversité d'antenne, tandis que des récepteurs comme l'EP1 Dual, RP4TD, et SuperD ajoutent un second chemin RF parallèle pour fournir la diversité de récepteur complète. 
	
	  Voir [ici](software/gemini.md#comparison-with-other-antenna-modes) pour plus à propos des différentes configurations d'antenne. 

## <span class="custom-heading" data-id="7">Qu'est-ce requis pour atteindre un débit de mise à jour de 1000 Hz sur 2.4 GHz ?</span> {#what-is-required-to-achieve-a-1000-hz-update-rate-on-24-ghz}

??? faq "Qu'est-ce requis pour atteindre un débit de paquets de 1000 Hz sur 2.4 GHz ?"
    Afin d'atteindre le débit de paquets le plus rapide, votre radio doit exécuter un [firmware](quick-start/transmitters/tx-prep.md#radio-operating-system) supporté, défini à un [débit baud matériel](quick-start/transmitters/tx-prep.md#serial-baud-rate) minimum de 921000, et être connecté à un récepteur ELRS série (les récepteurs SPI ne supportent pas les modes FLRC requis). Aussi assurez-vous absolument que le [filtre ADC](quick-start/transmitters/tx-prep.md#adc-filter) est désactivé sur votre radio, et que vous avez appliqué le [Preset](https://betaflight.com/docs/wiki/configurator/presets-tab) RC Link approprié dans Betaflight. 

    Vous pouvez utiliser le lua ELRS pour vérifier votre débit de paquets actuel et assurer que le mixer sync radio fonctionne correctement. Voir [Utiliser le script Lua](quick-start/transmitters/lua-howto.md) pour plus de détails.

## <span class="custom-heading" data-id="8">Combien de canaux ELRS supporte-t-il ?</span> {#how-many-channels-does-elrs-support}

??? faq "Combien de canaux ELRS supporte-t-il ?"
    ELRS supporte jusqu'à 16 canaux*. Les canaux 1-4 sont toujours envoyés en pleine résolution (10-bit). La résolution et le débit de mise à jour des canaux restants peuvent être configurés comme suit, basé sur vos exigences :

      * 4x canaux pleine résolution (10-bit) pour les sticks (CH1-4) avec soit :
        * **Mode HYBRID** 1x canal 2-positions, AUX1 (CH5 ; Doit être utilisé pour l'Arming), 6x 2-positions/3-positions/6-positions (AUX2-7) et 1x 16-positions (AUX8), OU
        * **Mode WIDE** 1x canal 2-positions, AUX1 (CH5 ; Doit être utilisé pour l'Arming), 7x canaux 64 ou 128-positions (AUX2-8). Disponible via le script Lua depuis 2.0.
      * 8x pleine résolution (10-bit, ext-limits) avec 1x canal 2-positions, AUX1
      * 16x pleine résolution (10-bit, ext-limits, tous demi-débit) avec 1x canal 2-positions, AUX1
      * 12x pleine résolution (10-bit, ext-limits) avec 1x canal 2-positions, AUX1, les canaux AUX2-9 tournent à demi-débit.
        
      Voir [Modes de switch](software/switch-config.md) pour plus de détails sur les modes de switch et comment ils fonctionnent.

## <span class="custom-heading" data-id="9">Ma binding phrase est-elle un secret ?</span> {#is-my-binding-phrase-a-secret}

??? faq "Ma binding phrase est-elle un secret ?"
    Non, tout comme le canal où est votre VTX n'est pas un secret. Si tout le monde gardait son canal VTX secret, les chances de vous faire sauter quelqu'un du ciel accidentellement sont hautes. La binding phrase n'est *pas* utilisée pour la sécurité, elle est utilisée pour prévenir les collisions. Spécifiquement, la binding phrase est hashée et utilisée pour semer le générateur de nombres aléatoires qui détermine le patron de saut de fréquence. Ainsi, chaque binding phrase résulte en un patron de saut unique, minimisant la probabilité de collisions avec d'autres utilisateurs.  Pour fournir la meilleure chance de ne pas interférer avec d'autres pilotes et eux de ne pas interférer avec vous, assurez-vous de ne pas utiliser la même bind phrase stupide que quelqu'un d'autre. Exprimez votre style avec une bind phrase hilarante ou piquante.

## <span class="custom-heading" data-id="10">Que signifient RQly, TQLY, RSSI x2, SNR x2 ?</span> {#what-does-rqly-tqly-rssi-x2-snr-x2-mean}

??? faq "Que signifient RQly, TQLY, RSSI x2, SNR x2 ?"

    | Datapoint| Description   |   Plage | Info |
    |------|-----------------------------------------|---|---|
    | RQly | Liaison montante - qualité de lien (paquets valides)  |  0 - 100  | Le nombre de paquets réussis sur les 100 derniers depuis le TX. TX → RX |
    | 1RSS | Liaison montante - force du signal reçue antenne 1 (RSSI)  | -128 - 0  | RSSI dBm première antenne tel que rapporté par le RX. Les valeurs varient dépendamment du mode, la qualité d'antenne, la puissance de sortie et la distance. TX → RX |
    | 2RSS | Liaison montante - force du signal reçue antenne 2 (RSSI)  |           | RSSI dBm deuxième antenne, pour les récepteurs à diversité.  TX → RX |
    | ANT  | Antenne active RX                                    | 0 - 1     | Antenne de récepteur active pour RX à diversité.  |
    | RSNR | Liaison montante - ratio signal sur bruit            |           | SNR rapporté par le RX. La valeur varie surtout par puce radio et devient plus basse avec la distance (une fois que l'agc atteint sa limite). TX → RX |
    | RFMD | Liaison montante - débit de paquets                  | 0 - 7     | [Indexes de mode RF](info/signal-health.md#rf-mode-indexes-rfmd) |
    | TPWR | Liaison montante - puissance d'émission             |           | 50mW rapporté comme 0, car CRSF/OpenTX n'ont pas cette option |
    | TQly | Liaison descendante - qualité de lien (paquets valides)  |  0 - 100  | Un indicateur LQ des paquets de télémétrie reçus par le TX. RX → TX |
    | TRSS | Liaison descendante - force du signal reçue (RSSI)  |           | RSSI dBm des paquets de télémétrie reçus par le TX. RX → TX |
    | TSNR | Liaison descendante - ratio signal sur bruit        |           | SNR rapporté par le TX pour les paquets de télémétrie. RX → TX |

    Voir la page [Santé du signal](info/signal-health.md) pour plus d'infos sur l'interprétation des stats de lien. 

Si vous avez d'autres questions ou préoccupations, ou peut-être que vous avez besoin de plus d'aide qui n'est pas couverte par ce guide, allez sur notre canal Discord ou groupe Facebook !

<span style="padding-left:15%; display:inline; text-align:center">[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }</span>
<span style="padding-left:15%; display:inline; text-align:center">[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }</span>

<script src="../assets/javascripts/admonition-enhancement.js"></script>
