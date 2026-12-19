# Guide 10 — Climate Management
## Heat, Wind, Rain and Cold for Six Still Totes at 38°N

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Numbers in this guide follow [Design Constants](../design-constants.md). The zone map is in [zones.md](../../zones.md).

---

## Table of Contents

- [1. The Climate at 38°N](#1-the-climate-at-38n)
- [2. Heat: The Main Risk](#2-heat-the-main-risk)
  - [Why Kratky Is Heat-Sensitive](#why-kratky-is-heat-sensitive)
  - [Tote Water Temperature Targets](#tote-water-temperature-targets)
  - [Measuring Tote Temperature](#measuring-tote-temperature)
  - [Cooling Measures in Order](#cooling-measures-in-order)
  - [Heat-Wave Plan](#heat-wave-plan)
  - [Frozen Bottles: Emergency Only](#frozen-bottles-emergency-only)
- [3. Wind and Lid Security](#3-wind-and-lid-security)
- [4. Rain and Seals](#4-rain-and-seals)
- [5. Cold](#5-cold)
  - [Spring Start](#spring-start)
  - [Fall Cold](#fall-cold)
  - [The Hard Stop](#the-hard-stop)
- [6. Season Extension](#6-season-extension)
  - [What Covers Can Do](#what-covers-can-do)
  - [Fleece on the Greens Totes](#fleece-on-the-greens-totes)
  - [Stand Tunnel](#stand-tunnel)
- [7. Zone B and Zone C in Weather](#7-zone-b-and-zone-c-in-weather)
- [8. Seasonal Calendar](#8-seasonal-calendar)
- [9. Quick Reference](#9-quick-reference)

---

## 1. The Climate at 38°N

The worked example is a backyard at about 38°N in the mid-USA. South African readers shift each month by six (shown in brackets).

| Item | Value |
|------|-------|
| Last spring frost (planning) | April 15 (SA: October 15) |
| First fall frost (planning) | October 20 (SA: April 20) |
| Outdoor season | Mid-April through mid-October (SA: mid-October through mid-April) |
| Summer afternoon highs | 90–100°F (32–38°C), June–August (SA: December–February) |
| Winter lows | 0–15°F (−18 to −9°C) |
| Shade cloth | 40%, on when highs hold above 85°F (29°C) |
| Fleece | On below 40°F (4°C) |
| Hard stop | Forecast low of **28°F (−2°C)** or below: empty every tote |
| Cover night gain | 2–10°F (1–6°C) above outside, not more |

Kratky has no pump, timer or power. Nothing fails in a power cut, and nothing can cool or warm the solution either. Climate management is all passive: shade, wrap, siting, and covers.

[↑ Back to TOC](#table-of-contents)

---

## 2. Heat: The Main Risk

### Why Kratky Is Heat-Sensitive

- **Still water.** No pump stirs oxygen in. Dissolved oxygen falls as the water warms: 8.7 mg/L at 72°F (22°C), 8.3 at 77°F (25°C), 7.5 at 86°F (30°C).
- **Roots need more oxygen as they warm** while the water holds less.
- **Pythium grows faster** in warm water and is favored above 82°F (28°C).
- **A plastic box in sun** heats from its walls and lid. A black tote in full sun can pass 90°F (32°C) inside.
- **The air roots** in the gap under the lid sit in the hottest air.

The design answer is to keep the solution under the **77°F (25°C) action line**.

### Tote Water Temperature Targets

| Solution temperature | Meaning | Action |
|---------------------|---------|--------|
| 64–72°F (18–22°C) | Aim | None |
| 72–77°F (22–25°C) | Warm, acceptable | Shade on if highs hold above 85°F (29°C) |
| **77°F (25°C)** | **Action line** | Shade, skirts, foam wrap, check daily |
| 82°F (28°C) | Pythium favored | Every measure on. Check roots |
| 86°F (30°C) | Root death likely | Emergency measures. Harvest greens early |

### Measuring Tote Temperature

- Use a probe thermometer through a lid gap or the fruiting check port.
- Push the tip to the middle of the solution, not just under the surface.
- Read in **mid-afternoon, about 15:00–17:00**, on hot days. That is the daily peak.
- Read every tote at first, then the hottest one each day. One tote (usually the south-west corner, G1) runs hottest.
- Log it: date as yyyy-MM-dd, time as HH:mm.

Optional remote monitoring with a 77°F (25°C) alert is in [Guide 13](13-automation.md).

### Cooling Measures in Order

Do the first four at build time. They cost little and do the most.

| Order | Measure | Effect | Detail |
|-------|---------|--------|--------|
| 1 | **White totes**, or wrap in reflective foam | Several °F cooler in sun than a dark tote | Never black in sun. Never clear |
| 2 | **Stand on gravel or grass**, not dark paving or decking | Removes heat from below | The 8 in (20 cm) stand lets air move under the totes |
| 3 | **Reflective foam wrap**, foil side out | Insulates and reflects | About 60 sq ft (5.6 m²) for six totes ([Guide 11](11-build-guide.md#7-foam-wrap-and-light-proofing)) |
| 4 | **Full fill** | More water, slower swings | Do not under-fill a greens tote to save nutrients |
| 5 | **40% shade cloth** on 6 ft (1.83 m) posts | Large | On when highs hold above 85°F (29°C) |
| 6 | **West and south skirts** | Shade the tote walls in the afternoon | Shade cloth clipped from the top cloth to the tote rims |
| 7 | **G4 shade** | The tall fruiting plants shade G4 in the afternoon | Lettuce in G4 in July |
| 8 | **Rest a tote** | A hot tote with nothing in it cannot rot | Empty and dry a greens tote from mid-July if it runs hot |

A chiller is not worth it for six totes. A tote that runs hot with every measure in place is in the wrong spot. Move it, or grow heat-tolerant greens in it for the summer ([Guide 06](06-crops.md#6-bolting-and-heat)).

```mermaid
flowchart TD
    A["Afternoon tote reading"] --> B{"At or above<br/>77°F (25°C)?"}
    B -->|No| OK["Log it.<br/>Check again tomorrow"]
    B -->|Yes| C{"Shade cloth on?"}
    C -->|No| C1["Put the 40% cloth on"]
    C -->|Yes| D{"West and south<br/>skirts on?"}
    D -->|No| D1["Clip the skirts on"]
    D -->|Yes| E{"Tote wrapped<br/>or white?"}
    E -->|No| E1["Wrap in reflective<br/>foam, foil side out"]
    E -->|Yes| F{"Above 82°F (28°C)<br/>with plants wilting?"}
    F -->|No| F1["Check daily.<br/>Look at roots weekly"]
    F -->|Yes| F2["Harvest greens early.<br/>Rest the tote.<br/>Fruiting: frozen bottle<br/>only if level is low"]
```

### Heat-Wave Plan

A run of days at 95–100°F (35–38°C):

| When | Action |
|------|--------|
| Two days before | Shade cloth and skirts on. Fruiting totes checked; top up if near one-third, so they do not run dry mid-wave |
| Each morning, 07:00–08:00 | Look at every plant. Morning wilt means roots: check today |
| Each afternoon, 15:00–17:00 | Probe the hottest tote. Look at fruiting levels through the port |
| Greens near harvest | Harvest now. Lettuce bolts and tips burn in a heat wave anyway |
| Fruiting totes | Check daily. They drink about 0.5 US gal (2 L) a day, more in a heat wave. Top-ups stay at half EC, to no more than half depth |
| After the wave | Check roots in every tote. Brown and slimy: [Guide 07](07-pests-and-disease.md#3-pythium-and-root-rot) |

Do **not** pour cold water into a tote to cool it. It raises the level over the air roots, and the cooling lasts an hour.

### Frozen Bottles: Emergency Only

A frozen water bottle drops a tote a few degrees for a few hours. It is a rescue, not a cooling plan.

| Rule | Why |
|------|-----|
| Clean, sealed bottle of plain water | Nothing leaks into the solution |
| Only when the level is **well below half depth** | The bottle raises the level. It must not reach the air roots |
| One 1 qt (1 L) bottle per greens tote; two per fruiting tote | More raises the level too much |
| Through the lid gap or a larger opening, never forced past roots | Do not tear roots |
| Take it out when it thaws | A warm bottle does nothing |
| Not a daily routine | If you need it every day, the shade and wrap are not enough |

[↑ Back to TOC](#table-of-contents)

---

## 3. Wind and Lid Security

A loose lid lets light, rain, mosquitoes and wind in. A lifted lid on a tomato tote can snap the stem.

| Risk | Fix |
|------|-----|
| Greens lid lifts in a gust | Lids seat fully on the rim. Two bungee cords over each tote, hooked under the stand rails, or a brick on each lid corner |
| Fruiting lid levered by a tall plant | The stake or cage is fixed to the **stand or shade frame**, never driven into the tote. The plant then cannot lever the lid |
| Tote slides on the stand | Cleats screwed to the stand top around each tote foot |
| Shade cloth acts as a sail | Clips every 12 in (30 cm). Ties at every post. Roll the cloth up before gusts above about 35–40 mph (56–64 km/h) |
| Skirts flap | Clip the bottom edge to the stand, or weight it |
| Foam wrap peels | Foil tape over every seam; a strap round the tote |
| Light empty tote blows over | Keep empty totes stacked and weighted, or indoors |
| Kale, tall basil, peppers rock | Plant four, not six, of big crops; stake peppers |

**Wind break.** The north and east sides take the cold winds. A fence or a windbreak cloth about 12 in (30 cm) clear of the stand, on the north edge, protects both rows. It must not shade the south row; shadows fall to the north at 38°N (SA: to the south).

Before a storm:

- [ ] Lids seated and strapped.
- [ ] Check ports capped.
- [ ] Shade cloth rolled up and tied if gusts above about 35–40 mph (56–64 km/h) are forecast.
- [ ] Ties on the tomato and pepper checked.
- [ ] Loose buckets, jugs and empty totes put away.

[↑ Back to TOC](#table-of-contents)

---

## 4. Rain and Seals

Rain in a tote dilutes it and raises the level. A summer storm can drop 1–2 in (25–50 mm) in an hour. Over a tote lid's area, if all of it ran in, that could add a gallon or more and push the level over the air roots.

| Seal | How |
|------|-----|
| Lid to rim | Lid fully seated. Foil tape along the seam if it does not seal |
| Net pot to hole | Hole cut to fit. Tape a collar if loose |
| Empty sites | A pot of pebbles or tape |
| Fruiting stem gap | Screen and tape around the stem; leave room for it to thicken |
| Check port | Always capped |
| Handle holes | Foil tape |

The lid top sheds rain off its edges. Water that does get in through a pot runs through pebbles; a little is fine.

**After heavy rain:**

1. Check the level in each tote against the pencil marks.
2. If the level jumped above half depth in a tote with air roots, siphon it back down below the half line.
3. Read EC. A large drop means a lot got in. Fruiting: the next top-up at half EC brings it back.
4. Look at the seals. Fix the one that let it in.

**Hail** shreds lettuce and tears shade cloth. Leave the cloth up when hail is forecast; it takes some of the hit. Harvest damaged greens the same day.

[↑ Back to TOC](#table-of-contents)

---

## 5. Cold

### Spring Start

| Item | Value |
|------|-------|
| Greens totes | Filled and planted mid-April (SA: mid-October), after the last frost, April 15 (SA: October 15) |
| Fruiting totes | Tomato early–mid May; pepper mid–late May (SA: November), nights mostly above 50°F (10°C) |
| Cold solution | Below about 60°F (16°C), growth is slow. Purple leaf undersides in April are common and pass |
| A late frost forecast | Fleece on the greens totes in the late afternoon. Off in the morning |

A 14 US gal (53 L) greens tote holds about 117 lb (53 kg) of water. Wrapped, it loses a few degrees a night. Unwrapped, it follows the air within a night or two.

### Fall Cold

| Trigger | Action |
|---------|--------|
| Nights below 50°F (10°C) | Basil out. Usually mid–late September (SA: mid–late March) |
| About 4 weeks before first frost | Top the tomato. Remove new flowers |
| Early October (SA: early April) | Last fruit. **Empty the fruiting totes before October 20 (SA: April 20)** |
| Forecast below 40°F (4°C) | Fleece over the greens totes |
| Solution below about 45°F (7°C) for a week | Growth nearly stopped. Harvest and shut down |
| Forecast low 28°F (−2°C) or below | **Stop** |

### The Hard Stop

The **28°F (−2°C) forecast low** is the hard line, even for kale and spinach. Their roots and crowns are in plastic above ground, not in soil.

- Ice on top of a tote expands and cracks cold, brittle plastic.
- The air roots in the gap are at air temperature, not solution temperature.
- Harvest all greens the day before. Empty every tote. Clean and store ([Guide 08](08-system-maintenance.md#9-end-of-season-shutdown)).

[↑ Back to TOC](#table-of-contents)

---

## 6. Season Extension

Full details for every system are in [shared Guide 02](../shared/02-season-extension.md). The Kratky parts are in [Kratky in the cold](../shared/02-season-extension.md#kratky-in-the-cold) and the [Kratky stand tunnel](../shared/02-season-extension.md#kratky-stand-tunnel).

### What Covers Can Do

Plan on a low tunnel or cold frame holding the night **2–10°F (1–6°C) above outside, not more**. That is enough to carry hardy greens through a few frosty nights in late October and November. It is not enough to beat a hard freeze.

| Forecast low | With a cover, plan on | Action |
|--------------|-----------------------|--------|
| 40°F (4°C) | 42–50°F (6–10°C) | Fleece on in the late afternoon |
| 34°F (1°C) | 36–44°F (2–7°C) | Fleece on. Lettuce, spinach and kale fine |
| 30°F (−1°C) | 32–40°F (0–4°C) | Fleece doubled. Harvest anything tender |
| **28°F (−2°C)** | — | **Stop.** The cover does not change the stop rule |

The stop rule is set by the forecast low **outside**, not the reading under the cover.

### Fleece on the Greens Totes

| Item | Value |
|------|-------|
| Material | Spun-bonded polypropylene frost fleece, medium weight |
| On | Late afternoon when the forecast low is below 40°F (4°C) |
| Off | Morning once it is above about 60°F (16°C) and sunny |
| Support | Hoops over the stand, so fleece does not lie on wet leaves |
| Edges | Sandbags or a 2×4 rolled into the hem every 3–4 ft (0.9–1.2 m) |
| Planning cost | A 10 ft × 25 ft (3.0 m × 7.6 m) piece, about $20–$35 (R360–R630) |

Fleece over the stand keeps wind off the totes too, which slows how fast they cool.

### Stand Tunnel

The Upgraded build adds a hoop tunnel fixed to the stand ([shared Guide 02](../shared/02-season-extension.md#kratky-stand-tunnel)):

| Item | Value |
|------|-------|
| Hoops | 4, at 36 in (91 cm) spacing, across the 4 ft (1.22 m) width |
| Rise | About 36 in (91 cm) above the stand top at the center |
| Cover | Fleece, down to the ground on all sides |
| Fruiting totes | Cleared and cleaned before the tunnel goes on. A greens lid can go on a big tote for a fall crop, filled only to the greens depth |
| Venting | Open the ends on sunny days above about 60°F (16°C) |
| Planning cost | About $60–$110 (R1,080–R1,980) with fleece |

Herbs that will not survive can be potted up and brought indoors ([shared Guide 02](../shared/02-season-extension.md#indoor-overwintering-of-herbs)).

[↑ Back to TOC](#table-of-contents)

---

## 7. Zone B and Zone C in Weather

| Zone | Heat | Wind | Rain | Cold |
|------|------|------|------|------|
| B, microgreens shelf | 40% shade cloth on the shelf; water from below twice a day in heat | Strap the shelf to a wall or anchor it | Cover trays in a downpour | Outdoor season only, mid-April to mid-October (SA: mid-October to mid-April). Outside that, microgreens on a bright windowsill indoors are an extra, not Zone B |
| C, grow bags | Light-colored bags; water more often | Bags are heavy when wet; fine | Bags drain freely on a permeable surface | Harvest before lows below about 25°F (−4°C), even under a cold frame ([shared Guide 02](../shared/02-season-extension.md#zone-b-and-zone-c)) |

[↑ Back to TOC](#table-of-contents)

---

## 8. Seasonal Calendar

```mermaid
timeline
    title Kratky climate year at 38°N (SA: shift six months)
    April : Last frost April 15 : Fill and plant greens mid-April
    May : Tomato early–mid May : Pepper mid–late May
    June : Shade cloth on above 85°F (29°C) : Skirts on
    July–August : Highs 90–100°F (32–38°C) : Fruiting checks every 2–3 days
    September : Shade off below 85°F (29°C) : Basil out below 50°F (10°C)
    October : Empty fruiting totes before October 20 : Fleece below 40°F (4°C)
    November : Stop at 28°F (−2°C) : Empty, clean, store dry
```

| Month | Climate task |
|-------|--------------|
| March (SA: September) | Sow greens indoors. Check stand and lids |
| April (SA: October) | Fill greens totes after April 15. Fleece ready for a late frost |
| May (SA: November) | Fruiting totes planted. Stakes fixed to stand or frame |
| June (SA: December) | Shade cloth and skirts on when highs hold above 85°F (29°C) |
| July (SA: January) | Hottest. Afternoon temperature checks. Rest a hot greens tote |
| August (SA: February) | Same. Sow fall greens indoors |
| September (SA: March) | Shade off when highs drop below 85°F (29°C). Fall greens planted |
| October (SA: April) | Last fruit. Fruiting totes empty before October 20 (SA: April 20). Fleece below 40°F (4°C) |
| November (SA: May) | Greens under fleece. Stop at a 28°F (−2°C) forecast low |
| December–February (SA: June–August) | Totes stored dry, out of UV |

[↑ Back to TOC](#table-of-contents)

---

## 9. Quick Reference

| Item | Value |
|------|-------|
| Solution action line | 77°F (25°C). Aim 64–72°F (18–22°C) |
| Pythium favored | Above 82°F (28°C) |
| Root death likely | Above 86°F (30°C) |
| Shade | 40% cloth on 6 ft (1.83 m) posts when highs hold above 85°F (29°C); west and south skirts |
| Tote color | White or foam-wrapped. Never black in sun |
| Frozen bottles | Emergency only, level well below half depth |
| Lids | Seated, strapped, ports capped |
| Fleece | On below 40°F (4°C) |
| Cover gain | 2–10°F (1–6°C), not more |
| Fruiting totes | Empty before October 20 (SA: April 20) |
| Hard stop | 28°F (−2°C) forecast low: empty every tote |

---


> **Previous:** [Guide 09 — Troubleshooting](09-troubleshooting.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 11 — Build Guide](11-build-guide.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
