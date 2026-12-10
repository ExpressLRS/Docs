---
template: main.html
description: Commencez votre expérience ExpressLRS ici ! Ceci est le guide le plus complet pour vous faire voler sur ExpressLRS.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Soyez informé !"
    L'équipe ExpressLRS travaille en étroite collaboration avec les fabricants pour examiner et tester le matériel. Ce n'est qu'après les tests qu'un Target spécifique du ExpressLRS Configurator est ajouté.

    Un matériel introuvable dans le ExpressLRS Configurator signifie que le matériel n'a pas passé les exigences, ou que le fabricant a choisi de ne pas collaborer. Dans ce cas, le fabricant doit être contacté pour le support technique.

    Les targets génériques sont destinés au matériel de pré-production ou DIY. Le matériel du commerce devrait utiliser des targets spécifiques au matériel.

    TL;DR : Vérifiez le Configurator avant d'acheter, et soutenez les fabricants qui soutiennent l'open source et le projet ExpressLRS. 

## Bienvenue dans le guide de démarrage rapide {#welcome-to-the-quick-start-guide}

### Prérequis {#prerequisites}

Vous devriez être à l'aise pour naviguer dans le firmware de votre radiocommande (OpenTX/EdgeTX) et configurer des modèles, car le guide de ce site couvre principalement la configuration de votre radio pour pouvoir utiliser ExpressLRS.
    
De même, vous devriez également être à l'aise avec le firmware de votre contrôleur de vol (Betaflight, INAV, etc), car le guide ne couvre que la configuration de votre récepteur ExpressLRS pour qu'il fonctionne avec le firmware de votre contrôleur de vol.

### Que dois-je faire en premier ? {#what-should-i-do-first}

Alors vous avez obtenu votre matériel ExpressLRS, qu'il s'agisse d'une nouvelle radiocommande avec un module ExpressLRS interne, ou d'un module ExpressLRS externe ; et d'un jeu de récepteurs ExpressLRS en bundle ou d'un drone Bind-and-Fly avec le récepteur déjà câblé. Par où commencer ?

Voici notre recommandation :

=== "Transmitter Side"
    1. [Configurez votre radio](transmitters/tx-prep.md)
    2. [Vérifiez la version du firmware TX](transmitters/firmware-version.md)
    3. [Mettez à jour le module TX](transmitters/updating.md)

=== "Receiver Side"
    1. [Câblez votre récepteur](receivers/wiring-up.md)
    2. [Configurez votre contrôleur de vol](receivers/configuring-fc.md)
    3. [Vérifiez la version du firmware du récepteur](receivers/firmware-version.md)
    4. [Mettez à jour le firmware du récepteur](receivers/updating.md)

Après ces deux étapes, vous pouvez ensuite procéder à ce qui suit :

- [Binding](binding.md)
- Faire le [test sur établi](pre-1stflight.md#bench-test)
- Autre [configuration de la radio et du contrôleur de vol](pre-1stflight.md)
- Voler !

### Comment utiliser ou naviguer dans le guide {#how-to-use-or-navigate-through-the-guide}

![Structure du guide](../assets/images/PageOrder.png){ align=right }

<br />
Ce guide utilisateur est organisé pour s'adresser à la fois aux nouveaux utilisateurs et aux utilisateurs aguerris du système. Le menu de navigation à gauche est disposé pour commencer par l'installation du ExpressLRS Configurator, une explication des options disponibles, les étapes concernant la radio et le module TX, la configuration du FC et du récepteur, une page « Avant le premier vol » et une page de dépannage.

<br clear="right" />

Vous pouvez également utiliser la navigation de pied de page montrée ci-dessous pour parcourir ces étapes :

<figure markdown>
![Navigation de pied de page](../assets/images/FooterNav.png)
</figure>

Pour un guide de flashage spécifique au matériel, les pages se trouvent soit dans les sections Mise à jour des récepteurs ou Mise à jour des émetteurs, organisées semi-alphabétiquement. 

<figure markdown>
![Menu Mise à jour des récepteurs](../assets/images/menusectionUpdatingReceivers.png)
</figure>

<figure markdown>
![Menu Mise à jour des émetteurs](../assets/images/menusectionUpdatingTransmitters.png)
</figure>

Vous pouvez également utiliser la barre de recherche pour tout sujet ou information que vous cherchez :

<figure markdown>
![Barre de recherche](../assets/images/SearchBar.png)
</figure>

Les pages plus longues ont un menu **Table des matières** situé à droite de la page.

![Barre de recherche](../assets/images/website-tabbed.png){ align=right }

<br />

Chaque méthode de mise à jour disponible pour un appareil peut être accessible en cliquant sur son onglet respectif.

<br clear="right">

Nous espérons que ces pages vous aiderai à démarrer avec ExpressLRS et à expérimenter l'une des meilleures liaisons RC et des plus innovantes du loisir.

Si vous avez d'autres questions ou inquiétudes, ou peut-être que vous avez besoin d'aide supplémentaire qui n'est pas couverte par ce guide, rendez-vous sur notre canal Discord !

[Discord ExpressLRS :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button .md-button--primary .center-block }

## Où sont les guides vidéo ? {#where-are-the-video-guides}

En raison du rythme rapide de développement actuel, les guides vidéo finissent souvent par devenir obsolètes plus vite que prévu. Les guides de matériel spécifique utilisent parfois des targets de firmware pré-release ou des targets destinés à du matériel différent, ce qui peut semer la confusion lorsque des targets de firmware spécifiques sont ajoutés. 

Nous ajouterons bientôt une section vidéos séparée, mais pour l'instant, jusqu'à ce que nous trouvions des guides de haute qualité, pertinents et applicables, vous êtes seul. Veuillez noter la date de publication de ces vidéos pour vous assurer qu'elles sont toujours pertinentes.
