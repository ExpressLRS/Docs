---
template: main.html
description: Una breve guía para controlar el error de frecuencia del Oscilador de Cristal dentro de la cantidad tolerable.
---

![Banner de hardware](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/hardware.png)

## Principio {#principle}

Los módulos TX y RX de ExpressLRS generan señales RF basándose en una fuente de reloj externa, como un oscilador de cristal (XO). Por ejemplo, un módulo ExpressLRS de 2.4GHz tiene un chip transceptor RF SX1280/1281 con un XO de 52 MHz. Teóricamente, se desea que el XO sea exactamente 52 MHz para generar una señal RF de 2.4GHz precisa. Sin embargo, un XO del mundo real tiene desviación por varias razones, como el error de fabricación y la temperatura ambiente.

Los módulos TX y RX del mundo real se desvían de la frecuencia de referencia, dependiendo de la calidad del XO usado y del diseño del circuito. A pesar de eso, si la diferencia de frecuencia está dentro de cierto umbral, pueden comunicarse entre sí (`working pairs #1 and #2` en la imagen). Sin embargo, el último par TX/RX con mal funcionamiento no se comunicará. En ELRS 2.4GHz@500Hz, el umbral es de alrededor de 190 kHz.

<figure markdown>
![Desajuste de frecuencia TX/RX](https://user-images.githubusercontent.com/12195507/155923027-7eda810e-d874-432e-ac87-7833870f50f9.png)
</figure>

Este problema puede afectar tanto a las unidades de 2.4GHz como de 900MHz. Para compensar esto, los módulos de 900MHz hacen corrección de frecuencia en línea, que sintoniza la frecuencia del RX automáticamente a la unidad TX una vez conectada. Incluso en este caso, si el error de frecuencia TX/RX es demasiado grande para hacer cualquier conexión, la corrección de frecuencia no ayudará. Los módulos de 2.4GHz son más vulnerables al error de frecuencia porque no pueden hacer corrección de frecuencia debido a algunos problemas técnicos, lo cual tiene riesgos de caída de conexión debido a la deriva de frecuencia por el cambio de temperatura de la unidad.

### Recomendación a los fabricantes de hardware de ELRS {#recommendation-to-elrs-hardware-manufacturers}

 - Para SX1280/1281, **USE 52 MHZ XO RATED 10 PPM TOLERANCE, 10 PF LOAD CAPACITANCE.**
 - No añadas capacitores de carga extra innecesarios. Si añades los caps extra para el ajuste fino de frecuencia, por favor **VERIFICA LA PRECISIÓN DE FRECUENCIA CON TU PRODUCTO FINAL** (por cada nuevo lote). El procedimiento detallado se describe en este documento.

### La solución definitiva -- TCXO {#the-ultimate-solution-tcxo}
TCXO (Temperature Compensated Crystal Oscillator) es un tipo especial de oscilador de cristal, que equipa un circuito de compensación de temperatura dentro del paquete. Desafortunadamente, el TCXO no puede ser un reemplazo directo para un XO normal, ya que requiere circuitería adicional y necesita un rediseño del módulo. Por favor consulta el diseño de referencia del SX1280 (parte 15.2, Application Design "with optional TCXO") para aplicarlo.

La ventaja del TCXO sobre un XO normal es su precisión y estabilidad de frecuencia. Usualmente, la tolerancia de frecuencia de un TCXO es <2 ppm, mientras que el error de un XO *bueno* está limitado a alrededor de 10 ppm. Mientras que un XO bueno está totalmente bien para las operaciones de ELRS (puede tolerar hasta 50 ppm de errores relativos), un TCXO podría ser la bala de plata para eliminar el problema de offset de frecuencia completamente.

## Medición del error de frecuencia {#frequency-error-measurement}

Hasta ahora, hemos establecido dos maneras de medir el error de frecuencia del XO: 

- Absolute 
- Relative

### Midiendo el error absoluto del XO (no para todos) {#measuring-absolute-xo-error-not-for-everyone}

!!! note "Nota"
    Este procedimiento requiere un instrumento especial, lo cual no se espera de un usuario regular de ELRS.

La rama `master` actual de ELRS (después del PR #1785) equipa un modo de tono de prueba. Después de flashear una unidad TX/RX con la rama `master`, entra en modo de actualización WiFi, y accede a `http://10.0.0.1/cw.html` que debería verse como la figura de abajo:

<figure markdown>
![Una página WebUI para el modo de prueba de onda continua](https://user-images.githubusercontent.com/512740/185773219-9e2488d1-f889-4b93-b616-5060e1a14020.png){ width=90% }
</figure>

Al hacer clic en el botón `START CONTINUOUS WAVE`, la unidad generará una onda continua a 2440 MHz. Al medir la frecuencia de salida con un analizador de espectro (p. ej., HackRF SDR), puedes determinar cómo el XO se desvía de la frecuencia de referencia (2440 MHz). Se espera un error absoluto dentro de 20 ppm (=~50 kHz) sobre toda la temperatura de funcionamiento (de -20 a 85 degC) para una unidad buena. Hasta 40 ppm de error (=~100 kHz) es aceptable.

Precaución: no uses el modo Onda Continua por períodos más largos de tiempo para evitar un calentamiento excesivo de la unidad RF.

### Midiendo el error relativo del XO entre un par TX-RX {#measuring-relative-xo-error-between-a-tx-rx-pair}

Necesitarás usar el "Manual mode" en el configurador para activar un modo de debug especial. Adicionalmente a este flag de modo de debug, deberías añadir cualquier otro user define que necesites para conectar tu TX/RX (consulta la [sección de user defines](https://www.expresslrs.org/3.0/software/user-defines/)).

Por ejemplo, esto podría verse como (lo cual es seguro de simplemente copiar y pegar en general):

<figure markdown>
![configurator manual_mode with freq_correction](https://user-images.githubusercontent.com/12195507/186746505-208589a7-9aae-479f-99c8-014d0514cdf7.png)
<figcaption>Modo Manual del Configurator</figcaption>
</figure>

```
-DMY_BINDING_PHRASE="frequency_test"
-DRegulatory_Domain_ISM_2400
-DLOCK_ON_FIRST_CONNECTION
-DUART_INVERTED
-DAUTO_WIFI_ON_INTERVAL=60
-DDEBUG_FREQ_CORRECTION
```

#### Procedimiento {#procedure}

 - Usando el configurador y los user defines, incluye el define `-DDEBUG_FREQ_CORRECTION` para los builds **BOTH TX AND RX** de cualquier versión de ELRS pasada la v3.0.0 (p. ej. V3.0.0 RC2)
 - Después de cargar el nuevo firmware en tanto el TX como el RX, ve a la pantalla de telemetría en los ajustes de tu modelo en el lado del TX. Toma nota del valor "RSNR". Esta es la diferencia relativa entre los relojes de tu TX y RX.
 - *¡Cuanto más cerca esté este valor de 0, mejor!*. Negativo significa que el reloj del RX es más lento que el TX, y positivo significa que es más rápido.
 - +/- 20 ticks (~30 kHz de offset) es casi perfecto. +/-60 ticks (~95 kHz) todavía probablemente estará completamente bien, aunque no ideal. +/-70 ticks y más allá es marginal y podría estar bien, pero deberías tener cuidado.
 - El par TX-RX puede comunicarse hasta alrededor de 110 ticks (~170 kHz). Sin embargo, porque querrás algún margen de seguridad, NO USES los engranajes con +/-90 ticks de error.

#### Medición de ticks {#measuring-ticks}

El valor de tick que apareció en el campo RSNR es un valor escalado del offset de frecuencia, y aquí está la fórmula de conversión:

> $Freq_{kHz} = Tick \times 1.575$

Por ejemplo, si obtienes el valor de tick de 30, el offset de frecuencia entre tu TX y RX es $30 \times 1.575 = +47.25_{kHz}$, y esto significa que tu receptor está generando una frecuencia 47.25 kHz más alta que tu TX.

#### Medición del error absoluto {#measuring-absolute-error}

Cuando una unidad en el par medido usa un TCXO con buena tolerancia de error (deseablemente <1 ppm) como fuente de reloj del SX1280, los ticks medidos representarán el error absoluto de la unidad contraparte.

## Muestras de medición de error TX/RX de ELRS {#elrs-txrx-error-measurement-samples}

Medimos la desviación de frecuencia de módulos RX de varios fabricantes y muestras, usando el método absoluto mencionado arriba. En la gráfica, 0 es la frecuencia de referencia, y la cantidad de desviación de frecuencia se muestra como las barras. Más cerca de cero es mejor. Más de 200 kHz de desviación se considera *fuera de tolerancia*. 
Por favor nota que solo son unas pocas muestras adquiridas por los devs, las cuales pueden no representar los lotes completos del producto.

<figure markdown>
![Una gráfica de barras de errores de frecuencia de varios módulos TX y RX](https://user-images.githubusercontent.com/12195507/163925580-58e2366f-e2ff-4cf5-aa56-9feb324f1086.png)
</figure>

Hay unos pocos puntos interesantes en la gráfica.

1 Las tres muestras de JHEMCU se han desviado significativamente más que otros fabricantes. Un módulo TX en la frecuencia de referencia no se vinculará con `JHEMCU #3 (yellow bars)`. Además, un módulo TX con una leve desviación de frecuencia positiva tampoco se vinculará con `JHEMCU #1 y #2`.
2 La temperatura ambiente cambia la frecuencia de operación de un módulo. En la gráfica, `Jumper Aion RX (blue bars)` y `JHEMCU #3 (yellow bars)` fueron enfriados y calentados, y sus frecuencias de operación cambiaron alrededor de +- 50 kHz.
3 Varios fabricantes añadieron capacitores de carga extra al XO, lo cual bajó sus frecuencias de operación. En esta gráfica, los módulos Matek (barras rosa y verde) y Jumper (barras azules) fueron enviados con los caps de carga extra. Removerlos desplazó la frecuencia hacia el lado más alto.
4 Los errores de frecuencia en general tienden a desplazarse hacia el lado negativo. Esto podría ser causado por usar XO diseñados para carga de 8pF, mientras que la capacitancia de carga interna del SX1280 es de 10 pF.

Para concluir, el error de frecuencia del XO es ineludible. Sin embargo, un diseño de circuito cuidadoso y partes de buena calidad pueden controlar el error dentro de la cantidad tolerable.

Solo para nota, hemos tenido algunos casos de desajuste como sigue:

 * Las unidades SP24S y EP24S de **JHEMCU** (que también son rebautizadas y vendidas como **Flywoo, HiYounger**) han reportado frecuentemente no poder vincularse. (Sus unidades probadas aquí también son malas)
 * Se reportaron unos pocos casos de que las unidades **Matek R24-D, R24-S**, y **Jumper Aion RX Mini** no eran capaces de vincularse con algunos TXes (p. ej., HappyModel ES24TX Pro). Remover los caps adicionales alrededor del XO de 52 MHz resolvió el problema.

<figure markdown>
![La posición de los dos caps a remover](https://user-images.githubusercontent.com/45789971/148380518-4cf323d7-7741-4081-83c8-5e438a97b62d.png)
<figcaption>Caps a remover</figcaption>
![jumper_aion_caps](https://user-images.githubusercontent.com/12195507/157823663-4f2f8982-0b6d-4626-b4c6-15ba4c24ffed.png)
<figcaption>Caps de Jumper Aion</figcaption>
![flywoo_caps](../assets/images/SimoneFrascarelli.jpg){ width=40% }
<figcaption>Caps de Flywoo</figcaption>
</figure>

### Video tutorial {#how-to-video}

También puedes seguir el video de abajo, que ayuda a arreglar el Error de Frecuencia del RX de ELRS removiendo caps extra.

<figure markdown>
<iframe width="560" height="315" src="https://www.youtube.com/embed/gLLw2dC4Vt8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
</figure>

## Agradecimiento {#acknowledgment}

La documentación del error del Oscilador de Cristal no habría sido posible sin el trabajo y enorme esfuerzo de [@SunjunKim](https://github.com/SunjunKim)
