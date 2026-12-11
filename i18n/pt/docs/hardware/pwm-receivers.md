---
template: main.html
description: O ExpressLRS suporta output PWM sem a necessidade de conversores.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/hardware.png)

O ExpressLRS agora suporta output PWM direto de receptores. Esta documentação se refere apenas a receptores com output PWM nativo, não receptores conectados a conversores CRSF para PWM externos como o [CRServoF](https://github.com/CapnBry/CRServoF/) ou [Matek CRSF-PWM-C](http://www.mateksys.com/?portfolio=crsf-pwm).

## Mapeamento de Canal e Failsafe {#channel-mapping-and-failsafe}
O mapeamento de canal padrão é direto: CH1 do TX vai para o PWM Output 1, CH2 para o Output 2, etc. Para mudar isto em receptores baseados em ESP, deixe o receptor entrar no modo WiFi então use a WebUI para configurar o mapeamento. Qualquer canal de entrada pode ser mapeado para qualquer canal de saída, e a mesma entrada pode ser usada para quantas saídas forem desejadas. AUX1/CH5 é sempre 1-bit, então você provavelmente vai querer mudar este mapeamento para um canal com mais resolução.

<figure markdown>
![webui de output PWM padrão](../assets/images/web-pwmoutput.png)
<figcaption>WebUI de Output PWM</figcaption>
</figure>

Os valores de failsafe são definidos usando esta UI também com valores que podem variar de 988us a 2012us. O failsafe é ativado se o receptor está conectado e a Qualidade de Link (LQ) cai para 0, ou se 1 segundo passa sem que um pacote de canais válido seja recebido, o que vier primeiro. Na inicialização, nenhum pulso é gerado até um transmissor conectar, permitindo a calibração de throttle do ESC com o método padrão "aumente o throttle antes de conectar". O valor de failsafe padrão é 1500us para todos os canais exceto o Output 3, que é 988us por padrão.

## Resolução de Canal {#channel-resolution}
O output PWM ainda está sujeito à resolução do protocolo ELRS, o que significa que por padrão ainda há apenas 4x canais de resolução completa (CH1-CH4 de 10-bit) e 8x canais de switch (CH5-CH12). Para a melhor resolução nos canais de switch, use `Switch Mode: Wide` e uma `TLM Ratio` de `1:8` a `1:256` para resolução de canal de switch de 7-bit (128 posições). Proporções de TLM mais altas (1:2 e 1:4) são reduzidas para resolução de 6-bit (64 posições). Lembre-se que os canais de switch são enviados um por pacote no modo Wide, levando 8 pacotes para enviar todos os 7 canais (ex.: modo 150Hz 1:64 = atualizações de 18.657Hz para CH6-CH12). AUX1/CH5 é enviado em todo pacote em todos os modos de switch mas é apenas 1-bit (2 posições). Veja [Configurações de Switch](https://www.expresslrs.org/software/switch-config/) para mais informações.

!!! hint "Modos de Switch de Resolução Completa"
	O ELRS v3 agora suporta [modos de switch full-res](https://www.expresslrs.org/software/switch-config/#full-resolution-switch-configuration-modes), que fornecem 8, 12, ou 16 canais de resolução completa (10-bit) a 100Hz (900MHz e 2.4GHz) ou 333Hz (somente 2.4GHz). Para receptores PWM com mais de 4 canais, é recomendado que você use um dos modos full-res para o melhor desempenho.  

## Modos de Output Suportados {#supported-output-modes}
Receptores ELRS suportam os seguintes modos de output PWM:

* Frequências de output PWM: 50Hz, 60Hz, 100Hz, 160Hz, 333Hz, 400Hz
* Largura de pulso normal (988-2012us - centro 1500us), largura de pulso estendida (885-2115us - centro 1500us), e também servos de meia largura de pulso (494-1006us - centro 750us)
* PWM de Ciclo de Trabalho de 10kHz 0-100% (ex.: para acionar um FET de motor escovado)

Além disso, os outputs também podem ser definidos para:

* Binary On/Off (output de sinal High/Low)
* DSHOT300 (para acionar ESCs de motor brushless; somente receptores baseados em ESP32)


## Output Serial {#serial-output}
Receptores PWM também podem enviar qualquer [protocolo serial](https://www.expresslrs.org/software/serial-protocols/) suportado, como CRSF ou SBUS. [Selecione o protocolo de output desejado](https://www.expresslrs.org/software/serial-protocols/#receiver-protocol-selection) usando o lua do ELRS, ou na aba Model na WebUI do receptor.  
Os pinos padrão usados para output serial variam por receptor. Se o seu receptor tem uma porta serial dedicada (ex.: RadioMaster ER6, ER8, ER8G(V)), o output serial será sobre esta porta. Caso contrário, [verifique a aba Model](https://www.expresslrs.org/software/serial-protocols/#pwm-receiver-serial-pin-selection) na WebUI do receptor para ver quais pinos podem ser mapeados para Serial TX e RX (geralmente Ch2 e Ch3).  

<figure markdown>
![Output Serial do RadioMaster ER6](../assets/images/ER6-serial.png)
<figcaption>Porta Serial JST-GH no Receptor PWM RadioMaster ER6</figcaption>
</figure>

!!! warning "Mapeamento de Output Avançado"
	Usuários avançados podem remapear serial, I2C, e outputs PWM para qualquer pino disponível usando a página hardware.html na WebUI do receptor. Por favor, pergunte no [Discord do ELRS](https://discord.gg/dS6ReFY) se você precisar de ajuda configurando mapeamento de output de receptor não-padrão.  
