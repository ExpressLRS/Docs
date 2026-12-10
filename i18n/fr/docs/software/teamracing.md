---
template: main.html
description: TeamRacing permet la sélection entre plusieurs modèles connectés, met en failsafe tous les modèles non sélectionnés.
---

<img src="https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png">

## Qu'est-ce que le Team Racing ? {#what-is-team-racing}

Team Racing est une fonctionnalité de récepteur qui permet à plusieurs modèles d'être connectés à un seul émetteur en même temps. Chaque modèle est assigné à une position de switch différente et sélectionne ce modèle à contrôler. Tout modèle non sélectionné est mis en failsafe et aura sa télémétrie désactivée.

Le but de la sélection du récepteur est de permettre qu'un modèle tombé (qui est physiquement inatteignable en plein race) soit désactivé et permettre au pilote de prendre le contrôle d'un autre modèle en utilisant le même contrôleur. Dans une configuration par défaut, si le pilote branchait un nouveau modèle et armait, les deux modèles répondraient et armeraient ce qui est incroyablement indésirable. Ceci serait utilisé dans un événement Team Race tel que MultiGP Mayhem.

### Définition formelle {#formal-definition}

Le Team Racing est défini dans ce contexte comme :

* 0 ou 1 émetteurs actifs avec une binding phrase distincte. "Un pilote opérant son émetteur"
* Plusieurs récepteurs binadés à la binding phrase de cet émetteur, tous alimentés en même temps.
* Le pilote a la capacité de diriger quel récepteur est actuellement "actif" incluant :
  * Envoyer les données de canaux et les informations LinkStats au contrôleur de vol
  * Transmettre la télémétrie au TX
  * Mettre à jour les positions de servo

### Le Team Racing ne fait PAS {#team-racing-does-not}

* Permettre à plusieurs pilotes (plus de 1 émetteur actif) de contrôler un modèle. Il n'y a qu'une seule binding phrase et la règle ExpressLRS est un émetteur actif par binding phrase.
* Supporter des débits de paquets / modes de switch différents par modèle. Tous les modèles utilisent les mêmes paramètres de paquets.
* Encourager les pilotes à avoir plusieurs modèles actifs volant à la fois, p. ex. lancer un modèle et le mettre en autopilote, puis basculer vers un second modèle pour le chasser en mettant efficacement en failsafe le premier via le switch TeamRace.
* Ajuster les paramètres de puissance VTX quand on bascule.

## Configuration {#setup}

Deux paramètres de configuration sont présents dans le Lua Récepteur (ExpressLRS Lua -> "Other Devices" -> (sélectionnez l'élément récepteur) -> Team Race). Voir [le script Lua ExpressLRS](../quick-start/transmitters/lua-howto.md#team-race)

* Channel - Le canal qui est vérifié pour déterminer le modèle actuellement sélectionné.
* Position - Quelle position du canal TeamRace active ce modèle.

Aucune configuration de contrôleur de vol n'est nécessaire. La sélection du récepteur est complètement transparente au contrôleur de vol -- les canaux cesseront de se mettre à jour et ça devrait mettre en failsafe comme d'habitude. **NOTE** Les servos attendront 1s avant de basculer vers les positions de failsafe, ce qui peut être plus long que normal (le LQ descendant à 0 est généralement plus rapide que le timeout dur de 1s).

Le Team Racing fonctionne en mode de switch Hybrid et Wide ainsi qu'aux modes de paquets FullRes. Quand le récepteur est dans un mode TeamRace Mismatch, la LED affichera le motif de clignotement / couleur "Model Mismatch". Le Lua n'affichera pas Model Mismatch, car la télémétrie sera désactivée.

## VTX Control {#vtx-control}

Aucun VTX Admin / Control n'est effectué quand on désélectionne un modèle pour l'instant à cause de la variété de façons dont un utilisateur pourrait configurer son VTX pour aller en Pit Mode : ExpressLRS VTX Admin Pit Switch, switch de mode Betaflight PitMode, ou coupure d'alimentation USER1/USER2/pinio_box. L'utilisateur doit toujours configurer sa méthode pour désactiver le VTX désélectionné en utilisant le canal Team Race. Pour la sortie série en mode CRSF, ExpressLRS garantit qu'au moins un paquet avec la position de canal désélectionné appropriée sera envoyé au contrôleur de vol pour gérer ceci.
