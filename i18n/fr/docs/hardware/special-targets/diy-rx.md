---
template: main.html
description: Construire des récepteurs ExpressLRS personnalisés basés ESP pour 2.4GHz et 900MHz.
---
![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Matériel personnalisé {#custom-hardware}

L'un des plus grands avantages d'`ExpressLRS` est peut-être le matériel personnalisé !

- 📶 [RX ESP 2.4 GHz personnalisé](#custom-esp-24-ghz-rx)
- 📡 [RX ESP 900 MHz personnalisé](#custom-esp-900-mhz-rx)
- ⚡ [Flashage du RX basé ESP](#flashing-custom-rx)

### RX ESP 2.4 GHz personnalisé {#custom-esp-24-ghz-rx}

<figure markdown>
![20x20 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_20x20/v2.0/img/top.PNG){ width=40% }
<figcaption markdown>[20x20 RX](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_20x20)</figcaption>
</figure>

- Empreinte 20x20 et utilise des composants SMD de taille 0805. Les composants SMD ont été positionnés sur le PCB de manière à faciliter leur soudure au fer. 🚸

<figure markdown>
![RX Nano](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/2400MHz/RX_Nano/img/front.jpg){ width=40% }
<figcaption markdown>[ELRS Nano](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/2400MHz/RX_Nano)</figcaption>
</figure>

- Le RX `ELRS Nano` fait 18mm x 11mm et utilise le même pinout que le RX `Crossfire Nano`. Ceci permet un montage direct sur des contrôleurs de vol compatibles. ⚠️ Ce PCB utilise des composants SMD 0402 et requerra une station de rework à air chaud et probablement un microscope. 🔬

### RX ESP 900 MHz personnalisé {#custom-esp-900-mhz-rx}

<figure markdown>
![900 Mini](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_Mini_v0.1/img/front.jpg){ width=25% }
![20x20 900 RX](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/PCB/900MHz/RX_20x20_0805_SMD/img/populated_side_1.jpg){ width=25% }
![esp01F 900 RX](https://images-na.ssl-images-amazon.com/images/I/51BwxcbSjoL._AC_SL1440_.jpg?raw=true){ width=25% }
</figure>

* Utilise l'`ESP-01F` pour le WiFi et un `RFM95` pour notre affaire 🕴️
* Requiert de commander des PCBs depuis des fichiers Gerber, une puce régulateur, quelques passifs, un `ESP-01F` et un `RFM95` (915/868MHz)
* Plusieurs designs de PCB RX [sont disponibles](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) ✅
    * [`20x20 RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0603_SMD)
        * antenne SMD discrète pour Wifi et RF soudée directement au PCB
        * Target DIY_900_RX_ESP8285_SX127x_via_UART
    * [`20x20 RX 0805`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_20x20_0805_SMD) - plus facile à construire à cause de pièces SMD plus grosses. Antenne PCB pour Wifi et connecteur `u.fl` pour RF
    * [`Mini RX`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB/900MHz/RX_Mini_v1.1) - le form factor le plus petit, le poids le plus léger et le coût le plus bas par PCB
* Si vous avez besoin d'aide pour souder, veuillez vérifier [cette vidéo](https://www.youtube.com/watch?v=fqHleZjTaH8)

### Flashage du RX personnalisé {#flashing-custom-rx}

#### Avant de commencer {#before-you-start}

* Les étapes pour builder sont dans chaque [`README.md`](https://github.com/ExpressLRS/ExpressLRS-Hardware/tree/master/PCB) individuel pour le RX de votre choix
* Si vous utilisez un `ESP-12F` au lieu d'un `ESP-01F` il est recommandé de suivre [ce tutoriel](https://github.com/ExpressLRS/ExpressLRS/wiki/ESP-Backpack-Addon#board-esp12f) mais d'utiliser le target RX approprié 🧑‍🏫

#### Le faire flasher {#get-it-flashed}

* Connectez l'adaptateur série à `GND`, `TX`, `RX`, et le `3V3` ou `5V` approprié.
* Additionnellement, connectez `IO0` à `GND` pour activer le bootloader et permettre le flashage
* Pas mal d'adaptateurs série ont `TX` et `RX` inversés, mal étiquetés, ou les deux 😸. Veuillez double-vérifier !
* Enfin, sélectionnez le target RX approprié, assurez-vous que vos user defines sont corrects, et appuyez sur `Upload` dans PlatformIO
