---
template: main.html
description: Sachez ce que vos valeurs LQ et RSSI dBm signifient. Prévenez un failsafe en sachant quand faire demi-tour !
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

RSSI est devenu en quelque sorte un terme générique pour la qualité d'un signal, et chaque fabricant peut avoir sa propre échelle, la plupart étant d'accord que "100" est le meilleur, moins que ça est mauvais, et s'attendent à avoir RXLOSS à ???. Ceci est une explication des métriques de signal fournies par ExpressLRS et comment comprendre leurs valeurs.

## Deux types de santé du signal {#two-types-of-signal-health}

Il y a deux types principaux d'information de signal disponibles depuis ExpressLRS : RSSI et LQI

* RSSI - Received Signal Strength Indicator, cette valeur indique à quel point la réception est **forte** 🎺. RSSI doit être au-dessus du niveau de sensibilité pour être compris. Les unités sont les dBm et commencent depuis 0 et descendent quand le volume devient plus bas (limite dure de -130dBm).
* LQI - Link Quality Indicator, cette valeur indique combien de la conversation est comprise et ultimement tout ce qui compte. Les unités sont des pourcents, avec 100% étant chaque paquet est reçu, et 0% signifie qu'aucun paquet n'est reçu.

Considérez que vous avez une conversation dans une pièce calme. Votre partenaire parle assez fort pour que vous l'entendiez, alors le RSSI de sa voix est au-dessus de la sensibilité de vos oreilles. Vous allez comprendre la conversation parce que vous entendez chaque mot. C'est un LQI de 100%-- vous recevez 100% des mots. Maintenant imaginez que quelqu'un sonne un klaxon à air juste au milieu d'une phrase. Le RSSI est toujours au même niveau, vous entendez encore ce que vous pouviez distinguer au même volume, vous avez manqué un mot alors le LQI est plus bas. Plus le volume de la conversation est proche du niveau de bruit d'arrière-plan dans la pièce, plus la chance est grande que vous manquiez un mot à cause de ça se mélangeant au bruit d'arrière-plan et abaissant votre LQI. Rappelez-vous, le LQI est tout ce qui compte. Votre partenaire pourrait crier aussi fort qu'il veut mais si vous pouviez entendre chaque mot de toute façon, le volume n'importe pas, vous avez toujours entendu chaque mot.

## Lequel me concerne ? {#which-do-i-care-about}

Les deux en réalité. Le LQI est le plus important parce que vous ne pouvez pas voler si vous ne recevez pas de paquets. Le RSSI est important parce qu'il vous dit à quel point vous êtes proche du récepteur radio ne pouvant pas du tout recevoir de paquets. Je dirais si vous n'en avez qu'un, choisissez le LQI, parce que ceci vous dit quel pourcentage de paquets passe et vous pouvez prendre la décision si ce n'est pas assez. Ce que vous ne pouvez pas dire depuis le LQI seul est quand ce nombre va tomber d'une falaise, et ceci pourrait arriver *extrêmement* vite parce que vous atteignez la limite de sensibilité RSSI.

## Limite de sensibilité RSSI {#rssi-sensitivity-limit}

Ceci est la valeur RSSI théorique la plus basse qui peut être distinguée par le récepteur radio. Elle est affichée à côté du débit de paquets dans le script ELRS.lua, car les débits de paquets et bandes de fréquence différents ont des limites de sensibilité différentes. Les débits plus bas sont plus sensibles, -123dBm pour 25Hz 915MHz jusqu'à -105dBm pour 500Hz 2400MHz. Ceci vous donne la limite que vous savez que vous ne pouvez pas voler en dessous.

Une valeur d'avertissement sensée est 5-10dBm plus haute que la limite de sensibilité montrée dans les [Indexes de mode RF](#rf-mode-indexes-rfmd) (p. ex. 250Hz=-108dBm, alors -103dBm à -98dBm pour l'alarme).

## Canal RSSI {#rssi-channel}

RSSI et LQI sont inclus déjà dans le protocole utilisé pour communiquer au contrôleur de vol, alors le "RSSI Channel" sur l'onglet Receiver devrait être défini à Disabled. RSSI_ADC  / "Analog RSSI input" sur l'onglet Configuration devrait aussi être désactivé.

## Champs OSD RSSI disponibles {#available-rssi-osd-fields}

