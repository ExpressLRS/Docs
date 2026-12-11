# Glossário de tradução — Português do Brasil (pt-BR)

Terminologia oficial para a tradução da documentação ExpressLRS. Decisões valem para todos os agentes tradutores.

## Termos recorrentes

### Dispositivos e hardware

| English | Português (BR) | Notes |
|---|---|---|
| receiver | receptor | RX é usado em paralelo pela comunidade; mantenha a sigla RX quando o original usar a sigla |
| transmitter | transmissor | TX em paralelo; na seção "Transmitters" da nave, use "Transmissores" |
| TX module | módulo TX | Mantenha TX |
| radio / radio handset | rádio / handset | Em contexto RC, "rádio" é o handset transmissor (não o rádio FM); decisão: usar "rádio", como faz a comunidade OpenTX/EdgeTX |
| flight controller | controladora de voo | Sigla FC mantida; "controlador de voo" também aparece, mas padronize em "controladora" |
| goggles | óculos FPV | Em texto corrido; nomes de produto (ex.: "HDZero Goggle") permanecem em inglês |
| VTX | VTX | Manter sigla |
| backpack | backpack | Nome do recurso em inglês; masculino ("o backpack", "os backpacks") |
| VRx | VRx | Manter |
| air unit | air unit | Manter (conceito de produto DJI) |
| antenna | antena | |
| LED | LED | |
| button | botão | |
| switch | switch | Empréstimo consagrado; plural "switches" |
| pin | pino | |
| pad | pad | Empréstimo ("soldar os pads"); "contato" só em contexto muito formal |
| header | header | Empréstimo; "conector" aceitável se ajudar a clareza |
| wiring | ligação | "fiação" também existe, mas padronize "ligação" |
| solder / soldering | soldar / solda | |
| pull-up resistor | resistor pull-up | "pull-up" fica em inglês |
| inverted / uninverted | invertido / não invertido | |
| UART | UART | Manter sigla |
| PWM | PWM | Manter sigla |
| SPI | SPI | Manter sigla |
| LiPo | LiPo | Manter |
| CRSF | CRSF | Manter sigla |

### Firmware e ferramentas

| English | Português (BR) | Notes |
|---|---|---|
| firmware | firmware | Empréstimo, masculino ("o firmware") |
| flash / flashing | flash / flashear | Empréstimo da comunidade ("fazer o flash do receptor"); "gravação de firmware" aceitável em texto formal |
| update / updating | atualização / atualizar | |
| target | target | Manter — conceito do Configurator; "alvo" está proibido |
| build | build | Manter (contexto PlatformIO/compilação) |
| defines | defines | Manter (flags de compilação); "Defines do usuário" para User Defines |
| toolchain | toolchain | Manter empréstimo |
| Configurator | Configurator | Nome do app (ExpressLRS Configurator); nunca traduzir |
| Web UI | Web UI | Manter conforme style rules |
| Lua script | script Lua | "script" é empréstimo; "Lua" nunca em caixa alta |
| bootloader | bootloader | Manter; sigla BL mantida |
| bootloader mode | modo bootloader | |
| unbricking | unbricking | Manter empréstimo; na primeira menção, explicar "unbricking (recuperação de dispositivo 'brickado')" |
| baud rate | baud rate | Manter; "taxa de baud" aceitável |
| regulatory domain | Regulatory Domain | Opção do Configurator fica em inglês; em prosa, "domínio regulatório" na primeira menção |
| tab (UI tab) | aba | |
| menu | menu | |
| WiFi hotspot | hotspot WiFi (ponto de acesso) | Na primeira menção, explicar "ponto de acesso"; a árvore usa "WiFi" (sem hífen) em toda parte, acompanhando os rótulos de UI (`WiFi Connectivity`, "WiFi Update") — decisão consistente com as traduções fr/es |
| via (as in "via WiFi") | via | Manter "via Wi-Fi", "via Passthrough", "via UART" |

### Enlace e operação de link

