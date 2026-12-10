---
template: main.html
description: Configure a sua controladora de voo para o ExpressLRS com a ajuda deste guia.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

## Configuração de Serial RX {#serial-rx-setup}

Depois de [ligar](wiring-up.md) o seu Receptor à sua controladora de voo, você precisa configurar a UART para Serial RX. Isto geralmente é feito na aba Ports da sua Configuração da controladora de voo.

No exemplo abaixo, o Receptor está ligado à UART1 (pads TX1 e RX1), e portanto a coluna Serial RX deve ser habilitada na UART1 na aba Ports.

!!! note "NOTA"
    Este é SOMENTE um exemplo. Configure as suas Ports de acordo com como os seus periféricos, incluindo o Receptor, estão [ligados](wiring-up.md).

<figure markdown>
![Aba Ports](../../assets/images/PortsTab.png)
<figcaption>Exemplo de Configuração de Serial RX do Betaflight</figcaption>
</figure>

<figure markdown>
![Ports do INAV](../../assets/images/FC-portsconfig-INAV.png)
<figcaption>Exemplo de Configuração de Serial RX do INAV</figcaption>
</figure>

## Protocolo do Receptor Serial {#serial-receiver-protocol}

Os Receptores ExpressLRS baseados em UART usam o Protocolo Serial CRSF para se comunicar com uma controladora de voo.

Siga os passos abaixo para configurar o seu Protocolo do Receptor Serial:

1. Navegue até a aba ++"Receiver"++ na sua Configuração da controladora de voo.

2. Defina `Receiver Mode` ou `Receiver Type` como {==Serial==}.

3. Defina `Serial Receiver Provider` como {==CRSF==}.

4. Defina `Telemetry` como {==Enabled==}.
    - No INAV, `Telemetry` pode ser encontrada na aba ++"Configuration"++.

5. Certifique-se de definir `RSSI Channel` como {==Disabled==} se você estiver usando um Sistema FPV Analógico, ou qualquer Sistema FPV com suporte a MSP DisplayPort ou "Canvas Mode".
    - Além disso, certifique-se de que `RSSI ADC` esteja {==Disabled==}.


!!! Note
    A Localização ou os Rótulos destas configurações podem mudar de versão para versão da sua Configuração da controladora de voo. Por favor, consulte os Guias do Usuário da sua Configuração da controladora de voo.

<figure markdown>
![Aba de Configuração](../../assets/images/ConfigurationTab.png)
</figure>

<figure markdown>
![Configuração INAV](../../assets/images/FC-rxconfig-INAV.png)
</figure>

<figure markdown>
![Configuração INAV](../../assets/images/FC-config-INAV.png)
</figure>

## Inversão de Software e Modos de Duplex {#software-inversion-and-duplex-modes}

O Protocolo CRSF requer um par completo de UART, não invertido e em modo full-duplex. Para verificar estas configurações, use a aba ++"CLI"++ da sua Configuração da controladora de voo e execute `get serialrx`.

- `serialrx_inverted` deve estar **OFF**; configure-o com `set serialrx_inverted = off`.
- `serialrx_halfduplex` deve estar **OFF**; configure-o com `set serialrx_halfduplex = off`.
- Não esqueça de usar `save` quando terminar de configurar isto.

!!! important
    Feche a sua Configuração da controladora de voo depois de configurá-la para o ExpressLRS. Mantê-la aberta pode impedir que os próximos passos sejam concluídos corretamente, especialmente o flashing via Passthrough. Você também deve desconectar a FC do USB antes de prosseguir para os próximos passos para atualizar a conexão.

Com a sua controladora de voo configurada, você agora pode prosseguir para o próximo passo: [Verificando a Versão do Firmware do RX](./firmware-version.md).