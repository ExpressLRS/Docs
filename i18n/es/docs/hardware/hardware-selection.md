---
template: main.html
description: ¿Qué hardware ExpressLRS (ELRS) comprar? ¿Cuál es la diferencia entre el hardware ExpressLRS?
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

ExpressLRS está #bendecido con la ventaja de que hay muchas opciones de transmisores y receptores disponibles de una variedad de fabricantes. Esto suscita la pregunta "¿cuál es el mejor?". No hay una opción óptima de hardware, solo una que tiene las funciones que quieres por el precio que quieres pagar en el tamaño que lo quieres. ExpressLRS no recomienda una marca o modelo específico, pero proporciona la información para ayudarte a seleccionar el hardware ELRS adecuado para tus necesidades. La siguiente página enumerará fabricantes y funciones a tener en cuenta en su hardware.

!!! note Hardware soportado
    El equipo de ExpressLRS (ELRS) trabaja estrechamente con los fabricantes de hardware para revisar y probar dispositivos. Un target específico se añade al ELRS Configurator solo después de que este proceso de validación esté completo.
	
    Si el hardware no está listado en el Configurator, o no cumplió los requisitos del proyecto, o el fabricante eligió no colaborar con el proyecto ELRS. En estos casos, el soporte debería buscarse directamente del fabricante.
	
    Conclusión: Siempre consulta el ELRS Configurator para el hardware soportado, y considera apoyar a los fabricantes que contribuyen activamente al desarrollo de código abierto y al proyecto ExpressLRS 💪

## Selección de receptores {#receiver-selection}
Esta sección existe para enumerar algunas funciones comunes de los receptores y dará algunos ejemplos de receptores con estas funciones.

Cada build es diferente, pero estas son las cosas recomendadas a buscar al seleccionar un receptor:

  * **Whoops / Toothpicks / Aeronaves ligeras:** El tamaño es probablemente la función más importante, siendo un receptor ligero y pequeño y una antena a bordo la mejor elección.
  * **Quads de carreras:** El tamaño es de nuevo lo más importante. Las antenas cerámicas podrían dañarse menos fácilmente, y el alcance reducido de esconderlas dentro del cuadro está bien debido al corto alcance de vuelo. Un dipolo externo de antena de 2.4GHz todavía es bastante fácil de montar y puede esconderse para una pequeña mejora sobre la cerámica, pero viene con una posibilidad de Choppage.
  * **Quads de freestyle:** El tamaño mínimo ya no es un problema, así que los receptores de tamaño Nano son la mejor apuesta aquí. Un LNA te va a dar mejor recepción detrás de obstáculos. Las antenas externas son una ventaja también, pero necesitas ponderar lo despejado que estará la antena versus que te la corten. La diversidad puede ser de gran beneficio en escenarios de alcance medio para evitar que los nulos de antena apunten hacia los transmisores y el carbono o el concreto bloqueen una antena.
  * **Largo alcance:** Por seguro que necesitas un LNA, una antena externa, y un PA para extender el alcance de la telemetría. Esto no dice que estos sean requeridos para largo alcance; 5km es alcanzable en un receptor con antena cerámica sin LNA/PA a 250Hz/100mW con línea de visión despejada. La diversidad puede ser útil para quads de mayor alcance, para evitar que el carbono bloquee antenas o que los nulos de antena apunten hacia el transmisor en ciertas orientaciones de vuelo. Para aviones sin controlador de vuelo, los receptores PWM funcionarán genial. Para el alcance máximo absoluto, 900MHz puede hacer más, pero 2.4GHz todavía puede hacer 50+km.

??? info "Frecuencia"

    ExpressLRS ofrece tanto sistemas de 2.4GHz como de 900MHz, funcionando cada uno solo con receptores y transmisores de la misma frecuencia. 2.4GHz es la frecuencia actualmente más popular dada su legalidad, funciones y costo. Los enlaces de 2.4GHz ofrecen las tasas de paquetes más rápidas, permitiendo una sensación más fijada mientras pilotas y aún ofreciendo cantidades masivas de alcance. 900MHz es la frecuencia original de largo alcance y todavía puede ser genial para entornos con alta contaminación wifi con ligeramente mejor penetración.

    Para nuevos usuarios, a menos que planes volar cientos de kilómetros o en un entorno de alto ruido, recomendamos hardware de 2.4GHz como:

      * Happymodel EP Series
      * Radiomaster RP Series
      * NamimnoRC Flash Series

    Si tienes un sistema R9 o similar, o planeas volar más allá de rangos razonables, algunos excelentes receptores de 900MHz incluyen:

      * BetaFPV Nano900
      * Happymodel ES900RX
      * GEPRC Nano 900MHz

