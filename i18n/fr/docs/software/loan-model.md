---
template: main.html
description: Prêtez vos modèles ExpressLRS à vos amis sans avoir à reflasher la Binding Phrase à chaque fois.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "Scénario"
    Vous volez avec vos copilotes et votre ami a crashé tous ses modèles. Vous aimeriez pouvoir lui prêter un des vôtres mais vous
    ne pouvez pas parce que ça utilise une binding phrase, alors il est relégué au rôle de récupérateur de modèles crashés pour le reste de la journée !

    Celui-ci n'est plus destiné à courir au bando et retour pour récupérer les quads tombés. Vous pouvez utiliser la fonctionnalité "Loan Model" et lui prêter un de vos modèles !

    **Ceci est déprécié et retiré dans ExpressLRS 3.4.0 en faveur des nouvelles Binding Procedures. Voir la page [binding](../quick-start/binding.md) pour les détails.**

## Comment "prêter un modèle" {#how-to-loan-model}

### Sur la radiocommande du prêteur {#on-the-lenders-handset}

* Connectez-vous au modèle que vous souhaitez prêter avec votre radiocommande
* Entrez dans l'écran LUA et sélectionnez "Other Devices" au bas de la liste

<figure markdown>
![Other Devices](../assets/images/loan-other-devices.png)
</figure>

* Choisissez le RX dans la liste

<figure markdown>
![Select RX](../assets/images/loan-rx-select.png)
</figure>

* Sélectionnez l'entrée "Loan Model"

<figure markdown>
![Loan Model](../assets/images/loan-rx-menu.png)
</figure>

* La LED du récepteur devrait passer à l'état de clignotement de bind

<figure markdown>
![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
</figure>

### Sur la radiocommande de l'emprunteur {#on-the-borrowers-handset}
* Depuis l'écran LUA principal ExpressLRS sélectionnez `[Bind]`
* La LED du récepteur devrait s'allumer fixe, et la radiocommande devrait se connecter au récepteur

<figure markdown>
![CONNECTED](../assets/images/LED_ON.gif)
</figure>

## Rendre un modèle "prêté" {#returning-a-loaned-model}

Il y a quelques façons de rendre un modèle à son propriétaire. 

La première méthode est pour l'emprunteur de le rendre depuis le script LUA comme suit :

* Sur la radiocommande de l'emprunteur, connectez-vous au modèle "prêté"
* Entrez dans l'écran LUA et sélectionnez "Other Devices" au bas de la liste

<figure markdown>
![Other Devices](../assets/images/loan-other-devices.png)
</figure>

* Choisissez le RX dans la liste

<figure markdown>
![Select RX](../assets/images/loan-rx-select.png)
</figure>

* Sélectionnez l'entrée "Return Model"

<figure markdown>
![Return Model](../assets/images/loan-return.png)
</figure>

La deuxième méthode utilisée si l'emprunteur oublie de rendre le modèle, est la suivante :

1. Faites un cycle d'alimentation du modèle 3 fois de suite rapidement, l'éteignant chaque fois après que la LED a clignoté allumée et éteinte à nouveau.
2. Si fait correctement, le modèle reviendra à l'état où il est binadé à votre émetteur.

!!! note
    Si la LED revient à un clignotement normal entre les redémarrages, le compteur est réinitialisé à 0 et vous devez redémarrer le processus.


## Bump to Loan {#bump-to-loan}

Sur les modules d'émission avec un accéléromètre (comme l'Axis Thor), vous pouvez prêter et rendre un modèle en le bumpant vers un autre émetteur. 

Le processus est facile - tenez simplement les émetteurs du prêteur et de l'emprunteur verticalement pendant qu'un modèle est connecté et pas armé, et bump-les ensemble. 

!!! note
    Si l'emprunteur n'a pas d'accéléromètre, l'emprunteur doit entrer manuellement en mode binding.