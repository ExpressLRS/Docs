---
template: main.html
description: Guia de recuperação para receptores ExpressLRS baseados em ESP soft-bricked usando o bootloader de fábrica.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## SOCORRO, EU BRICKEI MEU RX! {#help-i-bricked-my-rx}

Respire fundo, acalme-se, relaxe.

TODOS os Receptores baseados em ESP têm um bootloader instalado de fábrica na placa que NÃO pode ser danificado ou adulterado. Você pode estragar completamente a atualização e sempre recuperá-lo usando este bootloader padrão.

Então, tecnicamente, o seu receptor não está brickado a menos que você tenha danificado o hardware em si.

Mas, para fins de argumentação, vamos usar a palavra "brickado" ou "soft-bricked" para um receptor que não está em ordem de funcionamento e não está se comportando como esperado.

Siga os passos abaixo muito de perto para recuperar o seu Receptor "brickado".

1. Certifique-se de que o seu Receptor só liga com uma LiPo Conectada.
    - Se o seu receptor liga apenas com o USB conectado, mova o fio de 5v do receptor para um pad de 5v que só liga com a LiPo conectada.
        - Pegue um multímetro no modo Voltímetro DC.
        - Conecte o USB na sua controladora de voo. Desconecte a LiPo.
        - Teste/verifique cada um dos pads de 5v na controladora de voo.
        - Os pads de 5v que marcam 0v no multímetro são os pads que só ligam quando uma LiPo está conectada.
        - Solde o 5v do seu Receptor neste pad.
    - Se nos passos acima você não conseguir encontrar um pad de 5v adequado para este procedimento, siga o seguinte:
        - Desconecte o fio de 5v do Receptor do pad de 5v na controladora de voo.
        - Solde um comprimento diferente de fio em qualquer um dos pads de 5v na controladora de voo.
        - exponha um comprimento adequado de condutor deste fio que você pode conectar com o fio de 5v do Receptor MAIS TARDE.

2. Se você conectou uma LiPo do passo anterior, desconecte-a. Além disso, desconecte a controladora de voo do seu computador.

3. Prepare o receptor para o modo bootloader.
    - Se o seu Receptor tem pads de boot, ponto eles juntos com solda.
    - Se o seu Receptor tem um botão, use uma pinça de jacaré para manter o botão pressionado.
    - Se o seu Receptor só tem um pad de Boot, conecte-o a um pad de Terra.

    <figure markdown>
    ![betafpv Lite](../assets/images/betaFPVrxLite.png)
    <figcaption>Exemplo de Receptor com Pad de Boot</figcaption>
    </figure>

    <figure markdown>
    ![betafpv SuperD](../assets/images/BetaFPVSuperD.png)
    <figcaption>Exemplo de Receptor com Botão de Boot</figcaption>
    </figure>

    !!! warning "Aviso"
        Mesmo que o LED do seu Receptor esteja acendendo apenas firme, NÃO pule este passo para garantir que o receptor esteja de fato em seu Estado de Bootloader.

4. Conecte-se ao Betaflight ou INAV Configurator e certifique-se de que você [configurou a sua FC](receivers/configuring-fc.md) corretamente para uso com o ExpressLRS. Defina `Telemetry` como **disabled** por enquanto.

5. ++"Save & Reboot"++. Feche o Betaflight Configurator. Além disso, feche qualquer outro App que esteja potencialmente usando Portas COM.

    !!! info "Cura Slicer"
        Descobrimos que o Cura Slicer e possivelmente outros como ele mantém uma porta COM aberta ou ocupada, impedindo o flashing/recuperação bem-sucedida via Passthrough.

6. Desconecte e reconecte o cabo USB. Isto vai garantir que a controladora de voo tenha uma conexão nova com o computador e que a porta COM não esteja ocupada ou em uso.

7. No ExpressLRS Configurator, selecione a Versão de Firmware que você está tentando recuperar. Selecione também a sua Categoria de Dispositivo e Target de Dispositivo, junto com as suas habituais Firmware Options.

8. Defina o Método de Flashing como `Betaflight Passthrough`.

    <figure markdown>
    ![via Passthrough](../assets/images/Method_RX_Passthrough.png)
    </figure>

9. Clique no botão `Flash`. Aguarde a Linha **PASSTHROUGH DONE** aparecer no Build Log e ligue o receptor.  

    <figure markdown>
    ![Passthrough Done](../assets/images/passthrough-done.jpg)
    </figure>

    ??? tip "Não Está Vendo PASSTHROUGH DONE? (clique/toque para expandir)"
        Você provavelmente pulou alguns dos passos acima ou você configurou incorretamente a sua controladora de voo. Volte e certifique-se de seguir CADA passo.

    - Conecte a LiPo ou torça os fios de 5v juntos para ligar o receptor (veja o Passo 1). O LED do receptor deve estar Firme.

    <figure markdown>
    ![BOOTLOADER](../assets/images/LED_ON.gif)
    </figure>

10. Aguarde o processo terminar, preferencialmente com a Mensagem de Sucesso. Caso contrário, repita o procedimento acima ou tente uma abordagem diferente (como reflashear via Adaptador FTDI/UART).

11. Você agora pode desligar a controladora de voo, e desconectar a LiPo e/ou o USB.

12. Remova a ponte dos pads de boot ou a conexão ao Terra, ou, se o seu Receptor tem um botão, remova a pinça de jacaré usada para pressionar o botão.

13. Ligue o receptor novamente para verificar se ele voltou ao seu estado normal de funcionamento.

    <figure markdown>
    ![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
    </figure>

### Parede de Texto? Aqui está um vídeo! {#wall-of-text-heres-a-video}

<figure markdown>
<iframe width="640" height="390" src="https://www.youtube.com/embed/jYLwaWBkM_A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## E Quanto ao TX? {#what-about-the-tx}

A maioria dos Módulos TX ExpressLRS baseados em ESP tem o Procedimento de Flashing via UART ou o método de Flashing via ETX Passthrough disponível para eles. Use qualquer um destes outros métodos para recuperar o seu Módulo TX baseado em ESP.  

Para Módulos TX ExpressLRS baseados em STM, há o método de Flashing via STLink.

Módulos TX ExpressLRS são muito mais difíceis de estragar durante atualizações, ainda mais se você estiver seguindo os Guias de Flashing oficiais neste site.
