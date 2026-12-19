# Guide 13 — Automation
## Dry-Run Cutoff, Missed-Cycle Alerts, an ESP32 Monitoring Node, and When to Let a Controller Run the Pump

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [How Automation Fits This System](#how-automation-fits-this-system)
  - [Stuck OFF and Stuck ON](#stuck-off-and-stuck-on)
  - [What Each Layer Catches](#what-each-layer-catches)
- [Automation Tiers at a Glance](#automation-tiers-at-a-glance)
- [Tier 1 — Required Safety](#tier-1--required-safety)
  - [The Power Path](#the-power-path)
  - [Dry-Run Cutoff: the Float Switch](#dry-run-cutoff-the-float-switch)
  - [Missed-Cycle Alert: the Smart Plug](#missed-cycle-alert-the-smart-plug)
  - [Where the Alert Logic Runs](#where-the-alert-logic-runs)
  - [Alert Settings](#alert-settings)
- [Tier 2 — ESP32 Monitoring Node](#tier-2--esp32-monitoring-node)
  - [What the Node Watches](#what-the-node-watches)
  - [Settled Level and the Float](#settled-level-and-the-float)
  - [Parts](#parts)
  - [Wiring](#wiring)
  - [Clamping the CT Safely](#clamping-the-ct-safely)
  - [The Firmware File](#the-firmware-file)
  - [Commissioning the Node](#commissioning-the-node)
- [Tier 3 — Home Assistant and Probes](#tier-3--home-assistant-and-probes)
  - [Parts for Tier 3](#parts-for-tier-3)
  - [pH and EC Probes in a Recirculating Tank](#ph-and-ec-probes-in-a-recirculating-tank)
  - [Dashboard and Alerts](#dashboard-and-alerts)
- [Relay Option — the ESP32 Runs the Schedule](#relay-option--the-esp32-runs-the-schedule)
  - [When It Makes Sense](#when-it-makes-sense)
  - [Relay Power Path](#relay-power-path)
  - [Firmware Addition](#firmware-addition)
  - [What Can Go Wrong](#what-can-go-wrong)
- [ESPHome Notes](#esphome-notes)
- [Responding to Alerts](#responding-to-alerts)
- [Monthly Test](#monthly-test)
- [Common Pitfalls](#common-pitfalls)
- [Quick Reference](#quick-reference)

## How Automation Fits This System

A Dutch bucket system is already automated: a digital timer runs the pump for 3–5 minutes, every 30 or 60 minutes, all day. This guide is about knowing when that automation has failed, and stopping a failure from doing damage.

### Stuck OFF and Stuck ON

| Failure | What happens | How fast | Risk |
|---------|--------------|----------|------|
| **Timer stuck OFF**, pump dead, plug tripped, power cut | No cycles. Each bucket has only the moist perlite and about 1 in (25 mm) of reserve in the base | Dry and wilting in about **6–12 hours** on a 90–100°F (32–38°C) afternoon | **The main risk** |
| **Timer stuck ON** | The pump runs without stopping. The buckets keep draining back through the elbows and rails, so roots do not drown | The tank falls by what the plants drink and what evaporates; the pump runs dry when it is empty | Low for the plants. The float protects the pump |
| Tank low from uptake | 6–10 US gal (23–38 L) a day in July. Missed top-ups take the tank to the minimum | 2–3 days | The float stops the pump, so this becomes a stuck-OFF case |
| Dripper clogs | One bucket goes short while the rest are fine | Days | Caught by the weekly catch-cup audit, not by alerts |
| Solution hot | Above 77°F (25°C), oxygen falls and root disease rises | Hours in a heat wave | Shade, insulation, see [Guide 10](10-climate-management.md#tank-and-bucket-temperature) |

This is the opposite of Ebb and Flow, where stuck ON floods the roots. Here, **the alert you cannot do without is the one that fires when cycles stop.**

### What Each Layer Catches

```mermaid
flowchart TD
    F["Failure"] --> Q1{"Pump runs<br/>with the tank<br/>below 20 US gal?"}
    Q1 -- "Yes" --> FL["Float switch opens<br/>pump stops<br/>Tier 1, no WiFi needed"]
    Q1 -- "No" --> Q2{"No pump draw for<br/>2 scheduled cycles?"}
    Q2 -- "Yes" --> SP["Smart plug alert<br/>Tier 1"]
    Q2 -- "No" --> Q3{"Cycle longer than<br/>10 minutes, tank low,<br/>solution hot?"}
    Q3 -- "Yes" --> N["ESP32 node alerts<br/>Tier 2"]
    Q3 -- "No" --> Q4{"pH or EC<br/>drifting?"}
    Q4 -- "Yes" --> P["Probes and dashboard<br/>Tier 3, or the daily meter check"]
    FL --> SP
```

The float stops the stuck-ON case from wrecking the pump, and in doing so it creates a stuck-OFF case. The smart plug alert then tells you about it. That is why both devices are required together.

---

[↑ Back to TOC](#table-of-contents)

## Automation Tiers at a Glance

| Tier | What you add | Cost | Skill | Catches |
|------|--------------|------|-------|---------|
| **1 — Required safety** | Float switch in series, power-monitoring smart plug with an alert | About $37–$55 (R666–R990), already in [Guide 12](12-budget-and-sourcing.md#f-electrical-and-safety) | None | Pump dry-run; missed cycles |
| **2 — ESP32 monitoring node** | Clamp CT on the pump line, tank level, solution temperature, optional runoff cup | About $90 (R1,620), plus $15 (R270) for the runoff cup | Basic soldering, flashing ESPHome | Cycles too long, tank low before the float trips, hot solution, cycle count, missing runoff |
| **3 — Home Assistant and probes** | A local host, continuous pH and EC, air temperature and humidity | About $205 (R3,690) | Moderate | pH and EC drift, history, local alerts |
| Relay option | A listed relay outlet that **replaces the timer**; the ESP32 runs the schedule. Only for this option: a monitoring-only node (Tiers 2 and 3) keeps the timer and needs no relay | About $30 (R540) | Moderate | Season-aware schedules, extra heat-wave cycles. **Adds a failure mode** |

Tier 3 overlaps with the continuous monitor in [Guide 12 — G. Monitoring and Testing](12-budget-and-sourcing.md#g-monitoring-and-testing). Buy one or the other, not both.

Most growers should stop at Tier 1 or Tier 2. Everything past that is data, not safety.

---

[↑ Back to TOC](#table-of-contents)

## Tier 1 — Required Safety

Both devices are required from Tier 1. A build without them is not finished. They are tested before planting, in [Guide 11 — Safety Tests Before Planting](11-build-guide.md#safety-tests-before-planting).

### The Power Path

```mermaid
flowchart LR
    G["Outdoor GFCI 120 V<br/>(SA: 230 V, 30 mA earth-leakage)"] --> SP["Power-monitoring smart plug<br/>always ON, no schedule"]
    SP --> T["Digital timer<br/>runs the cycles"]
    T --> F["Float switch, piggyback<br/>pump-down mode<br/>open below 20 US gal"]
    F --> P["Pump, about 25 W"]
    SP -. "no draw for 2 cycles" .-> A["Phone alert"]
```

The order matters:

- The **smart plug is upstream** of the timer, so it measures every cycle, and it stays on. If it ran its own schedule, it would hide a stuck timer.
- The **float is downstream** of the timer, so it cuts the pump whatever the timer says.
- The **GFCI is first**, protecting everything after it.

### Dry-Run Cutoff: the Float Switch

| Spec | Value |
|------|-------|
| Type | Piggyback float switch, **pump-down (emptying) mode**: closed when the float is up, open when it falls |
| Set point | Open at **20 US gal (76 L)**, the marked minimum. Back on at about 22–23 US gal (83–87 L) |
| Rating | At least the pump current. About 0.2 A at 120 V (SA: about 0.1 A at 230 V) for a 25 W pump; any listed float covers it |
| Mounting | Tethered to the riser or a PVC stake, clear of the pump, the wall, and the bypass stream |

The 20 US gal (76 L) set point is water **in the tank at that moment**. A cycle pulls the tank down 2.4–4 US gal (9–15 L) into the buckets and rails, and the float closes again only at about 22–23 US gal (83–87 L). So cycles are cut short once the tank settles below about 24 US gal (91 L), and stop entirely below about 22–23 US gal (83–87 L). See [Settled Level and the Float](#settled-level-and-the-float).

The float works with no power, no WiFi, and no app. It is the one device here that keeps working when everything else has failed. Do not replace it with a sensor reading on the ESP32.

A pump-up (filling) float is wired the other way round. It would run the pump only when the tank is low. Check the mode on the label.

### Missed-Cycle Alert: the Smart Plug

The plug sees the pump draw about 25 W for 3–5 minutes every cycle. Between cycles it reads about 0 W. The alert fires when there has been **no draw for 2 scheduled cycles** in the daytime window.

| Season | Cycle interval | Alert after no draw for | Window |
|--------|----------------|-------------------------|--------|
| Summer | 30 minutes | **65 minutes** (2 × 30 + 5 slack) | 07:00 to 19:00 |
| Spring and fall | 60 minutes | **125 minutes** (2 × 60 + 5 slack) | 1 hour after sunrise to 1 hour before sunset |

Why two cycles, not one: one late cycle is often a timer a minute out. Two missed cycles means something has stopped. At 65 minutes in summer, you have most of the 6–12 hour margin left to act.

**Configure the plug:**

- **Power-on default: ON.** After a power cut the plug must come back on by itself.
- **No schedule, no auto-off.** The timer runs the cycles.
- **Automatic firmware updates off.** An update reboots the plug and can reset its settings. Update by hand when you are at the system.
- Alert threshold: below **5 W**. The pump draws about 25 W (range 20–35 W).

### Where the Alert Logic Runs

The draw is measured on the plug. The **decision** that 65 minutes of no draw means trouble, and the message to your phone, run somewhere else. Where they run sets how reliable the alert is.

| Route | Where the logic runs | Works without internet? | Notes |
|-------|----------------------|-------------------------|-------|
| **Home Assistant automation** | On your local host | Logic yes; a phone push needs internet unless you are home | Best for "below 5 W for 65 minutes, between 07:00 and 19:00". Needs a host running all the time (Tier 3 has one) |
| **Script on the plug** (some newer Shelly plugs run small scripts) | On the plug | Logic yes; the message needs internet | Good if you do not run a host. Check the model supports scripts before you buy |
| **Heartbeat (dead-man) service** | The plug or a script pings a web service on each cycle; the service alerts when the pings **stop** | No, but that failure is reported too | The most robust route: a power cut, WiFi loss, or a dead plug all stop the pings, so all of them alert. Pick a service that understands a daytime schedule (cron-style) and a grace period |
| **Vendor cloud scene** (app "if power drops, notify me") | The vendor's servers | No | Many apps can alert on a power change but not on "no draw for 65 minutes". Check before you buy. Fails silently if the vendor service or your internet is down |

Whatever route you choose, test it with the [Monthly Test](#monthly-test). An alert you have not seen arrive is not an alert.

**The silent case.** If the alert runs in the cloud and your internet is down on the same afternoon the timer stops, nothing arrives. A heartbeat route turns that silence into an alert. If you use any other route, look at the plug's power history in the app once each evening in summer: a flat line through the afternoon means no cycles ran.

### Alert Settings

Write these in the logbook and set them in whatever route you use.

| Setting | Summer | Spring and fall |
|---------|--------|-----------------|
| Trigger | Power below 5 W continuously | Same |
| For | 65 minutes | 125 minutes |
| Only between | 07:00 and 19:00 | 1 hour after sunrise to 1 hour before sunset |
| Repeat | Every 30 minutes until cleared | Every 60 minutes |
| Message | "Dutch bucket: no pump cycles for 65 min. Check float, timer, GFCI." | Same, with 125 min |

Change the window and the time when you change the timer program in spring and fall. Write the date in the logbook (yyyy-MM-dd).

---

[↑ Back to TOC](#table-of-contents)

## Tier 2 — ESP32 Monitoring Node

A small ESP32 board in a weatherproof box, running [ESPHome](https://esphome.io). It **switches nothing**. It watches the pump current, the tank level, and the solution temperature, and raises alerts the smart plug cannot.

The Tier 1 plug alert stays in place. If the node, WiFi, or Home Assistant fails, the plug still reports missed cycles.

### What the Node Watches

| Alert or reading | Source | Why it matters |
|------------------|--------|----------------|
| **Missed cycles** | Clamp CT: no pump current for 2 intervals plus slack (65 minutes in summer, 125 in spring and fall), in the day window | Second, independent missed-cycle alert. It clears at nightfall (the end of the day window) and comes back the next morning, 65 or 125 minutes after the window opens, if the pump is still dead |
| **Pump short-cycling** | More than 2 × 60 ÷ interval + 2 pump starts in an hour (6 in summer) | Timer stuck ON while the float switches the pump off and on. Each run is short, so neither "Cycle too long" nor "Missed cycles" fires |
| **Cycle too long** | Pump current for more than 10 minutes without a break | Timer stuck ON. Low root risk, but the tank will fall to the float. **Latched:** it stays on after the float stops the pump, until you press "Reset cycle-too-long alert" |
| **Reservoir low (top up today)** | Ultrasonic sensor, settled level below 28 US gal (106 L) | A top-up warning, about a day's summer use before the float starts cutting cycles |
| **Reservoir low (float cuts cycles short)** | Settled level below 25 US gal (95 L) | **Urgent.** One more day without a top-up and the float cuts cycles short, then stops them. See [Settled Level and the Float](#settled-level-and-the-float) |
| **Solution hot** | DS18B20: above 77°F (25°C) | Action line for shade, insulation, extra cycles. See [Guide 10](10-climate-management.md#tank-and-bucket-temperature) |
| **Temperature probe fault** | DS18B20 returns no reading. Shows about 5–6 minutes after the probe fails | "Solution hot" cannot fire while the probe is dead |
| **Level sensor fault** | JSN-SR04T returns no reading. Shows about 10 minutes after the sensor fails (the 5-reading median hides the first few) | The level alerts cannot fire while the sensor is dead |
| Cycles today, last cycle length | Clamp CT | A daily count of 24 in summer is a good day |
| **No runoff last cycle** (optional) | Tipping cup under one rail outlet | Cycle ran but nothing came back: elbows blocked, or the buckets are taking it all on a hot day |
| Clock not synced, node online | Node itself | Know when the node is blind. The clock comes from SNTP, or from Home Assistant if SNTP has not synced |

There is no separate CT fault alert. An unplugged or broken clamp CT reads about 0 A, the same as a stopped pump, so it shows up as **"Missed cycles"**. If that alert fires and the pump is plainly cycling, check the CT plug and the splitter first.

### Settled Level and the Float

The float opens at **20 US gal (76 L) in the tank** and closes again at about **22–23 US gal (83–87 L)**. During a cycle, **2.4–4 US gal (9–15 L)** of solution is out of the tank: in the lines, in the buckets above the elbows, and running down the rails. It takes several minutes to drain back.

So the float does not wait for a settled level of 20 US gal:

- If the tank settles below about **24 US gal (91 L)**, a cycle pulls it under 20 US gal part-way through. The float opens and the cycle is cut short.
- If the tank settles below about **22–23 US gal (83–87 L)**, the float never closes again after it opens. No cycles at all, long before the painted 20 US gal line is reached.

That is why the node's alert lines sit well above the float. In July the vines use 6–10 US gal (23–38 L) a day, so 28 US gal leaves about a day before cycles suffer, and still sits well under the 40 US gal (151 L) full line:

| Settled level | What it means | Node alert |
|---------------|---------------|------------|
| 28 US gal (106 L) or more | Normal | None |
| Below 28 US gal (106 L) | Top up today | "Reservoir low (top up today)" |
| Below 25 US gal (95 L) | The float will cut cycles short within the day | "Reservoir low (float cuts cycles short)": top up now |
| Below about 24 US gal (91 L) | Cycles cut short | The same urgent alert stays on |
| Below about 22–23 US gal (83–87 L) | Float open between cycles: no cycles at all | "Missed cycles" after 65 minutes in summer |

The **settled level** is the tank reading with the pump off and at least **10 minutes** (`settle_min`) after the last cycle ended, or after the node boots. The node ignores every reading taken while the pump runs and during that drain-back time, and holds the last settled value. The live reading is still published, as "Reservoir volume (live)", for the graph.

```mermaid
flowchart LR
    subgraph BOX["IP65 box on a post, out of splash"]
        ESP["ESP32 DevKit"]
        USB["USB supply"]
    end
    CT["SCT-013-000 clamp CT<br/>on a line splitter"] -- "GPIO36, ADC1" --> ESP
    DS["DS18B20 probe<br/>in the tank"] -- "GPIO27, one-wire" --> ESP
    US["JSN-SR04T<br/>in the tank lid"] -- "GPIO16 trig,<br/>GPIO17 echo" --> ESP
    TC["Tipping cup<br/>optional"] -- "GPIO33" --> ESP
    ESP -- "WiFi" --> HA["Home Assistant<br/>or the ESPHome dashboard"]
```

### Parts

| Part | Cost | Notes |
|------|------|-------|
| ESP32 DevKit (ESP32-WROOM-32) | $8 (R144) | Any WROOM-32 board ESPHome lists as `esp32dev`. Not a WROVER board: its PSRAM uses GPIO16/17, which the level sensor needs |
| SCT-013-000 clamp CT, 100 A : 50 mA | $12 (R216) | The current-output model. It needs a burden resistor |
| AC line splitter with a 10× loop | $15 (R270) | Lets the CT clamp one conductor, looped ten times for a readable signal |
| Burden resistor, bias divider, capacitor, protoboard, screw terminals | $6 (R108) | 220 Ω burden; 10 kΩ / 10 kΩ divider; 10 µF |
| DS18B20 waterproof probe, stainless | $6 (R108) | Plus a 4.7 kΩ pull-up |
| JSN-SR04T waterproof ultrasonic sensor | $12 (R216) | Plus a 1 kΩ / 2 kΩ divider on the echo line |
| USB power supply, 5 V 1 A, outdoor-protected | $8 (R144) | Plugged in **upstream** of the timer, so the node is always on |
| IP65 enclosure | $15 (R270) | |
| Cable glands, hook-up wire, heat shrink | $8 (R144) | |
| **Tier 2 total** | **$90 (R1,620)** | |
| Tipping-cup rain gauge with reed switch (optional) | +$15 (R270) | Under one rail outlet, draining into the tank |

**Do not use** an ACS712 current module on mains: it puts mains inside the low-voltage box. **Do not use** a hobby relay board on mains for anything.

### Wiring

| Signal | ESP32 pin | Wiring |
|--------|-----------|--------|
| Clamp CT | **GPIO36** (ADC1, input only) | CT leads across the 220 Ω burden. One end to the 1.65 V bias point (10 kΩ / 10 kΩ divider from 3.3 V to GND, 10 µF to GND), the other to GPIO36 |
| DS18B20 data | **GPIO27** | 4.7 kΩ pull-up from data to 3.3 V. Red to 3.3 V, black to GND |
| JSN-SR04T trigger | **GPIO16** | Direct |
| JSN-SR04T echo | **GPIO17** | Through a 1 kΩ / 2 kΩ divider: the module's echo is 5 V |
| JSN-SR04T power | 5 V (VIN) and GND | |
| Tipping cup (optional) | **GPIO33** | Reed switch to GND; internal pull-up |
| Reserved for Tier 3 | GPIO21 (SDA), GPIO22 (SCL) | I²C for the ADS1115 and SHT31 |

No strapping pins (GPIO0, 2, 5, 12, 15) and no flash pins (GPIO6–11). Analog only on ADC1 pins, because ADC2 does not work while WiFi is on.

Mount the JSN-SR04T in the tank lid, pointing straight down, at least **10 in (25 cm)** above the full line: closer than that is inside its blind zone.

### Clamping the CT Safely

```mermaid
flowchart LR
    T["Timer outlet"] --> LS["Line splitter<br/>plug-in adapter with<br/>an exposed 10x loop<br/>of ONE conductor"]
    LS --> F["Float switch"] --> P["Pump"]
    CT["Clamp CT"] -. "clamps the loop only" .- LS
    CT -- "low-voltage leads" --> BOX["ESP32 box"]
```

- A clamp over a **whole two-wire cord** reads nothing: the currents cancel. The line splitter separates one conductor.
- The ten turns multiply the signal tenfold, so a 0.2 A pump reads like 2 A. That gives the ESP32 a usable signal.
- No mains conductor goes into the ESP32 box. The CT is the isolation.
- Put the splitter between the timer and the float, inside the weatherproof box. It then sees only real pump current.

### The Firmware File

The complete configuration is [`firmware/dutch-monitor.yaml`](../../firmware/dutch-monitor.yaml). It passes `esphome config` on the current stable ESPHome release. Edit only the `substitutions:` block at the top: commissioning sets every value there, including the clamp calibration.

| Substitution | Default | Set it to |
|--------------|---------|-----------|
| `ct_volts_per_amp` | `1.10` | Clamp calibration: CT volts per amp at the pump. Set in commissioning step 2 |
| `pump_on_amps` | `0.08` | 30–40% of your pump's running current, read from "Pump current". SA (230 V): about `0.04` |
| `cycle_interval_min` | `30` | `30` in summer, `60` in spring and fall. Match the timer |
| `missed_slack_min` | `5` | Leave at 5 |
| `max_run_min` | `10` | About twice your cycle length |
| `day_start_hour`, `day_end_hour` | `7`, `19` | The timer's first and last cycle hours |
| `timezone` | `America/New_York` | Your zone, for example `Africa/Johannesburg` |
| `res_full_gap_cm` | `25` | Air gap from the sensor to the water at the 40 US gal (151 L) mark |
| `res_full_gal` | `40` | Your full line |
| `res_gal_per_cm` | `0.60` | Measured over a 5–10 US gal (19–38 L) change: 1 US gal moves the gap less than 2 cm, too little to read |
| `res_warn_gal`, `res_urgent_gal` | `28`, `25` | Settled-level alert lines. The float closes at 22–23 US gal and a cycle draws 2.4–4 US gal, so cycles suffer below about 24. If you measure more in flight, raise both |
| `settle_min` | `10` | Minutes after a cycle before level readings count. At least 5, and longer than your drain-back. It must stay **less than** `cycle_interval_min` minus the cycle length minus about 3 minutes (30 − 5 − 3 = 22 in summer), or the settled level never updates |
| `runoff_cup_fitted` | `false` | `true` if you fit the tipping cup |

The level alerts use the **settled level only**: see [Settled Level and the Float](#settled-level-and-the-float).

Keep `secrets.yaml` (WiFi name, WiFi password, API key) out of any shared copy or git repository.

### Commissioning the Node

1. Flash the node over USB with the ESPHome dashboard or `esphome run`. After that, updates go over WiFi.
2. **Clamp calibration.** Run the pump. Read the pump current with a clamp meter on the splitter's loop (divided by 10) or a plug-in power meter (watts ÷ volts). Multiply `ct_volts_per_amp` by the node's "Pump current" divided by your real current. Example: the node shows 0.22 A and the meter 0.20 A, so 1.10 × 0.22 ÷ 0.20 = 1.21. Do not edit `calibrate_linear` itself.
3. **Threshold.** Set `pump_on_amps` to 30–40% of the running current. "Pump running" should switch on within 5 seconds of a cycle and off within 15 seconds of the end.
4. **Level.** Fill to 40 US gal (151 L). Read "Reservoir air gap" and set `res_full_gap_cm`. Take out a measured 5–10 US gal (19–38 L) with a marked bucket and set `res_gal_per_cm` from the change in gap. Then watch "Reservoir volume (live)" through one cycle: the dip is your in-flight volume, and the time it takes to recover is your drain-back. Set `settle_min` longer than that.
5. **Temperature.** Compare "Solution temperature" with your probe thermometer. They should agree within 1°F (0.5°C).
6. **Missed cycles.** Switch the timer off. After 2 × interval + 5 minutes, "Missed cycles" must turn on. Switch the timer back on; it clears at the next cycle. If the pump is still dead at nightfall, the alert clears at the end of the day window and comes back the next morning.
7. **Cycle too long.** Set the timer to a 15-minute cycle once. "Cycle too long" must turn on at 10 minutes and stay on after the cycle ends. Set the timer back, then press "Reset cycle-too-long alert".
8. **Sensor faults.** Unplug the DS18B20 and wait until "Temperature probe fault" shows (about 6 minutes). Plug it back in. Do the same with the JSN-SR04T and "Level sensor fault" (about 10 minutes).
9. Write the results and the date (yyyy-MM-dd) in the logbook.

---

[↑ Back to TOC](#table-of-contents)

## Tier 3 — Home Assistant and Probes

Tier 3 adds a local host that stores history and runs alerts, plus continuous pH and EC. It is about convenience and history. It does not replace the daily meter check until the probes have proven themselves against a calibrated meter for a few weeks.

### Parts for Tier 3

| Part | Cost | Notes |
|------|------|-------|
| Home Assistant host (Raspberry Pi kit with case, supply, and storage) | $80 (R1,440) | Runs all year indoors. Also runs the Tier 1 alert automation locally |
| Analog pH probe and interface board | $40 (R720) | Lab-style probe; replace every 12–18 months |
| Analog EC probe and **isolated** interface board | $70 (R1,260) | Isolation stops the EC signal upsetting the pH reading |
| ADS1115 16-bit ADC | $5 (R90) | On I²C (GPIO21/22). Better resolution than the ESP32's own ADC |
| SHT31 air temperature and humidity sensor, in a radiation shield | $10 (R180) | In shade at plant height |
| **Tier 3 total** | **$205 (R3,690)** | Adds to Tier 2 |

### pH and EC Probes in a Recirculating Tank

- **Ground loops.** Two probes in the same tank, with the pump running, can pull each other's readings. Use an isolated EC board, and read pH when the pump is off, between cycles.
- **Calibration.** Two-point pH calibration (4.0 and 7.0) and one-point EC (1.413 mS/cm) monthly, alongside the handheld meters. See [Guide 03 — Calibration Schedule](03-water-quality.md#calibration-schedule).
- **Probe placement.** In a short PVC sleeve clipped to the tank wall, away from the pump intake and out of the rail outflow stream.
- **Trust the handheld meter.** If the probe and the meter disagree by more than 0.2 pH or 0.2 mS/cm, recalibrate the probe.

### Dashboard and Alerts

| Alert | Trigger | Priority |
|-------|---------|----------|
| Missed cycles | Node or plug: no draw for 2 cycles in the day window (65 minutes in summer). Clears at nightfall, returns next morning | **Urgent**: act within the hour |
| Reservoir low (float cuts cycles short) | Settled level below 25 US gal (95 L) | **Urgent**: top up now |
| Pump short-cycling | More than 6 starts in an hour (summer) | High: timer stuck ON, the float is switching the pump |
| Cycle too long | Pump current over 10 minutes. Latched until reset | High: check the timer today |
| Solution hot | Above 77°F (25°C) for 30 minutes | High: shade, ice bottles, extra cycles |
| Temperature probe fault | No DS18B20 reading (shows after about 5–6 minutes) | High: "Solution hot" is blind until fixed |
| Level sensor fault | No JSN-SR04T reading (shows after about 10 minutes) | High: the level alerts are blind until fixed. Check the tank by eye daily |
| Reservoir low | Settled level below 28 US gal (106 L) | Normal: top up today |
| pH out of band | Outside 5.8–6.2 for 2 hours, read between cycles | Normal: adjust at the next check |
| EC out of band | More than 0.3 mS/cm from target | Normal: see [Guide 02 — Runoff EC Monitoring](02-nutrient-solution.md#runoff-ec-monitoring) |
| Node offline | No data for 15 minutes | Normal: the Tier 1 plug still covers missed cycles |

Keep the urgent list short. An alert that fires every day gets ignored.

---

[↑ Back to TOC](#table-of-contents)

## Relay Option — the ESP32 Runs the Schedule

**Most builds should stay monitoring-only.** A digital timer is simpler and more reliable than any controller. This option is for growers who want season-aware schedules or extra cycles in a heat wave without walking out to the timer.

The relay outlet belongs **only** to this option, where the ESP32 runs the schedule. In a monitoring-only build (the Tier 2 node or Tier 3 probes) the digital timer runs the pump and there is no relay outlet: the node only watches.

### When It Makes Sense

| Reason | Is it worth it? |
|--------|-----------------|
| Schedule that follows sunrise and sunset | Useful in spring and fall; the timer works too if you reset it monthly |
| An extra 02:00 cycle only on hot nights | Useful in a heat wave |
| Cycles shortened on cool, cloudy days | Marginal |
| "Because I can" | No. It adds a failure mode |

### Relay Power Path

```mermaid
flowchart LR
    G["Outdoor GFCI<br/>(SA: 30 mA earth-leakage)"] --> SP["Power-monitoring smart plug<br/>always ON<br/>Tier 1 alert stays"]
    SP --> RO["Listed relay outlet<br/>normally-off outlet<br/>low-voltage control input"]
    RO --> F["Float switch<br/>pump-down mode"]
    F --> P["Pump"]
    ESP["ESP32 GPIO25"] -- "3.3 V control signal" --> RO
    SP -. "no draw for 2 cycles" .-> A["Phone alert"]
```

- Use a **listed relay outlet** with a low-voltage control input (the IoT Relay is one example; a listed smart relay such as a Shelly in a proper box is another). The mains switching happens inside a listed, enclosed product. **No hobby relay boards on mains.**
- Use the **normally-off** outlet, so no signal means no power to the pump.
- The relay outlet **replaces the timer**. Do not leave a timer in series as well: two schedules would have to line up for the pump to run.
- The **float stays in series** after the relay outlet.
- The **smart plug stays upstream** with its missed-cycle alert.

### Firmware Addition

Add this to `dutch-monitor.yaml`. It extends the existing `time:` entry with `on_time`, and adds a `switch` and a `script`. Also add `cycle_run_min: "4"` to the `substitutions:` block. The combined file passes `esphome config` on the current stable release.

```yaml
time:
  - platform: sntp
    id: sntp_time
    timezone: ${timezone}
    on_time:
      # Summer: a cycle start every 30 minutes, 07:00 to 18:30.
      - seconds: 0
        minutes: /30
        hours: 7-18
        then:
          - script.execute: run_cycle

switch:
  # Control input of a listed relay outlet (IoT Relay or similar).
  # Normally-off outlet: no signal, no power to the pump.
  - platform: gpio
    id: pump_relay
    name: "Pump relay outlet"
    pin: GPIO25
    restore_mode: ALWAYS_OFF

script:
  - id: run_cycle
    mode: single
    then:
      - switch.turn_on: pump_relay
      - delay: ${cycle_run_min}min
      - switch.turn_off: pump_relay
```

- `restore_mode: ALWAYS_OFF`: after a reboot or power cut, the outlet stays off until the next scheduled start.
- `mode: single`: a second start while a cycle is running is ignored, so cycles cannot stack.
- GPIO25 is not a strapping pin, so the relay does not click on during boot.
- The monitoring sensors keep working. The clamp CT now confirms that the relay really ran the pump.
- For spring and fall, change `minutes: /30` to `minutes: 0` and set `hours:` to your daylight window.

### What Can Go Wrong

| Failure | Result | What catches it |
|---------|--------|-----------------|
| ESP32 crashes, loses power, or hangs | **No cycles at all.** The relay outlet is normally-off | The Tier 1 smart plug alert after 2 cycles. This is why it must stay |
| Clock not synced after a power cut | No `on_time` triggers until SNTP syncs | "Clock not synced" alert after 10 minutes (it fires only when neither SNTP nor Home Assistant time is available); plug alert after 2 cycles |
| Relay outlet fails closed | Pump runs without stopping | "Cycle too long" on the node; the float protects the pump |
| Firmware edit with a typo | Node may not boot | Validate with `esphome config` before flashing. Keep the old timer in the shed for a quick swap |

With a timer, a crashed ESP32 costs you only monitoring. With the relay option, it costs you the cycles. Only take that trade if the smart plug alert is tested and working.

---

[↑ Back to TOC](#table-of-contents)

## ESPHome Notes

These apply to the firmware file and to any change you make to it.

| Topic | Rule |
|-------|------|
| Platform block | `esp32:` with `board: esp32dev`. The old `platform:` key under `esphome:` is gone |
| OTA | `ota:` is a list: `- platform: esphome` |
| Temperature probes | A `one_wire:` bus (`platform: gpio`), then `sensor: - platform: dallas_temp`. The old `dallas:` hub is gone |
| Secrets | `!secret wifi_ssid`, `!secret wifi_password`, `!secret api_key`. Keep `secrets.yaml` out of git |
| API key | 32-byte base64. Generate a fresh one for each node |
| Reboot timeouts | `reboot_timeout: 0s` under `api:` and `wifi:`, so the node keeps monitoring when Home Assistant or WiFi is away |
| Analog pins | ADC1 only (GPIO32–39). ADC2 stops working when WiFi is on |
| Pins to avoid | Strapping pins GPIO0, 2, 5, 12, 15; flash pins GPIO6–11 |
| Names | No `/` in entity names. Use a comma: "Solution hot (above 77F, 25C)" |
| Validate first | Run `esphome config` on the full file before every flash |

To validate without installing anything on your computer, run ESPHome in a rootless Podman container and pipe the file in. See the comments at the top of [`firmware/dutch-monitor.yaml`](../../firmware/dutch-monitor.yaml).

---

[↑ Back to TOC](#table-of-contents)

## Responding to Alerts

```mermaid
flowchart TD
    A["Missed-cycle alert"] --> B{"Tank above<br/>20 US gal?"}
    B -- "No" --> C["Top up to 40 US gal<br/>pH-adjusted water.<br/>Float lifts; pump runs<br/>at the next cycle"]
    B -- "Yes" --> D{"GFCI tripped?"}
    D -- "Yes" --> E["Find the fault before<br/>resetting. Check the<br/>pump cord and box for water"]
    D -- "No" --> F{"Timer showing<br/>ON at a cycle time?"}
    F -- "No" --> G["Reset the timer program<br/>or replace the timer"]
    F -- "Yes" --> H["Pump or float fault.<br/>Lift the float by hand;<br/>then test the pump directly"]
    C --> W["Water every bucket by hand<br/>if more than 4 hours passed<br/>in heat"]
    E --> W
    G --> W
    H --> W
```

Full steps are in [Guide 09 — Pump Did Not Run](09-troubleshooting.md#pump-did-not-run).

**If you are away:** give a neighbor a one-page card: where the GFCI is, how to lift the float, how to switch the timer to ON for 5 minutes, and how to pour a jug into each bucket.

---

[↑ Back to TOC](#table-of-contents)

## Monthly Test

Do this on the first weekend of every month in the season, with the [Guide 08 — Monthly Routine](08-system-maintenance.md#monthly-routine). It takes 15–20 minutes, mostly waiting.

| Step | How | Pass |
|------|-----|------|
| 1. GFCI | Press TEST, then RESET | It trips and resets |
| 2. Float cutoff | With the pump running, push the float down by hand | Pump stops within a second. Lets go: it restarts |
| 3. Float set point | Read the tank level when the float opens during a top-up drain, or check the tether against the 20 US gal mark | Opens at 20 US gal (76 L), not lower |
| 4. Missed-cycle alert | Switch the timer off (or hold it off with the float tied down) for 2 cycles plus 5 minutes | The phone alert arrives. Note the time it arrived |
| 5. Alert clears | Restore the timer | The next cycle runs; the alert clears or stops repeating |
| 6. Node alerts (Tier 2) | During step 4, check "Missed cycles" on the node | It turns on too |
| 7. Tank level (Tier 2) | Compare "Reservoir volume (settled)" with the painted lines, at least 10 minutes after a cycle | Within 1 US gal (3.8 L) |
| 8. Solution temperature (Tier 2) | Compare with the probe thermometer | Within 1°F (0.5°C) |
| 9. Probes (Tier 3) | Compare with the calibrated handheld meter | Within 0.2 pH and 0.2 mS/cm |

Do step 4 in the cool of the morning, never on a heat-wave afternoon. Two missed cycles in summer are about an hour: well inside the 6–12 hour margin.

**Logbook entry:**

| Date | GFCI | Float | Alert arrived | Node | Notes |
|------|------|-------|---------------|------|-------|
| 2027-06-05 | Pass | Pass, 20 gal | 08:12, 66 min after the last cycle | Pass | Plug firmware unchanged |

If any step fails, fix it before the next hot day. A failed float or alert is a stop-work item, the same as before planting.

---

[↑ Back to TOC](#table-of-contents)

## Common Pitfalls

| Pitfall | What happens | Fix |
|---------|--------------|-----|
| Smart plug on its own schedule | The plug turns off, the timer looks dead, the alert never fires or fires all day | Plug always on; the timer runs the cycles |
| Smart plug downstream of the timer | The plug loses power between cycles and cannot report | GFCI → plug → timer → float → pump |
| Alert window not changed in spring | Alerts every hour in April, so you mute them | Change the window and time with the timer program |
| Cloud-only alert, never tested | Silent on the day the internet is down | Test monthly; consider a heartbeat route |
| Float in pump-up mode | Pump runs only when the tank is low | Pump-down mode: closed when up |
| Clamp around the whole cord | CT reads zero; "Missed cycles" fires constantly | Line splitter, one conductor, 10× loop |
| ACS712 or hobby relay board on mains | Mains in a low-voltage box, near water | Clamp CT for sensing. For switching, only in the relay option, a listed relay outlet |
| Analog sensor on an ADC2 pin | Reads garbage when WiFi is on | ADC1 pins only |
| Level read during or just after a cycle | False "Reservoir low" | The firmware uses only the settled level, 10 minutes after a cycle; do the same by hand |
| Alert line set at the float point | The float cuts cycles short, then stops them, before any alert | Alert on the settled level at 28 and 25 US gal, not 20 |
| Relay option with no plug alert | An ESP32 crash stops all cycles silently | Keep the Tier 1 plug alert upstream, always |

---

[↑ Back to TOC](#table-of-contents)

## Quick Reference

| Item | Value |
|------|-------|
| Main risk | **Stuck OFF.** Dry in about 6–12 hours on a 90–100°F (32–38°C) afternoon |
| Stuck ON | Low risk to roots. The float protects the pump |
| Power path | GFCI → smart plug (always on) → timer → float → pump |
| Float | Pump-down mode, open below 20 US gal (76 L) |
| Missed-cycle alert | Below 5 W for 65 minutes (summer) or 125 minutes (spring and fall), day window only |
| Tier 1 cost | About $37–$55 (R666–R990), in [Guide 12](12-budget-and-sourcing.md#f-electrical-and-safety) |
| Tier 2 node | About $90 (R1,620). [`firmware/dutch-monitor.yaml`](../../firmware/dutch-monitor.yaml) |
| Tier 2 pins | GPIO36 CT, GPIO27 DS18B20, GPIO16/17 JSN-SR04T, GPIO33 tipping cup, GPIO21/22 I²C |
| Tier 3 | About $205 (R3,690): host, pH, EC, ADS1115, SHT31 |
| Relay option | Only when the ESP32 runs the schedule. Listed relay outlet, normally-off, `restore_mode: ALWAYS_OFF`. Replaces the timer. Plug alert stays. Monitoring-only builds keep the timer and use no relay |
| Never | ACS712 on mains; hobby relay boards on mains; a timer schedule on the smart plug |
| Monthly test | GFCI, float, missed-cycle alert, node checks. Log the date |

---

> **Previous:** [Guide 12 — Budget and Sourcing](12-budget-and-sourcing.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 00 — System Overview](00-system-overview.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
