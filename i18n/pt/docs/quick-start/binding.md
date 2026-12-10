---
template: main.html
description: Fazer bind no ExpressLRS é fácil! Com a Frase de Bind, nenhum botão precisa ser pressionado! O Binding Manual também está disponível se pressionar botões é a sua praia.
---

![Banner de configuração](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/quick-start.png)

## Verificação de Compatibilidade {#compatibility-check}

O primeiro número na string de Versão deve corresponder entre um Módulo TX e um Receptor.  
    
Exemplos:

- um Módulo TX com string de versão 3.1.2 sincronizará e funcionará com um Receptor com versão de firmware 3.0.1
- um Módulo TX com string de versão 3.2.0 NÃO sincronizará nem fará bind com um Receptor com versão de firmware 2.4.0
- um Receptor com string de versão 3.1.2 sincronizará e funcionará com um Módulo TX com versão de firmware 3.0.1
- um Receptor com string de versão 3.2.0 NÃO sincronizará nem fará bind com um Módulo TX com versão de firmware 2.4.0
- Receptores baseados em SPI no Betaflight 4.3.1 oficial e mais antigos só sincronizarão ou farão bind com firmware ExpressLRS 2.x
- Receptores baseados em SPI no Betaflight 4.4.0 e mais novos só sincronizarão ou farão bind com firmware ExpressLRS 3.x

Se as suas versões de firmware forem incompatíveis, NENHUM dos métodos abaixo funcionará.  

Veja estas páginas sobre como verificar a versão de firmware nos seus dispositivos ExpressLRS:

- [Módulos TX](../quick-start/transmitters/firmware-version.md)
- [Receptores](../quick-start/receivers/firmware-version.md)
- [Receptores SPI](../hardware/spi-receivers.md)


## Como Fazer Bind nos Dispositivos ExpressLRS Entre Si {#how-to-bind-expresslrs-devices-together}

Existem **DOIS** métodos para fazer Bind/Sync de um Módulo TX ExpressLRS e um Receptor:

