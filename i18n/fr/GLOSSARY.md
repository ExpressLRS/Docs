# Glossaire français (fr-FR) — ExpressLRS Docs

Termes récurrents pour la traduction. Les noms de produits, marques, protocoles et
acronymes restent en anglais (voir aussi `.cache/i18n-brief/RULES.md`).

| English | Français | Notes |
| --- | --- | --- |
| receiver | récepteur | RX |
| transmitter | émetteur | TX ; attention : la radio de commande est aussi parfois « transmitter » |
| TX module | module TX | module d'émission externe |
| radio / radio handset | radio / radiocommande | « handset » = radiocommande (OpenTX/EdgeTX) |
| flight controller (FC) | contrôleur de vol (FC) | garder FC dans les acronymes |
| firmware | firmware | garde « firmware » (courant) ; variante « micrologiciel » à éviter |
| flash / flashing | flasher / flashage | « reflashing » = reflashage |
| flash (verb: write FW) | flasher | |
| update | mise à jour / mettre à jour | |
| bind / binding | binding | terme consacré ; éviter « appairage » |
| bind (verbe) | biner / binder | verbe communautaire « biner », participe « biné » ; éviter « binader/binadé » ; « bouton de binding », « message de binding » |
| binding phrase | Binding Phrase | nom du champ dans le Configurator : garder en anglais |
| packet rate | Packet Rate | libellé d'interface Lua/OpenTX : garder en anglais ; prose : « débit de paquets » |
| telemetry | télémétrie | |
| telemetry ratio | ratio de télémétrie | |
| power / output power | puissance / puissance de sortie | |
| switch | switch | interrupteur d'une radiocommande ; garder « switch » |
| model match | Model Match | nom de fonctionnalité : garder en anglais |
| passthrough | passthrough | garder en anglais |
| bootloader | bootloader | garder en anglais |
| bootloader mode | mode bootloader | |
| solder / soldering | souder / soudure | |
| pads | pads | gardés en anglais (pad TX, pad RX) ; variante « plot » à éviter |
| wiring | câblage | |
| wire up | câbler | |
| uninverted / inverted | non-inverseur / inverseur | « uninverted RX pad » = pad RX non-inverseur |
| Wi-Fi hotspot | point d'accès Wi-Fi | le récepteur ESP crée un hotspot |
| Web UI | interface Web | nommer « Web UI » quand c'est le nom du composant ; traduire en prose |
| Lua script | script Lua | « Lua » s'écrit avec les 3 premières lettres en minuscules |
| Configurator | Configurator | nom du logiciel : ExpressLRS Configurator, jamais traduit |
| target | target | nom de compilation dans le Configurator : garder en anglais |
| build | build / compilation | « Build & Flash » est un libellé : garder en anglais |
| LED | LED | féminin en français : « les LED » |
| antenna | antenne | |
| range | portée | « long range » = longue portée |
| link quality (LQ) | qualité de lien (LQ) | pourcentage de paquets reçus |
| LQI | LQI | garder l'acronyme |
| RSSI | RSSI | garder l'acronyme |
| failsafe | failsafe | garder en anglais (courant) ; éviter « sécurité d'échec » |
| arming | armement | « arming disable » reste en anglais si libellé d'interface |
| backpack | backpack | garder en anglais |
| VRx | VRx | garder en anglais (réception vidéo) |
| goggles | lunettes | « FPV goggles » = lunettes FPV |
| unbricking | unbricking | garder en anglais ; expliquer à la première occurrence |
| bricked | HS (définitif) / « brique » | « bricked device » = appareil HS suite à un flashage raté |
| troubleshooting | dépannage | |
| power cycle | coupure/rétablissement d'alimentation | « unplug-replug » = débrancher/rebrancher |
| plug / unplug | brancher / débrancher | |
| pin | broche | |
| header | header | garder en anglais ; « connecteur » selon contexte |
| button | bouton | |
| menu | menu | |
| tab (UI tab) | onglet | ex. onglet « Ports » de Betaflight Configurator |
| via (as in "via WiFi") | via | « via WiFi », « via Passthrough » : via est correct en français |
| UART | UART | garder l'acronyme |
| CRSF | CRSF | garder l'acronyme |
| SBUS | SBUS | garder l'acronyme |
| PWM | PWM | garder l'acronyme |
| SPI | SPI | garder l'acronyme |
| ESP-based | basé sur ESP | récepteurs à ESP8285/ESP32 |
| OpenTX / EdgeTX | OpenTX / EdgeTX | noms propres |
| Betaflight | Betaflight | nom propre ; « Betaflight Configurator » jamais traduit |
| INAV | INAV | nom propre |
| ArduPilot | ArduPilot | nom propre (casse officielle : ArduPilot) |
| VTX | VTX | caméra émettrice vidéo ; garder l'acronyme |
| OSD | OSD | garder l'acronyme |
| OTA | OTA | mettre à jour Over The Air |
| tracker | tracker | suivre/trackeur ; garder « tracker » |
| drone / quad | drone / quad | |
| bench test | test sur établi | |
| binding method | méthode de binding | |
| version string | chaîne de version | ex. 3.1.2 |
| sync (sync up) | se synchroniser | |
| DIY | DIY | garder en anglais |
| module bay | baie de module | « module bay lite » = baie de module lite |

## Style rules

- Vouvoiement (« vous ») dans tout le site, y compris les instructions à l'utilisateur.
- Pas d'espace avant `:`, `;`, `!`, `?` (ponctuation française simple, sans espace insécable).
- Les libellés d'interface d'ExpressLRS Configurator, du script Lua et de la Web UI,
  ainsi que ceux de Betaflight Configurator, restent exactement en anglais
  (ex. **Build & Flash**, `Packet Rate`, **Binding Phrase**), éventuellement suivis
  d'une traduction entre parenthèses à la première occurrence sur la page.
- Noms de produits, marques et protocoles restent en anglais : ExpressLRS, ELRS,
  Betaflight, INAV, EdgeTX, OpenTX, ArduPilot, RadioMaster, Happymodel, Jumper,
  BetaFPV, CRSF, SBUS, UART, PWM, SPI, TX, RX, FC, ESP32, STM32, LNA, Lua.
- « firmware », « firmware » : toujours en anglais, jamais « micrologiciel ».
- Noms de targets de compilation en anglais (ex. `DIY2400TX`, `BETAFPV2400`).
- « binding » reste en anglais ; « Binding Phrase » (nom du champ) en anglais.
- Garder les nombres, unités et valeurs inchangés ; traduire uniquement la prose.
