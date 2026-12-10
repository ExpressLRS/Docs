---
template: main.html
description: O ExpressLRS pode reter uma configuração por Model, eliminando a necessidade de ajustar as suas configurações toda vez que você muda de modelos no rádio.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Configuração de Model {#model-configuration}

O ExpressLRS armazena configurações separadas para cada número de Recebedor CRSF configurado no OpenTX/EdgeTX. Isto pode ser usado com ou sem model matching.

Por exemplo (sem model match), um único drone sendo usado para long-range e freestyle pode ter os seus parâmetros de RF trocados rapidamente mudando o model no rádio.  

Inversamente, habilitar o model match garante que o receptor só outputa sinais de controle quando o número de Recebedor e o número de Model Match correspondem, prevenindo o controle acidental da aeronave errada.  

O valor é mostrado destacado abaixo em um TX16s.

<figure markdown>
![configuração de model](../assets/images/modelcfg.jpg){ width=80% }
</figure>

Os parâmetros armazenados por número de Recebedor são:

| Configuração | Descrição |
|---|---|
| Packet Rate | A frequência de atualização RC (500Hz, 250Hz, etc) |
| Telem Ratio | Proporção de telemetria (Off, 1:128, 1:64, etc) |
| Switch Mode | Método para enviar switches ao receptor |
| Model Match | Habilita o recurso de model match (veja abaixo) |
| Max Power | Nível de potência de saída do transmissor |
| Dynamic Power | Habilita a comutação de Potência Dinâmica |

Todos os outros parâmetros de configuração são globais em todos os números de Recebedor. Nota: não "por receptor" mas "por número de Recebedor". Para detalhes sobre os parâmetros configuráveis, veja [Configuração Lua](../quick-start/transmitters/lua-howto.md#understanding-and-using-the-lua-script).

## Model Match {#model-match}

O ExpressLRS usa uma frase de bind, o que significa que o transmissor vai conectar a qualquer receptor construído com aquela frase de bind. O Model Match é um recurso que previne uma conexão completa se o número de Model Match não corresponder. Neste modo, o receptor vai conectar ao handset, mas nenhum dado será enviado do receptor para a controladora de voo. Isto permite que um usuário force que o model selecionado no OpenTX só conecte a um receptor específico, por exemplo, prevenindo o uso de uma definição de model de quad do OpenTX com um modelo de asa fixa.

Os termos número de Recebedor (definido no OpenTX/EdgeTX) e número de Model Match (definido no receptor) são usados de forma intercambiável aqui -- eles são os mesmos.

Se a opção `Model Match` está **Off**, então só receptores sem número de Model Match (255) podem ser conectados. Se a opção `Model Match` está **On**, então o número de Recebedor configurado na configuração do módulo externo (como mostrado na imagem acima) deve corresponder ao número de Model Match armazenado no módulo receptor para que o receptor e o transmissor conectem completamente.

A implementação segue este conjunto de regras para lidar com conexões parciais / conexões completas

| TX ModelMatch | TX Receiver ID | RX Model ID | Resultado |
|---|---|---|---|
| Off | Qualquer | Off | **Conecta / Comunica como de costume** |
| Off | Qualquer | A | Conecta mas não comunica à FC |
| On | Qualquer | Off | Conecta mas não comunica à FC |
| On | A | A | **Conecta / Comunica como de costume** |
| On | B | A | Conecta mas não comunica à FC |

### Definindo o número de Model Match {#setting-model-match-number}

* Defina o número de Recebedor a ser usado no OpenTX Model Setup -> External Module -> Receiver
* Tenha certeza de que o receptor a ser atribuído está conectado e tem um LQ alto
* Use o Lua do ExpressLRS para definir a opção Model Match como "On"
* O receptor agora tem o seu número de Model Match definido para corresponder ao número de Recebedor e só vai conectar completamente quando usar este número de Recebedor.

**_Alternativamente_**

* Para módulos RX com WiFi, use a WebUI para definir o Model Match diretamente. "Model Match" ainda deve estar definido como "On" na configuração Lua.

<figure markdown>
![Model Match webui](../assets/images/modelmatchwebui.png)
</figure>

### Limpando o número de Model Match {#clearing-model-match-number}

* Tenha certeza de que o receptor a ser atribuído está conectado e tem um LQ alto
* Use o Lua do ExpressLRS para definir a opção Model Match como "Off"
* O receptor agora tem o seu número de Model Match limpo e vai conectar com qualquer perfil de configuração que tenha o Model Match definido como "Off"

**_Alternativamente_**

* Para módulos RX com WiFi, use a WebUI para definir o Model Match como 255 para desabilitar o matching. "Model Match" ainda deve estar definido como "Off" na configuração Lua.