??? info "Tipo de antena"

    Las antenas son por donde las ondas de radio van y vienen desde el receptor. ExpressLRS ofrece muchos tipos diferentes de antenas, siendo los dipolos y las antenas cerámicas (consulta [Antenas SMD](../hardware/smd-antenna.md)) los tipos más comunes de antenas de receptor. En términos de alcance: Antena cerámica < Mini Dipolo (estilo "Minimortal-T") < Dipolo con manga < Dipolo de media onda. Un diagrama de las antenas y sus tamaños para la banda de 2.4GHz se muestra abajo:

    <figure markdown>
      ![antenna type](../assets/images/hw-selection/antennas.png)
    </figure>

    A menos que se indique lo contrario, la mayoría de los receptores tendrán un conector U.FL/IPEX que soporta antenas externas. Algunos receptores con antenas cerámicas son:

      * Happymodel EP2 
      * Radiomaster RP2
      * MatekSys R24-S

??? info "Diversidad"

    La diversidad mejora la recepción comparada con receptores estándar usando múltiples antenas. Un receptor estándar tiene una única antena, mientras que la diversidad de antenas usa dos antenas y un switch para enrutar la señal desde una u otra. La verdadera diversidad va un paso más allá usando dos chips de radio, cada uno conectado a una antena diferente, y eligiendo la de recepción más fuerte en cualquier momento dado. Esto proporciona un nivel de redundancia que es particularmente beneficioso para el vuelo donde los nulos de antena pueden apuntar hacia el piloto (p. ej. vuelo freestyle)

    <figure>
      ![diversity](../assets/images/hw-selection/diversity.png)
    </figure>

    Algunos receptores con diversidad de antenas incluyen:
      
      * Radiomaster RP3
      * Namimno Flash Diversity
      * Matek R24-D

    Algunos receptores con verdadera diversidad incluyen:

      * Happymodel EP1 Dual
      * BetaFPV SuperD

??? info "PWM"

    PWM se usa para aeronaves que no tienen controladores de vuelo y permiten control directo de ESCs y servos. Consulta la página sobre [PWM](../hardware/pwm-receivers.md) para información más profunda sobre el uso de PWM.

    Algunos receptores PWM incluyen:

      * MatekSys R24-P6
      * Happymodel EPW6
      * Radiomaster ER5A/C

??? info "PA/LNA"

    Un Amplificador de Bajo Ruido (LNA) añade directamente a tu RSSI entrante. Las ganancias típicas están en el ballpark de +12dBm, lo que se observará en el RSSI como 12dBm más alto de lo que habría sido sin el LNA. Esto es porque el LNA amplifica la señal entrante que viene de la antena antes de ir al chip RF, lo cual aumenta la sensibilidad del receptor impulsando la señal entrante. Un LNA también incrementa el ruido la misma cantidad, así que el límite de sensibilidad probablemente será menor que el valor citado por el Lua.

    Un Amplificador de Potencia (PA) incrementa la intensidad de la señal saliente y extiende el alcance de la telemetría de vuelta al TX. Sin un PA, la salida de potencia está limitada por la potencia máxima de salida del chip RF en sí (alrededor de +13dBm 20mW). Funciona de la misma manera que subir la potencia de salida en el módulo transmisor, sin embargo no es ajustable. La salida del receptor puede ejecutarse en niveles de potencia ajustables dados los necesita de alcance. La mayoría de los PAs son de 20dBm/100mW, lo que significa que la potencia de transmisión de la telemetría puede ajustarse a 10, 25, 50 o 100mW.

    Los receptores con un PA/LNA tendrán una potencia de salida de telemetría listada en dBm o mW

    Algunos receptores con un PA y LNA son los siguientes:
    
      * Radiomaster RP3 (100mW)
      * Skystars Nano SS24D (20dBm)
      * MatekSys R24-D (23dBm)
      * BetaFPV SuperD (20dBm)

