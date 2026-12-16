---
template: main.html
description: Atualizando receptores ExpressLRS via passthrough serial do Betaflight.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Instruções Gerais {#general-instructions}

Depois que você flasheou o ELRS nos seus receptores, eles podem ser convenientemente atualizados usando o recurso de passthrough do Betaflight (e FW de FC similar). Este é um processo relativamente simples.
  
1. Abra o VS Code ou o configurador e prepare-se para compilar e enviar.    
2. Conecte a sua FC ao seu computador, mas NÃO conecte ao configurador do betaflight.    
3. Selecione `env:YOUR_RX_via_Betaflight_Passthrough` e clique em upload.    
4. É isso!

## Instruções Específicas para ESP {#esp-specific-instructions}

Desde a 1.0.0, receptores ESP podem ser atualizados via passthrough sem usar o botão de boot, desde que o firmware não esteja corrompido. Se você não conseguir fazê-lo funcionar, o seu firmware pode estar corrompido, caso em que você vai precisar temporariamente desligar o recurso de telemetria no betaflight. Se ainda não funcionar, o bootloader pode estar bagunçado e os passos a seguir devem funcionar.

1. Abra o VS Code ou o configurador e prepare-se para compilar e enviar.    
2. Conecte a sua FC ao seu computador, mas NÃO conecte ao configurador do betaflight e NÃO alimente o RX. Se o seu RX for alimentado pelo USB, dessolde o fio de energia para que você possa ligá-lo manualmente de forma independente da controladora de voo.    
3. Segure o botão de boot do RX ou jumper o jumper de boot.    
4. Selecione `env:YOUR_RX_via_Betaflight_Passthrough` e clique em upload.    
5. Aguarde a linha de comando mostrar `.....-----`.    
6. Conecte uma bateria ou ligue o RX de outra forma.

## Solução de Problemas {#troubleshooting}

- Se falhar ao flashear (pode exibir uma mensagem de sucesso mas ter erros aparecendo acima da saída final de sucesso), verifique se ele está flasheando a COM correta. Às vezes um adaptador ethernet na sua placa-mãe vai popular uma porta COM, o que vai confundir o script e ele vai tentar flashear para essa COM.  
   
      - A solução que pode funcionar seria editar manualmente os arquivos `UARTUpload.py` e `BetaflightinitPassthrough.py` em `src/python`.
      - Outra possível solução pode ser [mudar a COM para um número mais alto](http://www.co2meters.com/Documentation/AppNotes/AN134-Change-COM-Ports.pdf) para as COMs desnecessárias  

- Às vezes o jumper ou botão de boot deve ser usado enquanto liga o receptor.

## Instruções ArduPilot (contribuição da comunidade, não testada) {#ardupilot-instructions-community-contribution-untested}

- Conecte o autopilot a um PC usando um cabo USB e conecte-se com um Ground Station (ou seja, Mission Planner, QGC, etc).
- Defina `SERIAL_PASSTIMO` para um intervalo de tempo (em segundos) que lhe dê tempo suficiente para conectar com o software de configuração do sensor. 30 a 60 segundos é uma boa escolha
- Defina `SERIAL_PASS2` para o número da porta serial conectada ao sensor. Ou seja, "2" se o sensor estiver conectado a Telem2/Serial2.
- Tenha certeza de definir a taxa de baud de cada porta apropriadamente usando o parâmetro `SERIALx_BAUD`. As taxas podem ser diferentes para cada porta. O ArduPilot fará o buffering.
- Pressione o botão "Disconnect" no ground station mas deixe o cabo USB do PC ao autopilot conectado.
- Abra o software de configuração do sensor e conecte-se à porta COM do autopilot. Se tudo correr bem, o software de configuração deve funcionar como faz quando o PC está diretamente conectado ao sensor
- Se a configuração falhar em conectar, há algumas coisas a tentar:
- Alguns softwares de configuração não permitirão conectar à porta COM do autopilot por padrão, mas podem ter uma opção para mostrar todas as portas COM disponíveis
- Se nenhuma mensagem serial for recebida do PC, o timeout vai expirar e SERIAL_PASS2 reverterá para -1

   Você também pode se referir à [documentação oficial do ArduPilot](https://ardupilot.org/plane/docs/common-serial-passthrough.html) para passthrough serial.
