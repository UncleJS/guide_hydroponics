# Guide 13 — Budget-Friendly Automation and Data Logging

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)


Manual monitoring — the 10-minute daily walk-and-check — works. But it has hard limits: you can't check the system at 03:00 when a frost arrives, you can't spot the moment EC drifts past a threshold while you're at work, and you'll never notice the slow creep of reservoir temperature that precedes a Pythium outbreak unless you happen to check at the right time.

Automation and continuous data logging move you from "the plants look stressed" to "the greens tank hit 77°F (25°C) at 14:00, and the CH4 tank did not." This NFT system has two reservoirs, two EC targets, and two pumps. Both pumps run 24 hours. This guide keeps the same ladder, from a low-cost WiFi thermometer up to a full sensor network. Prices below are US dollars with rand in brackets at $1 = R18, frozen 2026-10-03.

---

## Table of Contents

- [1. Why Automate?](#1-why-automate)
  - [1.1 The Problem with Manual-Only Monitoring](#11-the-problem-with-manual-only-monitoring)
  - [1.2 What Data Logging Gives You](#12-what-data-logging-gives-you)
  - [1.3 What Automation Gives You Beyond Logging](#13-what-automation-gives-you-beyond-logging)
- [2. Automation Tiers Overview](#2-automation-tiers-overview)
- [3. Tier 0 — Manual Baseline](#3-tier-0--manual-baseline)
- [4. Tier 1 — Off-the-Shelf Smart Devices](#4-tier-1--off-the-shelf-smart-devices)
  - [Cost: $65–$90 | Skill: None | Time: 15 minutes to set up](#cost-6590--skill-none--time-15-minutes-to-set-up)
  - [4.1 WiFi Temperature and Humidity Logger](#41-wifi-temperature-and-humidity-logger)
  - [4.2 WiFi Smart Plug with Energy Monitoring](#42-wifi-smart-plug-with-energy-monitoring)
  - [4.3 WiFi Camera (Optional)](#43-wifi-camera-optional)
  - [4.4 Tier 1 Summary](#44-tier-1-summary)
- [5. Tier 2 — ESP32 Sensor Node](#5-tier-2--esp32-sensor-node)
  - [Cost: $112 | Skill: Basic soldering, firmware flashing | Time: 3–5 hours](#cost-112--skill-basic-soldering-firmware-flashing--time-35-hours)
  - [5.1 Why ESP32 Over Arduino or Raspberry Pi?](#51-why-esp32-over-arduino-or-raspberry-pi)
  - [5.2 What Can a Single ESP32 Node Measure?](#52-what-can-a-single-esp32-node-measure)
  - [5.3 Recommended Starter Sensor Suite](#53-recommended-starter-sensor-suite)
  - [5.4 Flow Confirmation — The #1 NFT-Specific Sensor](#54-flow-confirmation--the-1-nft-specific-sensor)
  - [5.5 What This Node Can Do](#55-what-this-node-can-do)
- [6. Tier 3 — Multi-Sensor Network + Dashboard](#6-tier-3--multi-sensor-network--dashboard)
  - [Cost: $184 | Skill: Moderate wiring, networking | Time: 6–10 hours](#cost-184--skill-moderate-wiring-networking--time-610-hours)
  - [6.1 Additional Sensors (Beyond Tier 2)](#61-additional-sensors-beyond-tier-2)
  - [6.2 pH and EC Probes — Important Notes](#62-ph-and-ec-probes--important-notes)
  - [6.3 Dashboard — Grafana + InfluxDB](#63-dashboard--grafana--influxdb)
- [7. Tier 4 — Automated Control](#7-tier-4--automated-control)
  - [Cost: $79 | Skill: Intermediate electronics, basic plumbing | Time: 10–16 hours](#cost-79--skill-intermediate-electronics-basic-plumbing--time-1016-hours)
  - [7.1 What Can Be Automated?](#71-what-can-be-automated)
  - [7.2 Automated pH Dosing — Detailed Design](#72-automated-ph-dosing--detailed-design)
  - [7.3 Automated EC Dosing — Detailed Design](#73-automated-ec-dosing--detailed-design)
  - [7.4 Safety Interlocks (Critical)](#74-safety-interlocks-critical)
- [8. Sensor Reference — What to Measure and Why](#8-sensor-reference--what-to-measure-and-why)
  - [8.1 Complete Sensor Matrix](#81-complete-sensor-matrix)
  - [8.2 Sensor Selection Tips](#82-sensor-selection-tips)
- [9. ESP32 Hardware Guide](#9-esp32-hardware-guide)
  - [9.1 Which ESP32 Board?](#91-which-esp32-board)
  - [9.2 ESP32 Pin Layout for Sensor Node](#92-esp32-pin-layout-for-sensor-node)
  - [9.3 Power Supply](#93-power-supply)
- [10. Wiring Diagrams](#10-wiring-diagrams)
  - [10.1 Tier 2 — Basic Sensor Node](#101-tier-2--basic-sensor-node)
  - [10.2 Tier 4 — Adding the Dosing Module](#102-tier-4--adding-the-dosing-module)
- [11. Firmware and Software](#11-firmware-and-software)
  - [11.1 Firmware Options](#111-firmware-options)
  - [11.2 ESPHome — Recommended for Most Users](#112-esphome--recommended-for-most-users)
  - [11.3 Sending Data to InfluxDB](#113-sending-data-to-influxdb)
  - [11.4 Local-Only Option (No Cloud, No Internet)](#114-local-only-option-no-cloud-no-internet)
- [12. Data Storage and Dashboards](#12-data-storage-and-dashboards)
  - [12.1 Options Comparison](#121-options-comparison)
  - [12.2 Google Sheets — Simplest Auto-Logging](#122-google-sheets--simplest-auto-logging)
  - [12.3 InfluxDB + Grafana — The Power Combo](#123-influxdb--grafana--the-power-combo)
  - [12.4 Home Assistant — The Local Hub](#124-home-assistant--the-local-hub)
- [13. Alerts and Notifications](#13-alerts-and-notifications)
  - [13.1 Alert Priority Matrix](#131-alert-priority-matrix)
  - [13.2 Notification Channels](#132-notification-channels)
  - [13.3 Telegram Bot — Recommended Setup](#133-telegram-bot--recommended-setup)
- [14. Using Your Data — Pattern Recognition](#14-using-your-data--pattern-recognition)
  - [14.1 Temperature Patterns](#141-temperature-patterns)
  - [14.2 pH Patterns](#142-ph-patterns)
  - [14.3 EC Patterns](#143-ec-patterns)
  - [14.4 Correlation Analysis](#144-correlation-analysis)
  - [14.5 VPD — Vapor Pressure Deficit as a Derived Metric](#145-vpd--vapor-pressure-deficit-as-a-derived-metric)
- [15. Weatherproofing and Power](#15-weatherproofing-and-power)
  - [15.1 Enclosure for ESP32 and Wiring](#151-enclosure-for-esp32-and-wiring)
  - [15.2 Sensor Protection](#152-sensor-protection)
  - [15.3 Power Options](#153-power-options)
- [16. Automation BOM by Tier](#16-automation-bom-by-tier)
  - [Tier 1 — Off-the-Shelf ($65–$90)](#tier-1--off-the-shelf-6590)
  - [Tier 2 — ESP32 Sensor Node ($112, adds to Tier 1)](#tier-2--esp32-sensor-node-112-adds-to-tier-1)
  - [Tier 3 — Full Monitoring ($184, adds to Tier 2)](#tier-3--full-monitoring-184-adds-to-tier-2)
  - [Tier 4 — Automated Control ($79, adds to Tier 3)](#tier-4--automated-control-79-adds-to-tier-3)
  - [Combined Tier Totals](#combined-tier-totals)
- [17. Common Pitfalls](#17-common-pitfalls)
  - [Pitfall 1 — Skipping Calibration](#pitfall-1--skipping-calibration)
  - [Pitfall 2 — Alert Fatigue](#pitfall-2--alert-fatigue)
  - [Pitfall 3 — WiFi Reliability and the Silent Blackout](#pitfall-3--wifi-reliability-and-the-silent-blackout)
  - [Pitfall 4 — Analog Sensor Noise on ESP32](#pitfall-4--analog-sensor-noise-on-esp32)
  - [Pitfall 5 — Over-Engineering Too Early](#pitfall-5--over-engineering-too-early)
  - [Pitfall 6 — Corrosion](#pitfall-6--corrosion)
  - [Pitfall 7 — Sensor Reading Garbage](#pitfall-7--sensor-reading-garbage)
- [18. Upgrade Path — From Tier 1 to Tier 4](#18-upgrade-path--from-tier-1-to-tier-4)
- [Summary — What Each Tier Gives You](#summary--what-each-tier-gives-you)

## 1. Why Automate?

### 1.1 The Problem with Manual-Only Monitoring

Your system generates data 24 hours a day. With manual monitoring you capture two data points per day — a morning reading and maybe an evening check. That's 2 out of 1,440 minutes, or **0.14% observability**.

```mermaid
flowchart TD
    subgraph manual["WHAT MANUAL MONITORING SEES"]
        M1["📍 Morning check<br/>~08:00"]
        M2["📍 Evening check<br/>~18:00"]
        M1 -.->|"14 hours unobserved"| M2
    end

    subgraph actual["WHAT ACTUALLY HAPPENED — Greens tank temp"]
        T1["64°F 18°C<br/>00:00"]
        T2["68°F 20°C<br/>06:00"]
        T3["72°F 22°C<br/>10:00"]
        T4["77°F 25°C DANGER<br/>14:00"]
        T5["72°F 22°C<br/>18:00"]
        T6["64°F 18°C<br/>22:00"]
        T1 --> T2 --> T3 --> T4 --> T5 --> T6
    end

    M1 -. "missed spike" .-> T4
    M2 -. "missed spike" .-> T4

    style T4 fill:#ff4444,color:#fff,stroke:#cc0000
    style manual fill:#1a1a2e,stroke:#4a4a8a,color:#ccc
    style actual fill:#1a2e1a,stroke:#4a8a4a,color:#ccc
```

The dangerous **77°F (25°C)** spike at 14:00 in the greens tank was invisible to both manual checks.
Continuous logging would have caught it AND alerted you. The fruiting tank needs the same alert line.

### 1.2 What Data Logging Gives You

| Benefit | Example |
|---|---|
| **Early warning** | pH drifting 0.1/day → act before it reaches 7.0 |
| **Pattern recognition** | Reservoir always peaks at 14:00 → install shade before it matters |
| **Root cause analysis** | Wilting at 16:00? Check logs — the **CH4 fruiting tank** EC spiked to 3.2 at noon from evaporation (greens tank ceiling is 1.8) |
| **Season learning** | Compare July 2026 to July 2027 — was shade cloth timing better? |
| **Remote monitoring** | Check your system from work via phone dashboard |
| **Night-time coverage** | Frost at 04:00? Get an alert, deploy fleece or heater remotely |
| **Trend analysis** | Nutrient consumption rate increasing → plants are growing fast, good |

### 1.3 What Automation Gives You Beyond Logging

Logging tells you what happened. Automation takes action:

- **Either pump stops → alert.** Roots on that loop dry in 15–30 minutes in warm weather. The other loop keeps running.
- **Either tank above 77°F (25°C) → fan or chiller on that loop.** Do not switch the NFT pumps off to cool the system. Both run 24 hours.
- **pH outside 5.8–6.2 → dose that tank** (Tier 4)
- **EC below that tank's target → dose that tank.** Greens target is 0.8–1.8 mS/cm. CH4 tomato is 2.5–3.5 mS/cm. CH4 pepper is 2.0–3.0 mS/cm. One EC reading does not describe both tanks.
- **Frost forecast in April or October → heater or fleece.** Deep winter, 0–15°F (−18 to −9°C), is a drained system, not a heater left outside.


---


[↑ Back to TOC](#table-of-contents)

## 2. Automation Tiers Overview

```mermaid
flowchart LR
    T0["**Tier 0**<br/>Manual only<br/><br/>Cost: $0 (R0)<br/>─────────<br/>Manual pH/EC pen<br/>Manual temp check<br/>Paper logbook<br/><br/>Skill: None"]
    T1["**Tier 1**<br/>Off-the-shelf<br/>smart devices<br/><br/>Cost: $65–$90 (R1,170–R1,620)<br/>─────────<br/>2 power-monitoring plugs<br/>(one per pump)<br/>WiFi thermometer<br/>Phone alerts<br/><br/>Skill: None"]
    T2["**Tier 2**<br/>Single ESP32<br/>two-loop monitor<br/><br/>Adds: $112 (R2,016)<br/>Cumulative: $177–$202<br/>─────────<br/>2 clamp CTs (pump draw)<br/>2 return-flow floats<br/>2 tank temps<br/>2 tank levels<br/>Air temp + humidity<br/>WiFi data upload<br/><br/>Skill: Basic wiring,<br/>flash firmware"]
    T3["**Tier 3**<br/>Monitor + pH/EC<br/>+ dashboard<br/><br/>Adds: $184 (R3,312)<br/>Cumulative: $361–$386<br/>─────────<br/>All Tier 2 sensors<br/>+ pH probe per tank<br/>+ EC probe per tank<br/>Grafana dashboard<br/>Historical data<br/>Trend analysis<br/><br/>Skill: Moderate<br/>electronics, WiFi<br/>networking"]
    T4["**Tier 4**<br/>Automated<br/>dosing<br/><br/>Adds: $79 (R1,422)<br/>Cumulative: $440–$465<br/>─────────<br/>All Tier 3 +<br/>pH Down dosing per tank<br/>(nutrient dosers: future)<br/>Hard max-on, 5-min<br/>cooldown, 10/day cap<br/>Telegram alerts<br/>Pumps never switched<br/><br/>Skill: Intermediate<br/>electronics, plumbing<br/>for dosing lines"]

    T0 --> T1 --> T2 --> T3 --> T4
```

Each tier builds on the previous. You never have to skip ahead — start at Tier 1 and upgrade when you're ready. Tier 2–4 costs are what each tier adds; the cumulative line includes Tier 1 (the low figure skips the optional camera). Every price covers **both** loops: two pumps, two tanks.


---


[↑ Back to TOC](#table-of-contents)

## 3. Tier 0 — Manual Baseline

This is your current setup as documented in Guides 08 and 10. It works — but it requires discipline and physical presence.

**What you already have:**
- Handheld pH pen (calibrated monthly)
- Handheld EC pen (calibrated monthly)
- Aquarium thermometer (reservoir temp)
- Min/max thermometer (air temp)
- Paper logbook

**Limitations:**
- 2 readings per day at most
- No alerts — you discover problems on your next check
- No historical trends — paper logs are hard to analyze
- No remote access — you must be physically present


---


[↑ Back to TOC](#table-of-contents)

## 4. Tier 1 — Off-the-Shelf Smart Devices

### Cost: $65–$90 | Skill: None | Time: 15 minutes to set up

This is the easiest, fastest way to add 24/7 monitoring and alerts with zero technical skill. You buy consumer devices, download their app, and place them. Prices: $65–$90 (R1,170–R1,620) for two plugs, one WiFi thermometer, and an optional camera.

### 4.1 WiFi Temperature and Humidity Logger

**Recommended: Govee H5179 (WiFi)** (~$25 (R450))

The H5179 has its own WiFi radio, so it pushes alerts to your phone when you are away from home. The cheaper **Govee H5075 is Bluetooth (BLE) only**: it logs and alerts only while your phone is within Bluetooth range, and it needs a Govee WiFi gateway (hub) before it can send a remote alert. If you already own an H5075, add the hub or use it as a backup logger, not as the alert device.

Features (H5179):
- Logs temperature and humidity every few seconds
- Stores about 20 days of data locally; syncs to the phone app over WiFi
- Configurable high/low temperature and humidity alerts (push notification to phone)
- Accuracy: ±0.5°F (±0.3°C) temperature, ±3% RH
- Battery powered (AA), lasts 6–12 months
- Water resistant but NOT waterproof — keep under cover

**Placement:**

| Location | Mounting | Notes |
|---|---|---|
| Air temperature (ambient) | Shaded side of the frame, at plant height (~36 in / 90 cm) | Not in direct sun (reads high). Not against a reservoir (reads warm) |
| Near the reservoirs (optional second unit) | Outside the reservoir shade box | Box above 86°F (30°C) → a tank is likely above 77°F (25°C) |
| Reservoir **water** temperature | Use the aquarium thermometer at Tier 1 | Tier 2 adds a DS18B20 probe in each tank |

**Setting alerts:**
- High air alert: above 86°F (30°C). High water alert: above 77°F (25°C) in either tank. Action: 40% shade, ice in the hot tank. Do not turn the pumps off.
- Low air alert: below 37°F (3°C) → fleece if this is a shoulder frost (April 15 or October 20; SA: October 15 or April 20). If the forecast is 0–15°F (−18 to −9°C), the NFT loops should already be drained.
- High humidity alert: >85% RH → action: ventilate, check for Botrytis

### 4.2 WiFi Smart Plug with Energy Monitoring

**Recommended: Shelly Plug US** (~$20 (R360) each, **two plugs**: one per pump)

The greens pump is about 15 W (160–210 US gph). The fruiting pump is about 8 W (50–100 US gph). Both are supposed to draw power all day. A power-monitoring plug on each pump shows the draw and lets you alert when it falls to zero.

**Configure each plug this way:**
- **Power-on default: ON.** After a power cut, the plug must come back on by itself. A plug that stays off after an outage dries the channels in 15–30 minutes.
- **Automatic firmware updates: OFF.** An update reboots the plug and can reset settings. Update by hand while you are standing next to the system.
- **No schedule and no auto-off.** Both NFT pumps run 24 hours. Do not program a 15-minutes-on / 45-minutes-off cycle, and do not cut them off overnight. The Zone B light can still use a timer.
- Plug each smart plug into the GFCI outlet (120 V GFCI; SA: 230 V, 30 mA earth-leakage).

**What the plug can and cannot do:**
1. **Pump draw alert:** If either plug reads near 0 W while that pump should be running, you want an alert. In warm weather that loop dries in 15–30 minutes. **The alert itself is not device-local.** A "power dropped" notification comes from the Shelly cloud app or from Home Assistant, so it needs WiFi, internet (for the cloud app), and a working server. Treat it as a useful warning, not a guaranteed one.
2. **Power monitoring:** You can see each pump's real wattage. A slow drop over weeks is a clogging intake or a worn impeller.
3. **Remote control:** A phone switch is for a leak or a dead pump you are about to pull, not for heat. Turning a pump off stops the film. It does not safely "rest" warm roots. If you do stop a pump, hand-water that loop within 15–30 minutes.

**Other plugs:** The TP-Link Tapo P110 is the EU/UK model; the US version is the **Tapo P115**. Tapo and other app-based "if power drops, notify me" automations usually run in the vendor cloud, so they fail when the internet or the vendor service is down. Pick a plug whose power-on default you can set to ON.

### 4.3 WiFi Camera (Optional)

A cheap WiFi camera (~$20–$30 (R360–R540), e.g., Wyze Cam, TP-Link Tapo C100) pointed at the system gives you:
- Visual confirmation that water is flowing (you can see the drain return splashing)
- Time-lapse growth tracking
- Remote plant health check (zoom in on leaves)
- Night vision for nocturnal pest detection (slugs, caterpillars)

### 4.4 Tier 1 Summary

| Device | Cost | What it provides |
|---|---|---|
| Shelly Plug US × 2 (one per pump) | $40 (R720) | Draw on each pump; drop-to-zero alert through the app or Home Assistant. Both pumps stay on 24 hours |
| Govee H5179 WiFi thermometer/hygrometer | $25 (R450) | 24/7 air temp + RH logging, remote phone alerts |
| WiFi camera (optional) | $25 (R450) | Visual monitoring, time-lapse |
| **Tier 1 total** | **$65–$90 (R1,170–R1,620)** | Low figure without the camera |


---


[↑ Back to TOC](#table-of-contents)

## 5. Tier 2 — ESP32 Sensor Node

### Cost: $112 | Skill: Basic soldering, firmware flashing | Time: 3–5 hours

Tier 2 adds $112 (R2,016) to Tier 1, for a cumulative $177–$202 (R3,186–R3,636). It is one ESP32 node that watches **both loops**: two pumps, two return flows, two tanks. The ESP32 is a $5–$8 (R90–R144) microcontroller with built-in WiFi, plenty of GPIO pins, low power use, and a large open-source community. It's the best value platform for DIY monitoring.

The node runs the ready-made ESPHome config in [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml). Section 11.2 shows how to flash it.

> **Mains safety.** The NFT monitor **does not switch the pumps**. Pump power stays GFCI → pump (SA: 230 V, 30 mA earth-leakage → pump), with nothing in series that can fail open. Pump draw is read by a clamp-on current transformer (SCT-013-000) that sits **outside** the mains conductor. Never put an ACS712 module or a hobby relay board on mains inside the ESP32 box.

### 5.1 Why ESP32 Over Arduino or Raspberry Pi?

| Feature | Arduino Uno | ESP32 | Raspberry Pi 4 |
|---|---|---|---|
| Cost | $5–$25 (R90–R450) | $5–$8 (R90–R144) | $35–$75 (R630–R1,350) |
| WiFi built-in | ❌ | ✅ | ✅ |
| Bluetooth | ❌ | ✅ | ✅ |
| Analog inputs | 6 | Up to 18 | 0 (needs ADC) |
| Power consumption | ~50 mA | ~80 mA active, ~10 µA sleep | ~600 mA (always on) |
| Runs headless | ✅ | ✅ | ✅ (but overkill) |
| Ideal for sensors | ✅ | ✅ (best) | Overkill |
| Dashboard server | ❌ | Basic | ✅ (best) |
| OTA firmware update | ❌ | ✅ | ✅ |
| Outdoor suitability | Good | Best | Poor (SD card, heat) |

**Verdict:** ESP32 is the best fit for the sensor node (cheap, WiFi, low power, rugged). A Raspberry Pi is only worth it if you want to run a local dashboard server, and that is optional.

### 5.2 What Can a Single ESP32 Node Measure?

One ESP32 covers both loops. Everything below is in `nft-monitor.yaml`.

| Sensor | Measurement | Why it matters | Cost |
|---|---|---|---|
| DS18B20 (waterproof) × 2 | Solution temperature, one per tank | Pythium risk, dissolved-oxygen proxy | $6 (R108) |
| SHT31 (I2C) | Air temperature + humidity | Heat/frost alerts, disease risk | $5 (R90) |
| JSN-SR04T × 2 | Water level, one per tank | Low-level alert, usage tracking | $10 (R180) |
| SCT-013-000 clamp CT × 2 + 10x AC line splitter × 2 | Pump current, one per pump | Pump stopped / pump drawing less | $18 + $24 (R324 + R432) |
| Float switch × 2 in catch cups | Return flow, one per loop | **#1 NFT sensor** — proves solution is coming back | $8 + $4 (R144 + R72) |

### 5.3 Recommended Starter Sensor Suite

The starter suite is the Tier 2 BOM in Section 16: the parts above plus an ESP32 DevKit, the CT interface parts, resistors, wires, a proto board, an IP65 box with glands, and a USB 5 V supply. Total **$112 (R2,016)**. Build both loops from day one. One float on one return does not cover two pumps.

| # | Part | Job |
|---|---|---|
| 1 | Return-flow float × 2 | Greens return (CH1–CH3) and CH4 return. **CRITICAL** alert |
| 2 | Clamp CT × 2 | Each pump drawing power, or not |
| 3 | DS18B20 × 2 | Greens tank and CH4 tank temperature |
| 4 | JSN-SR04T × 2 | Greens tank and CH4 tank level |
| 5 | SHT31 | Air temperature and humidity on the I2C bus |

### 5.4 Flow Confirmation — The #1 NFT-Specific Sensor

A current sensor tells you a pump is **drawing power**. It does not prove solution is **moving**. An air lock, a kinked feed line, or a broken impeller can draw current and deliver nothing. This build has two loops, so it has **two return-flow sensors**: one on the greens return (CH1–CH3) and one on the fruiting return (CH4). In warm weather a dry film is a 15–30 minute problem. **"No return flow" is a CRITICAL alert.**

There are three ways to confirm flow:

---

**Option A — Float switch in a catch cup under each return (recommended, used in `nft-monitor.yaml`)**

Hang a small cup (a 16–32 oz / 0.5–1 L plastic tub) under the outlet where each loop's channels drain, so all of that loop's return water falls through it on the way back to the tank. Drill a **weep hole** of about ⅛ in (3 mm) in the bottom. While the pump runs, water arrives faster than the weep hole drains it, so the cup stays full and the float stays up. When flow stops, the cup empties through the weep hole within about a minute and the float drops.

- **Cost:** about $6 (R108) per loop (float $4 + cup $2)
- **Wiring:** float between the GPIO and GND; internal pull-up enabled
- **Fail-safe sense:** the float is **closed when the cup holds water** (flow OK, input LOW). No flow, a cut wire, or an unplugged connector all read **open** (input HIGH) = alarm. A broken sensor cannot report "OK".
- **Filter:** the alarm must persist 60 s before it fires, which rides through splashes and a pump restart
- **Limitation:** does not tell a pump failure from a blocked channel. Read it together with the pump current (Option C).

```mermaid
flowchart LR
    PUMP["Pump (in that loop's tank)"] -->|"solution"| CHANNELS["NFT channels<br/>greens CH1–CH3 or CH4"]
    CHANNELS -->|"return"| CUP["Catch cup<br/>with ⅛ in (3 mm) weep hole"]
    CUP -->|"overflow + weep"| RES["That loop's tank<br/>greens 20 US gal or CH4 10 US gal"]
    CUP --- FS["Float switch<br/>CLOSED = water in cup = flow OK<br/>OPEN = no flow or broken wire = CRITICAL"]
```

**Wiring to ESP32 (as in `nft-monitor.yaml`):**

| Float | ESP32 pin | Other leg |
|---|---|---|
| Greens return (CH1–CH3) | GPIO32 (internal pull-up) | GND |
| CH4 return | GPIO33 (internal pull-up) | GND |

**ESPHome excerpt — from [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml):**

```yaml
binary_sensor:
  # Return flow: float closed (LOW) when the catch cup holds water = OK.
  # HIGH (open) = no flow, cut wire or unplugged = CRITICAL.
  - platform: gpio
    id: greens_no_flow
    name: "Greens NO RETURN FLOW"
    device_class: problem
    pin:
      number: GPIO32
      mode:
        input: true
        pullup: true
    filters:
      - delayed_on: 60s
      - delayed_off: 5s
  # CH4 is the same block on GPIO33 (id: ch4_no_flow)
```

The config also publishes a one-line state per loop: `CRITICAL: pump stopped, no return flow` (no draw and no flow) or `CRITICAL: pump draws power but no return flow (blockage or leak)` (draw but no flow).

---

**Option B — Hall-effect flow sensor on the return pipe (YF-S201)**

A YF-S201 (or YF-B10 for ½ in pipe) counts magnetic pulses from a rotor in the flow path. It mounts inline on the return pipe.

- **Cost:** $6–$15 (R108–R270) per loop
- **Wiring:** one digital input. `nft-monitor.yaml` does not include it; GPIO23 is the free pin for one sensor.
- **Alert:** flow below about 0.5 US gpm (2 L/min) for 2 minutes. Both pumps run 24 hours, so a collapsed reading is a failure, not a scheduled off period.
- **Advantage over the float:** detects **partial blockage** (reduced flow), not only stoppage
- **Disadvantage:** you cut into the return pipe; the rotor can jam with algae or root debris after months

```yaml
sensor:
  - platform: pulse_counter
    pin:
      number: GPIO23
      mode:
        input: true
        pullup: true
    name: "Greens return flow"
    id: greens_flow_rate
    unit_of_measurement: "L/min"
    update_interval: 30s
    filters:
      # pulse_counter reports pulses/min; YF-S201 ≈ 450 pulses per liter
      - multiply: 0.00222
      - sliding_window_moving_average:
          window_size: 3
```

> **Calibration note:** the YF-S201 pulse factor varies with pressure and temperature. Run a known volume (for example 1.3 US gal, which is 5 L) into a bucket and count pulses. `pulses per liter = pulses counted / liters`, then set `multiply: 1 / (pulses per liter)`.

---

**Option C — SCT-013-000 clamp current transformer (no pipe cutting, no mains wiring)**

A clamp CT clips around **one** conductor and reports the current through it. It never touches the copper, so no mains enters the ESP32 box. These pumps draw very little, so the CT needs help to read them:

| Pump | 120 V draw | 230 V (SA) draw | `nft-monitor.yaml` "running" threshold |
|---|---|---|---|
| Greens, ~15 W | ≈ 0.125 A | ≈ 0.065 A | `greens_on_amps: "0.06"` (SA: `0.03`) |
| CH4, ~8 W | ≈ 0.067 A | ≈ 0.035 A | `ch4_on_amps: "0.03"` (SA: `0.015`) |

- **Cost:** $9 (R162) per CT, plus a $12 (R216) AC line splitter and about $3 (R54) of interface parts per pump
- **Use the 10x loop of an AC line splitter.** A line splitter is a short plug-in adapter with the hot conductor brought out as a loop (1x and 10x). Clamp the CT over the **10x** loop: the CT then sees ten times the pump current. Never clamp a whole two-wire cord: hot and neutral cancel and the CT reads zero.
- **Interface:** the SCT-013-000 is a current-output CT (100 A : 50 mA). Fit a **470 Ω burden resistor** across its two leads, and bias one lead at 1.65 V with a 10 kΩ / 10 kΩ divider from 3.3 V to GND plus a 10 µF capacitor. The other lead goes to the ADC pin (greens GPIO36, CH4 GPIO39). With 10 turns and 470 Ω, 0.10 A at the pump reads about 0.235 V RMS.
- **Calibrate:** read each pump with a clamp meter on the 1x loop, then edit the second point of `calibrate_linear` so the ESPHome reading matches.
- **Limitation:** confirms the pump is drawing power — does NOT confirm water is flowing (air lock not detected)
- **Best use:** together with the float (Option A). That pair tells "pump dead" from "pump fine, channel blocked".

---

**Which option to choose:**

| Scenario | Recommended |
|---|---|
| First build | Option A + Option C on both loops (what `nft-monitor.yaml` does) |
| Want to detect partial blockages | Add Option B on the greens return |
| Can't fit a catch cup | Option B in place of A, still with Option C |

---

### 5.5 What This Node Can Do

Once assembled and flashed, the node reads every sensor on its own schedule (current every 10 s, temperatures and levels every 60 s) and publishes to Home Assistant or your logger:

| Condition | Action |
|---|---|
| Either loop: no return flow for 60 s | **CRITICAL** alert. Check that pump and its channels now. Hand-water within 15–30 min if it can't be fixed |
| Either pump: draw below its threshold | **CRITICAL** alert (pump stopped) |
| Either tank above 77°F (25°C) | Alert. Shade that tank. Do not stop its pump |
| Either tank below 50°F (10°C) | Alert |
| Air below 37°F (3°C) | Frost alert. Deep winter means the loops are drained |
| Humidity above 85% | Alert (disease risk) |
| Either tank level below 30% | Alert (top up that tank) |

The node keeps reading without WiFi (`reboot_timeout: 0s`), but alerts need a path out: WiFi plus Home Assistant or the watchdog in Pitfall 3.


---


[↑ Back to TOC](#table-of-contents)

## 6. Tier 3 — Multi-Sensor Network + Dashboard

### Cost: $184 | Skill: Moderate wiring, networking | Time: 6–10 hours

Tier 3 adds $184 (R3,312) to Tier 2, for a cumulative $361–$386 (R6,498–R6,948), plus $55 (R990) if you buy a Raspberry Pi for a local dashboard. It adds a pH probe and an EC probe **in each tank**, read through one ADS1115 analog-to-digital converter on the I2C bus, and a dashboard for historical analysis. The pH/EC blocks are already in [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml); at Tier 2 they simply read nothing until the probes are fitted.

### 6.1 Additional Sensors (Beyond Tier 2)

| Sensor | Measurement | Cost | Notes |
|---|---|---|---|
| ADS1115 16-bit ADC (I2C, 0x48) | Reads all four probe boards | $5 (R90) | A0 pH greens, A1 EC greens, A2 pH CH4, A3 EC CH4. Cleaner than the ESP32's own ADC |
| DFRobot Gravity pH kit SEN0161-V2 × 2 | Solution pH, one per tank | $70 (R1,260) | Two-point calibration; probe lasts 12–18 months |
| DFRobot Gravity EC kit DFR0300 × 2 | Solution EC, one per tank | $90 (R1,620) | Two-point calibration; compensated to 25°C in firmware |
| pH 4.0 + 7.0 buffers, EC 1413 µS/cm solution | Calibration | $11 (R198) | Recalibrate on the schedule in 6.2 |
| Sensor cell × 2 (1¼ in / 32 mm PVC T-piece + grommets) | Holds the probes in the flow | $8 (R144) | One per loop |
| BH1750 light sensor (optional, not in BOM) | Lux / light intensity | $2–$4 (R36–R72) | Same I2C bus (0x23); not in `nft-monitor.yaml` |

### 6.2 pH and EC Probes — Important Notes

Inline pH and EC probes are the most valuable automation sensors but also the most maintenance-intensive.

**pH probe care:**
- Store the probe tip in KCl storage solution when not submerged (if removed from system)
- Calibrate every 2–4 weeks with pH 4.0 and 7.0 buffer solutions
- Probe lifespan: 12–18 months before drift becomes unacceptable
- Replacement probe: ~$15–$25 (R270–R450)
- Never let the probe dry out — the glass membrane must stay hydrated

**pH calibration (SEN0161-V2):** the board outputs a higher voltage for a lower pH. Typical readings are **pH 7.0 ≈ 1.50 V** and **pH 4.0 ≈ 2.03 V**. Put the probe in each buffer, read the voltage in the ESPHome log, and replace the two points:

```yaml
    filters:
      - calibrate_linear:
          - 1.50 -> 7.0   # your reading in pH 7 buffer
          - 2.03 -> 4.0   # your reading in pH 4 buffer
```

**EC temperature compensation:** EC rises about 2% per °C. The firmware reports the raw EC and an **EC25** value corrected to 25°C (77°F) with the tank's own DS18B20:

`EC25 = EC / (1 + 0.02 × (T − 25))`, with T in °C

Alarm and dose on EC25, never on raw EC. A greens tank at 1.4 mS/cm reads about 1.1 mS/cm raw at 59°F (15°C) and about 1.5 mS/cm at 82°F (28°C), with no change in nutrient.

**EC probe care:**
- Rinse with distilled water after calibration
- Calibrate every 4–8 weeks with 1413 µS/cm standard
- Probe lifespan: 2–3 years typically
- Less fragile than pH probes but still needs periodic attention

**Placement for inline monitoring:**

```mermaid
flowchart TD
    RES["Reservoir"]
    PUMP["PUMP"]
    TCELL["T-junction / Sensor Cell<br/>(32 mm PVC T-piece with probe ports)"]
    MAN["Manifold → channels"]
    RET["Return from channels"]

    RES -->|"pumped flow"| PUMP --> TCELL
    TCELL -->|"main flow"| MAN
    MAN -.->|"drain return"| RET --> RES

    PH["pH probe"] --> TCELL
    EC["EC probe"] --> TCELL
    TP["Temp probe"] --> TCELL
```

**Building a simple sensor cell:**
1. Use a 32 mm PVC T-piece.
2. Drill probe-diameter holes in the top of the T (or in a fitted end cap).
3. Insert probes through rubber grommets so they hang into the flowing solution.
4. One sensor cell per loop. The greens cell sits on the greens pump outlet, before the 1 in (25 mm) manifold that feeds CH1–CH3 only. The fruiting cell sits on the CH4 pump's own ½ in (13 mm) line. Do not put one EC probe on a shared header. There is no shared header.
5. Probes stay submerged without blocking flow. Calibrate each EC probe to the tank it sits in. Greens alarm band is 0.8–1.8 mS/cm. CH4 alarm band is 2.5–3.5 mS/cm for tomato or 2.0–3.0 mS/cm for pepper.

### 6.3 Dashboard — Grafana + InfluxDB

A dashboard turns raw sensor data into visual charts, trend lines, and alerts. The recommended free stack:

```mermaid
flowchart LR
    subgraph nodes["ESP32 nodes"]
        S["Sensors<br/>read data<br/>(every 60s)"]
    end
    subgraph db["InfluxDB"]
        I["Time-series<br/>database"]
    end
    subgraph dash["Grafana"]
        G["Dashboard<br/>charts<br/>alerts"]
    end

    S -->|"HTTP POST"| I
    I <-->|"query"| G

    subgraph options["Options for running InfluxDB + Grafana"]
        A["A) Raspberry Pi<br/>(local, always on)<br/>best for privacy"]
        B["B) Old laptop / mini PC<br/>(local, reuse hardware)"]
        C["C) InfluxDB Cloud<br/>+ Grafana Cloud<br/>(free tier, zero hardware)"]
    end
```

**Option C (free cloud) is recommended for beginners:**
- InfluxDB Cloud free tier: 30-day retention, 5 MB writes/5 min — more than enough
- Grafana Cloud free tier: 3 dashboards, 10,000 series — more than enough
- No hardware to maintain, accessible from any device with a browser

**What the dashboard shows (both loops):**

```mermaid
flowchart TD
    subgraph dashboard["HYDROPONICS DASHBOARD — Last updated: now"]
        AT["Air Temp<br/>72°F 22°C"]
        HU["Humidity<br/>68%"]
        GST["Greens temp<br/>69°F 20.5°C"]
        GEC["Greens EC<br/>1.42"]
        GPH["Greens pH<br/>5.94"]
        GWL["Greens level<br/>72%"]
        GPS["Greens pump<br/>RUNNING"]
        FST["Fruiting temp<br/>70°F 21°C"]
        FEC["Fruiting EC<br/>2.80"]
        FPH["Fruiting pH<br/>5.90"]
        FWL["Fruiting level<br/>65%"]
        FPS["Fruiting pump<br/>RUNNING"]
        TC["SOLUTION TEMP — Last 7 Days<br/>Both tanks · DANGER line at 77°F 25°C"]
    end

    style GST fill:#1a3a1a,stroke:#2a6a2a,color:#aaffaa
    style GEC fill:#1a3a1a,stroke:#2a6a2a,color:#aaffaa
    style FST fill:#1a3a1a,stroke:#2a6a2a,color:#aaffaa
    style FEC fill:#1a3a1a,stroke:#2a6a2a,color:#aaffaa
```


---


[↑ Back to TOC](#table-of-contents)

## 7. Tier 4 — Automated Control

### Cost: $79 | Skill: Intermediate electronics, basic plumbing | Time: 10–16 hours

Tier 4 adds $79 (R1,422) to Tier 3, for a cumulative $440–$465 (R7,920–R8,370). It adds four 12 V DC peristaltic dosing pumps (two per tank) on a low-voltage relay/MOSFET module. The shipped firmware drives **only the two pH Down pumps**. The two nutrient pumps stay disconnected until the firmware has separate Stock A and Stock B outputs (Section 7.3); correct EC by hand. The ESP32 doesn't just read and report; it doses pH. It still **never switches the NFT water pumps** — those stay on 24 hours, straight off the GFCI.

The dosing outputs in [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml) are built to fail safe:
- `restore_mode: ALWAYS_OFF`: every output is off at boot, after a crash, and after a reboot.
- Polarity comes from the `doser_inverted` substitution. It ships as `false`, for the common active-HIGH MOSFET board. Set it to `true` for an active-LOW relay module. The node logs the setting at boot. Run the pin test in Section 10.2 before any tubing goes into a tank.
- `internal: true`: Home Assistant cannot hold a doser on. Only the dose scripts drive them.
- Each dose is a script: **on → fixed delay → off**, with a hard limit of `max_dose_s` (30 s, about 2.5 mL at 5 mL/min). `mode: single` ignores repeat requests while a dose runs.
- A dose is refused while that loop's "no return flow" alarm is active, while the catch-cup float reads dry right now, or while that pump's clamp CT shows no draw: without flow, the dose sits in one spot of the tank.
- **The window after flow stops.** The "no return flow" alarm waits 60 s (`delayed_on`), and the catch cup takes up to about a minute to empty through its weep hole, so the alarm alone could allow a dose up to about 2 minutes after flow stops. The dose script also reads the raw float, which cuts this to the cup-emptying time (up to about 1 minute). If the pump itself stopped, "pump running" drops within 30 s. At worst, one 30 s dose (about 2.5 mL) goes into still water.
- **Cooldown on the device:** a dose is refused within `dose_cooldown_min` (5 min) of the last dose into that tank, whatever Home Assistant asks. After a reboot the cooldown starts again from boot.
- **Daily cap on the device:** at most `max_doses_day` (10) doses per tank per local day. The count is kept in flash and resets when the date changes (SNTP time in the `timezone` substitution; SA: `Africa/Johannesburg`). Until the clock syncs after a boot the count keeps going, but the day boundary is unknown. A refused dose is logged as a warning.

```yaml
script:
  - id: dose_phdown_greens
    mode: single
    then:
      - if:
          condition:
            lambda: |-
              // Raw float as well: the debounced alarm lags by up to 60 s.
              if (id(greens_no_flow).state || id(greens_cup_dry).state) return false;
              if (!id(greens_pump_running).state) return false;
              if (id(doses_today_greens) >= ${max_doses_day}) return false;
              return millis() - id(last_dose_greens) >= (uint32_t) ${dose_cooldown_min} * 60000UL;
          then:
            - lambda: |-
                id(last_dose_greens) = millis();
                id(doses_today_greens) += 1;
            - switch.turn_on: doser_phdown_greens
            - delay: ${max_dose_s}s
            - switch.turn_off: doser_phdown_greens

switch:
  - platform: gpio
    id: doser_phdown_greens
    internal: true
    restore_mode: ALWAYS_OFF
    pin:
      number: GPIO25
      inverted: ${doser_inverted}   # "false" = active-HIGH MOSFET board
```

| Output | ESP32 pin | Doses |
|---|---|---|
| `doser_phdown_greens` | GPIO25 | pH Down into the greens tank |
| `doser2_unused` | GPIO26 | Not connected, held OFF (future: nutrient, needs separate A/B outputs) |
| `doser_phdown_ch4` | GPIO4 | pH Down into the CH4 tank |
| `doser4_unused` | GPIO13 | Not connected, held OFF (future: nutrient, needs separate A/B outputs) |

### 7.1 What Can Be Automated?

| Function | How it works | Components | Cost |
|---|---|---|---|
| **pH auto-dosing** | Peristaltic pump dispenses pH Down/Up into reservoir when pH drifts | Peristaltic pump + relay + pH probe | $25–$40 (R450–R720) |
| **EC auto-dosing** | Peristaltic pump dispenses nutrient concentrate when EC drops | Peristaltic pump + relay + EC probe | $25–$40 (R450–R720) |
| **Reservoir top-up** | Solenoid valve on water supply opens when level drops | Float valve or solenoid + level sensor | $15–$25 (R270–R450) |
| **Cooling fan** | Fan blows across reservoir surface when temp exceeds threshold | 12V fan + relay module | $8–$12 (R144–R216) |
| **Reservoir heater** | Aquarium heater turns on when temp drops below threshold | Relay module (heater has its own thermostat, but relay adds remote control) | $5 (R90) (relay only; heater from Tier 2 budget) |
| **Grow light control** | LED panel switches based on light sensor or schedule | Relay module | $5 (R90) |
| **Misting** | Misting nozzles activate for foliar cooling in heatwaves | Solenoid + misting line | $20–$35 (R360–R630) |

### 7.2 Automated pH Dosing — Detailed Design

This is the single highest-value automation you can add. pH drift is the most common daily intervention in hydroponics, and automating it saves daily effort while keeping pH tighter than manual dosing ever could.

```mermaid
flowchart TD
    PROBE["pH Probe<br/>(in sensor cell)"]
    ESP["ESP32<br/>Decision Logic"]
    CHECK{"Is pH > 6.3?"}
    RELAY["Activate Relay<br/>→ Peristaltic Pump<br/>(pH Down bottle)"]
    DOSE["Dose 0.5 mL pH Down<br/>into reservoir"]
    WAIT["Wait 5 minutes<br/>(mixing time)"]
    REREAD["Re-read pH"]
    AGAIN{"Still > 6.3?"}
    DOSEX["Dose again<br/>(up to 3× per cycle)"]
    MONITOR["Return to monitoring"]

    SAFETY["SAFETY LIMITS<br/>───────────────<br/>Max 3 doses per cycle<br/>Max 10 doses per 24h<br/>If 10 reached → ALERT + stop dosing<br/>(something else is wrong)"]

    PROBE --> ESP --> CHECK
    CHECK -->|YES| RELAY --> DOSE --> WAIT --> REREAD --> AGAIN
    AGAIN -->|YES — up to 3×| DOSEX --> WAIT
    AGAIN -->|NO| MONITOR
    CHECK -->|NO| MONITOR

    ESP -.-> SAFETY

    style SAFETY fill:#2a1a1a,stroke:#8a4a4a,color:#ffaaaa
    style RELAY fill:#1a1a3a,stroke:#4a4a8a,color:#aaaaff
    style DOSE fill:#1a1a3a,stroke:#4a4a8a,color:#aaaaff
```

**Peristaltic pump details:**
- A peristaltic pump squeezes liquid through a silicone tube using a rotating mechanism. The liquid never contacts the pump motor — only the tube. This makes it ideal for corrosive chemicals like pH Down (phosphoric acid).
- Recommended: 12 V DC peristaltic pump, **1–5 mL/min**. A faster pump turns one firmware glitch into a large overdose in a 10 US gal (38 L) tank.
- Cost: about $10 (R180) each, four pumps $40 (R720)
- Switched by a low-voltage relay or MOSFET module from an ESP32 GPIO. Only 12 V DC is switched; no mains is in the box.

**Dosing calculation example:**
- Greens tank: 20 US gal (76 L). Fruiting tank: 10 US gal (38 L). Dose the tank you measured.
- A 0.5–1.0 mL dose that was sized for a much larger single tank will move these smaller tanks further. Start smaller on the 10 US gal tank.
- Target pH in both tanks: 5.8–6.2
- pH Down stock stays phosphoric acid, diluted, in a labeled bottle
- Under-dose and re-check. You can add more. You cannot take it back.
- Lock the acid, the hydroxide, and the nutrient stocks in a latched box, away from children and pets.

### 7.3 Automated EC Dosing — Detailed Design

EC dosing is more complex than pH because you're dosing two separate nutrient concentrates that must be added in the correct ratio and **never mixed together in concentrated form**. Calcium nitrate (Stock A) and the sulfate/phosphate stock (Stock B) form insoluble calcium sulfate and calcium phosphate when they meet as concentrates. The sludge blocks dosing lines and the calcium is lost to the plants.

> **What the shipped firmware does.** `nft-monitor.yaml` has **no nutrient dosing**: no nutrient scripts and no nutrient buttons. GPIO26 and GPIO13 (Doser 2 and Doser 4) are held OFF and not connected. Never feed one pump a bottle of Stock A and Stock B mixed together at stock strength: the concentrates react and form a solid deposit. The A-then-B design below needs **two** nutrient outputs per tank (four in all), which means more outputs than the ESP32 has free, for example an I2C GPIO expander. Until then, run automated pH dosing only, and correct EC by hand with Stock A then Stock B as in Guide 02.

```mermaid
flowchart TD
    ECCA["Stock A: Calcium Nitrate solution<br/>(100 g/L in water)"]
    ECCB["Stock B: MasterBlend + Epsom Salt<br/>(100 g MasterBlend + 50 g Epsom / L)"]

    ECR["EC Probe"] --> ESP["ESP32"]
    ESP --> CHK{"Greens EC below 0.8–1.8 band?<br/>OR CH4 below its own band?<br/>Tomato 2.5–3.5, pepper 2.0–3.0"}

    CHK -->|YES| DA["Dose 5 mL Stock A<br/>→ Peristaltic Pump A"]
    DA --> WAIT1["Wait 30 seconds"]
    WAIT1 --> DB["Dose 5 mL Stock B<br/>→ Peristaltic Pump B"]
    DB --> WAIT2["Wait 5 minutes<br/>(mixing)"]
    WAIT2 --> REREAD["Re-read EC"]
    REREAD --> AGAIN{"Still below that tank's band?"}
    AGAIN -->|"YES (max 5×)"| DA
    AGAIN -->|NO| MON["Return to monitoring"]
    CHK -->|NO| MON

    SAFETY["SAFETY<br/>───────────────<br/>NEVER run both dosing pumps at once<br/>The two NFT water pumps stay on 24 h<br/>Always dose A first, wait, then B<br/>Max 20 doses per 24h<br/>If limit reached → ALERT (leak or heavy consumption)"]

    ESP -.-> SAFETY
    ECCA -.-> DA
    ECCB -.-> DB

    style SAFETY fill:#2a1a1a,stroke:#8a4a4a,color:#ffaaaa
```

**Stock solution preparation:**
- Stock A (Calcium Nitrate): Dissolve 100 g Ca(NO₃)₂ in 1 L of water. Store in opaque bottle. Shelf life: 2–3 weeks.
- Stock B (MasterBlend + Epsom): Dissolve 100 g MasterBlend 4-18-38 + 50 g Epsom Salt in 1 L of water. Store in opaque bottle. Shelf life: 1–2 weeks.
- These bottles are concentrates for the dosing pumps. The reservoir fill is still Masterblend at 2.4 g/US gal (0.63 g/L), calcium nitrate at the same mass, and Epsom at half that mass. Do not pour the 100 g/L stock in as if it were the tank recipe.
- Label bottles clearly, including which tank they feed. Keep them in a latched box, away from children and pets. A garden that is good for children still locks the chemicals. Do not mix a greens stock into the CH4 tank, or the reverse. The two EC targets are not one number.

### 7.4 Safety Interlocks (Critical)

Automated dosing without safety limits is dangerous. A stuck relay or misread sensor could dump an entire bottle of acid into your reservoir.

**Mandatory safety rules for any automated dosing system:**

| # | Interlock | Rule | In `nft-monitor.yaml`? |
|---|---|---|---|
| 1 | Hard max-on per dose | Every dose is on → `max_dose_s` (30 s) → off | ✅ dose scripts |
| 2 | Off at boot and after a crash | `restore_mode: ALWAYS_OFF` on every doser | ✅ |
| 3 | No dosing without flow | Dose refused while that loop's "no return flow" alarm is on, its raw catch-cup float reads dry, or its pump shows no draw | ✅ |
| 4 | Dose spacing | At least 5 minutes between doses into one tank (`dose_cooldown_min`) | ✅ on the device. Home Assistant may add a 15-minute wait after 3 doses |
| 5 | Dose limit per day | Max 10 pH doses per tank per local day (`max_doses_day`). At the limit → refuse and log | ✅ on the device. Home Assistant raises the alert |
| 6 | Maximum change | pH moves > 1.0, or EC25 moves > 0.5 mS/cm, within 1 hour → halt all dosing, alert | Home Assistant automation |
| 7 | Low stock | Dosed, but pH or EC25 did not move → bottle empty or line air-locked | Home Assistant automation |
| 8 | Node watchdog | No data from the node for 5 minutes → alert (node crash or WiFi down) | Watchdog in Pitfall 3 |
| 9 | Manual override | A physical switch on the 12 V dosing supply disables every dosing pump without software | Hardware |
| 10 | Never dose a low tank | That tank's level below 30% → halt dosing until it is topped up | Home Assistant automation |
| 11 | Log every dose | Time (yyyy-MM-dd HH:mm:ss), tank, seconds run, before/after reading | Home Assistant logbook |

---


[↑ Back to TOC](#table-of-contents)

## 8. Sensor Reference — What to Measure and Why

### 8.1 Complete Sensor Matrix

Pins match [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml).

| Parameter | Sensor | Interface | ESP32 Pin | Reads | Accuracy | Why measure? |
|---|---|---|---|---|---|---|
| Return flow × 2 | Float switch in a catch cup | Digital, pull-up | GPIO32 greens, GPIO33 CH4 | Flow / no flow | Binary | **#1 NFT sensor** — confirms solution is flowing, not just pump drawing power |
| Pump current × 2 | SCT-013-000 clamp CT on a 10x line splitter | Analog (ADC1) | GPIO36 greens, GPIO39 CH4 | 0.01–1 A at the pump | ±10% after calibration | Pump stopped / weakening |
| Solution temp × 2 | DS18B20 (waterproof) | OneWire | GPIO27 (both probes) | −67 to +257°F (−55 to +125°C) | ±0.9°F (±0.5°C) | Pythium risk, dissolved-oxygen proxy, EC compensation |
| Water level × 2 | JSN-SR04T (waterproof ultrasonic) | Trigger + echo | GPIO16/17 greens, GPIO18/19 CH4 | 10 in–15 ft (25–450 cm); reports meters, firmware × 100 = cm | ±0.4 in (±1 cm) | Low-tank alert, usage tracking |
| Air temp + humidity | SHT31 | I2C (0x44) | GPIO21 SDA / GPIO22 SCL | −40 to 257°F (−40 to 125°C), 0–100% RH | ±0.5°F (±0.3°C) / ±2% RH | Frost, heatwave, disease |
| Solution pH × 2 | DFRobot SEN0161-V2 | Analog via ADS1115 | ADS1115 A0 greens, A2 CH4 | 0–14 pH | ±0.1 pH | Nutrient availability |
| Solution EC × 2 | DFRobot DFR0300 | Analog via ADS1115 | ADS1115 A1 greens, A3 CH4 | 0–20 mS/cm | ±5% | Nutrient concentration (alarm on EC25) |
| Light intensity (optional) | BH1750 | I2C (0x23) | GPIO21 / GPIO22 | 1–65,535 lux | ±20% | DLI estimation |

### 8.2 Sensor Selection Tips

**Temperature — DS18B20 is king:**
- The DS18B20 is the standard for hydroponics temperature. It costs $2 (R36), is waterproof (probe version), and you can run multiple probes on a single GPIO pin using the OneWire bus. This means one pin can read 5+ temperature probes simultaneously.
- Use the waterproof probe version for solution temp and the bare TO-92 package for air temp.

**Humidity — SHT31 over DHT22:**
- SHT31: $5 (R90), I2C, ±2% RH, shares the bus with the ADS1115, so it needs no extra GPIO. This is what `nft-monitor.yaml` uses.
- DHT22: $3 (R54), but it needs its own GPIO and drifts in damp outdoor air. Not used here.

**Water level — JSN-SR04T over HC-SR04:**
- The HC-SR04 is the common cheap ultrasonic sensor, but it's NOT waterproof. In a humid outdoor environment near a reservoir, it corrodes quickly.
- The JSN-SR04T is the waterproof version with a sealed transducer on a cable. It's designed for liquid level measurement. Worth the extra $2 (R36).
- **Blind zone:** it cannot see water closer than about 10 in (25 cm). Mount the head **at least 10 in (25 cm) above the full line**, pointing straight down, away from the tank wall and the pump outlet.
- **Units:** ESPHome's `ultrasonic` sensor reports **meters**. The config multiplies by 100 (`x * 100.0`) to get cm, then converts the air gap to a % level with `*_full_gap_cm` and `*_empty_gap_cm` (substitutions at the top of the YAML). Measure both gaps on your own tanks.
- **5 V echo:** the JSN-SR04T runs on 5 V and its echo output is 5 V. Feed each echo through a 1 kΩ / 2 kΩ divider (about 3.3 V) before it reaches GPIO17 or GPIO19.

**pH and EC probes — DFRobot kits:**
- DFRobot's Gravity series pH and EC sensor kits are the de facto standard for hobbyist hydroponic automation. They come with a signal conditioning board that outputs an analog voltage. Read it through the ADS1115, not the ESP32's own ADC, which is noisy and non-linear.
- They are NOT laboratory-grade but are accurate enough for hydroponic management (±0.1 pH, ±5% EC).
- Budget alternative: Atlas Scientific probes are more accurate and longer-lasting but cost 3–5× more. Not recommended unless you need lab-grade data.


---


[↑ Back to TOC](#table-of-contents)

## 9. ESP32 Hardware Guide

### 9.1 Which ESP32 Board?

| Board | Cost | Pro | Con | Recommended for |
|---|---|---|---|---|
| ESP32-WROOM-32 DevKit | $5–$8 (R90–R144) | Cheapest, widely available | No battery management | Tier 2 sensor node |
| ESP32-S3 DevKit | $7–$12 (R126–R216) | More ADC channels, USB-C | Slightly more expensive | Tier 3 with many analog sensors |
| ESP32-C3 Super Mini | $3–$5 (R54–R90) | Tiny, very cheap | Fewer pins | Single-purpose nodes |
| LILYGO T-Display S3 | $15–$20 (R270–R360) | Built-in LCD screen | Higher cost | Display node showing current values |

**Recommended: ESP32-WROOM-32 DevKit** for the first build. It's the most documented, cheapest, and has plenty of pins.

### 9.2 ESP32 Pin Layout for Sensor Node

This is the pin map of [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml). It avoids the strapping pins (GPIO0, 2, 5, 12, 15) and the flash pins (GPIO6–11), and it uses ADC1 pins only for the CTs, because ADC2 does not work while WiFi is on.

| Pin | Direction | Connects to | Tier |
|---|---|---|---|
| GPIO36 (VP) | ADC1, input only | Clamp CT, greens pump (470 Ω burden, 1.65 V bias) | 2 |
| GPIO39 (VN) | ADC1, input only | Clamp CT, CH4 pump (same circuit) | 2 |
| GPIO32 | Input, pull-up | Greens return float (other leg to GND) | 2 |
| GPIO33 | Input, pull-up | CH4 return float (other leg to GND) | 2 |
| GPIO27 | OneWire | DS18B20 × 2 (greens tank, CH4 tank), one 4.7 kΩ pull-up to 3.3 V | 2 |
| GPIO16 | Output | JSN-SR04T greens TRIG | 2 |
| GPIO17 | Input | JSN-SR04T greens ECHO via 1 kΩ / 2 kΩ divider | 2 |
| GPIO18 | Output | JSN-SR04T CH4 TRIG | 2 |
| GPIO19 | Input | JSN-SR04T CH4 ECHO via 1 kΩ / 2 kΩ divider | 2 |
| GPIO21 / GPIO22 | I2C SDA / SCL | SHT31 (0x44) at Tier 2; ADS1115 (0x48) at Tier 3 | 2–3 |
| GPIO25 | Output | Doser: pH Down, greens | 4 |
| GPIO26 | Output | Not connected, held OFF (future: nutrient, greens) | 4 |
| GPIO4 | Output | Doser: pH Down, CH4 | 4 |
| GPIO13 | Output | Not connected, held OFF (future: nutrient, CH4) | 4 |
| GPIO23 | Free | Optional YF-S201 flow sensor (Section 5.4, Option B) | — |

```mermaid
flowchart LR
    subgraph esp["ESP32-WROOM-32 DevKit (esp32dev)"]
        G36["GPIO36 ADC1"]
        G39["GPIO39 ADC1"]
        G32["GPIO32"]
        G33["GPIO33"]
        G27["GPIO27"]
        G16["GPIO16"]
        G17["GPIO17"]
        G18["GPIO18"]
        G19["GPIO19"]
        G21["GPIO21 SDA"]
        G22["GPIO22 SCL"]
        G25["GPIO25"]
        G26["GPIO26"]
        G4["GPIO4"]
        G13["GPIO13"]
    end

    G36 --- CT1["Clamp CT greens pump<br/>(on 10x line-splitter loop)"]
    G39 --- CT2["Clamp CT CH4 pump<br/>(on 10x line-splitter loop)"]
    G32 --- F1["Greens return float<br/>closed = flow OK"]
    G33 --- F2["CH4 return float<br/>closed = flow OK"]
    G27 --- OW["DS18B20 × 2<br/>greens tank + CH4 tank"]
    G16 -->|"TRIG"| US1["JSN-SR04T greens"]
    US1 -->|"ECHO via divider"| G17
    G18 -->|"TRIG"| US2["JSN-SR04T CH4"]
    US2 -->|"ECHO via divider"| G19
    G21 --- I2C["I2C bus<br/>SHT31 0x44 · ADS1115 0x48"]
    G22 --- I2C
    I2C --- ADS["ADS1115<br/>A0 pH greens · A1 EC greens<br/>A2 pH CH4 · A3 EC CH4"]
    G25 --> D1["Doser pH Down greens (Tier 4)"]
    G26 -.-> D2["Doser 2: not connected<br/>(future: needs separate A/B outputs)"]
    G4 --> D3["Doser pH Down CH4 (Tier 4)"]
    G13 -.-> D4["Doser 4: not connected<br/>(future: needs separate A/B outputs)"]

    note["Not used: GPIO0, 2, 5, 12, 15 (strapping)<br/>GPIO6–11 (flash)"]
    style note fill:#2a1a1a,stroke:#8a4a4a,color:#ffaaaa
```

### 9.3 Power Supply

The ESP32 and sensors draw very little power:

| Component | Current (mA) | Supply |
|---|---|---|
| ESP32 (WiFi active) | 80–160 | 3.3 V regulator, from USB 5 V |
| DS18B20 × 2 | 3 | 3.3 V |
| SHT31 | 1 | 3.3 V |
| ADS1115 | 1 | 3.3 V |
| JSN-SR04T × 2 | 30 | 5 V |
| DFRobot pH board × 2 | 10 | 5 V (output stays below 3.3 V) |
| DFRobot EC board × 2 | 10 | 5 V (output stays below 3.3 V) |
| Clamp CTs | 0 | Self-powered by the pump current; bias divider from 3.3 V |
| **Total** | **~140–220 mA at 5 V** | A 5 V / 1 A USB charger is enough; the BOM uses a 5 V / 2 A one |

For Tier 4 dosing:
- Relay module: ~60 mA per relay coil from 5 V (a MOSFET board draws almost nothing)
- Peristaltic pumps: ~200–300 mA each at 12 V, from a **separate 12 V / 2 A supply**. Do NOT power them from the ESP32.
- The kill switch sits in the 12 V supply lead, so it stops every doser without software.


---


[↑ Back to TOC](#table-of-contents)

## 10. Wiring Diagrams

### 10.1 Tier 2 — Basic Sensor Node

Everything in the ESP32 box is 5 V or lower. The only mains items are the two pumps and their plug-in line splitters, outside the box.

```mermaid
flowchart TD
    subgraph mains["Outside the box — mains (120 V; SA: 230 V)"]
        GFCI["GFCI outlet<br/>(SA: 30 mA earth-leakage)"]
        LS1["AC line splitter (greens)<br/>10x loop"]
        LS2["AC line splitter (CH4)<br/>10x loop"]
        P1["Greens pump ~15 W"]
        P2["CH4 pump ~8 W"]
        GFCI --> LS1 --> P1
        GFCI --> LS2 --> P2
    end

    subgraph box["IP65 box — low voltage only"]
        USB["USB 5 V / 2 A supply"] --> ESP["ESP32 DevKit"]
        CTI1["CT interface greens<br/>470 Ω burden<br/>10 kΩ/10 kΩ bias + 10 µF"]
        CTI2["CT interface CH4<br/>same parts"]
        DIV["Echo dividers<br/>1 kΩ / 2 kΩ × 2"]
        PU["4.7 kΩ pull-up<br/>OneWire to 3.3 V"]
        CTI1 -->|"GPIO36"| ESP
        CTI2 -->|"GPIO39"| ESP
        DIV -->|"GPIO17, GPIO19"| ESP
        PU --- ESP
    end

    LS1 -. "SCT-013-000 clamped<br/>on the 10x loop" .-> CTI1
    LS2 -. "SCT-013-000 clamped<br/>on the 10x loop" .-> CTI2

    subgraph field["Sensors (through PG7 glands)"]
        FL1["Greens float → GPIO32 / GND"]
        FL2["CH4 float → GPIO33 / GND"]
        DS["DS18B20 × 2 → GPIO27"]
        US["JSN-SR04T × 2<br/>TRIG GPIO16/18<br/>ECHO → dividers"]
        SHT["SHT31 → GPIO21/22"]
    end

    FL1 --- ESP
    FL2 --- ESP
    DS --- PU
    US --- DIV
    SHT --- ESP
```

### 10.2 Tier 4 — Adding the Dosing Module

The dosing module switches **12 V DC only**. No mains enters the box.

```mermaid
flowchart LR
    subgraph esp["ESP32"]
        G25["GPIO25"]
        G26["GPIO26"]
        G4["GPIO4"]
        G13["GPIO13"]
        ESPVCC["5V"]
        ESPGND["GND"]
    end

    subgraph relay["4-channel low-voltage MOSFET or relay module<br/>(active-HIGH MOSFET: doser_inverted false, the default<br/>active-LOW relay: doser_inverted true)"]
        IN1["IN1"]
        IN2["IN2"]
        IN3["IN3"]
        IN4["IN4"]
        RVCC["VCC"]
        RGND["GND"]
    end

    G25 --> IN1
    G26 --> IN2
    G4 --> IN3
    G13 --> IN4
    ESPVCC --> RVCC
    ESPGND --> RGND

    PSU["12 V / 2 A supply"] --> KILL["Kill switch<br/>(inline toggle)"] -->|"12 V common"| relay

    IN1 -->|"NO contact → 12 V"| PP1["Doser 1<br/>pH Down → greens tank"]
    IN2 -.-|"not connected"| PP2["Doser 2<br/>not connected<br/>(future: needs separate A/B outputs)"]
    IN3 -->|"NO contact → 12 V"| PP3["Doser 3<br/>pH Down → CH4 tank"]
    IN4 -.-|"not connected"| PP4["Doser 4<br/>not connected<br/>(future: needs separate A/B outputs)"]

    note["Non-return valve on each line<br/>Dosing outlet above the tank water line<br/>Bottles in a latched box"]
    style note fill:#2a1a1a,stroke:#8a4a4a,color:#ffaaaa
```

**Pin test (commissioning; do it before any tubing goes into a tank):**
1. Lift every dosing line out of the solution and put its outlet in an empty cup. Turn the 12 V kill switch on.
2. Power up the ESP32. **No doser may run**, now or during the boot. The log shows `Doser outputs: inverted = false` (or `true`).
3. If a doser runs at power-up, or runs all the time, the polarity is wrong. Turn the kill switch off, flip `doser_inverted`, reflash, and start again from step 2.
4. With both pumps running and return flow present, press **Dose pH Down, greens** once. Doser 1 runs for about 30 s and stops by itself. Press it again at once: the dose is refused (5-minute cooldown, shown as a warning in the log). Repeat with the CH4 button for Doser 3.
5. Doser 2 and Doser 4 must never run.

When to use `doser_inverted: "true"`: on an active-LOW relay module. On most of these, the channel LED lights and the relay clicks when its IN pin is pulled to GND. With the wrong setting, every doser runs from boot until the node is up, and runs whenever it should be off. Step 3 catches that.

---


[↑ Back to TOC](#table-of-contents)

## 11. Firmware and Software

### 11.1 Firmware Options

You don't need to write code from scratch. Several open-source firmware projects support ESP32 + sensors with zero or minimal coding:

| Firmware | Skill level | Features | Best for |
|---|---|---|---|
| **ESPHome** | Beginner | YAML config, Home Assistant integration, OTA updates | Tier 2–3, if using Home Assistant |
| **Tasmota** | Beginner | Web-based config, MQTT, rule engine | Tier 1–2, simple setups |
| **Custom Arduino/PlatformIO** | Intermediate | Full control, any sensor, any logic | Tier 3–4, advanced customization |
| **MicroPython** | Intermediate | Python on ESP32, rapid prototyping | Quick experiments |

### 11.2 ESPHome — Recommended for Most Users

ESPHome lets you define the whole sensor node in one YAML file. No C++. It compiles the firmware, flashes the ESP32, and then updates it over WiFi.

**Use the ready-made config:** [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml). It covers both loops (two CTs, two return floats, two DS18B20s, two JSN-SR04Ts, SHT31, ADS1115 pH/EC per tank, EC25 compensation, and the Tier 4 dosing scripts). It passes `esphome config` on ESPHome 2026.12.1. Do not copy older snippets from forums: a board platform key under `esphome:`, the old Dallas hub component, the old ADC attenuation name (now `12db`), and an OTA block without `- platform: esphome` are all deprecated or removed.

**1. Create `secrets.yaml` next to the config.** Keep it out of git (this repo's `.gitignore` already ignores `*secret*`). It needs three keys:

| Key | Value |
|---|---|
| `wifi_ssid` | Your WiFi network name |
| `wifi_password` | Your WiFi password |
| `api_key` | A 32-byte base64 key. Generate one with `openssl rand -base64 32`. It encrypts the Home Assistant API **and** OTA updates (`ota: encryption: {}` inherits it), so there is no separate OTA password |

**2. Edit the substitutions at the top of the YAML** for your site: the pump thresholds (`greens_on_amps`, `ch4_on_amps`; halve them at 230 V), the four ultrasonic gaps, `max_dose_s`, `dose_cooldown_min` (5), `max_doses_day` (10), and `timezone` (SA: `Africa/Johannesburg`).

**3. Validate and flash in a container** (rootless Podman, nothing installed on the host). Copy the files into a named volume rather than bind-mounting a folder:

```bash
podman volume create esphome-nft
podman create --name esphome-nft-cfg -v esphome-nft:/config ghcr.io/esphome/esphome:stable
podman cp firmware/nft-monitor.yaml esphome-nft-cfg:/config/
podman cp secrets.yaml esphome-nft-cfg:/config/      # your own copy, outside the repo
podman rm esphome-nft-cfg
podman run --rm -v esphome-nft:/config ghcr.io/esphome/esphome:stable \
  config /config/nft-monitor.yaml                     # expect: INFO Configuration is valid!
podman run --rm -it -v esphome-nft:/config --device /dev/ttyUSB0 --group-add keep-groups \
  ghcr.io/esphome/esphome:stable run /config/nft-monitor.yaml   # first flash over USB
```

Later updates go over WiFi (`run` without `--device`, choose the network target).

**Key parts of the config (abridged — the file is the source of truth):**

```yaml
substitutions:
  name: nft-monitor
  friendly_name: "NFT monitor"
  # 120 V: greens 15 W ≈ 0.125 A, CH4 8 W ≈ 0.067 A.
  # 230 V (SA): greens ≈ 0.065 A -> use 0.03; CH4 ≈ 0.035 A -> use 0.015.
  greens_on_amps: "0.06"
  ch4_on_amps: "0.03"

esphome:
  name: ${name}
  friendly_name: ${friendly_name}

esp32:
  board: esp32dev
  framework:
    type: esp-idf

api:
  encryption:
    key: !secret api_key
  reboot_timeout: 0s        # never reboot because Home Assistant is away

ota:
  - platform: esphome
    encryption: {}          # uses the api key

wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
  reboot_timeout: 0s        # never reboot because WiFi is down

one_wire:
  - platform: gpio
    pin: GPIO27

sensor:
  - platform: adc
    id: ct_greens_adc
    pin: GPIO36
    attenuation: 12db
    update_interval: never
  - platform: ct_clamp
    id: greens_amps
    name: "Greens pump current"
    sensor: ct_greens_adc
    sample_duration: 200ms
    update_interval: 10s
    filters:
      - calibrate_linear:
          - 0.0 -> 0.0
          - 0.235 -> 0.10   # 10x loop + 470 Ω burden; set from a clamp meter

  - platform: ultrasonic      # JSN-SR04T: reports meters
    id: greens_gap
    name: "Greens tank air gap"
    trigger_pin: GPIO16
    echo_pin: GPIO17          # 5 V echo through a 1 kΩ / 2 kΩ divider
    unit_of_measurement: cm
    filters:
      - lambda: 'return x * 100.0;'   # meters -> cm
      - median:
          window_size: 5
          send_every: 1

  - platform: template        # EC25 = EC / (1 + 0.02 (T − 25))
    name: "Greens EC25"
    unit_of_measurement: mS/cm
    lambda: |-
      const float t = id(greens_temp).state;
      if (isnan(t)) return id(greens_ec_raw).state;
      return id(greens_ec_raw).state / (1.0f + 0.02f * (t - 25.0f));
```

The CH4 blocks are the same with GPIO39, GPIO18/19, and ADS1115 A2/A3. Read the full file for the return-flow floats (Section 5.4), pH (Section 6.2), and dosing scripts (Section 7).

**Entity names in Home Assistant.** With `friendly_name: "NFT monitor"`, Home Assistant creates entity ids such as `sensor.nft_monitor_greens_pump_current` and `binary_sensor.nft_monitor_greens_no_return_flow`. The alerts, the InfluxDB mapping in 11.3, and the watchdog in Pitfall 3 all use these names.

### 11.3 Sending Data to InfluxDB

ESPHome talks to Home Assistant, and Home Assistant's built-in InfluxDB integration writes every reading to InfluxDB (local, or the InfluxDB Cloud free tier). Give the series fixed names and one `node` tag, so dashboards, alert rules and the watchdog in Pitfall 3 all query the same thing.

```mermaid
flowchart LR
    ESP["ESP32<br/>nft-monitor"] -->|"encrypted API"| HA["Home Assistant"]
    HA -->|"InfluxDB integration<br/>tag node=nft-monitor"| IDB["InfluxDB<br/>bucket: hydroponics"]
    IDB -->|"query"| GRF["Grafana<br/>charts + alerts"]
    IDB -->|"query every 5 min"| WD["Watchdog<br/>(Pitfall 3)"]
```

**Home Assistant `configuration.yaml`:**

```yaml
influxdb:
  api_version: 2
  ssl: true
  host: us-east-1-1.aws.cloud2.influxdata.com   # or your local InfluxDB host
  port: 443
  token: !secret influxdb_token
  organization: !secret influxdb_org
  bucket: hydroponics
  tags:
    node: nft-monitor
  include:
    entity_globs:
      - sensor.nft_monitor_*
      - binary_sensor.nft_monitor_*
  component_config:
    sensor.nft_monitor_greens_solution_temperature:
      override_measurement: greens_temp
    sensor.nft_monitor_ch4_solution_temperature:
      override_measurement: ch4_temp
    sensor.nft_monitor_greens_pump_current:
      override_measurement: greens_pump_amps
    sensor.nft_monitor_ch4_pump_current:
      override_measurement: ch4_pump_amps
    sensor.nft_monitor_greens_tank_level:
      override_measurement: greens_level
    sensor.nft_monitor_ch4_tank_level:
      override_measurement: ch4_level
    binary_sensor.nft_monitor_greens_no_return_flow:
      override_measurement: greens_no_flow
    binary_sensor.nft_monitor_ch4_no_return_flow:
      override_measurement: ch4_no_flow
    sensor.nft_monitor_greens_ec25:
      override_measurement: greens_ec25
    sensor.nft_monitor_ch4_ec25:
      override_measurement: ch4_ec25
    sensor.nft_monitor_greens_ph:
      override_measurement: greens_ph
    sensor.nft_monitor_ch4_ph:
      override_measurement: ch4_ph
    sensor.nft_monitor_air_temperature:
      override_measurement: air_temp
    sensor.nft_monitor_air_humidity:
      override_measurement: humidity
```

What lands in InfluxDB (line protocol, one field `value`; a binary sensor is `1` = on, `0` = off):

```
greens_temp,node=nft-monitor value=20.3
ch4_temp,node=nft-monitor value=21.0
greens_pump_amps,node=nft-monitor value=0.124
ch4_pump_amps,node=nft-monitor value=0.066
greens_no_flow,node=nft-monitor value=0
ch4_no_flow,node=nft-monitor value=0
greens_level,node=nft-monitor value=72
ch4_level,node=nft-monitor value=65
```

Temperatures are °C in the database; Grafana can display °F. Home Assistant writes a point **when a value changes**, so a quiet sensor (a float that stays OK all day) can go hours without a new point. Use the pump currents, which change every 10 s, as the freshness signal.

### 11.4 Local-Only Option (No Cloud, No Internet)

If you don't want cloud services or internet dependency:

1. Run Home Assistant and InfluxDB on your own Raspberry Pi or mini PC (Section 12.4). Point the InfluxDB integration in 11.3 at the local host instead of the cloud.
2. Optional: add a `web_server:` block to `nft-monitor.yaml` and open `http://nft-monitor.local` on your home WiFi for a live page of current readings. It is off in the shipped config to save RAM. If you enable it, add `auth:` with a username and a password from `!secret`.
3. Alerts then go out through Home Assistant's notify services (Telegram needs internet; a local push needs the Home Assistant app on the same network).

This option provides fully local operation — no cloud accounts, no subscriptions, no privacy concerns.


---


[↑ Back to TOC](#table-of-contents)

## 12. Data Storage and Dashboards

### 12.1 Options Comparison

| Option | Cost | Retention | Access | Skill | Best for |
|---|---|---|---|---|---|
| **Paper logbook** | $0 (R0) | Forever (physical) | Physical only | None | Manual-only Tier 0 |
| **Spreadsheet (manual entry)** | $0 (R0) | Forever | Your computer | Basic | Tier 0–1 |
| **Google Sheets (auto-populated via IFTTT)** | $0 (R0) | Forever | Any browser | Basic | Tier 1 with Govee |
| **InfluxDB Cloud + Grafana Cloud** | $0 (R0) (free tier) | 30 days | Any browser | Moderate | Tier 2–4 |
| **Home Assistant + InfluxDB (local)** | $35–$75 (R630–R1,350) (Pi) | Forever | Local network | Moderate | Tier 2–4, privacy-first |
| **SD card on ESP32** | $3 (R54) | Until card full | Physical card | Basic | Offline sites |

### 12.2 Google Sheets — Simplest Auto-Logging

If you're using Tier 1 Govee devices, you can export data to Google Sheets via the Govee app's export feature (CSV). This gives you spreadsheet-based charts and historical analysis at zero cost.

For ESP32 data, you can push readings directly to Google Sheets using the Google Sheets API (via a Google Apps Script webhook). The ESP32 sends an HTTP GET to a script URL, which appends the data to a spreadsheet row. Many tutorials exist for this — search "ESP32 Google Sheets logging".

### 12.3 InfluxDB + Grafana — The Power Combo

This is the recommended stack for Tier 2+ because:
- InfluxDB is purpose-built for time-series sensor data (fast writes, efficient queries)
- Grafana provides beautiful, configurable dashboards with alerting built in
- Both have generous free tiers that exceed our needs

**Setup steps (cloud, ~20 minutes):**

1. **Create a free InfluxDB Cloud account** at `https://cloud2.influxdata.com/signup`.
   - Create a bucket called `hydroponics`.
   - Generate two API tokens: one with write access (for Home Assistant), one read-only (for Grafana and the watchdog).
   - Note your org name and the cloud URL.
2. **Point Home Assistant's InfluxDB integration at the bucket.** Use the `configuration.yaml` block in Section 11.3 (tag `node=nft-monitor`). Data should appear within a minute or two.
3. **Create a free Grafana Cloud account** at `https://grafana.com/auth/sign-up`. Add InfluxDB as a data source (cloud URL + read-only token), then create a dashboard.
4. **Build the dashboard panels:**
   - Panel 1: `greens_temp` + `ch4_temp` (line chart, last 7 days, line at 25°C / 77°F)
   - Panel 2: `air_temp` + `humidity` (dual-axis chart)
   - Panel 3: `greens_ph` + `ch4_ph` (line chart, band 5.8–6.2)
   - Panel 4: `greens_ec25` + `ch4_ec25` (each with its own band)
   - Panel 5: `greens_level` + `ch4_level` (gauges, current %)
   - Panel 6: `greens_pump_amps` + `ch4_pump_amps`, `greens_no_flow` + `ch4_no_flow`
5. **Configure alerts in Grafana** (priorities as in Section 13.1):
   - CRITICAL: `greens_no_flow` or `ch4_no_flow` = 1 → notify now.
   - CRITICAL: either pump below its running threshold for more than 2 min.
   - CRITICAL: no pump-current data for 10 min (node offline — see Pitfall 3).
   - WARNING: either tank above 77°F (25°C). Do not switch that pump off.
   - WARNING: either tank level below 30%.
   - Contact points: Telegram, email, or Slack (all free).

### 12.4 Home Assistant — The Local Hub

If you want to keep everything local (no cloud), Home Assistant running on a Raspberry Pi provides:
- Auto-discovery of ESPHome devices
- Beautiful dashboard (Lovelace UI)
- Automation engine (if temp > X, turn on relay Y)
- Long-term data storage (built-in recorder)
- Notifications via Telegram, email, or phone push

**Home Assistant setup:**
1. Install Home Assistant OS on a Raspberry Pi 4 (4 GB RAM recommended) — the BOM allows $55 (R990) for the Pi
2. Install the ESPHome add-on from the HA Add-on Store (or flash with the Podman steps in 11.2)
3. Flash `nft-monitor.yaml` with your `secrets.yaml`
4. The ESP32 appears automatically in Home Assistant
5. Add sensor entities to your dashboard


---


[↑ Back to TOC](#table-of-contents)

## 13. Alerts and Notifications

### 13.1 Alert Priority Matrix

Not all alerts are equal. Structure your notifications to avoid alert fatigue. CRITICAL alerts are allowed to wake you at 02:00; nothing else is.

| Priority | Condition | Why / action |
|---|---|---|
| 🔴 CRITICAL | **Greens or CH4 NO RETURN FLOW** (float open for 60 s) | That loop's roots dry in 15–30 min in warm weather. Check the pump, the feed line, and the channel ends now. Hand-water if you can't fix it |
| 🔴 CRITICAL | Either pump below its running threshold for 2 min | Pump stopped, unplugged, or GFCI tripped |
| 🔴 CRITICAL | Node offline / no data for 5 min (watchdog) | You are blind to the two alerts above |
| 🔴 CRITICAL | Either tank below 36°F (2°C) | Freeze risk |
| 🔴 CRITICAL | Either tank below 10% | Pump dry-run risk |
| 🔴 CRITICAL | pH outside 4.0–8.0 | Probe failure or a dosing fault. Dosing halts |
| 🟡 WARNING | Either tank above 77°F (25°C) | 40% shade, ice in that tank. Leave the pump on |
| 🟡 WARNING | Either tank below 50°F (10°C) | Fleece or a shoulder-night heater |
| 🟡 WARNING | Air below 37°F (3°C) | Frost warning |
| 🟡 WARNING | pH outside 5.5–6.5 | Adjust that tank |
| 🟡 WARNING | Greens EC25 outside 0.8–1.8, or CH4 EC25 outside 2.5–3.5 (tomato) / 2.0–3.0 (pepper) | Top up or dilute that tank |
| 🟡 WARNING | Either tank below 30% | Top up that tank |
| 🟡 WARNING | Humidity above 85% for 6+ hours | Disease risk |
| 🟢 INFO | Daily summary (both tanks): min/max temp, average pH and EC25, water used, flow uptime | Read at your convenience |
| 🟢 INFO | Weekly trend, top-up reminder, calibration due | Read at your convenience |

### 13.2 Notification Channels

| Channel | Cost | Latency | Setup effort | Best for |
|---|---|---|---|---|
| **Telegram bot** | Free | Instant | 10 min | All alert levels — best overall |
| **Email (Gmail SMTP)** | Free | 1–5 min | 15 min | Non-urgent alerts, daily summaries |
| **Pushover** | $5 (R90) one-time | Instant | 5 min | Push notifications with priority levels |
| **Home Assistant Companion** | Free | Instant | 5 min (if using HA) | Phone push notifications |
| **Slack webhook** | Free | Instant | 10 min | If you already use Slack |
| **Discord webhook** | Free | Instant | 5 min | If you already use Discord |

### 13.3 Telegram Bot — Recommended Setup

Telegram is the best free notification channel for hydroponic alerts because:
- Free, no message limits, instant delivery
- Works on phone + desktop
- Supports images (you could send a dashboard screenshot daily)
- Bot setup takes 10 minutes

**Setup:**
1. Open Telegram, search for `@BotFather`
2. Send `/newbot`, follow the prompts, name it "HydroAlert" or similar
3. Save the bot token (a long string like `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`)
4. Start a chat with your new bot and send any message
5. Get your chat ID: visit `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates`
6. Add the Telegram bot integration in Home Assistant (bot token and chat ID go in `secrets.yaml`, never in a shared file), then send alerts from automations with the `notify` action. The watchdog in Pitfall 3 uses the same token from an environment variable.

**Example alert messages:**

```
🔴 CH4 NO RETURN FLOW — 2026-07-14 14:32
CH4 pump current: 0.066 A (running) — flow stopped, pump still drawing
Likely: blocked feed line or channel end, or a leak
Action: check CH4 now; hand-water if not fixed in 15 min

🟡 HEAT WARNING
Solution temp: 77.4°F / 25.2°C (threshold: 77°F / 25°C)
Air temp: 88.5°F / 31.4°C
Recommendation: Deploy shade cloth, add ice bottles

🟢 DAILY SUMMARY — 2026-02-28
Greens temp: min 62°F (16.8°C) / max 72°F (22.3°C)
CH4 temp: min 63°F (17.2°C) / max 73°F (22.8°C)
Air temp: min 47°F (8.2°C) / max 67°F (19.7°C)
Greens pH: avg 5.92 (range 5.78–6.08) · EC25 avg 1.38
CH4 pH: avg 5.95 (range 5.84–6.10) · EC25 avg 2.84
Water used: greens ~1.1 US gal (4.2 L), CH4 ~0.5 US gal (1.9 L)
Return flow uptime: greens 100%, CH4 100%
No alerts triggered today.
```


---


[↑ Back to TOC](#table-of-contents)

## 14. Using Your Data — Pattern Recognition

Data is only valuable if you use it. Here's how to read your logs and dashboards to make better growing decisions.

### 14.1 Temperature Patterns

```
WHAT TO LOOK FOR IN TEMPERATURE CHARTS

Pattern: Solution temp peaks at 14:00–15:00 daily, reaching 77°F (25°C)+
Meaning: Reservoir is receiving direct afternoon sun
Action:  Install shade structure or move reservoir to north side of frame

Pattern: Solution temp drops sharply overnight (68°F / 20°C → 54°F / 12°C)
Meaning: Large diurnal swing — reservoir is poorly insulated
Action:  Insulate reservoir walls and lid; consider burying reservoir

Pattern: Air temp regularly below solution temp at night
Meaning: Normal — reservoir acts as thermal mass (retains heat)
Action:  None required — this is beneficial in cool weather

Pattern: Solution temp consistently 5–9°F (3–5°C) above air temp in daytime
Meaning: Pump and plumbing are absorbing heat (dark pipes in sun)
Action:  Insulate or shade supply pipes; use white or reflective pipe cover
```

### 14.2 pH Patterns

```
WHAT TO LOOK FOR IN pH CHARTS

Pattern: pH rises 0.2–0.4 during daylight, drops overnight
Meaning: Normal — plants take up more nitrate during photosynthesis,
         raising pH. At night, respiration reverses slightly.
Action:  None if within 5.5–6.5. Add pH Down in morning if it regularly
         exceeds 6.5 by afternoon.

Pattern: pH steadily rising by 0.1/day, never comes back down
Meaning: Solution is alkaline-drifting — possibly high carbonate source water,
         or algae blooms consuming CO₂
Action:  Check for light leaks (algae), test source water KH/alkalinity,
         consider pre-treating with acid or using RO water

Pattern: pH crashes suddenly (drops from 6.0 to 4.5 in hours)
Meaning: Possible over-dosing of pH Down (manual or auto), or organic acid
         from decaying roots (Pythium)
Action:  Inspect roots immediately. If dosing — check peristaltic pump for
         stuck relay. Dilute reservoir with plain water to raise pH.

Pattern: pH stable for days, then swings wildly for a day
Meaning: Possible meter calibration drift, or reservoir was changed/topped up
         with different source water
Action:  Recalibrate meter. Check water source consistency.
```

### 14.3 EC Patterns

```
WHAT TO LOOK FOR IN EC CHARTS

Pattern: EC rises 0.1–0.3/day even without adding nutrients
Meaning: Plants are taking up more water than nutrients (transpiration-heavy).
         Common in hot, windy weather.
Action:  Top up with plain water more frequently. Lower target EC slightly.

Pattern: EC drops 0.1–0.2/day
Meaning: Plants are actively consuming nutrients — they're growing well.
Action:  Good sign. Top up nutrients to maintain target EC.

Pattern: EC stable, not rising or falling
Meaning: Nutrient uptake matches water uptake — balanced.
Action:  None — ideal situation.

Pattern: EC suddenly drops by 0.5+ overnight
Meaning: Possible rain dilution (reservoir lid not sealed), or a large
         top-up was made with plain water
Action:  Check reservoir cover seal. Re-dose nutrients if needed.
```

### 14.4 Correlation Analysis

The real power of continuous data is seeing how variables interact:

```
EXAMPLE CORRELATION: Reservoir temp vs. pH drift rate

If your data shows:
  Day 1: avg solution temp 64°F (18°C) → pH changed +0.05
  Day 2: avg solution temp 68°F (20°C) → pH changed +0.08
  Day 3: avg solution temp 75°F (24°C) → pH changed +0.18
  Day 4: avg solution temp 77°F (25°C) → pH changed +0.31

Conclusion: Every ~4°F (2°C) rise in solution temp roughly doubles pH drift rate.
Action:     Prioritize temperature control (shade, insulation) over
            pH dosing — treating the cause, not the symptom.
```

After 4–6 weeks of continuous data, patterns like this become clearly visible in your Grafana charts. This is knowledge that paper logs and twice-daily checks simply cannot provide.

---

### 14.5 VPD — Vapor Pressure Deficit as a Derived Metric

VPD (Vapor Pressure Deficit) quantifies the "drying power" of the air: how hard the air is pulling moisture from plant leaves. High VPD causes plants to close stomata, reducing CO₂ uptake and slowing growth. Very high VPD causes wilting. Low VPD encourages disease (Botrytis, mildew).

You already log air temperature and humidity with the SHT31 on the I2C bus — VPD can be calculated from these two values in firmware and logged as a derived sensor.

**Target VPD range:**
| Growth stage | Target VPD |
|---|---|
| Seedling / cutting | 0.4–0.8 kPa |
| Vegetative growth | 0.8–1.2 kPa |
| Fruiting / flowering | 1.0–1.5 kPa |
| Above 1.8 kPa | Wilting risk — shade or mist |
| Below 0.4 kPa | Disease risk — improve ventilation |

**ESPHome YAML — VPD as a lambda sensor:**

```yaml
sensor:
  # The SHT31 block already in nft-monitor.yaml — add the two ids
  - platform: sht3xd
    address: 0x44
    temperature:
      name: "Air temperature"
      id: air_temp
    humidity:
      name: "Air humidity"
      id: air_humidity
    update_interval: 60s

  # VPD — calculated from air temp + humidity
  - platform: template
    name: "VPD"
    id: vpd
    unit_of_measurement: "kPa"
    icon: "mdi:water-percent"
    update_interval: 60s
    lambda: |-
      // Tetens equation for saturation vapor pressure (kPa)
      // SVP = 0.6108 * exp(17.27 * T / (T + 237.3))
      float T  = id(air_temp).state;
      float RH = id(air_humidity).state;
      if (isnan(T) || isnan(RH)) return NAN;
      float svp = 0.6108f * expf(17.27f * T / (T + 237.3f));
      float vpd = svp * (1.0f - RH / 100.0f);
      return vpd;
    filters:
      - sliding_window_moving_average:
          window_size: 5   # smooth over 5 minutes
```

**VPD alerts — add to your alert config:**

```yaml
binary_sensor:
  - platform: template
    name: "VPD Too High"
    device_class: problem
    lambda: |-
      return id(vpd).state > 1.8;
    filters:
      - delayed_on: 15min   # only alert if consistently high for 15 min
    on_press:
      - logger.log: "ALERT: VPD above 1.8 kPa — wilting risk, check shade/ventilation"

  - platform: template
    name: "VPD Too Low"
    device_class: problem
    lambda: |-
      return id(vpd).state < 0.4 && id(vpd).state > 0.0;
    filters:
      - delayed_on: 30min
    on_press:
      - logger.log: "WARNING: VPD below 0.4 kPa — disease risk, check air circulation"
```

**Grafana panel — VPD over 24 hours:**

Create a time-series panel for `vpd` with color-coded thresholds:
- Green band: 0.8–1.5 kPa (healthy range)
- Yellow band: 0.4–0.8 kPa or 1.5–1.8 kPa (caution)
- Red band: <0.4 kPa or >1.8 kPa (alert zones)

This gives an immediate visual of how many hours per day the crop is under heat or disease stress, and whether adding shade cloth or improving airflow made a measurable difference.


---


[↑ Back to TOC](#table-of-contents)

## 15. Weatherproofing and Power

### 15.1 Enclosure for ESP32 and Wiring

The ESP32 and its wiring must be protected from rain, splash, and UV degradation.

**Recommended enclosure: IP65 junction box** (~$5–$10 (R90–R180))

```mermaid
flowchart TD
    subgraph box["IP65 Junction Box — 6 in × 4 in × 2¾ in (150 mm × 100 mm × 70 mm)"]
        ESP["ESP32 DevKit<br/>mounted on standoffs or adhesive"]
        CG["Cable glands on BOTTOM face<br/>(water drains away, never pools at entry)<br/>• USB 5 V cable in<br/>• Sensor cables out: DS18B20, SHT31, JSN, floats, CT jacks<br/>• 12 V doser cables out (Tier 4)"]
        SG["Silica gel packet<br/>(absorbs residual moisture)"]
        ESP --- CG
        CG --- SG
    end

    USB["USB power<br/>(5V charger)"] -->|"cable gland"| ESP
    ESP -->|"sensor cables<br/>(route downward)"| SENSORS["DS18B20 probes<br/>SHT31 (in a radiation shield)<br/>JSN-SR04T transducers<br/>return-flow floats"]
    ESP -->|"3.5 mm CT leads"| CT["SCT-013-000 clamps<br/>on the line splitters<br/>OUTSIDE the box, next to the GFCI outlet"]
    MAINS["Mains: GFCI → splitter → pump<br/>(SA: 230 V, 30 mA earth-leakage)"] -. "never enters the box" .- CT

    note["Use PG7 or PG9 cable glands<br/>Drill holes in BOTTOM face only"]
    style note fill:#1a2a1a,stroke:#4a8a4a,color:#aaffaa
    style box fill:#1a1a2a,stroke:#4a4a8a,color:#ccccff
```

**Placement:**
- Mount the enclosure on the frame, above channel height (water falls away)
- Route sensor cables downward (gravity prevents water running along cables into the box)
- Keep USB power entry at the bottom
- Inspect enclosure monthly for condensation

### 15.2 Sensor Protection

| Sensor | Protection needed |
|---|---|
| DS18B20 waterproof probe | None — already sealed. Just ensure cable gland entry into box |
| SHT31 | Mount inside a radiation shield (small white louvred housing, $3 (R54)) to prevent direct sun on the sensor. Needs airflow. |
| JSN-SR04T | Transducer is waterproof. Mount above reservoir, pointing down. Controller board goes in main box. |
| SCT-013-000 CT | Outside the box, clamped on the line splitter's 10x loop next to the GFCI outlet. Only the 3.5 mm low-voltage lead enters the box. No mains conductor ever enters the box |
| Return-flow float | In its catch cup under the channel outlets; keep the weep hole clear |
| BH1750 (optional) | Mount outside box under a small clear polycarbonate cover — needs to see sky |
| pH/EC probes | Probes stay in the sensor cell (wet environment). Signal conditioning boards go in the main box. |

### 15.3 Power Options

| Power source | Cost | Runtime | Best for |
|---|---|---|---|
| USB wall charger + outdoor extension | $0 (R0) (existing) | Unlimited | Systems near mains power |
| USB power bank (20,000 mAh) | $15–$25 (R270–R450) | ~4–7 days (ESP32 @ 120 mA average) | Remote locations, backup |
| 5W solar panel + LiPo battery | $15–$25 (R270–R450) | Unlimited (with sun) | Off-grid sites |
| PoE splitter (if Ethernet available) | $10 (R180) | Unlimited | Wired setups |

**Solar power option:**
A 5W (5V/1A) solar panel with a TP4056 charge controller and a 3.7V 6000 mAh LiPo battery can run an ESP32 sensor node indefinitely in most climates. The ESP32 can deep-sleep between readings (waking every 60 seconds) to reduce average current to ~5 mA, extending battery life to weeks even without sun.


---


[↑ Back to TOC](#table-of-contents)

## 16. Automation BOM by Tier

Prices are typical online prices in USD, with rand at R18/$. Each tier **adds** to the one before it. The Tier 2–4 lists match [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml): two loops (greens and CH4), so most sensors come in pairs.

### Tier 1 — Off-the-Shelf ($65–$90)

| Item | Cost |
|---|---|
| Shelly Plug US × 2 (one per pump; power-on default ON, auto firmware updates OFF) | $40 (R720) |
| Govee H5179 WiFi thermo-hygrometer (not the BLE-only H5075) | $25 (R450) |
| WiFi camera (optional) | $25 (R450) |
| **Tier 1 total** | **$65–$90 (R1,170–R1,620)** |

### Tier 2 — ESP32 Sensor Node ($112, adds to Tier 1)

| Item | Cost |
|---|---|
| ESP32-WROOM-32 DevKit | $6 (R108) |
| SCT-013-000 clamp CT × 2 (pump current, clamps outside the mains) | $18 (R324) |
| AC line splitter with 10x loop × 2 (gives the CT one conductor, 10 turns) | $24 (R432) |
| CT interface parts × 2 (3.5 mm jack, 470 Ω burden, 2 × 10 kΩ bias, 10 µF) | $6 (R108) |
| Return-flow float switch × 2 | $8 (R144) |
| Catch cup with weep hole × 2 | $4 (R72) |
| DS18B20 waterproof probe × 2 (one per tank) | $6 (R108) |
| JSN-SR04T waterproof ultrasonic × 2 (one per tank) | $10 (R180) |
| SHT31 temp/humidity module (I2C) | $5 (R90) |
| Resistors (4.7 kΩ OneWire pull-up, 1 kΩ/2 kΩ echo dividers) | $2 (R36) |
| Dupont jumper wires | $3 (R54) |
| Proto board | $3 (R54) |
| IP65 junction box | $6 (R108) |
| PG7 cable glands | $3 (R54) |
| USB 5 V power supply and cable | $8 (R144) |
| **Tier 2 adds** | **$112 (R2,016)** |

### Tier 3 — Full Monitoring ($184, adds to Tier 2)

| Item | Cost |
|---|---|
| ADS1115 16-bit ADC (I2C) | $5 (R90) |
| DFRobot Gravity pH kit SEN0161-V2 × 2 | $70 (R1,260) |
| DFRobot Gravity EC kit DFR0300 × 2 | $90 (R1,620) |
| pH calibration buffers (4.0 + 7.0) | $6 (R108) |
| EC calibration solution (1413 µS/cm) | $5 (R90) |
| Flow-through sensor cells × 2 | $8 (R144) |
| **Tier 3 adds** | **$184 (R3,312)** |
| Raspberry Pi 4 (4 GB) for local Home Assistant (optional) | +$55 (R990) |

### Tier 4 — Automated Control ($79, adds to Tier 3)

| Item | Cost |
|---|---|
| 4-channel low-voltage relay or MOSFET module (12 V DC side only — never mains) | $5 (R90) |
| 12 V DC peristaltic pump, 1–5 mL/min × 4 (pH Down + nutrient, per tank) | $40 (R720) |
| 12 V / 2 A power supply (for the dosing pumps) | $8 (R144) |
| Silicone tubing | $8 (R144) |
| Non-return valves × 4 | $7 (R126) |
| Opaque stock bottles × 4 | $7 (R126) |
| Physical kill switch (inline on the 12 V feed) | $4 (R72) |
| **Tier 4 adds** | **$79 (R1,422)** |

> Two-part nutrient stocks (A and B) must not be premixed as concentrates. See Section 7.3: the shipped firmware has no nutrient dosing, so leave the two nutrient pumps disconnected and automate pH only. They are listed so the A/B upgrade needs no new pumps.

### Combined Tier Totals

| Tier | Adds | Cumulative (building up from Tier 1) |
|---|---|---|
| Tier 1 | $65–$90 (R1,170–R1,620) | $65–$90 (R1,170–R1,620) |
| Tier 2 | $112 (R2,016) | $177–$202 (R3,186–R3,636) |
| Tier 3 | $184 (R3,312) | $361–$386 (R6,498–R6,948) |
| Tier 4 | $79 (R1,422) | $440–$465 (R7,920–R8,370) |

The optional Raspberry Pi adds $55 (R990) to Tier 3 and everything after it. The camera is the only optional item inside the ranges.

---

[↑ Back to TOC](#table-of-contents)

## 17. Common Pitfalls

### Pitfall 1 — Skipping Calibration

**Problem:** pH and EC probes drift. If you don't calibrate them, your automated dosing system bases decisions on wrong data. A pH probe reading 6.0 when the actual pH is 5.2 means the system under-doses acid — or worse, adds acid when it shouldn't.

**Prevention:** Calibrate pH probes every 2–4 weeks, EC probes every 4–8 weeks. Set a calendar reminder. Log calibration dates. The dashboard should include a "days since last calibration" counter.

### Pitfall 2 — Alert Fatigue

**Problem:** You set alerts for everything and receive 30 notifications a day. After a week you start ignoring them. You miss the one that matters.

**Prevention:** Use the priority matrix in Section 13.1. Only push 🔴 CRITICAL alerts to your phone as notifications. Send 🟡 WARNINGs as a digest every 4 hours. 🟢 INFOs go to a daily summary email or dashboard log only.

### Pitfall 3 — WiFi Reliability and the Silent Blackout

**Problem:** The ESP32 loses WiFi connection. Data stops flowing. No alerts are sent. You think everything is fine — but the system is completely unmonitored. If the pump then fails while the ESP32 is offline, you won't know until you walk out and find wilting plants.

This is sometimes called the "dead-man problem": the alerting system itself can go silent, and you have no way to know from the phone alerts alone whether silence means "all is well" or "the node has gone offline."

**Prevention — two layers:**

**Layer 1: ESP32 firmware reconnect (built into ESPHome)**

ESPHome's WiFi component retries the connection on its own. The shipped config sets both reboot timers to `0s`, so the node **never reboots** just because WiFi or Home Assistant is away. A reboot would not fix a dead router, and every reboot restarts the 60 s return-flow delay and the dosing scripts:

```yaml
api:
  encryption:
    key: !secret api_key
  reboot_timeout: 0s

wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
  reboot_timeout: 0s
```

There is no fallback access point (`ap:`) in the config. If you add one, give it a password from `!secret`, never a plaintext password in the YAML. Reconnecting only shortens an outage; it cannot tell you one is happening. That is Layer 2's job.

**Layer 2: Server-side watchdog (the most important part)**

The ESP32 cannot alert you about its own silence — if it's offline, it can't send anything. The watchdog must run on the **server side** (your InfluxDB/Grafana instance, a Raspberry Pi, or a cloud task). It checks the series that the node writes through Home Assistant (Section 11.3, tag `node=nft-monitor`).

**Option A — Grafana alert on data staleness (recommended if using Grafana):**

```
Alert rule: "nft-monitor offline"
  Query:     greens_pump_amps and ch4_pump_amps, node = "nft-monitor", last 10 min
  Condition: no data (set "No data" handling to Alerting)
  Contact:   Telegram + email
  Message:   "nft-monitor has not reported pump current for 10+ min — check WiFi, power and Home Assistant"
```

Pump current is the best freshness signal because it changes on every 10 s reading. Add a second rule on `greens_no_flow` / `ch4_no_flow` = 1 so the CRITICAL flow alarm has a path that does not depend on Home Assistant automations.

**Option B — Python watchdog on a Raspberry Pi or always-on server:**

The script below uses only the Python standard library, so there is nothing to install. It checks **every** series in the table, not just one: both pump currents, both solution temperatures, both tank levels, air temperature and humidity, and (Tier 3) pH and EC25 for both tanks. It also raises a CRITICAL alarm if either return-flow float reports no flow. It alerts once per outage and once on recovery. Network errors become an alert instead of a crash.

```python
#!/usr/bin/env python3
"""
nft_watchdog.py: server-side dead-man monitor for the nft-monitor ESP32 node.

Runs every 5 minutes from a systemd --user timer. Asks InfluxDB for the newest
point of every series the node writes (tag node="nft-monitor"), and sends one
Telegram alert when any series goes stale or a loop reports NO RETURN FLOW.
Sends one recovery message when everything is fresh again.

Secrets come from the environment (see hydro-watchdog.env), never from this file.
Standard library only: no pip packages needed.
"""

import csv
import io
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

INFLUX_URL = os.environ.get("INFLUX_URL", "")
INFLUX_TOKEN = os.environ.get("INFLUX_TOKEN", "")
INFLUX_ORG = os.environ.get("INFLUX_ORG", "")
INFLUX_BUCKET = os.environ.get("INFLUX_BUCKET", "hydroponics")
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")

NODE_NAME = "nft-monitor"

# Series -> maximum age in minutes. Home Assistant writes a point only when a
# value changes, so fast-changing series (pump current, every 10 s) get a short
# limit and slow ones a longer limit. Delete the Tier 3 lines if you stop at Tier 2.
MAX_AGE_MIN = {
    "greens_pump_amps": 10,
    "ch4_pump_amps": 10,
    "greens_temp": 60,
    "ch4_temp": 60,
    "greens_level": 60,
    "ch4_level": 60,
    "air_temp": 60,
    "humidity": 60,
    "greens_ph": 60,     # Tier 3
    "ch4_ph": 60,        # Tier 3
    "greens_ec25": 60,   # Tier 3
    "ch4_ec25": 60,      # Tier 3
}
# Binary series: alert when the newest value is 1 (no return flow). They only
# change on an event, so they are checked by value, not by age.
ALARM_IF_ONE = ["greens_no_flow", "ch4_no_flow"]

STATE_DIR = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state")) / "hydro-watchdog"
STATE_FILE = STATE_DIR / "alerted"
TIMEOUT_S = 20


def fmt(ts: datetime) -> str:
    """yyyy-MM-dd HH:mm:ss in UTC."""
    return ts.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def parse_time(s: str) -> datetime:
    # Influx returns RFC 3339 with up to 9 fractional digits; keep 6.
    s = re.sub(r"(\.\d{6})\d+", r"\1", s.replace("Z", "+00:00"))
    return datetime.fromisoformat(s)


def query_latest() -> dict:
    """Return {measurement: (time, value)} for the newest point of each series."""
    names = list(MAX_AGE_MIN) + ALARM_IF_ONE
    flux = f'''
from(bucket: "{INFLUX_BUCKET}")
  |> range(start: -7d)
  |> filter(fn: (r) => r.node == "{NODE_NAME}" and r._field == "value")
  |> filter(fn: (r) => contains(value: r._measurement, set: {json.dumps(names)}))
  |> last()
  |> keep(columns: ["_measurement", "_time", "_value"])
'''
    url = f"{INFLUX_URL}/api/v2/query?" + urllib.parse.urlencode({"org": INFLUX_ORG})
    req = urllib.request.Request(
        url,
        data=flux.encode(),
        headers={
            "Authorization": f"Token {INFLUX_TOKEN}",
            "Content-Type": "application/vnd.flux",
            "Accept": "application/csv",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
        text = resp.read().decode()

    latest, header = {}, None
    for row in csv.reader(io.StringIO(text)):
        if not row or not any(row):
            header = None
            continue
        if "_measurement" in row:
            header = row
            continue
        if header:
            rec = dict(zip(header, row))
            latest[rec["_measurement"]] = (parse_time(rec["_time"]), float(rec["_value"]))
    return latest


def send_telegram(text: str) -> None:
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": TELEGRAM_CHAT_ID, "text": text}).encode()
    try:
        urllib.request.urlopen(url, data=data, timeout=TIMEOUT_S).close()
    except (urllib.error.URLError, OSError) as exc:
        print(f"telegram send failed: {exc}", file=sys.stderr)


def main() -> int:
    missing = [k for k in ("INFLUX_URL", "INFLUX_TOKEN", "INFLUX_ORG",
                           "TELEGRAM_TOKEN", "TELEGRAM_CHAT_ID") if not os.environ.get(k)]
    if missing:
        print(f"missing environment: {', '.join(missing)}", file=sys.stderr)
        return 2

    now = datetime.now(timezone.utc)
    problems = []
    try:
        latest = query_latest()
    except (urllib.error.URLError, OSError, ValueError) as exc:
        # Influx unreachable is itself an alert: you are blind.
        problems.append(f"InfluxDB query failed: {exc}")
        latest = {}

    if latest or not problems:
        for name, max_age in MAX_AGE_MIN.items():
            if name not in latest:
                problems.append(f"{name}: no data in 7 days")
                continue
            ts, _ = latest[name]
            age = (now - ts).total_seconds() / 60
            if age > max_age:
                problems.append(f"{name}: stale {age:.0f} min (last {fmt(ts)})")
        for name in ALARM_IF_ONE:
            if name in latest and latest[name][1] >= 1:
                problems.append(f"{name}: NO RETURN FLOW since {fmt(latest[name][0])}")

    STATE_DIR.mkdir(parents=True, exist_ok=True)
    if problems:
        if not STATE_FILE.exists():   # alert once per outage
            send_telegram(f"🔴 NFT WATCHDOG — {fmt(now)}\n" + "\n".join(problems))
            STATE_FILE.write_text(fmt(now))
        print("\n".join(problems))
        return 1
    if STATE_FILE.exists():
        STATE_FILE.unlink()
        send_telegram(f"✅ NFT WATCHDOG — RECOVERED {fmt(now)}\nAll {NODE_NAME} series fresh.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

**Install it as a systemd user timer** (no root, nothing under `/etc`):

```bash
mkdir -p ~/.local/bin ~/.config/systemd/user
cp nft_watchdog.py ~/.local/bin/ && chmod +x ~/.local/bin/nft_watchdog.py

# Secrets live in an env file readable only by you, outside any git repo.
install -m 600 /dev/null ~/.config/hydro-watchdog.env
cat >> ~/.config/hydro-watchdog.env <<'ENV'
INFLUX_URL=https://us-east-1-1.aws.cloud2.influxdata.com
INFLUX_ORG=your-org
INFLUX_BUCKET=hydroponics
INFLUX_TOKEN=paste-a-read-only-token
TELEGRAM_TOKEN=paste-bot-token
TELEGRAM_CHAT_ID=paste-chat-id
ENV
```

```ini
# ~/.config/systemd/user/hydro-watchdog.service
[Unit]
Description=nft-monitor watchdog
After=network-online.target

[Service]
Type=oneshot
EnvironmentFile=%h/.config/hydro-watchdog.env
ExecStart=/usr/bin/python3 %h/.local/bin/nft_watchdog.py
SuccessExitStatus=1
```

```ini
# ~/.config/systemd/user/hydro-watchdog.timer
[Unit]
Description=Run the nft-monitor watchdog every 5 minutes

[Timer]
OnBootSec=2min
OnUnitActiveSec=5min

[Install]
WantedBy=timers.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now hydro-watchdog.timer
loginctl enable-linger "$USER"     # keep user timers running when you are logged out
journalctl --user -u hydro-watchdog.service -n 20   # read the last runs
```

The state flag lives in `~/.local/state/hydro-watchdog/`, not `/tmp`, so a reboot does not cause a repeat alert. Exit code 1 means "problems found" and is not treated as a failed unit.

**Option C — InfluxDB task (no extra server needed):**

If you use InfluxDB Cloud, a Flux task can run every 5 minutes and post to Telegram itself. Store the bot token and chat ID as InfluxDB secrets (**Load Data → Secrets**), not in the task text:

```flux
import "array"
import "http"
import "json"
import "influxdata/influxdb/secrets"

option task = {name: "nft-watchdog", every: 5m}

token = secrets.get(key: "TELEGRAM_TOKEN")
chat = secrets.get(key: "TELEGRAM_CHAT_ID")

// Count pump-current points from the node in the last 10 minutes.
recent = from(bucket: "hydroponics")
  |> range(start: -10m)
  |> filter(fn: (r) => r.node == "nft-monitor" and
       (r._measurement == "greens_pump_amps" or r._measurement == "ch4_pump_amps"))
  |> count()
  |> group()
  |> keep(columns: ["_value"])

// A zero row makes the sum 0 (not an empty table) when no data arrived.
n = union(tables: [recent, array.from(rows: [{_value: 0}])])
  |> sum()
  |> findColumn(fn: (key) => true, column: "_value")

status = if n[0] == 0 then
    http.post(
        url: "https://api.telegram.org/bot" + token + "/sendMessage",
        headers: {"Content-Type": "application/json"},
        data: json.encode(v: {chat_id: chat,
            text: "🔴 nft-monitor: no pump-current data for 10 min. Check WiFi, power and Home Assistant."}),
    )
else
    0

// Record each run; this also forces the alert expression to be evaluated.
array.from(rows: [{_time: now(), _measurement: "nft_watchdog", _field: "http_status", _value: status}])
  |> to(bucket: "hydroponics")
```

This task repeats the alert every 5 minutes until data returns. Use Option B if you want one alert per outage.

> **Minimum viable watchdog:** Even if you skip all of the above, set a Grafana alert on the pump-current panel to "Alert when no data for 10 minutes." This takes 2 minutes to configure and covers the silent blackout.

- ESPHome reconnects to WiFi by itself; `reboot_timeout: 0s` keeps it from rebooting in a loop while the router is down. Reconnect does not alert you — only the server-side watchdog does
- Place the ESP32 within strong WiFi range (test signal strength with a phone at the mounting location before installing). The `WiFi signal` sensor in the config shows it in dBm; aim for better than −70 dBm

### Pitfall 4 — Analog Sensor Noise on ESP32

**Problem:** The ESP32's built-in ADC (analog-to-digital converter) is noisy and non-linear near its ends. Raw readings from pH and EC boards wired to it fluctuate by ±10–20% reading-to-reading. That makes the data unusable and causes false dosing triggers in Tier 4.

**Prevention — put pH and EC on an ADS1115, never on the ESP32's own ADC.** `nft-monitor.yaml` already does this. The ESP32's internal ADC is used only for the two CT clamps (GPIO36 and GPIO39), where `ct_clamp` averages a 200 ms burst and a few percent of noise does not matter.

| | ESP32 internal ADC | ADS1115 external ADC |
|---|---|---|
| Resolution | 12-bit (4096 steps) | 16-bit (65536 steps) |
| Noise (typical) | ±15–30 mV | ±0.1–0.5 mV |
| Cost | Free (already on ESP32) | $5 (R90) |
| Interface | One ADC1 pin per signal | I2C (shared with the SHT31) |
| Used in nft-monitor for | CT clamps (GPIO36, GPIO39) | pH and EC, both tanks |

**ADS1115 wiring:**

| ADS1115 pin | Connects to |
|---|---|
| VDD | ESP32 3.3 V |
| GND | ESP32 GND |
| SCL | GPIO22 (shared I2C bus) |
| SDA | GPIO21 (shared I2C bus) |
| ADDR | GND (I2C address 0x48; the SHT31 is at 0x44) |
| A0 | Greens pH board OUT |
| A1 | Greens EC board OUT |
| A2 | CH4 pH board OUT |
| A3 | CH4 EC board OUT |

The probe boards are powered from 5 V; their OUT voltage stays inside 0–3.3 V, within the ADS1115's ±4.096 V gain range. Never let an input go above VDD + 0.3 V.

```mermaid
flowchart LR
    ESP["ESP32<br/>(3.3 V)"]
    ADS["ADS1115<br/>(I2C 0x48)"]
    GPH["Greens pH board<br/>SEN0161-V2"]
    GEC["Greens EC board<br/>DFR0300"]
    CPH["CH4 pH board<br/>SEN0161-V2"]
    CEC["CH4 EC board<br/>DFR0300"]

    ESP -->|"I2C SDA/SCL<br/>GPIO21/22"| ADS
    GPH -->|"OUT → A0"| ADS
    GEC -->|"OUT → A1"| ADS
    CPH -->|"OUT → A2"| ADS
    CEC -->|"OUT → A3"| ADS
```

**ESPHome YAML — the greens pH and EC channels from `nft-monitor.yaml`** (CH4 uses A2 and A3):

```yaml
i2c:
  sda: GPIO21
  scl: GPIO22
  scan: true

ads1115:
  - address: 0x48
    id: ads

sensor:
  - platform: ads1115
    multiplexer: A0_GND
    gain: 4.096
    id: greens_ph
    name: "Greens pH"
    update_interval: 30s
    unit_of_measurement: pH
    accuracy_decimals: 2
    filters:
      - calibrate_linear:
          - 1.50 -> 7.0   # your reading in pH 7.0 buffer
          - 2.03 -> 4.0   # your reading in pH 4.0 buffer
      - sliding_window_moving_average:
          window_size: 6
          send_every: 2

  - platform: ads1115
    multiplexer: A1_GND
    gain: 4.096
    id: greens_ec_raw
    name: "Greens EC (raw)"
    update_interval: 30s
    unit_of_measurement: mS/cm
    accuracy_decimals: 2
    filters:
      - calibrate_linear:
          - 0.0 -> 0.0
          - 0.70 -> 1.413   # your reading in the 1413 µS/cm solution
```

The pH board's voltage **rises as pH falls** (about 1.50 V at pH 7, 2.03 V at pH 4, a slope near −0.18 V per pH unit). The raw EC reading is then temperature-compensated in firmware: EC25 = EC / (1 + 0.02 × (T − 25)), with T in °C from that tank's DS18B20. Use EC25 for alerts and dosing.

> **Calibration note:** The `calibrate_linear` voltages shown are typical values only. You must do a two-point calibration with your own buffer solutions and record the voltage you measure at each point. Recalibrate pH every 2–4 weeks and EC every 4–8 weeks (Pitfall 1).

### Pitfall 5 — Over-Engineering Too Early

**Problem:** You spend 3 weekends building a Tier 4 auto-dosing system before you've grown a single plant. The system breaks, you don't understand why, and you can't tell if it's a hardware problem or a plant problem.

**Prevention:** Start at Tier 0 (manual) for your first 4–6 weeks. Understand how the system behaves. Then add Tier 1 (off-the-shelf). Add Tier 2 after your first harvest. Add Tier 3–4 in your second growing season. Each tier builds on knowledge from the previous one.

### Pitfall 6 — Corrosion

**Problem:** Metal contacts, bare copper wire, and cheap connectors corrode in the humid, acidic environment near a hydroponic reservoir. Connections fail silently.

**Prevention:**
- Use silicone-sealed connectors or heat-shrink-covered solder joints
- Keep all electronics in IP65 enclosures
- Use stainless steel or gold-plated sensor probes (pH probes have glass tips specifically for this reason)
- Inspect wiring connections every 2–3 months

### Pitfall 7 — Sensor Reading Garbage

**Problem:** A sensor returns obviously wrong values — pH reads -1 or 14, EC reads 0 despite nutrients being present, temperature reads -127°C, or the ultrasonic distance sensor reads its maximum range constantly. The dashboard shows nonsense data, and if automation is running, dosing pumps may react to phantom readings.

**Diagnosis:**

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| **pH reads -1 or 14** | Probe disconnected, cable break, or BNC connector corroded | Check BNC connection is fully seated; inspect cable for breaks; clean connector pins with isopropyl alcohol; replace probe if glass tip is cracked or dry-stored without storage solution |
| **pH reads fixed at 7.0 and never changes** | Probe dead (exhausted reference electrode) or signal wire shorted to ground | Try recalibrating with pH 4.0 and 7.0 buffers — if the probe cannot distinguish them, replace it. Typical probe lifespan: 12–18 months |
| **EC reads 0 despite nutrient solution present** | Probe not submerged, probe plates corroded/fouled, or cable break | Clean probe plates with soft brush + vinegar; ensure probe is fully submerged; check cable continuity with a multimeter |
| **EC reads extremely high (>10 mS/cm)** | Probe plates shorted (mineral deposit bridging them), or calibration lost | Clean probe plates thoroughly; recalibrate with standard solution; if persistent, replace probe |
| **Temperature reads -127°C** | DS18B20 sensor disconnected or wiring fault (this is the DS18B20 error code) | Check the 3-wire connection (VCC, GND, Data); ensure 4.7 kΩ pull-up resistor is present on Data line; both probes share GPIO27 — if both fail together, suspect the bus; replace sensor if wiring is confirmed correct |
| **Temperature reads +85°C constantly** | DS18B20 returning power-on reset value — not being read properly | The read is not completing; check the 4.7 kΩ pull-up and the 3.3 V supply at the probe end, and keep the `dallas_temp` update interval at 10 s or more (a 12-bit read takes 750 ms) |
| **Ultrasonic reads NaN or max range** | No echo received — sensor misaligned, obstructed, or wiring fault | Check sensor is pointing straight down at water surface; ensure no foam or turbulence; verify TRIG and ECHO wires are not swapped (greens GPIO16/17, CH4 GPIO18/19) and the 5 V echo divider is intact; test sensor outside the reservoir to confirm it works |
| **Ultrasonic reads a short, fixed distance** | Inside the JSN-SR04T blind zone, or an obstruction in front of the sensor | Mount the transducer at least 10 in (25 cm) above the full water line; check nothing within that distance of the face; ensure the mounting bracket is not reflecting the signal back. Remember ESPHome reports meters — the config multiplies by 100 to get cm |
| **All sensors reading 0 or NaN simultaneously** | Power supply issue, I2C bus locked up, or ESP32 crash/reboot loop | Check 3.3V and 5V power rails with a multimeter; power-cycle the ESP32; check the log (`esphome logs` in the container) for crash traces; if only the I2C devices (SHT31, ADS1115) fail, check SDA/SCL wiring and the `i2c` scan result at boot |

> **General rule:** If a sensor reads a physically impossible value, the problem is almost always **wiring, connectors, or a dead probe** — not your nutrient solution. Check the hardware before changing anything in your reservoir.


---


[↑ Back to TOC](#table-of-contents)

## 18. Upgrade Path — From Tier 1 to Tier 4

You don't need to commit to a tier upfront. The system is designed to grow incrementally.

| When | Step | What you gain | Cost |
|---|---|---|---|
| Month 1 (first grow) | Tier 0 (manual) | Learn the system: pH drift, EC behavior, pump reliability. Keep a paper logbook | $0 |
| Month 2 | Tier 1 (2 Shelly plugs + Govee H5179) | 24/7 air temperature alerts; pump power-draw history per loop; first patterns on your phone | +$65–$90 (R1,170–R1,620) |
| Months 3–4 (confident grower) | Tier 2 ESP32 node | Return-flow alarm per loop, pump current, solution temperature, tank level, air temperature and humidity; Home Assistant + InfluxDB + Grafana; Telegram alerts; the watchdog | +$112 (R2,016) |
| Season 2 | Tier 3 (pH + EC on both tanks) | Continuous water quality; EC25 temperature-compensated; season-to-season trends | +$184 (R3,312), +$55 (R990) for an optional Pi |
| Season 2–3 (tired of daily pH adjustments) | Tier 4 (dosing) | pH holds itself, with a 30 s max-on per dose and a flow interlock; you check the dashboard once a day and top up stock bottles weekly | +$79 (R1,422) |
| **Total over 2+ seasons** | | Equivalent to a mid-range commercial controller, but repairable, and you understand every part | **$440–$465 (R7,920–R8,370)**, or $495–$520 (R8,910–R9,360) with the Pi |

```mermaid
timeline
    title Upgrade path (cumulative cost)
    Month 1 : Tier 0 manual : $0
    Month 2 : Tier 1 off-the-shelf : $65–$90 (R1,170–R1,620)
    Months 3–4 : Tier 2 ESP32 node : $177–$202 (R3,186–R3,636)
    Season 2 : Tier 3 pH + EC : $361–$386 (R6,498–R6,948)
    Season 2–3 : Tier 4 dosing : $440–$465 (R7,920–R8,370)
```

---

[↑ Back to TOC](#table-of-contents)

## Summary — What Each Tier Gives You

| Capability | Tier 0 | Tier 1 | Tier 2 | Tier 3 | Tier 4 |
|---|---|---|---|---|---|
| Air temperature + humidity | 2×/day | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ |
| Solution temperature (both tanks) | 2×/day | 2×/day | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ |
| pH monitoring | 2×/day | 2×/day | 2×/day | 24/7 ✅ | 24/7 ✅ |
| EC monitoring (EC25) | 2×/day | 2×/day | 2×/day | 24/7 ✅ | 24/7 ✅ |
| Water level monitoring | Visual | Visual | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ |
| Pump power draw | Next check | 24/7 (cloud/HA alerts) | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ |
| Return-flow alarm (CRITICAL) | Next check | ❌ | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ |
| Light level tracking | ❌ | ❌ | Optional (BH1750) | Optional | Optional |
| Phone alerts | ❌ | ✅ | ✅ | ✅ | ✅ |
| Dashboard | ❌ | App only | Home Assistant / Grafana | Full Grafana | Full Grafana |
| Historical data | Paper log | App history | 30+ days | 30+ days | 30+ days |
| Automated pH dosing | ❌ | ❌ | ❌ | ❌ | ✅ |
| Automated EC dosing | ❌ | ❌ | ❌ | ❌ | Manual until separate A and B outputs exist (Section 7.3) |
| Automated cooling | ❌ | ❌ | ❌ | ❌ | Not in the BOM (Section 7.1 lists add-ons) |
| Daily time required | 10–15 min | 5–10 min | 5 min | 3–5 min | 1–2 min |

> The best automation system is the one you actually build. Start simple, learn, upgrade.

[↑ Back to TOC](#table-of-contents)

---

> **Previous:** [Guide 12 — Budget and Sourcing](12-budget-and-sourcing.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
