---
template: main.html
description: Binader ExpressLRS est facile ! Avec la Binding Phrase, aucune pression de bouton n'est nécessaire ! Le binding manuel est aussi disponible si vous aimez appuyer sur les boutons.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Vérification de compatibilité {#compatibility-check}

Le premier nombre dans la chaîne de version doit correspondre entre un module TX et un récepteur. 
    
Examples:

- un module TX avec une chaîne de version de 3.1.2 se synchronisera et fonctionnera avec un récepteur avec la version de firmware 3.0.1
- un module TX avec une chaîne de version de 3.2.0 ne se synchronisera PAS ni ne se bindera avec un récepteur avec la version de firmware 2.4.0
- un récepteur avec une chaîne de version 3.1.2 se synchronisera et fonctionnera avec un module TX avec la version de firmware 3.0.1
- un récepteur avec une chaîne de version 3.2.0 ne se synchronisera PAS et ne se binadera pas avec un module TX avec la version de firmware 2.4.0
- Les récepteurs basés SPI avec (officiellement) Betaflight 4.3.1 et plus anciens ne se synchroniseront ou ne se binaderont qu'avec le firmware ExpressLRS 2.x
- Les récepteurs basés SPI avec Betaflight 4.4.0 et plus récents ne se synchroniseront ou ne se binaderont qu'avec le firmware ExpressLRS 3.x

Si vos versions de firmware sont incompatibles, AUCUN des méthodes ci-dessous ne fonctionnera. 

Voir ces pages sur la façon de vérifier la version du firmware de vos appareils ExpressLRS :

- [Modules TX](../quick-start/transmitters/firmware-version.md)
- [Receivers](../quick-start/receivers/firmware-version.md)
- [Récepteurs SPI](../hardware/spi-receivers.md)


## Comment binader les appareils ExpressLRS entre eux {#how-to-bind-expresslrs-devices-together}

Il y a **DEUX** méthodes pour binader/synchroniser un module TX ExpressLRS et un récepteur :