??? info "Tamaño"

    El mundo FPV se sacudió cuando ELRS lanzó receptores que eran la mitad del tamaño de los receptores de tamaño "nano", incluyendo la antena a bordo, y aún tenían kilómetros de alcance a 250Hz/100mW. Un receptor pequeño puede caber en lugares estrechos, pero recuerda que esconder la antena cerámica de un receptor diminuto profundamente dentro de un stack detrás del carbono reduce su rendimiento, que ya estaba comprometido por la eliminación de amplificadores para hacerlo tan pequeño. Los receptores ELRS más grandes recuperan estos amplificadores ofreciendo mejor recepción y alcance de telemetría al costo de tamaño y peso. Las clases de tamaño comunes se muestran abajo, pero hay otros receptores con tamaños ligeramente diferentes:

    <figure>
      ![receiver size](../assets/images/hw-selection/sizes.png)
    </figure>

    Receptores de tamaño PP (los más pequeños absolutos, alcance más bajo independientemente de las antenas):

      * Happymodel EP/PP
      * Radiomaster RP
      * BetaFPV Lite

    Receptores de tamaño Nano (tamaño medio, pueden tener PA/LNA pero tienden a carecer de algunas funciones):

      * BetaFPV Nano
      * iFlight RXes
      * Namimno Flash Diversity RX
      * Axisflying Thor RX
      * Namimno Flash RX

    Receptores más grandes (los más ricos en funciones pero también significativamente más grandes)

      * Matek R24-D
      * Radiomaster RP3
      * BetaFPV SuperD

## Selección de transmisores {#transmitter-selection}
Esta sección enumera algunas funciones comunes de los transmisores y algunos ejemplos de transmisores con esas funciones

Todos tienen necesidades diferentes para un transmisor, pero las necesidades principales se reducen a tamaño, alcance e integración.

??? info "Built-In Transmitters"

    Ciertos fabricantes han hecho mandos con módulos ELRS integrados, lo cual ofrece una integración más estrecha con ELRS. Estos pueden actualizarse a través del mando así como generalmente sobre WiFi como es estándar.

    Algunos mandos con ELRS integrado incluyen:

      * RadioMaster TX16S ELRS
      * RadioMaster Zorro ELRS
      * BetaFPV Lite Radio 3 Pro ELRS
      * Jumper T-Pro
      * Jumper T-Lite v2

    Una excepción notable a esta lista es el iFlight Commando, el cual, incluyendo un TX construido dentro del mando, simplemente está cableado como un módulo externo, y colocado dentro de la carcasa. Sí soporta un módulo externo y notablemente tiene disponibles ambas opciones de 868/915MHz y 2.4GHz

??? info "Frecuencia"

    ExpressLRS ofrece tanto sistemas de 2.4GHz como de 900MHz, funcionando cada uno solo con receptores y transmisores de la misma frecuencia. 2.4GHz es la frecuencia actualmente más popular dada su legalidad, funciones y costo. Los enlaces de 2.4GHz ofrecen las tasas de paquetes más rápidas permitiendo una sensación más fijada mientras pilotas y aún ofrecen cantidades masivas de alcance. 900MHz es la frecuencia original de largo alcance y todavía puede ser genial para entornos con alta contaminación wifi con ligeramente mejor penetración.

    Para nuevos usuarios, a menos que planes volar cientos de kilómetros o en un entorno de alto ruido, recomendamos hardware de 2.4GHz como:

      * Axisflying Thor
      * RadioMaster Ranger
      * HappyModel ES24TX Pro
      * Namimno Flash

    Si quieres empujar los límites del alcance, un sistema de 900MHz podría ajustarse a tus necesidades. Algunos transmisores de 900MHz disponibles incluyen:

      * Namimno Voyager
      * Happymodel ES900TX
      * BetaFPV Micro 915/868MHz

??? info "Tamaño"

    La mayoría de los módulos transmisores ExpressLRS encajan en una de dos clases - Micro y Nano. Hay algunas excepciones que encajan en múltiples bahías o tienen funciones interesantes que pueden hacerlas funcionar mejor para tus necesidades.
    
    Los módulos Micro encajarán en la bahía JR de un transmisor estándar como una TX16s o QX7, con algunos ejemplos incluyendo:

      * RadioMaster Ranger Micro
      * Namimno Flash
      * HappyModel ES24TX
    
    Los módulos Nano encajarán en una bahía de módulo lite, como la de un Zorro, T-Pro o X-Lite, con algunos ejemplos incluyendo:

      * HappyModel ES24TX Slim Pro
      * RadioMaster Ranger Nano
      * Jumper AION Nano
      * BetaFPV Nano

    Algunas excepciones notables que pueden encajar en múltiples bahías o muy específicas incluyen:

      * HappyModel ES24TX Lite - Encaja en la Jumper T-Lite
      * Axisflying Thor - Tiene un sistema de cables para poder enchufarse a cualquier radio con salida CRSF
      * Radiomaster Ranger - incluye monturas Micro y Nano y cableado para cualquier radio compatible con CRSF

