# Guide 10 — Climate Management
## Heat, Wind, Rain, and Cold for Dutch Bucket Rows at about 38°N

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [The Climate at the Worked Site](#the-climate-at-the-worked-site)
  - [Season at a Glance](#season-at-a-glance)
  - [What Each Weather Threat Does](#what-each-weather-threat-does)
- [Heat](#heat)
  - [What Heat Does to the Vines](#what-heat-does-to-the-vines)
  - [Tank and Bucket Temperature](#tank-and-bucket-temperature)
  - [White Buckets and Light-Colored Surfaces](#white-buckets-and-light-colored-surfaces)
  - [Shade Cloth in Practice](#shade-cloth-in-practice)
  - [Cycles in a Heat Wave](#cycles-in-a-heat-wave)
  - [Heat-Wave Checklist](#heat-wave-checklist)
- [Wind Loading on Tall Vines](#wind-loading-on-tall-vines)
  - [Where the Load Goes](#where-the-load-goes)
  - [Rough Loads](#rough-loads)
  - [Wind Break](#wind-break)
  - [Before a Storm](#before-a-storm)
- [Rain Dilution](#rain-dilution)
  - [How Much Rain Reaches the Tank](#how-much-rain-reaches-the-tank)
  - [After a Storm](#after-a-storm)
  - [Rainwater as a Source](#rainwater-as-a-source)
- [Humidity and Airflow](#humidity-and-airflow)
- [Cold and Season Extension](#cold-and-season-extension)
  - [Cold Limits for the Vine Crops](#cold-limits-for-the-vine-crops)
  - [Spring Start](#spring-start)
  - [Topping the Vines in September](#topping-the-vines-in-september)
  - [Fleece and Covers](#fleece-and-covers)
  - [Fall Cover on This Frame](#fall-cover-on-this-frame)
  - [Venting a Covered Row](#venting-a-covered-row)
  - [Heating the Tank](#heating-the-tank)
  - [When to Stop](#when-to-stop)
- [Zone B and Zone C in Weather](#zone-b-and-zone-c-in-weather)
- [Climate Calendar](#climate-calendar)
- [Quick Reference](#quick-reference)

## The Climate at the Worked Site

The worked site sits at about **38°N** (Kansas City, St. Louis, Louisville, Richmond; USDA zones 6b–7a). The Dutch bucket crops are all warm-season vines. The season runs from mid-April to mid-October (SA: mid-October to mid-April).

### Season at a Glance

| Event | US date | SA date |
|-------|---------|---------|
| Last hard freeze, 28°F (−2°C) | Late March to early April | Late September to early October |
| Last spring frost, planning | April 15 | October 15 |
| Nights reliably above 50°F (10°C): plant out | Early to mid May | Early to mid November |
| Afternoon highs 90–100°F (32–38°C) | June to August | December to February |
| Nights start dropping below 50°F (10°C) | Mid to late September | Mid to late March |
| Top the vines | Third week of September | Third week of March |
| First fall frost, planning | October 20 | April 20 |
| First hard freeze | Often early to mid November | Often early to mid May |

### What Each Weather Threat Does

| Threat | When | What it hits | Main defense |
|--------|------|--------------|--------------|
| Heat | June to August (SA: December to February) | Fruit set, the tank, the pump-off window | 40% shade cloth, a white shaded tank, summer cycles |
| Wind | Spring storms, summer thunderstorms | The frame, the wire, the cloth, the vines | Braced frame, wind break, cloth off before gusts |
| Rain | Any time | Tank EC, foliar disease | Lid on the tank, EC check after storms, airflow |
| Cold | April and October (SA: October and April) | Ripening, the lines and drippers | Fleece, a fall cover, the 28°F (−2°C) stop line |

---

[↑ Back to TOC](#table-of-contents)

## Heat

Summer is the hard season for a Dutch bucket station. Highs of 90–100°F (32–38°C) shorten the pump-off window to **6–12 hours**, stop tomato fruit set, and warm the solution.

### What Heat Does to the Vines

| Air temperature | Effect |
|-----------------|--------|
| Up to about 85°F (29°C) | Ideal for fruiting vines |
| Above about 86°F (30°C) | Pepper blossoms drop |
| Above about 86–90°F (30–32°C) days | Tomato pollen goes sterile. Flowers drop |
| Nights above about 75°F (24°C) | Tomato fruit set fails, even in shade |
| 90–100°F (32–38°C) afternoons | Afternoon wilt that recovers by evening is normal. Sunscald on exposed fruit |

Afternoon wilt that recovers is heat. Morning wilt is not. See [Guide 09 — Morning Wilt Versus Afternoon Wilt](09-troubleshooting.md#morning-wilt-versus-afternoon-wilt).

### Tank and Bucket Temperature

Target **64–72°F (18–22°C)**. **77°F (25°C) is the action line.** Above 86°F (30°C), root disease is likely.

A Dutch bucket tank heats faster than you expect:

- Each cycle sends solution through thin lines and down a sunny rail. It comes back warmer.
- Summer cycles every 30 minutes pass the whole tank through those warm parts many times a day.
- The tank holds only 20–40 US gal (76–151 L) and loses 6–10 US gal (23–38 L) a day.
- The buckets themselves sit in full sun. The perlite near a dark bucket wall can run far hotter than the air.

**What to do, in order of value:**

| Step | Effect | Tier |
|------|--------|------|
| Tank in **shade**, with a close-fitting lid | Biggest single step | All |
| Tank outside **white**, painted or wrapped in reflective insulation | Reflects sun on the walls | All |
| **1 in (25 mm) foam board** around the tank sides and lid | Slows heat gain through the day | Tier 2 and up |
| Shade the last 2–3 ft (0.6–0.9 m) of each rail before the tank | Rail runoff arrives cooler | All |
| Run the ½ in mains under the canopy or under cover | Lines stay cooler between cycles | All |
| Top up in the morning with cool tap water | Small, free | All |
| Solution temperature logging and alert | Know when the line is crossed | Tier 3, or the [ESP32 node](13-automation.md#tier-2--esp32-monitoring-node) |
| Small aquarium chiller | Last resort | Tier 3 only |

**Never cut cycles to cool the tank.** The plants need the water more.

Check temperature at about 15:00 on hot days with a probe thermometer in a cup of solution, and read a min/max thermometer in the tank shade every morning.

### White Buckets and Light-Colored Surfaces

Bato buckets usually come in black or white.

| Bucket | Root-zone temperature | Light into the root zone | Choice |
|--------|-----------------------|--------------------------|--------|
| **White outside, black inside** (or white) | Cooler by several degrees in full sun | None if the wall is thick and opaque | **Best for this climate** |
| Black | Hottest; perlite near the south wall can pass 95°F (35°C) | None | Works; shade the south face of the south row |
| Thin white (light shows through) | Cool | Algae on the perlite at the wall | Paint the outside or wrap it |

If you already have black buckets:

- Paint the outside with exterior latex in white or light gray. Do not paint the inside.
- Or wrap the south-facing side with a strip of reflective insulation.
- Or lean a board or a strip of shade cloth along the south face of the south row in July and August.

Light-colored gravel or white weed fabric under the rows also reflects less heat into the buckets than black fabric or dark soil.

### Shade Cloth in Practice

The design is in [Guide 04 — Shade Cloth](04-lighting.md#shade-cloth). In short:

- **40%** knitted cloth when afternoon highs hold above **85°F (29°C)**.
- On a flat roof at 8½ ft (2.59 m), **12–20 in (30–51 cm)** above the canopy, about **2 ft (0.6 m)** past the south edge.
- Sides open. **Never** hung from the trellis wire.
- At this site it goes on in **June** and comes off in late **August** or early **September** (SA: December, and late February or early March). Off for a run of cloudy days.

The frame that carries it is the combined trellis and shade frame in [Guide 11 — Trellis and Shade Frame](11-build-guide.md#trellis-and-shade-frame).

### Cycles in a Heat Wave

| Condition | Schedule |
|-----------|----------|
| Highs holding above 85°F (29°C) | Summer schedule: every 30 minutes, 07:00 to 19:00 |
| Hot, windy day | 5 minutes per cycle |
| Heat wave, 90–100°F (32–38°C) | 5 minutes every 30 minutes, 40% cloth, and the optional 02:00 night cycle when nights stay above about 75°F (24°C) |
| Runoff under 10% at 5 minutes | Check drippers; leach if the runoff EC gap is above +0.5 |

Run the tank at the **low end** of the EC range in heat. Plants drink more water per gram of salt, so the root zone concentrates. See [Guide 02 — Runoff EC Monitoring](02-nutrient-solution.md#runoff-ec-monitoring).

### Heat-Wave Checklist

Before a forecast run of 95°F (35°C) or hotter:

- [ ] Shade cloth on and clipped.
- [ ] Summer schedule, 5-minute cycles. Optional 02:00 cycle on.
- [ ] Tank topped up to the full mark the evening before. Plan for 10 US gal (38 L) of use a day.
- [ ] Catch-cup the drippers you have not checked in a while.
- [ ] Test the missed-cycle alert. In a heat wave, the stuck-OFF window is closer to 6 hours than 12.
- [ ] Tank EC at the low end of the combination range.
- [ ] Ask a neighbor to check the rows if you will be away. Show them how to hand-water: 1–2 qt (1–2 L) of tank solution per bucket.

---

[↑ Back to TOC](#table-of-contents)

## Wind Loading on Tall Vines

A row of six tomatoes at 6½–7 ft (2.0–2.1 m), heavy with fruit, under a shade-cloth roof, is a sail. Wind damage in this system is a structure problem first and a plant problem second.

### Where the Load Goes

```mermaid
flowchart TD
    W["Wind"] --> C["Shade cloth roof<br/>at 8-1/2 ft"]
    W --> V["Vine canopy<br/>6 vines per row"]
    V --> T["Twine and clips"]
    T --> WI["Row wire at 7 ft<br/>with turnbuckle"]
    WI --> X["N-S crossbars"]
    C --> TF["Top frame"]
    X --> P["6 posts,<br/>3-1/2 ft deep"]
    TF --> P
    P --> G["Ground:<br/>gravel or concrete"]
    V --> B["Buckets<br/>on the rail"]
```

- **The vines** push on the twine and wire. The twine is anchored at the bucket, so a gusting vine also rocks its bucket on the rail.
- **The shade cloth** is the largest sail. Even 40% knitted cloth stops much of the wind on its area.
- **The posts** carry it all to the ground. A post set too shallow, or in loose fill, leans after the first storm.

### Rough Loads

Wind pressure on a flat surface rises with the square of the speed. A rough planning figure:

**Pressure (lb/ft²) ≈ 0.00256 × speed (mph)²**  (Pa ≈ 0.613 × speed (m/s)²)

| Gust | Pressure | Cloth roof, 10 × 12 ft (3.0 × 3.7 m), about half blocking | One row of vines, about 8 × 6 ft (2.4 × 1.8 m), about half blocking |
|------|----------|----------------------------------------------------------|-----------------------------------------------------------------------|
| 20 mph (32 km/h) | About 1.0 lb/ft² (49 Pa) | About 60 lb (27 kg) | About 25 lb (11 kg) |
| 30 mph (48 km/h) | About 2.3 lb/ft² (110 Pa) | About 140 lb (64 kg) | About 55 lb (25 kg) |
| 40 mph (64 km/h) | About 4.1 lb/ft² (196 Pa) | About 245 lb (111 kg) | About 100 lb (45 kg) |

These are rough: cloth flaps, vines bend, and gusts hit unevenly. They are enough to show two things:

- **Above about 35–40 mph (56–64 km/h), the cloth must come off.** It roughly doubles the load on the frame.
- **The posts must be set deep and braced.** The frame in [Guide 11](11-build-guide.md#trellis-and-shade-frame) sets six posts 3½ ft (1.07 m) deep, with knee braces at every joint.

### Wind Break

The site plan keeps wind mesh along the **north and east** edges (SA: south and east edges), about 12 in (30 cm) clear of the frame. See [Guide 00 — Week 1](00-system-overview.md#week-1--site-and-frame).

- Use **50% wind-break mesh** or slatted fencing, about 4 ft (1.2 m) tall. A porous break slows wind behind it for several times its height. A solid fence makes turbulence on its lee side.
- Tie it to its own posts, or to the north posts of the frame with stand-offs. Never to the trellis wire.
- Keep it off the south side (SA: north side). The rows need that sky open.
- Keep the east run low enough, or far enough out, that it does not shade the rows in the early morning.

### Before a Storm

When gusts above about **35–40 mph (56–64 km/h)** are forecast:

- [ ] Take the shade cloth off, or roll it to one side and tie it tight to a joist.
- [ ] Check every twine and clip on the heaviest vines. Add clips.
- [ ] Pick ripe and near-ripe fruit.
- [ ] Check the turnbuckles are tight and the post bases firm.
- [ ] Secure the tank lid and the Zone B shelf (strap it to a post or anchor).
- [ ] Close the weatherproof box. Check the drip loops.

After the storm: re-seat any bucket that shifted off its rail hole, check the rail fall, and look for split stems. Remove broken growth cleanly.

---

[↑ Back to TOC](#table-of-contents)

## Rain Dilution

### How Much Rain Reaches the Tank

Rain that falls on the open perlite runs through the buckets and down the rails into the tank. Rain that falls on the tank lid runs off if the lid fits.

| Rain | Bucket tops, about 10 ft² (0.9 m²) in total | Into the tank |
|------|--------------------------------------------|---------------|
| ½ in (13 mm) | About 3 US gal (11 L) | Most of it, after the perlite holds some |
| 1 in (25 mm) | About 6 US gal (23 L) | Most of it |
| 2 in (51 mm) storm | About 12 US gal (45 L) | Most of it, plus anything entering an open tank |

The canopy shields some buckets. An open tank catches about 2–3 US gal (8–11 L) more per inch of rain on its own top.

Effects:

- **EC falls.** 6 US gal of rain into 30 US gal of solution drops the EC by about a sixth: 2.7 becomes about 2.3.
- **pH shifts a little**, usually down. Rainwater is soft and slightly acid.
- **The tank can overfill.** A tank topped to 40 US gal (151 L) the evening before a 2 in (51 mm) storm can spill.

### After a Storm

- [ ] Read tank EC and pH the next morning.
- [ ] EC down? Raise it by doses, see [Guide 02 — Raising EC in a Running Tank](02-nutrient-solution.md#raising-ec-in-a-running-tank). Do not add water.
- [ ] Tank over the full mark? Pump some out onto a lawn, then raise EC.
- [ ] Before a big forecast storm, skip the evening top-up. Let the rain be the top-up.
- [ ] Check the rails and outlets for leaves and washed perlite.
- [ ] Scout for foliar disease 3–7 days after a warm, wet spell. See [Guide 07 — Foliar Disease](07-pests-and-disease.md#foliar-disease).

The tank **lid stays on** in rain, and the rail outlets enter the tank through a covered hole, not under an open sky.

### Rainwater as a Source

Collected rainwater is soft and low in EC, which makes a good base for nutrient solution. Roofs also carry bird droppings and debris.

| Use | Rule |
|-----|------|
| Tank feeds **fruiting crops only** (tomato, pepper, eggplant, cucumber) | Untreated roof rainwater is acceptable |
| Any tank or tray for **raw-eaten leaves or microgreens** (Zone B) | **Potable water only** (tap, tested well, or RO), or rainwater after **first-flush diversion, 5 micron filtration, and UV** |
| Zone C root crops | Potable water, or rainwater treated as above |

Cucumbers are eaten raw. They hang above the root zone and do not touch the solution, which is why a fruiting-only tank may use untreated roof water, but wash every fruit. More detail: [Guide 03 — Rainwater](03-water-quality.md#rainwater).

---

[↑ Back to TOC](#table-of-contents)

## Humidity and Airflow

Most foliar diseases on tomatoes and cucumbers need wet leaves for hours. The Dutch bucket layout helps: water goes to the perlite, not the leaves. Keep it that way.

- **Never water from above.** Drippers only.
- **Leave the sides open** under the shade cloth.
- **Strip tomato leaves** below the ripening truss, no more than 2–3 a week, so air moves at the base.
- **Space the rows** at 36 in (91 cm) as designed. Do not add a third row.
- **Prune cucumber** to the umbrella; remove crowded laterals.
- **Weeds** under the rails hold humidity and pests. Keep weed fabric down.
- In a **warm, wet spell**, scout every 3–4 days, not weekly.

Under any fall cover, humidity rises. Vent even on cool days if the film is running with water. See [Venting a Covered Row](#venting-a-covered-row).

---

[↑ Back to TOC](#table-of-contents)

## Cold and Season Extension

All Dutch bucket crops are warm-season. Season extension here means **ripening the last fruit in October (SA: April)**, not growing through November. Full detail for every system is in [Shared Guide 02 — Season Extension](../shared/02-season-extension.md); this section applies it to this station. The cold-weather summary for this system is [Shared Guide 02 — Dutch bucket in the cold](../shared/02-season-extension.md#dutch-bucket-in-the-cold).

### Cold Limits for the Vine Crops

| Crop | Chilling starts | Killed or badly damaged |
|------|-----------------|-------------------------|
| Tomato, pepper, eggplant (aubergine) | Below 50°F (10°C); ripening stalls | 32°F (0°C) |
| Cucumber | Below 50°F (10°C); pitting and rot | 32°F (0°C) |

The full table is in [Shared Guide 02 — Crop cold limits](../shared/02-season-extension.md#crop-cold-limits).

The **hardware** has its own limit. The ¼ in (6 mm) spaghetti lines and the drippers hold water between cycles. A hard freeze can crack diaphragms and split fittings. The rail holds water in any sag, and every bucket keeps its 1 in (25 mm) reserve.

### Spring Start

- Plant out when nights hold above **50°F (10°C)**: early to mid May (SA: early to mid November).
- A cover can let you plant **1–2 weeks earlier**, if the nights inside stay above 50°F (10°C).
- Run the spring schedule in daylight only: from 1 hour after sunrise to 1 hour before sunset. No night cycles.
- Below **40°F (4°C)** forecast: fleece over the young plants, held off the leaves by the twine.
- Solution below about 59°F (15°C) slows roots. A small heater helps at this time of year. See [Heating the Tank](#heating-the-tank).

### Topping the Vines in September

About **4 weeks before the first frost**, in the **third week of September** (SA: third week of March):

- Cut off the growing tip of each tomato and cucumber, one leaf above the top truss.
- Remove new flowers and small fruit that cannot finish.
- The plant then ripens the fruit it already has.

See [Guide 06 — Topping](06-crops.md#topping).

### Fleece and Covers

| Cover | Night gain | Use |
|-------|------------|-----|
| Frost fleece | Planning figure **2–10°F (1–6°C)** for any cover, not more | Below **40°F (4°C)** forecast. Over young plants in spring; draped over the rows in fall |
| Plastic film | Same planning figure | Fall cover over the frame. Vent by day |

Plan on **2–10°F (1–6°C)** above outside for any low tunnel or cover, not more. A cover does not make a 28°F (−2°C) night safe.

Fleece goes **over** the row, held off the leaves by the twine, and down to the ground on both sides. Weight the edges every 3–4 ft (0.9–1.2 m). Take it off by day once it is above about 60°F (16°C) and sunny.

### Fall Cover on This Frame

The combined trellis and shade frame in [Guide 11](11-build-guide.md#trellis-and-shade-frame) stands **8½ ft (2.59 m)** above grade. A standard 8 ft (2.44 m) caterpillar tunnel cannot pass over it, so this set does not use one. The fall cover is **film over the frame**, as in [Shared Guide 02 — Dutch bucket frame cover](../shared/02-season-extension.md#dutch-bucket-frame-cover):

| Item | Value |
|------|-------|
| Cover | 6 mil (150 micron) greenhouse film over the top frame and down all four sides to the ground |
| Film | About **25 ft × 30 ft (7.6 m × 9.1 m)**, the 25 ft side north–south |
| Ridge | A 2×4 on edge, or 1 in EMT on short blocks, along the center of the top so rain sheds |
| Fixing | Batten tape or wiggle wire on the top frame. Sides tied to ground anchors, rolled up to vent |
| Trellis wire | Stays at 7 ft (2.13 m). The film is about 18 in (46 cm) above it |
| Planning cost | **$160–$260 (R2,880–R4,680)** |
| What it buys | **2–4 weeks** of ripening in October (SA: April), not a winter crop |

Take the shade cloth off first. The roof is nearly flat: brush off any pooled water after rain. Roll the sides up and tie them, or take the film off, before gusts of 35–40 mph (56–64 km/h).

### Venting a Covered Row

Overheating under a cover kills more plants than frost. From [Shared Guide 02 — Venting](../shared/02-season-extension.md#venting):

| Rule | Value |
|------|-------|
| Open | Inside air above about **75°F (24°C)** |
| Fully open | Inside air above about 85°F (29°C): sides up, ends open |
| Close | About 15:00–16:00 on a night that will be cold, while it is still warm inside |
| Flowering vines | Open the sides every day for pollination |

Hang a min/max thermometer at plant height in shade, inside the cover. Solution temperature can still pass **77°F (25°C)** under film on a sunny October afternoon.

### Heating the Tank

The Dutch bucket tank is a good candidate for a small heater, because the lines and buckets are idle at night.

| Item | Value |
|------|-------|
| Heat loss, 40 US gal tank in 1 in foam, 20°F (11 K) difference | About **20–25 W** |
| Heater | **100–200 W titanium** submersible, with a separate digital controller and probe |
| Set point | **No higher than about 65°F (18°C)** |
| Power | On the GFCI, **through the low-level float cutoff**, so it cannot run in air when the tank falls below 20 US gal (76 L) |
| Mounting | Low in the tank, fully under water at the marked minimum line |

The heater warms the morning's first cycles. The buckets and lines still sit at air temperature all night. Insulating the tank is worth more than buying a bigger heater. Full rules: [Shared Guide 02 — Heating the solution](../shared/02-season-extension.md#heating-the-solution).

### When to Stop

```mermaid
flowchart TD
    A["Check the 7-day forecast<br/>from September on<br/>(SA: March on)"] --> B{"About 4 weeks<br/>before first frost?"}
    B -- "Yes" --> C["Top the vines.<br/>Remove new flowers"]
    A --> D{"Forecast low<br/>below 40°F (4°C)?"}
    D -- "Yes" --> E["Fleece or film on.<br/>Vent by day"]
    A --> F{"First frost forecast,<br/>32°F (0°C)?"}
    F -- "Yes" --> G["Pick every fruit.<br/>Green tomatoes indoors.<br/>Shut down the rows"]
    A --> H{"Forecast low<br/>28°F (-2°C) or below?"}
    H -- "Yes" --> I["STOP. Drain the tank,<br/>buckets, rails, lines,<br/>and drippers the same day"]
```

| Trigger | Action |
|---------|--------|
| Nights below 50°F (10°C) | Ripening slows. Covers on cold nights |
| About 4 weeks before the first frost | Top the vines |
| Below **40°F (4°C)** forecast | Fleece or film on |
| First frost forecast, **32°F (0°C)** | Pick everything: tomato, pepper, eggplant, cucumber. Shut down |
| Forecast low **28°F (−2°C)** or below | **Hard stop.** Drain everything the same day |
| Freezing night with a power cut | Check at first light: lines and drippers |

The **28°F (−2°C)** forecast low is the hard line. Source: [Shared Guide 02 — When to stop](../shared/02-season-extension.md#when-to-stop). The shutdown steps are in [Guide 08 — End of Season](08-system-maintenance.md#end-of-season) and [Shared Guide 02 — Dutch bucket shutdown](../shared/02-season-extension.md#dutch-bucket-shutdown). Covers need holding down: [Shared Guide 02 — Anchoring against wind](../shared/02-season-extension.md#anchoring-against-wind). The full winter list is the [Winterizing checklist](../shared/02-season-extension.md#winterizing-checklist).

---

[↑ Back to TOC](#table-of-contents)

## Zone B and Zone C in Weather

| Weather | Zone B shelf | Zone C bags |
|---------|--------------|-------------|
| Heat, June to August (SA: December to February) | 40% cloth over the shelf. Fast crops to the lower tiers. Mist twice a day | Water twice a day; saucers. Sow radish in spring and fall, not midsummer |
| Wind | Strap the shelf to a post or ground anchors. Trays off the top tier before storms | Bags are stable when wet. Group them |
| Heavy rain | Cover trays; rain splashes coco and flattens seedlings | Bags drain freely. Check EC after long rain; feed if pale |
| Cold | Outdoor shelf mid-April to mid-October (SA: mid-October to mid-April) only | A 4 ft × 2 ft cold frame. Harvest before lows below about 25°F (−4°C) |

Zone B and Zone C placement is in [Guide 04 — Zone B and Zone C Placement](04-lighting.md#zone-b-and-zone-c-placement). Cold frame sizes: [Shared Guide 02 — Zone B and Zone C](../shared/02-season-extension.md#zone-b-and-zone-c).

---

[↑ Back to TOC](#table-of-contents)

## Climate Calendar

| Month (US) | SA month | Climate task |
|------------|----------|--------------|
| March | September | Build or repair the frame and wind break. Watch for the last hard freeze |
| April | October | Commission the system. Fleece ready. Heater ready if planting early |
| May | November | Plant out when nights hold above 50°F (10°C). 30–40% cloth over transplants in a hot first week |
| June | December | Shade cloth on when highs hold above 85°F (29°C). Summer schedule |
| July | January | Heat-wave checklist. Solution temperature daily |
| August | February | Same. Storm checks |
| September | March | Cloth off. Top the vines in the third week. Back to the fall schedule |
| October | April | Covers on cold nights. Vent by day. Pick everything at the first-frost forecast |
| November | May | Shut down if not done. Hard stop at 28°F (−2°C) |
| December to February | June to August | System drained and stored. Frame and wire stay up |

---

[↑ Back to TOC](#table-of-contents)

## Quick Reference

| Number | Value |
|--------|-------|
| Summer highs | 90–100°F (32–38°C), June to August (SA: December to February) |
| Shade cloth | 40%, on when highs hold above 85°F (29°C) |
| Shade roof height | 8½ ft (2.59 m), cloth about 2 ft (0.6 m) past the south edge |
| Solution target | 64–72°F (18–22°C) |
| Solution action line | 77°F (25°C) |
| Stuck-OFF window in heat | 6–12 hours |
| Cloth off before gusts | 35–40 mph (56–64 km/h) |
| Rain into the tank | About 6 US gal (23 L) per inch of rain |
| Rainwater | Potable only for raw-eaten crops; untreated roof water only in a fruiting-only tank, or after first flush, 5 micron, and UV |
| Fleece or covers on | Below 40°F (4°C) |
| Cover night gain | 2–10°F (1–6°C) |
| Top the vines | Third week of September (SA: March) |
| Vent covers | Inside above 75°F (24°C) |
| Tank heater | 100–200 W titanium, through the float cutoff, set no higher than about 65°F (18°C) |
| Pick everything | First frost forecast, 32°F (0°C) |
| Hard stop | Forecast low 28°F (−2°C) |

---

> **Previous:** [Guide 09 — Troubleshooting](09-troubleshooting.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 11 — Build Guide](11-build-guide.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
