---
template: main.html
description: Un court guide pour contrôler l'erreur de fréquence de l'oscillateur à cristal dans la quantité tolérable.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Principe {#principle}

Les modules TX et RX ExpressLRS génèrent des signaux RF basés sur une source d'horloge externe, telle qu'un oscillateur à cristal (XO). Par exemple, un module ExpressLRS 2.4GHz a une puce transceiver RF SX1280/1281 avec un XO 52 MHz. Théoriquement, le XO est désiré d'être exactement 52 MHz pour générer un signal RF 2.4GHz précis. Cependant, un XO du monde réel a une déviation pour diverses raisons, telles que l'erreur de fabrication et la température ambiante.

Les modules TX et RX du monde réel dévient de la fréquence de référence, dépendamment de la qualité du XO utilisé et de la conception du circuit. Malgré cela, si la différence de fréquence est dans un certain seuil, ils peuvent communiquer entre eux (`paquets fonctionnels #1 et #2` dans la photo). Cependant, la dernière paire TX/RX défaillante ne communiquera pas. Dans ELRS 2.4GHz@500Hz, le seuil est autour de 190 kHz.

<figure markdown>
![mismatch de fréquence TX/RX](https://user-images.githubusercontent.com/12195507/155923027-7eda810e-d874-432e-ac87-7833870f50f9.png)
</figure>

Ceci problème pourrait affecter les unités 2.4GHz et 900MHz. Pour compenser ceci, les modules 900MHz font la correction de fréquence en ligne, qui tune la fréquence RX automatiquement à l'unité TX une fois connectée. Même dans ce cas, si l'erreur de fréquence TX/RX est trop grande pour faire n'importe quelle connexion,  la correction de fréquence n'aidera pas. Les modules 2.4GHz sont plus vulnérables à l'erreur de fréquence parce qu'ils ne peuvent pas faire de correction de fréquence à cause de quelques problèmes techniques, ce qui a des risques d'une chute de connexion à cause de la dérive de fréquence du changement de température de l'unité.

### Recommandation aux fabricants de matériel ELRS {#recommendation-to-elrs-hardware-manufacturers}

 - POUR SX1280/1281, **UTILISEZ XO 52 MHZ NOTÉ 10 PPM TOLÉRANCE, 10 PF CAPACITANCE DE CHARGE.**
 - N'ajoutez pas de condensateurs de charge extra inutiles. Si vous ajoutez les caps extra pour le fine-tune de fréquence, veuillez **VÉRIFIER LA PRÉCISION DE FRÉQUENCE AVEC VOTRE PRODUIT FINAL** (pour chaque nouveau batch). La procédure détaillée est décrite dans ce document.

### La solution ultime -- TCXO {#the-ultimate-solution-tcxo}
TCXO (Temperature Compensated Crystal Oscillator) est un genre spécial d'oscillateur à cristal, qui équipe un circuit de compensation de température à l'intérieur du package. Malheureusement, TCXO ne pourrait pas être un remplacement drop-in pour un XO normal, car il requiert un circuitage additionnel et requiert une redesign du module. Veuillez vous référer au design de référence SX1280 (partie 15.2, Application Design "with optional TCXO") pour appliquer.

L'avantage du TCXO sur un XO normal est sa précision et stabilité de fréquence. Généralement, la tolérance de fréquence d'un TCXO est <2 ppm, tandis que l'erreur d'un XO *bon* est limitée à environ 10 ppm. Tandis qu'un XO bon est totalement bien pour les opérations ELRS (il peut tolérer jusqu'à 50 ppm d'erreurs relatives), un TCXO pourrait être une silver bullet pour éliminer le problème d'offset de fréquence entièrement.

## Mesure de l'erreur de fréquence {#frequency-error-measurement}

Jusqu'à maintenant, nous avons établi deux façons de mesurer l'erreur de fréquence XO : 

- Absolue 
- Relative

### Mesure de l'erreur absolue XO (pas pour tout le monde) {#measuring-absolute-xo-error-not-for-everyone}

!!! note "Note"
    Cette procédure requiert un instrument spécial, qui n'est pas attendu d'un utilisateur ELRS régulier.

La branche `master` ELRS actuelle (après PR #1785) équipe un mode test-tone. Après avoir flashé une unité TX/RX avec la branche `master`, entrez en mode mise à jour WiFi, et accédez à `http://10.0.0.1/cw.html` qui devrait ressembler à la figure ci-dessous :

<figure markdown>
![Une page WebUI pour le mode de test d'onde continue](https://user-images.githubusercontent.com/512740/185773219-9e2488d1-f889-4b93-b616-5060e1a14020.png){ width=90% }
</figure>

En cliquant le bouton `START CONTINUOUS WAVE`, l'unité générera une onde continue à 2440 MHz. En mesurant la fréquence de sortie avec un analyseur de spectre (p. ex., HackRF SDR), vous pouvez déterminer comment le XO dévie de la fréquence de référence (2440 MHz). Dans les 20 ppm (=~50 kHz) d'erreur absolue sur toute la température de fonctionnement de travail (de -20 à 85 degC) est attendu pour une bonne unité. Jusqu'à 40 ppm d'erreur (=~100 kHz) est acceptable.

Attention : n'utilisez pas le mode Continuous Wave pour des périodes plus longues pour éviter l'échauffement excessif de l'unité RF.

### Mesure de l'erreur XO relative entre une paire TX-RX {#measuring-relative-xo-error-between-a-tx-rx-pair}

Vous aurez besoin d'utiliser "Manual mode" dans le configurateur pour activer un mode de débogage spécial. En plus de ce flag de mode de débogage, vous devriez ajouter n'importe quels autres user defines dont vous avez besoin pour que votre TX/RX se connecte (vérifiez la [section user defines](https://www.expresslrs.org/3.0/software/user-defines/)).

Par exemple, ceci pourrait ressembler à ceci (ce qui est safe de juste copy-paster en général) :

<figure markdown>
![configurator manual_mode avec freq_correction](https://user-images.githubusercontent.com/12195507/186746505-208589a7-9aae-479f-99c8-014d0514cdf7.png)
<figcaption>Mode Manuel du Configurator</figcaption>
</figure>

```
-DMY_BINDING_PHRASE="frequency_test"
-DRegulatory_Domain_ISM_2400
-DLOCK_ON_FIRST_CONNECTION
-DUART_INVERTED
-DAUTO_WIFI_ON_INTERVAL=60
-DDEBUG_FREQ_CORRECTION
```

#### Procédure {#procedure}

 - En utilisant le configurateur et les user defines, incluez le define `-DDEBUG_FREQ_CORRECTION` pour les builds **TX ET RX** de n'importe quelle version d'ELRS au-delà de v3.0.0 (c.-à-d. V3.0.0 RC2)
 - Après avoir chargé le nouveau firmware sur les deux TX et RX, allez à l'écran de télémétrie dans vos paramètres de modèle du côté TX. Notez la valeur "RSNR". Ceci est la différence relative entre vos horloges TX et RX.
 - *Plus cette valeur est proche de 0, mieux c'est !*. Négatif signifie que l'horloge RX est plus lente que TX, et positif signifie qu'elle est plus rapide.
 - +/- 20 ticks (~30 kHz d'offset) est presque parfait. +/-60 ticks (~95 kHz) seront probablement encore complètement bien, bien que pas idéal. +/-70 ticks et plus est marginal et pourrait être bien, mais vous devriez être prudent.
 - La paire TX-RX peut communiquer jusqu'à environ 110 ticks (~170 kHz). Cependant, parce que vous voudrez une marge de sécurité, N'UTILISEZ PAS les engrenages avec +/-90 ticks d'erreur.

#### Mesure des ticks {#measuring-ticks}

La valeur de tick qui est apparue dans le champ RSNR est une valeur échelonnée de l'offset de fréquence, et voici la formule de conversion :

> $Freq_{kHz} = Tick \times 1.575$

Par exemple, si vous avez eu la valeur de tick de 30, l'offset de fréquence entre votre TX et RX est $30 \times 1.575 = +47.25_{kHz}$, et ceci signifie que votre récepteur génère 47.25 kHz de fréquence plus haute que votre TX.

#### Mesure de l'erreur absolue {#measuring-absolute-error}

Quand une unité dans la paire mesurée utilise TCXO avec une bonne tolérance d'erreur (désirablement <1 ppm) comme source d'horloge SX1280, les ticks mesurés représenteront l'erreur absolue de l'unité counterpart.

## Échantillons de mesure d'erreur TX/RX ELRS {#elrs-txrx-error-measurement-samples}

Nous avons mesuré la déviation de fréquence des modules RX de divers fabricants et échantillons, en utilisant la méthode absolue mentionnée ci-dessus. Dans le graphique, 0 est la fréquence de référence, et la quantité de déviation de fréquence est montrée comme les barres. Plus proche de zéro est mieux. Plus de 200 kHz de déviation est considéré comme *hors tolérance*. 
Veuillez noter que ce ne sont que quelques échantillons acquis par les devs, qui pourraient ne pas représenter les batches complets du produit.

<figure markdown>
![Un graphique à barres des erreurs de fréquence de divers modules TX et RX](https://user-images.githubusercontent.com/12195507/163925580-58e2366f-e2ff-4cf5-aa56-9feb324f1086.png)
</figure>

Il y a quelques points intéressants dans le graphique.

1 Les trois échantillons de JHEMCU ont significativement dévié plus que les autres fabricants. Un module TX à la fréquence de référence ne se binadera pas à `JHEMCU #3 (barres jaunes)`. Aussi, un module TX avec une légère déviation de fréquence positive ne se binadera pas à `JHEMCU #1 et #2` non plus.
2 La température ambiante change la fréquence de fonctionnement d'un module. Dans le graphique, `Jumper Aion RX (barres bleues)` et `JHEMCU #3 (barres jaunes)` ont été refroidis et chauffés, et leurs fréquences de fonctionnement ont changé autour de +- 50 kHz.
3 Quelques fabricants ont ajouté des condensateurs de charge extra au XO, ce qui a abaissé leurs fréquences de fonctionnement. Dans ce graphique, les modules Matek (barres rose et verte) et Jumper (barres bleues) ont été expédiés avec les caps de charge extra. Les retirer a décalé la fréquence vers le côté plus haut.
4 Les erreurs de fréquence globales ont tendance à se décaler vers le côté négatif. Ceci pourrait être causé par l'utilisation de XO conçu pour une charge de 8pF, tandis que la capacitance de charge interne du SX1280 est de 10 pF.

Pour conclure, l'erreur de fréquence XO est inévitable. Cependant, une conception de circuit soigneuse et des pièces de bonne qualité peuvent contrôler l'erreur dans la quantité tolérable.

Juste pour noter, nous avons eu quelques cas de mismatching comme suit :

 * Les unités **JHEMCU** (qui sont rebrandées et vendues comme **Flywoo, HiYounger** aussi) SP24S et EP24S ont fréquemment rapporté de ne pas pouvoir se binader. (Leurs unités testées ici sont mauvaises aussi)
 * Quelques cas ont été rapportés que les unités **Matek R24-D, R24-S**, et **Jumper Aion RX Mini** n'étaient pas capables de se binader avec certains TXes (p. ex., HappyModel ES24TX Pro). Retirer les caps additionnels autour du XO 52 MHz a résolu le problème.

<figure markdown>
![La position des deux caps à retirer](https://user-images.githubusercontent.com/45789971/148380518-4cf323d7-7741-4081-83c8-5e438a97b62d.png)
<figcaption>Caps à retirer</figcaption>
![jumper_aion_caps](https://user-images.githubusercontent.com/12195507/157823663-4f2f8982-0b6d-4626-b4c6-15ba4c24ffed.png)
<figcaption>Caps Jumper Aion</figcaption>
![flywoo_caps](../assets/images/SimoneFrascarelli.jpg){ width=40% }
<figcaption>Caps Flywoo</figcaption>
</figure>

### Vidéo comment-faire {#how-to-video}

Vous pouvez aussi suivre la vidéo ci-dessous qui aide à fixer l'Erreur de fréquence RX ELRS en retirant les caps extra.

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/gLLw2dC4Vt8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## Remerciements {#acknowledgment}

La documentation de l'erreur de l'oscillateur à cristal n'aurait pas été possible sans le travail et l'effort énorme de [@SunjunKim](https://github.com/SunjunKim)