??? info "Potencia"

    La mayoría de los transmisores ELRS tienen un límite de potencia de 250mW o 500mW, pero si necesitas ir un poco más lejos, existen unos pocos módulos selectos de 1W (consulta la [ley del cuadrado inverso](https://en.wikipedia.org/wiki/Inverse-square_law) para información sobre por qué 1W no duplica el alcance sobre 500mW), Empacando ese golpe necesario para ir aún más lejos. Estos transmisores incluyen grandes disipadores de calor, ventiladores y a veces detección de temperatura para enfriar los componentes RF. Algunos de estos transmisores de 1W son:

      * HappyModel ES24TX Pro
      * RadioMaster Ranger (Full Size, Micro and Nano all are 1W)
      * Axisflying Thor
      * BetaFPV Micro TX 1W
      * RadioMaster Boxer
      * Jumper T-Pro Internal
      * NamimnoRC Flash (both OLED & non-OLED models)

??? info "Pantallas"

    Algunos transmisores incluyen una pequeña pantalla que muestra información útil y se empareja con un pequeño joystick para cambiar ajustes rápidamente sobre la marcha. Esto puede ser útil cuando se empareja con mandos que ejecutan firmware que no soporta scripts lua. Los dos tipos principales de pantallas son TFT y OLED:

    <figure>
      ![tx screens](../assets/images/hw-selection//screens.png)
    </figure>

    El único transmisor con pantalla TFT en el mercado por el momento es el Axisflying Thor TX.

    Algunos transmisores con un OLED incluyen:

      * Namimno Flash OLED
      * RadioMaster Ranger
      * BetaFPV Micro TX
      * Jumper AION Nano

??? info "Backpack"

    La mayoría de los transmisores actuales incluirán una [backpack](../hardware/backpack/esp-backpack.md), lo cual habilita la comunicación con accesorios como un VRX permitiendo una integración más estrecha con el transmisor y el dron. Los transmisores con una backpack integrada incluyen:

      * HappyModel ES24TX Pro
      * HappyModel Slim Pro
      * NamimnoRC Flash
      * AxisFlying Thor
      * RadioMaster Zorro
      * BetaFPV Micro TX 1W

??? info "Antenas"

    Además de los transmisores integrados en el mando, todos los módulos TX ELRS soportan muchas antenas, así que esto sirve como guía de tipos de antenas y conectores.

    Los módulos TX ELRS tienen dos conectores, que son visualmente similares - SMA y RP-SMA
    <figure>
      ![SMA vs RP-SMA](../assets/images/hw-selection/sma.png)
    </figure>

    Estos conectores montan muchos tipos de antenas que tienen diferentes tipos de patrones de radiación. La primera figura representa los tipos de antenas comúnmente vendidos con transmisores:
    <figure>
      ![TX antenna](../assets/images/hw-selection/antenna-tx.png)
    </figure>

    Las antenas más comúnmente vendidas además de dipolos simples son moxones y dipolos plegados, que visualmente se parecen, lo cual ayuda a distinguir los dos:
    <figure>
      ![TX moxon vs dipole](../assets/images/hw-selection/mox-v-dipole-pcb.png)
    </figure>

    Los patrones de radiación de un moxon y un dipolo plegado se representan abajo en vista isotrópica, lateral y superior
    <figure>
      ![rad pattern folded dipole](../assets/images/hw-selection/mox-folded-radiation.png)
      ![rad pattern folded lateral](../assets/images/hw-selection/mox-folded-lateral.png)
      ![rad pattern folded top](../assets/images/hw-selection/mox-folded-top.png)
    </figure>   


??? info "Bling Features"

    Ciertos transmisores tienen "funciones bling" que son menos importantes que las otras funciones listadas. Algunas de estas incluyen LEDS RGB, sensores de temperatura y sensores G.

    Los [LEDs RGB](../quick-start/led-status.md) están incluidos en muchos TX modernos, y también sirven como un útil indicador de estado.

    Los sensores de temperatura son útiles para transmisores de mayor potencia, para encender el ventilador solo cuando se necesita en lugar de correr constantemente mientras se transmite, lo cual reduce el ruido. Actualmente el único transmisor con esta función es el Axisflying Thor.

    Los sensores G/sensores de movimiento usan un acelerómetro lineal de 3 ejes para detectar la orientación del transmisor y también pueden usar bump para handoff de [préstamo de modelo](../software/loan-model.md). Los transmisores que vienen con esta función son el Axisflying Thor y el RadioMaster Ranger
