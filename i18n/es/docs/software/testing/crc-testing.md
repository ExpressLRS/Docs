---
template: main.html
description: Resultados de pruebas de estrés de detección de errores de bit CRC-14 para el protocolo de paquete ExpressLRS.
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

## Resumen {#overview}

Las pruebas CRC realizadas con el CRC-13 descubrieron que el CRC ya incluye comprobación de paridad, de modo que añadir una comprobación de paridad separada era inútil. La comprobación CRC ahora se ha actualizado a 14 bits.

Las pruebas siguientes fueron realizadas usando la nueva implementación de 14-bit CRC-14 con un polinomio de `0x372B`, lo cual da una distancia de Hamming de 6 en un rango de 57 bits. Esto significa que puede detectar hasta 5 bits invertidos aleatoriamente en un mensaje de 57 bits.

Tres pruebas de estrés han sido realizadas en los 50-bit de datos con CRC-14. Las pruebas crean datos aleatorios en 7 bytes (el primer byte solo tiene los 2 bits inferiores establecidos) y luego realizan inversiones aleatorias de bits basadas en tres estilos.

Ten en cuenta que el CRC no forma parte de los datos y por lo tanto no está sujeto a inversión de bits.

## Bits volteados aleatoriamente dentro del rango de 14-bit {#random-flipped-bits-within-14-bit-range}

Cualquier cosa por encima de 14 es bastante inútil, ya que simplemente volvería a invertir los bits.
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

## Bits volteados en una sola secuencia en la posición de inicio aleatoria {#flipped-bits-in-a-single-sequence-at-the-random-start-position}

El número 1-30 es el número de bits consecutivos que son volteados en una posición de inicio aleatoria.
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

## Bits volteados aleatoriamente {#randomly-flipped-bits}

Curiosamente, aquí es donde la distancia hamming muestra que cualquier bit volteado menor que HD6 es detectado.
También aquí es donde aparece la paridad integrada, ya que detecta los volteos de bits de número impar.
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

## Pruebas OTA {#ota-testing}

Se hizo una prueba OTA de inmersión de 5hr a RSSI -108dBm (2.4GHz, 500Hz) y la rama [`counting-flipped-bits@e3ddcc`](https://github.com/ExpressLRS/ExpressLRS/commit/e3ddcc). Los bytes de datos RC fueron codificados rígidamente en `0xAA` y comprobados para pasar/fallar CRC14, y se contó el número de bits volteados.

Las columnas de la tabla de abajo son el número de bits volteados, el conteo de crc pasado, el conteo de crc fallido. Donde pasado significa un paquete malo que pasa la comprobación CRC y sería aceptado por el RX. En la fila `0`, `Passed` es bueno, `Failed` es donde los datos son buenos, pero el CRC en sí fue cambiado por volteos de bits.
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

Prueba de inmersión de 1hr a -100dBm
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
