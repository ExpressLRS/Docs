---
template: main.html
description: Um guia curto sobre como adicionar um ventilador no seu módulo FrSky R9M flasheado com ExpressLRS.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

Inicialmente, este mod foi criado por [Niklas Voigt](https://discordapp.com/users/773143572354039828) e Seba112PL como beta tester e ainda está em andamento... se você tem sugestões, não hesite em entrar em contato.

!!! warning "AVISO"
    Usuários experimentaram [problemas de temperatura](https://github.com/ExpressLRS/ExpressLRS/issues/429) no R9M que degradam a qualidade de link. Recomendamos que você use a configuração de potência mais baixa requerida para o seu voo e ligue a Potência Dinâmica a todo momento (ELRS v2.0+)

!!! hint "Dica de ouro"
    Pode parecer contra-intuitivo, mas usar menos potência pode aumentar o tempo de voo e o alcance, ao reduzir o calor. O ELRS não requer muita energia e, olhando o [placar de líderes de longo alcance](https://github.com/ExpressLRS/ExpressLRS#current-leaderboard)

## Mod de 1W {#1w-mod}
!!! warning "AVISO"  
    Com este mod o seu R9M ainda está limitado a 1W

<figure markdown>
![mod 1W topo](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-top.png){ width=40% }
![mod 1w embaixo](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-bottom.png){ width=40% }
</figure>

Você precisa de uma **ventilador** de **20x20mm** ou **25x25mm** na versão de **5V**.  
Ambos os tamanhos são suportados. Para fixar o ventilador na tampa você pode usar **2x parafusos M2**; a rosca já vem na impressão 3D.
Você pode soldar os pinos do ventilador diretamente à **porta 5v do R9M** ou usar o [**Controllable Fan Mod**](#controllable-fan-mod) que pode controlar o ventilador via software (o ventilador só sopra a >250mW).  

A Tampa do Mod de Ventoinha R9M é construída de quatro partes e um Adesivo:

<figure markdown>
![Tampa do Mod de Ventoinha R9M](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-description.png){ width=50% }
</figure>

### Download {#download}

* [R9M-Fan-Case-Cover.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Cover.stl)
* [R9M-Fan-Case-Pins.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Pins.stl)
* [R9M-Fan-Case-XT30.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-XT30.stl)
* [R9M-Fan-Case-Standoff.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Standoff.stl) (2x)
* [R9M-ExpressLRS-900MHz.pdf](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-ExpressLRS-900Mhz.pdf)

ou do [Thingiverse](https://www.thingiverse.com/thing:4829360)

## Controllable Fan Mod {#controllable-fan-mod}

Adicionalmente à ventilador, você vai precisar de um Transistor NPN (ex.: `2N4401`) ou MOSFET de Canal N (ex.: `BS170` tem Diodo Schottky embutido) e um resistor (200-3k7)

<figure markdown>
![Fan Mod Controllable](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/n-channel-mosfet.png){ width=40%}'
![Fan Mod controlável via transistor NPN](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/npn-transistor.png){ width=40% }
</figure>

### Aviso de Build do R9M2019 {#r9m2019-build-notice}

A localização do pad PB9 no módulo R9M2019 é um pouco diferente. Por favor, veja a foto.

<figure markdown>
![localização do pad PB9](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/R9M2019.png){ width=40% }
<figcaption>Localização do pad PB9</figcaption>
</figure>

## Mod de 2W {#2w-mod}

!!! warning "AVISO"
    Só faça isto se você estiver confortável em modificar hardware

Adicionalmente à [Tampa Impressa em 3D](#download) & ao [**Controllable Fan Mod**](#controllable-fan-mod) você vai precisar de:

* Fan + Heatsink `"2507 25MM 25x25x13MM Hydraulic bearing Graphics card Cooling fan with heat sink 5V 12V m.2 SSD Fan with 2pin"`
* Thermal Pad 0.5mm `"1pc 100mmx100mmx0.5mm GPU Northbridge IC LED Chipset Heatsink Cooling Conductive Silicone Thermal Pad,100x100x0.5mm w/ 3.2W/M-K"`

As cabeças dos parafusos são cortadas para reduzir a altura.

<figure markdown>
![vista do dissipador 1](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink.jpeg){ width=40% }
![vista do dissipador 2](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink2.jpeg){ width=40% }
![vista do dissipador 3](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink4.jpeg){ width=40% }
![vista do dissipador 4](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink5.jpeg){ width=40% }
</figure>

Como você pode ver na imagem 3, o ventilador de 5v é conectado à fonte de energia do módulo, então o ventilador é usado com alguma sobre-tensão e gira com rpm mais alta... testada por muito tempo e não deve ser um problema para o ventilador.
Se você não sabe como permitir os 2W no firmware, não faça este mod!🤦‍♂️

## Aqui Estão Alguns Fazedores {#here-are-some-makes}

<figure markdown>
![fazer 1](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/view-real.jpg){ width=40% }
![fazer 2](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make2.jpeg){ width=40% }
![fazer 3](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make3.jpeg){ width=40% }
![fazer 4](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make4.jpeg){ width=40% }
</figure>
