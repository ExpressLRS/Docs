---
template: main.html
description: L'Init Rate ExpressLRS ou le débit de paquets que le récepteur va commencer à vérifier pour le paquet Sync.
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

### Qu'est-ce qui est arrivé à l'option Init Rate Lua ? {#what-happened-to-the-lua-init-rate-option}

L'option Lua de récepteur `Init Rate` a été retirée dans ExpressLRS 3.4 en faveur du stockage automatique de l'Init rate.

### Qu'est-ce que l'Init Rate ? {#what-is-init-rate}

Au démarrage, le récepteur écoutera pour le paquet Sync en commençant par le mode RF ou le débit de paquets le plus rapide, jusqu'au plus lent, puis cyclote, jusqu'à ce qu'il finisse par se Syncer et se Binader.  L'`Initialization Rate` contrôle le débit de paquets que le récepteur va commencer à vérifier pour le paquet Sync ce qui peut permettre une connexion quasi-instantanée quand le récepteur est allumé.

L'Init Rate est stocké quand une connexion est établie à partir d'ExpressLRS 3.5.6 et aucune étape plus avancée n'est requise. Cependant, dans ExpressLRS 3.4.x et la plupart des 3.5.x, l'Init Rate est à la place stocké quand une connexion se termine et requiert l'une des étapes extra ci-dessous pour verrouiller l'Init Rate.

### Définition de l'Init Rate (avant ExpressLRS 3.5.6 seulement) {#setting-init-rate-before-expresslrs-356-only}

#### Méthode 1 : Switch vers le débit {#method-1-switch-to-rate}

* Allumez à la fois un récepteur et un émetteur et attendez qu'ils se connectent sur n'importe quel débit de paquets.
* Sur l'émetteur, sélectionnez le débit de paquets pour définir l'Init Rate du récepteur à.
  * **NOTE** le débit de paquets doit réellement changer pour que le réglage soit envoyé. Cela signifie qu'il faut changer de débit, puis revenir au débit souhaité si le récepteur y est déjà connecté.
* Le récepteur failsafe brièvement quand changeant de modes de paquets et sauvera le débit cible.

Le récepteur va maintenant démarrer au débit sélectionné au prochain démarrage.

#### Méthode 2 : Extinction de l'émetteur {#method-2-transmitter-power-off}

* Allumez l'émetteur et sélectionnez le débit de paquets pour définir l'Init Rate du récepteur à.
* Allumez le récepteur et attendez qu'il se connecte. La LED sur le récepteur devrait être allumée fixe / ne pas clignoter.
* Éteignez l'émetteur avec le récepteur toujours connecté, en contournant n'importe quels avertissements EdgeTX en chemin.
* Le récepteur devrait failsafecer et la LED va commencer à clignoter à nouveau.

Le récepteur va maintenant démarrer au débit sélectionné au prochain démarrage.
