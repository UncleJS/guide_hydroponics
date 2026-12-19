# Comparison Guide 03 — Automation: NFT vs Ebb & Flow vs Dutch Bucket vs Kratky
## How sensor priorities, failure modes, and automation architecture differ between the four systems

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)


---

## Table of Contents

- [Introduction](#introduction)
- [1. What Automation Is Solving in Each System](#1-what-automation-is-solving-in-each-system)
  - [NFT Failure Mode Hierarchy](#nft-failure-mode-hierarchy)
  - [E&F Failure Mode Hierarchy](#ef-failure-mode-hierarchy)
  - [Dutch Bucket Failure Mode Hierarchy](#dutch-bucket-failure-mode-hierarchy)
  - [Kratky Failure Mode Hierarchy](#kratky-failure-mode-hierarchy)
  - [Different Problems, Different Priorities](#different-problems-different-priorities)
- [2. Essential Monitoring (All Four Systems)](#2-essential-monitoring-all-four-systems)
  - [Temperature](#temperature)
  - [EC and pH](#ec-and-ph)
  - [Reservoir Level](#reservoir-level)
- [3. NFT-Specific Automation](#3-nft-specific-automation)
  - [Flow Confirmation: The #1 NFT Sensor](#flow-confirmation-the-1-nft-sensor)
  - [Pump Health Monitoring](#pump-health-monitoring)
  - [Water Temperature](#water-temperature)
  - [NFT Automation Priority Stack](#nft-automation-priority-stack)
- [4. E&F-Specific Automation](#4-ef-specific-automation)
  - [Drain Confirmation: The #1 E&F Sensor](#drain-confirmation-the-1-ef-sensor)
  - [Timer Failure Detection](#timer-failure-detection)
  - [Flood Cycle Logging](#flood-cycle-logging)
  - [Stuck-ON Detection and Auto-Shutoff](#stuck-on-detection-and-auto-shutoff)
  - [E&F Automation Priority Stack](#ef-automation-priority-stack)
- [5. Dutch Bucket-Specific Automation](#5-dutch-bucket-specific-automation)
  - [Stuck OFF Is the Main Risk](#stuck-off-is-the-main-risk)
  - [Tier 1 Required Safety: Float Plus Smart Plug](#tier-1-required-safety-float-plus-smart-plug)
  - [Tier 2 Monitoring Node](#tier-2-monitoring-node)
  - [Dutch Bucket Automation Priority Stack](#dutch-bucket-automation-priority-stack)
- [6. Kratky Monitoring](#6-kratky-monitoring)
  - [No Safety Interlock](#no-safety-interlock)
  - [Monitoring Tiers](#monitoring-tiers)
  - [Kratky Monitoring Priority Stack](#kratky-monitoring-priority-stack)
- [7. Automation Tiers and Costs by System](#7-automation-tiers-and-costs-by-system)
  - [Tier 1: Phone Alerts and the First Safety Action](#tier-1-phone-alerts-and-the-first-safety-action)
  - [Tiers 2 and 3: ESP32 Node, Probes and Dashboard](#tiers-2-and-3-esp32-node-probes-and-dashboard)
  - [Tier 4: Dosing (NFT and Ebb and Flow Only)](#tier-4-dosing-nft-and-ebb-and-flow-only)
- [8. Wiring and Relay Control](#8-wiring-and-relay-control)
  - [Controlling Pumps from a Microcontroller](#controlling-pumps-from-a-microcontroller)
  - [Safety Rules for Mains Circuits](#safety-rules-for-mains-circuits)
  - [ESP32 Wiring Diagram: Combined NFT + E&F System](#esp32-wiring-diagram-combined-nft--ef-system)
- [9. Alert Logic Comparison](#9-alert-logic-comparison)
  - [NFT Alert Conditions](#nft-alert-conditions)
  - [E&F Alert Conditions](#ef-alert-conditions)
  - [Dutch Bucket Alert Conditions](#dutch-bucket-alert-conditions)
  - [Kratky Alert Conditions](#kratky-alert-conditions)
  - [Shared Alert Conditions](#shared-alert-conditions)
- [10. Dashboard Design for a Multi-System Setup](#10-dashboard-design-for-a-multi-system-setup)
- [11. Automation Decision Guide](#11-automation-decision-guide)

---


[↑ Back to TOC](#table-of-contents)

## Introduction

All four systems benefit from monitoring, but what each one needs, and why, is different:

| System | Greatest risk | What automation must do |
|--------|---------------|-------------------------|
| **NFT** | Pump stops: roots in the channel dry in 15–30 minutes | Confirm flow on **each** return |
| **Ebb and Flow** | Timer or pump stuck **ON**: the flood never ends and roots rot in 2–4 hours | **Cut pump power** on the device: 50 min of continuous draw, or a table float still up 45 min after pump-off |
| **Dutch bucket** | Timer stuck **OFF**: perlite dries in 6–12 hours on a 90–100°F (32–38°C) afternoon | A low-level float that cuts pump power, **plus** a missed-cycle smart-plug alert. Both from Tier 1 |
| **Kratky** | Hot solution above 77°F (25°C) | **Monitor only.** Nothing is powered, so there is no interlock |

This guide maps the automation priorities, sensor types, wiring patterns, and alert logic for each system, and then shows how to run one dashboard across several systems.

> **Which system?** For a guided answer, use the decision tool at [site/index.html](../../site/index.html). This file compares automation only.


---


[↑ Back to TOC](#table-of-contents)

## 1. What Automation Is Solving in Each System

### NFT Failure Mode Hierarchy

In NFT, the solution film flows continuously. The failure modes, ranked by severity:

| Severity | Failure | Time to damage | Detectable by |
|---|---|---|---|
| Critical | Pump stops (no flow) | 15–30 minutes in warm weather | Flow sensor on that loop’s return |
| Critical | Return pipe blocks (roots, debris) | 2–4 hours | Water level sensor in catch tank |
| High | pH drift outside 5.5–6.5 | 24–48 hours | pH probe in reservoir |
| High | EC crash or spike | 12–24 hours | EC probe in reservoir |
| High | Reservoir runs dry | 4–8 hours | Float switch in reservoir |
| Medium | Water temperature above 77°F (25°C) | 24–48 hours | Temperature probe in each reservoir |
| Low | Algae growth (light leak) | Weeks | Visual inspection |

The pattern: **flow is everything** in NFT. If solution is moving, the system is functional. If it stops, damage begins within minutes to hours.

### E&F Failure Mode Hierarchy

In E&F, the pump runs on a timer. The failure modes, ranked by severity:

| Severity | Failure | Time to damage | Detectable by |
|---|---|---|---|
| Critical | Timer stuck ON (pump runs continuously) | 2–4 hours root rot | Smart-plug auto-off after 50 min of continuous draw (Tier 1) and float × 3 + listed relay outlet (Tier 2) |
| Critical | Flood not draining (blockage at drain port) | 2–4 hours root rot | Float × 3 (one per table): still up 45 min after pump-off → open the pump permit outlet |
| High | Timer stuck OFF (pump never runs) | 8–24 hours (moist LECA buffer) | Flood cycle counter (expected flood not detected) |
| High | Reservoir low | 1–2 floods skipped | Level read between floods: warn below 42 US gal (159 L), stop floods below 40 US gal (151 L) |
| High | pH drift outside 5.5–6.5 | 24–48 hours | pH probe in reservoir |
| High | EC spike in media | Days to weeks | Media EC measurement |
| Medium | Water temperature extremes | 24–48 hours | Temperature probe |
| Low | Salt crust accumulation | Weeks | EC trend analysis |

The pattern: **drain confirmation is everything** in E&F. Knowing that the table is draining correctly after each flood cycle is the single most critical automation task. Timer failure (stuck ON) or a blocked drain that prevents drain-back will cause root rot faster than almost any other fault.

### Dutch Bucket Failure Mode Hierarchy

In a Dutch bucket system, a digital timer runs the pump for 3–5 minutes every 30 minutes in summer (07:00–19:00) and every 60 minutes in spring and fall. The failure modes, ranked by severity:

| Severity | Failure | Time to damage | Detectable by |
|---|---|---|---|
| Critical | Timer stuck OFF, pump dead, plug tripped, power cut | Dry and wilting in about 6–12 hours on a 90–100°F (32–38°C) afternoon | Smart plug: no pump draw for 2 scheduled cycles (Tier 1) |
| High | Tank low from uptake: 6–10 US gal (23–38 L) a day in July | 2–3 days | Float opens at 20 US gal (76 L) and stops the pump, which then shows as missed cycles |
| Medium | Timer stuck ON | Low root risk: buckets keep draining back. The danger is the pump running dry | Low-level float cuts pump power (Tier 1); "Cycle too long" alert (Tier 2) |
| Medium | Solution above 77°F (25°C) | Hours in a heat wave | DS18B20 in the tank (Tier 2) |
| Low | One dripper clogs | Days | Weekly catch-cup audit, not alerts |

The pattern: **the alert you cannot do without is the one that fires when cycles stop.** This is the opposite of Ebb and Flow.

### Kratky Failure Mode Hierarchy

Kratky has no pump, heater, valve or timer. The failure modes, ranked by severity:

| Severity | Failure | Time to damage | Detectable by |
|---|---|---|---|
| High | Solution above the 77°F (25°C) action line | Hours to days in a heat wave: oxygen falls, root rot rises | Solution probe with a phone alert (Tier 1) |
| Medium | Fruiting tote level near one-third | Days | One-third-line float in G2 and F1 (Tier 2) |
| Low | EC and pH drift | Weeks; pH drifts about 0.1–0.3 a week | A weekly pen reading. Submerged probes are not worth it in a still tote |

The pattern: **solution temperature is the one reading that changes while you are away.** Every device only reads and alerts. None of them controls anything.

### Different Problems, Different Priorities

| Priority | NFT | Ebb and Flow | Dutch bucket | Kratky |
|---|---|---|---|---|
| #1 | Flow confirmation on each return | Stuck-ON cutoff (smart plug, then float × 3 + permit outlet) | Low-level float **and** missed-cycle smart-plug alert | Solution temperature alert at 77°F (25°C) |
| #2 | Reservoir level | Flood cycle counter / timer health | Tank level (settled) and cycle length | One-third-line float in the fruiting tote |
| #3 | pH / EC | pH / EC | Solution temperature | Air temperature in the shade |
| #4 | Water temperature | Reservoir level | pH / EC, tank and runoff | pH / EC by hand, weekly |
| #5 | Air temperature | Air temperature / VPD | Runoff confirmation (optional cup) | Battery and probe-fault alerts |

**Do not swap these priorities between systems.** A grower who installs only a temperature sensor and pH logger on an E&F system has missed the most critical sensor. A grower who copies the E&F stuck-ON cutoff to a Dutch bucket system and skips the missed-cycle alert has guarded against the wrong failure.


---


[↑ Back to TOC](#table-of-contents)

## 2. Essential Monitoring (All Four Systems)

The following readings are high-value in every system.

### Temperature

**Air temperature and humidity** (measures VPD — Vapor Pressure Deficit):
- Sensor: DHT22 or SHT31 (SHT31 is more accurate and stable)
- Location: inside the canopy zone, shaded from direct sun, at canopy height
- Alert: air temperature above 90°F (32°C) or below 41°F (5°C); relative humidity above 85% (disease risk)

**Water / solution temperature:**
- Sensor: DS18B20 waterproof probe
- Location: submerged in the reservoir; in Kratky, in the warmest greens tote (G2) and the tomato tote (F1)
- Target: 64–72°F (18–22°C)
- Alert: above 77°F (25°C) (dissolved oxygen drops, Pythium risk rises); below 54°F (12°C) (nutrient uptake slows severely)

### EC and pH

Automated EC and pH monitoring requires submersible probes in the reservoir. Options:
- **Atlas Scientific** EZO-EC and EZO-pH circuit boards with their probe set ($100–150 / R1,800–R2,700 combined) — highest quality; I2C interface; Raspberry Pi and ESP32 compatible
- **Gravity Analog** EC/pH probes from DFRobot (~$20–30 / R360–R540 each) — lower accuracy; adequate for monitoring and alerts; not suitable for closed-loop dosing without calibration

**Calibration requirement:** All EC and pH probes require calibration on initial setup and every 4–8 weeks. Keep calibration solution on hand and log calibration dates.

**Kratky exception:** EC and pH drift slowly in a still tote, and submerged probes drift, foul and need weekly calibration. A weekly pen reading is enough.

**Reservation:** Automated EC/pH dosing (peristaltic pump + relay) is Guide 13 Tier 4 for NFT and Ebb and Flow only, and should not be attempted without thorough manual operation experience first.

### Reservoir Level

Each system has its own low-level rule. Do not use one percentage for all four.

| System | Low-level rule | Sensor | Action |
|---|---|---|---|
| **NFT** | Either tank below 30% | JSN-SR04T ultrasonic, one per tank (Tier 2), or a float switch | Alert; top up that tank |
| **Ebb and Flow** | Read **only between floods**, all three tables drained. Warn below **42 US gal (159 L)**; stop floods below **40 US gal (151 L)**, the marked minimum line. The tank holds 45 US gal (170 L) | JSN-SR04T ultrasonic (Tier 2) | Warning: top up today. Below 40 US gal (151 L): the Tier 2 node holds the pump permit off until the tank is back at 42 US gal (159 L). Readings taken during a flood are always low and are ignored |
| **Dutch bucket** | Float opens at **20 US gal (76 L)**, the marked minimum, and is back on at about 22–23 US gal (83–87 L). The Tier 2 node reads the **settled** level: top up today below 25 US gal (95 L); urgent below 23 US gal (87 L) | Pump-down float in series with the pump (Tier 1); JSN-SR04T ultrasonic (Tier 2) | The float cuts pump power with no WiFi needed. The node alerts before the float starts cutting cycles short |
| **Kratky** | No reservoir. Fruiting top-up is due near one-third of the original depth | One-third-line float in G2 and F1 (Tier 2) | Alert "top-up due". Top up to no more than half the original depth at half the fill EC |

Sources: [E&F Guide 13 §5.4](../ebb-and-flow/13-automation.md#54-reservoir-level-sensor--why-it-is-critical-in-ef), [Dutch Guide 13 — Tier 2](../dutch-bucket/13-automation.md#tier-2--esp32-monitoring-node), and [design constants](../design-constants.md).

Automated top-up valves stay a full-tier option for the pumped systems: a stuck valve is its own failure mode.


---


[↑ Back to TOC](#table-of-contents)

## 3. NFT-Specific Automation

### Flow Confirmation: The #1 NFT Sensor

The highest-value sensor in NFT is confirmation that solution is flowing through the channels and returning to the reservoir. Without this, a silent pump failure can go unnoticed for hours.

**Implementation options:**

**Option A — Float switch on each return:**
Mount a float switch in the return/collection path of **each** NFT loop (greens and fruiting/CH4). Dual NFT is two loops. If a pump is running, water constantly returns on that loop; if that pump stops, that return level drops below the float trigger within 5–10 minutes.
- Cost: $3–8 (R54–R144) per float switch — budget for **two**
- Pins: one digital input per loop on the ESP32
- Alert trigger: float switch signals LOW when it should be HIGH (that loop's pump should be running but its return is empty)

**Option B — Flow sensor on return pipe:**
A Hall-effect flow sensor (YF-S201 or similar) on the return pipe gives a pulse count proportional to flow rate.
- Cost: $6–15 (R108–R270)
- More precise than a float switch; can detect partial blockage (reduced flow rate) as well as total stoppage
- Alert trigger: flow rate drops below threshold during pump-on hours

**Option C — Simple pump current monitor:**
A non-invasive AC current clamp (SCT-013) on the pump mains lead detects whether the pump is drawing current. If current drops to zero, the pump has stopped.
- Cost: $8–15 (R144–R270)
- Does not confirm water is actually flowing (pump could be running but no water — air lock), but catches most failure modes

**Recommended for a first build:** Option A (float switch on **each** return). It is the cheapest, simplest to wire, and catches the most critical failure (pump stopped or pipe blocked) on both the greens and fruiting loops. See [NFT Guide 13 §5.4](../nft/13-automation.md#54-flow-confirmation--the-1-nft-specific-sensor).

### Pump Health Monitoring

NFT pumps run 24/7. Monitoring pump health:
- **Expected on-time**: near-continuous. Any period of >15 minutes where the pump is confirmed off (and not scheduled off) is an alert.
- **Current draw trend**: a healthy pump draws consistent current. Rising current draw over weeks indicates a clogged impeller; falling current indicates cavitation or failing bearings.
- **Runtime counter**: log total pump runtime hours. Most submersible pumps have a rated lifetime of 3,000–10,000 hours; replace at 80% of rated lifetime proactively.

### Water Temperature

Water temperature affects dissolved oxygen in the solution. For NFT, where roots are partially air-exposed, the dissolved oxygen in the thin film is critical.

Dissolved oxygen saturation at key temperatures:
- 61°F (16°C) → 10.0 mg/L
- 68°F (20°C) → 9.1 mg/L
- 75°F (24°C) → 8.3 mg/L
- 82°F (28°C) → 7.7 mg/L
- 90°F (32°C) → 7.1 mg/L

Below 7.5 mg/L, root-zone oxygen stress begins. Above 77°F (25°C) reservoir temperature, pythium risk rises. The aim is 64–72°F (18–22°C).

**When the tank is hot:**
- Shade it and wrap it. Black body, white exterior, reflective foam.
- Run an air stone in that reservoir.
- Both NFT pumps already run 24 hours a day. Do not add an overnight-off timer to “cool” the channel. A stopped channel dries roots in 15–30 minutes.

### NFT Automation Priority Stack

NFT has two loops. Fit the flow and level sensors on both the 20 US gal (76 L) greens tank and the 10 US gal (38 L) fruiting tank. One EC probe cannot serve both targets.

1. **Flow sensor on each return** → the pump on that loop stopped ($10 / R180 each)
2. **Float switch in each reservoir** → low water ($5 / R90 each)
3. **DS18B20 in each reservoir** → water temperature ($3 / R54 each)
4. **Canopy temperature and humidity** → $4–$8 (R72–R144)
5. **pH probe in each reservoir** → $20–$80 (R360–R1,440)
6. **EC probe in each reservoir** → $20–$80 (R360–R1,440). Greens target 0.8–1.8 mS/cm. CH4 tomato fruiting 2.5–3.5 mS/cm; pepper fruiting 2.0–3.0 mS/cm. Do not dose both from one setpoint.
7. **Automated top-up valve** on each tank (full tier)
8. **Automated pH dosing** with a peristaltic pump (full tier)

The NFT monitor never switches the pumps. Pump power stays GFCI → pump (SA: 230 V, 30 mA earth-leakage → pump), with nothing in series that can fail open.


---


[↑ Back to TOC](#table-of-contents)

## 4. E&F-Specific Automation

### Drain Confirmation: The #1 E&F Sensor

After every flood cycle, the table must drain completely. If the drain port is blocked, the table stays flooded; roots are submerged continuously; root rot begins within 2–4 hours in warm conditions.

**The drain confirmation sensor** is a float switch mounted in the table itself, positioned to detect whether the table is drained between flood cycles.

**Installation:**
1. Choose a float switch rated for the solution temperature range (most plastic float switches work to 104°F / 40°C — fine for outdoor use)
2. Mount on the inside wall of the flood table, about 1¼–1½ in (3–4 cm) above the table floor — below the flood waterline but above any residual puddle; keep a small pocket in the LECA clear so the float moves freely
3. Wire as normally-open: when the table is dry, the switch is open; when flooded, the float rises and closes the circuit

**Logic:** tables drain within 20 minutes of pump-off. The check runs **once, 45 minutes after pump-off**, and only while the pump is still off.
```
Expected state at T minutes after pump-OFF:
  - T = 0:  table flooded (switch CLOSED) → normal
  - T = 5:  table draining (switch may still be CLOSED) → normal
  - T = 20: table should be drained (switch OPEN) → normal drain ends by here
  - T = 45: if still CLOSED → open the pump permit outlet, latch, ALERT
```

**Alert and cutoff:** If the float is still CLOSED 45 minutes after pump-off, open the pump permit outlet first, then send the alert. An alert alone leaves a stuck-ON pump running. Causes:
- Drain port is blocked (most common)
- Overflow fitting has failed and is holding solution
- Timer fired again before drain was complete (scheduling error)

A float that is up during a flood, or during the normal 20-minute drain, never trips the check.

### Timer Failure Detection

Ebb and Flow uses a digital timer with 1-minute steps, in a weatherproof box. A mechanical timer is not the outdoor default. Timer failures:
- **Stuck ON**: pump runs continuously → table permanently flooded → root rot
- **Stuck OFF**: pump never runs → plants dehydrate. Moist LECA still buffers **8–24 hours**; wilt in under 2 hours is not the normal case

**Detection using the drain confirmation float switch:**

- **Stuck ON**: the float never returns to OPEN. Open the pump permit outlet. Do not wait for the next cycle.
- **Stuck OFF**: the float never closes during the flood window. Alert. Moist LECA still buffers 8–24 hours. That is not a 90-minute wilt.

Both failure modes are detectable from a single float switch, provided the microcontroller knows the flood schedule.

```mermaid
graph TD
  A["Flood scheduled<br/>Pump turns ON"] -->|"float switch should close"| B{"Float CLOSED<br/>within 5 min?"}
  B -->|"No - table never flooded"| C["ALERT: Timer stuck OFF<br/>or pump failure"]
  B -->|"Yes"| D["Pump turns OFF<br/>at the programmed time<br/>Table drains within 20 min"]
  D -->|"float switch should open"| E{"Float still CLOSED<br/>45 min after pump-off?"}
  E -->|"Yes - table still flooded"| F["OPEN pump permit outlet, latch<br/>then alert: drain blocked<br/>or timer stuck ON"]
  E -->|"No"| G["Drain confirmed OK<br/>Log cycle timestamp"]
  G -->|"wait for next scheduled flood"| A
```

### Flood Cycle Logging

Log every flood cycle with:
- Timestamp of pump ON
- Timestamp of float switch CLOSED (table flooded) — or ALERT if it never closed
- Timestamp of float switch OPEN (table drained) — or ALERT if it never opened
- Duration from pump-ON to table-drained

This log provides:
- Cumulative flood cycle count (maintenance scheduling reference)
- Drain duration trend (gradually increasing drain time may indicate partial blockage building up before it becomes a full blockage)
- Missed cycle detection

### Stuck-ON Detection and Auto-Shutoff

Stuck-ON cutoff is the primary E&F safety action, not an optional add-on. Program pump-on time = measured fill time + flood, at most 42 min; the cutoff sits above that.

| Tier | Trip | Action |
|---|---|---|
| Guide 13 Tier 1 | **50 min of continuous draw** | The smart plug's own auto-off (3,000 s, power-on default ON) cuts pump power on the device, then alerts if online |
| Guide 13 Tier 2 | 50 min of continuous draw; **any table float still up 45 min after pump-off**; any float up more than 75 min; or a float rising while the clamp sees no pump draw | The ESP32 opens the listed relay outlet (pump permit) and latches |

At Tier 2 the microcontroller must:
1. Open the pump permit outlet (cut power, overriding the timer)
2. Send an alert
3. Lock out further floods until the operator acknowledges and resets

This requires a listed relay outlet (normally OFF) in the pump power path, controlled by the ESP32, plus one float per table. It runs on the ESP32 with WiFi down. See [E&F Guide 13 §7.2](../ebb-and-flow/13-automation.md#72-stuck-on-cutoff--the-primary-safety-action) and [`firmware/ef-cutoff.yaml`](../../firmware/ef-cutoff.yaml).

**Fail-safe:** the permit outlet only powers the pump while the ESP32 holds it on. A crashed, rebooting or unpowered ESP32 means no pump power. A missed flood is tolerable; moist LECA buffers 8–24 hours.

### E&F Automation Priority Stack

From highest to lowest value-for-money:

1. **Smart plug on the pump** → Guide 13 Tier 1 cut after 50 min of continuous draw ($15 / R270 in the Guide 12 BOM). Required at every build tier
2. **Float × 3 (one per table) + listed relay outlet** → Guide 13 Tier 2: open the pump permit if any float is still up 45 min after pump-off (floats $12 / R216; outlet $32 / R576). Not a Full Tier luxury
3. **Reservoir level sensor** → read between floods; warn below 42 US gal (159 L), stop floods below 40 US gal (151 L) ($5 / R90)
4. **DS18B20 in reservoir** → water temperature alert ($3 / R54)
5. **DHT22/SHT31 at canopy** → air temperature and humidity ($4–8 / R72–R144)
6. **Flood cycle logger** → timestamp every flood/drain event (software; uses the three table floats)
7. **pH probe in reservoir** → pH monitoring ($20–80 / R360–R1,440)
8. **EC probe in reservoir** → EC monitoring ($20–80 / R360–R1,440)
9. **Automated pH/EC dosing** → Guide 13 Tier 4 only — cutoff already present


---


[↑ Back to TOC](#table-of-contents)

## 5. Dutch Bucket-Specific Automation

### Stuck OFF Is the Main Risk

Each bucket holds only moist perlite and about 1 in (25 mm) of reserve in the base. If cycles stop, the vines are dry and wilting in about **6–12 hours** on a 90–100°F (32–38°C) afternoon. A stuck-ON timer is low risk to roots, because the buckets keep draining back through the elbows and rails. Its danger is the pump running dry once the tank falls.

### Tier 1 Required Safety: Float Plus Smart Plug

Both devices are required from Tier 1, in every build tier. They are in the Guide 12 BOM at about $37–$55 (R666–R990).

Power path: **GFCI (SA: 30 mA earth-leakage) → smart plug (always on) → digital timer → low-level float → pump.**

| Device | Setting | Why |
|---|---|---|
| **Low-level float** | Pump-down (emptying) mode: closed when up, **open at 20 US gal (76 L)**, back on at about 22–23 US gal (83–87 L) | Cuts pump power before it runs dry. Works with no power, no WiFi and no app. Do not replace it with an ESP32 reading |
| **Smart plug, missed-cycle alert** | Alert when power is below **5 W** for **65 minutes** in summer (07:00–19:00) or **125 minutes** in spring and fall (1 hour after sunrise to 1 hour before sunset). That is no draw for 2 scheduled cycles plus 5 min slack | Catches the stuck-OFF case, including the one the float creates when the tank is low |
| Plug configuration | Power-on default ON. **No schedule, no auto-off.** Automatic firmware updates off | The timer runs the cycles. A plug auto-off here would be a second way to stop the pump |

The float stops the stuck-ON case from wrecking the pump, and in doing so creates a stuck-OFF case. The smart-plug alert then reports it. That is why both are required together.

**Where the alert runs matters.** A heartbeat (dead-man) service is the most robust route: a power cut, WiFi loss or a dead plug all stop the pings, so all of them alert. A vendor cloud scene fails silently if the vendor or your internet is down. See [Dutch Guide 13 — Tier 1](../dutch-bucket/13-automation.md#tier-1--required-safety).

### Tier 2 Monitoring Node

[`firmware/dutch-monitor.yaml`](../../firmware/dutch-monitor.yaml) runs on an ESP32 with ESPHome. It **switches nothing**. The timer still runs the cycles and the Tier 1 parts stay in the power chain. About $90 (R1,620), plus $15 (R270) for the optional runoff cup.

| Alert | Trigger |
|---|---|
| Missed cycles | Clamp CT: no pump current for 2 intervals plus slack, in the day window. A second, independent missed-cycle alert |
| Cycle too long | Pump current for more than 10 minutes without a break. Latched until reset |
| Reservoir low (top up today) | Settled level below 25 US gal (95 L) |
| Reservoir low (float cuts cycles short) | Settled level below 23 US gal (87 L). During a cycle 2.4–4 US gal (9–15 L) is out in the buckets, so the float starts cutting cycles before the settled level reaches 20 US gal |
| Solution hot | DS18B20 above 77°F (25°C) |
| Probe or level sensor fault | No reading for 5 or 10 minutes |
| No runoff last cycle (optional) | Tipping cup under one rail outlet |

An unplugged clamp CT reads about 0 A, the same as a stopped pump, so it shows as "Missed cycles". The node does not replace the Tier 1 plug alert.

A **relay option** lets the ESP32 run the schedule instead of the timer, through a listed relay outlet with `restore_mode: ALWAYS_OFF`, about $30 (R540). It adds a failure mode. A monitoring-only node keeps the timer and needs no relay. See [Dutch Guide 13 — Relay Option](../dutch-bucket/13-automation.md#relay-option--the-esp32-runs-the-schedule).

### Dutch Bucket Automation Priority Stack

1. **Low-level float in series with the pump** → dry-run cutoff (Tier 1, required)
2. **Power-monitoring smart plug with a missed-cycle alert** → the main-risk alert (Tier 1, required)
3. **Clamp CT on the pump line** → cycle count, cycle too long, second missed-cycle alert (Tier 2)
4. **Ultrasonic tank level, settled** → top-up warning before the float cuts cycles (Tier 2)
5. **DS18B20 in the tank** → solution hot at 77°F (25°C) (Tier 2)
6. **Runoff tipping cup** → no runoff last cycle (Tier 2, optional)
7. **pH and EC probes, Home Assistant host** → drift and history (Tier 3, about $205 / R3,690). Keep checking runoff EC by hand


---


[↑ Back to TOC](#table-of-contents)

## 6. Kratky Monitoring

### No Safety Interlock

Kratky has no pump, heater, valve or timer, so there is nothing to switch off and **no safety interlock**. Every device only reads and alerts. If a sensor fails, the totes keep growing; the daily manual check stays in place at every tier.

| System | Powered parts | Interlock needed |
|---|---|---|
| NFT | Pumps, 24 hours | Flow confirmation; the monitor never switches the pumps |
| Ebb and Flow | Pump on a timer | **Yes:** stuck-ON cutoff |
| Dutch bucket | Pump on a timer | **Yes:** low-level float in series, plus the missed-cycle alert |
| **Kratky** | **None** | **No** |

### Monitoring Tiers

| Tier | What you add | Cost | Alert |
|---|---|---|---|
| 0 | Thermometer and logbook | $0 (R0) | None |
| 1 | WiFi or Zigbee probe in G2, the warmest greens tote, plus an air logger in the shade | $60 (R1,080) | Phone alert when a tote passes 77°F (25°C) |
| 2 | Battery ESP32 node: two tote temperatures (G2 and F1), two one-third-line floats, battery voltage, every 15 minutes | $63 (R1,134) | Heat, top-up due, probe fault, low battery |
| 3 | Home Assistant server and dashboard | $83 (R1,494) | All alerts in one place |

The Tier 2 node is [`firmware/kratky-monitor.yaml`](../../firmware/kratky-monitor.yaml). It runs on a lithium cell topped up by a small USB solar panel, so there is still no mains power at the totes. It uses floats, not ultrasonic sensors: a greens lid sits only about 3½ in (9 cm) above the full line and a fruiting lid about 5½ in (14 cm), inside the ultrasonic blind zone of about 10 in (25 cm). See [Kratky Guide 13 — No Safety Interlock](../kratky/13-automation.md#no-safety-interlock).

### Kratky Monitoring Priority Stack

1. **Solution temperature in G2** → 77°F (25°C) alert (Tier 1)
2. **Solution temperature in F1 and the one-third-line floats** → heat and top-up due on the fruiting tote, where the level is hidden (Tier 2)
3. **Air temperature in the shade** → early warning before a heat wave
4. **EC and pH** → by hand, weekly. Not worth automating in a still tote


---


[↑ Back to TOC](#table-of-contents)

## 7. Automation Tiers and Costs by System

Each Guide 13 has its own tier ladder. Costs are what each tier adds.

| Tier | NFT | Ebb and Flow | Dutch bucket | Kratky |
|---|---|---|---|---|
| **1** | $65–$90 (R1,170–R1,620): WiFi logger, smart plug, optional camera | $40–$86 (R720–R1,548): smart plug with 50-min auto-off, WiFi thermometer, battery-backup timer | $37–$55 (R666–R990): float and smart plug, **already in the Guide 12 build** | $60 (R1,080): WiFi probe, air logger |
| **2** | +$112 (R2,016): one ESP32 watching both loops | +$107 (R1,926): float × 3, listed relay outlet, on-device cutoff, level, temperature | About $90 (R1,620): monitoring node, plus $15 (R270) runoff cup | $63 (R1,134): battery ESP32 node |
| **3** | +$184 (R3,312): pH and EC probe in each tank, dashboard | +$108 (R1,944): EC/pH, rain sensor, dashboard | About $205 (R3,690): host, pH, EC, air sensor | $83 (R1,494): Home Assistant server |
| **4** | +$79 (R1,422): pH Down dosing per tank | +$63–$69 (R1,134–R1,242): dosing | Not offered; relay option about $30 (R540) instead | Not offered: nothing to control |
| **Required for safety** | Flow confirmation on each return | Tier 1 cutoff, then Tier 2 | Tier 1 | None |

Sources: [NFT Guide 13](../nft/13-automation.md#16-automation-bom-by-tier), [E&F Guide 13](../ebb-and-flow/13-automation.md#2-automation-tiers-overview), [Dutch Guide 13](../dutch-bucket/13-automation.md#automation-tiers-at-a-glance), [Kratky Guide 13](../kratky/13-automation.md#7-cost-by-tier).

### Tier 1: Phone Alerts and the First Safety Action

**Goal:** phone-visible climate plus the first automatic safety action where the system needs one.

**Hardware:**
- 1× ESP8266 (D1 Mini) or ESP32 — $4–8 (R72–R144), or an off-the-shelf WiFi logger
- 1× SHT31 temperature/humidity sensor — $4–8 (R72–R144)
- 1× DS18B20 waterproof probe — $3–5 (R54–R90)
- USB power supply and enclosure

**Software:** ESPHome (flashes over USB; configures via YAML; integrates directly into Home Assistant)

**What you get:**
- Real-time temperature and humidity graph on phone
- Alert if temperature goes above 90°F (32°C) or below 41°F (5°C)
- Solution temperature trend

**NFT addition:** a $5 (R90) float switch on **each** return (greens loop and fruiting/CH4 loop) — pump-failure alerting per tank. Dual NFT is two loops; one float on one return is not enough.

**E&F addition (required):** a **smart plug on the pump** that **cuts power** after 50 min of continuous draw, then alerts. Alert alone is not the Budget E&F story. This is already in the E&F Guide 12 electrical BOM.

**Dutch bucket addition (required):** the **low-level float** in series with the pump and the **missed-cycle smart-plug alert**. No auto-off on this plug.

**Kratky:** a probe in G2 with a 77°F (25°C) alert. Nothing to cut.

### Tiers 2 and 3: ESP32 Node, Probes and Dashboard

**Goal:** full monitoring. For E&F, the on-device stuck-ON cutoff via float × 3 + listed relay outlet is part of Tier 2.

**Hardware (per system):**
- 1× ESP32 development board — $8–12 (R144–R216); for Kratky, a LOLIN D32 or similar with a LiPo charger
- 1× SHT31 sensor
- 1× DS18B20 probe
- 1× Atlas Scientific EZO-pH circuit + probe — $60–80 (R1,080–R1,440) (or DFRobot analog pH probe — $20 / R360). Not for Kratky
- 1× Atlas Scientific EZO-EC circuit + probe — $55–75 (R990–R1,350) (or DFRobot analog EC probe — $20 / R360). Not for Kratky
- NFT: float switches for **both** returns (greens + fruiting) plus each reservoir
- E&F: **float × 3** (one per table) **plus** a listed relay outlet as pump permit (required); reservoir level. Keep the Tier 1 smart plug as a second path
- Dutch bucket: clamp CT on the pump line, ultrasonic tank level, optional runoff cup. Keep the Tier 1 float and plug
- Kratky: two DS18B20 probes and two one-third-line floats, on battery and solar
- Junction box, DIN rail, waterproof connectors

**Software:** ESPHome + Home Assistant (free, self-hosted on a Raspberry Pi or similar)

**What you get:**
- All parameters logged and graphed in Home Assistant dashboard
- Threshold alerts delivered via Telegram or email
- Historical data for trend analysis (identifying gradual EC drift, deteriorating pump performance)
- NFT: pump failure alert within 5 minutes on the loop that stopped
- E&F: if **any** table float is still up 45 min after pump-off, **open the pump permit outlet**, then alert; also missed-flood alert
- Dutch bucket: second missed-cycle alert, cycle too long, settled-level and solution-hot alerts
- Kratky: heat, top-up due, probe fault and low-battery alerts

**Several systems:** run one ESP32 board per system; all report to the same Home Assistant instance.

### Tier 4: Dosing (NFT and Ebb and Flow Only)

**Goal:** automated pH correction (NFT) or pH and EC dosing (E&F). E&F stuck-ON cutoff is already required from Tiers 1 and 2 — Tier 4 adds dosing, not the first cutoff. Dutch bucket and Kratky guides do not offer dosing.

**Additional hardware:**
- Peristaltic dosing pumps (12 V DC) on a low-voltage relay/MOSFET module
- Food-grade silicone tubing
- Calibrated dosing reservoirs for pH up, pH down, nutrient concentrate

**Software:** Custom ESPHome YAML + Home Assistant automations, or Node-RED for more complex logic

**What you get:**
- pH maintained within ±0.2 units of target automatically
- E&F stuck-ON cutoff remains required (smart plug and float × 3 → open pump permit outlet) — dosing does not replace it
- Detailed automated logging with anomaly detection

**Cautions at Tier 4:**
- Over-dosing pH chemicals is a real risk with automated dosing; always set a maximum dose limit per correction cycle
- Test all automations in manual override mode before enabling autonomous operation
- Physical manual overrides (isolating valves, manual switches) are mandatory alongside all automated systems


---


[↑ Back to TOC](#table-of-contents)

## 8. Wiring and Relay Control

### Controlling Pumps from a Microcontroller

ESP32 GPIO pins output 3.3 V at a few milliamps — far too low to switch a mains pump. **Never put a hobby relay board or an ACS712 module on mains inside the ESP32 box.** Their creepage distances and screw terminals are not rated for an outdoor, wet location.

- **Switching mains:** a **listed relay outlet** (for example an IoT Relay or Shelly). The ESP32 drives only its low-voltage input. In SA, use an approved DIN-rail relay in an enclosure, fitted by a registered electrician.
- **Measuring pump current:** a **clamp-on current transformer** (SCT-013) that sits outside the conductor.
- **Dosing pumps (Tier 4):** 12 V DC peristaltic pumps on a low-voltage relay or MOSFET module. Low voltage only.

**Which systems switch a pump from the ESP32:**

| System | ESP32 switches the pump? |
|---|---|
| NFT | **No.** Pumps run 24 h straight off the GFCI |
| Ebb and Flow | **Yes, as a permit.** A normally-OFF listed relay outlet, energized by the ESP32. The timer still schedules floods |
| Dutch bucket | **No**, unless you choose the relay option. Then a normally-off listed relay outlet with `restore_mode: ALWAYS_OFF` replaces the timer, and the plug alert stays |
| Kratky | **No.** Nothing is powered |

**Fail-safe design:** a normally-OFF outlet means that if the ESP32 loses power or crashes, the pump stops. On E&F that is the safe state, because a missed flood is tolerable.

### Safety Rules for Mains Circuits

1. **Use a GFCI** (SA: 30 mA earth-leakage) on every outdoor pump circuit
2. **No mains conductor enters the ESP32 box** — the ESP32 and low-voltage wiring in one box; mains only through listed devices
3. **Never expose live mains terminals** — use a proper enclosure
4. **Earth all metal enclosures**
5. **Label all relay outlets** with the pump/device they control
6. **Test switching** with a lamp on the outlet before connecting the pump

### ESP32 Wiring Diagram: Combined NFT + E&F System

The Dutch bucket and Kratky nodes have their own firmware and pin maps: [`firmware/dutch-monitor.yaml`](../../firmware/dutch-monitor.yaml) and [`firmware/kratky-monitor.yaml`](../../firmware/kratky-monitor.yaml). Run them as separate boards.

```mermaid
graph TD
  subgraph ESP32["ESP32 (single board)"]
    G1["GPIO 4<br/>NFT greens return float"]
    G1b["GPIO 16<br/>NFT fruiting return float"]
    G2a["GPIO 5<br/>Ebb and Flow Table 1 float"]
    G2b["GPIO 25<br/>Ebb and Flow Table 2 float"]
    G2c["GPIO 26<br/>Ebb and Flow Table 3 float"]
    G3["GPIO 18<br/>NFT greens reservoir float"]
    G3b["GPIO 17<br/>NFT fruiting reservoir float"]
    G3c["GPIO 23<br/>Ebb and Flow reservoir float"]
    G4["GPIO 19<br/>Permit output - Ebb and Flow pump"]
    G5["I2C SDA/SCL<br/>SHT31 + Atlas EZO"]
    G6["GPIO 22<br/>DS18B20 one-wire"]
  end
  G1 -->|"digital input, pull-up"| F1["NFT greens return<br/>float switch"]
  G1b -->|"digital input, pull-up"| F1b["NFT fruiting return<br/>float switch"]
  G2a -->|"digital input, pull-up"| F2a["Ebb and Flow Table 1<br/>float switch"]
  G2b -->|"digital input, pull-up"| F2b["Ebb and Flow Table 2<br/>float switch"]
  G2c -->|"digital input, pull-up"| F2c["Ebb and Flow Table 3<br/>float switch"]
  G3 -->|"digital input, pull-up"| F3["NFT greens reservoir<br/>float switch"]
  G3b -->|"digital input, pull-up"| F3b["NFT fruiting reservoir<br/>float switch"]
  G3c -->|"digital input, pull-up"| F3c["Ebb and Flow reservoir<br/>float switch"]
  G4 -->|"low-voltage signal"| R1["Listed relay outlet<br/>normally OFF, pump permit<br/>for the Ebb and Flow pump"]
  G5 -->|"I2C bus"| S1["SHT31<br/>temp/humidity"]
  G5 -->|"I2C bus"| S2["Atlas EZO-pH<br/>+ probe"]
  G5 -->|"I2C bus"| S3["Atlas EZO-EC<br/>+ probe"]
  G6 -->|"one-wire"| S4["DS18B20<br/>in each reservoir as needed"]
```


---


[↑ Back to TOC](#table-of-contents)

## 9. Alert Logic Comparison

### NFT Alert Conditions

| Condition | Trigger | Action |
|---|---|---|
| Pump failure | Either NFT return float LOW for >10 min while that loop's 24h pump should be running | Alert: Critical |
| Reservoir low | Either NFT tank below 30% | Alert: High — top up that tank |
| Water temperature high | DS18B20 > 77°F (25°C) | Alert: High |
| Water temperature low | DS18B20 < 54°F (12°C) | Alert: Medium — nutrient uptake slowing |
| Air temperature high | SHT31 > 90°F (32°C) | Alert: High |
| Air temperature low | SHT31 < 37°F (3°C) | Alert: Critical — frost risk |
| pH high | EZO-pH > 6.8 | Alert: High |
| pH low | EZO-pH < 5.2 | Alert: High |
| EC high | EZO-EC > that tank's crop ceiling | Alert: Medium |
| EC low | EZO-EC < that tank's crop floor | Alert: Medium |

### E&F Alert Conditions

| Condition | Trigger | Action |
|---|---|---|
| Drain failure | Any table float still CLOSED **45 min after pump-off**, or up more than 75 min in all | Critical: open pump permit outlet, latch, then alert |
| Missed flood | That table's float never CLOSED during expected flood window | Alert: High |
| Timer stuck ON | **50 min of continuous draw** (smart plug at Tier 1, clamp CT at Tier 2), or a float rising while the clamp sees no draw | Critical: cut power / open permit outlet, then alert |
| Reservoir low | Between floods, below 42 US gal (159 L) | Alert: Warning — top up today |
| Reservoir critical | Between floods, below 40 US gal (151 L) | Critical: hold floods until 42 US gal (159 L) |
| Water temperature high | DS18B20 > 77°F (25°C) | Alert: High |
| Water temperature low | DS18B20 < 54°F (12°C) | Alert: Medium |
| Air temperature high | SHT31 > 90°F (32°C) | Alert: High |
| Air temperature low | SHT31 < 37°F (3°C) | Alert: Critical — frost risk |
| pH high | EZO-pH > 6.8 | Alert: High |
| pH low | EZO-pH < 5.2 | Alert: High |

### Dutch Bucket Alert Conditions

| Condition | Trigger | Action |
|---|---|---|
| Missed cycles | Smart plug below 5 W for 65 min (summer, 07:00–19:00) or 125 min (spring and fall) | Critical: check float, timer, GFCI. Repeat every 30 min (summer) or 60 min until cleared |
| Dry-run cutoff | Tank at 20 US gal (76 L) | Float opens and stops the pump; no software involved. Shows up as missed cycles |
| Cycle too long | Pump current for more than 10 min without a break | Alert: High, latched — timer stuck ON |
| Reservoir low | Settled level below 25 US gal (95 L) | Alert: Warning — top up today |
| Reservoir urgent | Settled level below 23 US gal (87 L) | Alert: High — the float is cutting cycles short |
| Solution hot | DS18B20 > 77°F (25°C) | Alert: High — shade, insulation, extra cycles |
| No runoff | Tipping cup sees nothing after a cycle (optional) | Alert: Medium — elbows blocked, or buckets taking it all |

### Kratky Alert Conditions

| Condition | Trigger | Action |
|---|---|---|
| Heat | G2 or F1 above 77°F (25°C) for 30 minutes | Cooling steps by hand |
| Top-up due | A float at or below the one-third line for 1 hour, or a float fault | Top up to no more than half the original depth at half the fill EC. Never back to the first-fill line |
| Silent or probe fault | A probe has not reported for 1 hour | Check the node and probes; go back to manual checks |
| Low battery | Below 3.5 V for 2 hours | Clean or re-aim the panel; charge the cell |

### Shared Alert Conditions

| Condition | All systems | Notes |
|---|---|---|
| WiFi connection lost | Reconnect attempt; alert after 15 min offline | The E&F cutoff and the Dutch float keep working with WiFi down. Consider a heartbeat service so silence becomes an alert |
| Power cut restored | Log timestamp; check all sensors on resume | Smart plugs must be set to power-on default ON |
| Sensor read error | Alert: sensor offline | Distinguish hardware fault from genuine limit breach |


---


[↑ Back to TOC](#table-of-contents)

## 10. Dashboard Design for a Multi-System Setup

A Home Assistant dashboard for several systems should include:

**Status panel (top row):**
- NFT pump status per loop: RUNNING / ALERT
- E&F last flood: timestamp of last confirmed flood cycle; drain status OK / DRAINING / ALERT; cutoff latched yes/no
- Dutch bucket: cycles today, last cycle length, missed-cycle status
- Kratky: G2 and F1 solution temperature, top-up due yes/no, battery
- Reservoir level: OK / LOW for each pumped system

**Environment panel (middle row):**
- Air temperature and humidity (shared outdoor sensor or per-zone)
- Water temperature (per system)
- VPD calculated value (high VPD on Ebb and Flow = deploy 40% shade and keep floods at the 4× ceiling; never add a 5th flood)

**Chemistry panel (bottom row):**
- EC (per pumped system reservoir)
- pH (per pumped system reservoir)
- EC trend graph (7-day rolling chart — identifies drift before it becomes a problem)
- pH trend graph

**E&F cycle log:**
- Last 10 flood cycles with timestamps, flood duration, and drain duration
- Flag any cycle where drain took >45% longer than the average of the previous 5 cycles (early blockage warning)

**Alerts panel:**
- All active alerts with timestamp (yyyy-MM-dd HH:mm:ss)
- Acknowledge button for non-critical alerts
- History log of past alerts


---


[↑ Back to TOC](#table-of-contents)

## 11. Automation Decision Guide

```mermaid
graph TD
  A["Which system are you automating?"] --> N["NFT"]
  A --> E["Ebb and Flow"]
  A --> D["Dutch bucket"]
  A --> K["Kratky"]
  N -->|"first"| N1["Float on greens return<br/>and fruiting return<br/>Pump failure alert per loop"]
  E -->|"first, required"| E1["Smart plug auto-off<br/>after 50 min of draw"]
  E1 -->|"Tier 2, required"| E2["Float x3 + listed relay outlet<br/>Open permit if a float is up<br/>45 min after pump-off"]
  D -->|"first, required"| D1["Low-level float in series<br/>plus missed-cycle smart plug<br/>no draw for 2 cycles"]
  D1 -->|"Tier 2, optional"| D2["dutch-monitor.yaml node<br/>cycle length, settled level, heat"]
  K -->|"optional"| K1["Probe in G2<br/>alert at 77°F (25°C)<br/>no interlock"]
  K1 -->|"Tier 2, optional"| K2["kratky-monitor.yaml<br/>battery node, floats, two probes"]
  N1 --> P["Tiers 3-4: probes, dashboard<br/>dosing on NFT and E&F only"]
  E2 --> P
```

**The minimum viable automation for each system:**

| System | Minimum | Cost |
|---|---|---|
| NFT | 2× float switches on the returns (greens loop + fruiting/CH4 loop), DS18B20, SHT31 on one ESP32 | Guide 13 Tier 1 $65–$90 (R1,170–R1,620) plus return floats |
| Ebb and Flow | Smart plug with 50-min auto-off (Tier 1) **and** float × 3 + listed relay outlet (Tier 2) | $15 (R270) plug in the build BOM, then +$107 (R1,926) for Tier 2 |
| Dutch bucket | Low-level float in series **and** missed-cycle smart-plug alert | $37–$55 (R666–R990), already in the build BOM |
| Kratky | A thermometer and the daily check; a 77°F (25°C) phone alert if you are away | $0 (R0); Tier 1 $60 (R1,080) |

Alert alone is not enough for E&F, and a cutoff alone is not enough for the Dutch bucket. Kratky needs no cutoff at all.

---


[↑ Back to TOC](#table-of-contents)

*Previous: [Comparison Guide 02 — Crops](02-crops.md)*

*Next: [Comparison Guide 04 — Cost and ROI: NFT vs Ebb and Flow vs Dutch Bucket vs Kratky](04-cost.md) — build costs, running costs, yield value, and payback period for each system*


---

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
