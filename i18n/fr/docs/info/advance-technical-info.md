---
template: main.html
description: Référence de débogage technique pour les codes de statut Lua et les defines de logging de debug.
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

Cette page couvre les aspects plus techniques pour déboguer par vous-même.

## Lua Status {#lua-status}
En état normal, le coin supérieur droit du Lua affichera `-` ou `C` pour le statut de connexion RX. En Warning ou Critical Warning, le coin supérieur droit du Lua affichera un nombre pour déboguer. Le titre Lua n'affiche que le warning le plus critique actuel.

En convertissant le nombre dans le coin supérieur droit en bits, vous pouvez décoder les warnings en cours.

| Bit | Statut | Solution |
| ---- | -------------------------------- | ----------------------------------------------------------------- |
0 | Statut de connexion RX | connectez un RX avec un ratio TLM autre que ``Off`` |
1 | Reserved Status ||
2 | Model Mismatch Warning | définissez ModelMatch à Off ou Sélectionnez/Définissez le Model ID correct |
3 | Statut Armed | Le Lua devrait être fermé pour maximiser la Stick Command envoyée |
4 | Reserved Warning | |
5 | Pas pendant la connexion | Ne changez pas ce paramètre quand connecté à un RX |
6 | Critical Warning réservé | |
7 | Critical Warning réservé | |

## Journalisation DEBUG {#debug-logging}
| Defines | Description |
| -------------------------------- | ----------------------------------------------------------------- |
| `-DDEBUG_LOG` | Active les messages de debug, si désactivé alors toutes les options de débogage (commençant par DEBUG_) sont désactivées |
| `-DDEBUG_LOG_VERBOSE` | Utilisez DEBUG_LOG_VERBOSE à la place (ou les deux) pour voir le logging de debug verbeux (des trucs spammy) |
| `-DDEBUG_RX_SCOREBOARD` | Imprime une lettre pour chaque paquet reçu ou manqué (débogage RX) |
| `-DDEBUG_CRSF_NO_OUTPUT` | N'envoie pas les messages RC sur UART |
| `-DDEBUG_BF_LINK_STATS` | Ces options de débogage envoient de l'information extra à Betaflight dans le paquet LinkStatistics |
