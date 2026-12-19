# Guide 13 — Budget-Friendly Automation and Data Logging
## Timers, Sensors, ESP32, Dashboards, and Alerts for Ebb & Flow

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)


Manual monitoring works. But Ebb & Flow systems carry a silent failure mode that makes continuous data logging more important than in almost any other hydroponics method: **timer failure causing permanent flooding.** In NFT, a pump failure dries the roots in 15–30 minutes — visible and bad, but quickly spotted. In E&F, a timer or pump stuck in the ON state floods the table continuously. Roots sit submerged in stagnant, oxygen-depleted solution. Root rot begins within 2–4 hours. By the time you notice, the plants look fine from above — the damage is invisible until it is catastrophic.

The primary automatic safety action is a stuck-ON cutoff. If the pump draws current for more than 50 minutes, any table float is still up 45 minutes after pump-off, any float stays up more than 75 minutes, or a float rises while the current clamp sees no pump draw (a dead clamp), cut pump power (Tier 1: the smart plug's auto-off; Tier 2+: the ESP32 opens the permit outlet). Roots rot in 2–4 hours when a flood does not end. A second timer that only restarts a pump which failed to start is a convenience. It is not the safety story.

This guide covers every level of E&F automation — from a $15 (R270) smart plug that confirms the pump is actually cycling, to a full ESP32-based sensor network with drain confirmation, flood-cycle logging, EC/pH dashboards, and dosing — in the same DIY spirit as the rest of the build. Prices below use $1 = R18, frozen 2026-10-03.

---

## Table of Contents

- [1. Why Automate?](#1-why-automate)
  - [1.1 The Problem with Manual-Only Monitoring](#11-the-problem-with-manual-only-monitoring)
  - [1.2 The E&F-Specific Risks Manual Monitoring Misses](#12-the-ef-specific-risks-manual-monitoring-misses)
  - [1.3 What Automation Adds](#13-what-automation-adds)
- [2. Automation Tiers Overview](#2-automation-tiers-overview)
- [3. Tier 0 — Manual Baseline](#3-tier-0--manual-baseline)
- [4. Tier 1 — Off-the-Shelf Smart Devices](#4-tier-1--off-the-shelf-smart-devices)
  - [Cost: $40–$86 | Skill: None | Time: 15–30 minutes to set up](#cost-4086--skill-none--time-1530-minutes-to-set-up)
  - [4.1 Smart Plug on the Pump — Flood Cycle Confirmation](#41-smart-plug-on-the-pump--flood-cycle-confirmation)
  - [4.2 Battery-Backup Digital Timer (Upgrade if Needed)](#42-battery-backup-digital-timer-upgrade-if-needed)
  - [4.3 WiFi Temperature and Humidity Logger](#43-wifi-temperature-and-humidity-logger)
  - [4.4 WiFi Camera (Optional)](#44-wifi-camera-optional)
  - [4.5 Tier 1 Summary](#45-tier-1-summary)
- [5. Tier 2 — ESP32 Sensor Node](#5-tier-2--esp32-sensor-node)
  - [Cost: $107 (R1,926) added to Tier 1 | Skill: Basic wiring, firmware flashing | Time: 3–5 hours](#cost-107-r1926-added-to-tier-1--skill-basic-wiring-firmware-flashing--time-35-hours)
  - [5.1 Why ESP32?](#51-why-esp32)
  - [5.2 E&F-Specific Tier 2 Sensor Additions](#52-ef-specific-tier-2-sensor-additions)
  - [5.3 Flood Cycle Counter Logic](#53-flood-cycle-counter-logic)
  - [5.4 Reservoir Level Sensor — Why It Is Critical in E&F](#54-reservoir-level-sensor--why-it-is-critical-in-ef)
  - [5.5 What the Tier 2 Node Does](#55-what-the-tier-2-node-does)
- [6. Tier 3 — Multi-Sensor Network + Dashboard](#6-tier-3--multi-sensor-network--dashboard)
  - [Cost: $108 (R1,944) added to Tier 2 | Skill: Moderate wiring, networking | Time: 6–12 hours](#cost-108-r1944-added-to-tier-2--skill-moderate-wiring-networking--time-612-hours)
  - [6.1 The Drain Confirmation Sensor — The Most Important E&F Sensor](#61-the-drain-confirmation-sensor--the-most-important-ef-sensor)
  - [6.2 Drain Confirmation Sensor — Float Switch](#62-drain-confirmation-sensor--float-switch)
  - [6.3 Additional Tier 3 Sensors](#63-additional-tier-3-sensors)
  - [6.4 Rain Sensor — An E&F-Specific Addition](#64-rain-sensor--an-ef-specific-addition)
  - [6.5 EC and pH Probes — Installation in E&F](#65-ec-and-ph-probes--installation-in-ef)
  - [6.6 Dashboard — Grafana + InfluxDB](#66-dashboard--grafana--influxdb)
- [7. Tier 4 — Automated Control](#7-tier-4--automated-control)
  - [Cost: $63–$69 (R1,134–R1,242) added to Tier 3 | Skill: Intermediate electronics, basic plumbing | Time: 12–18 hours](#cost-6369-r1134r1242-added-to-tier-3--skill-intermediate-electronics-basic-plumbing--time-1218-hours)
  - [7.1 What Tier 4 Automates](#71-what-tier-4-automates)
  - [7.2 Stuck-ON Cutoff — the Primary Safety Action](#72-stuck-on-cutoff--the-primary-safety-action)
  - [7.3 Automated pH Dosing — E&F Adaptation](#73-automated-ph-dosing--ef-adaptation)
  - [7.4 Automated EC Dosing in E&F — Media Salt Accumulation](#74-automated-ec-dosing-in-ef--media-salt-accumulation)
  - [7.5 Automated Dosing Full Flow](#75-automated-dosing-full-flow)
- [8. Sensor Reference — What to Measure and Why](#8-sensor-reference--what-to-measure-and-why)
  - [8.1 Complete E&F Sensor Matrix](#81-complete-ef-sensor-matrix)
  - [8.2 Sensor Priority Rationale for E&F](#82-sensor-priority-rationale-for-ef)
  - [8.3 Sensor Selection Tips](#83-sensor-selection-tips)
- [9. ESP32 Hardware Guide](#9-esp32-hardware-guide)
  - [9.1 Which ESP32 Board?](#91-which-esp32-board)
  - [9.2 ESP32 Pin Layout for E&F Sensor Node](#92-esp32-pin-layout-for-ef-sensor-node)
  - [9.3 Float Switch Wiring Detail](#93-float-switch-wiring-detail)
  - [9.4 Power Budget](#94-power-budget)
- [10. Wiring Diagrams](#10-wiring-diagrams)
  - [10.1 Tier 2 — Basic E&F Sensor Node](#101-tier-2--basic-ef-sensor-node)
  - [10.2 Tier 3 — Adding EC/pH Probes and Rain Sensor](#102-tier-3--adding-ecph-probes-and-rain-sensor)
  - [10.3 Tier 4 — Dosing Pumps (Low Voltage Only)](#103-tier-4--dosing-pumps-low-voltage-only)
- [11. Firmware and Software](#11-firmware-and-software)
  - [11.1 Firmware Options](#111-firmware-options)
  - [11.2 ESPHome — E&F Configuration](#112-esphome--ef-configuration)
  - [11.3 How the Cutoff Logic Works (and the Bug to Avoid)](#113-how-the-cutoff-logic-works-and-the-bug-to-avoid)
  - [11.4 Sending Data to InfluxDB](#114-sending-data-to-influxdb)
- [12. Data Storage and Dashboards](#12-data-storage-and-dashboards)
  - [12.1 Storage Options](#121-storage-options)
  - [12.2 E&F-Specific InfluxDB + Grafana Setup](#122-ef-specific-influxdb--grafana-setup)
  - [12.3 What 30 Days of E&F Data Shows You](#123-what-30-days-of-ef-data-shows-you)
- [13. Alerts and Notifications](#13-alerts-and-notifications)
  - [13.1 E&F Alert Priority Matrix](#131-ef-alert-priority-matrix)
  - [13.2 Notification Channels](#132-notification-channels)
  - [13.3 Telegram Bot — Recommended Setup](#133-telegram-bot--recommended-setup)
- [14. Using Your Data — Pattern Recognition](#14-using-your-data--pattern-recognition)
  - [14.1 Flood Cycle Duration Trending Longer](#141-flood-cycle-duration-trending-longer)
  - [14.2 Reservoir Level Dropping Faster Than Expected](#142-reservoir-level-dropping-faster-than-expected)
  - [14.3 EC Rising Between Full Reservoir Changes](#143-ec-rising-between-full-reservoir-changes)
  - [14.4 Drain Confirmation Failures — Pattern Analysis](#144-drain-confirmation-failures--pattern-analysis)
  - [14.5 Flood Count Inconsistencies](#145-flood-count-inconsistencies)
  - [14.6 VPD — Vapor Pressure Deficit and Flood Frequency](#146-vpd--vapor-pressure-deficit-and-flood-frequency)
- [15. Weatherproofing and Power](#15-weatherproofing-and-power)
  - [15.1 Enclosure for ESP32 and Wiring](#151-enclosure-for-esp32-and-wiring)
  - [15.2 Timer Weatherproofing — The #1 Field Failure](#152-timer-weatherproofing--the-1-field-failure)
  - [15.3 Float Switch Cable Weatherproofing](#153-float-switch-cable-weatherproofing)
  - [15.4 Power Options](#154-power-options)
- [16. Automation BOM by Tier](#16-automation-bom-by-tier)
  - [Tier 1 — Off-the-Shelf ($40–$86)](#tier-1--off-the-shelf-4086)
  - [Tier 2 — ESP32 Sensor Node ($107)](#tier-2--esp32-sensor-node-107)
  - [Tier 3 — Full Monitoring ($108, adds to Tier 2)](#tier-3--full-monitoring-108-adds-to-tier-2)
  - [Tier 4 — Automated Control ($63–$69, adds to Tier 3)](#tier-4--automated-control-6369-adds-to-tier-3)
  - [Combined Tier Totals](#combined-tier-totals)
- [17. Common Pitfalls](#17-common-pitfalls)
  - [Pitfall 1 — Float Switch Placed at Wrong Height](#pitfall-1--float-switch-placed-at-wrong-height)
  - [Pitfall 2 — Reservoir Level Read During a Flood](#pitfall-2--reservoir-level-read-during-a-flood)
  - [Pitfall 3 — Dosing During Active Flood Cycle](#pitfall-3--dosing-during-active-flood-cycle)
  - [Pitfall 4 — Timer Set to Wrong Flood Duration](#pitfall-4--timer-set-to-wrong-flood-duration)
  - [Pitfall 5 — Skip Calibration on Inline pH/EC Probes](#pitfall-5--skip-calibration-on-inline-phec-probes)
  - [Pitfall 6 — Ignoring Drain EC vs. Reservoir EC Drift](#pitfall-6--ignoring-drain-ec-vs-reservoir-ec-drift)
  - [Pitfall 7 — Alert Fatigue from Flood-Time False Alarms](#pitfall-7--alert-fatigue-from-flood-time-false-alarms)
  - [Pitfall 8 — A Stuck-OFF Restart Fighting the Stuck-ON Cutoff](#pitfall-8--a-stuck-off-restart-fighting-the-stuck-on-cutoff)
  - [Pitfall 9 — WiFi Outage Creates a Silent Monitoring Blackout](#pitfall-9--wifi-outage-creates-a-silent-monitoring-blackout)
  - [Pitfall 10 — Analog Sensor Noise Causing False Dosing Triggers](#pitfall-10--analog-sensor-noise-causing-false-dosing-triggers)
- [18. Upgrade Path — From Tier 1 to Tier 4](#18-upgrade-path--from-tier-1-to-tier-4)
  - [Upgrade Decision Flowchart](#upgrade-decision-flowchart)
- [Summary — What Each Tier Gives You](#summary--what-each-tier-gives-you)

## 1. Why Automate?

### 1.1 The Problem with Manual-Only Monitoring

Your E&F system generates data 24 hours a day. With manual monitoring you capture approximately two data points per day — a morning check and maybe an evening walk-past. That is 2 out of 1,440 minutes, or **0.14% observability.**

```mermaid
flowchart TD
    subgraph manual["WHAT MANUAL MONITORING SEES"]
        M1["📍 Morning check<br/>~08:00"]
        M2["📍 Evening check<br/>~18:00"]
        M1 -.->|"14 hours unobserved"| M2
    end

    subgraph actual["WHAT ACTUALLY HAPPENED — Ebb and Flow Flood Cycle"]
        T1["07:00 — Flood ON<br/>Table floods normally"]
        T2["07:20 — Flood OFF<br/>Table drains normally"]
        T3["12:00 — Flood ON<br/>Table floods normally"]
        T4["12:20 — Flood OFF<br/>DRAIN PARTIALLY BLOCKED<br/>2 in (5 cm) of water stays in the table"]
        T5["17:00 — Flood ON<br/>Another 2 in on top of<br/>the water that never left"]
        T6["17:20 — PUMP OFF<br/>The 1 in drain is still blocked<br/>Roots stay under water<br/>Pythium starts inside 2 to 4 hours"]
        T1 --> T2 --> T3 --> T4 --> T5 --> T6
    end

    M1 -. "missed" .-> T4
    M2 -. "just noticed<br/>— too late" .-> T6

    style T4 fill:#cc6600,color:#fff,stroke:#aa4400
    style T6 fill:#ff2222,color:#fff,stroke:#cc0000
    style manual fill:#1a1a2e,stroke:#4a4a8a,color:#ccc
    style actual fill:#1a2e1a,stroke:#4a8a4a,color:#ccc
```

The partial drain failure at 12:20 was invisible to both manual checks. A drain confirmation sensor would have flagged it at 13:05 (45 minutes after flood end with water still present in table). That is a 6-hour head start on resolving the issue before Pythium had time to establish.

### 1.2 The E&F-Specific Risks Manual Monitoring Misses

| Risk | Time to damage | Visible from above? | Manual check catches it? |
|---|---|---|---|
| Pump stuck ON — permanent flood | 2–4 hours | ❌ Leaves look fine initially | Only if you check during the stuck ON period |
| Drain partially blocked — residual water | 1–3 days | ❌ No visible sign | Only if you feel the LECA below the surface |
| Reservoir empty — incomplete floods | Hours to days | ❌ Plants may look fine (stored moisture in LECA) | Only if you check reservoir level |
| Timer failure — skipped flood cycles | Moist LECA holds 8–24 hours | Slight wilting is late | Only if you count cycles manually |
| EC accumulation in LECA between reservoir changes | Weeks | Leaf tip burn eventually | Only if you EC-test the LECA itself |
| Rain diluting open reservoir | Hours | ❌ | Only if you test EC after rain |

### 1.3 What Automation Adds

```mermaid
flowchart TD
    M["**Manual only**<br/>You know what the system looked like twice a day<br/>You react after damage is visible"]
    T1["**Tier 1** — Shelly plug + WiFi thermometer<br/>You know if the pump cycled every time it should<br/>On stuck-ON, the plug's own 50-min auto-off cuts pump power on the device, no cloud needed<br/>Frost and heat alerts at 03:00<br/>Notification-only is not enough: roots rot in 2–4 hours"]
    T2["**Tier 2** — ESP32 cutoff node + three table floats + listed relay outlet<br/>One drain-confirmation float per table<br/>Pump draw over 50 min, a float still up 45 min after pump-off, a float up over 75 min, or a float rising with no draw → the ESP32 opens the permit outlet and latches<br/>Runs on the ESP32 with WiFi down<br/>Reservoir level and flood count in real time"]
    T3["**Tier 3** — + EC/pH + dashboard<br/>EC and pH continuously<br/>Same on-device cutoff as Tier 2<br/>Nutrient drift and rain dilution on the dashboard"]
    T4["**Tier 4** — dosing<br/>EC and pH dose automatically, outside an active flood<br/>The cutoff is already there from Tier 2<br/>Check the dashboard daily, top up stock bottles weekly"]
    M --> T1 --> T2 --> T3 --> T4
```


---


[↑ Back to TOC](#table-of-contents)

## 2. Automation Tiers Overview

```mermaid
flowchart LR
    T0["**Tier 0**<br/>Manual only<br/><br/>Cost: $0<br/>─────────<br/>Manual pH/EC pen<br/>Manual temp check<br/>Paper logbook<br/><br/>Skill: None"]
    T1["**Tier 1**<br/>Off-the-shelf<br/>smart devices<br/><br/>Cost: $40–$86<br/>─────────<br/>Shelly plug on pump<br/>50-min auto-off on the plug<br/>WiFi thermometer<br/>Battery-backup timer<br/>Phone alerts<br/><br/>Skill: None"]
    T2["**Tier 2**<br/>Single ESP32<br/>sensor node<br/><br/>Cost: +$107<br/>─────────<br/>Float × 3 + listed relay outlet<br/>On-device stuck-ON cutoff<br/>Reservoir level sensor<br/>DS18B20 solution temp<br/>Flood cycle counter<br/>WiFi data upload<br/><br/>Skill: Basic wiring,<br/>flash firmware"]
    T3["**Tier 3**<br/>Multi-sensor network<br/>+ dashboard<br/><br/>Cost: +$108<br/>─────────<br/>All Tier 2 +<br/>EC/pH monitoring<br/>Rain sensor<br/>Grafana dashboard<br/>Historical trends<br/>Cutoff already required<br/><br/>Skill: Moderate<br/>electronics"]
    T4["**Tier 4**<br/>Automated<br/>control<br/><br/>Cost: +$63–$69<br/>─────────<br/>All Tier 3 plus<br/>Dosing pumps<br/>Stuck-ON cutoff<br/>already present<br/>Stuck-OFF restart<br/>is secondary<br/><br/>Skill: Intermediate<br/>electronics, plumbing"]

    T0 --> T1 --> T2 --> T3 --> T4
```

Each tier builds on the previous. You can pause at any tier and run the system indefinitely from there. Start at Tier 1 for your first season — understand the system behavior — then add complexity when you're ready.


---


[↑ Back to TOC](#table-of-contents)

## 3. Tier 0 — Manual Baseline

This is your current setup as documented in Guides 08 and 10. It works — but it requires discipline and physical presence, and has meaningful gaps for E&F specifically.

**What you already have:**
- Handheld pH pen (calibrated monthly)
- Handheld EC pen (calibrated monthly)
- Aquarium thermometer (reservoir water temp)
- Min/max thermometer (air temp)
- Paper logbook
- Visual inspection of table drain after each cycle

**What manual monitoring cannot tell you:**
- Whether the table drained fully between flood cycles (the single most important E&F data point)
- Whether the pump actually fired on schedule overnight
- Whether the reservoir level is sufficient for a complete flood
- Whether an overnight frost is approaching
- Whether afternoon sun spiked the solution temperature

**The one manual check that matters most in E&F:**

```
DAILY DRAIN CONFIRMATION CHECK (manual, Tier 0):

After the last flood cycle of the day (or ~30 min after it ends):
  1. Push your hand 2–3 in (5–8 cm) into the LECA in each table.
  2. The LECA should feel damp but not wet.
     No free liquid should collect in your palm.
  3. If free water is present 30+ min after flood end:
     → Drain fitting may be partially blocked
     → Standpipe may be seated incorrectly
     → Drain hose may have developed an uphill section
     → Address immediately — do not run another flood cycle
       until this is resolved.

This check takes 30 seconds and is the most important Tier 0
automation step in the entire E&F guide.
```


---


[↑ Back to TOC](#table-of-contents)

## 4. Tier 1 — Off-the-Shelf Smart Devices

### Cost: $40–$86 | Skill: None | Time: 15–30 minutes to set up

### 4.1 Smart Plug on the Pump — Flood Cycle Confirmation

**Recommended: Shelly Plug US (Gen 4 or Plus)** (about $15–$20 (R270–R360)). SA: Shelly Plus Plug S (230 V).

This is the most important Tier 1 addition for an E&F system. It does two jobs:

1. **It cuts a stuck-ON pump on the plug itself.** Shelly plugs have an **auto-off timer** that runs in the plug's own firmware. Once it is set, it needs no cloud, no app, and no WiFi.
2. **It logs pump power,** so you can see whether every flood actually happened.

**Program pump-on time = measured fill time + flood (max 42 min); the cutoff is 50 min.** Fill takes 9–12 minutes. The 15–30 minute flood is counted from when the overflow starts running. 50 minutes sits above the longest normal pump-on and far below the 2–4 hours it takes roots to rot.

Why the plug's own auto-off works here: the digital timer sits **upstream** and switches power to the plug. Every flood, the timer powers the plug up. With "power-on default: ON", the outlet turns on and the auto-off countdown starts. A normal flood ends at the timer before the countdown runs out. If the timer sticks ON, the plug turns the outlet off at 50 minutes and **stays off** until the timer next removes and restores power.

| Shelly setting | Value | Why |
|---|---|---|
| Power-on default | **ON** | Each timer "on" powers the plug up; it must start the pump |
| Auto-off | **On, 50 min** (3,000 s) | Above the longest normal pump-on (42 min) |
| Auto-on | Off | Never restart the pump from the plug |
| Firmware auto-update | Off | Update by hand, then re-check these settings |
| Power alert (optional) | Draw under 5 W during a scheduled flood | Missed flood. This alert needs the Shelly cloud or Home Assistant; the cutoff does not |

> **Do not rely on app "if this, then that" scenes for the cutoff.** Rules in the Tapo, Kasa, or Smart Life apps can run in the cloud, so a WiFi or internet outage disables them. Use a setting the plug enforces locally. Also check the model: the **Tapo P110 is the EU/UK plug; the US model is the P115.** Tapo plugs offer an auto-off timer, but confirm it works with the plug offline before you trust it.

**Expected power pattern (3 floods a day, 30-minute pump-on):**

| Time | 06:00 | 07:00–07:30 | 08:00 | 12:00–12:30 | 13:00 | 17:00–17:30 | 18:00 |
|---|---|---|---|---|---|---|---|
| Pump | off | **on** | off | **on** | off | **on** | off |
| Watts | 0 W | ~35 W | 0 W | ~35 W | 0 W | ~35 W | 0 W |

**Cutoff and alert conditions:**

| Condition | Meaning | Action |
|---|---|---|
| Pump draw continuous for more than 50 min | Timer stuck ON: the #1 silent E&F killer, a flood that never ends | **Plug auto-off cuts power on the device**, then you get the alert if the plug is online |
| No draw at a scheduled flood (0 W for 5 min) | Pump, timer, or power failure | Alert (cloud/HA) |
| Draw 50% below normal during a flood | Impeller wear or a blocked intake | Alert (cloud/HA) |

**Setup:**
- Wiring order: **GFCI outlet (SA: 30 mA earth-leakage) → digital timer → Shelly plug → pump.** The timer decides when the pump may run. The plug cuts it if it runs too long.
- Set the table above in the Shelly app or its local web page. Then unplug the timer's input for 30 seconds and confirm the settings survive.
- Commissioning test: program one 55-minute pump-on, watch the plug turn the pump off at 50 minutes with the timer still on, then restore your normal program.

### 4.2 Battery-Backup Digital Timer (Upgrade if Needed)

If your current timer does not have battery backup, this is the first $12–$16 (R216–R288) you spend on automation. See Guide 12, Section 2.6 for the full argument. No additional setup — simply replace the existing timer with one that retains its program through a power cut.

**Test procedure:**
1. Program your flood schedule.
2. Unplug the timer from the wall for 30 seconds.
3. Re-plug.
4. Confirm the program is unchanged.
5. If the program reverted to factory defaults: the timer does not have true battery backup — replace it.

### 4.3 WiFi Temperature and Humidity Logger

**Recommended: Govee H5179 (WiFi)** (~$25 (R450))

The cheaper Govee H5075 is **Bluetooth only**. It logs to your phone when you are near it, but it cannot send a remote frost alert without a Govee WiFi hub. Buy the H5179, or the H5075 plus a hub.

| Item | E&F guidance |
|---|---|
| Placement | Table frame, shaded side, at plant height (~36 in / 90 cm). Not in direct sun (reads high). Not directly above the reservoir (reads warm and humid) |
| Air alerts | High > 86°F (30°C), low < 37°F (3°C), humidity > 85% |
| Reservoir temperature | Keep the Tier 0 aquarium thermometer in the tank, or move up to the Tier 2 DS18B20. Act above 77°F (25°C) (Pythium and low dissolved oxygen); growth slows below 50°F (10°C) |
| Why it matters in E&F | Warm solution carries less dissolved oxygen. The dry period between floods is the roots' oxygen recovery time. Warm solution and too many floods mean the roots never recover |

### 4.4 WiFi Camera (Optional)

A cheap WiFi camera (~$20–$30, e.g., Wyze Cam, TP-Link Tapo C100) pointed at the system gives you:
- Visual confirmation that all three tables are flooding and draining (you can see the surface change between dry LECA and flooded)
- Remote check of plant health without visiting the system
- Time-lapse documentation of crop growth
- Night-vision view for nocturnal pest detection (slugs, snails)

For E&F specifically, a camera angled at the reservoir shows the return flow after each flood. With no check valve, the tables drain back down the same 1 in (25 mm) fill line, so you can see whether solution is actually returning.

### 4.5 Tier 1 Summary

| Device | Cost | E&F-specific value |
|---|---|---|
| Shelly Plug US (auto-off 50 min, power-on default ON) | $15–$20 (R270–R360) | **On-device stuck-ON cutoff**; flood cycle log; missed-flood alert |
| Govee H5179 WiFi thermo-hygrometer | $25 (R450) | 24/7 air temperature and humidity; frost and heat alerts |
| Battery-backup digital timer (if not already owned) | $12–$16 (R216–R288) | Keeps the program through a power cut |
| WiFi camera (optional) | $25 (R450) | Visual flood and return check; pest detection |
| **Tier 1 total** | **$40–$86 (R720–R1,548)** | |


---


[↑ Back to TOC](#table-of-contents)

## 5. Tier 2 — ESP32 Sensor Node

### Cost: $107 (R1,926) added to Tier 1 | Skill: Basic wiring, firmware flashing | Time: 3–5 hours

### 5.1 Why ESP32?

The ESP32 is a $5–$8 microcontroller with built-in WiFi, dozens of GPIO pins, low power consumption, and a massive open-source ecosystem. It outperforms Arduino (no WiFi), Raspberry Pi (overkill and power-hungry), and commercial IoT sensors (expensive, locked ecosystems) for this use case.

| | Arduino Uno | ESP32 | Raspberry Pi 4 |
|---|---|---|---|
| Cost | $5–$25 | $5–$8 | $35–$75 |
| WiFi built-in | ❌ | ✅ | ✅ |
| Analog inputs | 6 | Up to 18 | 0 (needs ADC) |
| Power use | ~50 mA | ~80 mA active, ~10 µA sleep | ~600 mA always on |
| Outdoor suitability | Good | Best | Poor (heat sensitivity) |
| OTA firmware update | ❌ | ✅ | ✅ |

**Verdict:** the ESP32 is the best fit for an E&F cutoff and sensor node.

### 5.2 E&F-Specific Tier 2 Sensor Additions

The Tier 2 node is the **on-device cutoff** in [`firmware/ef-cutoff.yaml`](../../firmware/ef-cutoff.yaml) (Section 11.2). It differs from NFT in three ways:
1. **Three drain-confirmation floats** (one per table) plus a **pump permit relay outlet**. If pump draw runs past 50 minutes, any float is still up 45 minutes after pump-off, any float stays up over 75 minutes, or a float rises while the clamp sees no draw, the ESP32 opens the permit outlet and latches. The last two checks do not trust the clamp, so a dead clamp cannot hide a stuck pump. This is required at Tier 2, not deferred to dosing.
2. **Reservoir level sensor** is high priority (a low reservoir means an incomplete flood, and below the 40 US gal line the pump draws air).
3. **Flood cycle counter** confirms the timer is actually firing. NFT does not need it because the NFT pump runs continuously.

| Sensor / actuator | Measurement / action | E&F priority | Cost |
|---|---|---|---|
| Float switch × 3 | Drain confirmation per table, wired fail-safe | **CRITICAL** | $12 (R216) |
| Listed relay outlet (Digital Loggers IoT Relay; SA: an approved DIN-rail relay in an enclosure, fitted by an electrician) | Pump permit: "normally OFF" outlet, energized by the ESP32 | **CRITICAL** | $32 (R576) |
| SCT-013-000 clamp CT + 10x AC line splitter + burden/bias parts | Pump current (flood start/stop, stuck-ON timing) | **CRITICAL** | $24 (R432) |
| DS18B20 waterproof probe | Solution temperature | HIGH | $3 (R54) |
| JSN-SR04T waterproof ultrasonic | Reservoir level | HIGH | $5 (R90) |

**Total sensor + cutoff cost: ~$76 (R1,368)**, plus the ESP32, box, and power supply in Section 16.

> **Mains safety.** No mains conductor enters the ESP32 box. The ESP32 drives only the low-voltage input of a **listed** relay outlet, and it measures current with a **clamp-on** CT that never touches a conductor. Do not use a hobby relay board or an ACS712 module on mains inside the ESP32 box: their creepage distances and screw terminals are not rated for an outdoor, wet location. In SA, mains wiring is work for a registered electrician.

### 5.3 Flood Cycle Counter Logic

The flood cycle counter is the key Tier 2 feature unique to E&F automation. It counts pump-on events per day and alerts if fewer than the expected number occur.

```mermaid
flowchart TD
    CT["Clamp CT on the pump's 10x line-splitter loop<br/>Pump ~35 W (25–45 W): 0.2–0.4 A at 120 V<br/>SA 230 V: 0.1–0.2 A"] --> R{"Current above 0.10 A<br/>(SA: 0.05 A)<br/>for 10 s?"}
    R -- yes --> ON["Pump running<br/>floods_today + 1<br/>start stuck-ON clock"]
    R -- "no, for 60 s" --> OFF["Pump stopped<br/>start 45-min drain clock"]
    ON --> S{"Running more than 50 min?"}
    S -- yes --> CUT["Open permit outlet, latch<br/>CRITICAL: pump ran over 50 min"]
    MID["Local date changes (SNTP time)<br/>floods_today = 0"]
    A1{"09:00: floods_today = 0?"} -- yes --> W1["Alert: morning flood not detected"]
    A2{"18:00: floods_today < 2?"} -- yes --> W2["Alert: flood count low"]
```

The stuck-ON check and the counter run on the ESP32. The 09:00 and 18:00 count checks run on the dashboard or Home Assistant (Section 13), because only they know your schedule.

### 5.4 Reservoir Level Sensor — Why It Is Critical in E&F

In NFT, the reservoir level slowly drops over days and weeks as solution is consumed. The system still runs — just at lower levels — until the pump eventually draws air. In E&F, a low reservoir means the pump floods the tables with less than the required volume: the LECA bed is only partially flooded. Roots in the upper bed never reach moisture. The plant looks healthy until it suddenly wilts. The difference is that in E&F, the flood/drain cycle creates a discrete event where a low reservoir has an immediate consequence (underflooding) rather than a gradual one.

**One threshold set, measured between floods** (all three tables drained, all solution back in the tank):

| Volume in the tank | Of a 45 US gal fill | State | Action |
|---|---|---|---|
| 42 US gal (159 L) or more | 93% or more | Normal | Top up within 1–2 days |
| Under 42 US gal (159 L) | under 93% | **Warning** | Top up today |
| Under 40 US gal (151 L), the marked minimum line | under 89% | **CRITICAL — stop** | Halt dosing; top up before the next flood. The three tables take 26–32 US gal (98–121 L) per flood, so below this line the pump can draw air mid-flood |

Why so tight: the tank has to hold the tables' flood volume plus enough to keep the pump covered. A 45 US gal (170 L) fill gives only about 5 US gal (19 L) of working margin above the 40 US gal line. In a heatwave (2–5 US gal / 8–19 L a day of water loss) that is one to two days. Readings taken **during** a flood are always low and are ignored (Pitfall 2).

### 5.5 What the Tier 2 Node Does

| On the ESP32 | Sent to Home Assistant / the dashboard |
|---|---|
| Pump current (every 5 s), pump running state, flood counter | `pump_current`, `pump_running`, `floods_today` |
| Three table floats (water up / down) | `table1_up`, `table2_up`, `table3_up` |
| Solution temperature (every 60 s) | `solution_temp` |
| Reservoir air gap (every 60 s) | `reservoir_gap_cm` |
| **Stuck-ON, drain, float-time and CT-fault checks (every 5 s) → open permit and latch** | `cutoff_latched`, cutoff state text, "CT fault" |

| Alert (Telegram / email, Section 13) | Level |
|---|---|
| Cutoff latched (pump over 50 min; a table not drained; a float up over 75 min; or a float rising with no pump draw, which means a CT fault) | **CRITICAL** |
| CT fault (current reading missing for 1 min) | **CRITICAL** — checks 3 and 4 still protect the tables |
| Low-reservoir hold: under 40 US gal (151 L) between floods; the permit is held OFF until 42 US gal (159 L) | **CRITICAL** |
| Reservoir sensor fault (no level reading for 3 min; no hold is possible) | Warning |
| Reservoir under 42 US gal (159 L) between floods | Warning |
| Node offline for 10 min | **CRITICAL** — the cutoff still runs, but you are blind |
| Solution above 77°F (25°C) or below 50°F (10°C) | Warning |
| Air below 37°F (3°C) | Warning (frost) |
| Daily flood count below schedule | Warning |


---


[↑ Back to TOC](#table-of-contents)

## 6. Tier 3 — Multi-Sensor Network + Dashboard

### Cost: $108 (R1,944) added to Tier 2 | Skill: Moderate wiring, networking | Time: 6–12 hours

### 6.1 The Drain Confirmation Sensor — The Most Important E&F Sensor

The three table floats are the sensors behind the primary safety action. It answers one question: is the bed still full after the pump should be off?

**Why this matters more than pH or EC sensors:**

A pump stuck ON, or a 1 in (25 mm) drain that does not empty, holds roots under water. Root rot starts in 2–4 hours. The plant still looks fine from above. The action is not another alert you might sleep through. If a float is still up 45 minutes after pump-off, or up for more than 75 minutes in all, the ESP32 opens the pump permit outlet and latches it open.

### 6.2 Drain Confirmation Sensor — Float Switch

A float switch opens or closes depending on whether it is under water. Mount one in each flood table, low in the bed — about 1½ in (3–4 cm) above the floor. That is below the 4¼ in (11 cm) standpipe, so the float is up during a real flood, and down once the 1 in drain has emptied the bed. Keep a pocket in the 5 in (13 cm) LECA clear so the float can move.

```mermaid
flowchart TD
    subgraph table["FLOOD TABLE — cross-section view"]
        TOP["─── table wall top ───────────────"]
        LECA["── LECA bed, 5 in (13 cm) ──"]
        SP["── STANDPIPE, 4.25 in, about 0.75 in below the LECA ──"]
        FS["FLOAT SWITCH<br/>about 1.5 in above the floor<br/>Up = water still there<br/>Down = drained"]
        DRAIN["─── table floor / drain port ────"]
    end
    ESP["ESP32<br/>monitors float switch state"]

    FS -->|"signal wire"| ESP
    ESP -->|"float still up 45 min after pump-off,<br/>or up over 75 min"| ALERT["OPEN THE PUMP PERMIT OUTLET AND LATCH<br/>Then alert: table not drained<br/>Check the 1 in fill/drain line and the 1.5 in standpipe"]

    style FS fill:#1a3a5a,stroke:#4a8aaa,color:#aaddff
    style ALERT fill:#3a1a1a,stroke:#aa4a4a,color:#ffaaaa
```

**Float switch specification:**
- Type: a two-wire float switch you can mount so the contact is **closed when the float is down** (table dry). Most PP side-mount floats are reversible: flip the float on its stem to swap open and closed.
- Wiring (fail-safe): float contact between the GPIO and GND, internal pull-up on. Down (dry) = closed = LOW. Up (water), a cut wire, or an unplugged connector = open = HIGH = **"water up"**. A broken wire therefore trips the drain check instead of hiding a flood.
- Rating: low-voltage contact (the ESP32 puts 3.3 V and well under 1 mA through it)
- Material: PP or HDPE body (food safe, nutrient solution resistant)
- Mounting: drill a small hole in the table wall at the target height; feed cable through a waterproof gland; seal around gland with pond-safe silicone
- Cost: $3–$6 each ($12 (R216) for three tables in the Section 16 BOM)

**Drain confirmation logic** (runs on the ESP32 every 5 seconds; see [`firmware/ef-cutoff.yaml`](../../firmware/ef-cutoff.yaml)):

```mermaid
flowchart TD
    OFF["Pump draw stops<br/>(clamp CT under 0.10 A for 10 s)"] --> ARM["Arm the drain check<br/>pump_off_at = now"]
    ARM --> W{"45 min since pump-off,<br/>and the pump has not started again?"}
    W -- "pump starts first<br/>(next flood)" --> CANCEL["Check cancelled;<br/>a new one arms at the next pump-off"]
    W -- yes --> F{"Any table float up<br/>(or its wire open)?"}
    F -- no --> OK["Drain confirmed. Log it.<br/>Normal tables empty within 20 min"]
    F -- yes --> TRIP["Open the permit outlet and latch<br/>CRITICAL alert: table N not drained"]
    TRIP --> RESET["Fix the drain, then press 'Reset cutoff'.<br/>Reset is refused while any float is up"]
```

The check is evaluated **once, 45 minutes after pump-off**, and only while the pump is still off. A float that is up during a flood, or during the normal 20-minute drain, never trips it. The old "float submerged while the pump should be off" rule tripped on every normal drain, because a bed takes up to 20 minutes to empty.

### 6.3 Additional Tier 3 Sensors

| Sensor | Measurement | E&F-specific note | Cost |
|---|---|---|---|
| ADS1115 16-bit ADC (I2C, GPIO21/22) | Reads the pH and EC boards | The ESP32's own ADC is too noisy for pH | $5 (R90) |
| DFRobot SEN0161-V2 | Solution pH (continuous) | Read only between floods (6.5) | $35 (R630) |
| DFRobot DFR0300 | Solution EC (continuous), compensated to 25°C | Place in the sensor cell after the pump | $45 (R810) |
| SHT31 (I2C) | Air temperature and humidity | Shares the I2C bus; no extra GPIO | $5 (R90) |
| Rain sensor (FC-37 or equivalent) | Rain detected (binary) | Open E&F tables can accumulate rain — triggers EC dilution alert | $3 (R54) |

### 6.4 Rain Sensor — An E&F-Specific Addition

Unlike covered NFT channels, E&F flood tables are open-topped horizontal surfaces. During heavy rain, significant volumes of rainwater accumulate in the LECA bed. This dilutes the nutrient solution in the table and — if rain persists long enough to overflow through the drain fitting — dilutes the reservoir.

Heavy rain also reaches the cutoff. 2 in (5 cm) of rain on the three 4 × 2 ft tables is about 30 US gal (114 L), and it runs back into the reservoir. A downpour, or hand watering a table, can also lift a table float. If the float stays up 3 minutes or more, more than 15 minutes after pump-off, the node reads it as a flood the clamp CT did not see and latches reason 4. Press **Reset cutoff** once the float is down. Water the tables by hand only within 15 minutes of a pump-off, or expect the trip.

The rain sensor triggers an EC check reminder rather than an automated action:

```
RAIN SENSOR LOGIC:

IF rain_sensor = WET for > 10 minutes:
  → LOG: "Rain event detected at [timestamp]"
  → SEND NOTIFICATION: "Rain detected. Check reservoir EC
    after rain stops and adjust if EC has dropped > 0.2 mS/cm."
  → Record rain event duration

After rain stops:
  → WAIT 30 minutes (allow drainage)
  → IF automated EC monitoring (Tier 3+):
    Compare current EC to pre-rain EC
    IF EC drop > 0.2 mS/cm: ALERT "EC diluted by rain — top up nutrients"
```

### 6.5 EC and pH Probes — Installation in E&F

Inline EC and pH probes are placed in a sensor cell on the reservoir outflow line — the same position as NFT systems. Place the sensor cell between the pump output and the supply T-splitter so all solution passes the probes before entering the tables.

```mermaid
flowchart TD
    RES["Reservoir, 45 US gal (170 L)"]
    PUMP["Submersible pump<br/>250 US gph (950 L/h)"]
    CELL["Sensor cell<br/>(1¼ in / 32 mm PVC tee)<br/>EC probe ●<br/>pH probe ●<br/>Temp probe ●"]
    SPLIT["Supply manifold<br/>(splits to all three tables)"]
    T1["Table 1<br/>1 in fill/drain bulkhead"]
    T2["Table 2<br/>1 in fill/drain bulkhead"]
    T3["Table 3<br/>1 in fill/drain bulkhead"]

    RES --> PUMP --> CELL --> SPLIT
    SPLIT --> T1
    SPLIT --> T2
    SPLIT --> T3
    T1 -.->|"pump off: drains back<br/>down the same line"| SPLIT
    T2 -.-> SPLIT
    T3 -.-> SPLIT
    T1 -.->|"overflow standpipe<br/>during the flood"| RES
    T2 -.->|"overflow"| RES
    T3 -.->|"overflow"| RES

    style CELL fill:#1a1a3a,stroke:#4a4a8a,color:#aaaaff
```

> **E&F probe monitoring note:** In E&F systems, EC and pH data is most useful between flood cycles — when the solution in the reservoir has stabilized after the previous flood return. During an active flood (pump running), turbulence and root zone interaction can cause short-term EC and pH fluctuations. Your firmware should flag active-flood periods and either discard those readings or display them separately from the stable reservoir readings.

### 6.6 Dashboard — Grafana + InfluxDB

The recommended free stack:

```mermaid
flowchart LR
    subgraph nodes["ESP32 nodes"]
        S["Sensors<br/>read data<br/>(every 60s)"]
    end
    subgraph db["InfluxDB Cloud"]
        I["Time-series<br/>database<br/>(free tier)"]
    end
    subgraph dash["Grafana Cloud"]
        G["Dashboard<br/>charts<br/>alerts<br/>(free tier)"]
    end

    S -->|"HTTP POST<br/>every 60s"| I
    I <-->|"query"| G

    subgraph options["Options for running the stack"]
        A["A) InfluxDB Cloud + Grafana Cloud<br/>(free tiers — zero hardware — recommended)"]
        B["B) Raspberry Pi — local only<br/>(no internet dependency)"]
        C["C) ESP32 hosts simple web page<br/>(local access only, no history)"]
    end
```

**E&F-specific dashboard panels:**

```
RECOMMENDED GRAFANA PANELS FOR E&F:

Panel 1: FLOOD CYCLE TIMELINE (last 24h)
  → Bar chart: each flood cycle shown as a block
  → Expected: 3–4 bars per day at scheduled times
  → Missing bar = missed flood (timer/pump failure)
  → Bar longer than 50 min = the cutoff tripped (stuck-ON)

Panel 2: RESERVOIR LEVEL (last 7 days)
  → Line chart in US gal (computed from the ultrasonic air gap)
  → Daily consumption rate visible
  → Top-up events visible as sudden level increase
  → Warning line at 42 US gal (159 L), critical line at 40 US gal (151 L),
    read between floods only (Section 5.4)

Panel 3: DRAIN CONFIRMATION STATUS (last 24h)
  → Per-table green/red indicator
  → Table 1 drain confirmed / not confirmed
  → Table 2 drain confirmed / not confirmed
  → Table 3 drain confirmed / not confirmed

Panel 4: SOLUTION TEMPERATURE (last 7 days)
  → Line chart with DANGER threshold at 77°F (25°C)

Panel 5: EC and pH (last 7 days)
  → Dual line chart with target band shading

Panel 6: RAIN EVENTS (last 30 days)
  → Event markers showing rain detection and
    associated EC level post-rain

Panel 7: ALERT LOG
  → Timestamped list of all alerts triggered
```


---


[↑ Back to TOC](#table-of-contents)

## 7. Tier 4 — Automated Control

### Cost: $63–$69 (R1,134–R1,242) added to Tier 3 | Skill: Intermediate electronics, basic plumbing | Time: 12–18 hours

### 7.1 What Tier 4 Automates

| Function | How it works | Components | Cost |
|---|---|---|---|
| **pH auto-dosing** | Peristaltic pump dispenses pH Down/Up when pH drifts | Peristaltic pump + relay + pH probe | $25–$40 |
| **EC auto-dosing** | Peristaltic pump dispenses nutrient concentrate when EC drops | Peristaltic pump + relay + EC probe | $25–$40 |
| **Stuck-ON cutoff** | Already required from Tier 2: draw over 50 min, a float up 45 min after pump-off, a float up over 75 min, or a float rising with no draw → open the permit outlet and latch. Tier 4 does not add this | Float × 3, clamp CT, listed relay outlet (Tier 2 BOM) | already in Tier 2 |
| **Stuck-OFF restart** | Secondary, and not built in this guide. A missed flood is tolerable (moist LECA buffers 8–24 hours). Any backup timer must feed the pump **through the same permit outlet** | Not the safety device | — |
| **Remote pump control** | Manually fire a flood from the phone | Tier 1 Shelly plug (its 50-min auto-off still applies) | $0 (existing plug) |
| **Cooling fan** | Fan blows across reservoir surface when temp > 77°F (25°C) | 12 V fan on the spare low-voltage dosing channel | $6 (R108) |
| **Reservoir auto top-up** | Float valve or solenoid opens water supply when level drops | Float valve or solenoid + level sensor | $15–$25 |

### 7.2 Stuck-ON Cutoff — the Primary Safety Action

The failure that rots roots is a pump that stays on. Root rot starts in 2–4 hours. The outdoor timer is already a digital 1-minute timer in a weatherproof box. Automation adds one action on top of that timer, on the ESP32 itself: open the pump permit outlet and latch it open.

**Program pump-on time = measured fill time + flood (max 42 min); the cutoff is 50 min.**

```mermaid
flowchart LR
    GFCI["GFCI outlet<br/>(SA: 30 mA earth-leakage)"] --> TIMER["Digital flood timer<br/>(decides WHEN)"]
    TIMER --> PERMIT["Listed relay outlet<br/>'normally OFF' outlet<br/>(pump permit)"]
    PERMIT --> PUMP["Submersible pump"]
    ESP["ESP32 GPIO26<br/>restore_mode: ALWAYS_OFF"] -->|"low-voltage input"| PERMIT
    CT["Clamp CT on the pump line"] --> ESP
    FL["Table floats × 3"] --> ESP
```

| Trip | Condition | Why it cannot fire on a normal flood |
|---|---|---|
| 1 — Stuck-ON | Pump draw continuous for more than **50 min** | Longest normal pump-on is 42 min |
| 2 — Drain fault | Any float up (or its wire open) **45 min after pump-off**, before the next flood; or any float already up when the next flood's draw starts (only after a pump-off has been seen since boot) | Beds empty within 20 min of pump-off; floods are hours apart. A reboot mid-flood does not count as "already up" |
| 3 — Float up too long | Any float up **continuously for more than 75 min**, whatever the CT reads; or a float up at **3 boots in a row** without 75 min of dry uptime in between | Fill + flood + drain is about 62 min at most. The boot count stops a reboot loop from restarting the 75-minute count forever |
| 4 — CT fault | A float rises on a table that has been dry for 5 min while the CT has seen **no draw for 15 min**, and stays up **3 min** | During a real flood the CT sees the pump before water reaches a float. The 3 min lets rain or hand watering drain off |

| Hold (not latched) | Condition | Releases |
|---|---|---|
| Low reservoir | Pump off, tables dry 5 min, "Reservoir volume" under **40 US gal (151 L)** | Automatically at **42 US gal (159 L)** or more. A missing reading (NaN) never holds; it raises "Reservoir sensor fault" |

The hold stops a flood from pulling the tank below the pump intake, as the design constants require. It is not a latch: top up and the next flood runs. A flood that is already running is never cut by the hold, because it is only judged between floods.

Trips 3 and 4 do not use the clamp CT. A CT that is unplugged, has a cut lead, or has lost its 1.65 V bias reads about 0 A. Without them, the pump would never count as "running", trip 1 would never start, and a stuck-ON timer could flood forever. A CT reading that goes missing (NaN) for a minute also raises the **CT fault** alert.

- **Fails safe.** The permit outlet only powers the pump while the ESP32 holds it on. A crashed, rebooting, or unpowered ESP32 means no pump power. A missed flood is tolerable; moist LECA buffers 8–24 hours.
- **Latches.** The latch is stored in flash (`restore_value: true`) and written immediately (`global_preferences->sync()`), so a reboot or power cut does not clear it, even one seconds after the trip. Press **Reset cutoff** once the drain is fixed; the reset is refused while any float is up.
- **No network needed.** WiFi and Home Assistant only carry the alert and the reset button. `reboot_timeout: 0s` stops the node from rebooting when they are away.
- **The ESP32 is not the timer.** It never starts a flood. Any backup timer must also feed the pump through the permit outlet, never around it.

A second path that only starts a pump which failed to start is useful, and it is secondary. It does not stop a flood that never ended.

### 7.3 Automated pH Dosing — E&F Adaptation

pH dosing logic is largely the same as NFT (see NFT Guide 13, Section 7.2 for full detail), but with two E&F-specific rules:

```
E&F pH DOSING SAFETY INTERLOCKS (additions beyond standard rules):

1. NEVER dose during an active flood cycle:
   IF flood_active == TRUE → hold all dosing
   Reason: Solution turbulence during flooding causes inaccurate pH reads.
   Wait until flood ends and reservoir has restabilized (5 min post-flood).

2. CHECK DRAIN CONFIRMATION before dosing:
   IF table_float[ANY] == SUBMERGED (table not drained) → hold dosing
   Reason: Undrained table means solution volume is split between
   reservoir and table. EC and pH readings are unrepresentative.
   Dosing against partial-volume readings causes overshooting.

3. MINIMUM RESERVOIR LEVEL for dosing:
   IF reservoir < 40 US gal (151 L) between floods → halt all dosing
   Reason: Reservoir volume too small for reliable EC/pH calculations.
   Low volume = large dose effect = easy to overshoot.
```

### 7.4 Automated EC Dosing in E&F — Media Salt Accumulation

E&F EC dosing has one additional complexity not present in NFT: **salt accumulation in the LECA media between flood cycles.** LECA is porous and retains nutrient solution. Over many flood cycles, salt concentration in the LECA pores can exceed reservoir EC — especially in the upper layers that receive less frequent wetting.

```
EC MEDIA DRIFT MONITORING:

Standard EC probe (in sensor cell) reads RESERVOIR EC.
Media EC (EC within the LECA pores) can diverge from reservoir EC over weeks.

Symptoms of media salt accumulation:
  - Reservoir EC appears stable or normal
  - Plants show mild leaf tip burn (nutrient burn from concentrated media)
  - EC probe reads normal but plants show high-EC stress symptoms

Detection method (Tier 3+ manual check, monthly):
  1. After a flood cycle, collect 50mL of drain water from the drain hose
     before it re-enters the reservoir.
  2. Test EC of this drain water with your handheld pen.
  3. Compare to reservoir EC.

RESULT INTERPRETATION:
  Drain EC ≈ Reservoir EC:   Good — media EC matches reservoir
  Drain EC > Reservoir EC +0.3:  Salt accumulating in media
     Action: Run 2–3 "flush cycles" with plain pH-adjusted water
             to wash salts from LECA before next nutrient refill
  Drain EC > Reservoir EC +0.8:  Significant salt accumulation
     Action: Full media flush + reservoir change this week
```

### 7.5 Automated Dosing Full Flow

```mermaid
flowchart TD
    subgraph sensors["SENSORS"]
        PH["pH probe<br/>(reservoir sensor cell)"]
        EC["EC probe<br/>(reservoir sensor cell)"]
        LVL["Level sensor<br/>(reservoir)"]
        FL1["Float switch<br/>(Table 1)"]
        FL2["Float switch<br/>(Table 2)"]
        FL3["Float switch<br/>(Table 3)"]
        ACS["Clamp CT<br/>(pump current)"]
    end

    subgraph logic["ESP32 DECISION LOGIC"]
        SAFE{"Safety checks<br/>passed?"}
        FLOOD{"Active flood<br/>cycle?"}
        DRAIN{"All tables<br/>drained?"}
        LEVEL{"Reservoir at or above<br/>40 US gal?"}
    end

    subgraph actions["ACTIONS"]
        PHDOSE["pH dosing<br/>peristaltic pump"]
        ECDOSE["EC dosing<br/>peristaltic pumps A+B"]
        ALERT["Telegram alert<br/>+ dashboard log"]
    end

    PH --> SAFE
    EC --> SAFE
    LVL --> SAFE
    FL1 --> DRAIN
    FL2 --> DRAIN
    FL3 --> DRAIN
    ACS --> FLOOD

    SAFE -->|YES| FLOOD
    FLOOD -->|NO — pump off| DRAIN
    DRAIN -->|YES — all drained| LEVEL
    LEVEL -->|YES| PHDOSE
    LEVEL -->|YES| ECDOSE

    FLOOD -->|YES — pump on| ALERT
    DRAIN -->|NO — table not drained| ALERT
    LEVEL -->|NO — under 40 US gal| ALERT
    SAFE -->|NO| ALERT

    style SAFE fill:#2a2a1a,stroke:#8a8a4a,color:#ffffaa
    style ALERT fill:#3a1a1a,stroke:#aa4a4a,color:#ffaaaa
```


---


[↑ Back to TOC](#table-of-contents)

## 8. Sensor Reference — What to Measure and Why

### 8.1 Complete E&F Sensor Matrix

| Parameter | Sensor | Interface | Normal range | Alert threshold | Priority |
|---|---|---|---|---|---|
| **Table drain state** | Float switch (per table) | Digital GPIO | DRY between floods | SUBMERGED >45 min after flood end | **CRITICAL** |
| **Reservoir level** | JSN-SR04T waterproof ultrasonic | Trigger + Echo GPIO | 42–50 US gal (159–189 L) between floods | <42 US gal WARNING; <40 US gal (151 L) CRITICAL | **CRITICAL** |
| **Flood cycle count** | SCT-013-000 clamp CT (event counting) | ADC1 (GPIO36) | 3–4 events/day | Fewer than expected; or ON >50 min continuous (cutoff) | HIGH |
| **Pump current** | SCT-013-000 clamp CT on a 10x line splitter | ADC1 (GPIO36) | 0.2–0.4 A at 120 V (SA: 0.1–0.2 A) during a flood | 0 A during a scheduled flood = failure | HIGH |
| **Solution temperature** | DS18B20 waterproof | OneWire digital | 64–72°F (18–22°C) | >77°F (25°C) WARNING; >82°F (28°C) CRITICAL; <50°F (10°C) WARNING | HIGH |
| **Air temperature** | SHT31 or Govee H5179 | I2C / WiFi | 50–86°F (10–30°C) | <37°F (3°C) frost WARNING | HIGH |
| **Air humidity** | SHT31 | I2C (GPIO21/22) | 40–80% | >85% for >6h = disease risk | MEDIUM |
| **Solution pH** | DFRobot SEN0161-V2 | ADS1115 A0 (I2C) | 5.5–6.5 | <5.3 or >6.8 | MEDIUM |
| **Solution EC** | DFRobot DFR0300 | ADS1115 A1 (I2C) | Active crop band: leafy 0.8–1.8; tomato fruiting 2.5–3.5; pepper fruiting 2.0–3.0; zucchini (courgette) max 2.4; eggplant (aubergine) max 3.0 | Outside that crop's band; also check drain EC vs reservoir EC monthly | MEDIUM |
| **Rain event** | FC-37 rain sensor | Digital GPIO18 | Dry | Rain detected → trigger EC check reminder | MEDIUM |
| **Light level** | BH1750 | I2C (SDA/SCL) | Varies by season | Sudden drop = cloud cover / shade cloth needed | LOW |
| **Grow bag moisture (Zone C)** | Capacitive soil sensor | ADS1115 A2/A3 | 40–70% | <30% = water needed | LOW |
| **Barometric pressure** | BME280 | I2C | 980–1030 hPa | Falling rapidly = incoming weather | LOW |

### 8.2 Sensor Priority Rationale for E&F

The E&F sensor priority order differs from NFT in two key ways:

```
NFT PRIORITY ORDER (top = most important):
  1. Solution temperature (Pythium risk)
  2. Pump current (failure = roots dry in 30 min)
  3. Reservoir level
  4. pH / EC

E&F PRIORITY ORDER:
  1. Table drain confirmation (failure = Pythium in 2–4 hours, invisible)
  2. Reservoir level (incomplete floods = gradual root desiccation)
  3. Pump current — specifically: STUCK ON detection (worse than no flood)
  4. Solution temperature
  5. pH / EC (important but plants tolerate short-term drift in E&F
     better than NFT due to LECA moisture buffer)
```

### 8.3 Sensor Selection Tips

**Float switch vs. ultrasonic level sensor in table:**

Both can be used as drain confirmation sensors. Float switches are cheaper ($3–$6) and simpler to wire. Ultrasonic sensors ($5–$10) provide continuous water level data within the table rather than a binary wet/dry state.

For most growers: use a float switch. It is entirely sufficient for drain confirmation. If you also want to know how deep the flood is reaching (useful for standpipe height optimization), use a JSN-SR04T mounted in the table wall pointing down at the LECA surface.

**Current sensor — use a clamp CT, not an ACS712:**

The ACS712 is an inline Hall sensor: the pump's live conductor runs through the module's screw terminals, which puts mains inside the ESP32 box on a hobby board. Do not use it for this. The **SCT-013-000** is a clamp-on current transformer: it clips around one conductor without any electrical contact. A two-wire pump cord cancels itself out, so clamp the CT over the **10x loop of an AC line splitter** (sold for clamp meters). The 10 turns also lift a 0.2–0.4 A pump well above the ESP32's ADC noise. Fit a 220 Ω burden resistor across the CT and bias it at 1.65 V with a 10 kΩ / 10 kΩ divider and a 10 µF capacitor. Cost: about $24 (R432) for the CT, the splitter, and the parts.

**Rain sensor — simple is fine:**

The FC-37 and similar rain sensors are very basic: a conductive pad that short-circuits slightly when wet. They are not reliable as rainfall quantity sensors, but they are entirely adequate as "is it currently raining?" binary detectors. Cost $2–$3. Protect from direct sun (UV degrades the pad) and replace every 2 seasons.


---


[↑ Back to TOC](#table-of-contents)

## 9. ESP32 Hardware Guide

### 9.1 Which ESP32 Board?

| Board | Cost | Pro | Con | Recommended for |
|---|---|---|---|---|
| ESP32-WROOM-32 DevKit | $5–$8 | Cheapest, most documented | No battery management | Tier 2–3 sensor nodes |
| ESP32-S3 DevKit | $7–$12 | More ADC channels, USB-C | Slightly more expensive | Tier 3 with many analog sensors |
| ESP32-C3 Super Mini | $3–$5 | Tiny, very cheap | Fewer pins, less power | Single-purpose float-switch node |
| LILYGO T-Display S3 | $15–$20 | Built-in LCD | Higher cost | Display node showing current cycle status |

**Recommended: ESP32-WROOM-32 DevKit** for the first build.

### 9.2 ESP32 Pin Layout for E&F Sensor Node

This pin map matches [`firmware/ef-cutoff.yaml`](../../firmware/ef-cutoff.yaml). It avoids the strapping pins (GPIO0, 2, 5, 12, 15) and the flash pins (GPIO6–11), and no pin has two jobs.

| GPIO | Tier | Direction | Connects to |
|---|---|---|---|
| 26 | 2 | Output | **Pump permit** → listed relay outlet low-voltage input (+); GND → input (−). `internal: true`: Home Assistant shows it ("Pump permit ON") but cannot switch it |
| 36 (VP) | 2 | ADC1, input only | SCT-013-000 clamp CT (220 Ω burden, 1.65 V bias) |
| 32 | 2 | Input, pull-up | Table 1 float (closed = down/dry) |
| 33 | 2 | Input, pull-up | Table 2 float |
| 25 | 2 | Input, pull-up | Table 3 float |
| 27 | 2 | OneWire | DS18B20 solution probe, 4.7 kΩ pull-up to 3.3 V |
| 16 | 2 | Output | JSN-SR04T TRIG |
| 17 | 2 | Input | JSN-SR04T ECHO through a 1 kΩ / 2 kΩ divider (5 V → 3.3 V) |
| 21 / 22 | 3 | I2C SDA / SCL | ADS1115 at 0x48 (A0 pH, A1 EC) and SHT31 at 0x44 |
| 18 | 3 | Input | FC-37 rain sensor DO |
| 19 | 4 | Output | Dosing channel 1: pH Down peristaltic pump (12 V, via low-voltage MOSFET/relay module) |
| 23 | 4 | Output | Dosing channel 2: Stock A |
| 13 | 4 | Output | Dosing channel 3: Stock B |
| 4 | 4 | Output | Channel 4: 12 V reservoir fan (optional) |

```mermaid
flowchart LR
    subgraph esp["ESP32-WROOM-32 DevKit"]
        G26["GPIO26"]
        G36["GPIO36 (ADC1)"]
        G32["GPIO32"]
        G33["GPIO33"]
        G25["GPIO25"]
        G27["GPIO27"]
        G16["GPIO16"]
        G17["GPIO17"]
        I2C["GPIO21 SDA / GPIO22 SCL"]
        G18["GPIO18"]
        DOSE["GPIO19 / 23 / 13 / 4"]
    end
    G26 -->|"3.3 V signal"| PERMIT["Listed relay outlet<br/>(pump permit)"]
    CT["SCT-013-000 on 10x splitter loop"] --> G36
    F1["Table 1 float"] --> G32
    F2["Table 2 float"] --> G33
    F3["Table 3 float"] --> G25
    DS["DS18B20"] --> G27
    G16 --> US["JSN-SR04T"]
    US -->|"echo via divider"| G17
    I2C --- ADS["ADS1115: pH, EC"]
    I2C --- SHT["SHT31 air"]
    RAIN["FC-37 rain"] --> G18
    DOSE -->|"Tier 4"| MOS["4-ch low-voltage MOSFET/relay module<br/>12 V dosing pumps + fan"]
```

### 9.3 Float Switch Wiring Detail

Float switches are the simplest sensors in the E&F system: two wires, signal and ground, with the ESP32's internal pull-up. The wiring is **fail-safe**: mount each float so its contact is **closed when the float is down** (table dry).

| Float state | Contact | GPIO reads | Firmware treats it as |
|---|---|---|---|
| Down (table drained) | Closed to GND | LOW | Water down — OK |
| Up (water in the bed) | Open | HIGH (pull-up) | Water up |
| Cut wire, unplugged connector, corroded joint | Open | HIGH | **Water up — a fault the drain check catches** |

In ESPHome this is the default sense, with no `inverted:` (from `firmware/ef-cutoff.yaml`):

```yaml
binary_sensor:
  - platform: gpio
    id: float_t1
    name: "Table 1 water up"
    device_class: moisture
    pin:
      number: GPIO32
      mode:
        input: true
        pullup: true
    filters:
      - delayed_on_off: 2s
```

**Physical mounting:**
- Drill a 5/16–⅜ in (8–10 mm) hole in the table **wall** (not the floor) at 1¼–1½ in (3–4 cm) above the table floor. That is well below the flood line, and high enough to read dry once the table has drained.
- Keep a small pocket in the LECA clear so the float moves freely.
- Feed the cable through a PG7 cable gland and seal the outside with pond-safe silicone. Let it cure 24 hours before you test with water.
- Test: lift the float by hand and confirm "Table 1 water up" turns on; unplug its connector and confirm it also reads up. Once the node is in service, a float that goes up more than 15 minutes after pump-off trips the CT-fault check (reason 4), so press **Reset cutoff** after the test.

### 9.4 Power Budget

| Component | Current | Supply |
|---|---|---|
| ESP32 (WiFi active) | 80–160 mA | 3.3 V (from USB 5 V) |
| DS18B20 probe | 3 mA | 3.3 V |
| JSN-SR04T | 15 mA | 5 V |
| Relay outlet input (IoT Relay) | ~ 3–4 mA at 3.3 V | GPIO26 |
| SCT-013 bias divider | < 1 mA | 3.3 V |
| ADS1115 + SHT31 | ~ 2 mA | 3.3 V |
| DFRobot pH and EC boards | ~ 10 mA | 5 V |
| Rain sensor FC-37 | < 1 mA | 3.3 V |
| Floats × 3 | < 0.1 mA each | 3.3 V via pull-up |
| **Total** | **~ 115–200 mA at 5 V** | |

- A 5 V / 1 A USB charger is enough for Tier 2–3.
- Tier 4: the ESP32 and the MOSFET/relay module's logic side run from 5 V. The peristaltic pumps and the fan run from a **separate 12 V / 2 A supply**. Never power 12 V actuators from the ESP32's 5 V rail.
- Nothing in the ESP32 box carries mains. The relay outlet and the line splitter are outside it.


---


[↑ Back to TOC](#table-of-contents)

## 10. Wiring Diagrams

### 10.1 Tier 2 — Basic E&F Sensor Node

```mermaid
flowchart TD
    subgraph mains["Mains side (outside the ESP32 box, all listed parts)"]
        GFCI["GFCI outlet<br/>(SA: 30 mA earth-leakage)"] --> TIMER["Digital flood timer"]
        TIMER --> RO["Listed relay outlet<br/>use the 'normally OFF' outlet"]
        RO --> SPL["AC line splitter<br/>(10x loop)"]
        SPL --> PUMP["Submersible pump"]
    end
    subgraph box["ESP32 box (5 V and 3.3 V only)"]
        ESP["ESP32 DevKit<br/>USB 5 V charger"]
        BIAS["CT interface:<br/>3.5 mm jack, 220 Ω burden,<br/>10 kΩ + 10 kΩ divider, 10 µF"]
    end
    ESP -->|"GPIO26 + GND<br/>low-voltage pair"| RO
    CT["SCT-013-000<br/>clamped on the 10x loop"] --> BIAS -->|"GPIO36"| ESP
    F1["Table 1 float<br/>GPIO32 + GND"] --> ESP
    F2["Table 2 float<br/>GPIO33 + GND"] --> ESP
    F3["Table 3 float<br/>GPIO25 + GND"] --> ESP
    DS["DS18B20<br/>DATA GPIO27, 4.7 kΩ to 3.3 V"] --> ESP
    US["JSN-SR04T (5 V)<br/>TRIG GPIO16, ECHO GPIO17 via 1 kΩ / 2 kΩ"] --> ESP
```

### 10.2 Tier 3 — Adding EC/pH Probes and Rain Sensor

```mermaid
flowchart LR
    subgraph esp["ESP32 (existing Tier 2 node — add these)"]
        I2C["GPIO21 SDA / GPIO22 SCL"]
        G18["GPIO18"]
    end
    ADS["ADS1115 (0x48), 3.3 V"]
    SHT["SHT31 (0x44), 3.3 V<br/>air temperature + humidity"]
    PH["DFRobot SEN0161-V2 pH board<br/>5 V, OUT → ADS1115 A0"]
    EC["DFRobot DFR0300 EC board<br/>5 V, OUT → ADS1115 A1"]
    RAIN["FC-37 rain sensor, 3.3 V<br/>DO → GPIO18<br/>pad mounted outside the box"]
    CELL["Sensor cell (1¼ in / 32 mm PVC tee)<br/>pH probe, EC probe, DS18B20<br/>pump outlet → cell → manifold"]
    I2C --- ADS
    I2C --- SHT
    PH --> ADS
    EC --> ADS
    RAIN --> G18
    CELL --- PH
    CELL --- EC
```

### 10.3 Tier 4 — Dosing Pumps (Low Voltage Only)

```mermaid
flowchart LR
    subgraph esp["ESP32"]
        G19["GPIO19"]
        G23["GPIO23"]
        G13["GPIO13"]
        G4["GPIO4"]
    end
    subgraph mod["4-channel low-voltage MOSFET/relay module<br/>(12 V DC loads only)"]
        CH1["CH1 — pH Down"]
        CH2["CH2 — Stock A"]
        CH3["CH3 — Stock B"]
        CH4["CH4 — reservoir fan"]
    end
    G19 --> CH1
    G23 --> CH2
    G13 --> CH3
    G4 --> CH4
    PSU["12 V / 2 A supply<br/>+ inline kill switch"] --> mod
    CH1 --> PP1["Peristaltic pump 1<br/>(pH Down)"]
    CH2 --> PP2["Peristaltic pump 2<br/>(Stock A — Calcium Nitrate)"]
    CH3 --> PP3["Peristaltic pump 3<br/>(Stock B — Masterblend + Epsom)"]
    CH4 --> FAN["80 mm 12 V fan"]
    subgraph plumbing["Dosing plumbing"]
        BOT1["pH Down bottle"] -->|"silicone tube + NRV"| PP1 --> RES["Reservoir"]
        BOT2["Stock A bottle"] -->|"silicone tube + NRV"| PP2 --> RES
        BOT3["Stock B bottle"] -->|"silicone tube + NRV"| PP3 --> RES
    end
    note["NRV = non-return valve on each line<br/>Never run Stock A and Stock B at the same time<br/>Each dose is a script: ON, fixed delay, OFF<br/>No pump-power channel here: the pump is switched only by the Tier 2 permit outlet"]
    style note fill:#2a1a1a,stroke:#8a4a4a,color:#ffaaaa
```

Configure the four dosing outputs exactly like the NFT node's dosers in [`firmware/nft-monitor.yaml`](../../firmware/nft-monitor.yaml): `restore_mode: ALWAYS_OFF`, `internal: true`, `inverted: true` for an active-LOW module, and one `mode: single` script per pump with a hard 30-second maximum on time.


---


[↑ Back to TOC](#table-of-contents)

## 11. Firmware and Software

### 11.1 Firmware Options

| Firmware | Skill level | Features | Best for |
|---|---|---|---|
| **ESPHome** | Beginner | YAML config, Home Assistant integration, OTA updates, on-device logic | **Tier 2–4 — recommended** (`firmware/ef-cutoff.yaml`) |
| **Tasmota** | Beginner | Web config, MQTT, rule engine | Tier 1–2, simple setups |
| **Custom Arduino / PlatformIO** | Intermediate | Full control, any logic | Only if you reproduce every rule in Section 11.3 |
| **MicroPython** | Intermediate | Python on ESP32, rapid prototyping | Quick experiments and testing |

### 11.2 ESPHome — E&F Configuration

The complete, validated node config is in [`firmware/ef-cutoff.yaml`](../../firmware/ef-cutoff.yaml). It was checked with `esphome config` on ESPHome 2026.12.1 ("Configuration is valid!"). Copy the whole file. The excerpts below explain the parts that make it safe.

**`secrets.yaml`** (create it next to the config; never commit it):

| Key | Value |
|---|---|
| `wifi_ssid` | Your WiFi network name |
| `wifi_password` | Your WiFi password |
| `api_key` | 32-byte base64 key (`openssl rand -base64 32`). It also secures OTA updates (`ota: encryption: {}`), so there is no separate OTA password |
| `influx_write_url`, `influx_auth_header` | Only if you add the InfluxDB block in Section 11.4 |

**Settings you can change** (the `substitutions:` block at the top):

| Substitution | Default | Meaning |
|---|---|---|
| `pump_on_amps` | `0.10` | Draw that counts as "pump running". Set it to **30–40% of your pump's measured running current** (commissioning step 1). SA 230 V: start at `0.05` |
| `stuck_on_min` | `50` | Trip 1. Program pump-on time = measured fill time + flood (max 42 min); the cutoff is 50 min |
| `drain_alarm_min` | `45` | Trip 2: float still up this long after pump-off |
| `float_max_min` | `75` | Trip 3: any float up continuously this long |
| `ct_check_min` | `15` | Trip 4: a float rising after this long with no pump draw |
| `timezone` | `America/New_York` | Local zone for the daily flood count. SA: `Africa/Johannesburg` |
| `res_full_gap_cm`, `res_gal_per_cm` | `25`, `0.63` | Ultrasonic air gap at the 45 US gal mark, and US gal per cm of tank depth (measure yours) |
| `res_warn_gal`, `res_min_gal` | `42`, `40` | Between-flood warning line, and the minimum line. Under `res_min_gal` the permit is held OFF until the tank reaches `res_warn_gal` |

**Fail-safe base settings:**

```yaml
api:
  encryption:
    key: !secret api_key
  reboot_timeout: 0s        # never reboot because Home Assistant is away

wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
  reboot_timeout: 0s        # never reboot because WiFi is down

switch:
  - platform: gpio
    id: pump_permit
    internal: true            # Home Assistant cannot switch it
    pin: GPIO26
    restore_mode: ALWAYS_OFF  # boots with the pump outlet OFF;
                              # on_boot turns it on only if not latched
binary_sensor:
  - platform: template
    name: "Pump permit ON"    # the permit's state, read-only
    lambda: 'return id(pump_permit).state;'
globals:
  - id: cutoff_latched
    type: bool
    restore_value: true       # a reboot does not clear a trip
    initial_value: "false"
```

There is no fallback access point with a password in the config: a hotspot with a password printed in a guide is an open door, and the cutoff does not need it.

**The safety loop** (runs every 5 seconds on the ESP32, with or without WiFi):

```yaml
interval:
  - interval: 5s
    then:
      - lambda: |-
          const uint32_t now = millis();
          // Float tracking (independent of the CT).
          const bool any_up = id(float_t1).state || id(float_t2).state || id(float_t3).state;
          const bool rose = any_up && !id(any_up_prev);
          const uint32_t dry_for = now - id(all_down_since);
          if (rose) id(float_up_since) = now;
          if (!any_up && id(any_up_prev)) id(all_down_since) = now;
          if (!any_up) id(float_up_since) = 0;
          id(any_up_prev) = any_up;

          if (id(cutoff_latched)) {
            // While latched, hold the permit OFF, whatever else happens.
            if (id(pump_permit).state) id(pump_permit).turn_off();
            return;
          }
          // Boot-loop guard: count boots that find a float up (checked once,
          // 15 s after boot, when the float filters have settled). Three in a
          // row means the 75 min count of check 3 keeps restarting: trip 3.
          if (!id(boot_checked) && now > 15000UL) {
            id(boot_checked) = true;
            if (any_up) {
              id(boots_float_up) += 1;
              global_preferences->sync();
              if (id(boots_float_up) >= 3) {
                id(trip_cutoff).execute(3);
                return;
              }
            }
          }
          // Clear the boot count after 75 min of uptime with the floats down.
          if (id(boots_float_up) != 0 && !any_up &&
              now > (uint32_t) ${float_max_min} * 60000UL) {
            id(boots_float_up) = 0;
            global_preferences->sync();
          }
          // (3) A float up far longer than fill + flood + drain: trip even if
          // the CT never saw the pump.
          if (id(float_up_since) != 0 &&
              (now - id(float_up_since)) > (uint32_t) ${float_max_min} * 60000UL) {
            id(trip_cutoff).execute(3);
            return;
          }
          // (4) Water arrived on a dry table while the CT has seen no draw for
          // ${ct_check_min} min: the pump runs but the CT cannot see it.
          // Mark it at the rise; trip only if the float stays up 3 min with
          // still no draw (rain or hand watering drains off sooner).
          if (rose && id(pump_on_since) == 0 &&
              (now - id(pump_off_at)) > (uint32_t) ${ct_check_min} * 60000UL &&
              dry_for > 5UL * 60000UL) {
            id(ct_suspect) = true;
          }
          if (!any_up || id(pump_on_since) != 0) id(ct_suspect) = false;
          if (id(ct_suspect) && id(float_up_since) != 0 &&
              (now - id(float_up_since)) >= 3UL * 60000UL) {
            id(trip_cutoff).execute(4);
            return;
          }
          // (1) Stuck-ON: continuous draw longer than the longest normal pump-on.
          if (id(pump_on_since) != 0 &&
              (now - id(pump_on_since)) > (uint32_t) ${stuck_on_min} * 60000UL) {
            id(trip_cutoff).execute(1);
            return;
          }
          // (2) Drain check: once, ${drain_alarm_min} min after pump-off,
          // only while the pump is still off (i.e. before the next flood).
          if (id(drain_check_armed) && id(pump_on_since) == 0 &&
              (now - id(pump_off_at)) >= (uint32_t) ${drain_alarm_min} * 60000UL) {
            id(drain_check_armed) = false;
            if (id(float_t1).state || id(float_t2).state || id(float_t3).state) {
              id(trip_cutoff).execute(2);
              return;
            }
          }
          // Low-reservoir hold (not latched). Judged only between floods:
          // pump off and the tables dry 5 min, else the water out on the
          // tables reads as a low tank. Hold under the minimum line, release
          // at the warning line. A NaN reading never holds.
          const float gal = id(res_gal).state;
          if (isnan(gal)) {
            id(res_hold) = false;
          } else if (id(pump_on_since) == 0 && !any_up && dry_for >= 5UL * 60000UL) {
            if (gal < ${res_min_gal}) id(res_hold) = true;
            else if (gal >= ${res_warn_gal}) id(res_hold) = false;
          }
          if (id(res_hold) && id(pump_permit).state) {
            id(pump_permit).turn_off();
          } else if (!id(res_hold) && !id(pump_permit).state) {
            id(pump_permit).turn_on();
          }
```

`pump_on_since` and `pump_off_at` are set by the "Pump running" binary sensor: clamp CT above `pump_on_amps` for 10 seconds to start, below it for 60 seconds to stop, so a brief dip cannot restart the 50-minute count. When a flood starts it counts `floods_today`, and if any float is already up it trips with reason 2, but only once a pump-off has been seen since boot: after a reboot mid-flood the floats are up from that same flood, and checks 1 and 3 still cover it. The `trip_cutoff` script, and the **Reset cutoff** button, flush the latch to flash at once (`global_preferences->sync()`). The reset clears the latch only when all three floats are down. If the pump is still drawing at that moment, the reset restarts the stuck-ON clock instead of clearing it. The same loop also runs the low-reservoir hold and the 3-boots-in-a-row guard.

**Flood count and the clock:** "Floods today" resets when the local date changes. The node stores the day-of-year with the count and compares it every minute, using SNTP time in the `timezone` you set. Until the clock has synced after a boot, the count keeps going but the day boundary is unknown, so treat the count as unreliable for that time. The cutoff itself does not use the clock.

**Flashing without installing anything on your computer:** use the ESPHome Device Builder add-on in Home Assistant, or the ESPHome container with rootless Podman, passing the USB serial port with `--device /dev/ttyUSB0`. After the first USB flash, updates go over the air.

**Commissioning test (do all five before trusting it):**
1. Threshold: run the pump and read "Pump current" (for example 0.30 A). Set `pump_on_amps` to 30–40% of it (0.09–0.12 A) and reflash. If the reading dips below the threshold for 60 s or more mid-flood, "Pump running" releases. When it comes back, the node sees a new flood start with the floats up and trips reason 2. A threshold well below the running current keeps that from happening.
2. Normal flood: run one programmed flood. "Pump running" turns on, "Floods today" goes up by 1, nothing trips.
3. Drain fault: after the flood, wait until Table 1 has drained and its float reads down, then unplug its float connector within 10 minutes of pump-off. 45 minutes after pump-off, "Cutoff latched" turns on and the permit outlet clicks off. Reason 2 is expected; reason 3 is also a pass. Plug it back in, press **Reset cutoff**.
4. Stuck-ON (reason 1): program one 55-minute pump-on. The permit opens at 50 minutes. Restore the normal program and press **Reset cutoff**.
5. CT fault (reason 4): at least 15 minutes after the last pump-off, unplug the CT's 3.5 mm jack and let the next flood start. When the first float rises, the cutoff latches with "float rose with no pump draw". Plug the CT back in and press **Reset cutoff**.

### 11.3 How the Cutoff Logic Works (and the Bug to Avoid)

Earlier versions of this guide had an Arduino sketch that measured the drain window from "flood end" and opened the relay whenever a float was still up. That trips on **every normal flood**, because a bed takes up to 20 minutes to empty after pump-off. It also drove the relay HIGH = open, so a crashed board left the pump powered. Do not use it.

The rules the ESPHome config follows, and any rewrite must follow:

| Rule | Why |
|---|---|
| Evaluate the drain check **once, 45 min after pump-off**, and only if the pump has not started again | Normal drain is up to 20 min; the next flood is hours away at 3–4 floods a day |
| Time stuck-ON from **measured pump draw**, not from the timer schedule | The ESP32 is not the timer and does not know it is wrong |
| Treat an **open float circuit as "water up"** | A broken wire must trip, not hide a flood |
| Have checks that **do not use the CT**: float up over 75 min, and a float rising with no draw for 15 min | A dead CT reads 0 A; on its own it would hide a stuck-ON pump forever |
| Trip if a float is **already up when a flood starts** | The table never drained since the last flood |
| Write the latch to flash **at once** | The default flash write interval is 1 min; a power cut inside it would lose the trip |
| Drive a relay that is **off when the ESP32 is off** ("normally OFF" outlet, `restore_mode: ALWAYS_OFF`) | Crash, reboot, or power loss means no pump power, which is the safe side |
| **Latch** across reboots, and reset only with all floats down | A tripped system must not restart itself into the same fault |
| No WiFi or server in the loop | The cutoff must work during the outage that hides the alert |

### 11.4 Sending Data to InfluxDB

Home Assistant can store everything the node reports. If you want the node to write straight to InfluxDB Cloud as well, add this block to `ef-cutoff.yaml` (the `interval:` item goes into the existing `interval:` list). It was validated together with the main file. The field names here are the names the dashboard (Section 12.2) and the watchdog (Pitfall 9) query.

```yaml
http_request:
  timeout: 10s

interval:
  - interval: 60s
    then:
      - if:
          condition:
            wifi.connected:
          then:
            - http_request.post:
                url: !secret influx_write_url
                request_headers:
                  Authorization: !secret influx_auth_header
                  Content-Type: text/plain
                body: !lambda |-
                  char buf[320];
                  snprintf(buf, sizeof(buf),
                    "ef,node=ef-cutoff solution_temp=%.2f,pump_current=%.3f,"
                    "pump_running=%di,floods_today=%di,table1_up=%di,table2_up=%di,"
                    "table3_up=%di,reservoir_gal=%.1f,cutoff_latched=%di",
                    id(solution_temp).state, id(pump_amps).state,
                    (int) id(pump_running).state, id(floods_today),
                    (int) id(float_t1).state, (int) id(float_t2).state,
                    (int) id(float_t3).state, id(res_gal).state,
                    (int) id(cutoff_latched));
                  return std::string(buf);
```

| Secret | Example |
|---|---|
| `influx_write_url` | `https://<region>.cloud2.influxdata.com/api/v2/write?org=<org>&bucket=ebb-and-flow&precision=s` |
| `influx_auth_header` | `Token <write-only token>` |

Measurement `ef`, tag `node=ef-cutoff`, fields `solution_temp`, `pump_current`, `pump_running`, `floods_today`, `table1_up`, `table2_up`, `table3_up`, `reservoir_gal`, `cutoff_latched`. A failed post is simply skipped; it never touches the cutoff.


---


[↑ Back to TOC](#table-of-contents)

## 12. Data Storage and Dashboards

### 12.1 Storage Options

| Option | Cost | Retention | Access | Skill | Best for |
|---|---|---|---|---|---|
| **Paper logbook** | $0 | Forever | Physical only | None | Tier 0 manual baseline |
| **Spreadsheet (manual)** | $0 | Forever | Your computer | Basic | Tier 0–1 |
| **Google Sheets (auto via IFTTT)** | $0 | Forever | Any browser | Basic | Tier 1 Govee data export |
| **InfluxDB Cloud + Grafana Cloud** | $0 (free tier) | 30 days | Any browser | Moderate | Tier 2–4 — recommended |
| **Home Assistant + InfluxDB (local)** | $35–$75 (Pi) | Forever | Local network | Moderate | Privacy-first growers |
| **SD card on ESP32** | $3 | Until card full | Physical card | Basic | Off-grid or no WiFi sites |

### 12.2 E&F-Specific InfluxDB + Grafana Setup

Setup steps (cloud, ~20–30 minutes):

```
INFLUXDB + GRAFANA CLOUD SETUP FOR E&F

Step 1: Create free InfluxDB Cloud account
  → https://cloud2.influxdata.com/signup
  → Create bucket: "ebb-and-flow"
  → Generate API token (write access for ESP32, read for Grafana)

Step 2: Configure ESP32 firmware
  → Add the Section 11.4 block and its two secrets
  → Data appears within 60 s of the first POST

Step 3: Create free Grafana Cloud account
  → https://grafana.com/auth/sign-up
  → Add InfluxDB as data source

Step 4: Build E&F dashboard panels
  Panel 1: FLOOD CYCLE STATUS
    → Stat panel: pump_running and cutoff_latched (NOW)
    → Time series: pump_current last 24h (see flood pulses)
    → Threshold: red if ON >50 min (the cutoff has tripped)

  Panel 2: DRAIN CONFIRMATION
    → Stat panels: table1_up / table2_up / table3_up (NOW)
    → Green if 0 (down), red if 1 (up) more than 45 min after pump-off
    → Time series: all three states last 24h

  Panel 3: RESERVOIR LEVEL
    → Gauge: reservoir_gal (read between floods)
    → Time series: last 7 days (see daily consumption and top-ups)
    → Thresholds: yellow under 42 US gal (159 L), red under 40 US gal (151 L)

  Panel 4: SOLUTION TEMPERATURE
    → Time series: last 7 days
    → Threshold band: green 64–72°F (18–22°C), yellow 50–64°F (10–18°C), red >77°F (25°C)

  Panel 5: EC AND pH
    → Dual-axis time series: last 7 days
    → Target band shading for each parameter

  Panel 6: FLOOD COUNT TIMELINE
    → Bar chart: max(floods_today) per day, last 30 days
    → Immediately shows days with fewer than expected floods

Step 5: Configure Grafana alerts
  → cutoff_latched = 1 → CRITICAL notification (pump over 50 min,
    a float up 45 min after pump-off, a float up over 75 min, or a
    float rising with no draw; the ESP32 has already cut power)
  → No data from node=ef-cutoff for 10 min → CRITICAL notification
  → reservoir_gal < 40 with pump_running = 0 → CRITICAL notification
    (the ESP32 already holds the permit OFF until 42 US gal)
  → reservoir_gal < 42 with pump_running = 0 → WARNING notification
  → Daily flood count < expected → WARNING notification
```

### 12.3 What 30 Days of E&F Data Shows You

After one full month of continuous logging, you will be able to read:

- **Average flood cycle duration:** If this is trending longer over weeks, the drain fitting may be accumulating blockage
- **Reservoir consumption rate:** If US gal (L) per day is suddenly higher than seasonal average, check for a slow leak at a bulkhead fitting
- **EC between reservoir changes:** If EC is drifting up faster than before, media salt accumulation may be beginning — schedule a flush cycle
- **Flood count consistency:** If the occasional flood cycle is being missed (fog in the data, not a complete outage), the timer may be on the edge of failure — replace it


---


[↑ Back to TOC](#table-of-contents)

## 13. Alerts and Notifications

### 13.1 E&F Alert Priority Matrix

The E&F alert priorities differ significantly from NFT because the primary failure modes are different:

```
E&F ALERT PRIORITIES

🔴 CRITICAL (wake you up at 03:00 — immediate action required)

  • Cutoff latched: pump draw over 50 min (stuck ON)
    → Root rot in 2–4 hours. The ESP32 has already opened the permit outlet
    → Action: fix the timer, then press Reset cutoff

  • Cutoff latched: a table float still up 45 min after pump-off
    → Same cutoff, already open. Inspect the 1 in fill/drain line and the
      1½ in standpipe, then press Reset cutoff (refused while a float is up)

  • Cutoff latched: a float up more than 75 min (reason 3)
    → Water has stood on a table for over an hour, whatever the CT says.
      Check the timer and the drain, then press Reset cutoff

  • Cutoff latched: a float rose with no pump draw (reason 4, CT fault)
    → The pump is running but the clamp CT does not see it.
      Check the CT plug, lead and bias divider, then press Reset cutoff

  • CT fault (current reading missing for 1 min)
    → The CT-independent checks (3 and 4) still protect the tables
    → Action: check the CT plug, lead and the 1.65 V bias divider

  • Node offline 10 min
    → The cutoff still runs on the ESP32, but you are blind
    → Action: check power and WiFi at the node

  • Low-reservoir hold: under 40 US gal (151 L) between floods
    → The ESP32 holds the permit outlet OFF, so no flood runs
    → Action: top up to 42 US gal (159 L) or more; the hold releases by
      itself. Check for a leak

  • Solution temperature < 36°F (2°C)
    → Freeze imminent → system damage
    → Action: Deploy fleece; activate heater

🟡 WARNING (action within 2–4 hours)

  • Flood count today < expected
    → Timer or pump may be failing; roots receiving fewer floods than needed
    → Action: Check timer program; verify pump function

  • Reservoir under 42 US gal (159 L) between floods
    → Working margin almost gone
    → Action: top up today

  • EC outside the active crop band
    → Leafy 0.8–1.8; tomato fruiting 2.5–3.5; pepper fruiting 2.0–3.0;
      zucchini (courgette) max 2.4; eggplant (aubergine) max 3.0. A ±30% drift warning is secondary
      and must not excuse exceeding that crop's ceiling
    → Action: Test and adjust reservoir; check for rain dilution

  • Solution temperature > 77°F (25°C)
    → Warm solution carries less DO; increased Pythium risk
    → Action: Deploy shade; add frozen water bottles to reservoir

  • Air temperature < 37°F (3°C)
    → Frost risk; solution may approach freezing overnight
    → Action: Deploy fleece; check if heater is operating

  • Rain detected + EC drop > 0.2 mS/cm post-rain
    → Tables accumulating rain dilution
    → Action: Test reservoir EC; top up nutrients if needed

🟢 INFORMATIONAL (check at convenience — daily digest)

  • Daily summary: flood count, min/max temp, avg EC/pH, reservoir consumption
  • Weekly drain confirmation log: were all drains confirmed this week?
  • LECA media EC check reminder (monthly)
  • Calibration due reminder (pH probe every 3–4 weeks)
  • Reservoir change reminder (based on nutrient consumption rate)
```

### 13.2 Notification Channels

| Channel | Cost | Latency | Setup effort | Best for |
|---|---|---|---|---|
| **Telegram bot** | Free | Instant | 10 min | All alert levels — best overall |
| **Email (Gmail SMTP)** | Free | 1–5 min | 15 min | Daily summaries, non-urgent alerts |
| **Pushover** | $5 one-time | Instant | 5 min | Push notifications with priority levels |
| **Home Assistant Companion** | Free | Instant | 5 min (if using HA) | Phone push notifications |
| **Discord webhook** | Free | Instant | 5 min | If you already use Discord |

### 13.3 Telegram Bot — Recommended Setup

1. Open Telegram, search for `@BotFather`
2. Send `/newbot`, follow prompts, name it "EbbFlowAlert" or similar
3. Save the bot token (format: `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`)
4. Start a chat with your new bot and send any message
5. Get your chat ID: visit `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates`
6. Send alerts from Home Assistant (Telegram integration) or Grafana (Telegram contact point), not from the ESP32. The node's job is the cutoff; alerts belong to the system that also notices when the node goes silent. The underlying call is:
   ```
   https://api.telegram.org/bot<TOKEN>/sendMessage?chat_id=<ID>&text=MESSAGE
   ```

**Example alert messages for E&F:**

```
🔴 STUCK-ON — CUTOFF LATCHED
Pump drew current for more than 50 minutes. Permit outlet is OPEN.
Timer failure suspected. The pump is already off.
Action: check the timer, then press Reset cutoff.
Node: ef-cutoff | Time: 2026-06-14 14:37:22

🔴 DRAIN FAULT — CUTOFF LATCHED
Table 1 float still up 45 min after pump-off. Permit outlet is OPEN.
Fill/drain line blockage or a cut float wire suspected.
Action: clear the 1 in line or fix the wire, then press Reset cutoff.
Node: ef-cutoff | Time: 2026-06-14 08:15:03

🟡 RESERVOIR LOW
Reservoir: 41.2 US gal (156 L) between floods (warning under 42 US gal)
Action: top up today — add 4–8 US gal (15–30 L).

🟢 DAILY SUMMARY — 2026-03-02
Floods today: 3 / 3 expected ✅
All drains confirmed ✅
Solution temp: min 61°F (16.2°C) / max 71°F (21.8°C) ✅
Air temp: min 45°F (7.1°C) / max 63°F (17.4°C) ✅
EC: avg 1.42 mS/cm ✅
pH: avg 5.94 ✅
Reservoir: 43.6 US gal / 165 L between floods (consumed ~2.1 US gal / 8 L today)
Rain: no events
```


---


[↑ Back to TOC](#table-of-contents)

## 14. Using Your Data — Pattern Recognition

### 14.1 Flood Cycle Duration Trending Longer

```
PATTERN: Average flood cycle time increasing over weeks

Week 1:  Table fills to overflow in 4 min; drains in 18 min
Week 4:  Table fills to overflow in 4 min; drains in 24 min
Week 8:  Table fills to overflow in 4 min; drains in 31 min

MEANING: Drain fitting or hose is partially accumulating blockage.
         Root material, LECA dust, or algae is narrowing the drain bore.

ACTION:
  1. Power off system. Remove standpipe.
  2. Flush drain port with clean water — look for debris exit.
  3. If slow: use a narrow brush or bottle brush to clear drain hose.
  4. Inspect standpipe bottom — roots often grow into the standpipe bore.
  5. After clearing: run water test — drain time should return to Week 1.
  6. If not resolved: remove and inspect bulkhead fitting from outside.
     Remove and clean. Reseal if needed.

THRESHOLD: Normal drain is 20 min or less after pump-off. Above 20 min,
           clear the line this week. If a float is still up 45 min after
           pump-off, the ESP32 latches the cutoff and no further flood
           runs until you clear the line and press Reset cutoff.
```

### 14.2 Reservoir Level Dropping Faster Than Expected

```
PATTERN: Reservoir drops 4 US gal (15 L)/day in cool weather
         (expected: 1.3–2.1 US gal / 5–8 L)

POSSIBLE CAUSES:
  A) Leak — slow drip from bulkhead fitting, hose joint, or table liner
  B) Evaporation spike — reservoir lid not sealing; unusually windy day
  C) Plant uptake spike — rapid growth phase (EC dropping simultaneously)
  D) Sensor drift — JSN-SR04T reading lower than actual level

DIAGNOSIS:

  First: Check EC simultaneously.
    - If EC RISING with level dropping → evaporation (water lost, nutrients stay)
    - If EC STABLE with level dropping → plant uptake (balanced consumption)
    - If EC FALLING with level dropping → rain dilution or leak from clean-water source

  Physical check:
    - Inspect all bulkhead fittings on all tables (inside and outside)
    - Run one flood cycle and watch all connections carefully
    - Check reservoir exterior for drips
    - Inspect drain hose connections at reservoir entry point

  Sensor check:
    - Mark reservoir level manually on the wall with a marker
    - Compare sensor reading to physical mark after 24h
    - If diverging: recalibrate the JSN-SR04T (adjust res_full_gap_cm and
      res_gal_per_cm in firmware/ef-cutoff.yaml)
```

### 14.3 EC Rising Between Full Reservoir Changes

```
PATTERN: Reservoir EC starts at 1.4, reaches 2.0 by day 5 without nutrient addition

MEANING: Plants consuming more water than nutrients (transpiration-heavy).
         Common in hot, dry, or windy conditions.

SHORT-TERM ACTION: Top up with plain pH-adjusted water to dilute EC back to target.

LONG-TERM PATTERN USE:
  If this happens consistently in weeks 3–4 of a crop cycle:
    → Plants are in high-transpiration fruiting or flowering phase
    → Consider reducing target EC slightly in this phase
    → Increase plain water top-up frequency
    → Check if shade cloth deployment reduces the issue

ALSO CHECK: Drain EC vs. Reservoir EC (monthly manual check)
  If drain water EC consistently > reservoir EC + 0.3:
    → Salt accumulating in LECA media
    → Schedule a flush cycle: 3 flood cycles with plain water,
      then reservoir change with fresh nutrient solution
```

### 14.4 Drain Confirmation Failures — Pattern Analysis

```
PATTERN: Table 1 drain confirmation failures appearing after a specific event

Example log:
  2026-02-14:       All drains under 20 min
  2026-02-15:       Table 1 drain 22 min (slow, under the 45 min alarm)
  2026-02-16 06:45: Drain fault latched (Table 1 float up 45 min after pump-off)
  2026-02-16 13:10: Cleared and reset; afternoon drains normal

CORRELATE WITH:
  - Did you harvest and disturb LECA on 2026-02-15?
    → LECA may have settled unevenly, partially blocking standpipe base
  - Did standpipe get repositioned during planting?
    → Standpipe seated at an angle can partially block drain bore
  - Was there unusually heavy watering or rain on 2026-02-15?
    → Root mass may have shifted into drain path

RESOLUTION: Remove standpipe, inspect drain bore, clear any root/LECA
            obstruction. Re-seat standpipe vertically.

PATTERN: Consistent drain failure only in Table 2, never Table 1

MEANING: Table 2 drain hose has an intermittent high point. When solution
         fills the hose segment, it creates a hydraulic resistance that
         slows drain. Over time this section sags further.

ACTION: Re-route Table 2 drain hose with continuous downhill slope.
        Use a cable tie to secure hose above the low point temporarily.
```

### 14.5 Flood Count Inconsistencies

```
PATTERN: Flood count shows 2 floods on a day when 3 were scheduled

ONE-OFF EVENT: Power cut (check your smart plug energy log for a gap).
  → Timer retained program (battery backup confirmed)
  → Normal; no action needed unless it becomes regular

RECURRING PATTERN: 3rd flood regularly missing on hot afternoons
MEANING: Smart plug may have a thermal cutout; timer may be
         timing out during peak heat; pump may overheat and cut out.

CHECK:
  - Look at pump current during the expected 3rd cycle period
  - If pump current 0A when timer should have fired: timer issue
  - If current normal but pump draws 0A after 3 min: pump thermal protection
    → Pump casing too hot (sun exposure); shade the pump/reservoir area
    → Consider adding a small fan near the pump housing

PATTERN: Flood count = 0 for a whole day

CRITICAL — immediate investigation:
  - Timer failure (battery dead? program corrupted?)
  - Pump failure (impeller seized, capacitor failed)
  - 120 V outdoor GFCI tripped (SA: 230 V, 30 mA earth-leakage). Water may have reached the electrics.
  - Power outage lasted longer than timer battery backup
  → Manually run one flood cycle; if system responds: timer issue
  → If pump doesn't respond manually: pump or electrical failure
```

---

### 14.6 VPD — Vapor Pressure Deficit and Flood Frequency

VPD (Vapor Pressure Deficit) quantifies how hard the air is pulling moisture from plant leaves. In E&F, VPD is directly relevant to **flood frequency decisions**: high VPD means plants are transpiring rapidly, which can lead to salt accumulation in the LECA between floods. Low VPD means slow transpiration and potentially waterlogged media if flood frequency is too high.

**Target VPD range:**
| Growth stage | Target VPD |
|---|---|
| Seedling / cutting | 0.4–0.8 kPa |
| Vegetative growth | 0.8–1.2 kPa |
| Fruiting / flowering | 1.0–1.5 kPa |
| Above 1.8 kPa | Wilting risk — deploy 40% shade; keep floods at the 4× ceiling; shorten flood duration if the tank is warming |
| Below 0.4 kPa | Disease risk — reduce floods toward 3×; improve ventilation |

**Flood frequency adjustment guide based on VPD:**

Four floods per day is the ceiling. High VPD is a shade and duration problem, not a reason to add a fifth flood.

| VPD (kPa) | Typical air temp | Recommended floods/day |
|---|---|---|
| < 0.6 | below 64°F (18°C) | 2–3 |
| 0.6–1.0 | 64–72°F (18–22°C) | 3 |
| 1.0–1.4 | 72–79°F (22–26°C) | 3–4 (fruiting at 4) |
| > 1.4 | above 79°F (26°C) | Stay at 4× max; add 40% shade; shorten floods if solution approaches 77°F (25°C) |

**ESPHome YAML — VPD as a derived sensor:**

```yaml
sensor:
  # Air temperature + humidity: SHT31 on the Tier 3 I2C bus (GPIO21/22).
  # Add "i2c: sda: GPIO21, scl: GPIO22, scan: true" if it is not there yet.
  - platform: sht3xd
    address: 0x44
    temperature:
      name: "Air Temperature"
      id: air_temp
    humidity:
      name: "Air Humidity"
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
      float T  = id(air_temp).state;
      float RH = id(air_humidity).state;
      if (isnan(T) || isnan(RH)) return NAN;
      // Tetens equation: SVP = 0.6108 * exp(17.27 * T / (T + 237.3))
      float svp = 0.6108f * expf(17.27f * T / (T + 237.3f));
      float vpd = svp * (1.0f - RH / 100.0f);
      return vpd;
    filters:
      - sliding_window_moving_average:
          window_size: 5

# VPD alerts
binary_sensor:
  - platform: template
    name: "VPD High — Deploy Shade"
    device_class: problem
    lambda: |-
      return id(vpd).state > 1.4;
    filters:
      - delayed_on: 20min
    on_press:
      - logger.log: "VPD > 1.4 kPa — keep floods at 4 max; deploy 40 percent shade; do not add a 5th flood"

  - platform: template
    name: "VPD Very High — Wilting Risk"
    device_class: problem
    lambda: |-
      return id(vpd).state > 1.8;
    filters:
      - delayed_on: 10min
    on_press:
      - logger.log: "ALERT: VPD > 1.8 kPa — shade cloth now; shorten floods; never exceed 4 floods per day"

  - platform: template
    name: "VPD Low — Disease Risk"
    device_class: problem
    lambda: |-
      return id(vpd).state < 0.4 && id(vpd).state > 0.0;
    filters:
      - delayed_on: 30min
    on_press:
      - logger.log: "WARNING: VPD < 0.4 kPa — mildew risk; improve airflow"
```

**Grafana — add VPD to your dashboard:**

Add a time-series panel for `vpd` alongside flood count:
- Green band: 0.8–1.4 kPa (healthy range for most fruiting crops)
- Yellow band: 0.4–0.8 kPa or 1.4–1.8 kPa (caution)
- Red band: <0.4 kPa or >1.8 kPa

This lets you correlate VPD spikes with EC rise (evaporation-driven concentration), drain confirmation failures (fast uptake on hot days), and flood count sufficiency — all from the same dashboard.


---


[↑ Back to TOC](#table-of-contents)

## 15. Weatherproofing and Power

### 15.1 Enclosure for ESP32 and Wiring

```mermaid
flowchart TD
    subgraph box["IP65 junction box — 6 × 4 × 2¾ in (150 × 100 × 70 mm)"]
        ESP["ESP32 DevKit<br/>mounted on standoffs or adhesive foam"]
        CG["Cable glands on BOTTOM face<br/>(water drains away, never pools at gland entry)<br/>• USB power cable IN<br/>• DS18B20 solution probe cable OUT<br/>• JSN-SR04T cable OUT<br/>• Clamp CT lead IN (3.5 mm plug; CT is outside)<br/>• Relay outlet signal pair OUT<br/>• Float switch cables OUT (×3)<br/>• SHT31 cable OUT (Tier 3)<br/>• Rain sensor cable OUT<br/>No mains conductor enters this box"]
        SG["Silica gel packet<br/>(replace if saturated — changes color)"]
        ESP --- CG
        CG --- SG
    end

    USB["USB charger (5 V / 1 A)<br/>inside the timer enclosure"] -->|"cable gland<br/>bottom face"| ESP
    ESP -->|"sensor cables<br/>(all route downward)"| SENSORS["All sensors deployed<br/>in system positions"]

    note1["Mount enclosure HIGH on frame — above maximum water level<br/>All cable entry points on BOTTOM face only<br/>Route cables in a downward drip loop before entering gland"]
    style note1 fill:#1a2a1a,stroke:#4a8a4a,color:#aaffaa
    style box fill:#1a1a2a,stroke:#4a4a8a,color:#ccccff
```

### 15.2 Timer Weatherproofing — The #1 Field Failure

Timer failure in rain is the most common catastrophic failure mode reported by E&F growers. Water ingress into the timer erases the program or shorts the relay, leaving the pump in a random state (usually OFF, occasionally stuck ON).

```
TIMER WEATHERPROOFING RULES:

1. NEVER place a timer in direct rain exposure, even with an IP rating.
   "IP44" means splash-resistant — not rain-resistant when water runs along
   the power cable into the housing from above.

2. USE A DEDICATED WEATHERPROOF ENCLOSURE:
   → IP65-rated outdoor enclosure, minimum 8 in × 6 in × 4 in (200 mm × 150 mm × 100 mm)
   → Mount on vertical surface so rain runs OFF, not into
   → All cable entries at bottom of enclosure only
   → Leave ventilation gap at bottom for condensation escape

3. POWER CABLE DRIP LOOP:
   → The power cable entering the enclosure should dip BELOW the enclosure
     entry point before going up to the socket
   → Water running along the cable collects at the drip loop and
     falls away rather than entering the enclosure
   → This is the most important and cheapest weatherproofing measure

4. TEST QUARTERLY:
   → In spring: open enclosure, check for condensation, moisture marks,
     or rust on any metal contacts
   → Replace timer if any moisture ingress is detected — do not wait
     for a failure to act

5. DIGITAL TIMER BATTERY BACKUP:
   → Test battery backup every 3 months: unplug timer, check schedule retained
   → Replace battery annually (most use a standard CR2032 — $0.50)
   → A dead backup battery is functionally equivalent to no battery backup
```

### 15.3 Float Switch Cable Weatherproofing

The float switch cables exit through the table walls and must remain watertight at the point they pass through:

```
FLOAT SWITCH INSTALLATION — WATERPROOFING:

1. Use PG7 cable glands (rated IP68 when correctly installed)
2. Drill hole sized exactly for the cable gland thread in the TABLE WALL
   (not the floor — wall mounting allows cable to route downward)
3. Apply a small bead of pond-safe silicone around the outside of the
   gland flange where it seats against the table wall
4. Tighten gland nut firmly — the rubber seal inside the gland
   compresses around the cable, creating the waterproof seal
5. Apply a second bead of silicone over the exterior flange/gland junction
6. Allow 24h cure before testing
7. Route cable down the table exterior and into the main enclosure
   via a drip loop (cable goes DOWN below enclosure entry before going UP)
```

### 15.4 Power Options

| Power source | Cost | Runtime | Best for |
|---|---|---|---|
| USB wall charger + outdoor extension | $0 (existing) | Unlimited | Systems near mains power |
| USB power bank 20,000 mAh | $15–$25 | ~4–7 days (ESP32 @ 120 mA) | Remote locations, backup |
| 5W solar panel + LiPo battery | $15–$25 | Unlimited (with sun) | Off-grid sites |
| PoE splitter (if Ethernet available) | $10 | Unlimited | Wired permanent installs |

**Solar power note for E&F:**
A 5W solar panel with a TP4056 charge controller and a 3.7V 6000 mAh LiPo battery runs an ESP32 sensor node indefinitely in most climates. Do **not** use deep sleep on this node: the cutoff must watch the clamp CT and the floats every 5 seconds, so the ESP32 stays awake (~120 mA). A battery-powered node that goes flat also means the permit outlet opens and the pump stops, which is safe but stops your floods. Keep the node on mains via a USB charger if you can.


---


[↑ Back to TOC](#table-of-contents)

## 16. Automation BOM by Tier

Prices are typical US online prices; rand figures use R18 = $1.

### Tier 1 — Off-the-Shelf ($40–$86)

| Item | Cost |
|---|---|
| Shelly Plug US smart plug (auto-off 50 min, power-on default ON, auto-update off) | $15–$20 (R270–R360) |
| Govee H5179 WiFi thermo-hygrometer (air; no hub needed) | $25 (R450) |
| Battery-backup digital timer (if not already owned) | $12–$16 (R216–R288) |
| WiFi camera (optional) | $25 (R450) |
| **Tier 1 total** | **$40–$86 (R720–R1,548)** |

The Govee H5075 is cheaper but Bluetooth-only; it needs a Govee hub (about $20 more) to send alerts. SA: use the Shelly Plus Plug S (230 V) and set the same auto-off.

### Tier 2 — ESP32 Sensor Node ($107)

| Item | Cost |
|---|---|
| ESP32-WROOM-32 DevKit | $6 (R108) |
| Listed relay outlet with low-voltage input (IoT Relay or equal; use its "normally OFF" outlet) | $32 (R576) |
| SCT-013-000 clamp CT (100 A : 50 mA) | $9 (R162) |
| AC line splitter with 10x loop (for clamp meters) | $12 (R216) |
| CT interface parts: 3.5 mm jack, 220 Ω burden, 2 × 10 kΩ, 10 µF | $3 (R54) |
| Float switch × 3 (drain check, one per table) | $12 (R216) |
| DS18B20 waterproof probe (solution temperature) | $3 (R54) |
| JSN-SR04T waterproof ultrasonic (reservoir level) | $5 (R90) |
| Resistor pack (4.7 kΩ, 1 kΩ, 2 kΩ) | $2 (R36) |
| Dupont jumper wires (40-pack) | $3 (R54) |
| Proto board | $3 (R54) |
| IP65 junction box (6 × 4 × 2¾ in / 150 × 100 × 70 mm) | $6 (R108) |
| PG7 cable glands (10-pack, for the box and the floats) | $3 (R54) |
| USB charger 5 V / 1 A + 6½ ft (2 m) cable | $8 (R144) |
| **Tier 2 total** | **$107 (R1,926)** |

No hobby relay board and no ACS712: nothing on the ESP32 side touches mains.

### Tier 3 — Full Monitoring ($108, adds to Tier 2)

| Item | Add to Tier 2 cost |
|---|---|
| ADS1115 16-bit ADC (I2C) | $5 (R90) |
| DFRobot Gravity pH kit SEN0161-V2 | $35 (R630) |
| DFRobot Gravity EC kit DFR0300 | $45 (R810) |
| FC-37 rain sensor | $3 (R54) |
| SHT31 air temperature + humidity (I2C) | $5 (R90) |
| pH calibration buffers (pH 4.0 + 7.0 sachets × 3 sets) | $6 (R108) |
| EC calibration solution (1,413 µS/cm, 8.5 fl oz / 250 mL) | $5 (R90) |
| Sensor cell (1¼ in / 32 mm PVC tee + rubber grommets) | $4 (R72) |
| **Tier 3 additions** | **$108 (R1,944)** |
| Raspberry Pi 4 for a local dashboard (optional) | +$55 (R990) |

### Tier 4 — Automated Control ($63–$69, adds to Tier 3)

| Item | Add to Tier 3 cost |
|---|---|
| 4-channel low-voltage MOSFET/relay module (12 V DC loads only; the pump stays on the Tier 2 permit outlet) | $5 (R90) |
| 12 V DC peristaltic pump × 3 (pH Down, Stock A, Stock B) | $30 (R540) |
| 12 V / 2 A power supply (for the peristaltic pumps) | $8 (R144) |
| Silicone dosing tube (6½ ft / 2 m per pump × 3) | $6 (R108) |
| Non-return valves × 3 (one per dosing line) | $5 (R90) |
| Stock bottles × 3 (1 US qt / 1 L opaque HDPE) | $5 (R90) |
| Inline kill switch on the 12 V supply | $4 (R72) |
| 80 mm 12 V fan for reservoir cooling (optional) | $6 (R108) |
| **Tier 4 additions** | **$63–$69 (R1,134–R1,242)** |

### Combined Tier Totals

| Tier | Adds | Cumulative (building up from Tier 1) |
|---|---|---|
| Tier 1 | $40–$86 (R720–R1,548) | $40–$86 (R720–R1,548) |
| Tier 2 | $107 (R1,926) | $152–$193 (R2,736–R3,474) |
| Tier 3 | $108 (R1,944), Pi +$55 optional | $260–$301 (R4,680–R5,418) |
| Tier 4 | $63–$69 (R1,134–R1,242) | $323–$370 (R5,814–R6,660) |


---


[↑ Back to TOC](#table-of-contents)

## 17. Common Pitfalls

### Pitfall 1 — Float Switch Placed at Wrong Height

**Problem:** Float switch mounted at the wrong height breaks drain confirmation. Too high (at or above the standpipe tip) and it never submerges — drain confirmation reads OK even when the table is holding water. Too low (right at the table floor) and a small residual puddle keeps it reading SUBMERGED after an otherwise healthy drain — false alerts on every cycle.

**Prevention:**
```
CORRECT FLOAT SWITCH PLACEMENT:
  Height: 1¼–1½ in (3–4 cm) ABOVE the table floor
  → Below the flood waterline (standpipe tip is about ¾ in / 2 cm
    below the LECA surface; e.g. 5 in / 13 cm bed → tip near 4¼ in / 11 cm)
    so the switch reads ON at full flood
  → Above any residual puddle so the switch reads OFF after drain
  NOT at or above standpipe height (water level never exceeds this
  in normal operation — switch would never submerge)
  NOT flush with the table floor (residual puddle = permanent ON)

  Verify placement:
  1. Run a test flood cycle.
  2. At flood peak (pump running, table flooded to overflow):
     float switch SHOULD be submerged = reads ON.
  3. After pump off, 20 min into drain:
     float switch SHOULD be dry = reads OFF.
  4. If float switch never reads OFF during a healthy drain:
     it is placed too low — raise it ¾ in (2 cm) and re-test.
  5. If float switch never reads ON during a flood:
     it is placed too high — lower it and re-test.
```

### Pitfall 2 — Reservoir Level Read During a Flood

**Problem:** During a flood, 26–32 US gal (98–121 L) of solution is out in the tables, so the reservoir level is supposed to be low. Read at that moment, a healthy reservoir looks short, and an alert set on it fires at every flood. The pump also stirs the surface, which upsets the JSN-SR04T.

**Prevention:**
- Judge the reservoir only **between floods, with the tables drained**. `firmware/ef-cutoff.yaml` already does this: the "Reservoir low" sensors hold their last state while the pump runs or any float is up.
- Mount the sensor in a calm corner, away from the return line, and hang a baffle (rigid foam or plastic sheet) between the return splash and the sensor.
- Mark the 45, 42 and 40 US gal (170, 159 and 151 L) lines on the tank wall so you can check the sensor by eye.

### Pitfall 3 — Dosing During Active Flood Cycle

**Problem:** Automated dosing fires during a flood. The probes in the sensor cell read fast-moving solution while part of the volume is out in the tables, so the reading is not the settled reservoir value. The doser reacts to it and overdoses.

**Prevention:** Add a flood interlock to every dosing rule. With the Tier 2 node's names, the check in an ESPHome lambda is:

```cpp
// Dose only when the pump is off, the tables have drained (normal drain is
// 20 min or less), and the reservoir has settled for 5 more minutes.
if (id(pump_running).state) return;
if (id(float_t1).state || id(float_t2).state || id(float_t3).state) return;
if (millis() - id(pump_off_at) < 25UL * 60000UL) return;
// ... dosing script call goes here ...
```

### Pitfall 4 — Timer Set to Wrong Flood Duration

**Problem:** Flood duration set too long on the timer. Instead of fill plus a 15–30 minute flood, the timer is set to 2 hours (a common error with an unfamiliar digital timer). The tables reach overflow in 9–12 minutes and then overflow for the rest of the 2 hours, and the roots sit in water.

**Prevention:**
- Program pump-on time = measured fill time + flood (max 42 min); the cutoff is 50 min.
- Tier 1: the Shelly's 50-minute auto-off ends the run on the plug itself. Tier 2: the clamp CT sees more than 50 minutes of continuous draw and the ESP32 opens the permit outlet and latches.
- After every timer change, watch the first flood from start to overflow and time it.

### Pitfall 5 — Skip Calibration on Inline pH/EC Probes

**Problem:** Inline probes are calibrated once, then left for months. Drift is gradual and invisible. Automated dosing acts on wrong data — pH actually 5.0 but probe reads 5.8, so no pH Up is added when it should be, and plants show phosphorus and iron deficiency from chronic low pH.

**Prevention:** Calibrate pH probes every 2–4 weeks, EC probes every 4–8 weeks. A calibration due reminder is included in the daily/weekly dashboard summary. The two-point pH calibration (pH 4.0 and 7.0 buffers) takes under 5 minutes once you have the buffers ready.

### Pitfall 6 — Ignoring Drain EC vs. Reservoir EC Drift

**Problem:** Reservoir EC maintained at 1.4 by automated dosing. Media EC (within the LECA pores) gradually accumulates to 2.8 over 8 weeks. Plants show tip burn and stunted growth. Grower checks reservoir EC (reads 1.4), checks pH (fine), tests solution temp (fine). Cannot diagnose the problem because the automated dosing is maintaining reservoir parameters perfectly while the media itself is concentrating salts.

**Prevention:** Monthly manual drain EC test (see Section 7.4). If drain water EC consistently exceeds reservoir EC by more than 0.3 mS/cm, schedule a flush cycle. Add a calendar reminder for the first of each month: "Test drain EC at next flood cycle."

### Pitfall 7 — Alert Fatigue from Flood-Time False Alarms

**Problem:** A reservoir alert fires 3–4 times a day, at every flood, because the level is read while solution is out in the tables (see Pitfall 2). You start ignoring reservoir alerts. The day the reservoir really is low, you miss it.

**Prevention:** Mask level alerts while the pump runs or any float is up, and judge only the settled reading between floods. ESPHome's `heartbeat` filter does **not** smooth anything; it only re-sends the last value on a fixed schedule. To smooth the ultrasonic reading, use `median` (the node uses a median of 5) or `sliding_window_moving_average`. In Grafana, alert on `reservoir_gal` only where `pump_running = 0`, and require the condition to hold for 10 minutes.

### Pitfall 8 — A Stuck-OFF Restart Fighting the Stuck-ON Cutoff

The primary safety action is the stuck-ON cutoff: pump draw over 50 minutes, or a float still up 45 minutes after pump-off, and the ESP32 opens the permit outlet and latches. A stuck-OFF restart is a convenience, and this guide does not build one.

**Problem:** A "backup timer" that switches the pump on its own, wired around the permit outlet, can power the pump while the cutoff has latched. It can also hold the pump on after the main timer has turned it off. Either way it defeats the one device that protects the roots.

**Prevention:**
- If you add any second timer or a restart relay, wire it **upstream of the permit outlet**, never around it. The permit has the last word.
- Never let the ESP32 start floods. It only cuts power.
- A missed flood is tolerable: moist LECA buffers the roots for 8–24 hours, and the flood count (Section 14.5) tells you it happened. Fix the timer instead of automating around it.

---

### Pitfall 9 — WiFi Outage Creates a Silent Monitoring Blackout

**Problem:** The ESP32 loses WiFi. Data stops and no alerts go out. The cutoff itself keeps working, because it runs on the ESP32 from the clamp CT and the floats, and the Tier 1 plug's auto-off runs on the plug. If the ESP32 dies or loses power, the permit outlet opens and the pump stops. What you lose is **visibility**: silence looks the same as "all fine".

In E&F a flood that does not end makes no sound and looks like a normal flood until you walk over. So a silent node must raise an alert of its own.

**Prevention — three layers:**

**Layer 1: Firmware that never reboots itself into trouble (already in `firmware/ef-cutoff.yaml`):**

```yaml
wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
  reboot_timeout: 0s   # keep running the cutoff; do not reboot for WiFi

api:
  encryption:
    key: !secret api_key
  reboot_timeout: 0s
```

There is no fallback hotspot with a printed password. A reboot would not lose the latch (it is restored), but there is no reason to reboot a working safety loop because the router is down.

**Layer 2: Grafana alert rules (fastest to set up):**

Rule "E&F node offline":

```flux
from(bucket: "ebb-and-flow")
  |> range(start: -15m)
  |> filter(fn: (r) => r._measurement == "ef" and r.node == "ef-cutoff" and r._field == "floods_today")
  |> count()
```

- Condition: last value **below 1**, evaluated every 1 min, pending 0 min.
- **Alert state if no data: Alerting.** This setting is what makes it fire: with no points in 15 minutes the query returns nothing, and Grafana's default for "no data" is not an alert.
- Contact point: Telegram. Message: "E&F node ef-cutoff silent 15 min. Cutoff still runs on the ESP32. Go check the node and the tables."

Rule "E&F cutoff latched": same filter with `r._field == "cutoff_latched"`, `|> last()`, condition **above 0**.

**Layer 3 (alternative or extra): Python watchdog on any always-on Linux box:**

It checks every field the node posts, alerts once per new problem, sends an all-clear, and keeps running through network errors.

```python
#!/usr/bin/env python3
"""ef_watchdog.py: dead-man and fault monitor for the E&F node ef-cutoff.
Run every 5 min by a systemd --user timer. Settings come from environment
variables (EnvironmentFile), never from this file."""
import json, os, time
from pathlib import Path

import requests
from influxdb_client import InfluxDBClient

INFLUX_URL    = os.environ["INFLUX_URL"]          # https://<region>.cloud2.influxdata.com
INFLUX_TOKEN  = os.environ["INFLUX_READ_TOKEN"]   # read-only token
INFLUX_ORG    = os.environ["INFLUX_ORG"]
INFLUX_BUCKET = os.environ.get("INFLUX_BUCKET", "ebb-and-flow")
TG_TOKEN      = os.environ["TELEGRAM_TOKEN"]
TG_CHAT       = os.environ["TELEGRAM_CHAT_ID"]

NODE      = "ef-cutoff"
FIELDS    = ["solution_temp", "pump_current", "pump_running", "floods_today",
             "table1_up", "table2_up", "table3_up", "reservoir_gal",
             "cutoff_latched"]
STALE_MIN = 10
MIN_GAL   = 40.0
STATE = Path(os.environ.get("XDG_STATE_HOME", str(Path.home() / ".local/state"))) \
        / "ef-watchdog" / "state.json"


def last_values():
    flux = f'''from(bucket: "{INFLUX_BUCKET}")
  |> range(start: -2h)
  |> filter(fn: (r) => r._measurement == "ef" and r.node == "{NODE}")
  |> last()'''
    with InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG,
                        timeout=20_000) as client:
        tables = client.query_api().query(flux)
    out = {}
    for table in tables:
        for rec in table.records:
            out[rec.get_field()] = (rec.get_value(), rec.get_time().timestamp())
    return out


def find_problems():
    try:
        last = last_values()
    except Exception as exc:  # network, DNS, auth, timeout
        return {"influx": f"Watchdog cannot read InfluxDB: {exc.__class__.__name__}"}
    now, probs = time.time(), {}
    for f in FIELDS:
        if f not in last:
            probs[f"stale:{f}"] = f"{f}: no data for 2 h"
        elif (now - last[f][1]) / 60 > STALE_MIN:
            probs[f"stale:{f}"] = f"{f}: silent over {STALE_MIN} min"
    val = lambda f: last.get(f, (None, 0))[0]
    if val("cutoff_latched") == 1:
        probs["latched"] = "CUTOFF LATCHED: pump power is off. Fix the cause, then press Reset cutoff."
    gal = val("reservoir_gal")
    if val("pump_running") == 0 and gal is not None and gal < MIN_GAL:
        probs["low"] = f"Reservoir {gal:.1f} US gal between floods (minimum {MIN_GAL:.0f})"
    return probs


def send(text):
    try:
        r = requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage",
                          data={"chat_id": TG_CHAT, "text": text}, timeout=15)
        return r.ok
    except requests.RequestException:
        return False


def main():
    old = {}
    if STATE.exists():
        try:
            old = json.loads(STATE.read_text())
        except ValueError:
            old = {}
    new = find_problems()
    added = [new[k] for k in new if k not in old]
    sent = True
    if added:
        sent = send("E&F WATCHDOG\n" + "\n".join(added) +
                    "\nThe cutoff runs on the ESP32; go and look at the tables.")
    elif old and not new:
        sent = send("E&F watchdog: all clear, node ef-cutoff reporting normally.")
    if sent:  # if Telegram failed, keep the old state so we retry next run
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(new))


if __name__ == "__main__":
    main()
```

Install it in your home directory (no root needed), in a virtual environment:

```bash
mkdir -p ~/ef-watchdog && cp ef_watchdog.py ~/ef-watchdog/
python3 -m venv ~/ef-watchdog/venv
~/ef-watchdog/venv/bin/pip install influxdb-client requests
```

`~/.config/ef-watchdog.env` (`chmod 600`; never commit it):

```ini
INFLUX_URL=https://<region>.cloud2.influxdata.com
INFLUX_READ_TOKEN=<read-only token>
INFLUX_ORG=<org>
INFLUX_BUCKET=ebb-and-flow
TELEGRAM_TOKEN=<bot token>
TELEGRAM_CHAT_ID=<chat id>
```

`~/.config/systemd/user/ef-watchdog.service`:

```ini
[Unit]
Description=E&F node watchdog

[Service]
Type=oneshot
EnvironmentFile=%h/.config/ef-watchdog.env
ExecStart=%h/ef-watchdog/venv/bin/python %h/ef-watchdog/ef_watchdog.py
```

`~/.config/systemd/user/ef-watchdog.timer`:

```ini
[Unit]
Description=Run the E&F watchdog every 5 minutes

[Timer]
OnBootSec=2min
OnUnitActiveSec=5min

[Install]
WantedBy=timers.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now ef-watchdog.timer
loginctl enable-linger "$USER"   # keep user timers running when logged out
```

> **Why E&F makes this more urgent than NFT:** In NFT, a pump failure causes wilting, which is obvious within a few hours. In E&F, a stuck-ON pump keeps the tables flooded and just recirculates; the reservoir does not empty and nothing looks wrong. Roots rot in 2–4 hours. The on-device cutoff handles the pump; the 10-minute watchdog makes sure you hear about it.

---

### Pitfall 10 — Analog Sensor Noise Causing False Dosing Triggers

**Problem:** The ESP32's built-in ADC is noisy and non-linear. pH readings can swing ±0.2–0.5 units from electrical noise alone. With automated dosing, a reading that dips to 5.1 for a moment triggers an unneeded dose, and repeated false doses can push pH far out of range before you notice.

**Prevention — use the ADS1115 (already in the Tier 3 BOM, $5 / R90):** do not put pH or EC on the ESP32's own ADC pins.

| | ESP32 internal ADC | ADS1115 external ADC |
|---|---|---|
| Resolution | 12-bit (4,096 steps) | 16-bit (65,536 steps) |
| Noise (typical) | ±15–30 mV | ±0.1–0.5 mV |
| Cost | Free | $5 (R90) |
| Interface | Dedicated GPIO pin | I2C (shared bus) |

**ADS1115 wiring:**

| ADS1115 pin | Connects to |
|---|---|
| VDD | 3.3 V |
| GND | GND |
| SCL | GPIO22 (shared I2C bus) |
| SDA | GPIO21 (shared I2C bus) |
| ADDR | GND (address 0x48) |
| A0 | pH board OUT |
| A1 | EC board OUT |
| A2, A3 | Spare (Zone C soil sensors) |

**ESPHome YAML — ADS1115 with pH and EC** (same calibration as `firmware/nft-monitor.yaml`; replace the points with your own buffer readings):

```yaml
i2c:
  sda: GPIO21
  scl: GPIO22
  scan: true

ads1115:
  - address: 0x48

sensor:
  - platform: ads1115
    multiplexer: "A0_GND"
    gain: 4.096
    name: "pH"
    id: ph_sensor
    unit_of_measurement: "pH"
    accuracy_decimals: 2
    update_interval: 15s
    filters:
      - sliding_window_moving_average:
          window_size: 4
      - calibrate_linear:
          - 1.50 -> 7.0    # volts in pH 7.0 buffer
          - 2.03 -> 4.0    # volts in pH 4.0 buffer

  - platform: ads1115
    multiplexer: "A1_GND"
    gain: 4.096
    name: "EC"
    id: ec_sensor
    unit_of_measurement: "mS/cm"
    accuracy_decimals: 2
    update_interval: 15s
    filters:
      - sliding_window_moving_average:
          window_size: 4
      - calibrate_linear:
          - 0.00 -> 0.0
          - 0.70 -> 1.413  # volts in 1,413 µS/cm solution
```

**E&F-specific note — never dose on a single reading:** dose only from the filtered value, only with the flood interlock in Pitfall 3, and with at least 15 minutes between doses. Each dosing script must also switch its pump off after a fixed maximum (30 seconds), as in `firmware/nft-monitor.yaml`.

---


[↑ Back to TOC](#table-of-contents)

## 18. Upgrade Path — From Tier 1 to Tier 4

The system is explicitly designed to grow in stages. Never feel obligated to rush to a higher tier. Each tier provides meaningful value on its own.

```mermaid
timeline
    title Recommended E&F automation timeline
    First grow, months 1–2 : Tier 0 (manual) : Learn fill and drain times : Daily 30-second drain check : Paper logbook
    Month 2 : Tier 1, +$40–$86 : Shelly 50-min auto-off cuts a stuck-ON pump : Flood log and missed-flood alert : 24/7 air temperature alerts
    Months 3–4 : Tier 2, +$107 : ESP32 latching cutoff on the permit outlet : Float drain check 45 min after pump-off : Reservoir gallons between floods : Grafana and Telegram
    Season 2 : Tier 3, +$108 (Pi +$55 optional) : pH and EC via ADS1115 : Rain sensor and EC correlation : Season-on-season history
    Seasons 2–3 : Tier 4, +$63–$69 : 12 V dosing with flood interlock : Check the dashboard once a day : Top up stock bottles weekly
```

**Total over two seasons: $323–$370 (R5,814–R6,660).** That is about the price of a mid-range commercial controller, but every part is repairable, and you understand each failure it can catch.

### Upgrade Decision Flowchart

```mermaid
flowchart TD
    START["Where are you now?"]

    Q1{"Do you know if your<br/>flood cycles are<br/>actually happening?"}
    Q2{"Do you know your<br/>reservoir level<br/>without looking?"}
    Q3{"Do you know if each<br/>table drained completely<br/>after the last flood?"}
    Q4{"Do you see EC/pH<br/>continuously on<br/>a dashboard?"}
    Q5{"Does EC/pH adjust<br/>itself automatically?"}
    Q6["🎉 Tier 4 — fully automated<br/>Ebb and Flow system. Enjoy!"]

    A1["Add Tier 1:<br/>Shelly plug on pump<br/>→ flood cycle visibility<br/>+ 50-min auto-off"]
    A2["Add Tier 2:<br/>ESP32 + JSN-SR04T + clamp CT<br/>→ reservoir gallons<br/>+ flood cycle counter"]
    A3["Add Tier 2:<br/>Float switches per table<br/>+ permit outlet<br/>→ latching drain and stuck-ON cutoff"]
    A4["Add Tier 3:<br/>EC/pH probes + Grafana<br/>→ continuous water quality"]
    A5["Add Tier 4:<br/>12 V peristaltic pumps<br/>+ low-voltage MOSFET module<br/>→ automated dosing"]

    START --> Q1
    Q1 -->|NO| A1
    Q1 -->|YES| Q2
    Q2 -->|NO| A2
    Q2 -->|YES| Q3
    Q3 -->|NO| A3
    Q3 -->|YES| Q4
    Q4 -->|NO| A4
    Q4 -->|YES| Q5
    Q5 -->|NO| A5
    Q5 -->|YES| Q6
```


---


[↑ Back to TOC](#table-of-contents)

## Summary — What Each Tier Gives You

| Capability | Tier 0 | Tier 1 | Tier 2 | Tier 3 | Tier 4 |
|---|---|---|---|---|---|
| Temperature monitoring | 2×/day | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ |
| Humidity monitoring | ❌ | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ | 24/7 ✅ |
| Flood cycle confirmation | Manual count | Smart plug ✅ | Clamp CT ✅ | ✅ | ✅ |
| Stuck-ON detection | Next check | Smart plug ✅ | Clamp CT ✅ | ✅ | ✅ |
| Reservoir level (between floods) | Visual | Visual | US gal 24/7 ✅ | ✅ | ✅ |
| Drain confirmation (per table) | Manual 30s check | ❌ | Float switches ✅ | ✅ | ✅ |
| pH monitoring | 2×/day | 2×/day | 2×/day | 24/7 ✅ | 24/7 ✅ |
| EC monitoring | 2×/day | 2×/day | 2×/day | 24/7 ✅ | 24/7 ✅ |
| Rain dilution detection | ❌ | ❌ | ❌ | Rain sensor ✅ | ✅ |
| Phone alerts | ❌ | Smart plug app ✅ | Telegram ✅ | ✅ | ✅ |
| Dashboard | ❌ | App only | Basic web page | Full Grafana ✅ | Full Grafana ✅ |
| Historical data | Paper log | App (20 days) | 30+ days | 30+ days | 30+ days |
| Automated pH dosing | ❌ | ❌ | ❌ | ❌ | ✅ |
| Automated EC dosing | ❌ | ❌ | ❌ | ❌ | ✅ |
| Stuck-ON cutoff (open the pump circuit) | ❌ | Shelly 50-min auto-off | ESP32 latch: >50 min draw; float up 45 min after pump-off; float up >75 min; float rising with no draw (CT fault) | Same cutoff | Same cutoff; dosing adds nothing |
| Stuck-OFF restart | ❌ | ❌ | ❌ | ❌ | Not built; any backup timer feeds through the permit |
| Daily time required | 10–15 min | 5–10 min | 5 min | 3–5 min | 1–2 min |

> A stuck-ON pump rots roots in 2–4 hours. The safety action is to **cut pump power**. Program pump-on time = measured fill time + flood (max 42 min); the cutoff is 50 min. Tier 1: the Shelly plug's own 50-minute auto-off turns the outlet off, then alerts. Tier 2+: the ESP32 opens the permit outlet and latches when the clamp CT sees more than 50 minutes of continuous draw, or when any table float is still up 45 minutes after pump-off (normal drain is 20 minutes or less), then alerts. Texting alone is never enough once you have automation. A backup timer that only recovers a stuck-OFF pump is secondary and must feed through the permit. Dosing (Tier 4) does not introduce the cutoff — it was already required.


[↑ Back to TOC](#table-of-contents)

---

> **Previous:** [Guide 12 — Budget and Sourcing](./12-budget-and-sourcing.md)


---

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
