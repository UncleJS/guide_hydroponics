# Comparison Guide 01 — Nutrient Management: NFT vs Ebb & Flow vs Dutch Bucket vs Kratky
## How the four systems handle feeding, EC, pH, salt, and solution changes differently

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)


---

## Table of Contents

- [Introduction](#introduction)
- [1. How Each System Delivers Nutrients](#1-how-each-system-delivers-nutrients)
  - [NFT: Thin Continuous Film](#nft-thin-continuous-film)
  - [Ebb & Flow: Flood-Drain Cycles](#ebb--flow-flood-drain-cycles)
  - [Dutch Bucket: Timed Drip Through Perlite](#dutch-bucket-timed-drip-through-perlite)
  - [Kratky: Still Solution, One Fill](#kratky-still-solution-one-fill)
- [2. EC Management](#2-ec-management)
  - [Target Ranges Side-by-Side](#target-ranges-side-by-side)
  - [Shared-Tank EC by Crop Combination (E&F and Dutch Bucket)](#shared-tank-ec-by-crop-combination-ef-and-dutch-bucket)
  - [Runoff EC Checks (Dutch Bucket Only)](#runoff-ec-checks-dutch-bucket-only)
  - [Fill EC and Drift (Kratky Only)](#fill-ec-and-drift-kratky-only)
  - [The Media EC Problem (E&F Only)](#the-media-ec-problem-ef-only)
  - [How to Test Correctly in Each System](#how-to-test-correctly-in-each-system)
- [3. pH Management](#3-ph-management)
  - [Drift Patterns and Causes](#drift-patterns-and-causes)
  - [Buffering Behavior](#buffering-behavior)
  - [Correction Frequency](#correction-frequency)
- [4. Salt Accumulation](#4-salt-accumulation)
  - [Why E&F Accumulates Salts Faster](#why-ef-accumulates-salts-faster)
  - [The Monthly Media Flush Protocol (E&F)](#the-monthly-media-flush-protocol-ef)
  - [NFT: No Media, No Flush](#nft-no-media-no-flush)
  - [Dutch Bucket: Runoff Leach, Not a Media Flush](#dutch-bucket-runoff-leach-not-a-media-flush)
  - [Kratky: Drift, Not Accumulation](#kratky-drift-not-accumulation)
- [5. Nutrient Solution Changes](#5-nutrient-solution-changes)
  - [Reservoir Volume and Change Frequency](#reservoir-volume-and-change-frequency)
  - [Top-Up vs Full Change](#top-up-vs-full-change)
  - [Kratky: Half-EC Top-Ups and When to Start Over](#kratky-half-ec-top-ups-and-when-to-start-over)
  - [Disposing of Old Solution](#disposing-of-old-solution)
- [6. Nutrient Recipes: Are They Interchangeable?](#6-nutrient-recipes-are-they-interchangeable)
  - [PPE and Storage](#ppe-and-storage)
  - [Masterblend in All Four Systems](#masterblend-in-all-four-systems)
  - [Calcium and Magnesium Needs](#calcium-and-magnesium-needs)
  - [Adjusting for Fruiting Crops (E&F)](#adjusting-for-fruiting-crops-ef)
- [7. Deficiency and Toxicity Patterns](#7-deficiency-and-toxicity-patterns)
  - [Common NFT Deficiency Patterns](#common-nft-deficiency-patterns)
  - [Common E&F Deficiency Patterns](#common-ef-deficiency-patterns)
  - [Common Dutch Bucket and Kratky Patterns](#common-dutch-bucket-and-kratky-patterns)
  - [Why the Same Symptom Can Mean Different Things](#why-the-same-symptom-can-mean-different-things)
- [8. Monitoring Regimen Comparison](#8-monitoring-regimen-comparison)
- [9. Quick-Reference Decision Table](#9-quick-reference-decision-table)

---


[↑ Back to TOC](#table-of-contents)

## Introduction

All four systems use the same nutrient chemistry — the 17 essential elements dissolved in water, mixed from the same Masterblend trio — but they interact with those nutrients in fundamentally different ways:

| System | Where the roots are | What you manage |
|---|---|---|
| **NFT** | In a thin, flowing film; no media | Two tanks at two ECs: greens 20 US gal (76 L) and CH4 fruiting 10 US gal (38 L) |
| **Ebb and Flow** | In LECA that floods and drains | One 45 US gal (170 L) tank at one EC, plus the media EC in the LECA |
| **Dutch bucket** | In perlite, fed by timed drip; 10–20% runs back as runoff | One 40 US gal (151 L) tank at one EC for 12 vines, plus the runoff EC gap |
| **Kratky** | Hanging into still solution, with air roots above it | One fill per tote, EC drift as the level falls, half-EC top-ups. No scheduled change |

This guide compares how you manage nutrients in practice across the four systems: what you measure, how often, what drifts, what accumulates, and where the failure modes differ.

> **Which system?** For a guided answer, use the decision tool at [site/index.html](../../site/index.html). This file compares nutrient management only.


---


[↑ Back to TOC](#table-of-contents)

## 1. How Each System Delivers Nutrients

### NFT: Thin Continuous Film

Both NFT pumps run 24 hours a day. There is no overnight off-cycle. A film about 1/16–1/8 in (2–3 mm) deep flows along the bottom of each channel. Roots hang through the film, and the rest of the root mass hangs in moist air, which is where most of the oxygen uptake happens. If a pump stops in warm weather, roots dry in 15–30 minutes.

This design uses two NFT reservoirs. The greens tank (20 US gal / 76 L) feeds CH1–CH3 at EC 0.8–1.8 mS/cm. The fruiting tank (10 US gal / 38 L) feeds CH4 only, so tomato and pepper EC targets never land on the lettuce.

Key delivery characteristics:
- **Contact is constant** — roots touch solution at all times
- **Solution moves fast** — 0.26–0.53 US gpm (1–2 L/min) per channel
- **No media reservoir** — net pots hold a little clay pebble, but the root zone is not a flood bed. What the plant gets is what is in its reservoir
- **Root zone EC = that loop’s reservoir EC** — greens and fruiting are measured separately

Because there is no lag between reservoir and root zone, NFT responds quickly to nutrient changes — both beneficial corrections and mistakes.

```mermaid
graph LR
  A[Reservoir<br/>EC / pH set here] -->|pump| B[Channel inlet<br/>thin film]
  B -->|gravity flow| C[Root zone<br/>EC ≈ reservoir]
  C -->|drain| D[Return pipe<br/>back to reservoir]
```

### Ebb & Flow: Flood-Drain Cycles

In Ebb and Flow, the pump floods each 4 ft × 2 ft (1.22 m × 0.61 m) table until the overflow standpipe stops the water about 3/4 in (2 cm) below the top of the LECA. The flood holds 15–30 minutes, then the pump stops and the table drains by gravity. Vegetative crops get 3 floods a day. Fruiting crops get 4. Four is the ceiling. A fifth flood keeps the root zone too wet.

Each table holds 25 US gal (95 L) of LECA at a 5 in (13 cm) depth. After drain-back, that LECA still holds enough moisture for 8–24 hours. It is not a 20–25 L bed, and the flood is not a 3–5 cm deep pool on top of the media.

Key delivery characteristics:
- **Contact is intermittent** — roots get a full soak only during the flood
- **Media acts as a sponge** — as water leaves between floods, salts left in the LECA become more concentrated
- **Media EC is not reservoir EC** — that is the central Ebb and Flow measurement problem (Section 2)

```mermaid
graph TD
  A[Reservoir<br/>EC / pH set here] -->|pump ON| B[Flood table<br/>stops 0.75 in below LECA surface]
  B -->|roots in flood| C[Root zone<br/>absorbs nutrients]
  B -->|pump OFF| D[Drain back<br/>gravity to reservoir]
  D --> A
  C -->|between floods| E[LECA retains<br/>moisture + salts]
  E -->|next flood dilutes<br/>or compounds salts| C
```

### Dutch Bucket: Timed Drip Through Perlite

A digital timer runs the pump for 3–5 minutes every 30 minutes in summer (07:00–19:00) and every 60 minutes in spring and fall. Two drippers per bucket feed coarse perlite. Each bucket keeps about 1 in (25 mm) of solution in the base, and the rest drains out of the siphon elbow to the rail and back to the 40 US gal (151 L) tank. Aim for 10–20% of each cycle to run out as runoff.

Key delivery characteristics:
- **One tank, 12 vines** — all buckets share one EC, picked from what is planted together
- **The plants drink hard** — 6–10 US gal (23–38 L) a day in summer, 15–25% of the tank
- **Runoff is the root-zone window** — runoff EC minus tank EC shows salt building in the perlite. Never push a probe into the perlite

See [Dutch Guide 02](../dutch-bucket/02-nutrient-solution.md#ec-in-a-shared-tank).

### Kratky: Still Solution, One Fill

Kratky has no pump and no timer. Each tote gets **one fill** at the start of a crop. The plant drinks the solution down, and air roots grow in the widening gap under the lid. Greens totes fill to about 9–11 US gal (34–42 L); fruiting totes to about 15–18 US gal (57–68 L).

Key delivery characteristics:
- **No circulation and no scheduled change** — a bad mix cannot be fixed by changing the tank next week
- **EC drifts up** as the level falls, because the plant takes water faster than salts
- **Corrections come through top-ups**, never by refilling to the first-fill line once air roots have formed

See [Kratky Guide 02](../kratky/02-nutrient-solution.md#1-how-kratky-feeding-differs).


---


[↑ Back to TOC](#table-of-contents)

## 2. EC Management

### Target Ranges Side-by-Side

All values are mS/cm.

| Stage | NFT greens tank | NFT CH4 fruiting tank | Ebb and Flow tank | Dutch bucket tank | Kratky fill |
|---|---|---|---|---|---|
| Seedling / transplant | 0.8–1.2 | 1.0–1.4 | 0.8–1.2 | 1.4–1.6 first fill, held 7–10 days | One fill at the crop EC |
| Vegetative leafy | 1.0–1.6 | — | All-leafy tank 1.2–1.8 | Not grown | Lettuce 1.0–1.2; spinach, pak choi, cilantro, parsley, chives 1.2–1.4; kale, basil 1.4–1.6; mint 1.2–1.6 |
| Tomato or pepper fruiting | Do not use this tank | Tomato 2.5–3.5; pepper 2.0–3.0 | One tank EC by [combination](#shared-tank-ec-by-crop-combination-ef-and-dutch-bucket): tomato with pepper/eggplant 2.5–3.0 | Same combination table: tomato with pepper/eggplant 2.5–3.0; ceiling 3.0 | Cherry tomato 2.0–2.5 (2.2 default); pepper 2.0–2.2 |
| Lettuce ceiling | 1.8 | Not in this tank | 1.8; leafy on Table 3 only when the tank is at or below 2.0 | Not grown | 1.0–1.2 at fill |

CH4 has its own 10 US gal (38 L) reservoir. Do not average a tomato target and a lettuce target into one NFT number. **Tomato 2.5–3.5 is the NFT CH4 range only.** It is not an Ebb and Flow or Dutch bucket tank target, and Kratky fills lower because nothing dilutes a tote between fills.

### Shared-Tank EC by Crop Combination (E&F and Dutch Bucket)

One reservoir feeds all three Ebb and Flow tables, or all 12 Dutch buckets, so the tank runs **one** EC. Pick it from what is planted together. Per-crop ranges in the crop guides are for choosing a combination, not for running each table or bucket at its own EC.

| Planted together | Tank EC (mS/cm) | Ebb and Flow | Dutch bucket |
|---|---|---|---|
| Tomato with pepper and/or eggplant (aubergine) | 2.5–3.0 | Yes | Yes (Plan A) |
| Tomato only | 2.5–3.0; 3.0 is the ceiling | Yes | Yes, for example a second wave |
| Pepper and/or eggplant, no tomato | 2.0–2.5 | Yes | Yes (Plan C) |
| Cucumber and/or zucchini (courgette) | 2.0–2.4 | Yes | Yes (Plan C, cucumbers only) |
| Tomato with cucumber or zucchini | 2.2–2.5, a compromise | Yes | Yes (Plan B) |
| Cucumber with pepper or eggplant | Avoid in one tank | Avoid | Avoid |
| Leafy crops with any fruiting crop | Only when the tank is at or below 2.0; lettuce at or below 1.8 | Table 3 only | Not grown: leafy crops are not part of this Zone A |
| All leafy (lettuce, herbs, pak choi) | 1.2–1.8 | Yes | Not grown |

Dutch bucket EC is raised from 1.4–1.6 in steps of about 0.2 every few days, and stops at the combination cap. In a heat wave, run the low end. See [design constants](../design-constants.md#tank-ec-by-crop-combination) and [Dutch Guide 02](../dutch-bucket/02-nutrient-solution.md#tank-ec-by-crop-combination).

Media EC in Ebb and Flow runs higher than the reservoir. Flush when the gap exceeds **0.5 mS/cm**. Treat **+1.0 mS/cm** as urgent. A gap of 0.5–1.0 is not “fine.” Keep media EC from climbing past about 3.0 mS/cm in vegetative growth or 3.5 mS/cm in fruiting, where lockout starts.

NFT needs one reading per reservoir (two reservoirs). Ebb and Flow needs the reservoir reading and a media reading. The Dutch bucket needs the tank reading and a runoff reading. Kratky needs one weekly reading per tote, after a gentle stir.

### Runoff EC Checks (Dutch Bucket Only)

The Dutch bucket equivalent of the E&F media EC check is the **runoff gap**: runoff EC minus tank EC, both read in a cup with the same meter, from the same cycle. Take a row sample weekly at the end of a midday cycle.

| Gap (runoff − tank) | Meaning | Action |
|---|---|---|
| Within ±0.3 | Normal | No action |
| +0.3 to +0.5 | Salts starting to build | Watch. Recheck in 3 days |
| More than +0.5 | Salts building in the perlite | Leach: 2–3 extra 5-minute cycles by hand, about 15 minutes apart, in the morning |
| +1.0 or more | Root zone much saltier than the tank | Change the tank the same day, then leach |
| More than −0.5 (runoff weaker) | Plants taking salts faster than water | Raise the tank EC toward the cap, in 0.2 steps |

See [Dutch Guide 02 — Reading the Gap](../dutch-bucket/02-nutrient-solution.md#reading-the-gap).

### Fill EC and Drift (Kratky Only)

A Kratky tote is not corrected toward a target every day. It is filled once, then EC climbs as the level falls. Planning figures near the one-third line:

| Tote | Fill EC | EC near one-third, warm weather | EC near one-third, cool weather |
|---|---|---|---|
| Lettuce | 1.0–1.2 | 1.4–1.8 | 1.1–1.4 |
| Kale, basil | 1.4–1.6 | 1.8–2.2 | 1.5–1.8 |
| Tomato | 2.0–2.5 | 2.8–3.3 | 2.3–2.8 |
| Pepper | 2.0–2.2 | 2.6–3.0 | 2.2–2.5 |

Mixed greens totes fill at the lower crop's EC. See [Kratky Guide 02 — Fill EC by Crop](../kratky/02-nutrient-solution.md#2-fill-ec-by-crop) and [EC Drift](../kratky/02-nutrient-solution.md#5-ec-drift).

### The Media EC Problem (E&F Only)

Between floods, the LECA surface area is large relative to the volume of solution retained. As the plant transpires and water evaporates from the media surface, the remaining moisture becomes increasingly concentrated with the mineral salts that didn't evaporate.

This effect compounds with every cycle:

1. Flood at reservoir EC 1.6 — media wets to ~1.6
2. Plant transpires, water evaporates — media EC rises to ~2.0
3. Next flood at 1.6 — media partially dilutes, settles at ~1.9
4. Further transpiration — media EC rises to ~2.4
5. Over days without correction — continues to rise

Hot weather, high VPD, and large fruiting plants with high transpiration rates all accelerate this drift. A media EC of 3.5+ can cause wilting even when the reservoir EC looks perfectly correct.

**Prevention**:
- Run reservoir EC at the lower end of target ranges, especially in summer
- Monitor media EC weekly with a probe pushed 2 in (5 cm) deep into the LECA
- Flush when media EC is **+0.5 mS/cm** or more above reservoir EC. Treat **+1.0 mS/cm** as urgent (see Section 4)

### How to Test Correctly in Each System

**NFT:**
1. Take reservoir sample (50–100 mL from mid-depth, away from inlet/outlet)
2. Rinse meter probe with RO or distilled water before use
3. Read EC and pH
4. Done — one test, one value

**E&F:**
1. Take reservoir sample as above
2. Take media sample: push probe 2 in (5 cm) into LECA in the center of the table, in the root zone (not at the edge)
3. Alternatively, collect runoff from the table's drain port at the end of a flood cycle
4. Compare reservoir EC vs media EC
5. Flush at **+0.5 mS/cm**. Treat **+1.0 mS/cm** as urgent — flush the same day

**Dutch bucket:**
1. Take a tank sample as above
2. At the end of a midday cycle, catch the stream from a rail outlet in a clean cup
3. Read both in a cup with the same meter. Never push a probe into the perlite
4. Work out the gap (runoff − tank) and act on the table above

**Kratky:**
1. Stir gently near the bottom with a clean dowel through a lid corner, away from the roots. A still tote layers
2. Measure at mid-depth, at about the same time of day each week
3. Watch the trend, not one reading


---


[↑ Back to TOC](#table-of-contents)

## 3. pH Management

### Drift Patterns and Causes

pH drift is a feature of every hydroponic system, but the direction and speed differ between the four.

**NFT pH drift:**
- Typically drifts **upward** (alkaline) as plants uptake more cations (NH₄⁺, K⁺, Ca²⁺, Mg²⁺) than anions, leaving excess OH⁻ in solution
- Can also drift upward if CO₂ is being degassed from the reservoir (especially in warm, sunny weather with exposed reservoir surface)
- Rate: typically 0.1–0.3 pH units per day in a healthy, actively growing system
- With leafy crops at peak growth, upward drift of 0.4–0.5/day is possible

**E&F pH drift:**
- Also typically upward, but the media buffer slows the apparent rate
- LECA is pH-neutral after pre-soaking and has minimal buffering; rockwool and coco coir can introduce initial pH shifts in the first week
- Drift in the reservoir may appear slower than NFT because not all solution is in the reservoir — some is retained in the media
- After a flush (when media solution returns to reservoir), you may see a pH spike or drop depending on what had accumulated in the media

**Dutch bucket pH drift:**
- **pH rises** most days: fruiting vines take up nitrate and release alkalinity. A fast-growing summer tank can climb 0.2–0.5 in a day
- Rinsed perlite is close to neutral and barely moves pH
- Hard tap water pushes pH up with every top-up; a stale tank can make pH fall

**Kratky pH drift:**
- Also upward, from nitrate uptake, but slow: a typical tote rises about **0.1–0.3 pH a week**
- A pH that falls fast often means root decay

### Buffering Behavior

In NFT, each reservoir is the buffer for its own loop. The greens tank is **20 US gal (76 L)**; the fruiting tank is **10 US gal (38 L)**. A plant-driven pH shift in one loop does not dilute into the other. Correct the tank that drifted.

In E&F, roughly 15–20% of total solution volume is retained in the media at any time. When you correct the reservoir pH, the media retains its old pH. The full correction only propagates through the entire system after 2–3 flood cycles. This means:

- Do not over-correct expecting immediate results — wait for the next 2–3 flood cycles
- If pH is 6.2 in the reservoir and you want 5.8, adding pH down for 5.8 may create a dip to 5.5 in the reservoir once the media slowly homogenizes
- Make gradual corrections of 0.2–0.3 units; test again after 3–4 flood cycles

### Correction Frequency

| System | Check frequency | Correction method |
|---|---|---|
| NFT | Twice daily (morning and late afternoon) | Add pH up/down to reservoir, circulates immediately |
| E&F | Once daily (after morning flood cycle) | Add pH up/down to reservoir; full equilibration takes 2–3 flood cycles |
| Dutch bucket | Daily, in the morning after the top-up and before the first cycle | pH Down at 0.1–0.25 ml per US gal (0.03–0.07 ml/L) to start; about 4–10 ml for the 40 US gal (151 L) tank. Stir, wait 5 minutes, measure |
| Kratky | Weekly, after a gentle stir | Correct only outside 5.5–6.5, 0.3 or less at a time, with pH Down pre-diluted 1:10. On fruiting totes, set the top-up at pH 5.6–5.8 instead |

For all four systems, the target pH range is **5.5–6.5**, with the working window at **5.8–6.2**.


---


[↑ Back to TOC](#table-of-contents)

## 4. Salt Accumulation

### Why E&F Accumulates Salts Faster

Every evaporation cycle in E&F leaves behind dissolved minerals. The LECA particle surfaces are porous, giving a very high total surface area — roughly 200 m²/kg of media. This large surface area adsorbs minerals efficiently, which is excellent for short-term plant uptake but becomes a problem over time as adsorbed salts accumulate faster than flood cycles can wash them.

Contributing factors:
- **High temperatures** increase evaporation rate → more concentration per cycle
- **Long dry periods between floods** allow more concentration (this is why over-spacing flood cycles in summer is risky)
- **High-EC nutrient solution** — running at 2.4 when 1.8 would suffice accelerates accumulation
- **Mature media** — LECA that has been used for multiple seasons has higher starting mineral content

Visible signs of salt accumulation:
- White or pale orange crystalline crust on the surface of LECA (especially at the table edges)
- LECA turning progressively paler/more mineral-coated compared to freshly rinsed media
- Media EC consistently running 1.5+ mS/cm above reservoir EC

### The Monthly Media Flush Protocol (E&F)

This protocol should be run once per month during the growing season, and at the start and end of every season.

**Equipment needed:**
- RO or low-EC tap water (EC < 0.5)
- pH down (to bring flush water to pH 5.8–6.0)
- Measuring jugs
- EC/pH meter

**Procedure:**
1. Mix flush water to EC 0.3–0.5 and pH 5.8. Do not use plain RO water — the extreme low EC causes osmotic stress.
2. Disconnect or bypass the reservoir inlet so the flood pump pulls from a separate flush bucket.
3. Flood the table fully (to the overflow fitting level) with flush water.
4. Allow to sit for 10–15 minutes — this dissolves accumulated salt crystals back into solution.
5. Drain fully back to a waste bucket (do not return to the reservoir — this water is heavily contaminated with accumulated salts).
6. Flood again with fresh flush water.
7. Drain again to waste.
8. Flood a third time with standard nutrient solution at target EC.
9. Drain back to reservoir (this is your first normal feed cycle post-flush).
10. Check reservoir EC after the cycle — it will likely have risen 0.1–0.3 mS/cm from media bleed-off. Adjust if needed.

**Post-flush expectations:**
- Media EC should be within 0.3 mS/cm of reservoir EC the day after flushing
- Plants may show a brief uptake surge in the following 24–48 hours as they recover from the flush
- Some temporary wilting is normal during the flush itself (osmotic shock from low-EC water) — this resolves within hours

### NFT: No Media, No Flush

NFT has no growing media in the channels (only small net pot inserts at each planting site). There is no adsorptive surface area to accumulate salts between plants, no media flush protocol, and no media EC to monitor.

The only accumulation risk in NFT is:
- **Residue on channel walls** — this is cleaned between crop cycles with a 10% bleach solution or hydrogen peroxide soak, not a mineral flush
- **Reservoir mineral build-up** — change on the Section 5 schedule: greens tank every 7 days, CH4 fruiting tank every 5–7 days (see Section 5). Do not wait 3–4 weeks.

This is one of the genuine operational simplicity advantages of NFT over E&F.

### Dutch Bucket: Runoff Leach, Not a Media Flush

Perlite does not get the E&F monthly flush. The 10–20% runoff on every cycle already carries salts back to the tank, and the runoff gap tells you when that is not enough. When the gap is more than +0.5, leach with 2–3 extra 5-minute cycles. If the tank is more than half-way to its next change, change it first: leaching with a tired tank just moves salt around. The leached salt goes back to the tank, so expect the tank EC to rise a little afterwards. See [Dutch Guide 02 — Leaching With Extra Cycles](../dutch-bucket/02-nutrient-solution.md#leaching-with-extra-cycles).

### Kratky: Drift, Not Accumulation

Kratky has no media bed and no flush. Salts concentrate in the tote itself as the level falls. You cannot flush a tote without drowning the air roots, so the fixes are the half-EC top-up, a plain-water top-up when EC has run very high, and starting over when EC passes the restart line (Section 5).


---


[↑ Back to TOC](#table-of-contents)

## 5. Nutrient Solution Changes

### Reservoir Volume and Change Frequency

| System | Typical reservoir volume | Recommended full change frequency |
|---|---|---|
| NFT greens tank | 20 US gal (76 L) | Every 7 days |
| NFT fruiting tank (CH4) | 10 US gal (38 L) | Every 5–7 days |
| Ebb and Flow | 45 US gal (170 L) recommended | Every 10–14 days, or after any media flush |
| Dutch bucket | 40 US gal (151 L) | Every 7–10 days in summer; 10–14 days in spring and fall. Sooner if the runoff gap stays above +0.5 |
| Kratky | Greens tote about 9–11 US gal (34–42 L) fill; fruiting tote about 15–18 US gal (57–68 L) | **No scheduled change.** Empty and clean each tote between crops |

The Dutch bucket change is shortest in summer for an arithmetic reason: at 6–10 US gal (23–38 L) a day, a summer week of top-ups adds more than the whole tank volume. Ions the plants do not use keep building, and the EC meter cannot tell them from food.

E&F uses a larger reservoir because solution is stored both in the reservoir and in the media (up to 15–20% of total volume is always in the LECA). The larger volume also helps buffer the media EC fluctuations described above.

The longer change interval for E&F (10–14 days vs NFT 5–7 / 7 days) exists because:
1. The 45 US gal (170 L) tank plus media-held solution buffers concentration swings longer than the smaller NFT tanks
2. Media flush events still return salty water to the reservoir, so change sooner after a flush even inside the 10–14 day window
3. Fruiting crops (tomatoes, cucumbers, zucchinis (courgettes)) common in E&F still consume nutrients unevenly — watch EC drift, but do not treat E&F as the shorter-interval system

### Top-Up vs Full Change

For the three pumped systems, distinguish between (Kratky top-ups follow their own half-EC rule, below):
- **Top-up**: replacing volume lost to plant uptake and evaporation — done daily or as needed. Use plain water or nutrient stock according to the measured EC (see rule below), not a blanket “always at target EC” fill
- **Full change**: emptying the entire reservoir, cleaning it, and refilling with fresh solution — done on schedule or when the solution becomes unmanageable

**Top-up rule (NFT, Ebb and Flow and Dutch bucket):**
- EC at or above target: add plain water, pH-adjusted to 5.8–6.2.
- EC below target: add nutrient stock, then recheck EC and pH.
Do not always top up at full-strength EC, and do not always top up with plain water.

**When a full change is due (any of the three pumped systems):**
- EC has risen despite not adding nutrients (indicates element imbalance — certain minerals accumulating as plants preferentially take up others)
- pH correction is consuming more acid/alkali than usual (indicates buffering capacity is exhausted)
- Solution has been running for more than the scheduled interval
- Algae or biological contamination is visible
- After a pest or disease event (sterilize reservoir, tubing, and pump before refilling)

### Kratky: Half-EC Top-Ups and When to Start Over

Kratky top-ups follow their own rule, and they never go above **half the original depth**:

| Tote | When | What goes in |
|---|---|---|
| Fruiting | Level near one-third | Solution at **half the fill EC**: 2.0 → 1.0, 2.2 → 1.1, 2.5 → 1.25. pH 5.8–6.0 |
| Fruiting, EC run very high | Tote EC more than about 1.0 above its fill EC | Plain pH-adjusted water this time; back to half EC next time |
| Greens | Normally none. Only if the level falls below one-third before harvest | EC at or above the fill target: plain water, pH 5.8–6.2. EC below: solution at half the fill EC |

**Never refill to the first-fill line once air roots have formed.** Start over (or harvest early) when EC cannot be fixed within the half-depth rule: greens above about **2.4**, tomato above about **3.5**, pepper above about **3.0** mS/cm. See [Kratky Guide 02 — Top-Up Solution](../kratky/02-nutrient-solution.md#6-top-up-solution) and [When to Start Over](../kratky/02-nutrient-solution.md#8-when-to-start-over).

### Disposing of Old Solution

Old nutrient solution is a mild fertilizer. Options:
- **Garden irrigation**: dilute 1:3 with plain water and use on non-edible garden beds or lawns. Do not use on edible root vegetables.
- **Compost accelerant**: nutrient-rich liquid speeds decomposition in compost heaps
- **Drain to sewer**: legal in most jurisdictions for domestic-scale systems (check local rules). Flush the drain with water after.
- **Do not** pour undiluted old solution repeatedly onto the same garden patch — salt build-up will damage soil over time.


---


[↑ Back to TOC](#table-of-contents)

## 6. Nutrient Recipes: Are They Interchangeable?

### PPE and Storage

Wear **gloves**, **eye protection**, and a **dust mask** when handling dry salts, phosphoric acid (pH Down), or potassium hydroxide (pH Up). Store nutrient concentrates, acids, and pesticides in a **latched box**, away from children and pets. A garden that is good for children still locks the chemicals.

### Masterblend in All Four Systems

The Masterblend 4-18-38 three-part formula works in all four systems at the same base ratio. Per **1 US gal (3.8 L)**:

- Masterblend 4-18-38: **2.4 g (0.63 g/L)**
- Calcium nitrate: **2.4 g (0.63 g/L)**
- Epsom salt: **1.2 g (0.32 g/L)**

That is the usual “2.4 grams per gallon” recipe. It is not 2.4 grams per liter. Per liter, that dose is about a four-times overdose. In typical tap water this base lands near EC 1.4–1.6 mS/cm, which suits vegetative greens.

**Adjustments for Ebb and Flow:**
- The same gram-per-gallon recipe is the starting point. Hold reservoir EC on the crop target, and flush the LECA when media EC runs more than 0.5 mS/cm above the reservoir.
- Fruiting tomatoes on Table 1 share the tank with Tables 2 and 3, so the tank runs the [combination EC](#shared-tank-ec-by-crop-combination-ef-and-dutch-bucket): 2.5–3.0 with pepper or eggplant, 2.2–2.5 with cucumber or zucchini. The NFT CH4 range of 2.5–3.5 does not apply to this tank.

**Adjustments for the Dutch bucket:**
- Same recipe, scaled for the 40 US gal (151 L) tank. First fill at the base 1.4–1.6, then raise the whole recipe in 0.2 steps to the combination cap. 3.0 is the ceiling.

**Adjustments for Kratky:**
- Same recipe, scaled to the fill EC of each tote. Fruiting top-ups use the same ratio at half strength: for a 2.2 fill, 1.8 g Masterblend, 1.8 g calcium nitrate and 0.9 g Epsom per US gal.

### Calcium and Magnesium Needs

Calcium and magnesium requirements differ slightly:

**NFT:**
- Calcium needs are moderate; blossom end rot (calcium deficiency) is uncommon in NFT because continuous flow means a constant calcium supply even at high crop densities
- Magnesium deficiency (interveinal chlorosis on older leaves) is the more common deficiency

**E&F:**
- Calcium demands are higher in fruiting crops (tomatoes, cucumbers, peppers)
- The intermittent nature of flood-drain means that during dry periods between floods, calcium mobility through the plant slows — making blossom end rot more common, especially in summer when flood intervals may be longer than intended
- During fruit swell, you can raise calcium nitrate by about 1.1–1.5 g per US gal (0.3–0.4 g/L) above the base recipe if blossom end rot shows and pH is already in range

### Adjusting for Fruiting Crops (E&F)

E&F supports fruiting crops that NFT cannot sustain (cucumbers, zucchinis (courgettes), eggplant (aubergine), large tomato varieties). The Dutch bucket grows the vines too, on the same combination EC table; Kratky grows only determinate or compact tomato and pepper. These crops have specific nutrient requirements at different growth stages:

**Tomatoes — fruiting stage (Ebb and Flow Table 1, or NFT CH4):**
- Scale the whole recipe until reservoir EC reaches the target: 2.5–3.5 mS/cm in the NFT CH4 tank; the combination EC (2.5–3.0 at most) in the Ebb and Flow tank. Do not chase that EC by dumping 2.4 g into each liter.
- If you need a nudge at fruit swell: drop Masterblend slightly, add about 1.5 g potassium sulfate per US gal (0.4 g/L), and raise calcium nitrate by about 1.5 g per US gal (0.4 g/L). Recheck EC after every addition.

**Cucumbers — fruiting stage (Table 1, Ebb and Flow only):**
- Higher magnesium: Epsom can go to about 1.6 g per US gal (0.42 g/L) if older leaves yellow between the veins and EC is otherwise on target
- Tank EC 2.0–2.4 mS/cm with cucumber and/or zucchini only; 2.2–2.5 if a tomato shares the tank
- Sensitive to sodium. Use lower-EC water if tap EC is already high

**Zucchini (courgette) (Table 2):**
- Tank EC 2.0–2.4 mS/cm (cucumber and/or zucchini combination)
- From first fruit set, add about 1.1 g potassium sulfate per US gal (0.3 g/L) if fruit set is weak and EC is in range


---


[↑ Back to TOC](#table-of-contents)

## 7. Deficiency and Toxicity Patterns

### Common NFT Deficiency Patterns

| Deficiency | Visual symptom | Primary cause in NFT |
|---|---|---|
| Nitrogen | Uniform yellowing, oldest leaves first | EC too low; solution too old; high temperatures increasing uptake |
| Iron | Interveinal chlorosis on young leaves (yellow between green veins) | pH above 6.5 locks out iron; iron precipitates at high pH |
| Magnesium | Interveinal chlorosis on older leaves | Low magnesium in recipe; pH outside range; calcium antagonism |
| Calcium | Tip burn on lettuce; blossom end rot on tomato (rare in NFT) | pH below 5.5; low transpiration; high ammonium competing with calcium |
| Phosphorus | Purple/red coloring on undersides of leaves and stems | pH below 5.5; cold root zone; solution too old |

**NFT-specific note:** Iron deficiency is the most common micronutrient problem in NFT because the solution pH can creep up quickly (as described in Section 3). Iron becomes nearly insoluble above pH 6.8. A pH spike to 7.0+ even for a few days can trigger iron chlorosis.

### Common E&F Deficiency Patterns

| Deficiency | Visual symptom | Primary cause in E&F |
|---|---|---|
| Calcium | Blossom end rot (dark, sunken patch on fruit base); tip burn | Long dry periods between floods; high media EC reducing calcium uptake |
| Magnesium | Interveinal chlorosis on older leaves | Salt accumulation in media competing with magnesium uptake |
| Potassium | Brown leaf edges (scorch); poor fruit set | High-sodium water source; old solution with depleted potassium |
| Nitrogen | Uniform pale/yellowing | Solution too old; media EC high but nutrient profile depleted |
| Iron | Young leaf chlorosis | pH drift in media (may not match reservoir pH) |

**E&F-specific note:** Calcium is the most common deficiency in E&F. This is because calcium moves with the transpiration stream — during the period between floods when no water is moving, calcium transport slows. In summer heat with high VPD, the plant may transpire faster than calcium can be delivered even when the reservoir EC and calcium level are correct. Raise floods from 3× to the **4× daily ceiling**, add 40% shade when afternoons hold above 85°F (29°C), and check media EC. Do not add a fifth flood.

### Common Dutch Bucket and Kratky Patterns

| Symptom | Dutch bucket: likely cause | Kratky: likely cause |
|---|---|---|
| Blossom-end rot | Missed cycles, a clogged dripper, EC above the combination cap, runoff EC far above the tank, or heat. A water-delivery problem far more often than a recipe problem | Uneven water supply or high EC, not usually a lack of calcium in the tote. Keep EC under about 3.0 with half-EC top-ups |
| Interveinal yellowing on older leaves | Magnesium pulled to a heavy tomato crop; check pH first, then the Epsom share | Magnesium short; check the Epsom went in, check pH |
| Pale new leaves, green veins | pH above 6.5 | pH above 6.5: iron lockout |
| Leaf tip and edge burn | Runoff gap above +0.5: leach | EC too high after a hot spell: plain-water top-up within the half-depth rule |

Sources: [Dutch Guide 02](../dutch-bucket/02-nutrient-solution.md#blossom-end-rot-causes-and-fixes) and [Kratky Guide 02](../kratky/02-nutrient-solution.md#10-deficiency-and-toxicity-quick-guide).

### Why the Same Symptom Can Mean Different Things

**Brown leaf tips / tip burn:**
- **In NFT (lettuce):** Usually calcium deficiency from pH creep; check pH first
- **In E&F (lettuce):** Usually calcium deficiency from under-flooding or high media EC; check flood frequency and media EC first

**Interveinal chlorosis on young leaves:**
- **In NFT:** Almost always iron; check pH (is it above 6.5?)
- **In E&F:** Could be iron (pH), but also check if media EC is very high (multi-element lockout)

**Overall stunting and dark green, thick leaves:**
- **In any system:** Phosphorus excess or pH below 5.2; check pH immediately


---


[↑ Back to TOC](#table-of-contents)

## 8. Monitoring Regimen Comparison

| Task | NFT | Ebb and Flow | Dutch bucket | Kratky |
|---|---|---|---|---|
| Reservoir / tote EC check | Twice daily | Once daily | Daily, before the top-up | Weekly, after a gentle stir |
| Reservoir / tote pH check | Twice daily | Once daily | Daily, in the morning | Weekly |
| Root-zone check | — | Media EC weekly, probe in the LECA | Runoff gap weekly, row sample | — |
| Nutrient top-up | As needed (daily in summer) | As needed (daily in summer) | Daily in summer, 6–10 US gal (23–38 L) | Check fruiting totes every 2–3 days; top up near one-third at half EC, no higher than half depth |
| pH correction | As needed | As needed, gradual; wait 2–3 flood cycles | Morning, after top-up | Only outside 5.5–6.5, 0.3 or less at a time |
| Full solution change | Greens tank every 7 days; CH4 tank every 5–7 days | Every 10–14 days; also after a media flush | Every 7–10 days in summer; 10–14 in spring and fall | None scheduled; empty and clean between crops |
| Salt removal | — | Monthly media flush (Section 4) | Leach with 2–3 extra cycles when the gap is above +0.5 | Half-EC or plain-water top-up; restart past the line |
| Reservoir / tote clean | With each full change | With each full change | With each full change | Between crops |

Top-up rule for the three pumped systems: EC at or above target → plain pH-adjusted water; EC below → nutrient stock.


---


[↑ Back to TOC](#table-of-contents)

## 9. Quick-Reference Decision Table

| Scenario | NFT action | E&F action | Dutch bucket action | Kratky action |
|---|---|---|---|---|
| EC too high | Remove some solution, top up with RO/plain water | Same; also check media EC — may need flush | Plain-water top-up; check the runoff gap | Fruiting: plain pH-adjusted water top-up if more than about 1.0 above fill EC. Never above half depth |
| EC too low | Add concentrated nutrient mix | Same; media will also be low — do not over-correct | Add stock, then recheck; raise toward the cap in 0.2 steps | Half-EC top-up (fruiting); greens normally none |
| pH too high (>6.5) | Add pH down directly to reservoir | Add pH down to reservoir; wait 3 flood cycles to equilibrate | pH Down in the morning, small doses, stir, wait 5 min | Pre-diluted pH Down, 0.3 or less at a time; or a pH 5.6–5.8 top-up |
| pH too low (<5.5) | Add pH up directly to reservoir | Add pH up to reservoir; wait 3 flood cycles | Check for a stale tank; correct in small steps | pH Up pre-diluted 1:10, tiny steps; a fast fall often means root decay |
| Root zone saltier than the tank | N/A | Media EC ≥0.5 above reservoir: flush. At +1.0, flush the same day | Runoff gap above +0.5: leach. At +1.0, change the tank the same day | N/A: watch tote EC against the restart line |
| Blossom end rot on fruit | Rare — check pH and calcium | Hold the 4× flood ceiling; check media EC; increase calcium nitrate | Check for missed cycles, clogged drippers, runoff at or above 10%, EC at or below 3.0 | Never let the tote run dry; keep EC under about 3.0 |
| Iron chlorosis on young leaves | Check pH (is it above 6.5?) | Check reservoir pH and media pH (media pH may differ from reservoir) | Check tank pH | Check tote pH |
| Solution change overdue | Full reservoir drain and refill | Full reservoir drain and refill; follow with media flush | Full change, then leach if the gap was high | No schedule: start over when EC passes greens 2.4, tomato 3.5, pepper 3.0 |

---


[↑ Back to TOC](#table-of-contents)

*Next: [Comparison Guide 02 — Crops: NFT vs Ebb & Flow vs Dutch Bucket vs Kratky](02-crops.md) — which system suits which plants, yield comparisons, and crop scheduling differences*


---

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
