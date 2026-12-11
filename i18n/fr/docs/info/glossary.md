---
template: main.html
description: Glossaire des termes, abréviations, et concepts techniques ExpressLRS.
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

## Mots techniques avec explications {#technical-words-with-explanations}

Ci-dessous vous pouvez trouver une liste de termes sur lesquels vous pourriez ne pas être sûr, ainsi que quelques abréviations communes :

- `BL` : Bootloader, charge le FW
- `CRSF` : TBS Crossfire ; dans notre cas, le terme désigne plus souvent le protocole de communication entre le TX et le module TX d'un côté, et le RX et le FC de l'autre
- `ESC` : Contrôleur de vitesse électronique
- `FC` : Contrôleur de vol
- `FW`: Firmware
- `LQ` : Link Quality, pourcentage de paquets attendus reçus. Notre méthode préférée de mesurer la qualité du lien de contrôle
- `Lua` : Signifie "Lune" en portugais. Ainsi, la bonne façon de l'écrire est « Lua », et non tout en majuscules. Le script Lua ExpressLRS peut être installé sur une radio OpenTX, pour alterer facilement les paramètres TX comme Packet rate, Telemetry ratio et Output power. Mais montre aussi si la radio (OpenTX) communique correctement avec le module. (p. ex. 0:50, 0:150, 0:200 et ainsi de suite.)
- `MCU` : Micro Controller Unit, désigne généralement un contrôleur de système embarqué par opposition à un gros CPU
- `OSD` : On Screen Display, voir [cette page pour les instructions de configuration dans BF](../quick-start/pre-1stflight.md#rssi-and-link-quality)
- `OTA` : Mettez à jour votre appareil `Over The Air` (WiFi)
- `OTX`: OpenTX
- `RSSI` : Received Signal Strength Indicator, version « arbitraire » mise à l'échelle de `RSSI dBm` ou du LQ. [Santé du signal : LQI et RSSI expliqués](../info/signal-health.md)
- `RSSI dBm` : Mesure du niveau de puissance mesurée en dBm. Fondamentalement, à quel point le signal reçu est fort
- `S.Port` : SmartPort, parfois référée comme `sport`. Protocole « télémétrie » FrSky. Le `S.Port` est aussi utilisé pour mettre à jour les récepteurs FrSky.
- `DVDA` : Deja Vu Diversity Aid, aussi référée comme mode D. Ce mode envoie le même paquet plusieurs fois consécutivement (2 fois pour D-250 et 4 pour D-500). Ceci augmente le LQ au détriment de la portée et de la latence. 
- `FLRC` : Fast Long Range Communication, aussi connu comme mode F. C'est un terme qui combine quelques techniques de traitement du signal (démodulation, correction d'erreur de forwarding et interlacing) pour permettre des débits de données élevés. Ceci résulte en une latence plus basse et une portée comparable (ou plus courte).

À suivre.
