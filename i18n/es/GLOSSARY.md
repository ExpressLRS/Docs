# Glosario español (es) — ExpressLRS Docs

Términos recurrentes para la traducción. Los nombres de productos, marcas, protocolos
y acrónimos quedan en inglés (ver también las TRANSLATION RULES en `i18n/README.md`).

| English | Español | Notes |
| --- | --- | --- |
| receiver | receptor | RX |
| transmitter | transmisor | TX |
| TX module | módulo TX | módulo de emisión externo |
| radio / radio handset | radio | «handset» = radio (OpenTX/EdgeTX); evitar «emisora»/«mando» |
| flight controller (FC) | controlador de vuelo (FC) | mantener FC en los acrónimos |
| firmware | firmware | siempre en inglés; nunca «microcódigo» |
| flash (sustantivo) | flash | «post-flash» = tras el flash |
| flash (verbo: grabar FW) | flashear | «reflashing» = reflashear |
| update | actualizar / actualización | |
| bind / binding (verbo) | vincular / vinculación | término consagrado en la comunidad ES; evitar «emparejar»; las etiquetas de UI («Binding Mode», «Binding Phrase») se quedan en inglés |
| binding phrase | Binding Phrase | nombre del campo en el Configurator: mantener en inglés |
| packet rate | Packet Rate | etiqueta de la interfaz Lua/OpenTX: mantener en inglés; en prosa «packet rate» o «tasa de paquetes» |
| sync packet | Sync Packet | mantener en inglés |
| telemetry | telemetría | |
| telemetry ratio | ratio de telemetría | |
| power / output power | potencia / potencia de salida | |
| switch | switch | interruptor de la radio; mantener «switch» |
| model match | Model Match | nombre de función: mantener en inglés |
| passthrough | passthrough | mantener en inglés |
| bootloader | bootloader | mantener en inglés |
| bootloader mode | modo bootloader | |
| solder / soldering | soldar / soldadura | |
| pads | pads | se mantienen en inglés (pad TX, pad RX) |
| wiring | cableado | |
| wire up | cablear | |
| uninverted / inverted | no inversor / inversor | «uninverted RX pad» = pad RX no inversor (señal no invertida) |
| Wi-Fi hotspot | hotspot Wi-Fi | el receptor ESP crea un hotspot |
| Web UI | Web UI | nombre del componente; en prosa «interfaz web» |
| Lua script | script Lua | «Lua» con 3 letras (L mayúscula, ua en minúscula); nunca «LUA» |
| Configurator | Configurator | nombre del software: ExpressLRS Configurator, nunca traducido |
| target | target | nombre de compilación en el Configurator: mantener en inglés |
| build | compilación / build | «Build & Flash» es una etiqueta: mantener en inglés |
| LED | LED | masculino en español: «el LED», plural «los LEDs» |
| antenna | antena | |
| antenna diversity | diversidad de antena | |
| range | alcance | «long range» = largo alcance |
| link quality (LQ) | calidad de enlace (LQ) | porcentaje de paquetes recibidos |
| LQI | LQI | mantener el acrónimo |
| RSSI | RSSI | mantener el acrónimo |
| failsafe | failsafe | mantener en inglés (corriente); evitar «seguridad de fallo» |
| arming | armado | «arming» como etiqueta de interfaz se queda en inglés |
| backpack | backpack | mantener en inglés |
| VRx | VRx | mantener en inglés (recepción de vídeo) |
| goggles | goggles | mantener en inglés; «FPV goggles» = goggles FPV |
| unbricking | unbricking | mantener en inglés; explicar en la primera aparición |
| bricked | inservible | «bricked device» = dispositivo inservible tras un flasheo fallido |
| troubleshooting | solución de problemas | |
| power cycle | reiniciar la alimentación | «unplug-replug» = desenchufar y volver a enchufar |
| plug / unplug | enchufar / desenchufar | también conectar/desconectar según contexto |
| pin | pin | se mantiene en inglés |
| header | header | mantener en inglés; «conector» según contexto |
| button | botón | |
| menu | menú | |
| tab (UI tab) | pestaña | p. ej. la pestaña «Ports» de Betaflight Configurator |
| via (as in "via WiFi") | vía / mediante | «vía WiFi», «mediante Passthrough» |
| UART | UART | mantener el acrónimo |
| CRSF | CRSF | mantener el acrónimo |
| SBUS | SBUS | mantener el acrónimo |
| PWM | PWM | mantener el acrónimo |
| SPI | SPI | mantener el acrónimo |
| ESP-based | basado en ESP | receptores con ESP8285/ESP32 |
| OpenTX / EdgeTX | OpenTX / EdgeTX | nombres propios |
| Betaflight | Betaflight | nombre propio; «Betaflight Configurator» nunca traducido |
| INAV | INAV | nombre propio |
| ArduPilot | ArduPilot | nombre propio (capitalización oficial: ArduPilot) |
| VTX | VTX | cámara emisora de vídeo; mantener el acrónimo |
| OSD | OSD | mantener el acrónimo |
| OTA | OTA | actualizar Over The Air |
| tracker | tracker | mantener «tracker» |
| drone / quad | dron / quad | «dron» es la grafía estándar en español |
| bench test | prueba en mesa | |
| binding method | método de binding | |
| version string | cadena de versión | p. ej. 3.1.2 |
| sync (sync up) | sincronizar / sincronizarse | |
| DIY | DIY | mantener en inglés |
| whoop | whoop | mantener en inglés («tiny whoop») |
| ground station | estación terrestre | |
| mission planning | planificación de misión | |
| pilot | piloto | |
| craft | vehículo / aeronave | según contexto |
| module bay | bahía de módulos | «bahía del módulo» según contexto; femenino: «la bahía» |
| battery bay | bahía de la batería | |
| TX/RX/VT (plural) | TX / RX / VT | en español el plural de los acrónimos no lleva «-es»: nunca «TXes»/«RXes»/«VTXes» |

## Reglas de estilo

- Tutear («tú») en todo el sitio, incluidas las instrucciones al usuario.
- Español neutro internacional: comprensible en América Latina y España; sin
  voseo ni «vosotros»; tratamiento impersonal con «tú» (imperativos: «pulsa», «abre»).
- Las etiquetas de la interfaz de ExpressLRS Configurator, del script Lua y de la
  Web UI, así como las de Betaflight Configurator, se quedan exactamente en inglés
  (p. ej. **Build & Flash**, `Packet Rate`, **Binding Phrase**); opcionalmente se
  añade una traducción entre paréntesis la primera vez en la página.
- Nombres de productos, marcas y protocolos en inglés: ExpressLRS, ELRS,
  Betaflight, INAV, EdgeTX, OpenTX, ArduPilot, RadioMaster, Happymodel, Jumper,
  BetaFPV, CRSF, SBUS, UART, PWM, SPI, TX, RX, FC, ESP32, STM32, LNA, Lua.
- «firmware» siempre en inglés, nunca «microcódigo».
- Nombres de targets de compilación en inglés (p. ej. `DIY2400TX`, `BETAFPV2400`).
- «Binding Phrase» (nombre del campo) y «Binding Mode» (etiqueta de UI) en inglés;
  en prosa se usa «vinculación»/«vincular» (ver tabla).
- Mantener números, unidades y valores sin cambiar (incluido el punto decimal,
  p. ej. 0.46g); traducir únicamente la prosa.
