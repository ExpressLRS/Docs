---
template: main.html
description: Eine kurze Anleitung, wie man einen Lüfter an deinem mit ExpressLRS geflashten FrSky R9M-Modul hinzufügt.
---

![Hardware-Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

Anfangs wurde dieser Mod von [Niklas Voigt](https://discordapp.com/users/773143572354039828) und Seba112PL als Beta-Tester ins Leben gerufen und ist noch in Arbeit.. wenn du Vorschläge hast, zögere nicht, Kontakt aufzunehmen.

!!! warning "HAFTUNGSAUSSCHLUSS"
    Nutzer haben [Temperaturprobleme](https://github.com/ExpressLRS/ExpressLRS/issues/429) auf dem R9M erlebt, die die Link-Qualität verschlechtern. Wir empfehlen, die niedrigste Leistungsstufe zu verwenden, die du für deinen Flug brauchst, und dynamische Leistung jederzeit einzuschalten (ELRS v2.0+)

!!! hint "Heißer Tipp"
    Es mag kontraintuitiv wirken, aber weniger Leistung zu verwenden könnte für längere Flugzeiten und mehr Reichweite helfen, indem es die Hitze reduziert. ELRS braucht nicht viel Energie, und sieh dir das [Long-Range-Leaderboard](https://github.com/ExpressLRS/ExpressLRS#current-leaderboard) an

## 1W-Mod {#1w-mod}
!!! warning WARNUNG 
    Mit diesem Mod ist dein R9M weiterhin auf 1W begrenzt

<figure markdown>
![1W-Mod oben](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-top.png){ width=40% }
![1W-Mod unten](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-bottom.png){ width=40% }
</figure>

Du brauchst einen **20x20mm** oder **25x25mm** **Lüfter** in der **5V**-Version. 
Beide Größen werden unterstützt. Um den Lüfter in der Abdeckung zu sichern, kannst du **2x M2-Schrauben** verwenden; ein Gewinde ist bereits im Druck vorhanden.
Du kannst die Pins des Lüfters direkt an den **5V-Port des R9M** löten oder den [**Steuerbaren Lüfter-Mod**](#controllable-fan-mod) verwenden, der den Lüfter per Software steuern kann (der Lüfter bläst nur bei >250mW). 

Das R9M-Lüfter-Mod-Cover besteht aus vier Teilen und einem Aufkleber:

<figure markdown>
![r9m Lüfter-Mod-Cover](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/STL/R9M-Fan-Mod-Case/view-description.png){ width=50% }
</figure>

### Download {#download}

* [R9M-Fan-Case-Cover.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Cover.stl)
* [R9M-Fan-Case-Pins.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Pins.stl)
* [R9M-Fan-Case-XT30.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-XT30.stl)
* [R9M-Fan-Case-Standoff.stl](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-Fan-Case-Standoff.stl) (2x)
* [R9M-ExpressLRS-900MHz.pdf](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/R9M-ExpressLRS-900Mhz.pdf)

oder von [Thingiverse](https://www.thingiverse.com/thing:4829360)

## Steuerbarer Lüfter-Mod {#controllable-fan-mod}

Zusätzlich zum Lüfter brauchst du einen NPN-Transistor (z. B. `2N4401`) oder einen N-Kanal-MOSFET (z. B. `BS170` hat eingebaute Schottky-Diode) und einen Widerstand (200-3k7)

<figure markdown>
![Lüfter-Mod Steuerbar](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/n-channel-mosfet.png){ width=40% }'
![Lüfter-Mod Steuerbar via NPN-Transistor](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/npn-transistor.png){ width=40% }
</figure>

### R9M2019-Build-Hinweis {#r9m2019-build-notice}

Die PB9-Pad-Position auf dem R9M2019-Modul ist etwas anders. Bitte siehe das Foto.

<figure markdown>
![PB9-Pad-Position](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/R9M2019.png){ width=40% }
<figcaption>PB9-Pad-Position</figcaption>
</figure>

## 2W-Mod {#2w-mod}

!!! warning WARNUNG
    Mache dies nur, wenn du dich mit dem Modden von Hardware wohlfühlst

Zusätzlich zum [3D-gedruckten Cover](#download) & dem [**Steuerbaren Lüfter-Mod**](#controllable-fan-mod) brauchst du:

* Fan + Heatsink `"2507 25MM 25x25x13MM Hydraulic bearing Graphics card Cooling fan with heat sink 5V 12V m.2 SSD Fan with 2pin"`
* Thermal Pad 0.5mm `"1pc 100mmx100mmx0.5mm GPU Northbridge IC LED Chipset Heatsink Cooling Conductive Silicone Thermal Pad,100x100x0.5mm w/ 3.2W/M-K"`

Die Schraubenköpfe werden abgeschnitten, um die Höhe zu reduzieren.

<figure markdown>
![Kühlkörper-Ansicht 1](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink.jpeg){ width=40% }
![Kühlkörper-Ansicht 2](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink2.jpeg){ width=40% }
![Kühlkörper-Ansicht 3](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink4.jpeg){ width=40% }
![Kühlkörper-Ansicht 4](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/heatsink5.jpeg){ width=40% }
</figure>

Wie du auf Bild 3 sehen kannst, ist der 5V-Lüfter mit der Stromquelle des Moduls verbunden, also wird der Lüfter mit etwas Überspannung betrieben und dreht mit höherer rpm... lange getestet und sollte kein Problem für den Lüfter sein.
Wenn du nicht weißt, wie du 2W in der Firmware erlaubst, mache diesen Mod nicht!🤦‍♂️

## Hier sind ein paar Nachbauten {#here-are-some-makes}

<figure markdown>
![Nachbau 1](https://github.com/ExpressLRS/ExpressLRS-Hardware/raw/master/STL/R9M-Fan-Mod-Case/view-real.jpg){ width=40% }
![Nachbau 2](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make2.jpeg){ width=40% }
![Nachbau 3](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make3.jpeg){ width=40% }
![Nachbau 4](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/wiki-from-discord/make4.jpeg){ width=40% }
</figure>
