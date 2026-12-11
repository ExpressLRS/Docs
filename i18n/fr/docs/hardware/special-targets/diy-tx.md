---
template: main.html
description: Construire des modules d'émission ExpressLRS personnalisés basés ESP pour les baies JR et lite.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Matériel personnalisé {#custom-hardware}

L'un des plus grands avantages d'`ExpressLRS` est peut-être le matériel personnalisé !

- 📶 [TX ESP 2.4 GHz personnalisé](#custom-esp-24-ghz-tx-for-jr-module-bay)
- 📡 [TX ESP 2.4 GHz Super Slim personnalisé](#custom-super-slim-esp-24-ghz-tx-for-lite-module-bay)
- ⚡ [TX 900 MHz personnalisé](#custom-900-mhz-tx-not-built-anymore)

### TX ESP 2.4 GHz personnalisé (pour baie de module JR) {#custom-esp-24-ghz-tx-for-jr-module-bay}

Toute l'info sur ce sujet peut être trouvée [ici](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280)

<figure markdown>
![TX personnalisé](../../assets/images/diytx0.jpg){ width=50% }
</figure>

### TX ESP 2.4 GHz Super Slim personnalisé (pour baie de module lite) {#custom-super-slim-esp-24-ghz-tx-for-lite-module-bay}

Le super slim est une évolution du slim. Il utilise le même matériel de base que celui de taille JR. Il est de la même taille qu'un R9M Lite, et s'ajuste dans toutes les radiocommandes avec une baie de module lite telles que la X-Lite, X9 Lite, et Tango 2 (avec l'adaptateur approprié). Le reste de l'info peut être trouvé [ici](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/TX_SX1280_Super_Slim)

<figure markdown>
![TX slim personnalisé](../../assets/images/diytx1.jpg){ width=50% }
</figure>

### TX 900 MHz personnalisé (plus construit) {#custom-900-mhz-tx-not-built-anymore}

Au début, les émetteurs 900 MHz étaient parfois construits DIY. Aujourd'hui ils ne le sont plus. Si vous en avez un, la puissance de sortie max est par défaut de 100mW, mais avec `UNLOCK_HIGHER_POWER`, ceci peut être augmenté à 250mW.

## Guide de firmware du matériel personnalisé {#custom-hardwares-firmware-guide}

[PlatformIO](https://platformio.org/) est un prérequis pour développer du matériel personnalisé.

Les pinouts de matériel pour ExpressLRS sont gardés à [ExpressLRS/targets](https://github.com/ExpressLRS/targets/). Clonez ce repo dans `src/` de votre repo [`ExpressLRS/ExpressLRS`](https://github.com/ExpressLRS/ExpressLRS) - ou, si vous exécutez un build, ceci arrivera automatiquement.

Dans les répertoires `RX` et `TX`, vous pouvez trouver les pinouts et la configuration pour différents agencements stockés comme fichiers JSON.

À l'intérieur de [`targets.json`](https://github.com/ExpressLRS/targets/blob/master/targets.json), il y a listés tous les build targets possibles pour ExpressLRS.

Pour accéder à la configuration de votre target, vous devez ajouter une nouvelle entrée au fichier `targets.json` - imitez la plus proche existante et changez les valeurs pour correspondre à votre matériel. Il est critique que le champ `firmware` corresponde à votre processeur.

![](../../assets/images/targetsFirmwareSelection.png)

Sélectionnez le build target correspondant depuis PlatformIO :

![](../../assets/images/platformioSetEnv.png)

Après que vous exécutez un build, vous devriez être rencontré avec un sélecteur de configuration de matériel et votre nouvelle configuration !

![](../../assets/images/UnifiedConfigurationSelector.png)
