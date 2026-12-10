---
template: main.html
description: O ExpressLRS pode limitar a sua potência de transmissão ao nível que ele precisa para manter uma boa Saúde de Sinal.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Descrição {#description}

A Potência Dinâmica permite que o Módulo TX diminua a sua potência de saída do nível de potência configurado usando informações de sinal do RX. O TX vai diminuir a potência se o nível de sinal estiver acima de um limiar (veja abaixo) e vai aumentar a potência se não estiver, tiver um LQ baixo, ou tiver uma queda súbita de LQ. Como a Potência Dinâmica depende da telemetria, a telemetria deve estar habilitada. Ou seja, "Telem Ratio" deve ser definido para qualquer coisa exceto "Off" ou "Race".

!!! warning "Aviso"
    A Potência Dinâmica depende da telemetria. Se nenhuma telemetria for recebida enquanto armado, então o nível de potência será chutado para cima até o nível de potência máximo configurado.

### Como configurar a Potência Dinâmica {#how-to-configure-dynamic-power}

No script Lua do ELRS, selecione `> TX Power`. Há três elementos configuráveis.

* `Max Power`: A potência de saída nunca excederá este nível de output de potência em nenhuma situação.
* `Dynamic`: Três opções estão disponíveis.
    - `Off`: Potência fixa, sempre define a potência para o output de `Max Power` configurado.
    - `Dyn`: A potência dinâmica está habilitada.
    - `AUX9`-`AUX12`: A potência dinâmica está habilitada somente quando este canal AUX está `high`, e a potência é fixada no `Max Power` quando `low`. [Vídeo de Demonstração](https://www.youtube.com/watch?v=wdPWw2xu8Ig)
* `Fan Thresh`: Limiar da ventoinha. Se o módulo tem uma ventoinha, ela será habilitada a partir deste nível de potência após um curto atraso.

Outra configuração importante é garantir que a sua aeronave esteja **armada** em AUX1=`high` (~2000us). Veja [Switch Modes](switch-config.md) para mais informações sobre os canais AUX.

## Detalhes {#details}

### Potência Inicial {#starting-power}

Na ligagem do módulo com a Potência Dinâmica habilitada, a potência de transmissão é definida para a potência mínima suportada.

### Diminuindo a Potência {#lowering-power}

Para modos não-FLRC, a Potência Dinâmica usa a razão sinal-ruído média (SNR) reportada pelo receptor. Se o SNR está acima de um limiar, a potência será diminuída em um nível. O SNR é usado porque ele leva em conta interferência (o "ruído" em sinal-ruído) e não é afetado por receptores com LNAs, que aumentam o RSSI dBm. Os limiares para diminuir a potência são específicos para cada packet rate. Por exemplo, 250Hz (LoRa) vai diminuir a potência se o SNR for >= 9.5, mas 150Hz (LoRa) vai diminuir a potência se o SNR for >= 8.5.

Para modos FLRC (packet rates começando com `F` ou `D`), a Potência Dinâmica faz a média das últimas poucas leituras de RSSI dBm do RX. Se o RSSI for >= -83dBm, a potência de transmissão é diminuída em um nível.

Para ambos os algoritmos, a potência só será diminuída se a qualidade de link (LQ) for de 95% ou mais.

### Aumentando a Potência {#raising-power}

O oposto do algoritmo de "diminuindo a potência" também está no lugar, para aumentar a potência conforme necessário lentamente, como quando voando para longe em um voo de longo alcance. Os algoritmos são os mesmos para diminuir a potência, exceto com limiares diferentes. Exemplos:

  * 250Hz (LoRa) aumenta a potência se SNR <= 3.0
  * 150Hz (LoRa) aumenta a potência se SNR <= 0.0
  * F500 (FLRC) aumenta a potência se RSSI <= -89 dBm. Note que todos os modos FLRC usam este mesmo limite.

Para ser proativo quando a telemetria não for recebida, a Potência Dinâmica também vai aumentar a potência em um nível para cada pacote de telemetria perdido, começando quando dois são perdidos em sequência.

  * TX perde o primeiro pacote de telemetria: nenhuma ação, mantém o nível de potência
  * TX perde o segundo pacote de telemetria: aumenta a potência 1 nível
  * TX perde o terceiro pacote de telemetria: aumenta a potência 1 nível
  * ...
  * TX recebe pacote de telemetria: condições normais de aumento / diminuição se aplicam

Além do aumento lento de potência, três condições baseadas em LQ vão aumentar a potência imediatamente para o valor máximo configurado.

1. Se o LQ algum dia cair abaixo do limite rígido (50% de LQ), a potência vai pular para o máximo.
2. Se o LQ cair subitamente em uma única atualização de telemetria comparado à média móvel. Isto é destinado a reagir a voar atrás de uma estrutura onde o LQ subitamente leva um tombo e se espera que caia ainda mais. Exemplo: O LQ está rodando em 100% (como o ExpressLRS faz na maioria das condições) e o TX recebe um pacote de telemetria com 80% de LQ, a potência vai pular para o máximo.
3. Se a telemetria for perdida completamente com a chave de armamento alta. Qualquer vez que o TX esteja "desconectado" enquanto armado, a potência vai pular para o máximo.

Por fim, se o LQ reportado estiver abaixo de 85% e nenhuma outra condição tiver sido atendida neste período, aumente a potência em um nível.

## Notas {#notes}

### Proporção de Telemetria Mínima Recomendada {#minimum-recommended-telemetry-ratio}

Como a potência dinâmica depende de informações voltando do RX para saber como ajustar a potência, a potência dinâmica só está disponível se a "Proporção de Telemetria" não estiver definida como Off / Race. Qualquer proporção vai permitir que ele opere, mas o algoritmo é otimizado em torno de ter pelo menos 2x pacotes de telemetria de Estatísticas de Link por segundo, o que é fornecido com a opção de telemetria "Std". Se você estiver usando uma proporção de telemetria manual, é recomendado usar **pelo menos** a proporção sugerida abaixo.

| Taxa de Pacote no Ar | Proporção de Telemetria |
|---|---|
| 1000Hz | 1:128 |
| 500Hz | 1:128 |
| 250Hz | 1:64 |
| 200Hz | 1:64 |
| 150Hz | 1:32 |
| 100Hz | 1:32 |
| 50Hz | 1:16 |

Na inicialização, a potência de saída será definida para o valor mais baixo possível. Se a telemetria for perdida enquanto desarmado, a potência de saída vai permanecer no valor atual até que a telemetria seja recebida novamente. Isto é destinado a prevenir que o TX de todo mundo saia disparando para a potência máxima ao trocar baterias.

## Display de Potência no OSD {#osd-power-display}

Para ver a potência de saída atual no seu OSD FPV, habilite o elemento OSD `TX Uplink Power` e defina `Switch Mode` como `Wide` no lua do ELRS. `TX Uplink Power` não está disponível se `Switch Mode` estiver definido como `Hybrid`, ou em versões mais antigas do Betaflight (<4.3.0) e iNav (<2.6.0).  

### Leitura de Potência no EdgeTX / OpenTX {#edgetx-opentx-power-readout}

Alternativamente, uma função especial de handset pode ser usada para gerar uma notificação de áudio quando o nível de potência do TX muda.

* Defina um switch lógico para `|Δ|>x` / `TPWR` / `1mW` como mostrado em L04 abaixo. O switch lógico dispara quando a potência muda em pelo menos 1mW.

<figure markdown>
![Página de switch lógico do OpenTX, L04 está definido como delta absoluto igual ou maior que x, TPWR, 1mW](../assets/images/IMG_9220.png)
</figure>

* Para uma leitura quando a potência muda, defina uma função especial disparada a partir do switch lógico, e atribua `Play Value` / `TPWR` / `1x` (SF10 na imagem). Se em vez disso você preferir que a potência seja lida periodicamente, escolha um switch para habilitar a função especial, e atribua `Play Value` / `TPWR` / (SF11 na imagem, com intervalo de 10s).

<figure markdown>
![Página de função especial do OpenTX, SF10 está definido como L04, Play Value, TPWR, 1x. SF11 está definido como SB1 down, Play Value, TPWR, 10s](../assets/images/IMG_9221.png)
</figure>

!!! note "Nota"
    O OpenTX não tem um valor para 50mW no protocolo de Telemetria CRSF e em vez disso será lido como 0mW. As versões do EdgeTX 2.5.0 e mais novas têm a leitura correta de 50mW.
