---
template: main.html
description: Control VTX serie
title: Serial VTX
---

![Banner de software](https://raw.githubusercontent.com/ExpressLRS/ExpressLRS-Hardware/master/img/software.png)

!!! note "NOTA"
    SmartAudio/Tramp son protocolos con definiciones laxas, casos límite, interpretaciones erróneas e implementaciones clonadas deficientes. ExpressLRS *no* pretende soportar la gran mayoría de los VTX. SmartAudio fue probado en un TBS Unify Pro32 HV, y Tramp fue probado en un ImmersionRC Tramp HV, y ambos fueron probados con OpenVTX. Puede funcionar con otro hardware, pero no está garantizado y no se harán cambios para adaptar implementaciones defectuosas.

!!! note "NOTA"
    ESP32 es la única plataforma soportada para SmartAudio/Tramp por el momento; los RX ESP8266 carecen de la funcionalidad UART necesaria para hacer esto de la manera correcta, y no están soportados.

## Descripción {#description}

ExpressLRS ahora tiene soporte para controlar un transmisor de vídeo externo a través de los protocolos SmartAudio/Tramp. Esta es una función potente para usuarios PWM+FPV que no tienen un controlador de vuelo para gestionar los ajustes de su VTX.

## Requisitos de hardware {#hardware-requirements}

Usar el control VTX serie requiere al menos un pin TX de UART secundario asignado en tu receptor basado en ESP32, como el RadioMaster RP4TD o el BetaFPV SuperP. Puede que necesites asignar un pin como Serial TX usando la sección "Other devices" del script Lua, o usando el [RX Web UI](../quick-start/webui.md) si no hay ninguno ya configurado.

## Requisitos de software {#software-requirements}

Asegúrate de que tanto tu módulo transmisor como tu receptor están al día con las últimas versiones de release; sigue la [Guía de actualización de firmware](../quick-start/getting-started.md) para instrucciones detalladas.

La versión mínima para usar esta función es:
- Firmware del receptor: `3.5.0`

## Configurar el control VTX serie (vía Lua) {#setting-up-serial-vtx-control-via-lua}

1. Abre el script Lua de ExpressLRS, desplázate hasta el final y selecciona `Other Devices`, luego selecciona tu receptor.

1. Selecciona `Output Map`, y asigna un `Output Ch` disponible como `Serial2 TX`.

1. Selecciona "BACK" para volver al menú principal del RX

1. Selecciona `Protocol2` y establécelo en `SmartAudio` o `Tramp`. Esto configura el RX para emitir SmartAudio o Tramp en el pin seleccionado previamente.

1. Cablea el `Output Ch` seleccionado al pin SmartAudio o Tramp de tu transmisor de vídeo

1. Selecciona "BACK" para volver al menú Lua principal

1. Ahora puedes usar la función [VTX Administrator](../quick-start/transmitters/lua-howto.md#vtx-administrator) de ExpressLRS para controlar tu VTX

## Detalles de implementación {#implementation-details}

ExpressLRS no pretende soportar control completo del VTX, y especialmente no la funcionalidad "VTX Table". Con ese fin, aquí hay algunas de las decisiones de implementación que hemos tomado al soportar SmartAudio/Tramp

### Bandas/canales {#bandschannels}

Solo las bandas A/B/E/F/R/L y los canales 1-8 están soportados. Las frecuencias personalizadas, y los VTX no-5.8GHz no funcionan, y no nos interesa hacerlas funcionar.

### Bidireccionalidad {#bidirectionality}

Estos protocolos soportan métodos para confirmar los ajustes en el VTX y actualizarlos en el dispositivo de control (controlador de vuelo, RX). Nuestra implementación es solo de una dirección.

### Niveles de potencia de SmartAudio {#smartaudio-power-levels}

SmartAudio tiene 3 maneras diferentes de especificar un nivel de potencia: un valor crudo de salida DAC, una potencia de salida en dBm, o un "nivel de potencia" empezando desde 0. Hemos elegido implementar la tercera opción.

Aquí está el resultado en un Unify Pro32 HV

| VTX Administrator "Pwr Lvl" | Potencia de salida en dBm | Potencia de salida en mW |
|-----------------------------|---------------------|--------------------|
| 1                           | 14                  | 25                 |
| 2                           | 23                  | 200                |
| 3                           | 27                  | 500                |
| 4                           | 29                  | 800                |

### Modo pit de SmartAudio {#smartaudio-pit-mode}

SmartAudio una vez más tiene 3 maneras diferentes de hacer algo: el modo pit puede ser especificado como "in-range", "out-range", **ambos al mismo tiempo**, y un flag de corriendo o no (que está documentado al revés de cómo funciona realmente). Es difícil determinar la manera "correcta" de entrar/salir del pitmode, y nunca se comportó como yo esperaba en las pruebas. YMMV.

### Niveles de potencia de Tramp {#tramp-power-levels}

ImmersionRC Tramp toma un enfoque completamente diferente a los niveles de potencia; simplemente envía la potencia de salida que quieres en mW. Desafortunadamente esto no coincide con nuestro enfoque "Pwr Lvl" desde VTX Administrator, así que tuvimos que determinar arbitrariamente algunos niveles de potencia de salida. El hardware ImmersionRC solo soportará los primeros 5; los últimos 3 son opciones "YMMV" para otros transmisores de vídeo que soportan el protocolo Tramp.

| VTX Administrator "Pwr Lvl" | Potencia de salida en mW                        |
|-----------------------------|-------------------------------------------|
| 1                           | 10                                        |
| 2                           | 25                                        |
| 3                           | 200                                       |
| 4                           | 400                                       |
| 5                           | 600                                       |
| 6                           | 1000 (no soportado por ImmersionRC Tramp) |
| 7                           | 1600 (no soportado por ImmersionRC Tramp) |
| 8                           | 3000 (no soportado por ImmersionRC Tramp) |