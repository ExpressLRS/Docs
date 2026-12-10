---
template: main.html
description: ExpressLRS Init Rate ou a Packet Rate que o receptor começará a verificar por um Pacote de Sync.
---

![Info Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/information.png)

### O Que Aconteceu com a Opção Init Rate do Lua? {#what-happened-to-the-lua-init-rate-option}

A opção Lua de receptor `Init Rate` foi removida no ExpressLRS 3.4 em favor do armazenamento automático de Init rate.

### O Que é Init Rate? {#what-is-init-rate}

Ao inicializar, o receptor vai escutar por um Pacote de Sync começando com o Modo de RF ou Packet Rate mais rápido, descendo até o mais lento, então cicla, até que ele finalmente Sincronize e Faça Bind.  A `Taxa de Inicialização` controla a packet rate que o receptor começará a verificar por um Pacote de Sync, o que pode permitir uma conexão quase instantânea quando o receptor é ligado.

O Init Rate é armazenado quando uma conexão é estabelecida começando no ExpressLRS 3.5.6 e nenhum passo adicional é requerido. Porém, no ExpressLRS 3.4.x e na maioria das 3.5.x, o Init Rate é ao invés disso armazenado quando uma conexão termina e requer um dos passos extras abaixo para travar o Init Rate.

### Definindo o Init Rate (somente antes do ExpressLRS 3.5.6) {#setting-init-rate-before-expresslrs-356-only}

#### Método 1: Mudar para a Rate {#method-1-switch-to-rate}

* Ligue tanto um receptor quanto um transmissor e aguarde-os conectarem em qualquer packet rate.
* No transmissor, selecione a packet rate para definir o Init Rate do receptor.
  * **NOTA** a packet rate deve realmente mudar para que a configuração seja enviada. Isto significa mudar para longe, e depois de volta à packet rate desejada se já estiver conectado na taxa desejada.
* O receptor faz failsafe brevemente ao mudar modos de pacote e vai salvar a taxa alvo.

O receptor agora vai inicializar na taxa selecionada na próxima inicialização.

#### Método 2: Desligar o Transmissor {#method-2-transmitter-power-off}

* Ligue o transmissor e selecione a packet rate para definir o Init Rate do receptor.
* Ligue o receptor e aguarde-o conectar. O LED no receptor deve estar aceso firme / não piscando.
* Desligue o transmissor com o receptor ainda conectado, ignorando quaisquer avisos do EdgeTX ao longo do caminho.
* O receptor deve fazer failsafe e o LED vai começar a piscar de novo.

O receptor agora vai inicializar na taxa selecionada na próxima inicialização.
