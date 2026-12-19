# Guide 01 — Kratky Basics
## How Passive, Non-Circulating Hydroponics Works

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Numbers in this guide follow [Design Constants](../design-constants.md). The zone map is in [zones.md](../../zones.md).

---

## Table of Contents

- [1. History and Origin](#1-history-and-origin)
- [2. Core Principle: The Air-Root Zone](#2-core-principle-the-air-root-zone)
- [3. Anatomy of a Kratky Tote](#3-anatomy-of-a-kratky-tote)
  - [Component Descriptions](#component-descriptions)
- [4. Why Refilling Drowns Air Roots](#4-why-refilling-drowns-air-roots)
- [5. Tote Sizing Math](#5-tote-sizing-math)
  - [Nominal Size vs Working Fill](#nominal-size-vs-working-fill)
  - [Greens: Why One Fill Usually Lasts a Crop](#greens-why-one-fill-usually-lasts-a-crop)
  - [Fruiting: Water Budget for a Season](#fruiting-water-budget-for-a-season)
- [6. Top-Up Rules](#6-top-up-rules)
  - [Greens Totes](#greens-totes)
  - [Fruiting Totes](#fruiting-totes)
- [7. Oxygen and Temperature](#7-oxygen-and-temperature)
  - [Dissolved Oxygen Falls as Water Warms](#dissolved-oxygen-falls-as-water-warms)
  - [Demand Rises While Supply Falls](#demand-rises-while-supply-falls)
  - [What Heats a Tote](#what-heats-a-tote)
  - [Why the Air Gap Helps in Heat](#why-the-air-gap-helps-in-heat)
- [8. Failure Modes](#8-failure-modes)
- [9. Kratky vs NFT vs Ebb and Flow](#9-kratky-vs-nft-vs-ebb-and-flow)
- [10. Pros and Cons](#10-pros-and-cons)
  - [Pros](#pros)
  - [Cons](#cons)
- [11. Key Numbers Reference Card](#11-key-numbers-reference-card)

---


## 1. History and Origin

The method is named after **Dr. Bernard Kratky** of the University of Hawaii. Through the 1990s and 2000s he grew lettuce, and later tomatoes, in closed tanks of nutrient solution with no pump, no air stone, and no circulation. His best-known summary is *Three non-circulating hydroponic methods for growing lettuce* (Acta Horticulturae 843, 2009).

The idea was aimed at growers with no reliable power and little money: fill a container once, set a plant in the lid, and let the plant use the solution up. The key finding was that **the plant makes its own oxygen supply** if the level is allowed to fall. Roots that end up in moist air above the solution take oxygen directly from that air.

Kratky also showed the limits. The method works best for short crops with modest water use. Long, thirsty crops like tomatoes need either a very large container or careful top-ups that do not drown the air roots. This guide set uses both: a large 27 US gal (102 L) tote per fruiting plant, and a strict top-up rule.

[↑ Back to TOC](#table-of-contents)

---


## 2. Core Principle: The Air-Root Zone

At the first fill, the solution touches only the bottom ½ in (13 mm) of the net pot. The seedling's roots wick solution up into the cube and grow down into the tank. From then on, every day the plant drinks, the level drops, and a gap of humid air opens between the lid and the solution.

```mermaid
flowchart TB
    subgraph Day1["Day 1"]
        direction TB
        A1["Net pot and cube"] --> B1["Solution touches<br/>bottom ½ in of pot"]
    end
    subgraph Week3["Week 3"]
        direction TB
        A2["Net pot"] --> G2["Air-root zone<br/>a few inches, humid"]
        G2 --> B2["Solution, lower<br/>water roots below"]
    end
    subgraph Week6["Week 6"]
        direction TB
        A3["Net pot"] --> G3["Air-root zone<br/>deep, fuzzy roots"]
        G3 --> B3["Solution near one-third<br/>harvest or top up"]
    end
    Day1 --> Week3 --> Week6
```

The roots split into two kinds:

| Root type | Where | What it does | Looks like |
|-----------|-------|--------------|------------|
| **Air roots** | In the gap above the solution | Takes up oxygen from the humid air. Feeds the plant's root respiration | Fine, fuzzy, white, with many root hairs |
| **Water roots** | Hanging in the solution | Takes up water and nutrients | Smoother, thicker, cream to white, few root hairs |

Both kinds are needed. The water roots drink; the air roots breathe. The plant adjusts the split itself as the level falls.

[↑ Back to TOC](#table-of-contents)

---


## 3. Anatomy of a Kratky Tote

```mermaid
flowchart TB
    LID["Lid<br/>opaque, sealed, net pot holes"]
    POT["Net pot<br/>3 in greens, 6 in fruiting"]
    MED["Clay pebbles<br/>around a rockwool cube or plug"]
    GAP["Air gap<br/>humid, dark, grows over time"]
    SOL["Nutrient solution<br/>one fill, no circulation"]
    WALL["Tote wall<br/>white or foam-wrapped"]
    LID --> POT --> MED --> GAP --> SOL
    WALL -.-> GAP
    WALL -.-> SOL
```

### Component Descriptions

| Component | Role | Must be |
|-----------|------|---------|
| Tote | Holds the whole crop's solution | Opaque. White, or wrapped in reflective foam. Never clear, never black in sun |
| Lid | Holds the pots, keeps light and insects out | Opaque, close-fitting. Every gap taped or screened |
| Net pot | Holds the plant and media in the lid | 3 in (76 mm) for greens, 6 in (15 cm) for fruiting |
| Clay pebbles | Anchor the root ball, shade the cube | Rinsed and pH-soaked ([Guide 05](05-growing-media.md)) |
| Cube or plug | Seed start medium, carries the seedling in | Sits at the very bottom of the pot so it reaches the solution |
| Solution | Water and nutrients for the whole crop | Mixed at the fill EC, pH 5.8–6.2 |
| Air gap | Oxygen for the roots | Humid and dark. Never flooded once air roots form |

There is nothing else. No pump, no tubing, no timer, no air stone. That is the point.

[↑ Back to TOC](#table-of-contents)

---


## 4. Why Refilling Drowns Air Roots

This is the one rule that separates a good Kratky grower from a failed one.

Air roots are built for air. They have fine root hairs and thin tissue that take oxygen straight from the humid gap. Put them under water and they cannot get oxygen fast enough. In still solution there is no current bringing oxygen to them, and a full tote has far less oxygen dissolved in it than the air gap holds.

If you **refill to the first-fill line** after air roots have formed:

1. The whole air-root mass is submerged at once.
2. The plant loses most of its oxygen supply in an hour.
3. Root cells start to die within a day or two, faster in warm solution.
4. Dead root tissue feeds pythium and other water molds. The solution goes cloudy and starts to smell.
5. The plant wilts at midday, even though it is standing in water. By the time you see it, the roots are brown.

```mermaid
flowchart LR
    R["Refill to first-fill line"] --> S["Air roots submerged"]
    S --> O["Oxygen supply lost"]
    O --> D["Root tissue dies"]
    D --> P["Pythium feeds on dead roots"]
    P --> W["Midday wilt,<br/>brown slimy roots"]
```

**Never refill to the first-fill line once air roots have formed.** Mark the first-fill line on the tote in pencil so you know where it is, and so you never go back to it.

The safe top-up is a **partial** one: no higher than **half the original depth**. That band is mostly water roots by the time a top-up is due, and the air roots above it stay in air. The full rules are in [Section 6](#6-top-up-rules) and [Guide 02](02-nutrient-solution.md).

[↑ Back to TOC](#table-of-contents)

---


## 5. Tote Sizing Math

### Nominal Size vs Working Fill

The tote's label volume is the volume to the brim. The first fill stops where the solution touches the bottom ½ in (13 mm) of the net pot, which is well below the brim. Totes also taper toward the bottom. So the working fill is smaller than the label.

| Tote | Label volume | Inside depth, about | Net pot hangs below lid, about | First-fill depth, about | Working fill, about |
|------|--------------|---------------------|-------------------------------|-------------------------|---------------------|
| Greens | 14 US gal (53 L) | 11 in (28 cm) | 3 in (76 mm) | 8½ in (22 cm) | **9–11 US gal (34–42 L)** |
| Fruiting | 27 US gal (102 L) | 14 in (36 cm) | 5 in (13 cm) | 9½ in (24 cm) | **15–18 US gal (57–68 L)** |

These are planning figures. Totes vary. **Measure yours once**: fill with a marked 5 US gal (19 L) bucket until the water touches the bottom of a pot in the lid, and write the number of gallons on the tote. Use that number to mix ([Guide 02](02-nutrient-solution.md)).

Two more lines to mark on each tote in pencil, measured from the bottom inside:

- **One-third of the original depth.** About 3 in (7.5 cm) in a greens tote, about 3¼ in (8 cm) in a fruiting tote.
- **One-half of the original depth.** About 4¼ in (11 cm) in a greens tote, about 4¾ in (12 cm) in a fruiting tote.

The half line is the highest any top-up may go.

### Greens: Why One Fill Usually Lasts a Crop

A head of lettuce uses roughly **1–1.5 US gal (4–6 L)** of solution from transplant to harvest in spring and fall, and up to about **2 US gal (8 L)** in hot weather. Most of it goes in the last two weeks.

| Season | Per head | 6 heads | Working fill left at harvest |
|--------|----------|---------|------------------------------|
| Spring or fall, 5–6 weeks | 1–1.5 US gal (4–6 L) | 6–9 US gal (23–34 L) | About a third to a half |
| Early summer, 4–5 weeks | 1.5–2 US gal (6–8 L) | 9–12 US gal (34–45 L) | Near or below one-third. A top-up is likely |

That is why one fill normally carries one lettuce crop in a 14 US gal tote. Spinach and pak choi use about the same as lettuce. Basil and kale are kept for months and cut again and again, so they need top-ups ([Section 6](#6-top-up-rules)).

### Fruiting: Water Budget for a Season

A cherry tomato or pepper drinks little in May and a lot in July and August. Planning figures for one plant at 38°N:

| Period | Use per day | Days | Total |
|--------|-------------|------|-------|
| Mid–late May (SA: mid–late November) | About 0.1–0.15 US gal (0.4–0.6 L) | 15 | About 2 US gal (8 L) |
| June (SA: December) | About 0.25–0.35 US gal (1–1.3 L) | 30 | About 9 US gal (34 L) |
| July and August (SA: January and February) | **About 0.5 US gal (2 L)** | 62 | About 31 US gal (117 L) |
| September (SA: March) | About 0.3 US gal (1.1 L) | 30 | About 9 US gal (34 L) |
| Early–mid October (SA: early–mid April) | About 0.15 US gal (0.6 L) | 15 | About 2 US gal (8 L) |
| **Season** | | | **About 50–55 US gal (190–210 L)** |

The first fill, 15–18 US gal (57–68 L), carries the plant to the one-third line by about late June or early July. After that the plant lives on top-ups:

- From one-third back up to one-half adds about **one-sixth of the working fill**, about 2½–3 US gal (9.5–11 L).
- At 0.5 US gal (2 L) a day, that lasts about 5–6 days.
- So in July and August a fruiting tote takes a top-up of about 2½–3 US gal about once a week. **Check it every 2–3 days**, because a hot, windy spell can double the use.

[↑ Back to TOC](#table-of-contents)

---


## 6. Top-Up Rules

### Greens Totes

1. Normally, **do not top up.** Let one fill carry the crop to harvest.
2. If the level falls **below one-third** of the original depth before harvest, top up to **no more than half** the original depth.
3. Check EC first. If EC is at or above the fill target, top up with plain water pH-adjusted to 5.8–6.2. If EC is below the fill target, top up with solution at half the fill EC ([Guide 02](02-nutrient-solution.md)).
4. Cut-and-come crops (basil, kale, herbs) follow the same rule for months. When the crop ends, empty and clean the tote.

### Fruiting Totes

1. Let the first fill fall. Do not top up while the level is above one-third.
2. When the level is **near one-third** of the original depth, top up to **no more than half** the original depth.
3. Top up with solution at **half the fill EC**: about 1.0–1.25 mS/cm when the fill was 2.0–2.5 mS/cm.
4. Pour slowly down the tote wall from the south aisle, not over the roots. Lift a lid corner; do not pull the plant.
5. Check every 2–3 days in summer.
6. **Never refill to the first-fill line once air roots have formed.**

```mermaid
flowchart TD
    C["Lift-and-look check"] --> L{"Level near<br/>one-third?"}
    L -->|"No"| X["Close the lid.<br/>Check again in 2–3 days"]
    L -->|"Yes"| K{"Greens or fruiting?"}
    K -->|"Greens, harvest under a week away"| H["No top-up.<br/>Harvest"]
    K -->|"Greens, harvest further away"| E{"EC at or above<br/>fill target?"}
    E -->|"Yes"| PW["Plain pH-adjusted water<br/>to at most half depth"]
    E -->|"No"| HE["Half-EC solution<br/>to at most half depth"]
    K -->|"Fruiting"| HF["Half-EC solution<br/>to at most half depth"]
```

[↑ Back to TOC](#table-of-contents)

---


## 7. Oxygen and Temperature

Roots need oxygen for respiration. In Kratky the air gap carries most of it; the solution carries the rest. Both get worse as the tote warms.

### Dissolved Oxygen Falls as Water Warms

| Solution temperature | Dissolved oxygen at saturation, about | Status |
|----------------------|----------------------------------------|--------|
| 64°F (18°C) | 9.5 mg/L | Ideal |
| 68°F (20°C) | 9.1 mg/L | Ideal |
| 72°F (22°C) | 8.7 mg/L | Top of the target band |
| 77°F (25°C) | 8.3 mg/L | **Action line** |
| 82°F (28°C) | 7.8 mg/L | Root stress, pythium favored |
| 86°F (30°C) | 7.5 mg/L | Root death likely in still water |

Still water in Kratky is usually **below** saturation, because nothing stirs air into it.

### Demand Rises While Supply Falls

Root respiration roughly doubles for every 18°F (10°C) rise. So a tote at 86°F (30°C) has roots that want about twice the oxygen of a tote at 68°F (20°C), from water that holds less of it. This is why heat, not power, is the real risk in Kratky.

### What Heats a Tote

| Heat source | Effect | Defence |
|-------------|--------|---------|
| Sun on the tote wall | The biggest one. A dark wall in sun can run the solution above 85°F (29°C) | White or foam-wrapped walls; shade over the totes ([Guide 04](04-lighting.md)) |
| Hot paving or decking underneath | Heat from below, all evening | Stand on the low stand, off dark paving. Gravel or grass under it |
| Warm air | Slow; the water mass buffers it | Shade, airflow, keep the wind break 12 in (30 cm) clear |
| Small volume | Less mass, faster swings | Large totes help. A low tote warms faster than a full one |

Aim for **64–72°F (18–22°C)**. Act at **77°F (25°C)**. The heat plan is in [Guide 10](10-climate-management.md).

### Why the Air Gap Helps in Heat

A plant with a deep air-root zone copes with warm solution far better than a young plant whose roots are all in water. This is one more reason not to refill to the first-fill line, and one reason late-spring planting does better than mid-summer planting.

[↑ Back to TOC](#table-of-contents)

---


## 8. Failure Modes

Kratky has no pump to fail, but it can still fail. Most failures are slow, which means a daily lift-and-look check catches them.

| Failure | Cause | First sign | Fix |
|---------|-------|------------|-----|
| **Root rot** | Warm still solution, refilled air roots, light leaks, dead roots | Midday wilt that does not recover by evening; brown slimy roots; smell | [Guide 09](09-troubleshooting.md). Usually restart the tote |
| **Seedling never reaches solution** | First fill set too low, or the cube sits high in the pot | Seedling wilts in the first week; roots not out of the pot | Raise the level until it touches the bottom ½ in (13 mm) of the pot. In week 1 only |
| **Crown rot** | First fill set too high, cube sitting in solution | Stem soft at the base | Lower the level to the bottom ½ in of the pot |
| **Running dry** | A fruiting plant in July missed for a week | Level below the roots; wilting | Top up to half depth at half EC. Check every 2–3 days |
| **EC too high** | Hot weather, water used faster than nutrients | Leaf tip burn, dark leaves, slow growth | Top up with plain pH-adjusted water within the half-depth rule ([Guide 02](02-nutrient-solution.md)) |
| **Algae** | Light leak in a lid, a pot, or a thin wall | Green film on roots and walls | Tape, wrap, cover the pot surface with pebbles ([Guide 05](05-growing-media.md)) |
| **Mosquito larvae** | Open gap above standing solution | Wrigglers under the lid | Seal and screen. Standing solution breeds mosquitoes in 7 days |
| **Bolting** | Long days and heat | Lettuce stretches, turns bitter | Slow-bolting varieties, shade, harvest early ([Guide 06](06-crops.md)) |

[↑ Back to TOC](#table-of-contents)

---


## 9. Kratky vs NFT vs Ebb and Flow

| Factor | Kratky | NFT | Ebb and Flow |
|--------|--------|-----|--------------|
| Power | **None** | Continuous pump, 24/7 | Pump on a timer, several floods a day |
| What fails on power loss | Nothing | Roots dry in 15–30 minutes in warm weather | Media dries over hours |
| Oxygen source | Air-root zone in the gap | Thin film, air above it | Air drawn into media as it drains |
| Solution change | **No scheduled change**. Empty and clean between crops | Greens every 7 days, fruiting every 5–7 days | Every 10–14 days |
| EC control | Set at fill, drifts up | Adjusted daily, tank mixes | Adjusted at each check |
| Heat risk | **Highest**. Still water, no mixing | Moderate. Small, moving volume | Moderate. Large tank buffers |
| Mosquito risk | Real. Standing solution | Low | Low |
| Best crops | Lettuce, greens, herbs; one large plant per large tote | Leafy greens, herbs | Wide range, including fruiting crops |
| Fruiting crops | Possible, with big totes and strict top-ups | Separate fruiting loop | Good |
| Daily time | A few minutes | 10–15 minutes | 10–15 minutes |
| Build cost | **Lowest** | Higher | Higher |
| Build skill | Hole saw and tape | Plumbing, slope, electrics | Plumbing, timer, electrics |

[↑ Back to TOC](#table-of-contents)

---


## 10. Pros and Cons

### Pros

| Pro | Why it matters |
|-----|----------------|
| No power, no pump | Nothing to fail. The best backup grow for any other system |
| Cheapest to run | No pump, no timer, no power bill |
| Least daily work | Lift-and-look, not a pump check |
| No plumbing | No leaks, no blocked lines, no slope to set |
| Each tote is independent | A disease in one tote does not spread through a shared tank |
| Quiet | No pump hum, no timer clicks |

### Cons

| Con | Why it matters |
|-----|----------------|
| Heat sensitive | Still solution warms and loses oxygen. Shade and wrap are not optional in a 38°N summer |
| No mid-crop solution change | EC and pH drift; you correct them by top-ups, not by a fresh tank |
| Fruiting crops are demanding | 0.5 US gal (2 L) a day in summer; the tote must be checked every 2–3 days |
| Mosquito risk | Lids must stay sealed |
| One plant per big tote for fruiting | Only two fruiting plants in this design |
| Root disease means a restart | You cannot flush a tote without drowning air roots |

[↑ Back to TOC](#table-of-contents)

---


## 11. Key Numbers Reference Card

| Item | Value |
|------|-------|
| Totes | 6 opaque totes, 2 rows of 3, about 9 × 4 ft (2.7 × 1.2 m) |
| Greens totes | 4 × 14 US gal (53 L), 6 sites each, 3 in (76 mm) net pots |
| Fruiting totes | 2 × 27 US gal (102 L), 1 plant each, 6 in (15 cm) net pot |
| Sites | 26: 24 greens, 2 fruiting |
| Working fill | About 9–11 US gal (34–42 L) greens; about 15–18 US gal (57–68 L) fruiting. Measure yours |
| First fill | Solution touches the bottom ½ in (13 mm) of the net pot |
| Greens EC at fill | 1.0–1.6 mS/cm |
| Fruiting EC at fill | 2.0–2.5 mS/cm |
| pH | 5.8–6.2 working, 5.5–6.5 acceptable |
| Greens top-up | Only if below one-third before harvest; to no more than half the original depth |
| Fruiting top-up | Near one-third; to no more than half the original depth; at half the fill EC |
| Never | Refill to the first-fill line once air roots have formed |
| Summer water use | About 0.5 US gal (2 L) a day per fruiting plant. Check every 2–3 days |
| Solution temperature | Aim 64–72°F (18–22°C). Act above 77°F (25°C) |
| Solution change | None scheduled. Empty and clean each tote between crops |
| Mosquitoes | Lids sealed; standing solution breeds them in 7 days |
| Power | None |

---


> **Previous:** [Guide 00 — System Overview](00-system-overview.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 02 — Nutrient Solution](02-nutrient-solution.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
