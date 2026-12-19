# Home Hydroponics — Outdoor Hydroponic Systems Guide

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

A complete DIY guide for building and running outdoor hydroponic systems in an inland mid-USA backyard, about **38°N** (USDA zones 6b–7a: Kansas City, St. Louis, Louisville, Richmond). Four full systems are covered — **Nutrient Film Technique (NFT)**, **Ebb and Flow (flood-and-drain)**, **Dutch bucket**, and **Kratky (passive tote)** — each with **14 guides (00–13)**, from first principles to automation. Three **shared guides**, four **ESPHome firmware files**, and a **decision tool** support all four.

Prices are US dollars with South African rand in brackets, at a planning rate of **$1 = R18** (rate frozen 2026-10-03). Measurements are imperial first, metric in brackets. Seasonal months are US dates with the South African month six months later in brackets. The number set lives in [`guide/design-constants.md`](guide/design-constants.md). Hardware totals live in each system’s Guide 12.

---

## Table of Contents

- [Choose Your System](#choose-your-system)
- [Decision Tool](#decision-tool)
- [Shared Reference Documents](#shared-reference-documents)
- [Shared Guides](#shared-guides)
- [Firmware](#firmware)
- [NFT Guide Library](#nft-guide-library)
- [Ebb & Flow Guide Library](#ebb--flow-guide-library)
- [Dutch Bucket Guide Library](#dutch-bucket-guide-library)
- [Kratky Guide Library](#kratky-guide-library)
- [Cross-System Comparison Guides](#cross-system-comparison-guides)
- [Quick-Start Paths](#quick-start-paths)
  - [NFT — new to hydroponics](#nft--new-to-hydroponics)
  - [Ebb and Flow — want fruiting crops](#ebb-and-flow--want-fruiting-crops)
  - [Dutch bucket — tall vining crops](#dutch-bucket--tall-vining-crops)
  - [Kratky — simplest, no power](#kratky--simplest-no-power)

---

## Choose Your System

Not sure which one? Open the [decision tool](site/index.html) (see [Decision Tool](#decision-tool)). The table below is the short version.

| | NFT — Nutrient Film Technique | Ebb and Flow — Flood and Drain | Dutch bucket | Kratky — passive tote |
|---|---|---|---|---|
| **Best for** | Lettuce, herbs, spinach, kale, plus cherry tomato and pepper on CH4 | Those crops, plus cucumber, zucchini (courgette), and eggplant (aubergine) | Vining tomato, cucumber, pepper, and eggplant (aubergine) on a trellis | Leafy greens and herbs, plus two cherry tomato or pepper totes. The best low-risk backup grow |
| **Zone A size** | 9 ft × 4 ft (2.7 m × 1.2 m) | 9 ft × 6 ft (2.7 m × 1.8 m) | 9 ft × 6 ft (2.7 m × 1.8 m) | 9 ft × 4 ft (2.7 m × 1.2 m) |
| **Power** | Two pumps, 24 hours a day (about 15 W and 8 W) | One pump on a digital flood timer | One pump (about 25 W) on a digital cycle timer | None |
| **Cost range** (full three-zone) | Lean / Standard / Optimized $576 (R10,368) / $975 (R17,550) / $1,348 (R24,264). BOM in [NFT Guide 12](guide/nft/12-budget-and-sourcing.md) | Budget / Mid / Premium $836 (R15,048) / $1,343 (R24,174) / $1,913 (R34,434). BOM in [Ebb and Flow Guide 12](guide/ebb-and-flow/12-budget-and-sourcing.md) | Lean / Standard / Optimized $1,150 (R20,700) / $1,529 (R27,522) / $2,042 (R36,756). BOM in [Dutch Bucket Guide 12](guide/dutch-bucket/12-budget-and-sourcing.md) | Budget / Standard / Upgraded $601 (R10,818) / $944 (R16,992) / $1,404 (R25,272). BOM in [Kratky Guide 12](guide/kratky/12-budget-and-sourcing.md) |
| **Main risk** | Pump or power failure: roots dry in 15–30 minutes in warm weather | Timer stuck ON: a pump left running rots roots in 2–4 hours | Timer stuck OFF: perlite dries in about 6–12 hours on a hot afternoon | Heat: act when the solution passes 77°F (25°C) |
| **Required safety** | GFCI-protected pumps, and a plug that restarts by itself after an outage. See [NFT Guide 13](guide/nft/13-automation.md) | Stuck-ON cutoff from Tier 1/2 (smart-plug cut and/or float × 3 + relay). See [Ebb and Flow Guide 13](guide/ebb-and-flow/13-automation.md) | Low-level float that cuts pump power, plus a missed-cycle alert from a power-monitoring smart plug, from Tier 1. See [Dutch Bucket Guide 13](guide/dutch-bucket/13-automation.md) | None. Shade, sealed lids, and the daily lift-and-look. Monitoring is optional. See [Kratky Guide 13](guide/kratky/13-automation.md) |
| **Daily effort** | 10–20 minutes (20–30 in peak summer with all zones) | 10–20 minutes (20–30 in peak summer with all zones) | Daily check plus weekly and per-change routines. See [Guide 08](guide/dutch-bucket/08-system-maintenance.md) | A few minutes: level, heat, and seal. See [Guide 08](guide/kratky/08-system-maintenance.md) |
| **Guide set** | [`guide/nft/`](guide/nft/) | [`guide/ebb-and-flow/`](guide/ebb-and-flow/) | [`guide/dutch-bucket/`](guide/dutch-bucket/) | [`guide/kratky/`](guide/kratky/) |

Build **one** Zone A. All four share **Zone B (microgreens)** and **Zone C (root-vegetable grow bags)**. Only Zone A changes. The yard map for all four is [`zones.md`](zones.md). Mains power is a **120 V outdoor GFCI** (SA: **230 V**, **30 mA earth-leakage**).

[↑ Back to TOC](#table-of-contents)

---

## Decision Tool

[`site/index.html`](site/index.html) is a static page: open it in a browser (double-click the file, or open it from your file manager). It needs no server and no install. It helps you pick one of the four systems.

[↑ Back to TOC](#table-of-contents)

---

## Shared Reference Documents

| Document | Description |
|----------|-------------|
| [`zones.md`](zones.md) | Yard layout for all four Zone A options, plus the shared microgreen and grow-bag zones |
| [`guide/design-constants.md`](guide/design-constants.md) | The only number set: sizes, doses, flood ceiling, climate, and the dollar/rand rate |
| [`guide/glossary.md`](guide/glossary.md) | Acronyms and technical terms used across all guide sets |

[↑ Back to TOC](#table-of-contents)

---

## Shared Guides

> Topics that are the same whichever Zone A you build.

| # | File | What It Covers |
|---|------|----------------|
| 01 | [`guide/shared/01-propagation.md`](guide/shared/01-propagation.md) | Seed starting, hardening off, transplanting, and cloning for every Zone A |
| 02 | [`guide/shared/02-season-extension.md`](guide/shared/02-season-extension.md) | Covers, heat, shutdown, and winter growing for every Zone A |
| 03 | [`guide/shared/03-harvest-and-food-safety.md`](guide/shared/03-harvest-and-food-safety.md) | Picking, washing, storing, and keeping raw-eaten crops safe |

[↑ Back to TOC](#table-of-contents)

---

## Firmware

> ESPHome configurations for the ESP32 nodes. Each file's header says what it wires and what it does. Read the guide first.

| File | Zone A | Explained in |
|------|--------|--------------|
| [`firmware/nft-monitor.yaml`](firmware/nft-monitor.yaml) | NFT: two-loop pump monitor (monitors only, switches nothing) | [NFT Guide 13](guide/nft/13-automation.md) |
| [`firmware/ef-cutoff.yaml`](firmware/ef-cutoff.yaml) | Ebb and Flow: stuck-ON / blocked-drain cutoff node | [Ebb and Flow Guide 13](guide/ebb-and-flow/13-automation.md) |
| [`firmware/dutch-monitor.yaml`](firmware/dutch-monitor.yaml) | Dutch bucket: cycle monitor (monitors only, switches nothing) | [Dutch Bucket Guide 13](guide/dutch-bucket/13-automation.md) |
| [`firmware/kratky-monitor.yaml`](firmware/kratky-monitor.yaml) | Kratky: battery or solar tote monitor in deep sleep (monitor only) | [Kratky Guide 13](guide/kratky/13-automation.md) |

[↑ Back to TOC](#table-of-contents)

---

## NFT Guide Library

> Four 8 ft (2.44 m) channels, two reservoirs, continuous flow. Leafy greens and herbs on CH1–CH3. Cherry tomato and pepper on CH4 only.

| # | File | What It Covers |
|---|------|----------------|
| 00 | [`guide/nft/00-system-overview.md`](guide/nft/00-system-overview.md) | System design, zone layout, component inventory, 4-week build timeline, grow calendar, daily checklist |
| 01 | [`guide/nft/01-nft-basics.md`](guide/nft/01-nft-basics.md) | How NFT works, channel slope, flow rate, root oxygenation, pump failure, scaling, pros/cons |
| 02 | [`guide/nft/02-nutrient-solution.md`](guide/nft/02-nutrient-solution.md) | The 17 essential nutrients, EC, pH, Masterblend & GH Flora recipes, deficiency guide |
| 03 | [`guide/nft/03-water-quality.md`](guide/nft/03-water-quality.md) | Tap, well, RO, and rainwater; chlorine/chloramine; algae prevention; reservoir sizing |
| 04 | [`guide/nft/04-lighting.md`](guide/nft/04-lighting.md) | PAR, DLI, sun mapping, shade cloth, seasonal strategy, supplemental lighting |
| 05 | [`guide/nft/05-growing-media.md`](guide/nft/05-growing-media.md) | Net pots, clay pebbles, rockwool, coco coir, germination methods, media reuse |
| 06 | [`guide/nft/06-crops.md`](guide/nft/06-crops.md) | Per-crop growing guide for every plant in the system, plus succession planning |
| 07 | [`guide/nft/07-pests-and-disease.md`](guide/nft/07-pests-and-disease.md) | IPM framework, pest and disease ID, beneficial insects, PHI reference, sterilization |
| 08 | [`guide/nft/08-system-maintenance.md`](guide/nft/08-system-maintenance.md) | Daily, twice-weekly, weekly, and seasonal maintenance schedules and logbook template |
| 09 | [`guide/nft/09-troubleshooting.md`](guide/nft/09-troubleshooting.md) | Symptom → cause → fix decision trees for water, plant, equipment, and combined problems |
| 10 | [`guide/nft/10-climate-management.md`](guide/nft/10-climate-management.md) | Heat, frost, wind, rain, humidity — seasonal action plans and climate monitoring setup |
| 11 | [`guide/nft/11-build-guide.md`](guide/nft/11-build-guide.md) | Step-by-step DIY build instructions from site prep to first nutrient fill |
| 12 | [`guide/nft/12-budget-and-sourcing.md`](guide/nft/12-budget-and-sourcing.md) | Full BOM by tier, where to buy, running costs, yield estimates, and ROI/payback analysis |
| 13 | [`guide/nft/13-automation.md`](guide/nft/13-automation.md) | From a $15 WiFi thermometer to a full ESP32 sensor network with dashboards and alerts |

[↑ Back to TOC](#table-of-contents)

---

## Ebb & Flow Guide Library

> Three 4 ft × 2 ft (1.22 m × 0.61 m) tables, vegetative starts at 3 floods a day, fruiting up to 4 (the ceiling), 5 in (13 cm) of LECA. Fruiting crops, including ones NFT cannot hold.

| # | File | What It Covers |
|---|------|----------------|
| 00 | [`guide/ebb-and-flow/00-system-overview.md`](guide/ebb-and-flow/00-system-overview.md) | System design, zone layout, component inventory, 4-week build timeline, grow calendar, daily checklist |
| 01 | [`guide/ebb-and-flow/01-ebb-flow-basics.md`](guide/ebb-and-flow/01-ebb-flow-basics.md) | Flood-drain principle, overflow fittings, flood frequency science, timer failure modes, pros/cons |
| 02 | [`guide/ebb-and-flow/02-nutrient-solution.md`](guide/ebb-and-flow/02-nutrient-solution.md) | Nutrients, EC, pH — with E&F media interaction, salt accumulation, and media flush protocol |
| 03 | [`guide/ebb-and-flow/03-water-quality.md`](guide/ebb-and-flow/03-water-quality.md) | Water sources, testing, treatment — with LECA salt buildup monitoring and flush schedules |
| 04 | [`guide/ebb-and-flow/04-lighting.md`](guide/ebb-and-flow/04-lighting.md) | PAR, DLI, shade cloth — with flood table-specific light distribution and canopy spacing |
| 05 | [`guide/ebb-and-flow/05-growing-media.md`](guide/ebb-and-flow/05-growing-media.md) | Clay pebbles (LECA) preparation, media depth, coco coir, germination, media reuse/sterilization |
| 06 | [`guide/ebb-and-flow/06-crops.md`](guide/ebb-and-flow/06-crops.md) | Per-crop guide including cucumbers, zucchinis (courgettes), and eggplant (aubergine) not possible in NFT |
| 07 | [`guide/ebb-and-flow/07-pests-and-disease.md`](guide/ebb-and-flow/07-pests-and-disease.md) | IPM, pests, diseases — with E&F risks: fungus gnats, Pythium from over-flooding, algae in LECA |
| 08 | [`guide/ebb-and-flow/08-system-maintenance.md`](guide/ebb-and-flow/08-system-maintenance.md) | Daily/weekly/seasonal schedules — flood cycle verification, salt crust, overflow fitting checks |
| 09 | [`guide/ebb-and-flow/09-troubleshooting.md`](guide/ebb-and-flow/09-troubleshooting.md) | Decision trees for flood/drain problems, timer failure, root rot, salt lockout, liner leaks |
| 10 | [`guide/ebb-and-flow/10-climate-management.md`](guide/ebb-and-flow/10-climate-management.md) | Heat, frost, wind, rain — open table rain dilution, thermal mass differences, seasonal plans |
| 11 | [`guide/ebb-and-flow/11-build-guide.md`](guide/ebb-and-flow/11-build-guide.md) | Full DIY build — level tables, two-fitting system, reservoir positioning, timer setup, all 3 zones |
| 12 | [`guide/ebb-and-flow/12-budget-and-sourcing.md`](guide/ebb-and-flow/12-budget-and-sourcing.md) | BOM across 3 tiers, bulkhead fittings, LECA costs, yield estimates, ROI including fruiting crops |
| 13 | [`guide/ebb-and-flow/13-automation.md`](guide/ebb-and-flow/13-automation.md) | Stuck-ON cutoff (smart plug + float × 3 / relay), flood logging, ESP32, dashboards |

[↑ Back to TOC](#table-of-contents)

---

## Dutch Bucket Guide Library

> Twelve Bato buckets (about 3 US gal, 11 L) of coarse perlite in two rows of six, fed by drip and draining by gravity to one 40 US gal (151 L) reservoir. Vining fruiting crops on an overhead trellis.

| # | File | What It Covers |
|---|------|----------------|
| 00 | [`guide/dutch-bucket/00-system-overview.md`](guide/dutch-bucket/00-system-overview.md) | System design, zone layout, safety path, component inventory, build tiers, first-season week-by-week plan, daily checklist |
| 01 | [`guide/dutch-bucket/01-dutch-bucket-basics.md`](guide/dutch-bucket/01-dutch-bucket-basics.md) | How recirculating drip-to-drain works, bucket and siphon design, cycle timing, failure modes, pros/cons |
| 02 | [`guide/dutch-bucket/02-nutrient-solution.md`](guide/dutch-bucket/02-nutrient-solution.md) | EC, pH, mixing, runoff checks, and changes for one shared bucket tank |
| 03 | [`guide/dutch-bucket/03-water-quality.md`](guide/dutch-bucket/03-water-quality.md) | Source water, chlorine, pH handling, bleach safety, dripper clogging, meters |
| 04 | [`guide/dutch-bucket/04-lighting.md`](guide/dutch-bucket/04-lighting.md) | Full sun, row orientation, shadows, and shade cloth for tall vines |
| 05 | [`guide/dutch-bucket/05-growing-media.md`](guide/dutch-bucket/05-growing-media.md) | Coarse perlite, the perlite/LECA option, preparation, reuse, and Zone B and C media |
| 06 | [`guide/dutch-bucket/06-crops.md`](guide/dutch-bucket/06-crops.md) | Tomatoes, cucumbers, peppers, and eggplant (aubergine) in buckets, plus Zones B and C |
| 07 | [`guide/dutch-bucket/07-pests-and-disease.md`](guide/dutch-bucket/07-pests-and-disease.md) | Scouting, pests, foliar disease, wilts, and root disease on bucket-grown vines |
| 08 | [`guide/dutch-bucket/08-system-maintenance.md`](guide/dutch-bucket/08-system-maintenance.md) | Daily, weekly, per-change, monthly, and end-of-season routines |
| 09 | [`guide/dutch-bucket/09-troubleshooting.md`](guide/dutch-bucket/09-troubleshooting.md) | Symptom, cause, and fix for the bucket rows, Zone B, and Zone C |
| 10 | [`guide/dutch-bucket/10-climate-management.md`](guide/dutch-bucket/10-climate-management.md) | Heat, wind, rain, and cold for the bucket rows at about 38°N |
| 11 | [`guide/dutch-bucket/11-build-guide.md`](guide/dutch-bucket/11-build-guide.md) | Frame, rails, buckets, plumbing, safety wiring, commissioning, Zones B and C |
| 12 | [`guide/dutch-bucket/12-budget-and-sourcing.md`](guide/dutch-bucket/12-budget-and-sourcing.md) | Bills of materials by tier, running costs, yields, and payback |
| 13 | [`guide/dutch-bucket/13-automation.md`](guide/dutch-bucket/13-automation.md) | Dry-run cutoff, missed-cycle alerts, ESP32 monitoring node, and when to let a controller run the pump |

[↑ Back to TOC](#table-of-contents)

---

## Kratky Guide Library

> Six passive totes, no pump, no timer, no power: four 14 US gal (53 L) greens totes and two 27 US gal (102 L) fruiting totes.

| # | File | What It Covers |
|---|------|----------------|
| 00 | [`guide/kratky/00-system-overview.md`](guide/kratky/00-system-overview.md) | System design, zone layout, build tiers, component inventory, grow calendar, first-season plan, daily checklist |
| 01 | [`guide/kratky/01-kratky-basics.md`](guide/kratky/01-kratky-basics.md) | How passive, non-circulating hydroponics works, the air gap, pros/cons |
| 02 | [`guide/kratky/02-nutrient-solution.md`](guide/kratky/02-nutrient-solution.md) | Mixing one fill, living with EC drift, topping up without drowning roots |
| 03 | [`guide/kratky/03-water-quality.md`](guide/kratky/03-water-quality.md) | Source water, testing, safe handling, keeping a still tote clean and cool |
| 04 | [`guide/kratky/04-lighting.md`](guide/kratky/04-lighting.md) | Full sun for the plants, shade for the totes |
| 05 | [`guide/kratky/05-growing-media.md`](guide/kratky/05-growing-media.md) | Net pots, lids, light-proofing, and cleaning between crops |
| 06 | [`guide/kratky/06-crops.md`](guide/kratky/06-crops.md) | Per-crop guide for every tote, tray, and bag |
| 07 | [`guide/kratky/07-pests-and-disease.md`](guide/kratky/07-pests-and-disease.md) | Root rot, algae, mosquitoes, and leaf pests in a passive tote system |
| 08 | [`guide/kratky/08-system-maintenance.md`](guide/kratky/08-system-maintenance.md) | Daily, weekly, per-crop, and end-of-season routines for six totes |
| 09 | [`guide/kratky/09-troubleshooting.md`](guide/kratky/09-troubleshooting.md) | Symptom, cause, fix decision charts |
| 10 | [`guide/kratky/10-climate-management.md`](guide/kratky/10-climate-management.md) | Heat, wind, rain, and cold for six still totes at 38°N |
| 11 | [`guide/kratky/11-build-guide.md`](guide/kratky/11-build-guide.md) | Stand, lids, light-proofing, shade frame, and first fill, step by step |
| 12 | [`guide/kratky/12-budget-and-sourcing.md`](guide/kratky/12-budget-and-sourcing.md) | Bill of materials by tier, running costs, yields, payback, where to buy |
| 13 | [`guide/kratky/13-automation.md`](guide/kratky/13-automation.md) | Optional monitoring: alerts, a battery sensor node, and a dashboard |

[↑ Back to TOC](#table-of-contents)

---

## Cross-System Comparison Guides

> Running more than one system, or deciding between them? These guides compare the systems side-by-side on the topics where they differ most.

| # | File | What It Covers |
|---|------|----------------|
| 01 | [`guide/compare/01-nutrients.md`](guide/compare/01-nutrients.md) | EC management, media EC vs reservoir EC, salt accumulation, flush protocol, nutrient recipes, deficiency patterns |
| 02 | [`guide/compare/02-crops.md`](guide/compare/02-crops.md) | Which crops belong in which system, yield estimates, succession calendars, transplanting, crop-specific problems |
| 03 | [`guide/compare/03-automation.md`](guide/compare/03-automation.md) | Failure mode hierarchies, sensor priorities, drain confirmation vs flow confirmation, alert logic, two-system dashboard |
| 04 | [`guide/compare/04-cost.md`](guide/compare/04-cost.md) | Build costs by tier, running costs, yield value, payback periods, where each system saves, spend priorities |

[↑ Back to TOC](#table-of-contents)

---

## Quick-Start Paths

### NFT — new to hydroponics
1. **[NFT Guide 00 — System Overview](guide/nft/00-system-overview.md)** — inventory, build timeline, grow calendar
2. **[`zones.md`](zones.md)** — the yard, including the two NFT reservoirs
3. **[`guide/design-constants.md`](guide/design-constants.md)** — sizes and doses
4. **[NFT Guide 11 — Build](guide/nft/11-build-guide.md)** — construct the system
5. **[NFT Guide 01 — Basics](guide/nft/01-nft-basics.md)** — understand how NFT works
6. **[NFT Guide 02 — Nutrients](guide/nft/02-nutrient-solution.md)** — mix your first solution
7. **[NFT Guide 06 — Crops](guide/nft/06-crops.md)** — plant selection and care
8. **[NFT Guide 08 — Maintenance](guide/nft/08-system-maintenance.md)** — keep it running

### Ebb and Flow — want fruiting crops
1. **[Ebb and Flow Guide 00 — System Overview](guide/ebb-and-flow/00-system-overview.md)** — inventory, build timeline, grow calendar
2. **[`zones.md`](zones.md)** — the flood-table layout
3. **[Ebb and Flow Guide 01 — Basics](guide/ebb-and-flow/01-ebb-flow-basics.md)** — flood-drain and timer safety
4. **[Ebb and Flow Guide 05 — Media](guide/ebb-and-flow/05-growing-media.md)** — LECA preparation (do this before the first flood)
5. **[Ebb and Flow Guide 11 — Build](guide/ebb-and-flow/11-build-guide.md)** — construct the system
6. **[Ebb and Flow Guide 02 — Nutrients](guide/ebb-and-flow/02-nutrient-solution.md)** — mix and manage solution with media
7. **[Ebb and Flow Guide 06 — Crops](guide/ebb-and-flow/06-crops.md)** — tomatoes, cucumbers, zucchinis (courgettes), and the rest
8. **[Ebb and Flow Guide 08 — Maintenance](guide/ebb-and-flow/08-system-maintenance.md)** — flood-cycle checks and salt
9. **[Ebb and Flow Guide 13 — Automation](guide/ebb-and-flow/13-automation.md)** — required stuck-ON cutoff (smart-plug cut and/or float × 3 + relay)

### Dutch bucket — tall vining crops
1. **[Dutch Bucket Guide 00 — System Overview](guide/dutch-bucket/00-system-overview.md)** — inventory, build tiers, first-season plan
2. **[`zones.md`](zones.md)** — the bucket-row layout
3. **[Dutch Bucket Guide 01 — Basics](guide/dutch-bucket/01-dutch-bucket-basics.md)** — drip-to-drain and the timer-stuck-off risk
4. **[Dutch Bucket Guide 05 — Media](guide/dutch-bucket/05-growing-media.md)** — prepare the perlite before building
5. **[Dutch Bucket Guide 11 — Build](guide/dutch-bucket/11-build-guide.md)** — frame, rails, plumbing, safety wiring
6. **[Dutch Bucket Guide 13 — Automation](guide/dutch-bucket/13-automation.md)** — required float cutoff and missed-cycle alert
7. **[Dutch Bucket Guide 02 — Nutrients](guide/dutch-bucket/02-nutrient-solution.md)** — mix and check runoff
8. **[Dutch Bucket Guide 06 — Crops](guide/dutch-bucket/06-crops.md)** — tomatoes, cucumbers, peppers, eggplant (aubergine)
9. **[Dutch Bucket Guide 08 — Maintenance](guide/dutch-bucket/08-system-maintenance.md)** — keep it running

### Kratky — simplest, no power
1. **[Kratky Guide 00 — System Overview](guide/kratky/00-system-overview.md)** — inventory, build tiers, first-season plan
2. **[`zones.md`](zones.md)** — the tote layout
3. **[Kratky Guide 01 — Basics](guide/kratky/01-kratky-basics.md)** — the air gap and why nothing circulates
4. **[Kratky Guide 11 — Build](guide/kratky/11-build-guide.md)** — stand, lids, light-proofing, first fill
5. **[Kratky Guide 02 — Nutrients](guide/kratky/02-nutrient-solution.md)** — mix one fill and handle EC drift
6. **[Kratky Guide 06 — Crops](guide/kratky/06-crops.md)** — what to put in each tote
7. **[Kratky Guide 04 — Lighting](guide/kratky/04-lighting.md)** — full sun for plants, shade for totes
8. **[Kratky Guide 08 — Maintenance](guide/kratky/08-system-maintenance.md)** — the daily lift-and-look

After any path, read the [shared guides](#shared-guides) for propagation, season extension, and harvest safety.

[↑ Back to TOC](#table-of-contents)

---

*Last updated: 2026-12-19*

---

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
