---
template: main.html
description: Un court guide sur comment ajouter un ventilateur sur votre module FrSky R9M flashé avec ExpressLRS.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

À l'origine, ce mod a été conçu par [Niklas Voigt](https://discordapp.com/users/773143572354039828) et Seba112PL, qui en était le beta testeur, et reste un travail en cours.. si vous avez des suggestions, n'hésitez pas à les partager.

!!! warning "AVERTISSEMENT"
    Les utilisateurs ont expérimenté des [problèmes de température](https://github.com/ExpressLRS/ExpressLRS/issues/429) sur R9M qui dégradent la qualité de lien. Nous recommandons d'utiliser le réglage de puissance le plus bas requis pour votre vol et d'activer la puissance dynamique tout le temps (ELRS v2.0+)

!!! hint "Astuce"
    Cela pourrait sembler contre-intuitif, mais utiliser moins de puissance pourrait aider pour des temps de vol plus longs et plus de portée en réduisant la chaleur. ELRS ne requiert pas beaucoup d'énergie et en regardant le [tableau des leaders longue portée](https://github.com/ExpressLRS/ExpressLRS#current-leaderboard)

## Mod 1W {#1w-mod}
!!! warning AVERTISSEMENT 
    Avec ce mod votre R9M est toujours limité à 1W

<figure markdown>
![mod 1W dessus](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-top.png){ width=40% }
![mod 1w dessous](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-bottom.png){ width=40% }
</figure>

Vous avez besoin d'un **ventilateur** **20x20mm** ou **25x25mm** en version **5V**. 
Les deux tailles sont supportées. Pour fixer le ventilateur dans le cover, vous pouvez utiliser **2x vis M2** : le filetage est déjà prévu dans l'impression.
Vous pouvez souder les pins du ventilateur directement au **port 5v du R9M** ou utiliser le [**Mod de ventilateur contrôlable**](#controllable-fan-mod) qui peut contrôler le ventilateur hors logiciel (le ventilateur souffle seulement à >250mW). 

Le R9M Fan Mod Cover est construit à partir de quatre pièces et un sticker :

<figure markdown>
![Cover du Fan Mod R9M](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-description.png){ width=50% }
</figure>

### Téléchargement {#download}

* [R9M-Fan-Case-Cover.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Cover.stl)
* [R9M-Fan-Case-Pins.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Pins.stl)
* [R9M-Fan-Case-XT30.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-XT30.stl)
* [R9M-Fan-Case-Standoff.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Standoff.stl) (2x)
* [R9M-ExpressLRS-900MHz.pdf](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-ExpressLRS-900Mhz.pdf)

ou depuis [Thingiverse](https://www.thingiverse.com/thing:4829360)

## Mod de ventilateur contrôlable {#controllable-fan-mod}

En plus du ventilateur, vous aurez besoin d'un transistor NPN (p. ex. `2N4401`) ou d'un MOSFET N-Channel (p. ex. `BS170`, avec sa diode Schottky intégrée) et d'une résistance (200-3k7)

<figure markdown>
![Mod ventilateur contrôlable](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/n-channel-mosfet.png){ width=40% }'
![Mod ventilateur contrôlable via transistor NPN](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/npn-transistor.png){ width=40% }
</figure>

### Avis de build R9M2019 {#r9m2019-build-notice}

L'emplacement du pad PB9 sur le module R9M2019 est un peu différent. Veuillez voir la photo.

<figure markdown>
![emplacement du pad PB9](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/R9M2019.png){ width=40% }
<figcaption>emplacement du pad PB9</figcaption>
</figure>

## Mod 2W {#2w-mod}

!!! warning AVERTISSEMENT
    Ne faites ceci que si vous êtes à l'aise avec la modification de matériel

En plus du [Cover imprimé 3D](#download) & du [**Mod de ventilateur contrôlable**](#controllable-fan-mod) vous aurez besoin :

* Ventilateur + Radiateur `"2507 25MM 25x25x13MM Hydraulic bearing Graphics card Cooling fan with heat sink 5V 12V m.2 SSD Fan with 2pin"`
* Thermal Pad 0.5mm `"1pc 100mmx100mmx0.5mm GPU Northbridge IC LED Chipset Heatsink Cooling Conductive Silicone Thermal Pad,100x100x0.5mm w/ 3.2W/M-K"`

Les têtes de vis sont coupées pour réduire la hauteur.

<figure markdown>
![vue radiateur 1](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink.jpeg){ width=40% }
![vue radiateur 2](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink2.jpeg){ width=40% }
![vue radiateur 3](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink4.jpeg){ width=40% }
![vue radiateur 4](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink5.jpeg){ width=40% }
</figure>

Comme vous pouvez le voir sur la photo 3, le ventilateur 5v est connecté à la source d'alimentation du module, alors le ventilateur est utilisé avec un peu de surtension et tourne à un rpm plus élevé... testé pendant longtemps et ne devrait pas être un problème pour le ventilateur.
Si vous ne savez pas comment permettre le 2W dans le firmware, ne faites pas ce mod !🤦‍♂️

## Voici quelques réalisations {#here-are-some-makes}

<figure markdown>
![réalisation 1](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/view-real.jpg){ width=40% }
![réalisation 2](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make2.jpeg){ width=40% }
![réalisation 3](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make3.jpeg){ width=40% }
![make 4](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make4.jpeg){ width=40% }
</figure>
