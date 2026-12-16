---
template: main.html
description: Vous êtes bloqué dans la configuration d'ExpressLRS ? Laissez-nous vous aider ! Voici quelques astuces de dépannage pour sortir de l'impasse.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Dépannage général {#general-troubleshooting}
    
### <span class="custom-heading" data-id="1">Mon RX et TX sont binés, mais le FC ne répond pas aux entrées, et je ne vois que 10 capteurs de télémétrie</span> {#my-rx-and-tx-are-bound-but-fc-is-not-responding-to-inputs-and-i-can-only-see-10-telemetry-sensors}

??? Note "Mon RX et TX sont binés, mais le FC ne répond pas aux entrées, et je ne vois que 10 capteurs de télémétrie"
    Vérifiez que vous avez câblé le récepteur correctement et que les fils RX et TX ne sont pas inversés.
    
    Aussi, vérifiez que vous avez la configuration SerialRX correcte. Vous pourriez vouloir revisiter la page [Configuration du FC](receivers/configuring-fc.md#serial-rx-setup) pour la configuration du contrôleur de vol.
    
    Aussi, assurez-vous que l'UART où vous avez connecté le récepteur n'a pas d'inversion et qu'il est en mode full duplex. Vous pouvez aussi essayer un UART différent.

### <span class="custom-heading" data-id="2">Mon RX et TX sont binés, et j'obtiens plus de 10 capteurs de télémétrie sur ma radiocommande, mais je n'obtiens pas d'entrées de stick</span> {#my-rx-and-tx-are-bound-and-im-getting-more-than-10-telemetry-sensors-on-my-radio-but-im-not-getting-stick-inputs}

??? Note "Mon RX et TX sont binés, et j'obtiens plus de 10 capteurs de télémétrie sur ma radiocommande, mais je n'obtiens pas d'entrées de stick"
    Ceci est dû à une [non-correspondance de modèle](../software/model-config-match.md) entre le récepteur et le module TX. La LED sur le récepteur aura 3 courts clignotements puis une pause de 1s indiquant la non-correspondance.
    
    Pour "corriger" ceci, vous pourriez vouloir activer Model Matching. Veuillez voir [Model Matching](../software/model-config-match.md) pour plus de notes.
    
    Une autre chose à vérifier est si vous avez activé l'option **RCVR_INVERT_TX** pour le firmware de votre récepteur. Cette option est destinée aux FC qui n'ont pas d'autres UARTs disponibles (p. ex. les AIO) autres qu'un pad SBUS. Voir cette section pour plus de détails : [Output Inverting](firmware-options.md#output-inverting).
    
    Pour les récepteurs R9mm/mini, assurez-vous que vous n'avez pas activé **USE_R9MM_R9MINI_SBUS** dans votre option de firmware. Voir [Output Inverting](firmware-options.md#output-inverting) pour ce que cette option fait.

### <span class="custom-heading" data-id="3">Mon RX et TX sont binés, et j'obtiens des entrées de stick, mais je ne peux obtenir que 10 capteurs de télémétrie</span> {#my-rx-and-tx-are-bound-and-im-getting-stick-inputs-but-i-can-only-get-10-telemetry-sensors}

??? Note "Mon RX et TX sont binés, et j'obtiens des entrées de stick, mais je ne peux obtenir que 10 capteurs de télémétrie"
    Vérifiez si vous avez la fonctionnalité Télémétrie activée dans votre configuration FC.

    Aussi, vérifiez que le pad RX du récepteur est connecté correctement à un pad TX du FC dans le même UART que le fil TX du récepteur.

    Aussi, assurez-vous d'avoir supprimé et redécouvert les capteurs. C'est bien d'augmenter le TLM Ratio pour que l'acquisition des capteurs soit plus rapide.

    Cela pourrait aussi signifier que vous devrez mettre à jour le firmware de votre FC vers une version plus récente qui supporte au moins le protocole CRSFv2.

### <span class="custom-heading" data-id="4">Je pense que mon récepteur et émetteur sont binés, car la LED sur le récepteur est fixe. Mais je n'ai pas d'entrées de stick ou de RSSI sur la radiocommande.</span> {#i-think-my-receiver-and-transmitter-are-bound-as-the-led-on-the-receiver-is-solid-but-i-do-not-have-stick-inputs-or-rssi-on-the-radio}

??? Note "Je pense que mon récepteur et émetteur sont binés, car la LED sur le récepteur est fixe. Mais je n'ai pas d'entrées de stick ou de RSSI sur la radiocommande."
    Vos appareils ne sont pas binés. Votre récepteur est probablement en mode bootloader.

    * Assurez-vous d'avoir dé-pontifié les boot pads si vous l'avez flashé via passthrough.

    * Éteignez votre radiocommande et si la LED est toujours fixe, mais que les boot pads ne sont pas pontifiés, l'UART où se trouve le récepteur le met en mode bootloader involontairement. Ceci est principalement causé par la résistance de pull-down sur le pad RX pour aider l'inversion de la ligne SBUS. Pour vérifier que c'est le cas avec l'UART, déconnectez les fils RX et TX du UART du FC, et il devrait commencer à clignoter lentement puis après l'intervalle réglé (20s - 30s par défaut), il clignotera rapidement indiquant qu'il est en WiFi Mode. Pour "corriger" le problème, vous avez deux options :

        - Déplacez le récepteur dans un autre UART libre.
        - S'il n'y a pas d'autre UART, câblez une résistance avec une valeur entre 300 Ohm et 1k Ohm entre un pad 3.3v et le pad RX du FC (où le TX du récepteur se connecte).

    * Cependant, si malgré le déssoudage des fils TX et RX, la LED est toujours fixe, vous avez probablement un récepteur soft-bricked à cause d'un flash WiFi qui a échoué résultant de ne pas avoir laissé le récepteur redémarrer normalement. Suivez la [procédure d'unbricking](../quick-start/unbricking.md) pour récupérer le récepteur.

### <span class="custom-heading" data-id="5">Mon OSD affiche LQ 0:0 et RSSI dBm à -130 dBm, mais j'ai des entrées de stick et plus de 10 capteurs de télémétrie</span> {#my-osd-is-showing-lq-00-and-rssi-dbm-at-130-dbm-but-i-have-stick-inputs-and-more-than-10-telemetry-sensors}

??? Note "Mon OSD affiche LQ 0:0 et RSSI dBm à -130 dBm, mais j'ai des entrées de stick et plus de 10 capteurs de télémétrie"
    Vérifiez si vous avez RSSI Channel réglé sur Aux11 ou Aux12. Si c'est le cas, réglez-le sur disabled.

    Si ce n'est pas encore corrigé avec ça, vérifiez si vous avez RSSI ADC activé. Si c'est le cas, réglez-le sur disabled.

### <span class="custom-heading" data-id="6">Mon OSD affiche LQ 3:1 parfois LQ 3:9</span> {#my-osd-is-showing-lq-31-sometimes-lq-39}

??? Note "Mon OSD affiche LQ 3:1 parfois LQ 3:9"
    Déplacez votre élément OSD LQ : il est peut-être obstrué par un autre élément ou situé trop à droite de l'aperçu.

### <span class="custom-heading" data-id="7">Je reçois Telemetry Lost/Recovered et ça devient agaçant</span> {#i-am-getting-telemetry-lostrecovered-and-is-getting-annoying}

??? Note "Je reçois Telemetry Lost/Recovered et ça devient agaçant"
    Quelques raisons peuvent expliquer ce phénomène et, si vous possédez une radiocommande plus récente, cela ne devrait pas se produire du tout, à moins que vous ne voliez très loin avec un récepteur dont le signal de télémétrie n'est pas amplifié (p. ex. les récepteurs EP).

    - Vous êtes sur un X9D(+) ou un QX7 avec des puces inverseurs médiocres. Voir [cette page](../hardware/x9d-troubleshooting.md) pour savoir comment y remédier.
    - Vous êtes sur une première version du Happymodel Slim Pro. Voir [ce post FB](https://www.facebook.com/groups/636441730280366/permalink/835603713697499/) pour le correctif du fabricant.
    - Vous utilisez un ACCST R9M 2018, tout en utilisant une radiocommande avec un débit Baud de 400k ou plus élevé. Vous devrez soit abaisser le débit Baud de votre radiocommande à 115200 (QX7) soit faire le mod Résistor sur le module comme décrit [ici](../hardware/inverter-mod.md).
    - Votre module se desserre à l'intérieur de son boîtier, phénomène le plus courant sur les premiers lots du Happymodel ES24TX (boîtier imprimé en 3D blanc ; le noir n'est que marginalement meilleur avec 4 points de vis au lieu de 2). Vous devez soit imprimer votre boîtier (cherchez "expresslrs" sur Thingiverse), soit trouver un moyen de serrer ou caler le boîtier contre le circuit du module.
    - Vérifiez la broche S.Port et la connexion dans votre module et la baie du module, et assurez-vous qu'ils ont une connexion physique solide. Sur les modules DIY, particulièrement le module pleine taille, le trou rond/via pour la broche plate du connecteur Molex pourrait ne pas avoir une bonne connexion à cause d'une jointure de soudure froide, ou de soudure insuffisante.


### <span class="custom-heading" data-id="8">Je dois brancher mon FC une deuxième/troisième fois avant d'obtenir un bind. La LED sur le récepteur est faible quand je l'allume</span> {#i-need-to-plug-my-fc-a-secondthird-time-before-i-get-a-bind-the-led-on-the-receiver-is-dim-when-i-power-it-up}

??? Note "Je dois brancher mon FC une deuxième/troisième fois avant d'obtenir un bind. La LED sur le récepteur est faible quand je l'allume"
    Mettez à jour vers le dernier firmware dès que possible. Un lot de récepteurs HM est arrivé sur le marché avec des régulateurs de tension (marqués SDG) qui étaient insuffisants et n'étaient pas capables de gérer la consommation de courant plus élevée au démarrage. Pour en savoir plus sur ce problème et le correctif, veuillez consulter cette [PR](https://github.com/ExpressLRS/ExpressLRS/pull/928).

### <span class="custom-heading" data-id="9">Mon log Blackbox a du stepping sur la trace RC</span> {#my-blackbox-log-has-stepping-on-the-rc-trace}

??? Note "Mon log Blackbox a du stepping sur la trace RC"
    Assurez-vous d'avoir désactivé ADC Filter dans les paramètres Radio Hardware de votre radiocommande.

## Dépannage du script Lua {#troubleshooting-the-lua-script}

### <span class="custom-heading" data-id="10">Le script Lua ExpressLRS est bloqué à `Loading...`</span> {#expresslrs-lua-script-is-stuck-at-loading}

??? Note "Le script Lua ExpressLRS est bloqué à `Loading...`"
    Retournez au [Guide de configuration de la radiocommande](transmitters/tx-prep.md) et assurez-vous que votre radiocommande est préparée pour ExpressLRS.

    Aussi, assurez-vous que votre module a été flashé avec le firmware v3.0. Lua V3 pour les modules flashés en V3.0, Lua V2 pour les modules flashés en v2.x (incluant certains modules sortant freshly de l'usine).

    Pour les modules ExpressLRS nouvellement acquis, le flashage via USB est la méthode de mise à jour recommandée.

### <span class="custom-heading" data-id="11">Le Lua Betaflight est bloqué à `Initializing`</span> {#betaflight-lua-is-stuck-at-initializing}

??? Note "Le Lua Betaflight est bloqué à `Initializing`"
    Augmentez le TLM Ratio via le script Lua ExpressLRS à des valeurs comme 1:4 ou même 1:2 et réessayez le script Lua Betaflight.

    Aussi, vous devez vous assurer d'obtenir plus de dix (10) capteurs de télémétrie avant de lancer le script.

    Voir la [section MSP](pre-1stflight.md#msp) pour plus d'infos.

### <span class="custom-heading" data-id="12">Je ne peux pas changer le Switch Mode !</span> {#i-cannot-change-the-switch-mode}

??? Note "Je ne peux pas changer le Switch Mode !"
    Changer les modes de switch requiert que le module TX et le récepteur ne soient pas connectés l'un à l'autre (pas de C dans le coin supérieur droit du script Lua). Éteignez d'abord le récepteur, changez le Switch Mode depuis le script Lua, puis rallumez le récepteur. Le Switch Mode devrait alors s'appliquer.

### <span class="custom-heading" data-id="13">Je ne peux pas changer mon Packet Rate à F1000 !</span> {#i-cannot-change-my-packet-rate-to-f1000}

??? Note "Je ne peux pas changer mon débit de paquets vers F1000 !"
    F1000 requiert des débits baud supérieurs à 400K. Tout d'abord, mettez à jour votre paramètre de débit baud soit dans le menu Model Setup soit dans le menu Système -> Hardware, redémarrez votre radio pour vous assurer que le paramètre de débit baud a été appliqué puis changez le débit de paquets.

    Notez que toutes les radiocommandes ne sont pas capables de gérer des débits supérieurs à 400K baud. Voir le [Guide de configuration de la radiocommande](transmitters/tx-prep.md) pour les détails.

### <span class="custom-heading" data-id="14">Je ne peux pas changer vers les Full Resolution Rates !</span> {#i-cannot-change-to-full-resolution-rates}

??? Note "Je ne peux pas changer vers les débits Full Resolution !"
    Comme les débits Full Resolution requièrent des modes Switch entièrement différents, vous devez d'abord déconnecter le récepteur et le module TX l'un de l'autre, comme vous le feriez pour changer les modes Switch. Éteignez le récepteur, changez le débit de paquets vers les modes Full Resolution, sélectionnez votre schéma de mode Switch puis rallumez le récepteur ou l'aéronef.

### <span class="custom-heading" data-id="15">VTX Admin ne fonctionne pas mais je peux changer les canaux VTX via le menu OSD.</span> {#vtx-admin-is-not-working-but-i-can-change-vtx-channels-via-osd-menu}

??? Note "VTX Admin ne fonctionne pas mais je peux changer les canaux VTX via le menu OSD."
    Comme VTX Admin dépend de MSP qui dépend à son tour de la télémétrie, assurez-vous d'avoir la télémétrie activée dans votre configuration de FC et que vous recevez plus de 10 capteurs de télémétrie sur votre radio (page Model Setup -> Telemetry; Supprimez et Discover New pour rafraîchir la liste des capteurs.)
    Aussi, assurez-vous que Telem Ratio n'est pas sur Off.

### <span class="custom-heading" data-id="16">Il n'y a pas de C dans le coin supérieur droit, et je ne reçois pas de télémétrie dans ma radiocommande !</span> {#there-is-no-c-on-the-top-right-corner-and-im-not-getting-telemetry-in-my-radio}

??? Note "Il n'y a pas de C dans le coin supérieur droit, et je ne reçois pas de télémétrie dans ma radio !"

    Assurez-vous que Telem Ratio n'est pas défini sur `Off`.
    Réglez-le sur `Std`, ou à toute autre valeur autre que `Off`.

### <span class="custom-heading" data-id="17">Sur la v1.x, je peux choisir 2W sur le Lua, mais je ne peux plus le faire. Qu'est-ce qui se passe ?</span> {#on-v1x-i-can-choose-2w-on-the-lua-but-i-cannot-do-that-anymore-what-gives}

??? Note "Sur la v1.x, je peux choisir 2W sur le Lua, mais je ne peux plus le faire. Qu'est-ce qui se passe ?"
    Cela signifie que votre module ne peut pas atteindre des puissances aussi hautes ou aussi basses. Les niveaux de puissance que vous pouvez sélectionner sur le nouveau script Lua sont basés sur les niveaux de puissance que votre module supporte.
    Ceci s'applique aussi aux autres options comme `Enable Backpack WiFi` ou `BLE Joystick`. Si votre module ne supporte aucune de ces fonctions, elle n'apparaîtra pas sur le script Lua.

## Flashage/mise à jour {#flashingupdating}

!!! Attention
    Le guide de flashage et de mise à jour propre à chaque matériel est accessible via le menu de la barre latérale gauche. Vous pouvez aussi utiliser la barre de recherche en haut de la page pour atteindre plus vite le guide de flashage de votre appareil.

### <span class="custom-heading" data-id="18">Configuration RX série invalide détectée</span> {#invalid-serial-rx-configuration-detected}

??? Note "Configuration RX série invalide détectée"
    Ceci est souvent causé par un protocole Serial RX incorrect (devrait être CRSF), ou `serialrx_inverted = on` (devrait être off) ou `serialrx_halfduplex=on` (devrait être off). La section **Passthrough Init** du log vous montrera quel paramètre devrait être corrigé. Voir le [Guide de configuration du FC](receivers/configuring-fc.md) pour les paramètres corrects.

### <span class="custom-heading" data-id="19">RX Serial non trouvé !!</span> {#rx-serial-not-found}

??? Note "RX Serial non trouvé !!"
    Assurez-vous que votre Serial RX dans l'onglet Ports de votre configurateur de firmware FC est bien réglé sur le bon UART. Voir le [Guide de configuration du FC](receivers/configuring-fc.md) pour les paramètres corrects.

### <span class="custom-heading" data-id="20">Pas de CLI disponible</span> {#no-cli-available}

??? Note "Pas de CLI disponible"
    Ce message peut être vu dans le log de l'ExpressLRS Configurator en utilisant la méthode Passthrough et peut être dû à un port Com occupé. Assurez-vous que les autres applications du Configurator ont été fermées et débranchez/rebranchez votre FC à l'USB. Vous pourriez aussi vouloir utiliser un port USB ou un câble différent.

    Cela pourrait aussi signifier que le FC ne peut pas être détecté par le script. Ceci pourrait aussi être dû au fait que le FC est en mode DFU, ce qui, pour le flashage passthrough, n'est pas nécessaire.

    Certaines applications tournent en arrière-plan et peuvent provoquer ce problème, comme Cura Slicer. S'il y en a de telles, fermez-les d'abord avant de tenter un autre Build et Flash. 

    Débranchez/rebranchez l'USB du FC avant une autre tentative.

### <span class="custom-heading" data-id="21">10 Réessais mais pas de succès</span> {#10-retries-but-no-success}

??? Note "10 Réessais mais pas de succès"
    Ceci peut être dû à plusieurs choses :

    - Un bootloader incorrect est flashé, ou il ne l'est pas correctement. Ceci arrive principalement sur les récepteurs R9. Consultez le [Guide de flashage du bootloader](receivers/r9.md#bootloaders).
    - Câblage incorrect. Assurez-vous que le RX dans le récepteur est connecté à un pad TX dans le FC et que le TX dans le récepteur est connecté à un pad RX dans le FC. Aussi, assurez-vous que le récepteur reçoit assez de tension (min 4v5) du FC ou de la source de tension. Le guide de câblage est [ici](receivers/wiring-up.md)
    - Le récepteur est ÉTEINT. Vérifiez si la LED sur le récepteur est allumée, indiquant qu'il est alimenté et dans un état de fonctionnement.
    - L'UART a l'inversion matérielle. Assurez-vous que l'UART où vous avez connecté le récepteur n'est pas un UART SBUS qui a généralement l'inversion matérielle (le plus courant parmi les contrôleurs de vol F4). Il y a des contrôleurs de vol qui requièrent de pontifier une paire de pads pour activer ou désactiver l'inversion matérielle d'un pad RX. Vous pouvez simplement essayer un UART différent.
    - La LED sur le récepteur est FIXE (SOLID), pendant que la radiocommande est éteinte, ce qui ne peut signifier que le pad RX dans le FC est tiré vers LOW, mettant le récepteur basé ESP (EPs, ES900RX, etc.) en mode Bootloader involontairement, ce qui nuira aux opérations passthrough normales. N'hésitez pas à essayer un UART différent.

### <span class="custom-heading" data-id="22">Échec de la connexion à ESP8266 : Timed out waiting for packet header.</span> {#failed-to-connect-to-esp8266-timed-out-waiting-for-packet-header}

??? Note "Échec de la connexion à ESP8266 : Timed out waiting for packet header."
    Ceci peut être dû à plusieurs choses :

    - Le récepteur est câblé incorrectement. Veuillez vérifier que les fils RX et TX ne sont pas inversés et connectez RX à RX et TX à TX sur le FC. Revisitez le guide de câblage du récepteur [ici](receivers/wiring-up.md).
    - Les pads "boot" du récepteur ne sont pas pontifiés (ou le bouton n'a pas été pressé et maintenu pendant l'allumage) pour le flashage passthrough. Ceci est requis pour le flashage Passthrough si le récepteur est frais de la boîte et a une version de firmware avant 1.0.0-RC6.
    - L'UART du récepteur le met en mode Bootloader et interfère avec le flashage passthrough. Déplacez-le dans un autre UART.

    Vous pouvez aussi tenter la mise à jour via UART en utilisant un adaptateur FTDI (ou un pont USB vers UART).

    Veuillez voir le guide de flashage pour votre récepteur en particulier en utilisant la barre latérale à gauche.

### <span class="custom-heading" data-id="23">J'ai mis à jour via WiFi mais maintenant le récepteur ne fonctionne plus et a une LED FIXE (SOLID)</span> {#i-updated-via-wifi-but-now-the-receiver-wont-work-and-has-solid-led}

??? Note "J'ai mis à jour via WiFi mais maintenant le récepteur ne fonctionne plus et a une LED FIXE (SOLID)"
    Ceci est un signe que le flashage WiFi n'est pas passé correctement à cause d'un redémarrage électrique prématuré. Pour corriger ceci, vous devrez pontifier les boot pads (voir [ici](receivers/wiring-up.md)) et reflasser en utilisant la méthode Passthrough (option **Telemetry** sur Betaflight/iNav réglée sur `OFF`. Ceci est important !) ou en utilisant un adaptateur FTDI.

    Cette vidéo montre les étapes quoique utilisant un environnement de développement VSCode mais l'ExpressLRS Configurator fonctionnera très bien. 

    <iframe width="560" height="315" src="https://www.youtube.com/embed/SShMaLnqZr8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

    Pour vous assurer que le flashage WiFi est terminé correctement, **attendez que la LED sur le récepteur clignote lentement** (indiquant qu'il cherche un bind TX) avant de retirer l'alimentation.

Si vous avez d'autres questions ou préoccupations, ou peut-être que vous avez besoin de plus d'aide qui n'est pas couverte par ce guide, allez sur notre canal Discord ou groupe Facebook !

<span style="padding-left:10%; display:inline; text-align:center">[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button }</span>
<span style="padding-left:10%; display:inline; text-align:center">[ExpressLRS Facebook :fontawesome-brands-facebook:](https://www.facebook.com/groups/636441730280366){ .md-button }</span>

<script src="../../assets/javascripts/admonition-enhancement.js"></script>
