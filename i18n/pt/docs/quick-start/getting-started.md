---
template: main.html
description: Comece aqui sua experiência com o ExpressLRS! Este é o guia mais completo para você voar com o ExpressLRS.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-hardware/master/img/quick-start.png)

!!! warning "Fique informado!"
    A equipe do ExpressLRS trabalha em estreita colaboração com os fabricantes para revisar e testar o hardware.  Somente após os testes é que um Target específico do ExpressLRS Configurator é adicionado.

    Hardware não encontrado no ExpressLRS Configurator significa que o hardware não passou pelos requisitos, ou que o fabricante escolheu não colaborar.  Nesse caso, o fabricante deve ser contatado para suporte técnico.

    Targets genéricos são destinados a hardware de pré-produção ou DIY. Hardware de prateleira deve usar targets específicos de hardware.

    TL;DR: Confira o Configurator antes de comprar, e apoie os fabricantes que apoiam o open source e o projeto ExpressLRS. 

## Bem-vindo ao Guia de Início Rápido {#welcome-to-the-quick-start-guide}

### Pré-requisitos {#prerequisites}

Você deve estar confortável navegando pelo firmware do seu rádio (OpenTX/EdgeTX) e configurando modelos, pois o guia deste site cobre principalmente a configuração do seu rádio para que você possa usar o ExpressLRS.
    
Da mesma forma, você também deve estar confortável com o firmware da sua controladora de voo (Betaflight, INAV, etc.), pois o guia cobre apenas a configuração do seu receptor ExpressLRS para funcionar com o firmware da controladora de voo.

### O que devo fazer primeiro? {#what-should-i-do-first}

Então você recebeu seu hardware ExpressLRS, seja um rádio novo com um módulo ExpressLRS interno, ou um módulo ExpressLRS externo; e um conjunto de receptores ExpressLRS em um pacote, ou um drone BNF (bind-and-fly) com o receptor já ligado. Por onde começar?

Esta é a nossa recomendação:

=== "Transmitter Side"
    1. [Configure o seu rádio](transmitters/tx-prep.md)
    2. [Verifique a versão do firmware do TX](transmitters/firmware-version.md)
    3. [Atualize o módulo TX](transmitters/updating.md)

=== "Receiver Side"
    1. [Ligue a fiação do seu receptor](receivers/wiring-up.md)
    2. [Configure a sua controladora de voo](receivers/configuring-fc.md)
    3. [Verifique a versão do firmware do receptor](receivers/firmware-version.md)
    4. [Atualize o firmware do receptor](receivers/updating.md)

Depois de ambos, você pode prosseguir com o seguinte:

- [Bind](binding.md)
- Faça o [teste de bancada](pre-1stflight.md#bench-test)
- Outra [configuração de rádio e controladora de voo](pre-1stflight.md)
- Voe!

### Como Usar ou Navegar pelo Guia {#how-to-use-or-navigate-through-the-guide}

![Estrutura do guia](../assets/images/PageOrder.png){ align=right }

<br />
Este Guia do Usuário foi organizado para atender tanto a novos quanto a usuários experientes do sistema. O menu de navegação à esquerda está arranjado para começar com a instalação do ExpressLRS Configurator, uma explicação das opções disponíveis, passos referentes ao rádio e ao módulo TX, configuração da FC e do receptor, uma página "Antes do primeiro voo" e uma página de solução de problemas.

<br clear="right" />

Você também pode usar a navegação do rodapé mostrada abaixo para seguir estes passos:

<figure markdown>
![Navegação do rodapé](../assets/images/FooterNav.png)
</figure>

Para um guia de flash específico de hardware, as páginas estão nas seções Atualizando receptores ou Atualizando transmissores, organizadas semialfabeticamente.

<figure markdown>
![Menu Atualização de receptores](../assets/images/menusectionUpdatingReceivers.png)
</figure>

<figure markdown>
![Menu Atualização de transmissores](../assets/images/menusectionUpdatingTransmitters.png)
</figure>

Você também pode usar a barra de busca para qualquer tópico ou informação que procura:

<figure markdown>
![Barra de busca](../assets/images/SearchBar.png)
</figure>

Páginas mais longas têm um menu de **Tabela de Conteúdos** encontrado no lado direito da página.

![Barra de busca](../assets/images/website-tabbed.png){ align=right }

<br />

Cada Método de Atualização disponível para um dispositivo pode ser acessado clicando na aba respectiva.

<br clear="right">

Esperamos que estas páginas ajudem você a começar com o ExpressLRS e a experimentar um dos melhores e mais inovadores links de RC do hobby.

Se você tiver outras perguntas ou preocupações, ou talvez precise de mais ajuda que não seja coberta por este Guia, vá para o nosso canal no Discord!

[ExpressLRS Discord :fontawesome-brands-discord:](https://discord.gg/dS6ReFY){ .md-button .md-button--primary .center-block }

## Onde estão os Guias de Vídeo? {#where-are-the-video-guides}

Devido ao atual ritmo rápido de desenvolvimento, guias de vídeo frequentemente ficam desatualizados mais rápido do que o pretendido. Guias específicos de hardware às vezes usam targets de firmware pré-lançamento ou targets destinados a hardware diferente, o que pode confundir quando targets específicos de firmware são adicionados. 

Adicionaremos uma seção separada de vídeos em breve, mas por enquanto, até encontrarmos guias de alta qualidade, relevantes e aplicáveis, você está por conta própria. Por favor, observe a data de publicação destes vídeos para ter certeza de que eles ainda são relevantes.
