---
template: main.html
description: ExpressLRS peut conserver une configuration par modèle éliminant le besoin d'ajuster vos paramètres chaque fois que vous changez de modèles dans la radiocommande.
---

![Bannière logicielle](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Configuration de modèle {#model-configuration}

ExpressLRS stocke des configurations séparées pour chaque numéro CRSF Receiver configuré dans OpenTX/EdgeTX. Ceci peut être utilisé avec ou sans model matching.

Par exemple (sans model match), un drone unique utilisé pour le long-range et le freestyle peut avoir ses paramètres RF changés rapidement en changeant le modèle sur la radiocommande. 

Inversement, activer le model match assure que le récepteur ne sort les signaux de contrôle que quand le numéro Receiver et le numéro Model Match correspondent, prévenant le contrôle accidentel du mauvais aéronef. 

La valeur est montrée surlignée ci-dessous sur un TX16s.

<figure markdown>
![configuration de modèle](../assets/images/modelcfg.jpg){ width=80% }
</figure>

Les paramètres stockés par numéro Receiver sont :

| Paramètre | Description |
|---|---|
| Débit de paquets | La fréquence de mise à jour RC (500Hz, 250Hz, etc) |
| Ratio de télémétrie | Ratio de télémétrie (Off, 1:128, 1:64, etc) |
| Mode de switch | Méthode pour envoyer les switches au récepteur |
| Model Match | Active la fonctionnalité model match (voir ci-dessous) |
| Puissance max | Niveau de puissance de sortie de l'émetteur |
| Dynamic Power | Active le switching de Dynamic Power |

Tous les autres paramètres de configuration sont globaux pour tous les numéros Receiver. Note : pas "par récepteur" mais "par numéro Receiver". Pour les détails à propos des paramètres configurables, voir [Configuration Lua](../quick-start/transmitters/lua-howto.md#understanding-and-using-the-lua-script).

## Model Match {#model-match}

ExpressLRS utilise une binding phrase, ce qui signifie que l'émetteur se connectera à n'importe quel récepteur construit avec cette binding phrase. Model Match est une fonctionnalité qui prévient une connexion complète si le numéro Model Match ne correspond pas. Dans ce mode, le récepteur se connectera à la radiocommande, mais aucune donnée ne sera envoyée du récepteur au contrôleur de vol. Ceci permet à un utilisateur de forcer que le modèle sélectionné dans OpenTX ne se connecte qu'à un récepteur spécifique, par exemple prévenant l'utilisation d'une définition de modèle quad OpenTX avec un modèle aile fixe.

Les termes numéro Receiver (défini dans OpenTX/EdgeTX) et numéro Model Match (défini dans le récepteur) sont utilisés de façon interchangeable ici -- ils sont les mêmes.

Si l'option `Model Match` est **Off**, alors seulement les récepteurs sans numéro Model Match (255) peuvent être connectés. Si l'option `Model Match` est **On**, alors le numéro Receiver configuré dans la configuration du module externe (comme illustré dans l.image ci-dessus) doit correspondre au numéro Model Match stocké sur le module récepteur pour que le récepteur et l'émetteur se connectent complètement.

L'implémentation suit cet ensemble de règles pour gérer les demi-connexions / connexions complètes

| ModelMatch TX | TX Receiver ID | RX Model ID | Résultat |
|---|---|---|---|
| Off | Tout | Off | **Se connecte / Communique comme d'habitude** |
| Off | Tout | A | Se connecte mais ne communique pas au FC |
| On | Tout | Off | Se connecte mais ne communique pas au FC |
| On | A | A | **Se connecte / Communique comme d'habitude** |
| On | B | A | Se connecte mais ne communique pas au FC |

### Définir le numéro Model Match {#setting-model-match-number}

* Définissez le numéro Receiver à utiliser dans le Model Setup OpenTX -> External Module -> Receiver
* Assurez-vous que le récepteur à assigner est connecté et a un LQ élevé
* Utilisez le Lua ExpressLRS pour définir l'option Model Match à "On"
* Le récepteur a maintenant son numéro Model Match défini pour correspondre au numéro Receiver et ne se connectera complètement que quand il utilise ce numéro Receiver.

**_Alternatively_**

* Pour les modules RX avec WiFi, utilisez le WebUI pour définir le Model Match directement. "Model Match" doit toujours être défini à "On" dans la config Lua.

<figure markdown>
![WebUI Model Match](../assets/images/modelmatchwebui.png)
</figure>

### Effacer le numéro Model Match {#clearing-model-match-number}

* Assurez-vous que le récepteur à assigner est connecté et a un LQ élevé
* Utilisez le Lua ExpressLRS pour définir l'option Model Match à "Off"
* Le récepteur a maintenant son numéro Model Match effacé et se connectera avec n'importe quel profil de configuration qui a Model Match défini à "Off"

**_Alternatively_**

* Pour les modules RX avec WiFi, utilisez le WebUI pour définir le Model Match à 255 pour désactiver le matching. "Model Match" doit toujours être défini à "Off" dans la config Lua.
