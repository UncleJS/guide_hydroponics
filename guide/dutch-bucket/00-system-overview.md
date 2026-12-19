# Guide 00 — System Overview
## Dutch Bucket Rows for Vines, with Microgreens and Root Bags, at about 38°N

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [System Summary](#system-summary)
  - [Why Dutch Buckets](#why-dutch-buckets)
  - [The One Risk to Design Around](#the-one-risk-to-design-around)
- [Zone Design](#zone-design)
  - [Zone A — Dutch Bucket Rows](#zone-a--dutch-bucket-rows)
  - [Zone B — Microgreens Shelf](#zone-b--microgreens-shelf)
  - [Zone C — Root Vegetable Grow Bags](#zone-c--root-vegetable-grow-bags)
  - [Site Layout](#site-layout)
- [System Architecture Diagrams](#system-architecture-diagrams)
  - [Water Path](#water-path)
  - [Power and Safety Path](#power-and-safety-path)
- [Component Inventory](#component-inventory)
- [Build Tiers](#build-tiers)
- [Seasonal Grow Calendar](#seasonal-grow-calendar)
- [First-Season Week-by-Week Plan](#first-season-week-by-week-plan)
  - [Week 1 — Site and Frame](#week-1--site-and-frame)
  - [Week 2 — Rails, Buckets, and Plumbing](#week-2--rails-buckets-and-plumbing)
  - [Week 3 — Commissioning](#week-3--commissioning)
  - [Week 4 — Burn-In and Hardening Off](#week-4--burn-in-and-hardening-off)
  - [Weeks 5 to 7 — Planting Out](#weeks-5-to-7--planting-out)
  - [Weeks 8 to 12 — Training and the First Changes](#weeks-8-to-12--training-and-the-first-changes)
- [Daily and Weekly Checklist](#daily-and-weekly-checklist)
  - [Every Day](#every-day)
  - [Every Week](#every-week)
  - [Every Month](#every-month)
- [Success Criteria](#success-criteria)
- [Guide Index](#guide-index)

## System Summary

This set of guides describes one outdoor hydroponic station on a **13 ft × 10 ft (4.0 m × 3.0 m)** site at about **38°N** (Kansas City, St. Louis, Louisville, Richmond; USDA zones 6b–7a). The long axis runs east–west and faces south (SA: north). It has three zones:

| Zone | What it is | What it grows |
|------|------------|---------------|
| **A** | 12 Bato (Dutch) buckets in 2 rows of 6, recirculating drip into coarse perlite | Indeterminate tomato, cucumber, pepper, eggplant (aubergine) |
| **B** | Three-tier outdoor shelf, 6 trays | Microgreens on plain water |
| **C** | 6 fabric grow bags, hand-fertigated | Radish, beet (beetroot), carrot |

Zone B and Zone C are the same whichever Zone A you build. This set covers the **Dutch bucket** Zone A. The NFT and Ebb and Flow sets cover the other options. Every number here comes from [design constants](../design-constants.md#dutch-bucket-zone-a). If a guide and that file disagree, the file wins.

### Why Dutch Buckets

A Dutch bucket (often sold as a Bato bucket) is a squat plastic pot with a drain fitting in a recess at the back of its floor. You fill it with coarse perlite, drip nutrient solution onto the surface on a timer, and let what the plant does not hold drain out through a short **siphon elbow** into a pipe under the row. The pipe, called the **drain rail**, falls gently back to the reservoir. The pump sends the same solution round again.

It is the system built for **vines**:

- **One big plant per pot.** A tomato or cucumber gets its own 3 US gal (11 L) root zone. NFT channels cannot carry that root mass, and a single vine crowds an Ebb and Flow table.
- **Tall training.** Buckets sit in two straight rows under an overhead wire at **6½–7 ft (2.0–2.1 m)**. Each vine climbs its own twine. You can lower and lean the stem when it reaches the wire.
- **Forgiving of short power cuts.** Each bucket holds water two ways: the perlite stays moist between cycles, and the siphon elbow leaves about **1 in (25 mm)** of solution in the base as a reserve. On a hot afternoon, that store lasts about **6–12 hours**. A one-hour power cut costs you nothing.
- **Easy to replace one plant.** If a vine fails, you lift out one bucket. Its neighbors share the solution, but not its perlite.
- **Recirculating.** Nothing goes to waste. The runoff returns to the tank, so a 40 US gal (151 L) reservoir feeds 12 vines.

### The One Risk to Design Around

Dutch buckets fail in the opposite direction from Ebb and Flow.

| Fault | Ebb and Flow | Dutch bucket |
|-------|--------------|--------------|
| Timer stuck **ON** | Table stays flooded. Root rot in 2–4 hours. The main risk | Buckets keep draining. Low root risk. The danger is the **pump running dry** if the tank level falls |
| Timer stuck **OFF** | Moist LECA buffers 8–24 hours | Perlite plus reserve dries in **6–12 hours** on a 90–100°F (32–38°C) afternoon. **The main risk** |

So this system needs two safety devices, **both from Tier 1** (the cheapest build):

1. **A low-level float that cuts pump power** when the reservoir falls below its **20 US gal (76 L)** minimum. This is the dry-run cutoff.
2. **A missed-cycle alert** from a power-monitoring smart plug. If the plug sees no pump draw for **2 scheduled cycles**, it sends a phone alert.

The float protects the pump. The alert protects the plants. Neither one does the other's job. [Guide 13 — Automation](13-automation.md) has the wiring and settings.

---

[↑ Back to TOC](#table-of-contents)

## Zone Design

### Zone A — Dutch Bucket Rows

| Item | Value |
|------|-------|
| Buckets | 12 Bato buckets, about 3 US gal (11 L) each, in **2 rows of 6** |
| Bucket spacing | 16 in (41 cm) center to center along the row |
| Row spacing | 36 in (91 cm) center to center. Working aisle on the south side |
| Footprint | About 9 ft × 6 ft (2.7 m × 1.8 m), including the reservoir at the low (east) end |
| Media | Coarse perlite, about 3 US gal (11 L) per bucket. 36 US gal (136 L) for 12. Buy 40 US gal (151 L). Perlite/LECA 70/30 is the option |
| Siphon elbow | Keeps about 1 in (25 mm) of solution in each bucket base |
| Drain rail | 1½ in (40 mm) PVC under each row, falling 1:100 (about 1 in over 8 ft) back to the reservoir |
| Reservoir | 40 US gal (151 L), below the rails. Black body, white outside, shaded. Minimum 20 US gal (76 L), marked |
| Pump | 400 US gph (1,500 L/h) submersible, about 25 W (range 20–35 W), with a ½ in (13 mm) bypass valve back to the tank |
| Supply | ½ in (13 mm) main along each row, ¼ in (6 mm) spaghetti line to each dripper |
| Drippers | Two 2 US gph (8 L/h) pressure-compensating drippers per bucket, 24 in total |
| Timer | Digital, 1-minute steps, in a weatherproof box on a GFCI |
| Trellis | Overhead wire at 6½–7 ft (2.0–2.1 m), one per row, with twine and clips |
| Crops | Indeterminate tomato and cucumber, 1 vine per bucket. Pepper and eggplant (aubergine), up to 2 per bucket |

**Cycle schedule (starting point):**

| Season | Cycle |
|--------|-------|
| Spring and fall | 3–5 minutes every 60 minutes, from 1 hour after sunrise to 1 hour before sunset |
| Summer | 3–5 minutes every 30 minutes, 07:00 to 19:00. One night cycle is optional |
| Target | 10–20% of each cycle runs out to the rail |

You set the minutes by measuring runoff, not by guessing. [Guide 01 — Dutch Bucket Basics](01-dutch-bucket-basics.md) explains how.

**Default planting.** The north row (SA: south row) carries six indeterminate tomatoes. The south row (SA: north row) carries peppers and eggplant (aubergine). The tall vines then cast their shadow away from the shorter plants. The tank runs at **EC 2.5–3.0** for tomato with pepper or eggplant. [Guide 06 — Crops](06-crops.md#bucket-assignment-for-12-buckets) gives this plan and a tomato-and-cucumber alternative.

### Zone B — Microgreens Shelf

| Item | Value |
|------|-------|
| Shelf | 24 in × 20 in (61 cm × 51 cm), three tiers, about 48 in (122 cm) tall. Tier heights about 12, 28, and 44 in (30, 71, and 112 cm) |
| Trays | 6 trays of 10 in × 20 in (25 cm × 50 cm), two per tier |
| Media | Coco coir, 1–1¼ in (2.5–3 cm) deep |
| Water | Plain water, pH 5.8–6.2. Mist twice a day, bottom-water after blackout |
| Nutrients | None for standard crops. Sunflower and pea only may take EC 0.4–0.8 mS/cm if the grow runs long |
| Crops | Sunflower, pea, radish, broccoli, amaranth, wheatgrass. Sow a fresh tray every 3–5 days |

Zone B is an **outdoor** shelf in daylight. It does not share the Zone A tank.

### Zone C — Root Vegetable Grow Bags

| Bags | Size | Crop | Planning yield, one season |
|------|------|------|----------------------------|
| 2 | 5 US gal (19 L) | Radish | 15 lb (6.8 kg) |
| 1 | 5 US gal (19 L) | Beet (beetroot) | 8 lb (3.6 kg) |
| 3 | 10 US gal (38 L) | Carrot | 20 lb (9.1 kg) |

Media by volume: 60% coco, 30% perlite, 10% vermiculite. No garden soil. Hand-fertigated, with a **2.0 mS/cm EC ceiling** for every bag, beet (beetroot) included. Zone C total is about **43 lb (20 kg)** a season. The stage-by-stage feeding table is in [zones.md](../../zones.md#zone-c--root-vegetable-grow-bags).

### Site Layout

| Area | Size | Position |
|------|------|----------|
| Whole site | 13 ft × 10 ft (4.0 m × 3.0 m) | Long axis east–west |
| Wind-break gap | 12 in (30 cm) | Along the north edge (SA: south edge) |
| Zone A rows | 9 ft × 6 ft (2.7 m × 1.8 m) | West part of the site. Rows run east–west. Reservoir at the east (low) end of the rows |
| Zone B shelf | 24 in × 20 in (61 cm × 51 cm) | East end, beside the reservoir, north side (SA: south side), so it does not shade Zone C |
| Zone C bags | 4 ft × 2 ft (1.22 m × 0.61 m) | South-east corner (SA: north-east), in front of Zone B, open to the aisle |
| Working aisle | 24 in (61 cm) | South side (SA: north side), in front of every zone |
| Work bench (optional) | 32 in × 20 in (81 cm × 51 cm) | Near the reservoir for mixing |

```mermaid
flowchart TB
    subgraph N["North edge (SA: south edge)"]
        WB["Wind break, mesh or slats<br/>12 in (30 cm) gap"]
    end
    subgraph SITE["Site 13 ft x 10 ft (4.0 m x 3.0 m)"]
        direction LR
        subgraph ZA["Zone A, 9 ft x 6 ft, west part"]
            R1["North row: 6 buckets<br/>tall vines"]
            R2["South row: 6 buckets<br/>pepper, eggplant"]
        end
        RES["Reservoir 40 US gal<br/>east, low end of the rows"]
        subgraph EAST["East end"]
            ZB["Zone B shelf<br/>24 x 20 in, 3 tiers, north side"]
            ZC["Zone C bags<br/>2 rows of 3, south-east corner"]
        end
    end
    subgraph S["South side (SA: north side)"]
        AISLE["Working aisle 24 in (61 cm)"]
    end
    WB --> SITE
    SITE --> AISLE
    ZA --> RES
    RES --- EAST
```

Zone B and Zone C are never north of the vine rows: the rows and the 8½ ft (2.59 m) frame cast their shadows to the north (SA: south). See [Guide 04 — Zone B and Zone C Placement](04-lighting.md#zone-b-and-zone-c-placement).

> **Why the rows run east–west here.** On a 10 ft (3.0 m) deep site, two 8 ft rows only fit east–west. With tall vines on the north row and shorter plants on the south row, the south row's shadow stays short of the north row through summer. If your yard has a 9 ft (2.7 m) north–south strip, north–south rows are the textbook choice for tall vines. [Guide 04 — Lighting](04-lighting.md#row-orientation) works through both.

---

[↑ Back to TOC](#table-of-contents)

## System Architecture Diagrams

### Water Path

```mermaid
flowchart LR
    RES["Reservoir<br/>40 US gal (151 L)<br/>min 20 US gal (76 L)"] --> PUMP["Submersible pump<br/>400 US gph, about 25 W"]
    PUMP --> BYP["Bypass valve, 1/2 in<br/>sets line pressure"]
    BYP --> RES
    PUMP --> M1["1/2 in main, north row"]
    PUMP --> M2["1/2 in main, south row"]
    M1 --> D1["12 drippers, 2 US gph<br/>2 per bucket"]
    M2 --> D2["12 drippers, 2 US gph<br/>2 per bucket"]
    D1 --> B1["6 buckets, perlite<br/>1 in reserve"]
    D2 --> B2["6 buckets, perlite<br/>1 in reserve"]
    B1 --> E1["Siphon elbows"]
    B2 --> E2["Siphon elbows"]
    E1 --> RAIL1["Drain rail 1-1/2 in<br/>1:100 fall"]
    E2 --> RAIL2["Drain rail 1-1/2 in<br/>1:100 fall"]
    RAIL1 --> RES
    RAIL2 --> RES
```

The pump can move far more than the 24 drippers can take. Most of its flow goes straight back to the tank through the bypass. That return flow also stirs the tank.

### Power and Safety Path

```mermaid
flowchart LR
    GFCI["Outdoor GFCI 120 V<br/>(SA: 230 V, 30 mA earth-leakage)"] --> PLUG["Power-monitoring smart plug<br/>missed-cycle alert"]
    PLUG --> TIMER["Digital timer<br/>1-minute steps"]
    TIMER --> FLOAT["Low-level float switch<br/>opens below 20 US gal"]
    FLOAT --> PUMP["Pump"]
    PLUG -. "no draw for 2 cycles" .-> PHONE["Phone alert"]
```

The smart plug has to stay powered all day so it can notice that a cycle **did not** happen. A float that has cut the pump also shows up as a missed cycle, so one alert covers both faults. [Guide 13 — Automation](13-automation.md) gives the exact wiring order and alert settings. Everything sits in a weatherproof box.

---

[↑ Back to TOC](#table-of-contents)

## Component Inventory

Quantities for the full station. Prices and sources are in [Guide 12 — Budget and Sourcing](12-budget-and-sourcing.md).

| Component | Qty | Notes |
|-----------|-----|-------|
| Bato (Dutch) bucket, about 3 US gal (11 L), with siphon elbow | 12 | Check that each one comes with its elbow |
| Coarse perlite | 40 US gal (151 L) at least | 36 US gal (136 L) fills 12 buckets. The rest covers settling. In bags, one 4 cu ft plus one 2 cu ft is about 45 US gal (170 L) |
| LECA (optional) | about 11 US gal (42 L) | Only for the 70/30 perlite/LECA mix |
| 1½ in (40 mm) PVC pipe, drain rail | 2 × about 8 ft (2.4 m) | One per row, holes at 16 in (41 cm) centers |
| End caps for the rails | 2 | High (west) end |
| Reservoir, 40 US gal (151 L), black body | 1 | White outside or wrapped, with a lid |
| Submersible pump, 400 US gph (1,500 L/h), about 25 W | 1 | With an intake screen |
| ½ in (13 mm) ball valve, bypass | 1 | Returns flow to the tank |
| ½ in (13 mm) poly main | about 20 ft (6 m) | Two row mains plus the riser |
| ¼ in (6 mm) spaghetti line | about 30 ft (9 m) | 24 short runs |
| 2 US gph (8 L/h) pressure-compensating drippers with stakes | 24, plus 4 spares | Two per bucket |
| Digital timer, 1-minute steps | 1 | Weatherproof box, on a GFCI |
| Low-level float switch | 1 | Cuts pump power below 20 US gal (76 L). Required from Tier 1 |
| Power-monitoring smart plug | 1 | Missed-cycle alert. Required from Tier 1 |
| Weatherproof electrical box | 1 | Holds timer, plug, and float connection |
| Combined trellis and shade frame | 1 | Six 4×4 posts 8½ ft (2.59 m) above grade, crossbars and row wires at 7 ft (2.13 m), timber top frame. Every tier. See [Guide 11](11-build-guide.md#trellis-and-shade-frame) |
| Twine and vine clips | 12 lengths, about 50 clips | One twine per vine |
| pH meter, EC meter (with ATC) | 1 each | Or one combination meter |
| pH 7.0 and 4.0 buffer, EC calibration solution | 1 each | Weekly pH check, monthly EC calibration |
| Masterblend 4-18-38, calcium nitrate, Epsom salt | 1 set | Or GH Flora Series |
| pH Down (phosphoric acid), pH Up | 1 each | Latched box |
| Digital scale, 0.1 g | 1 | For the dry salts |
| Measuring jug, 1 qt (1 L), and two cups | 1 set | Runoff and dripper tests |
| Gloves, eye protection, dust mask | 1 set | Salts, acid, perlite dust |
| Shade cloth, 40% | 1 | About 10 × 12 ft (3.0 × 3.7 m), on the top of the combined frame |
| Zone B shelf and 6 trays | 1 set | See Zone B |
| Zone C grow bags | 2 × 5 US gal, 1 × 5 US gal, 3 × 10 US gal | See Zone C |

---

[↑ Back to TOC](#table-of-contents)

## Build Tiers

Three build tiers share the same rows, buckets, plumbing, and combined trellis and shade frame. They differ in monitoring and convenience, not in the plant's root zone. Costs are in [Guide 12 — Budget and Sourcing](12-budget-and-sourcing.md). The automation steps are in [Guide 13 — Automation](13-automation.md).

| Feature | Tier 1 — Lean | Tier 2 — Standard | Tier 3 — Optimized |
|---------|---------------|-------------------|--------------------|
| Timer | Digital, 1-minute steps, weatherproof box | Same | Same, or the Guide 13 relay option, where an ESP32 runs the schedule through a listed relay outlet that replaces the timer |
| Dry-run cutoff (low-level float) | **Required** | **Required** | **Required** |
| Missed-cycle alert (smart plug) | **Required** | **Required** | **Required** |
| Filtering | Pump intake screen | Plus an in-line screen filter after the pump | Same as Tier 2 |
| Meters | Pen pH and pen EC, both with ATC | Combination pH/EC meter with ATC | Plus continuous EC, pH, and solution temperature readout |
| Reservoir heat | White paint or reflective wrap, shade | Plus insulation | Plus logging of solution temperature |
| Trellis and shade frame | Combined frame, posts at 8½ ft (2.59 m), set in tamped gravel | Same frame, posts set in concrete | Same as Tier 2 |
| Shade | 40% cloth on the frame top | Same | Same |
| Media | Coarse perlite | Coarse perlite or 70/30 perlite/LECA | Same |
| Nutrients | Masterblend trio | Masterblend or GH Flora | Same |

**The safety devices are not upgrades.** A Tier 1 build without the float cutoff and the missed-cycle alert is not a finished Tier 1 build.

**Planning totals** from Guide 12: Zone A alone $1,018 (R18,324), $1,333 (R23,994), and $1,768 (R31,824). The full station with Zone B and Zone C $1,150 (R20,700), $1,529 (R27,522), and $2,042 (R36,756), for Tier 1, 2, and 3. The optional fall cover is extra.

---

[↑ Back to TOC](#table-of-contents)

## Seasonal Grow Calendar

Planning dates for 38°N: last spring frost about **April 15 (SA: October 15)**, first fall frost about **October 20 (SA: April 20)**. Growing season mid-April to mid-October (SA: mid-October to mid-April). Summer highs run **90–100°F (32–38°C)** in June–August (SA: December–February).

Seed-start dates and transplant steps are in [Shared Guide 01 — Propagation](../shared/01-propagation.md#seed-start-calendar). Covers, early starts, and shutdown are in [Shared Guide 02 — Season Extension](../shared/02-season-extension.md).

| Month | Zone A (Dutch buckets) | Zone B | Zone C |
|-------|------------------------|--------|--------|
| **January (SA: July)** | Order seed, perlite, drippers. Check that the timer, float, and smart plug still work | — | — |
| **February (SA: August)** | Calibrate meters. Plan bucket assignment. Late February: sow peppers indoors | — | — |
| **March (SA: September)** | Early March: sow eggplant (aubergine). Mid-March: sow tomatoes. Pot up to 3–4 in (8–10 cm) blocks at 2–3 weeks | — | — |
| **April (SA: October)** | Build and commission the rows (weeks 1–4 below). Late April: sow cucumbers straight into blocks. Harden off | Start trays after mid-April | Sow radish, beet (beetroot), carrot after April 15 |
| **May (SA: November)** | Early–mid May: tomatoes out. Mid-May: peppers out, nights above 50°F (10°C). Mid–late May: eggplant (aubergine) and cucumbers. Spring cycle schedule | Sow a tray every 3–5 days | Thin carrots and beets. First radish harvest |
| **June (SA: December)** | Switch to the summer cycle when highs hold above 85°F (29°C). Shade cloth on. Sucker tomatoes twice a week. Root suckers for a second wave mid-June to early July | Trays under 40% shade | Resow radish every 2–3 weeks |
| **July (SA: January)** | Full change every 7–10 days. First tomatoes. Late July: plant rooted suckers into any bucket a spent cucumber leaves | Continue | Carrot and beet harvest begins |
| **August (SA: February)** | Peak harvest and peak heat. Daily top-up of 6–10 US gal (23–38 L). Lower and lean vines at the wire | Continue | Resow carrots and radish for fall |
| **September (SA: March)** | Back to the spring and fall cycle as highs fall. Shade cloth off. Third week: top the vines and pull new flowers | Continue | Fall radish, beet (beetroot) |
| **October (SA: April)** | Pick everything before the first frost. Shut down: drain, clean, store. Bleach-safe perlite cleanup | Last trays | Final harvest |
| **November (SA: May)** | Clean and store drippers, timer, float, and plug indoors. Perlite stored dry | — | Empty and store bags |
| **December (SA: June)** | Review the season log. Order replacement parts | — | — |

---

[↑ Back to TOC](#table-of-contents)

## First-Season Week-by-Week Plan

This plan builds the station in April (SA: October) and plants in May (SA: November). Seedlings are already growing indoors from the February and March sowings. Full build steps are in [Guide 11 — Build Guide](11-build-guide.md).

```mermaid
gantt
    title First season, 38 degrees N
    dateFormat YYYY-MM-DD
    axisFormat %Y-%m-%d
    section Build
    Site and frame               :a1, 2027-04-01, 7d
    Rails, buckets, plumbing     :a2, after a1, 7d
    Commissioning tests          :a3, after a2, 7d
    Burn-in, hardening off       :a4, after a3, 9d
    section Planting
    Tomatoes out                 :b1, 2027-05-01, 10d
    Peppers out                  :b2, 2027-05-11, 10d
    Eggplant and cucumbers out   :b3, 2027-05-21, 11d
    section Running
    Training, first full changes :c1, 2027-06-01, 35d
```

### Week 1 — Site and Frame

April 1–7 (SA: October 1–7).

- [ ] Mark out the 13 ft × 10 ft (4.0 m × 3.0 m) site. Long axis east–west.
- [ ] Mark the 9 ft × 6 ft (2.7 m × 1.8 m) Zone A area at the west end, with the reservoir at its east end and Zone B and Zone C east of that, the 24 in (61 cm) aisle along the south edge, and the 12 in (30 cm) wind-break gap along the north edge.
- [ ] Level the ground under the rows. Gravel or pavers stop the rail supports from sinking.
- [ ] Set the six posts of the combined trellis and shade frame, 8½ ft (2.59 m) above grade. This is the same frame at every tier.
- [ ] Fit the crossbars and run one wire per row at 7 ft (2.13 m). Add the top frame. The cloth goes on later.
- [ ] Put up the wind mesh on the north and east edges.
- [ ] Confirm the outdoor GFCI receptacle (SA: 30 mA earth-leakage) is within reach of the reservoir.

### Week 2 — Rails, Buckets, and Plumbing

April 8–14 (SA: October 8–14).

- [ ] Drill the two 1½ in (40 mm) rails for the bucket drains at 16 in (41 cm) centers. Cap the high (west) ends.
- [ ] Support the rails so they fall **1:100** toward the reservoir, about 1 in over 8 ft. Check with a level and a 1 in block on the low end.
- [ ] Set the reservoir at the east end, below the rail outlets. Mark the **20 US gal (76 L)** minimum line inside.
- [ ] Place the pump, the ½ in (13 mm) bypass valve, and the riser to the two row mains.
- [ ] Run the ½ in mains along each row. Punch in 24 spaghetti lines, two per bucket position. Leave drippers off for now.
- [ ] Seat the buckets on the rails. Fit each siphon elbow. Do not add perlite yet.

### Week 3 — Commissioning

April 15–21 (SA: October 15–21). Plain water only. No plants.

- [ ] **Leak test.** Fill the tank with about 40 US gal (151 L) of water. Run the pump for 10 minutes with the bypass fully open, then half closed. Fix every drip.
- [ ] **Flush the lines.** With the dripper ends open, run 2 minutes to blow out drilling chips. Then fit all 24 drippers.
- [ ] **Set the bypass.** Close the bypass slowly until the farthest dripper on each row runs as strongly as the nearest. Mark the handle position.
- [ ] **Check every dripper.** Catch each dripper in a cup for exactly 1 minute. At its full rating, a 2 US gph dripper gives about 4.3 fl oz (126 ml) a minute. Write down all 24 readings. Clean or replace any that run more than 15% below the row average. [Guide 01](01-dutch-bucket-basics.md#how-to-measure-runoff) explains why the real number is often lower than the label.
- [ ] **Rinse and fill the perlite** (dust mask on, perlite wet before you pour it). See [Guide 05 — Growing Media](05-growing-media.md#rinsing-and-pre-wetting).
- [ ] **Measure runoff %.** Run a cycle, catch one bucket's elbow outflow, and compare it with what its two drippers delivered. Target 10–20%. Adjust minutes. See [Guide 01](01-dutch-bucket-basics.md#runoff-percentage).
- [ ] **Watch the rails.** Water should run to the tank and stop. No standing water in any rail section.
- [ ] **Test the low-level float cutoff.** With the pump running, push the float down (or lower the water below the 20 US gal line). The pump must stop. Let it rise. The pump must restart only when the timer calls for it.
- [ ] **Test the missed-cycle alert.** Switch the timer off, or let the float hold the pump off, for 2 scheduled cycles. The phone alert must arrive. Restore the timer.

Do not plant until both safety tests pass. A Dutch bucket's main failure is silent: the pump does not run, and nothing looks wrong until the vines wilt.

### Week 4 — Burn-In and Hardening Off

April 22–30 (SA: October 22–30).

- [ ] Run the spring schedule on plain water for at least 3 days. Check the tank level each morning. It should only fall by evaporation.
- [ ] Mix the first nutrient tank at the seedling-to-vegetative EC. See [Guide 02 — Nutrient Solution](02-nutrient-solution.md#first-fill-and-transplant-ec).
- [ ] Calibrate the pH meter (two-point) and the EC meter.
- [ ] Harden off seedlings for 7–10 days. See [Shared Guide 01 — Hardening off](../shared/01-propagation.md#hardening-off).
- [ ] Sow cucumbers straight into blocks if not done yet.

### Weeks 5 to 7 — Planting Out

May 1–31 (SA: November 1–30).

- [ ] **Early–mid May:** tomatoes into the north row, one per bucket.
- [ ] **Mid-May:** peppers into the south row once nights stay above 50°F (10°C).
- [ ] **Mid–late May:** eggplant (aubergine) and cucumbers.
- [ ] For each transplant: set the block pressed ½–1 in (13–25 mm) into the perlite, both drippers onto the block for 7–10 days, then move them 2–3 in (5–8 cm) from the stem. Clip the stem to its twine the same day. Steps: [Shared Guide 01 — Dutch bucket](../shared/01-propagation.md#dutch-bucket).
- [ ] Measure runoff again after a week. Young plants use little, so runoff runs high. That is normal.

### Weeks 8 to 12 — Training and the First Changes

June (SA: December).

- [ ] Sucker tomatoes and train cucumbers twice a week. See [Guide 06 — Crops](06-crops.md).
- [ ] Raise the tank EC toward the crop-combination target as flowers set.
- [ ] Switch to the summer cycle when highs hold above 85°F (29°C). Put up the shade cloth.
- [ ] First full tank change at 10–14 days, then every 7–10 days once summer heat arrives.
- [ ] Start weekly runoff EC checks. See [Guide 02](02-nutrient-solution.md#runoff-ec-monitoring).

---

[↑ Back to TOC](#table-of-contents)

## Daily and Weekly Checklist

### Every Day

**Morning (before 09:00):**

- [ ] Look at the reservoir level against the marked line. Read EC and pH.
- [ ] Top up by the meter: EC at or above target, plain pH-adjusted water. EC below target, nutrient stock, then recheck. Summer use is about 6–10 US gal (23–38 L) a day.
- [ ] Confirm a cycle has run: watch or listen for flow from both rail outlets into the tank.
- [ ] Walk both rows. The perlite next to each dripper should be dark and wet.
- [ ] Check the phone app: any missed-cycle alert overnight?

**Afternoon on hot days (around 15:00):**

- [ ] Look for wilting. A vine that wilts while its neighbors stand has a dripper problem. Check its drippers first.
- [ ] Feel the reservoir. Read solution temperature if you can. Act above 77°F (25°C).

### Every Week

- [ ] pH meter check in pH 7.0 buffer. Recalibrate if it is off by more than 0.1.
- [ ] **Runoff % on two buckets** (one per row). Adjust cycle minutes if outside 10–20%.
- [ ] **Runoff EC** from both rail outlets against tank EC. More than 0.5 above the tank means leach. See [Guide 02](02-nutrient-solution.md#runoff-ec-monitoring).
- [ ] Catch-cup check on four drippers, rotating so all 24 get checked in a month.
- [ ] Rinse the pump intake screen.
- [ ] Sucker and train vines. Lower and lean tomatoes at the wire.
- [ ] Full tank change when due: 7–10 days summer, 10–14 days spring and fall.
- [ ] Check every bucket's elbow outlet for roots or perlite.
- [ ] Sow a Zone B tray every 3–5 days. Fertigate Zone C by its stage table.

### Every Month

- [ ] Two-point pH calibration and EC calibration.
- [ ] Test the float cutoff and the missed-cycle alert again.
- [ ] Inspect the rail fall with a level. Supports settle.
- [ ] Clean the in-line filter (Tier 2 and up).

---

[↑ Back to TOC](#table-of-contents)

## Success Criteria

At the end of the first season, the station is working if:

| Measure | Target |
|---------|--------|
| Missed cycles that went unnoticed | None. Every stop raised an alert |
| Pump dry-run events | None. The float cut power every time the tank fell |
| Dripper spread | All 24 within 15% of the row average at the monthly check |
| Runoff | 10–20% on the test buckets after adjustment |
| Runoff EC | Within 0.5 mS/cm of the tank most weeks |
| Tank pH | 5.8–6.2 most days, never outside 5.5–6.5 for more than a day |
| Solution temperature | Under 77°F (25°C) most afternoons |
| Tomato yield | 10–15 lb (4.5–6.8 kg) per vine |
| Zone C yield | About 43 lb (20 kg) |
| Blossom-end rot | Under 5% of tomato fruit after the first trusses |

---

[↑ Back to TOC](#table-of-contents)

## Guide Index

| Guide | Covers |
|-------|--------|
| [00 — System Overview](00-system-overview.md) | This page |
| [01 — Dutch Bucket Basics](01-dutch-bucket-basics.md) | Drip-to-drain, siphon elbow, rail fall, runoff, cycle timing, failure modes |
| [02 — Nutrient Solution](02-nutrient-solution.md) | Masterblend and GH Flora, tank EC by crop combination, runoff EC, changes |
| [03 — Water Quality](03-water-quality.md) | Source water, chlorine, pH handling, bleach safety, dripper clogging, meters |
| [04 — Lighting](04-lighting.md) | Sun, row orientation, shadows, shade frame |
| [05 — Growing Media](05-growing-media.md) | Perlite, perlite/LECA, coco caveats, reuse, Zone B and C media |
| [06 — Crops](06-crops.md) | Tomato, cucumber, pepper, eggplant, bucket plan, pollination, Zone B and C |
| [07 — Pests and Disease](07-pests-and-disease.md) | Pests, root disease, foliar disease |
| [08 — System Maintenance](08-system-maintenance.md) | Routine care, cleaning, end of season |
| [09 — Troubleshooting](09-troubleshooting.md) | Symptoms and fixes |
| [10 — Climate Management](10-climate-management.md) | Heat, wind, cold, rain |
| [11 — Build Guide](11-build-guide.md) | Step-by-step build |
| [12 — Budget and Sourcing](12-budget-and-sourcing.md) | Tier costs and suppliers |
| [13 — Automation](13-automation.md) | Float cutoff, missed-cycle alert, monitoring |
| [Shared 01 — Propagation](../shared/01-propagation.md) | Seeds, blocks, transplanting |
| [Shared 02 — Season Extension](../shared/02-season-extension.md) | Covers, shutdown, winter |
| [Shared 03 — Harvest and Food Safety](../shared/03-harvest-and-food-safety.md) | Picking, washing, storage |
| [Design constants](../design-constants.md) | Every number used here |
| [zones.md](../../zones.md) | Site and zone layout for every Zone A |

---

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 01 — Dutch Bucket Basics](01-dutch-bucket-basics.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
