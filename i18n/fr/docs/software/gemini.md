---
template: main.html
description: ExpressLRS Gemini est un système double canal 2.4GHz et/ou 900MHz.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Qu'est-ce que Gemini ? {#what-is-gemini}

Gemini est un mode de transmission double canal 2.4GHz et/ou 900MHz (et potentiellement d'autres fréquences basses) qui tire parti du matériel true diversity pour maximiser le LQ.

Il y a le Gemini mono-bande ; qui utilise le matériel de diversité pour transmettre sur plusieurs canaux au sein de la même bande (2.4GHz ou 900MHz) et il y a aussi le Gemini Xrossband (Crossband ; c.-à-d. double bande) qui est capable de transmettre sur les bandes 2.4GHz et 900MHz simultanément en utilisant deux transceivers LR1121.

En mode Gemini mono-bande, un module TX transmet simultanément un paquet dans deux fréquences espacées de 40MHz pour les utilisateurs 2.4GHz et ~10MHz pour les utilisateurs 900MHz. La séparation de paquets utilisée est la moitié du domaine de fréquence sélectionné et variera un peu.

En mode GemX double bande (p. ex. X150 ou X100 Full Res), un module TX transmet un paquet en SubGHz (900MHz) via l'antenne 1 et en 2.4GHz via l'antenne 2. 

Un récepteur true diversity est utilisé pour recevoir les deux paquets simultanément.

Transmettre sur 2 fréquences séparées fournit une meilleure évitation et/ou atténuation des interférences, d'une manière similaire à ce que DVDA fait en envoyant des paquets répétés séquentiellement sur des fréquences différentes. Ceci signifie que le récepteur a une chance accrue de recevoir le paquet. Ceci résulte en un LQ bien plus haut et stable.

## Configuration {#setup}

**Via Lua définissez vos modes d'antenne TX ET RX à Gemini.**

Utilisez le [Model Config Matching](model-config-match.md) pour définir le mode d'antenne correct basé sur le modèle actif sur la radiocommande.
p. ex. utilisez le modèle 5 pour les récepteurs à antenne unique, le modèle 6 pour les récepteurs compatibles Gemini.

## Vidéo d'introduction et tests {#introductory-video-and-testing}

<figure markdown>
<iframe width="640" height="390" src="https://www.youtube.com/embed/VcC50cX3a7E?si=qao7AO_M5Ykbn2jI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</figure>

## Et utiliser Gemini avec DVDA ? {#what-about-using-gemini-with-dvda}

Gemini double la redondance des modes DVDA.  Par exemple, D500 envoie 2 paquets répétés sur 2 fréquences différentes. En utilisant D500 avec un TX Gemini vous aurez maintenant 4 paquets envoyés à travers 4 fréquences différentes.

En utilisant D250 qui envoie 4 paquets répétés à travers 3 fréquences.  Avec Gemini vous aurez maintenant 8 paquets répétés à travers 6 fréquences différentes.

## Quels sont les avantages ? {#what-are-the-benefits}

### Pilotes de freestyle {#freestylers}

Voler dans des environnements urbains avec beaucoup de bruit RF ? Gemini va aider à esquiver les interférences et maintenir un lien fort.

### Pilotes de course {#racers}

Voler lors d'événements avec 6 à 8 racers en l'air, plus qui sait combien de radiocommandes laissées allumées dans les pits, peut faire subir un coup à votre précieux lien.  Gemini est un choix évident pour ces environnements quand chaque paquet compte.

### Amateurs de télémétrie {#lovers-of-telemetry}

Un TX Gemini a l'avantage de non seulement envoyer des paquets simultanés, mais aussi de recevoir des paquets simultanés.  Ou quand utilisé en mode antenne unique (ou mode switch) les deux antennes écouteront le même paquet TLM, de la même manière qu'un RX diversité écoute les paquets RC.  Alors votre lien TLM devient plus fort avec moins de paquets manqués, même quand pas utilisé en mode Gemini et avec des récepteurs à antenne unique.

### Utilisateurs d'AirPort et MAVLink {#airport-and-mavlink-users}

Pour les liens de données un seul paquet manqué peut vouloir dire plus de 1 paquet manqué. Si un seul paquet est manqué, ceci signifie que le reste des données qui ont été reçues pour ce paquet MAVLink est maintenant gaspillé. Comme le paquet MAVLink pourrait avoir été scindé à travers plusieurs paquets OTA et ne sera pas complet. Le seul paquet manqué peut se transformer en 10 paquets manqués. Gemini va aider à vous assurer d'obtenir le taux de paquets MAVLink le plus haut possible !

## Est-ce que Gemini va augmenter ma portée ? {#will-gemini-increase-my-range}

Non. La sensibilité de paquet reste la même pour le mode RF (ou le débit de paquets) utilisé.  Gemini va aider à maintenir un LQ plus haut jusqu'au point du failsafe.  Cependant le failsafe va toujours arriver à approximativement la même distance p. ex. la lune.

## Comparaison avec les autres modes d'antenne {#comparison-with-other-antenna-modes}

<figure markdown>
![Infos Gemini](../assets/images/gemini-sunjun.png)
</figure>

## Gemini Xrossband {#gemini-xrossband}

Gemini Xrossband ou GemX est capable de transmettre sur les bandes 2.4GHz et 900MHz simultanément. Il est disponible aux appareils ExpressLRS avec 2 chipsets RF LR1121. Dans les modes X (X100 Full Res ou X150), un circuit RF (typiquement désigné comme antenne 1) opère en SubGHz (principalement 900MHz) et l'autre (typiquement désigné comme antenne 2) opère en 2.4GHz. Dans les modes X, l'option Antenna Mode sera verrouillée à `Gemini` puisque vous avez besoin des deux voies RF d'être working simultanément. 

Un récepteur compatible GemX sera requis pour ce mode, et tout récepteur mono-bande n'obtiendra pas de sync.

## Y a-t-il un switching d'antenne avec Gemini ? L'antenne 1 du récepteur peut-elle parler à l'antenne 2 du TX s'ils sont dans la même polarisation pendant un vol ? {#is-there-antenna-switching-with-gemini-can-antenna-1-of-receiver-talk-with-antenna-2-of-tx-if-they-are-in-the-same-polarization-during-a-flight}

Oui, il y a un switching d'antenne.

## Que se passe-t-il si j'utilise un TX Gemini, en mode Gemini, avec un récepteur à antenne unique ? {#what-happens-if-i-use-a-gemini-tx-in-gemini-mode-with-a-single-antenna-receiver}

Le TX Gemini fonctionnera comme conçu, en mode Gemini. Le récepteur n'obtiendra le signal que du TX avec lequel il s'est synchronisé. L'autre TX transmettra encore inutilement dans l'autre fréquence.

Dans ExpressLRS 4.0, ceci est géré automatiquement par le module TX, changeant le mode dépendamment du récepteur en sync.

## Que se passe-t-il si j'utilise un TX Gemini, en mode Gemini, avec des récepteurs à diversité non-Gemini ? {#what-happens-if-i-use-a-gemini-tx-in-gemini-mode-with-gemini-incapable-diversity-receivers}

Comme ci-dessus, avec les antennes du récepteur n'obtenant le sync que d'un seul TX. Nous recommandons de définir le TX aux modes non-Gemini.

## Comment se comporte un RX Gemini quand appairé avec un TX non-Gemini ? {#how-does-a-gemini-rx-behave-when-paired-with-a-non-gemini-tx}

Le récepteur écoutera encore sur les deux antennes, mais n'obtiendra le sync que sur une. Les deux RX enverront de la télémétrie, mais seulement une d'entre elles sera utilisée.
