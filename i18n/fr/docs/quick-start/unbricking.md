---
template: main.html
description: Guide de récupération pour les récepteurs ExpressLRS basés ESP soft-bricked utilisant le bootloader d'usine.
---

![Setup-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## À L'AIDE J'AI BRIQUÉ MON RX ! {#help-i-bricked-my-rx}

Prenez une respiration, calmez-vous, détendez-vous.

TOUS les récepteurs basés ESP ont un bootloader installé en usine qui NE PEUT PAS être endommagé ou altéré. Vous pouvez complètement rater la mise à jour et toujours la récupérer en utilisant ce bootloader par défaut.

Donc techniquement, votre récepteur n'est pas briqué à moins que vous n'ayez endommagé le matériel lui-même.

Mais pour argumenter, utilisons le mot "briqué" ou "soft-bricked" pour un récepteur qui n'est pas en ordre de marche et qui ne se comporte pas comme attendu.

Suivez les étapes ci-dessous très attentivement pour récupérer votre récepteur "briqué".

1. Assurez-vous que votre récepteur ne s'allume que lorsqu'une LiPo est connectée.
    - Si votre récepteur s'allume avec seulement l'USB connecté, déplacez le fil 5v du récepteur vers un pad 5v qui ne s'allume que lorsqu'une LiPo est connectée.
        - Prenez un multimètre en mode voltmètre DC.
        - Branchez l'USB dans votre contrôleur de vol. Déconnectez la LiPo.
        - Sondez/vérifiez chacun des pads 5v dans le contrôleur de vol.
        - Les pads 5v qui affichent 0v sur le multimètre sont les pads qui ne s'allumeront que lorsqu'une LiPo est connectée.
        - Soudez le 5v de votre récepteur dans ce pad.
    - Si dans les étapes ci-dessus, vous ne trouvez pas un pad 5v suitable pour cette procédure, suivez ce qui suit :
        - Déconnectez le fil 5v du récepteur du pad 5v sur le contrôleur de vol.
        - Soudez une longueur de fil différente dans n'importe lequel des pads 5v sur le contrôleur de vol.
        - Exposez une longueur suitable de conducteur de ce fil que vous pourrez connecter au fil 5v du récepteur PLUS TARD.

2. Si vous avez connecté une LiPo depuis l'étape précédente, déconnectez-la. Aussi, débranchez le contrôleur de vol de votre ordinateur.

3. Préparez le récepteur pour le mode bootloader.
    - Si votre récepteur a des boot pads, pontifiez-les ensemble avec de la soudure.
    - Si votre récepteur a un bouton, utilisez une pince crocodile pour maintenir le bouton pressé.
    - Si votre récepteur n'a qu'un seul Boot pad, connectez-le à un pad Ground.

    <figure markdown>
    ![betafpv Lite](../assets/images/betaFPVrxLite.png)
    <figcaption>Exemple de récepteur avec pad Boot</figcaption>
    </figure>

    <figure markdown>
    ![betafpv SuperD](../assets/images/BetaFPVSuperD.png)
    <figcaption>Exemple de récepteur avec bouton Boot</figcaption>
    </figure>

    !!! warning "Avis"
        Même si la LED de votre récepteur ne s'allume que de façon fixe, NE PAS sauter cette étape pour vous assurer que le récepteur est bien dans son état Bootloader.

4. Connectez-vous à Betaflight ou INAV Configurator et assurez-vous d'avoir correctement [configuré votre FC](receivers/configuring-fc.md) pour l'utilisation d'ExpressLRS. Réglez `Telemetry` sur **disabled** pour l'instant.

5. ++"Save & Reboot"++. Fermez Betaflight Configurator. Aussi, fermez toute autre app qui utilise potentiellement des ports COM.

    !!! info "Cura Slicer"
        Nous avons trouvé que Cura Slicer et possiblement d'autres comme lui gardent un port COM ouvert ou occupé, empêchant un flashage/récupération réussi via Passthrough.

6. Débranchez et rebranchez le câble USB. Ceci assurera que le contrôleur de vol a une connexion fraîche à l'ordinateur et que le port COM n'est pas occupé ou en usage.

7. Dans l'ExpressLRS Configurator, sélectionnez la version de firmware que vous essayez de récupérer. Sélectionnez aussi votre catégorie d'appareil et target d'appareil, ainsi que vos options de firmware habituelles.

8. Définissez la méthode de flashage sur `Betaflight Passthrough`.

    <figure markdown>
    ![via Passthrough](../assets/images/Method_RX_Passthrough.png)
    </figure>

9. Cliquez sur le bouton `Flash`. Attendez que la ligne **PASSTHROUGH DONE** apparaisse dans le Build Log et allumez le récepteur. 

    <figure markdown>
    ![Passthrough Done](../assets/images/passthrough-done.jpg)
    </figure>

    ??? tip "Ne voyez pas PASSTHROUGH DONE ? (cliquez/tapez pour développer)"
        Vous avez probablement sauté certaines des étapes ci-dessus ou vous avez mal configuré votre contrôleur de vol. Revenez en arrière et assurez-vous de suivre CHAQUE étape.

    - Branchez la LiPo ou tordez les fils 5v ensemble pour allumer le récepteur (voir l'étape 1). La LED du récepteur devrait être fixe (Solid).

    <figure markdown>
    ![BOOTLOADER](../assets/images/LED_ON.gif)
    </figure>

10. Attendez que le processus se termine, espérant avec le message de succès. Sinon, répétez la procédure ci-dessus ou essayez une approche différente (comme reflasser via FTDI/adaptateur UART).

11. Vous pouvez maintenant éteindre le contrôleur de vol, et déconnecter la LiPo et/ou l'USB.

12. Retirez le pontage des boot pads ou la connexion à la masse, ou, si votre récepteur a un bouton, retirez la pince crocodile utilisée pour presser le bouton.

13. Rallumez le récepteur pour vérifier qu'il est de retour dans son état de fonctionnement normal.

    <figure markdown>
    ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
    </figure>

### Mur de texte ? Voici une vidéo ! {#wall-of-text-heres-a-video}

<figure markdown>
<iframe width="640" height="390" src="https://www.youtube.com/embed/jYLwaWBkM_A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## Et le TX ? {#what-about-the-tx}

La plupart des modules TX ExpressLRS basés ESP ont soit la procédure de flashage via UART soit la méthode de flashage via ETX Passthrough disponible pour eux. Utilisez l'une de ces autres méthodes pour récupérer votre module TX basé ESP. 

Pour les modules TX ExpressLRS basés STM, il y a la méthode de flashage via STLink.

Les modules TX ExpressLRS sont beaucoup plus difficiles à rater pendant les mises à jour, d'autant plus si vous suivez les guides de flashage officiels sur ce site web.