1. [Usando uma Frase de Bind única](#unique-phrase)
2. [O Método de Binding Tradicional](#traditional-binding)

Se você vai atualizar ou reflashear o seu firmware ExpressLRS no seu dispositivo de qualquer forma, usar uma Frase de Bind é óbvio.  

Com o lançamento do ExpressLRS v3.0, atualizar a sua Frase de Bind via WebUI é um motivo ainda mais convincente para usar uma Frase de Bind.

Abaixo estão os diferentes Procedimentos de Binding para o ExpressLRS.

## Frase Única {#unique-phrase}
Você pode selecionar uma Frase de Bind curta e simples para os seus dispositivos antes de flashear ou atualizar usando o campo no [ExpressLRS Configurator](installing-configurator.md).

<figure markdown>
![Campo da Frase de Bind](../assets/images/bindingphrase-textfield.png)
<figcaption>Campo da Frase de Bind</figcaption>
</figure>

Alternativamente, você também pode alterar a Frase de Bind via WebUI se o seu dispositivo tem capacidades WiFi e já está atualizado para o ExpressLRS 3.0 ou mais novo. Veja esta [página](webui.md) para o Guia do Usuário da WebUI.

<figure markdown>
![Campo da Frase de Bind WebUI](../assets/images/bindingphrase-webui.png)
<figcaption>Campo da Frase de Bind na WebUI</figcaption>
</figure>

Recomendamos usar uma frase **única** com pelo menos 8 caracteres alfanuméricos. O melhor candidato é o seu Handle de Piloto. Esta frase não precisa ser complicada ou super secreta, pois não é uma senha ou chave de criptografia.  

??? info "A minha frase de bind é um segredo? (clique/toque para expandir)"
    Não, assim como em que canal o seu VTX está não é um segredo. A frase de bind não é para segurança, é para anti-colisão. Se todos mantivessem o seu canal de VTX em segredo, as chances de você derrubar alguém do céu acidentalmente são bem altas. Para proporcionar a melhor chance de não interferir em outros pilotos e de eles não interferirem em você, certifique-se de não estar usando a mesma frase de bind boba que outra pessoa. Expresse o seu estilo e alguma criatividade com uma frase de bind hilariante ou atrevida.

## Binding Tradicional {#traditional-binding}

Para que o binding tradicional funcione, uma Frase de Bind não deve estar definida, pelo menos no Receptor.

!!! info "Atualizado na 3.4.0"
    Qualquer Receptor flasheado com 3.4.0 ou mais novo pode ser colocado no Modo Bind, mesmo com um Binding UID definido.

!!! warning "Aviso"
    Um Receptor flasheado ou definido com uma Frase de Bind NÃO iniciará o modo de Binding Manual, não importa quantas vezes você tente o procedimento abaixo. Você deve primeiro reflashear o receptor com o campo da Frase de Bind desativado e/ou não definido. Por que você não usaria uma frase de bind se já tem que flashear o RX de qualquer forma? :grin:

O LED do Receptor também deve estar piscando quando ligado.

<figure markdown>
![LEDSEQ_DISCONNECTED](../assets/images/LEDSEQ_DISCONNECTED_50_50.gif)
</figure>

??? danger "O LED do Receptor não Pisca (clique/toque para expandir)"
    Aqui estão as coisas que você pode fazer se o Receptor estiver no Bootloader Mode:

    1. Verifique se o botão de Boot no Receptor está sendo pressionado ou se está danificado.
        - Se o botão está sendo pressionado ou pinçado, remova a causa da pressão ou pinçamento. Tubo termorretrátil às vezes pode pressionar um botão no receptor.
        - Se o botão está danificado, remova o botão ou substitua o receptor por um melhor. Considere pedir uma substituição ao vendedor.

    2. Se o receptor não tem um botão de Boot e em vez disso tem um pad de Boot, verifique se o pad de Boot não está conectado a um pad de Terra. 
        - Se o pad de Boot está conectado a um pad de Terra, desconecte ou remova a conexão.

    3. Desconecte os fios RX e TX do Receptor da controladora de voo. Reconecte a energia ao drone ou aeronave. Observe o LED no Receptor mais uma vez.
        - Se ele começar a Piscar Lentamente (Padrão de Piscada de 500ms), você vai precisar mover a fiação do receptor para uma UART diferente.
        - Se a outra UART estiver ocupada por outro periférico, desconecte-o e troque de lugar com o Receptor.
        - Se não houver outra UART completa, você pode tentar ligar um Resistor de Pull-up: Conecte um Resistor (valor de 300 Ohm a 1k Ohm; um valor mais baixo é mais eficaz) entre o pad RX desta UART e um pad de 5v ou 3.3v como mostrado abaixo:        

        <figure markdown>
        ![ExpressLRS Pull-up](../assets/images/pull-up.png)
        </figure>

    4. Se você estiver usando algum dos sistemas de FPV Digital como o DJI FPV Air Unit, Caddx Vista ou DJI O3 Air Unit, e você ligou ou conectou todos os seis fios à sua controladora de voo, você vai precisar remover o fio SBUS/DJI HDL.

O procedimento é o seguinte:

1. Desligue o seu transmissor/rádio.
2. Faça um power-cycle no receptor 3 vezes.  
    - Forneça energia ao receptor.
    - O LED do receptor acende.
    - Desligue-o dentro de 2 segundos.
    - Repita mais 2 vezes.

    !!! warning "Cuidado"
        Este passo é melhor feito usando um pacote de voo LiPo, então certifique-se de que você ligou a sua controladora de voo corretamente e verificou se há curtos. Você não quer deixar sair a fumaça azul!

3. Certifique-se de que o LED está fazendo uma piscada dupla rápida, o que indica que o receptor está no modo bind.

    <figure markdown>
    ![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
    </figure>

4. Ligue o seu transmissor/rádio e use o botão ++"[BIND]"++ no script Lua do ExpressLRS, que envia um pulso de binding. O Popup aparecerá brevemente e depois desaparecerá.

    <figure markdown>
    ![Bind Mode](../assets/images/lua/bind-bw.png)
    </figure>

5. Se o LED do receptor se transformou em uma luz firme, ele está em bind!

    <figure markdown>
    ![CONNECTED](../assets/images/LED_ON.gif)
    </figure>

## Procedimento de Binding Atualizado desde o ExpressLRS 3.4.0 {#updated-binding-procedure-since-expresslrs-340}

Com [PR#2542](https://github.com/ExpressLRS/ExpressLRS/pull/2542) fazendo parte da atualização 3.4.0, os usuários agora têm os seguintes métodos para fazer bind de um receptor ExpressLRS com um módulo TX:

1. Frase de Bind, flasheada ou definida (via WebUI) em ambos os dispositivos.
2. Power Cycle 3x.
3. Botão `Bind Receiver` na aba Receiver do Betaflight Configurator 10.10 (ou mais novo) (o comando CLI `bind_rx` também funciona). Isto só funcionará se a sua controladora de voo estiver flasheada com o Betaflight 4.5.0 ou mais novo.  
4. Pressão de Botão de 1.5s no próprio Receptor (ou curto do pad de Boot ao Terra).

Com os últimos 3 métodos, o LED do Receptor piscará duas vezes, fará uma pausa e depois repete, até que o Bind seja estabelecido, indicado por uma luz de LED firme. Pressionar `[Bind]` no Script Lua do ExpressLRS deve estabelecer o Bind, conforme o Procedimento de Binding Tradicional acima.

<figure markdown>
![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
</figure>

Depois que um Receptor é colocado em bind usando qualquer um dos métodos acima, os usuários podem colocar o Receptor de volta no Modo Bind a qualquer momento seguindo qualquer um dos últimos 3 métodos acima. O Bind persistirá ou permanecerá com o receptor até que outro Procedimento de Binding seja iniciado, com qualquer um dos métodos acima.

Para cancelar o Modo Bind, uma reinicialização ou power-cycle é necessária, ou Fazer Bind do receptor com um Transmissor. A antiga Informação de Bind será usada se o receptor for reiniciado sem o novo Bind.

Uma opção de Script Lua ou WebUI pode ser alternada para tornar o Bind volátil após power-cycle ou reinicialização. Bind Volátil significa que o Bind só é válido enquanto o receptor está ligado. Depois que o receptor faz um power-cycle ou é reiniciado, a informação de Bind é apagada e o receptor iniciará no Modo Bind.  

## Verificação de Conexão {#connection-check}

Usando o [Script Lua do ExpressLRS](transmitters/lua-howto.md), procure por um `C` no canto superior direito da tela, o que indica que o Módulo TX e o Receptor estão Conectados e se Comunicando.

1. Pressione a tecla ++"SYS"++ no seu Rádio.
    - Rádios mais antigos ou aqueles com apenas uma tecla Menu precisarão pressionar e segurar a tecla ++context-menu++ para acessar o System Menu.
    - Consulte o Manual do Usuário do seu Rádio sobre como acessar o System Menu.

2. Você está agora no Tools Menu onde os Scripts Lua podem ser encontrados. Role para baixo e selecione o Script Lua `ExpressLRS`.

    <figure markdown>
    ![Lua Script]
    </figure>

    - Se o script não for encontrado em lugar algum, baixe-o [desta página](transmitters/lua-howto.md) e salve-o na pasta Scripts/Tools/ do cartão SD do seu Rádio.

3. Pressione ++enter++ para Carregá-lo.
            
    <figure markdown >
    ![Lua Running]
    </figure> 

    - Se o script estiver travado em uma tela "Loading...", volte à página [Radio Preparation](transmitters/tx-prep.md) e certifique-se de que você configurou o seu rádio corretamente para uso com o ExpressLRS.

4. Um `C` no canto superior direito deve estar visível indicando que o Módulo TX e o Receptor estão conectados e se Comunicando.

    <figure markdown>
    ![Lua Carregado](../assets/images/tx-internalLuaCheck.jpg)
    </figure>

??? tip "Model Mismatch (clique/toque para expandir)"
    Se o Script Lua do ExpressLRS está mostrando um `C` no canto superior direito corretamente, mas então essa linha desaparece e é substituída por uma linha dizendo "Model Mismatch", não se preocupe. O ExpressLRS detectou que o Model ID definido no Receptor é diferente do Receiver ID definido no Model atual na sua Configuração de Model do Rádio.

    Isto também é indicado pelo LED do Receptor como 3 piscadas rápidas e depois uma pausa:
    
    <figure markdown>
    ![LEDSEQ_MODEL_MISMATCH](../assets/images/LEDSEQ_MODEL_MISMATCH_10_10_10_10_10_100.gif)
    </figure>

    Se você configurou deliberadamente o Model Matching seguindo [esta página](../software/model-config-match.md), certifique-se de que as suas configurações estão corretas.

    Se o item Model Match no Lua do ExpressLRS está definido como On, e você quer mesmo usar o Recurso de Model Matching, coloque-o brevemente como Off e depois de volta para On para atribuir o Receiver e o Model ID atuais ao Receptor.

    Caso contrário, simplesmente defina o item Model Match como Off.

    Se o Model Match está definido como Off, coloque-o brevemente como On e depois de um segundo ou dois, coloque-o de volta para Off. Isto deve limpar o Model Match ID no receptor.

    Isto deve ser feito enquanto o Módulo TX e o Receptor estão ambos ligados e conectados/em bind.

[Lua Script]: ../assets/images/lua1.jpg
[Lua Running]: ../assets/images/lua/config-bw.png
