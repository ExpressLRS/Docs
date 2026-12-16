---
template: main.html
description: Configurez votre contrôleur de vol pour ExpressLRS avec l'aide de ce guide.
---

![Bannière de démarrage](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Configuration du Serial RX {#serial-rx-setup}

Une fois que vous avez [câblé](wiring-up.md) votre récepteur à votre contrôleur de vol, vous devez configurer l'UART pour le Serial RX. Ceci se fait généralement dans l'onglet Ports de votre configurateur de contrôleur de vol.

Dans l'exemple ci-dessous, le récepteur est câblé à UART1 (pads TX1 et RX1), et donc la colonne Serial RX devrait être activée sur UART1 dans l'onglet Ports.

!!! note "NOTE"
    Ceci est UNIQUEMENT un exemple. Configurez vos Ports selon la façon dont vos périphériques, y compris le récepteur, sont [câblés](wiring-up.md).

<figure markdown>
![Ports Tab](../../assets/images/PortsTab.png)
<figcaption>Exemple de configuration Serial RX dans Betaflight</figcaption>
</figure>

<figure markdown>
![INAV Ports](../../assets/images/FC-portsconfig-INAV.png)
<figcaption>Exemple de configuration Serial RX dans INAV</figcaption>
</figure>

## Protocole du récepteur série {#serial-receiver-protocol}

Les récepteurs ExpressLRS basés UART utilisent le protocole série CRSF pour communiquer avec un contrôleur de vol.

Suivez les étapes ci-dessous pour configurer votre protocole de récepteur série :

1. Naviguez vers l'onglet ++"Receiver"++ de votre configurateur de contrôleur de vol.

2. Définissez `Receiver Mode` ou `Receiver Type` sur {==Serial==}.

3. Définissez `Serial Receiver Provider` sur {==CRSF==}.

4. Définissez `Telemetry` sur {==Enabled==}.
    - Sur INAV, `Telemetry` peut être trouvé sous l'onglet ++"Configuration"++.

5. Assurez-vous de définir `RSSI Channel` sur {==Disabled==} si vous utilisez un système FPV analogique, ou tout système FPV avec support MSP DisplayPort ou « Mode Canvas ».
    - Assurez-vous aussi que `RSSI ADC` est sur {==Disabled==}.


!!! Note
    L'emplacement ou les libellés de ces paramètres peuvent changer d'une version à l'autre de votre configurateur de contrôleur de vol. Veuillez consulter les guides utilisateurs de votre configurateur de contrôleur de vol.

<figure markdown>
![Conf Tab](../../assets/images/ConfigurationTab.png)
</figure>

<figure markdown>
![INAV Config](../../assets/images/FC-rxconfig-INAV.png)
</figure>

<figure markdown>
![INAV Config](../../assets/images/FC-config-INAV.png)
</figure>

## Inversion logicielle et modes duplex {#software-inversion-and-duplex-modes}

Le protocole CRSF requiert une paire UART complète, non inversée et en mode full-duplex. Pour vérifier ces paramètres, utilisez l'onglet ++"CLI"++ de votre configurateur de contrôleur de vol et exécutez `get serialrx`.

- `serialrx_inverted` devrait être **OFF** ; configurez-le avec `set serialrx_inverted = off`.
- `serialrx_halfduplex` devrait être **OFF** ; configurez-le avec `set serialrx_halfduplex = off`.
- N'oubliez pas d'utiliser `save` une fois que vous avez terminé leur configuration.

!!! important
    Fermez votre configurateur de contrôleur de vol une fois que vous l'avez configuré pour ExpressLRS. Le laisser ouvert pourrait empêcher les étapes suivantes de se terminer correctement, en particulier le flashage via Passthrough. Vous devez aussi débrancher le FC de l'USB avant de passer aux étapes suivantes pour rafraîchir la connexion.

Une fois votre contrôleur de vol configuré, vous pouvez maintenant passer à l'étape suivante : [Vérification de la version du firmware du RX](./firmware-version.md).