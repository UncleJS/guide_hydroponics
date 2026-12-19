# Guide 13 — Automation
## Optional Monitoring for Six Unpowered Totes: Alerts, a Battery Sensor Node, and a Dashboard

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Numbers in this guide follow [Design Constants](../design-constants.md). The zone map is in [zones.md](../../zones.md).

---

## Table of Contents

- [1. What Monitoring Can and Cannot Do](#1-what-monitoring-can-and-cannot-do)
  - [No Safety Interlock](#no-safety-interlock)
  - [What Is Worth Measuring](#what-is-worth-measuring)
- [2. Tier Overview](#2-tier-overview)
- [3. Tier 0 — Manual Baseline](#3-tier-0--manual-baseline)
- [4. Tier 1 — WiFi or Zigbee Temperature Alert](#4-tier-1--wifi-or-zigbee-temperature-alert)
  - [Choosing a Sensor](#choosing-a-sensor)
  - [Placing the Probe](#placing-the-probe)
  - [Setting the 77°F Alert](#setting-the-77f-alert)
  - [Tier 1 BOM](#tier-1-bom)
- [5. Tier 2 — Battery ESP32 Node](#5-tier-2--battery-esp32-node)
  - [What the Node Reads](#what-the-node-reads)
  - [Board and Power](#board-and-power)
  - [Level Sensing Options](#level-sensing-options)
  - [Wiring](#wiring)
  - [Firmware](#firmware)
  - [Deep Sleep and Battery Life](#deep-sleep-and-battery-life)
  - [Mounting on the Totes](#mounting-on-the-totes)
  - [Commissioning](#commissioning)
  - [Tier 2 BOM](#tier-2-bom)
- [6. Tier 3 — Home Assistant Dashboard](#6-tier-3--home-assistant-dashboard)
  - [Server](#server)
  - [Dashboard Cards](#dashboard-cards)
  - [Alert Automations](#alert-automations)
  - [Tier 3 BOM](#tier-3-bom)
- [7. Cost by Tier](#7-cost-by-tier)
- [8. Troubleshooting the Monitor](#8-troubleshooting-the-monitor)
- [9. Quick Reference](#9-quick-reference)

---

## 1. What Monitoring Can and Cannot Do

Kratky is the one system in these guides that needs **nothing powered**. Everything here is optional. A grower who does the daily lift-and-look and check-port routine in [Guide 08](08-system-maintenance.md#2-daily-routine) needs none of it.

### No Safety Interlock

The NFT, Ebb and Flow, and Dutch bucket guides all describe a hardware cutoff, because a stuck pump or valve can flood a tray or dry out bare roots in minutes. **Kratky has no pump, heater, valve or timer, so there is nothing to switch off and no safety interlock.** Every device in this guide only **reads and alerts**. None of them controls anything.

If a sensor fails, the totes keep growing. The worst a dead monitor can do is stay silent, so the daily manual check stays in place at every tier.

| System | Powered parts | Interlock needed |
|--------|---------------|------------------|
| NFT | Pumps, 24 hours | Yes |
| Ebb and Flow | Pump on a timer | Yes, stuck-ON cutoff |
| Dutch bucket | Pump on a timer | Yes |
| **Kratky** | **None** | **No** |

### What Is Worth Measuring

| Reading | Why | Worth automating? |
|---------|-----|-------------------|
| **Solution temperature** | The main Kratky risk. Above the 77°F (25°C) action line, oxygen falls and root rot rises ([Guide 10](10-climate-management.md#2-heat-the-main-risk)) | **Yes.** The one reading that changes while you are away |
| **Level at the one-third line** | The fruiting top-up trigger ([Guide 08](08-system-maintenance.md#4-top-up-procedure)) | Useful for the fruiting totes, where the level is hidden |
| Air temperature in the shade | Early warning before a heat wave | Nice to have |
| EC and pH | Drift slowly in Kratky; a weekly pen reading is enough | **No.** Submerged pH probes drift, foul and need weekly calibration. Not worth it in a still tote |
| Dissolved oxygen | Follows temperature | No; temperature is the proxy |

[↑ Back to TOC](#table-of-contents)

---

## 2. Tier Overview

```mermaid
flowchart LR
    T0["Tier 0<br/>Manual baseline<br/>$0"] --> T1["Tier 1<br/>WiFi or Zigbee probe<br/>77°F (25°C) alert"]
    T1 --> T2["Tier 2<br/>Battery ESP32 node<br/>2 probes and 2 floats"]
    T2 --> T3["Tier 3<br/>Home Assistant<br/>dashboard and alerts"]
```

| Tier | What you get | Skill | Time | Cost |
|------|--------------|-------|------|------|
| 0 | Thermometer and logbook | None | Minutes a day | $0 (R0) beyond the build |
| 1 | Phone alert when one tote passes 77°F (25°C); air logging in the shade | None | 30 minutes | $60 (R1,080) |
| 2 | Two tote temperatures, two top-up-due floats, battery voltage, every 15 minutes | Basic soldering, flashing firmware | 3–5 hours | $63 (R1,134) |
| 3 | Dashboard, history graphs, all alerts in one place | Moderate; networking | 2–4 hours | $83 (R1,494) |

Tier 2 needs Tier 3 (or another Home Assistant server you already run) to send alerts. Tier 1 works alone.

[↑ Back to TOC](#table-of-contents)

---

## 3. Tier 0 — Manual Baseline

The routine every tier keeps:

| When | Check | Tool |
|------|-------|------|
| Daily, afternoon in summer | Solution temperature in the sunniest greens tote (G2) and one fruiting tote | Thermometer or probe through a site or the check port |
| Daily | Greens: lift-and-look. Fruiting: dowel through the check port | Your eyes, the level dowel |
| Weekly | EC and pH in every tote | Pens |
| Each reading | Date (yyyy-MM-dd), time (HH:mm), tote, value | Logbook ([Guide 08](08-system-maintenance.md#12-the-logbook)) |

The afternoon reading (15:00–17:00) is the one that matters; that is when the totes are warmest.

[↑ Back to TOC](#table-of-contents)

---

## 4. Tier 1 — WiFi or Zigbee Temperature Alert

### Choosing a Sensor

The alert has to reach your phone when you are **away from home**, so the sensor needs its own route to the internet.

| Option | Radio | Remote alerts | Notes |
|--------|-------|---------------|-------|
| **WiFi thermometer with a waterproof external probe** | WiFi | Yes, through its app | The simplest solution alert. Battery-powered; the probe cable runs into the tote |
| **Govee H5179** | WiFi | Yes, through the Govee app | An **air** thermometer and hygrometer, no probe. Hang it in the shade under the cloth as an early warning |
| Zigbee sensor with an external waterproof probe | Zigbee | Only through Home Assistant and a Zigbee coordinator stick | Good if you build Tier 3 anyway |
| Govee H5075 and other **BLE-only** models | Bluetooth | **Only with a Govee WiFi hub** | Without the hub, alerts reach your phone only within Bluetooth range. Do not rely on one as the alert device |

Recommended: a **WiFi probe thermometer** in the solution, plus the **Govee H5179** for air in the shade. If you plan to run Home Assistant, a **Zigbee probe sensor** is cheaper per tote and logs to the same dashboard.

### Placing the Probe

| Tote | Where |
|------|-------|
| **G2**, middle of the south row | Through a capped empty site, or along the lid edge with the cable taped flat. The probe tip hangs mid-depth in the solution, about 4 in (10 cm) down at a full fill |
| **F1**, tomato | Through the capped **check port**, cable out under the cap, cap taped so no light or mosquito gets in |

G2 is the warmest greens tote: full sun on the south side, no fruiting plant shading it. If G2 is under 77°F (25°C), the others usually are too. If G2 passes it, check every tote by hand.

Keep the transmitter body out of the sun, under the stand or in the shade of the tote, and off the ground. Any cable hole is sealed with foil tape.

### Setting the 77°F Alert

| Sensor | Alert |
|--------|-------|
| Solution probe | High alert at **77°F (25°C)**. Optional low alert at 40°F (4°C) in spring and fall |
| Air (H5179, in the shade) | High alert at **90°F (32°C)**. This is a warning that the totes will climb over the next day or two, not the action line |

When the solution alert fires, work through the cooling steps in [Guide 10](10-climate-management.md#cooling-measures-in-order): shade cloth and skirts on, foam wrap checked, top-ups with cool water if a top-up is due.

### Tier 1 BOM

| Item | Price |
|------|-------|
| WiFi thermometer with a waterproof external probe | $30 (R540) |
| Govee H5179 WiFi thermo-hygrometer (not the BLE-only H5075) | $25 (R450) |
| AA or AAA batteries, spare set | $5 (R90) |
| **Tier 1 total** | **$60 (R1,080)** |

Zigbee instead: a Zigbee sensor with an external probe is about $15 (R270) each, plus a USB Zigbee coordinator stick at about $30 (R540) on the Tier 3 server.

[↑ Back to TOC](#table-of-contents)

---

## 5. Tier 2 — Battery ESP32 Node

One small node on the stand reads two totes and reports every 15 minutes. It runs on a lithium cell topped up by a small USB solar panel, so there is still **no mains power at the totes**. The firmware is [`firmware/kratky-monitor.yaml`](../../firmware/kratky-monitor.yaml), for ESPHome.

### What the Node Reads

| Input | Sensor | Tote | Meaning |
|-------|--------|------|---------|
| Solution temperature | DS18B20 waterproof probe | G2 | Warmest greens tote |
| Solution temperature | DS18B20 waterproof probe | F1 | Tomato, through the check port |
| Level | Float switch at the one-third line | G2 | "Top-up due" for the greens rotation |
| Level | Float switch at the one-third line | F1 | "Top-up due" for the fruiting tote |
| Battery | On-board voltage divider | — | Low-battery alert |

### Board and Power

| Part | Choice | Why |
|------|--------|-----|
| Board | **LOLIN D32** or a similar ESP32 board with a LiPo charger and low sleep current | A plain ESP32 DevKit draws several mA while asleep through its USB chip and regulator. That empties a small cell in days |
| Cell | 3.7 V LiPo, about 2,000 mAh, with the board's JST connector | Plugs straight into the board's charger |
| Charging | 5–6 V, 1–2 W USB solar panel into the board's USB port | Keeps the cell topped up through the season |
| Box | IP65 box with PG7 cable glands | Rain and sprinkler proof |

Store the cell indoors over winter, part charged. Do not leave a lithium cell in a box in full sun above about 113°F (45°C); mount the box on the north side of the stand, in the shade of a tote.

### Level Sensing Options

| Sensor | Works in a Kratky tote? | Notes |
|--------|-------------------------|-------|
| **Float switch** at the one-third line | **Yes, recommended** | Simple, low power, reads only "above" or "at or below" the line. That is all the top-up rule needs |
| JSN-SR04T ultrasonic | **Only on a riser** | Its **blind zone is about 25 cm (10 in)**: anything closer than that reads wrong. A greens lid is only about 3½ in (9 cm) above the full line, a fruiting lid about 5½ in (14 cm). The head must sit **at least 25 cm (10 in) above the full line**, on a bracket on the stand or shade frame, looking down through a sleeved lid hole. It also needs 5 V and more current, and the lid hole needs a light-proof, mosquito-proof sleeve |
| Pressure sensor | Possible, advanced | A sealed tube from the tote floor to a small differential pressure sensor reads depth with no blind zone. Submersible 4–20 mA level transmitters need 12–24 V and are a poor fit for a battery node |
| Capacitive strips on the tote wall | Poor | The foam wrap and thick wall make them unreliable |

The firmware uses **float switches**. Wire each so its contact is **closed while the float is up** (water above the one-third line). Then a low level, a cut wire and an unplugged connector all read the same way: **"top-up due"**. A fault sends you to look at the tote, never to silence.

### Wiring

```mermaid
flowchart LR
    BAT["LiPo cell<br/>3.7 V, about 2,000 mAh"] --> D32["LOLIN D32<br/>ESP32 with charger"]
    SOL["USB solar panel<br/>5–6 V, 1–2 W"] --> D32
    D32 -- "3.3 V, GND,<br/>GPIO27 data" --> T1["DS18B20, G2"]
    D32 -- "GPIO27 data" --> T2["DS18B20, F1"]
    R["4.7 kΩ pull-up<br/>GPIO27 to 3.3 V"] --- D32
    D32 -- "GPIO32, GND" --> F1F["Float, G2<br/>one-third line"]
    D32 -- "GPIO33, GND" --> F2F["Float, F1<br/>one-third line"]
    D32 -. "GPIO35, on board" .-> V["Battery divider"]
```

| Pin | Connects to | Notes |
|-----|-------------|-------|
| GPIO27 | Both DS18B20 data wires (yellow) | One shared 1-Wire bus; one 4.7 kΩ resistor to 3.3 V |
| 3.3 V | Both DS18B20 red wires; the resistor | |
| GND | Both DS18B20 black wires; one wire of each float | |
| GPIO32 | Other wire of the G2 float | Internal pull-up in firmware |
| GPIO33 | Other wire of the F1 float | Internal pull-up in firmware |
| GPIO35 | On-board battery divider | No wiring needed on the LOLIN D32 |

All pins avoid the ESP32 strapping pins (0, 2, 5, 12, 15) and the flash pins (6–11). Everything is 3.3 V; nothing in the box carries mains.

### Firmware

The full file is [`firmware/kratky-monitor.yaml`](../../firmware/kratky-monitor.yaml). The key parts, in current ESPHome syntax:

```yaml
esp32:
  board: lolin_d32
  framework:
    type: esp-idf

api:
  encryption:
    key: !secret api_key
  reboot_timeout: 0s

ota:
  - platform: esphome
    encryption: {}

wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
  fast_connect: true
  reboot_timeout: 0s

deep_sleep:
  id: sleeper
  run_duration: 40s
  sleep_duration: 15min

one_wire:
  - platform: gpio
    pin: GPIO27

sensor:
  - platform: dallas_temp
    id: g2_temp
    name: "G2 solution temperature"
    index: 0
    update_interval: never
```

| Setting | Why |
|---------|-----|
| `reboot_timeout: 0s` on `api` and `wifi` | The node never reboots just because Home Assistant or the router is away |
| `!secret` | `secrets.yaml`, kept out of git, holds `wifi_ssid`, `wifi_password` and `api_key` (32-byte base64) |
| `encryption: {}` under `ota` | Firmware uploads over WiFi are authenticated and encrypted with the same `api_key`. Without it, anyone on your WiFi could upload firmware while the node is awake. ESPHome recommends this over an OTA password, which wastes flash and RAM |
| Probe fault | A template sensor that turns ON when either DS18B20 gives no reading (NaN) on a wake |
| WiFi signal | Read once per wake, after WiFi connects |
| `update_interval: never` | Each sensor is read once per wake, by `on_boot`, then the node sleeps |
| `deep_sleep` | 15 minutes asleep, at most 40 seconds awake |
| `input_boolean.kratky_ota_mode` | A Home Assistant toggle that keeps the node awake for an update |

Flashing uses the ESPHome container or the ESPHome add-on in Home Assistant. The first flash is over USB; later updates go over WiFi while OTA mode is on.

### Deep Sleep and Battery Life

| State | Current, about | Time per cycle |
|-------|----------------|----------------|
| Awake: WiFi connect, read, send | 120 mA | 8 seconds |
| Deep sleep | 0.15 mA | 15 minutes |

That is about 29 mAh a day. A 2,000 mAh cell lasts **about 7–8 weeks with no sun at all**. With the panel in sun for a few hours a day, the cell stays full all season. Watch the battery reading: below about 3.5 V, check the panel.

To update the firmware:

1. In Home Assistant, switch **Kratky OTA mode** (`input_boolean.kratky_ota_mode`) ON.
2. Wait for the next wake, up to 15 minutes. The node stays awake.
3. Upload the new firmware.
4. Switch OTA mode OFF. The node goes back to sleep after its next wake.

### Mounting on the Totes

| Part | Where | How |
|------|-------|-----|
| Box | North side of the stand, in tote shade | Screwed to the stand rail, glands facing down |
| Solar panel | On the shade frame's south rail, above the cloth | Tilted south (SA: north) at about 40° |
| G2 probe | Tip mid-depth in G2 | Through a sealed corner hole or along the lid edge, foil-taped |
| F1 probe | Tip mid-depth in F1 | Through the check port, cable under the cap |
| G2 float | Clipped to a short PVC or acrylic rod standing on the tote floor | Switch point at the **one-third line**, about 3 in (7.5 cm) |
| F1 float | Same, through the check port | Switch point at about 3¼ in (8 cm) |

Never drill the tote wall below the water line for a side-mount float. A wall hole is a leak and a light leak. Floats hang from above.

### Commissioning

1. Flash the firmware over USB. Watch the log: both probes should be listed with their 1-Wire addresses.
2. Copy each address into the YAML as `address:` in place of `index:`, so G2 and F1 can never swap. Flash again.
3. Put both probes in one cup of water with a reference thermometer. They should agree within about 1°F (0.5°C).
4. Lower each float by hand: "top-up due" should turn ON. Raise it: OFF. Unplug a float: ON.
5. Check the battery reading against a multimeter.
6. Mount everything. Check one full wake in the Home Assistant log, then leave it.

### Tier 2 BOM

| Item | Price |
|------|-------|
| LOLIN D32 or similar ESP32 board with LiPo charger | $10 (R180) |
| DS18B20 waterproof probes, ×2 | $6 (R108) |
| Float switches, vertical, ×2 | $8 (R144) |
| 3.7 V LiPo cell, about 2,000 mAh, with JST lead | $10 (R180) |
| USB solar panel, 5–6 V, 1–2 W | $12 (R216) |
| Resistors, 4.7 kΩ | $2 (R36) |
| Dupont wires | $3 (R54) |
| Proto board | $3 (R54) |
| IP65 box | $6 (R108) |
| PG7 cable glands | $3 (R54) |
| **Tier 2 total** | **$63 (R1,134)** |

[↑ Back to TOC](#table-of-contents)

---

## 6. Tier 3 — Home Assistant Dashboard

### Server

Home Assistant runs **indoors**, on mains power, not at the totes.

| Option | Notes |
|--------|-------|
| **Raspberry Pi 4 (4 GB)** | Draws about 3–4 W, about 30 kWh a year, roughly $5 (R90) of power. The only mains load in the whole Kratky build, and it is optional |
| An existing home server | Run Home Assistant in a rootless Podman container; no extra hardware |

Use a high-endurance microSD card, or boot from a USB SSD. Keep a backup of the configuration.

### Dashboard Cards

| Card | Shows |
|------|-------|
| Gauge, G2 temperature | Green below 72°F (22°C), amber 72–77°F (22–25°C), red at 77°F (25°C) and above |
| Gauge, F1 temperature | Same bands |
| History graph, both probes and air | Seven days; shows the afternoon peak and whether the shade is working |
| Entities, G2 and F1 top-up due | OFF or ON |
| Entity, battery voltage | Low below 3.5 V |
| Entity, last update | Time of the last wake, HH:mm |

### Alert Automations

Home Assistant shows temperatures in the unit system you set. With US units the threshold below is 77; with metric units use 25. The entity IDs follow from the ESPHome names in the firmware.

**Solution at the action line:**

```yaml
alias: Kratky solution at 77F
triggers:
  - trigger: numeric_state
    entity_id:
      - sensor.kratky_monitor_g2_solution_temperature
      - sensor.kratky_monitor_f1_solution_temperature
    above: 77
    for: "00:30:00"
actions:
  - action: notify.notify
    data:
      title: Kratky heat
      message: >
        {{ trigger.to_state.name }} is {{ trigger.to_state.state }}°F.
        Shade and skirts on; check every tote.
```

**Top-up due:**

```yaml
alias: Kratky top-up due
triggers:
  - trigger: state
    entity_id:
      - binary_sensor.kratky_monitor_g2_top_up_due
      - binary_sensor.kratky_monitor_f1_top_up_due
    to: "on"
    for: "01:00:00"
actions:
  - action: notify.notify
    data:
      title: Kratky top-up
      message: >
        {{ trigger.to_state.name }}. Top up to no more than the half line,
        at half the fill EC.
```

**Node silent, probe fault or battery low:**

Either probe counts. The template is true if a probe entity is missing, reads `unknown` or `unavailable`, or has not reported for an hour.

```yaml
alias: Kratky monitor silent, probe fault or low
triggers:
  - trigger: template
    value_template: >
      {% set ids = ['sensor.kratky_monitor_g2_solution_temperature',
                    'sensor.kratky_monitor_f1_solution_temperature'] %}
      {% set probes = expand(ids) %}
      {{ probes | count < 2
         or probes | selectattr('state', 'in', ['unknown', 'unavailable'])
                   | list | count > 0
         or probes | map(attribute='last_reported') | min
              < now() - timedelta(hours=1) }}
    for: "00:20:00"
  - trigger: state
    entity_id: binary_sensor.kratky_monitor_probe_fault
    to: "on"
  - trigger: numeric_state
    entity_id: sensor.kratky_monitor_battery
    below: 3.5
    for: "02:00:00"
actions:
  - action: notify.notify
    data:
      title: Kratky monitor
      message: >
        A probe is silent or faulty, or the battery is low.
        Check the node, both probes and the panel.
```

| Alert | Fires when | You do |
|-------|-----------|--------|
| Heat | G2 or F1 above 77°F (25°C) for 30 minutes | Cooling steps in [Guide 10](10-climate-management.md#cooling-measures-in-order) |
| Top-up due | A float at or below the one-third line for 1 hour, or a float fault | Top up to no more than the ½ line at half the fill EC ([Guide 08](08-system-maintenance.md#4-top-up-procedure)). Never back to the first-fill line |
| Silent or probe fault | Either probe has not reported for 1 hour, or reads unknown or unavailable for 20 minutes, or the node flags a probe fault | Check the node, panel, WiFi and both probe cables. Go back to manual checks meanwhile |
| Low battery | Below 3.5 V for 2 hours | Clean or re-aim the panel; charge the cell indoors |

Alerts change nothing in the totes. You still do the work by hand.

### Tier 3 BOM

| Item | Price |
|------|-------|
| Raspberry Pi 4 (4 GB) | $55 (R990) |
| microSD card, 32 GB, high endurance | $12 (R216) |
| USB-C power supply | $8 (R144) |
| Case | $8 (R144) |
| **Tier 3 total** | **$83 (R1,494)** |

Skip all of it if you already run Home Assistant.

[↑ Back to TOC](#table-of-contents)

---

## 7. Cost by Tier

| Tier | Adds | Tier cost | Cumulative |
|------|------|-----------|------------|
| 0 | Thermometer and logbook | $0 (R0) | $0 (R0) |
| 1 | WiFi probe, H5179, batteries | $60 (R1,080) | $60 (R1,080) |
| 2 | Battery ESP32 node | $63 (R1,134) | $123 (R2,214) |
| 3 | Home Assistant server | $83 (R1,494) | **$206 (R3,708)** |

Common paths:

| Path | Cost |
|------|------|
| Tier 1 only, phone alerts | $60 (R1,080) |
| Tier 2 and Tier 3, skipping Tier 1 | $146 (R2,628) |
| Tier 2 with an existing Home Assistant | $63 (R1,134) |
| Everything | $206 (R3,708) |

None of this is in the build totals in [Guide 12](12-budget-and-sourcing.md). Against a full Standard build of $944 (R16,992), Tier 1 adds about 6%.

[↑ Back to TOC](#table-of-contents)

---

## 8. Troubleshooting the Monitor

| Problem | Likely cause | Fix |
|---------|--------------|-----|
| Probe reads −127°C (−197°F) or nothing, or Probe fault is ON | Missing pull-up, broken wire, wet joint | Check the 4.7 kΩ resistor and every joint; reseal |
| G2 and F1 readings swapped | Probes found by index | Set each `address:` from the log |
| Probe reads several degrees high in the afternoon | Probe tip in the warm top layer, or cable sitting in sun | Lower the tip to mid-depth; shade the cable |
| "Top-up due" ON with plenty of water | Float stuck, wired the wrong way, or unplugged | Free the float; check it closes when up |
| "Top-up due" never ON | Float set too low, or wired the other way | Set the switch point at the one-third line; re-test by hand |
| Node silent | Flat cell, WiFi out of range, or stuck awake | Check the battery; move the router or add an access point; check OTA mode is OFF |
| Battery falls every day | Panel shaded or dirty; a DevKit board instead of a low-power board | Re-aim or clean the panel; use a low-sleep-current board |
| WiFi thermometer alert late | Cloud app polling delay | Normal; the heat alert has a 30-minute margin built in |
| Govee alerts only at home | It is a BLE-only model | Add the Govee WiFi hub, or use an H5179 |

When in doubt, trust a handheld thermometer and the dowel over the monitor.

[↑ Back to TOC](#table-of-contents)

---

## 9. Quick Reference

| Item | Value |
|------|-------|
| Interlock | **None needed.** Nothing in Kratky is powered |
| Main alert | Solution at **77°F (25°C)** for 30 minutes |
| Early warning | Shaded air at 90°F (32°C) |
| Probe spots | G2 (warmest greens) and F1 (through the check port) |
| Level sensor | Float at the one-third line: greens about 3 in (7.5 cm), fruiting about 3¼ in (8 cm) |
| JSN-SR04T | Blind zone about 25 cm (10 in); head at least 25 cm above full, on a riser, or use a float |
| Wake interval | 15 minutes; at most 40 seconds awake |
| Battery | About 7–8 weeks on 2,000 mAh with no sun; low alert at 3.5 V |
| Firmware | [`firmware/kratky-monitor.yaml`](../../firmware/kratky-monitor.yaml) |
| Tier costs | Tier 1 $60 (R1,080); Tier 2 $63 (R1,134); Tier 3 $83 (R1,494); all $206 (R3,708) |
| Manual check | Daily, at every tier |

---


> **Previous:** [Guide 12 — Budget and Sourcing](12-budget-and-sourcing.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Comparison Guide 01 — Nutrient Management](../compare/01-nutrients.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
