# German translation glossary for ExpressLRS Docs (de)

Terminology decisions for translating the ExpressLRS documentation into German.
Use this table as the single source of truth; if a term is missing, add it here
first, then use it consistently in all pages.

| English | Deutsch | Notes |
|---|---|---|
| receiver | Empfänger | Abbreviated `RX` in UI, tables and diagrams; keep `RX` there. |
| transmitter | Sender | The ELRS side that transmits (TX module or internal TX). Keep `TX` in abbreviations. |
| TX module | TX-Modul | External module plugged into a trainer port. |
| radio / handset / radio handset | Radio / Handset | Established FPV slang; "Radio" (neuter das Radio, or colloquial der Radio — use das Radio) is common in the community. "Fernsteuerung" only where clarity is needed. |
| flight controller (FC) | Flugcontroller (FC) | Keep the `FC` abbreviation. |
| firmware (FW) | Firmware | Never "Firmwareversion" without hyphen: write "Firmware-Version". |
| flash / flashing | flashen / flashen | Loan verb; forms: flashen – geflasht – hat geflasht. |
| update | Update / aktualisieren | Noun "Update", verb "aktualisieren"; "Update-Schritte" with hyphen in compounds. |
| bind / binding | binden / Binding | "Binding" as noun/compound is the established loanword (Binding-Phrase, Binding-Methode). |
| binding phrase | Binding-Phrase | Keep English "Phrase"; it is also a field label in the Configurator. |
| packet rate | Paketrate | UI label in Lua script stays "Packet Rate" (see style rules). |
| telemetry | Telemetrie | Compound: Telemetrie-Bandbreite, Telemetrie-Ratio. |
| power (output power) | Leistung / Sendeleistung | "Output Power" UI label stays English. |
| dynamic power | dynamische Sendeleistung | Feature name "Dynamic Transmit Power" stays English as a proper feature name. |
| switch | Schalter | Physical switch on the radio; "Schalterzuordnung" for switch assignment. |
| model match | Model Matching | Feature name; keep English. Verb: "Model Matchen" is acceptable informally. |
| passthrough | Passthrough | Update method name; keep English, hyphenate in compounds (Betaflight-Passthrough). |
| bootloader (BL) | Bootloader | Keep `BL` abbreviation from the glossary page. |
| bootloader mode | Bootloader-Modus | |
| solder / soldering | löten / Löten | |
| pads | Pads | Keep English; ubiquitous in the German scene. |
| wiring | Verdrahtung | "verdrahten" as verb; "anschlussplan" → "Belegungsplan" if needed. |
| Wi-Fi / WiFi | WLAN | German standard spelling; "via WiFi" in English text may stay when quoting UI. |
| Wi-Fi hotspot | WLAN-Hotspot | The access point an ELRS device creates (SSID `ExpressLRS_xxxx`). |
| Web UI | Web UI | Keep English; it mirrors the device's own UI, whose labels stay English. |
| Lua script | Lua script | Write "Lua" not "LUA" (Portuguese "moon", per official glossary). |
| Configurator | Configurator | Product name: ExpressLRS Configurator. Its UI labels stay English. |
| target | Target | Configurator term; keep English even in German sentences. |
| build | Build | Configurator/compilation term; keep English. |
| LED | LED | Plural "LEDs" (no apostrophe). |
| antenna | Antenne | |
| range | Reichweite | Not "Range" — avoid confusion with RF range modes. |
| link quality (LQ) | Link-Qualität (LQ) | Keep `LQ`; it is the preferred link-quality measure per the official glossary. |
| failsafe | Failsafe | Established loanword; keep English. |
| arming | Arming | Keep English; verb "scharfalten" only when explaining Betaflight context. |
| backpack | Backpack | ELRS feature name (ESP backpacks); keep English. |
| VRx | VRx | Keep as-is (video receiver for backpack setups). |
| goggles | Brille | FPV goggles → "FPV-Brille" / "Brille". |
| unbricking | Unbricking | Established scene term; keep English (optionally "Wiederbeleben" on first mention). |
| troubleshooting | Troubleshooting | Common loanword; keep English. |
| power cycle | aus- und wieder einschalten | Verb phrase preferred over a noun; "Power-Cycle" acceptable informally. |
| plug / unplug | anschließen / trennen | For connectors and USB/LiPo; "ein-/ausstecken" for plugs into sockets. |
| pin | Pin | Keep English (Pin 1, RX-Pin). |
| header | Pinleiste | "Header" acceptable when referring to silkscreen labels. |
| button | Taste | "Knopf" only for physical round buttons; "Taste" for menu/soft keys. |
| menu | Menü | Radio menus; UI menu names stay English (e.g. "SYS menu"). |
| tab (UI tab) | Tab | Keep English — UI tabs of Configurator/Betaflight Configurator stay English. |
| via (as in "via WiFi") | via / per | "via WiFi", "per Passthrough"; "via" reads naturally in German tech text. |
| sync / syncing | syncen / synchronisieren | "syncen" is common informally; "synchronisieren" in formal prose. |
| packet | Paket | |
| baud rate | Baudrate | |
| serial | seriell | "serielles Protokoll", "Serielle Verbindung". |
| UART | UART | Keep; never expand to German. |
| CRSF | CRSF | Keep; protocol name. |
| S.Port / sport | S.Port | Keep; FrSky protocol name (see official glossary). |
| RF mode | RF-Mode | Lua script option; keep English as it is a UI value class (Off/L1/L2…). |
| telemetry ratio | Telemetrie-Ratio | Lua script option; keep "Ratio". |
| init rate | Init Rate | Former Lua option name (`Init Rate`); keep exactly in English like other UI option names. |
| model (on the radio) | Modell | Same word as aircraft "model"; disambiguate by context ("Modell auf dem Radio"). |
| drone / quad | Drohne / Quad | "Quad" is common scene slang. |
| bind-and-fly (BNF) | BNF | Keep abbreviation. |
| OSD | OSD | Keep. |
| RSSI | RSSI | Keep; see official glossary for the arbitrary scaling note. |
| LQI | LQI | Keep. |
| antenna tracker | Antennentracker | |
| tracker | Tracker | Keep (Crossbow, Sentinel etc. stay product names). |
| trainer | Trainer | Trainer port is standard German radio terminology too. |
| head tracking | Head Tracking | Feature name; keep English. |
| team racing | Team-Racing | Feature name; keep English. |
| jumper (bridge) | Jumper / brücken | Noun "Jumper"; verb "brücken" (boot jumper bridged → "Boot-Jumper gebrückt"). |
| crystal oscillator (XO) | Quarzoszillator (XO) | |
| frequency error | Frequenzfehler | |
| inverter | Inverter | Keep English (R9M inverter mod). |
| define (code) | Define | Code term from `user_defines.h`; keep English. |
| toolchain | Toolchain | Keep English. |
| hardware | Hardware | Same in German; die Hardware. |
| bench test | Bench-Test | Keep; optionally explain "Test ohne Propeller" on first use. |
| SD card | SD-Karte | |
| USB | USB | Keep. |
| signal health | Signalqualität | Page concept combining LQ and RSSI; see docs/info/signal-health.md. |