* **RSSI dBm** - Ceci est la vraie valeur RSSI dont nous avons parlé ici, et est disponible sur Betaflight après 4.1 (?) et iNav après 2.6 (?)
* **Link Quality** - Ceci est le LQI discuté ici, et a les mêmes exigences de version. Les affichages de Betaflight et iNav (option LQ TYPE2) ajoutent le mode RF à ceci aussi, p. ex. `7:100` signifie le mode 7 = 250Hz et 100% LQI.
* **RSSI Value** - Ou parfois juste **RSSI**. Ceci est la vieille valeur de Signal Strength en unités indéfinies à laquelle tout le monde est habitué sans idée de quelle valeur est bonne ou quelle valeur est trop mauvaise. Quelle valeur vous verrez réellement ici varie, même sur ExpressLRS, et est couverte dans la section [champ OSD RSSI Value](#rssi-value-osd-field). Il n'est pas recommandé d'utiliser ce champ à moins que vous deviez (p. ex. DJI).

## Champ OSD RSSI Value {#rssi-value-osd-field}

Ce qui apparaît dans le champ RSSI Value est basé sur ce qui est sélectionné comme le RSSI Channel car ExpressLRS envoie aussi le LQI et le RSSI comme canaux (AUX11/ch15 et AUX12/ch16 respectivement). Il est meilleur d'utiliser les champs OSD dBm ou LQ au lieu de celui-ci si vous le pouvez. Les utilisateurs DJI sont forcés d'utiliser ceci à cause de ça étant le seul champ supporté par leur OSD. Les changements au RSSI Channel dans Betaflight requièrent un redémarrage pour prendre effet.

* Disabled est défini comme le champ "RSSI Channel" dans Betaflight - Affiche le RSSI dBm échelé comme un pourcentage de -130dBm à 0dBm. Non recommandé puisque quel pourcentage de 130 est la limite de sensibilité pour votre débit sélectionné ? Des maths !
* AUX11/ch15 est défini comme le "RSSI Channel" - Simplement le LQI bien que la valeur pourrait être légèrement fausse à cause de l'arrondi.
* AUX12/ch16 est défini comme le "RSSI Channel" - Affiche le RSSI dBm échelé comme un pourcentage depuis la limite de sensibilité actuelle à -50dBm et est un indicateur décent de combien de portée reste avant la falaise de LQI (0 ici = limite de sensibilité).

Dans iNav, le RSSI Value sur l'OSD est appelé RSSI (Signal Strength), et affichera toujours 0. Pour montrer un LQI filtré (par iNav) dans ce champ, définissez le rssi_source à protocol en utilisant la CLI avec `set rssi_source = PROTOCOL`.

## Indexes de mode RF (RFMD) {#rf-mode-indexes-rfmd}
Les OSD rapportent le débit de paquets en utilisant un index au lieu du débit réel, soit comme `RATE:LQ%` ou avec le débit dans le chiffre des centaines tel que `799` où 7 est le RATE et 99 est le LQ%. Les radiocommandes affichent le débit en utilisant l'item de télémétrie RFMD.

![OSD RFMD](../assets/images/OSD_RFMD.png)

=== "ExpressLRS 4.x"
    | RFMD | Band | Lua | Packet Rate | Sensitivity <br/>Limit |
    |--|--|--|--|--|
    | 0 | 900 | 25Hz | 25Hz LoRa | -123dBm |
    | 1 | 900 | 50Hz | 50Hz LoRa | -120dBm |
    | 2 | 900 | 100Hz | 100Hz LoRa | -117dBm |
    | 3 | 900 | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa | -112dBm |
    | 5 | 900 | 200Hz | 200Hz LoRa | -112dBm |
    | 6 | 900 | 200Hz Full | 200Hz 8ch/12ch/16ch LoRa | -111dBm |
    | 7 | 900 | 250Hz | 250Hz LoRa | -111dBm |
    | 10 | 900 | D50 | 50Hz DVDA LoRa  | -112dBm |
    | 11 | 900 | K1000 Full | 1000Hz 8ch/12ch/16ch FSK | -101dBm |
    | 21 | 2.4 | 50Hz | 50Hz LoRa | -115dBm |
    | 23 | 2.4 | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa | -112dBm |
    | 24 | 2.4 | 150Hz | 150Hz LoRa | -112dBm |
    | 27 | 2.4 | 250Hz | 250Hz LoRa | -108dBm |
    | 28 | 2.4 | 333Hz Full | 333Hz 8ch/12ch/16ch LoRa | -105dBm |
    | 29 | 2.4 | 500Hz | 500Hz LoRa | -105dBm |
    | 30 | 2.4 | D250 | 250Hz DVDA FLRC | -104dBm |
    | 31 | 2.4 | D500 | 500Hz DVDA FLRC | -104dBm |
    | 32 | 2.4 | F500 | 500Hz FLRC | -104dBm |
    | 33 | 2.4 | F1000 | 1000Hz FLRC | -104dBm |
    | 34 | 2.4 | DK250 | 250Hz DVDA FSK | -103dBm |
    | 35 | 2.4 | DK500 | 500Hz DVDA FSK | -103dBm |
    | 36 | 2.4 | K1000 | 1000Hz FSK | -103dBm |
    | 100 | X-Band | 100Hz Full | 100Hz 8ch/12ch/16ch LoRa Dual Band | -112dBm |
    | 101 | X-Band | 150Hz | 150Hz LoRa Dual Band | -112dBm |

=== "ExpressLRS 3.x"
    | RFMD | Lua | Packet Rate | Sensitivity <br/>Limit | TX Duration <br/>(us) | TX Interval <br/>(us) |
    |:---:|:---:|:---:|---:|---:|---:|
    | 19 | K1000 Full | 1000Hz | -101dBm | 658 | 1000 |
    | 16 | DK500 | 500Hz | -101dBm | 690 | 1000 |
    | 14 | D50 | 50Hz | -112dBm | 4640.0 | 5000 |
    | 13 | F1000 | 1000Hz | -104dBm | 388.8 | 1000 |
    | 12 | F500 | 500Hz | -104dBm | 388.8 | 2000 |
    | 11 | D500 | 500Hz | -104dBm | 388.8 | 1000 |
    | 10 | D250 | 250Hz | -104dBm | 388.8 | 1000 |
    | 9 | 500Hz | 500Hz | -105dBm | 1507.4 | 2000 |
    | 8 | 333Hz Full | 333Hz | -105dBm | 2374.4 | 3003 |
    | 7 | 250Hz | 250Hz | -108dBm | 3330.0 | 4000 |
    | 6 | 200Hz | 200Hz | -112dBm | 4640.0 | 5000 |
    | 5 | 150Hz | 150Hz | -112dBm | 5891.9 | 6666 |
    | 4 | 100Hz Full | 100Hz | -112dBm | 6690.0 (900) /<br />7605.9 (2.4) | 10000 |
    | 3 | 100Hz | 100Hz | -117dBm | 9280.0 | 10000 |
    | 2 | 50Hz | 50Hz | -120dBm (900) /<br /> -115dBm (2.4) | 19580 (900) /<br /> 10798 (2.4) | 20000 |
    | 1 | 25Hz | 25Hz | -123dBm | 30980 | 40000 |

## Et le SNR ? {#what-about-snr}
SNR signifie ratio signal sur bruit et compare le RSSI dBm au niveau de bruit d'arrière-plan RF et est en unités dB (pas dBm), plus haut est mieux. Noticez que ça compare le niveau de bruit d'arrière-plan et non la limite de sensibilité. La valeur rapportée change pas mal de paquet à paquet et quelles valeurs sont bonnes dépendent du quel débit de paquets est utilisé. La puce RF ne peut qu'approximer le niveau de bruit et ne registre une valeur si haute au-dessus du plancher de bruit menant à cette valeur étant écrêtée. Ajoutez à cela, la modulation LoRa peut réellement recevoir des données sous le plancher de bruit à certain degré.

* Tous les modes FLRC (F1000, F500, D500, D250) rapportent toujours 0 pour le SNR.
* TBS Crossfire _je crois_ rapporte `SNR * 4`-- leurs valeurs peuvent être beaucoup plus hautes.

ExpressLRS utilise un SNR moyenné pour contrôler la puissance dynamique, avec les valeurs basses/hautes suivantes. Le SNR le plus bas possible où un paquet peut encore être reçu est 5-10dB plus bas que la limite "Raise Power".

### Team2.4 {#team24}
| Débit de paquets | SNR "Raise Power" (mauvais) | SNR "Lower Power" (bon) |
|--|--|--|
| 500Hz | 5.0dB | 9.5dB |
| 333Hz Full | 5.0dB | 9.5dB |
| 250Hz | 3.0dB | 8.5dB |
| 150Hz | 0.0dB | 8.5dB |
| 100Hz Full | 0.0dB | 8.5dB |
| 50Hz | -1.0dB | 6.5dB |

### Team900 {#team900}
| Débit de paquets | SNR "Raise Power" (mauvais) | SNR "Lower Power" (bon) |
|--|--|--|
| 200Hz | 1.0dB | 3.0dB |
| 100Hz Full | 1.0dB | 3.0dB |
| 100Hz | 1.0dB | 2.5dB |
| 50Hz | 1.0dB | 1.5dB |
| D50 | 1.0dB | 3.0dB |
| 25Hz | -3.0dB | 0.5dB |

## Jusqu'où puis-je aller en X mW ? {#how-far-can-i-go-on-x-mw}

Très loin ? Cette question est généralement utilisée à la place de la question réelle "Aurai-je un bon signal où je vole ?" ce qui est impossible à répondre.

ExpressLRS 2.4GHz peut aller au-delà de 40km à 250Hz 100mW sur des antennes omnidirectionnelles avec un excellent LQI, ou peut aller 400m avec un LQI moins stellar. De loin le plus grand facteur déterminant la portée maximale est la ligne de vue directe. Bloquer la ligne de vue réduit le RSSI dBm. Quelques arbres ou un bâtiment ne vont pas vous empêcher de voler à cause de l'excellente sensibilité d'ExpressLRS même quand la ligne de vue n'est pas disponible, mais la portée est réduite un peu pour chaque objet physique entre vous et le récepteur. Piloter depuis une position élevée peut éliminer quelques obstacles au sol et fournir un boost mesurable de portée.

Le deuxième plus grand facteur est l'interférence. L'interférence est le martèlement de nos paquets par des sources externes, telles que le WiFi sur 2.4GHz ou d'autres transmissions ISM sur 868/915MHz, et est vue comme une chute de LQI bien avant la limite de sensibilité. Augmenter la sortie de puissance TX n'est généralement pas la solution que vous attendriez, où chaque doublement en puissance de sortie pourrait seulement ajouter 10% à la portée utilisable à cause de l'interférence.

## #Team868/#Team915 ou #Team2.4 {#team868team915-or-team24}

Malheureusement, il y a une erreur de conception à propos de la portée 2.4GHz grâce aux autres protocoles radio sur le marché. ExpressLRS utilise LoRa, qui a eu quelques résultats amazing sur 2.4GHz. Encore, 40km en 100mW 250Hz sur 2.4GHz. Les avantages du 2.4GHz sont que les antennes sont 2.5x plus petites que les antennes 915MHz, et il y a plus de spectre pour qu'ExpressLRS saute autour, ouvrant l'air pour plus de pilotes à la fois. 868/915MHz a bien une pénétration augmentée et est le roi ultime du vol longue portée, mais la différence de pénétration pourrait ne pas être aussi grande que vous pensez. La haute sensibilité des récepteurs ExpressLRS leur permet de voler des endroits où vous ne rêveiriez pas de faire voler des récepteurs 2.4 basés FSK tels que FrSky ACCST/ACCESS, FlySky AFHDS2A, Spektrum DMX, ou Redpine.

## Bruit RF {#rf-noise}

Nous avons tous entendu les histoires de racers allumant son module TBS crossfire full à 2W et causant des gens de fail-safecer pendant une course. Ceci arrive parce que la bande 868/915MHz a une bande passante limitée. La solution pour ceci est d'utiliser un mode basse puissance pendant les courses, ainsi vous ne faites pas sauter personne du ciel. Le 2.4GHz n'a pas ce problème. Flite Test a un record du monde d'avoir [179 avions RC](https://www.guinnessworldrecords.com/world-records/most-rc-model-aircraft-airborne-simultaneously#:~:text=The%20most%20RC%20model%20aircraft,USA%2C%20on%2016%20July%202016) dans le ciel en utilisant 2.4 GHz.

LoRa 2.4GHz peut aussi gérer le bruit WiFi très bien. [Des études](https://link.springer.com/article/10.1007/s11235-020-00658-w) ont été conduites avec la coexistence des bandes WiFi et LoRa.

868/915 n'a pas à s'inquiéter du signal WiFi mais il a à s'inquiéter des tours cellulaires et autre bruit RF. Vous vous battez contre des thermostats, des systèmes d'alarme incendie, des systèmes antifour et n'importe quel autre appareil tournant sur cette bande.