| English | Português (BR) | Notes |
|---|---|---|
| bind / binding | bind / binding (bindar) | A comunidade brasileira mantém em inglês ("bindar", "frase de bind", "modo bind"); "pareamento" remete a Bluetooth — evitar. Rótulos de UI ([Bind], Bind Mode, Binding Phrase) permanecem em inglês |
| binding phrase | binding phrase (frase de bind) | O campo "Binding Phrase" do Configurator fica em inglês; na prosa, "frase de bind" é o uso consagrado no Brasil |
| bind mode | modo de bind | |
| model match | Model Match | Nome do recurso/UI em inglês; explique "correspondência de modelo" na primeira menção |
| model ID | ID do modelo | |
| packet rate | packet rate | Rótulo do Lua script/Configurator, permanece em inglês; "taxa de pacotes" aceitável em prosa |
| packet | pacote | |
| telemetry | telemetria | Feminino ("a telemetria") |
| telemetry bandwidth | banda de telemetria | No Brasil usa-se "banda"; "largura de banda" existe (uso telecom) mas não é o padrão |
| link quality | qualidade de link | Sigla LQ mantida |
| RSSI | RSSI | Manter sigla; explique na primeira menção |
| range | alcance | |
| failsafe | failsafe | Empréstimo; primeira menção: "failsafe (falha de segurança)" |
| desync | dessincronização | "desync" também aparece na comunidade |
| sync | sincronizar | Não confundir com bind/binding (que trata de credenciais, não de conexão) |
| arming | armar | Verbo "armar"; estados em armado/desarmado |
| armed / disarmed | armado / desarmado | |
| power | potência / alimentação | Ambíguo no original: potência de RF = "potência"; alimentação elétrica = "alimentação" |
| power cycle | ciclo de alimentação | Ou "desligar e ligar novamente" |
| plug / unplug | conectar / desconectar | "plug in" = conectar/ligar; "unplug" = desconectar |
| troubleshooting | solução de problemas | |

### Comunidade e contexto

| English | Português (BR) | Notes |
|---|---|---|
| radio model (modelo do rádio) | modelo | No contexto de modelos de rádio (OpenTX/EdgeTX) |
| drone | drone | |
| drone / aircraft | drone / aeronave | |
| pilot | piloto | |
| bind-and-fly (BNF) | BNF (bind-and-fly) | Manter sigla BNF; comunidade usa "BNF" |
| bench test | teste de bancada | |
| trainer | trainer | Empréstimo (porta trainer, modo trainer) |
| head tracking | head tracking | Manter empréstimo |
| team racing | Team Racing | Nome do recurso (menu do Lua: "Team Race"); manter em inglês como nome do recurso |
| loan model | modelo de empréstimo | Item de menu do Lua "Loan Model" permanece em inglês |
| DIY | DIY | Manter; amplamente usado no Brasil |
| OpenTX / EdgeTX | OpenTX / EdgeTX | Manter |
| Betaflight / INAV / Ardupilot | (inalterados) | Nomes de software, não traduzir |

## Style rules

- **Trate o leitor por "você"** (nunca "tu"/"vosso"). Instruções usam imperativo ou "você deve…".
- **Rótulos de UI do ExpressLRS Configurator, do script Lua, da Web UI e do Betaflight Configurator ficam exatamente em inglês** (ex.: ++"Flash"++, `BetaflightPassthrough`, ++"BIND"++, "Binding Phrase"). Opcionalmente acrescente a tradução entre parênteses na primeira menção.
- **Nomes de marca, produto, protocolo e siglas permanecem em inglês**: ExpressLRS, BetaFPV, Happymodel, GEPRC, Betaflight, INAV, OpenTX, EdgeTX, CRSF, UART, TX, RX, FC, VTX, OSD, LQ, RSSI, MAVLink, AirPort, Gemini, Backpack, Lua.
- Não traduza blocos de código, nomes de arquivos, comandos CLI, caminhos, versões nem unidades (500Hz, 900MHz, 3.4.0).
- Use vocabulário brasileiro consagrado pela comunidade FPV (flash, switch, pad, failsafe, bind/binding em inglês); evite formas de português europeu ("utilizador", "ecrã", "guardar ficheiros", "traduca").
- Títulos e menus em sentence case (só a primeira letra maiúscula), salvo nomes próprios.
