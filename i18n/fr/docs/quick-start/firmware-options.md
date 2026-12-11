---
template: main.html
description: Configurez vos appareils ExpressLRS comme vous le jugez approprié ! Personnalisez vos récepteurs et modules d'émission selon vos besoins avec les Options de firmware.
---

![Setup-Banner](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/img/quick-start.png)

Cette page vise à expliquer uniquement les options clés du Configurator ExpressLRS dont vous pourriez avoir besoin pour votre configuration initiale. Pour une description complète de **toutes** les options disponibles, consultez la [page User Defines](../software/user-defines.md).

Certaines de ces options sont présentes à la fois sur les targets TX et RX. Il est important que ces options correspondent à la fois au module TX et au récepteur pour qu'ils puissent se binder. `team2400` et `team900` partagent également quelques options et certaines options sont uniques à cette bande de fréquence. Montrées ci-dessous, les options communes disponibles sur les TX `team2400` et `team900` respectivement.

<figure markdown>
![Options TX 2400](../assets/images/ConfigurationOptions2400tx.png)
</figure>

<figure markdown>
![Options TX 900](../assets/images/ConfigurationOptions900tx.png)
</figure>

## Domaines réglementaires {#regulatory-domains}
```
Regulatory_Domain_AU_915
Regulatory_Domain_EU_868
Regulatory_Domain_IN_866
Regulatory_Domain_FCC_915

Regulatory_Domain_ISM_2400
Regulatory_Domain_EU_CE_2400
```
Ceci est relativement simple - activez le domaine réglementaire où vous vous trouvez pour sélectionner la plage de fréquence à utiliser.

Les domaines réglementaires EU sont maintenant conformes LBT !

## Binding Phrase {#binding-phrase}

Saisir une Binding Phrase vous permet de sauter l'étape de binding avec vos récepteurs-- vous voudrez donc la définir. Tout émetteur utilisant la même Binding Phrase se connectera à n'importe quel récepteur avec la même Binding Phrase, donc soyez unique. Limitez-vous à des phrases alphanumériques conformes à l'alphabet latin. Les récepteurs flashés avec des builds de firmware qui n'ont pas la Binding Phrase activée nécessiteront un binding avec la [méthode de binding](binding.md) traditionnelle.

## Options réseau {#network-options}

```
HOME_WIFI_SSID
HOME_WIFI_PASSWORD
```
Définissez ceci pour que le mode "WiFi Update" essaie de se connecter à un réseau WiFi existant en utilisant ces identifiants. Configurez-les avec les paramètres WiFi de l'endroit où vous flasherez votre firmware, pour économiser l'étape de changement de réseau WiFi sur votre ordinateur ou téléphone pendant le processus de flashage. Si l'appareil n'arrive pas à se connecter à ce réseau, il créera son propre réseau.

## Autres options {#other-options}

```
UNLOCK_HIGHER_POWER 
```
Active une puissance de sortie plus élevée pour les appareils qui la supportent, mais ceux-ci pourraient potentiellement fondre pour vous l'offrir. Ne l'activez pas sans d'abord mettre à jour votre système de refroidissement ou vérifier que l'appareil ne surchauffe pas lorsqu'il fonctionne à la puissance choisie.

```
UART_INVERTED
```
Ceci **ne fonctionne que** avec les TX basés sur ESP32. **Presque toutes les radiocommandes** requièrent `UART_INVERTED` activé, comme la FrSky QX7, TBS Tango 2, et RadioMaster TX16S. Pour T8SG V2 ou le firmware Deviation, désactivez ce paramètre.

## Options pour récepteur uniquement {#receiver-only-options}

<figure markdown>
![Options RX 2400](../assets/images/ConfigurationOptions2400rx.png)
</figure>

<figure markdown>
![Options RX 900](../assets/images/ConfigurationOptions900rx.png)
</figure>

!!! attention "Note"
    La configuration des récepteurs doit correspondre à la configuration du module d'émission pour que la synchronisation/le binding ait lieu entre les appareils.

La plupart des options listées ci-dessus pour les modules d'émission s'appliquent également aux récepteurs. Les suivantes sont des options spécifiques aux récepteurs dont vous pourriez avoir besoin.

### Inversion de sortie {#output-inverting}

```
RCVR_INVERT_TX
```
Si vous utilisez un contrôleur de vol qui **seulement** a un pad RXI / SBUS (RX inverseur), activez cette option pour inverser la sortie CRSF du récepteur afin de pouvoir utiliser ce pad. Ceci ne convertit pas la sortie en SBUS, c'est du CRSF inverseur, donc CRSF devrait toujours être le protocole de récepteur sélectionné dans le logiciel du contrôleur de vol. Récepteurs basés sur ESP uniquement.

```
USE_R9MM_R9MINI_SBUS
```
Sur le R9MM/R9Mini uniquement, ceci change la broche utilisée pour émettre le CRSF du récepteur vers les deux broches latérales (A9 et A10) vers la broche étiquetée « SBUS » sur le RX, qui est inverseuse. Similaire à `RCVR_INVERT_TX`, ceci ne convertit pas la sortie au protocole SBUS, donc CRSF devrait toujours être le protocole de récepteur sélectionné dans le logiciel du contrôleur de vol.

## Devrais-je désactiver/activer celles-ci ? {#should-i-turn-these-offon}

```
NO_SYNC_ON_ARM
```
Les paquets de synchronisation émettent un paquet toutes les 5 secondes lorsqu'armé. Laissez cette option désactivée, sauf si le ratio de télémétrie est sur Off, car vous ne pourrez pas vous reconnecter après un failsafe tant que vous serez armé si elle est activée.

```
LOCK_ON_FIRST_CONNECTION
```
Garde le récepteur sur le dernier débit de paquets utilisé en cas de failsafe, au lieu d'essayer chaque débit de paquets pour se reconnecter. Devrait rester activé.

## Liste complète {#full-list}

Pour une liste complète des User Defines, rendez-vous sur la [page User Defines](../software/user-defines.md).

**Terminé ! Il est temps de flasher le firmware sur votre émetteur**
