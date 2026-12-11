---
template: main.html
description: Resultados do teste de estresse de detecção de erro de bits CRC-14 para o protocolo de pacote ExpressLRS.
---

![Software Banner](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Visão Geral {#overview}

Depois de executar testes de CRC usando o CRC-13, foi encontrado que o CRC inclui verificação de paridade, então adicionar uma verificação de paridade separada era desperdício. A verificação de CRC foi agora atualizada para 14-bit.

Os testes a seguir foram executados usando a nova implementação de 14-bit CRC-14 com um polinômio de `0x372B`, o que dá uma distância hamming de 6 em um intervalo de 57-bit. O que isto significa é que ele pode detectar até 5 bits aleatoriamente invertidos de uma mensagem que tem 57 bits de comprimento.

Três testes de estresse foram executados nos 50-bit de dados com CRC-14. Os testes criam dados aleatórios em 7 bytes (o primeiro byte só tem os 2 bits inferiores definidos) e então executam inversão aleatória de bits baseada em três estilos.

Tenha em mente que o CRC não está nos dados e portanto não está sujeito a inversão de bits.

## Bits Invertidos Aleatoriamente dentro do Intervalo de 14-bit {#random-flipped-bits-within-14-bit-range}

Qualquer coisa acima de 14 é quase inutil porque ele vai simplesmente inverter os bits de volta!
```
1 : 0 out of 1000000 false positives, 0.000000%
2 : 0 out of 1000000 false positives, 0.000000%
3 : 0 out of 1000000 false positives, 0.000000%
4 : 0 out of 1000000 false positives, 0.000000%
5 : 0 out of 1000000 false positives, 0.000000%
6 : 0 out of 1000000 false positives, 0.000000%
7 : 0 out of 1000000 false positives, 0.000000%
8 : 0 out of 1000000 false positives, 0.000000%
9 : 0 out of 1000000 false positives, 0.000000%
10 : 0 out of 1000000 false positives, 0.000000%
11 : 0 out of 1000000 false positives, 0.000000%
12 : 0 out of 1000000 false positives, 0.000000%
13 : 0 out of 1000000 false positives, 0.000000%
14 : 0 out of 1000000 false positives, 0.000000%
15 : 0 out of 1000000 false positives, 0.000000%
16 : 0 out of 1000000 false positives, 0.000000%
17 : 0 out of 1000000 false positives, 0.000000%
18 : 0 out of 1000000 false positives, 0.000000%
19 : 0 out of 1000000 false positives, 0.000000%
20 : 0 out of 1000000 false positives, 0.000000%
21 : 0 out of 1000000 false positives, 0.000000%
22 : 0 out of 1000000 false positives, 0.000000%
23 : 0 out of 1000000 false positives, 0.000000%
24 : 0 out of 1000000 false positives, 0.000000%
25 : 0 out of 1000000 false positives, 0.000000%
26 : 0 out of 1000000 false positives, 0.000000%
27 : 0 out of 1000000 false positives, 0.000000%
28 : 0 out of 1000000 false positives, 0.000000%
29 : 0 out of 1000000 false positives, 0.000000%
30 : 0 out of 1000000 false positives, 0.000000%
```

## Bits Invertidos em uma Sequência Única na Posição de Início Aleatória {#flipped-bits-in-a-single-sequence-at-the-random-start-position}

O número 1-30 é o número de bits consecutivos que são invertidos em uma posição de início aleatória.
```
1 : 0 out of 1000000 false positives, 0.000000%
2 : 0 out of 1000000 false positives, 0.000000%
3 : 0 out of 1000000 false positives, 0.000000%
4 : 0 out of 1000000 false positives, 0.000000%
5 : 0 out of 1000000 false positives, 0.000000%
6 : 0 out of 1000000 false positives, 0.000000%
7 : 0 out of 1000000 false positives, 0.000000%
8 : 0 out of 1000000 false positives, 0.000000%
9 : 0 out of 1000000 false positives, 0.000000%
10 : 0 out of 1000000 false positives, 0.000000%
11 : 0 out of 1000000 false positives, 0.000000%
12 : 0 out of 1000000 false positives, 0.000000%
13 : 0 out of 1000000 false positives, 0.000000%
14 : 0 out of 1000000 false positives, 0.000000%
15 : 0 out of 1000000 false positives, 0.000000%
16 : 0 out of 1000000 false positives, 0.000000%
17 : 0 out of 1000000 false positives, 0.000000%
18 : 0 out of 1000000 false positives, 0.000000%
19 : 0 out of 1000000 false positives, 0.000000%
20 : 0 out of 1000000 false positives, 0.000000%
21 : 0 out of 1000000 false positives, 0.000000%
22 : 0 out of 1000000 false positives, 0.000000%
23 : 0 out of 1000000 false positives, 0.000000%
24 : 0 out of 1000000 false positives, 0.000000%
25 : 0 out of 1000000 false positives, 0.000000%
26 : 0 out of 1000000 false positives, 0.000000%
27 : 0 out of 1000000 false positives, 0.000000%
28 : 0 out of 1000000 false positives, 0.000000%
29 : 0 out of 1000000 false positives, 0.000000%
30 : 0 out of 1000000 false positives, 0.000000%
```

## Bits Invertidos Aleatoriamente {#randomly-flipped-bits}

Curiosamente, é aqui que a distância hamming mostra que quaisquer bits invertidos menores que HD6 são detectados.
Além disso, é aqui que a paridade embutida aparece, pois ela detecta as inversões de bits de número ímpar.
```
1 : 0 out of 1000000 false positives, 0.000000%
2 : 0 out of 1000000 false positives, 0.000000%
3 : 0 out of 1000000 false positives, 0.000000%
4 : 0 out of 1000000 false positives, 0.000000%
5 : 0 out of 1000000 false positives, 0.000000%
6 : 101 out of 1000000 false positives, 0.010100%
7 : 0 out of 1000000 false positives, 0.000000%
8 : 134 out of 1000000 false positives, 0.013400%
9 : 0 out of 1000000 false positives, 0.000000%
10 : 129 out of 1000000 false positives, 0.012900%
11 : 0 out of 1000000 false positives, 0.000000%
12 : 123 out of 1000000 false positives, 0.012300%
13 : 0 out of 1000000 false positives, 0.000000%
14 : 116 out of 1000000 false positives, 0.011600%
15 : 0 out of 1000000 false positives, 0.000000%
16 : 106 out of 1000000 false positives, 0.010600%
17 : 0 out of 1000000 false positives, 0.000000%
18 : 113 out of 1000000 false positives, 0.011300%
19 : 0 out of 1000000 false positives, 0.000000%
20 : 118 out of 1000000 false positives, 0.011800%
21 : 0 out of 1000000 false positives, 0.000000%
22 : 131 out of 1000000 false positives, 0.013100%
23 : 0 out of 1000000 false positives, 0.000000%
24 : 102 out of 1000000 false positives, 0.010200%
25 : 0 out of 1000000 false positives, 0.000000%
26 : 111 out of 1000000 false positives, 0.011100%
27 : 0 out of 1000000 false positives, 0.000000%
28 : 159 out of 1000000 false positives, 0.015900%
29 : 0 out of 1000000 false positives, 0.000000%
30 : 116 out of 1000000 false positives, 0.011600%
```

## Testes OTA {#ota-testing}

Um teste de imersão OTA de 5hr foi feito em RSSI -108dBm (2.4GHz, 500Hz) e branch [`counting-flipped-bits@e3ddcc`](https://github.com/ExpressLRS/ExpressLRS/commit/e3ddcc).  Os bytes de dados RC foram codificados rigidamente como `0xAA` e verificados para passar/falhar no CRC14, e o número de bits invertidos foi contado.

As colunas da tabela abaixo são o número de bits invertidos, contagem de crc passado, contagem de crc falhado. Onde passado significa um pacote ruim que passa na verificação de CRC e seria aceito pelo RX. Na linha `0`, `Passed` é bom; `Failed` é onde os dados estão bons, mas o CRC em si foi alterado por inversões de bits.
```
CRC | Passed | Failed
0   | 5589423 | 55438
1   | 0 | 68262
2   | 0 | 81015
3   | 0 | 37478
4   | 2 | 32449
5   | 0 | 18546
6   | 0 | 20082
7   | 1 | 12697
8   | 0 | 12433
9   | 0 | 9803
10   | 1 | 8899
11   | 0 | 7462
12   | 0 | 6105
13   | 1 | 4720
14   | 0 | 3858
15   | 0 | 3170
16   | 1 | 2673
17   | 0 | 2159
18   | 1 | 1980
19   | 0 | 1746
20   | 1 | 1703
21   | 0 | 1449
22   | 0 | 1332
23   | 0 | 1076
24   | 0 | 833
25   | 0 | 565
26   | 0 | 454
27   | 0 | 353
28   | 0 | 288
29   | 0 | 210
30   | 0 | 168
31   | 0 | 92
32   | 0 | 39
33   | 0 | 25
34   | 0 | 5
35   | 0 | 2
36   | 0 | 0
37   | 0 | 0
38   | 0 | 0
39   | 0 | 0
```

Teste de imersão de 1hr a -100dBm
```
CRC | Passed | Failed
0   | 1450923 | 10
1   | 0 | 6
2   | 0 | 34
3   | 0 | 5
4   | 0 | 10
5   | 0 | 1
6   | 0 | 3
7   | 0 | 2
8   | 0 | 0
9   | 0 | 1
10   | 0 | 1
11   | 0 | 3
12   | 0 | 0
13   | 0 | 0
14   | 0 | 0
15   | 0 | 0
16   | 0 | 0
17   | 0 | 0
18   | 0 | 1
19   | 0 | 0
20   | 0 | 0
21   | 0 | 0
22   | 0 | 0
23   | 0 | 0
24   | 0 | 0
25   | 0 | 0
26   | 0 | 0
27   | 0 | 0
28   | 0 | 0
29   | 0 | 0
30   | 0 | 0
31   | 0 | 0
32   | 0 | 0
33   | 0 | 0
34   | 0 | 0
35   | 0 | 0
36   | 0 | 0
37   | 0 | 0
38   | 0 | 0
39   | 0 | 0
```
