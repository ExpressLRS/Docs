---
template: main.html
description: ExpressLRS supporte la sortie PWM sans le besoin de convertisseurs.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

ExpressLRS supporte maintenant la sortie PWM directe depuis les récepteurs. Cette documentation se réfère seulement aux récepteurs avec la sortie PWM native, pas aux récepteurs attachés à des convertisseurs CRSF vers PWM externes tels que le [CRServoF](https://github.com/CapnBry/CRServoF/) ou le [Matek CRSF-PWM-C](http://www.mateksys.com/?portfolio=crsf-pwm).

## Mapping de canaux et failsafe {#channel-mapping-and-failsafe}
Le mapping de canaux par défaut est direct : CH1 depuis le TX va à PWM Output 1, CH2 à Output 2, etc. Pour changer ceci sur les récepteurs basés ESP, allowez le récepteur à entrer en mode WiFi puis utilisez le WebUI pour configurer le mapping. N'importe quel canal d'entrée peut être mappé à n'importe quel canal de sortie, et la même entrée peut être utilisée pour autant de sorties que désiré. AUX1/CH5 est toujours 1-bit, alors vous voudrez probablement changer ce mapping à un canal avec plus de résolution.

<figure markdown>
![default PWM Output webui](../assets/images/web-pwmoutput.png)
<figcaption>PWM Output WebUI</figcaption>
</figure>

Les valeurs de failsafe sont définies en utilisant cette UI aussi avec des valeurs qui peuvent varier de 988us à 2012us. Le failsafe est entré si le récepteur est connecté et que la Link Quality (LQ) descend à 0, ou 1 seconde s'est passée sans qu'un paquet de canaux valide soit reçu, peu importe ce qui vient en premier. Au démarrage, aucune impulsion n'est générée jusqu'à ce qu'un émetteur se connecte, permettant la calibration de gaz ESC avec la méthode standard "montez le gaz avant de connecter". La valeur de failsafe par défaut est 1500us pour tous les canaux excepté Output 3, qui a 988us par défaut.

## Résolution de canal {#channel-resolution}
La sortie PWM est toujours soumise à la résolution du protocole ELRS, ce qui signifie que par défaut il y a encore seulement 4x canaux pleine résolution (10-bit CH1-CH4) et 8x canaux de switch (CH5-CH12). Pour la meilleure résolution sur les canaux de switch, utilisez `Switch Mode: Wide` et un `TLM Ratio` de `1:8` à `1:256` pour la résolution de canal de switch 7-bit (128 pos). Les TLM Ratios plus hauts (1:2 et 1:4) sont réduits à la résolution 6-bit (64 pos). Rappelez-vous que les canaux de switch sont envoyés un par paquet en mode Wide, prenant 8 paquets pour envoyer les 7 canaux (p. ex. mode 150Hz 1:64 = updates à 18.657Hz vers CH6-CH12). AUX1/CH5 est envoyé dans chaque paquet dans tous les modes de switch mais est seulement 1-bit (2-pos). Voir [Configs de switch](https://www.expresslrs.org/software/switch-config/) pour plus d'informations.

!!! hint "Modes de switch pleine résolution"
	ELRS v3 supporte maintenant les [modes de switch full-res](https://www.expresslrs.org/software/switch-config/#full-resolution-switch-configuration-modes), qui fournissent 8, 12, ou 16 canaux pleine résolution (10-bit) à 100Hz (900MHz et 2.4GHz) ou 333Hz (2.4GHz seulement). Pour les récepteurs PWM avec plus de 4 canaux, il est recommandé d'utiliser l'un des modes full-res pour la meilleure performance. 

## Modes de sortie supportés {#supported-output-modes}
Les récepteurs ELRS supportent les modes de sortie PWM suivants :

* Fréquences de sortie PWM : 50Hz, 60Hz, 100Hz, 160Hz, 333Hz, 400Hz
* Largeur d'impulsion normale (988-2012us - centre 1500us), largeur d'impulsion étendue (885-2115us - centre 1500us), et aussi des servos demi-largeur d'impulsion (494-1006us - centre 750us)
* PWM Duty Cycle 10kHz 0-100% (p. ex. pour piloter un FET de moteur brushed)

En plus de ceci, les sorties peuvent aussi être définies à :

* Binaire On/Off (sortie de signal High/Low)
* DSHOT300 (pour piloter les ESCs de moteurs brushless ; récepteurs basés ESP32 seulement)


## Sortie série {#serial-output}
Les récepteurs PWM peuvent aussi sortir n'importe quel [protocole série](https://www.expresslrs.org/software/serial-protocols/) supporté, tel que CRSF ou SBUS. [Sélectionnez le protocole de sortie désiré](https://www.expresslrs.org/software/serial-protocols/#receiver-protocol-selection) en utilisant le lua ELRS, ou sur l'onglet Model dans le WebUI du récepteur. 
Les broches par défaut utilisées pour la sortie série varient par récepteur. Si votre récepteur a un port série dédié (p. ex. RadioMaster ER6, ER8, ER8G(V)), la sortie série sera sur ce port. Sinon, [vérifiez l'onglet Model](https://www.expresslrs.org/software/serial-protocols/#pwm-receiver-serial-pin-selection) dans le WebUI du récepteur pour voir quelles broches peuvent être mappées à Serial TX et RX (généralement Ch2 et Ch3). 

<figure markdown>
![RadioMaster ER6 Serial Output](../assets/images/ER6-serial.png)
<figcaption>JST-GH Serial Port on RadioMaster ER6 PWM Receiver</figcaption>
</figure>

!!! warning "Mapping de sortie avancé"
	Les utilisateurs avancés peuvent remapper les sorties série, I2C, et PWM à n'importe quelle broche disponible en utilisant la page hardware.html dans le WebUI du récepteur. Veuillez demander sur le [Discord ELRS](https://discord.gg/dS6ReFY) si vous avez besoin d'aide pour configurer un mapping de sortie de récepteur non-standard. 
