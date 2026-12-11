---
template: main.html
description: Des contrôleurs de vol tout-en-un ont été sortis avec des récepteurs ExpressLRS utilisant la connexion SPI.
---

![HW Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

!!! note "Modes RF supportés"
    Les récepteurs SPI **NE supportent PAS** les modes D(D250, D500), F(F500, F1000) et Full Res(100Hz Full Res, 333Hz Full Res) (débits de paquets) et donc ne se binderont pas ou se synchroniseront pas avec un module TX dans aucun de ces modes.

    Vous devez utiliser l'un de ces débits de paquets avec un récepteur SPI : 50Hz, 150Hz, 250Hz, 500Hz.
	
	**Mise à jour** Betaflight 4.5.1 et plus récent supportent maintenant les modes FLRC (F500,F1000) pour les récepteurs SPI. F1000 n'est *pas* recommandé pour les FC avec des MCU F411. 

Quelques contrôleurs de vol et AIOs ont été sortis avec des récepteurs ExpressLRS embarqués utilisant SPI au lieu d'un UART régulier. Ceci signifie que vous pouvez construire un whoop ou un rig nano longue portée plus compact et léger sans le besoin d'un récepteur externe. Plus de ces contrôleurs de vol arrivent dans les magasins.

Parce que le code ExpressLRS est "cuisiné dans" le firmware du contrôleur de vol au lieu d'utiliser un second microcontrôleur, ceux-ci ne peuvent pas être mis à jour de la même façon que les récepteurs externes basés UART sont mis à jour. 

!!! info "NOTE"
    Vous ne pouvez pas utiliser l'ExpressLRS Configurator pour mettre à jour ces FCs. Vous devez mettre à jour le logiciel du contrôleur de vol, p. ex. Betaflight.

La compatibilité du récepteur SPI avec ExpressLRS v3.x *requiert* que votre contrôleur de vol soit flashé avec [Betaflight 4.4.0](https://github.com/betaflight/betaflight/releases/tag/4.4.0) ou plus récent. Si vous exécutez [Betaflight 4.3.0](https://github.com/betaflight/betaflight/releases/tag/4.3.0) ou [Betaflight 4.3.1](https://github.com/betaflight/betaflight/releases/tag/4.3.1), votre récepteur ne fonctionnera qu'avec ExpressLRS v2.x. Veuillez mettre à jour vers Betaflight 4.4 ou plus récent pour la compatibilité ExpressLRS v3.x. 


En préparation pour la mise à jour, vous devriez sauvegarder une copie de votre dump `diff all`. Simplement allez dans l'onglet CLI du Betaflight Configurator et exécutez la commande `diff all` puis appuyez sur enter. Un paquet de texte apparaîtra à l'écran. Au bas de la page, cliquez le bouton **Save to File** et naviguez vers le dossier où vous voulez que le fichier soit sauvé. Enfin cliquez `Save` après avoir noté le dossier et le nom de fichier du fichier texte. Vous aurez besoin de naviguer vers ce fichier plus tard, de plus si vous avez déjà personnalisé vos paramètres sur le contrôleur de vol, comme les rates, le PID tune, l'OSD.

En utilisant le [Betaflight Configurator](https://github.com/betaflight/betaflight-configurator/releases) le plus récent, naviguez vers `Firmware Flasher` et sélectionnez la [release Betaflight](https://github.com/betaflight/betaflight/releases/) la plus récente. Dépendamment de votre carte AIO, le target différera. Les targets Betaflight pour les FC avec des récepteurs SPI se termineront généralement en `SX1280`. Exemples :

* Happymodel AIO: `CRAZYBEEF4SX1280`
* BetaFPV AIO: `BETAFPVF4SX1280`

Si votre modèle de contrôleur de vol n'est pas dans la liste ci-dessus, consultez votre fabricant de contrôleur de vol pour les détails.

!!! info "NOTE"
    Le Happymodel Mobula6 900MHz AIO avec le CrazyF4 ELRS FC (Target : CRAZYBEEF4DX) n'utilise pas un récepteur ExpressLRS SPI. Vérifiez la page pour [ES915RX](../quick-start/receivers/hmes900.md#updating-your-receiver-firmware-es915rxes868rx) à la place.
    
    De même, le [v2.0 BetaFPV F4 1S 5A](https://betafpv.com/collections/brushless-flight-controller/products/f4-1s-5a-aio-brushless-flight-controller-elrs-2-4g) vient avec un récepteur ExpressLRS embarqué basé UART et n'utilise pas l'implémentation ExpressLRS SPI. Utilisez le target d'appareil `BETAFPV AIO 2400 RX`.

Si vous utilisez Windows et le flashage échoue à démarrer, vous pourriez avoir besoin de corriger les pilotes en utilisant un outil comme [ImpulseRC Driver Fixer](https://github.com/ImpulseRC/ImpulseRC_Driver_Fixer). Ces outils et d'autres pilotes sont aussi linkés dans l'onglet Welcome du Betaflight Configurator.

<figure markdown>
![paramètres BF](../assets/images/BetaflightConfiguratorTools.png)
</figure>

Une fois flashé, vous aurez besoin de vous connecter et restaurer les paramètres depuis le `diff all` que vous avez sauvé. Allez dans l'onglet CLI du Betaflight Configurator et appuyez sur le bouton "Load From File". Sélectionnez le fichier `diff all` que vous avez fait précédemment et appuyez sur execute. S'il y a eu des erreurs, vous aurez besoin de taper manuellement la commande `save` et appuyer sur enter. Le Betaflight Configurator devrait se déconnecter. Après reconnexion, passez en revue vos paramètres Betaflight (par exemple le Receiver Type et le Protocol dans l'onglet Receiver ; ceci devrait être défini à `SPI Receiver`, avec Provider comme `ExpressLRS`).

Depuis Betaflight 4.4 (avec la version 10.9.0 du Betaflight Configurator ou plus récente), votre Binding Phrase ExpressLRS peut être défini directement sur l'onglet receiver dans le Betaflight Configurator.

<figure markdown>
![paramètres BF](../assets/images/SPIReceiverSetupBF4.4.png)
</figure>
Configuration appropriée de l'onglet Receiver de Betaflight pour les récepteurs SPI ExpressLRS. Le Receiver Mode (1) devrait être défini à SPI RX. Le SPI Bus Receiver Provider (2) devrait être défini à EXPRESSLRS. Entrez votre binding phrase dans la boîte (3) et elle sera convertie en octets UID (4) et sauvée dans votre config Betaflight. Vous pouvez aussi saisir cette opportunité pour activer la Telemetry (5) si désiré, et vous assurer que RSSI_ADC (6) et RSSI Channel (7) sont désactivés comme illustré. 

## Procédures de binding alternatives {#alternate-binding-procedures}

Il y a deux façons de binder le récepteur, comme illustré ci-dessous

### Binding par bouton {#button-binding}

Mettez le récepteur en mode binding en utilisant n'importe laquelle de ces procédures :

- Bouton "Bind" dans le Betaflight Configurator, page Receiver (si ne peut pas être trouvé, mettez à jour le firmware Betaflight).
- En utilisant la CLI, tapez `bind_rx` et appuyez sur enter une fois.
- Appuyez sur le bouton de binding du contrôleur de vol.
- En utilisant la CLI, tapez `set expresslrs_uid = 0`, appuyez sur enter une fois, puis sauvez et redémarrez

Une fois que le récepteur SPI est en mode Bind (indiqué par deux clignotements immédiats suivis d'une courte pause), exécutez le [script Lua ExpressLRS](../quick-start/transmitters/lua-howto.md) dans votre radiocommande et appuyez sur l'option `Bind`. Le RX et le TX devraient maintenant être binés (indiqué par une LED FIXE sur le contrôleur de vol).

**Veuillez respecter l'ordre, RX d'abord, TX deuxième.**

Tutoriel vidéo (merci à @JyeSmith) :

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/U2sxqx2oT4k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

### Binding Phrase par CLI {#binding-phrase-via-cli}

La binding phrase est hashée en 6 octets représentés comme des nombres. Ces 6 octets sont référés comme les octets UID. 
Les octets UID sont entrés dans la CLI Betaflight pour le binding. Veuillez [regarder ci-dessous](#setting-binding-phrase) pour les instructions. 

!!! info "NOTE"
    Lorsque vous compilez via l'ExpressLRS Configurator ou VS Code, notez les octets UID dans le log de compilation. Vous pouvez aussi utiliser le [générateur ci-dessous](#uid-byte-generator) pour récupérer vos octets UID depuis votre binding phrase.

<figure markdown>
![Chaîne UID](../assets/images/UIDsource.png)
</figure>

#### Générateur d'octets UID {#uid-byte-generator}

Binding Phrase :

<div class="bp-wrapper">
  <input class="md-input bp-input" type="text" placeholder="expresslrs" />
</div>

!!! info "Pas de mise à jour ?"
    Si les champs ci-dessous ne se mettent pas à jour quand vous tapez votre binding phrase ci-dessus, rafraîchissez ou rechargez cette page dans votre navigateur.

Octets UID
```
```

### Model ID {#model-id}

Afin de définir ou récupérer le Model ID actuel depuis Betaflight vous avez besoin d'utiliser la CLI :
- Définir un nouveau Model ID : `set expresslrs_model_id = N`
- Obtenir le Model ID actuel : `get expresslrs_model_id`

#### Définition de la Binding Phrase {#setting-binding-phrase}
Alllez à la CLI Betaflight et entrez les commandes suivantes.
```
```

<script type="text/javascript" src="//unpkg.com/crypto-js@4.1.1/crypto-js.js"></script>
<script type="text/javascript">
  window.addEventListener("load", (event) => {
    initBindingPhraseGen();
  });
</script>

Comme montré ci-dessus, le Betaflight Configurator 10.9.0 supporte aussi l'entrée de la Binding Phrase directement dans l'onglet Receiver. Ça générera les octets UID pour vous. Cliquer `Save and Reboot` sauvera la Binding Phrase dans la configuration du contrôleur de vol.

!!! note "Modes RF supportés"
    Les récepteurs SPI **NE supportent PAS** les modes D(D250, D500), F(F500, F1000) et Full Res(100Hz Full Res, 333Hz Full Res) (débits de paquets) et donc ne se binderont pas ou se synchroniseront pas avec un module TX dans aucun de ces modes.

## Remerciements {#acknowledgments}

L'implémentation SPI ExpressLRS n'aurait pas été possible sans le travail et les efforts énormes des développeurs suivants :

- Paweł Stefanski ([@phobos-](https://github.com/phobos-))
- Dominic Clifton ([@hydra](https://github.com/hydra))
- Hans Christian Olaussen ([@klutvott123](https://github.com/klutvott123))
- Steve Evans ([@SteveCEvans](https://github.com/SteveCEvans))
- ctzsnooze ([@ctzsnooze](https://github.com/ctzsnooze))