1. [Utilisation d'une Binding Phrase unique](#unique-phrase)
2. [La méthode de binding traditionnelle](#traditional-binding)

Si de toute façon vous mettez à jour ou refloshez le firmware ExpressLRS de votre appareil, utiliser une Binding Phrase est une évidence. 

Avec la sortie d'ExpressLRS v3.0, mettre à jour votre Binding Phrase via le WebUI est une raison encore plus convaincante d'utiliser une Binding Phrase.

Ci-dessous sont les différentes procédures de binding pour ExpressLRS.

## Phrase unique {#unique-phrase}
Vous pouvez sélectionner une Binding Phrase courte et simple pour vos appareils avant de flasher ou mettre à jour en utilisant le champ dans l'[ExpressLRS Configurator](installing-configurator.md).

<figure markdown>
![Binding Phrase Field](../assets/images/bindingphrase-textfield.png)
<figcaption>Binding Phrase Field</figcaption>
</figure>

Alternativement, vous pouvez aussi changer la Binding Phrase via le WebUI si votre appareil a des capacités WiFi et est déjà mis à jour en ExpressLRS 3.0 ou plus récent. Voir cette [page](webui.md) pour le guide utilisateur du WebUI.

<figure markdown>
![Binding Phrase Field WebUI](../assets/images/bindingphrase-webui.png)
<figcaption>Binding Phrase Field in the WebUI</figcaption>
</figure>

Nous recommandons d'utiliser une phrase **unique** d'au moins 8 caractères alpha-numériques. Le meilleur candidat est votre Pilot Handle. Cette phrase n'a pas besoin d'être compliquée ou super secrète car ce n'est pas un mot de passe ou une clé de chiffrement. 

??? info "Ma binding phrase est-elle un secret ? (cliquez/tapez pour développer)"
    Non, tout comme le canal de votre VTX n'est pas un secret. La binding phrase n'est pas pour la sécurité, elle est pour l'anti-collision. Si tout le monde gardait son canal VTX secret, les chances que vous fassiez déguerpir quelqu'un du ciel accidentellement sont assez élevées. Pour offrir la meilleure chance de ne pas interférer avec les autres pilotes et qu'ils n'interfèrent pas avec vous, assurez-vous de ne pas utiliser la même bind phrase idiote que quelqu'un d'autre. Exprimez votre style et un peu de créativité avec une bind phrase hilarante ou piquante.

## Binding traditionnel {#traditional-binding}

Pour que le binding traditionnel fonctionne, une Binding Phrase ne doit pas être définie, du moins pour le récepteur.

!!! info "Mis à jour en 3.4.0"
    Tout récepteur flashé avec 3.4.0 ou plus récent peut être mis en Bind Mode, même avec une Binding UID définie.

!!! warning "Avis"
    Un récepteur flashé ou défini avec une Binding Phrase N'INITIERA PAS le mode de binding manuel, peu de fois que vous essayez la procédure ci-dessous. Vous devez d'abord reflasser le récepteur avec le champ Binding Phrase désactivé et/ou non défini. Pourquoi ne pas utiliser une bind phrase si de toute façon vous devez déjà flasher le RX ? :grin:

La LED du récepteur devrait aussi clignoter quand il est allumé.

<figure markdown>
![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
</figure>

??? danger "La LED du récepteur ne clignote pas (cliquez/tapez pour développer)"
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
        ![ExpressLRS Pull-up](../assets/images/pull-up.png)
        </figure>

    4. Si vous utilisez l'un des systèmes FPV numériques comme le DJI FPV Air Unit, Caddx Vista ou DJI O3 Air Unit, et que vous avez câblé ou connecté les six fils à votre contrôleur de vol, vous devrez retirer le fil SBUS/DJI HDL.

La procédure est la suivante :

1. Éteignez votre émetteur/radiocommande.
2. Redémarrez le récepteur 3 fois. 
    - Fournissez l'alimentation au récepteur.
    - La LED du récepteur s'allume.
    - Éteignez-le dans les 2 secondes.
    - Répétez 2 fois de plus.

    !!! warning "Attention"
        Cette étape se fait de préférence avec un pack LiPo de vol, alors assurez-vous d'avoir câblé correctement votre contrôleur de vol et vérifié l'absence de courts-circuits. Vous ne voulez pas lâcher la fumée bleue !

3. Assurez-vous que la LED fait un double clignotement rapide, ce qui indique que le récepteur est en mode bind.

    <figure markdown>
    ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
    </figure>

4. Allumez votre émetteur/radiocommande et utilisez le bouton ++"[BIND]"++ sur le script Lua ExpressLRS, qui envoie une impulsion de binding. La popup apparaîtra brièvement puis disparaîtra.

    <figure markdown>
    ![Bind Mode](../assets/images/lua/bind-bw.png)
    </figure>

5. Si la LED du récepteur est devenue une lumière fixe, c'est bindé !

    <figure markdown>
    ![CONNECTED](../assets/images/LED_ON.gif)
    </figure>

## Procédure de binding mise à jour depuis ExpressLRS 3.4.0 {#updated-binding-procedure-since-expresslrs-340}

Avec [PR#2542](https://github.com/ExpressLRS/ExpressLRS/pull/2542) faisant partie de la mise à jour 3.4.0, les utilisateurs ont maintenant les méthodes suivantes pour binader un récepteur ExpressLRS avec un module TX :

1. Binding Phrase, flashée ou définie (via le WebUI) dans les deux appareils.
2. Redémarrage 3x.
3. Le bouton `Bind Receiver` dans l'onglet Receiver de Betaflight Configurator 10.10 (ou plus récent) (la commande CLI `bind_rx` fonctionne aussi). Ceci ne fonctionnera QUE si votre contrôleur de vol est flashé avec Betaflight 4.5.0 ou plus récent. 
4. Pression du bouton de 1.5s sur le récepteur lui-même (ou Boot pad court-circuité à la masse).

Avec les 3 dernières méthodes, la LED du récepteur clignotera deux fois, fera une pause puis répétera, jusqu'à ce que le bind soit établi, indiqué par une lumière LED fixe. Appuyer sur `[Bind]` dans le script Lua ExpressLRS devrait établir le bind, selon la procédure de binding traditionnelle ci-dessus.

<figure markdown>
![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
</figure>

Après qu'un récepteur est biné en utilisant l'une des méthodes ci-dessus, les utilisateurs peuvent remettre le récepteur en Bind Mode à tout moment en suivant l'une des 3 dernières méthodes ci-dessus. Le bind persistera ou restera avec le récepteur jusqu'à ce qu'une autre procédure de binding soit initiée, avec l'une des méthodes ci-dessus.

Pour annuler le Bind Mode, un redémarrage ou un redémarrage électrique est nécessaire, ou binader le récepteur avec un émetteur. L'ancienne Binding Info sera utilisée si le récepteur est redémarré sans le nouveau bind.

Une option de script Lua ou WebUI peut être basculée pour rendre le bind volatil au redémarrage électrique ou redémarrage. Un bind volatil signifie que le bind n'est valide que tant que le récepteur est alimenté. Une fois que le récepteur est redémarré électriquement ou redémarré, l'information de bind est effacée et le récepteur démarrera en Bind Mode. 

## Vérification de connexion {#connection-check}

En utilisant le [script Lua ExpressLRS](transmitters/lua-howto.md), cherchez un `C` dans le coin supérieur droit de l'écran qui indique que le module TX et le récepteur sont connectés et communiquent.

1. Appuyez sur la touche ++"SYS"++ de votre radio.
    - Les radios plus anciennes ou celles avec une seule touche Menu devront appuyer longuement sur la touche ++context-menu++ pour accéder au menu Système.
    - Consultez le manuel utilisateur de votre radio sur la façon d'accéder au menu Système.

2. Vous êtes maintenant dans le menu Outils où les scripts Lua peuvent être trouvés. Faites défiler vers le bas et sélectionnez le script Lua `ExpressLRS`.

    <figure markdown>
    ![Lua Script]
    </figure>

    - Si le script est introuvable, téléchargez-le depuis [cette page](transmitters/lua-howto.md) et enregistrez-le dans le dossier Scripts/Tools/ de la carte SD de votre radiocommande.

3. Appuyez sur ++enter++ pour le charger.
            
    <figure markdown >
    ![Lua Running]
    </figure> 

    - Si le script est bloqué sur un écran "Loading...", revenez à la page [Préparation de la radiocommande](transmitters/tx-prep.md) et assurez-vous d'avoir configuré correctement votre radiocommande pour l'utilisation d'ExpressLRS.

4. Un `C` dans le coin supérieur droit devrait être visible indiquant que le module TX et le récepteur sont connectés et communiquent.

    <figure markdown>
    ![Lua Loaded](../assets/images/tx-internalLuaCheck.jpg)
    </figure>

??? tip "Model Mismatch (cliquez/tapez pour développer)"
    Si le script Lua ExpressLRS montre bien un `C` dans le coin supérieur droit, mais que cette ligne disparaît et est remplacée par une ligne disant "Model Mismatch", ne vous inquiétez pas. ExpressLRS a détecté que le Model ID défini dans le récepteur est différent du Receiver ID défini dans le modèle actuel de votre configuration de modèles de radiocommande.

    Ceci est aussi indiqué par la LED du récepteur comme 3 clignotements rapides puis une pause :
    
    <figure markdown>
    ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif)
    </figure>

    Si vous avez délibérément configuré le Model Matching en suivant [cette page](../software/model-config-match.md), assurez-vous que vos paramètres sont corrects.

    Si l'élément Model Match dans le Lua ExpressLRS est réglé sur On, et que vous voulez effectivement utiliser la fonctionnalité Model Matching, mettez-le brièvement sur Off, puis remettez-le sur On pour assigner le récepteur actuel et le Model ID au récepteur.

    Sinon, définissez simplement l'élément Model Match sur Off.

    Si Model Match est réglé sur Off, mettez-le brièvement sur On et après une seconde environ, remettez-le sur Off. Ceci devrait effacer le Model Match ID dans le récepteur.

    Ceci doit être fait pendant que le module TX et le récepteur sont tous les deux allumés et connectés/binés.

[Lua Script]: ../assets/images/lua1.jpg
[Lua Running]: ../assets/images/lua/config-bw.png
