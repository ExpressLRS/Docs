---
template: main.html
description: Empreste os seus modelos ExpressLRS aos seus amigos sem ter que reflashear a frase de bind toda vez.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "Cenário"
    Você está voando com os seus amigos e o seu amigo quebrou todos os seus modelos. Você gostaria de poder emprestar um dos seus para ele, mas você
    não pode porque ele está usando uma frase de bind, então ele fica relegado a ser quem recupera os modelos caídos pelo resto do dia!

    Ele não precisará mais correr ida e volta até o local do acidente buscando os quads caídos. Você pode usar o recurso "Loan Model" e emprestar um dos seus modelos para ele!

    **Isto está obsoleto e foi removido no ExpressLRS 3.4.0 em favor dos novos Procedimentos de Binding. Veja a página de [binding](../quick-start/binding.md) para detalhes.**

## Como "Emprestar o Modelo" {#how-to-loan-model}

### No handset de quem empresta {#on-the-lenders-handset}

* Conecte-se ao modelo que você deseja emprestar com o seu handset
* Entre na tela Lua e selecione "Other Devices" na parte de baixo da lista

<figure markdown>
![Outros Dispositivos](../assets/images/loan-other-devices.png)
</figure>

* Escolha o RX da lista

<figure markdown>
![Selecionar RX](../assets/images/loan-rx-select.png)
</figure>

* Selecione a entrada "Loan Model"

<figure markdown>
![Loan Model](../assets/images/loan-rx-menu.png)
</figure>

* O LED do receptor deve entrar no estado de piscada de bind

<figure markdown>
![LEDSEQ_BINDING](../assets/images/LEDSEQ_BINDING_10_10_10_100.gif)
</figure>

### No handset de quem pega emprestado {#on-the-borrowers-handset}
* Da tela Lua principal do ExpressLRS, selecione `[Bind]`
* O LED do receptor deve acender firme, e o handset deve conectar ao receptor

<figure markdown>
![CONNECTED](../assets/images/LED_ON.gif)
</figure>

## Devolvendo um Modelo "Emprestado" {#returning-a-loaned-model}

Há alguns jeitos de devolver um modelo ao dono.  

O primeiro método é para quem pega emprestado devolvê-lo a partir do script Lua da seguinte forma:

* No handset de quem pega emprestado, conecte-se ao modelo "emprestado"
* Entre na tela Lua e selecione "Other Devices" na parte de baixo da lista

<figure markdown>
![Outros Dispositivos](../assets/images/loan-other-devices.png)
</figure>

* Escolha o RX da lista

<figure markdown>
![Selecionar RX](../assets/images/loan-rx-select.png)
</figure>

* Selecione a entrada "Return Model"

<figure markdown>
![Return Model](../assets/images/loan-return.png)
</figure>

O segundo método, usado se quem pega emprestado esquecer de devolver o modelo, é o seguinte:

1. Faça um power cycle no modelo 3 vezes em rápida sucessão, desligando-o cada vez depois que o LED piscar ligar e desligar novamente.
2. Se feito corretamente, o modelo vai retornar ao estado em que ele está em bind com o seu transmissor.

!!! note
    Se o LED retornar à piscagem normal entre reinicializações, o contador é resetado para 0 e você deve reiniciar o processo.


## Bump para Emprestar {#bump-to-loan}

Em módulos transmissores com um acelerômetro (como o Axis Thor), você pode emprestar e devolver um modelo batendo-o em outro transmissor.  

O processo é fácil - simplesmente segure ambos os transmissores de quem empresta e de quem pega emprestado verticalmente enquanto um modelo está conectado e não armado, e bata-os juntos.  

!!! note
    Se quem pega emprestado não tem um acelerômetro, quem pega emprestado deve entrar no modo de binding manualmente.