## Style rules

- **Register:** informal "du" throughout — no "Sie", no forced formality.
 Use the imperative for instructions ("Öffne den Configurator…"), not the infinitive or "man".
- **UI labels stay exactly in English:** labels and options of the ExpressLRS
  Configurator, the Lua script, the device Web UI and Betaflight/INAV
  Configurator are quoted verbatim (e.g. `Target`, `Binding Phrase`, `Packet
  Rate`). Optionally add a German gloss in parentheses on first use per page,
  e.g. "wähle **Target** (Ziel) aus".
- **Brand, product and protocol names stay English:** ExpressLRS, Betaflight,
  INAV, ArduPilot, OpenTX, EdgeTX, CRSF, UART, SPI, PWM, TX, RX, FC, and all
  vendor/model names (BetaFPV, Happymodel, RadioMaster, …). Do not translate or
  hyphenate them.
- **Acronyms stay as in English** (UART, CRSF, LQ, RSSI, BNF, OSD); the German
  text may keep the English expansion on first use if helpful.
- **German compound rules apply:** write compounds as one word or hyphenated
  ("Firmware-Version", "Telemetrie-Bandbreite", "Empfänger-Verdrahtung");
  never mix English and German into a space-separated compound
  ("Firmware option" ✗ → "Firmware-Optionen" ✓). Nouns keep German
  capitalization; loanwords take the gender usual in the scene (das Firmware,
  das Update, das Binding, der Sender, der Empfänger).
- **Numbers/units:** German decimal comma only in prose; keep "2.4GHz",
  "900MHz" and version strings exactly as written.
- **Keep it short in nav and headings:** menu labels were translated concisely
  in `i18n/de/nav.toml`; headings may be slightly longer but avoid padding.
