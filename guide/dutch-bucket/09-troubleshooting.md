# Guide 09 — Troubleshooting
## Symptom, Cause, and Fix for Dutch Bucket Rows, Zone B, and Zone C

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [How to Use This Guide](#how-to-use-this-guide)
  - [Three Questions First](#three-questions-first)
  - [Master Decision Tree](#master-decision-tree)
- [Wilting](#wilting)
  - [Morning Wilt Versus Afternoon Wilt](#morning-wilt-versus-afternoon-wilt)
  - [Wilt Decision Tree](#wilt-decision-tree)
  - [Wilt Table](#wilt-table)
- [Pump Did Not Run](#pump-did-not-run)
  - [Missed-Cycle Alert Response](#missed-cycle-alert-response)
  - [Stuck-OFF Causes](#stuck-off-causes)
  - [Pump Runs Without Stopping](#pump-runs-without-stopping)
- [Drippers and Supply](#drippers-and-supply)
  - [Clogged Drippers](#clogged-drippers)
  - [Uneven Flow Along a Row](#uneven-flow-along-a-row)
  - [Leaks and Pops](#leaks-and-pops)
- [Runoff Problems](#runoff-problems)
  - [Runoff Too Low](#runoff-too-low)
  - [Runoff Too High](#runoff-too-high)
- [Drainage Problems](#drainage-problems)
  - [Siphon Elbow Will Not Drain](#siphon-elbow-will-not-drain)
  - [Rail Backing Up](#rail-backing-up)
  - [Drainage Decision Tree](#drainage-decision-tree)
- [Solution Problems](#solution-problems)
  - [EC Creep](#ec-creep)
  - [EC Falling Fast](#ec-falling-fast)
  - [pH Rising Fast](#ph-rising-fast)
  - [Phosphorus Lockout at High pH](#phosphorus-lockout-at-high-ph)
  - [Hot Solution](#hot-solution)
  - [Cloudy, Slimy, or Smelly Tank](#cloudy-slimy-or-smelly-tank)
- [Fruit and Plant Problems](#fruit-and-plant-problems)
  - [Blossom-End Rot](#blossom-end-rot)
  - [Flowers Drop, No Fruit Set](#flowers-drop-no-fruit-set)
  - [Leaf Symptoms](#leaf-symptoms)
  - [Fruit Defects](#fruit-defects)
- [Structure Problems](#structure-problems)
- [Electrical and Alert Problems](#electrical-and-alert-problems)
- [Meter Problems](#meter-problems)
- [Zone B Problems](#zone-b-problems)
- [Zone C Problems](#zone-c-problems)
- [When to Start Over](#when-to-start-over)
- [Quick Reference](#quick-reference)

## How to Use This Guide

Most Dutch bucket problems come down to one thing: **water is not reaching a root, or is not leaving it.** Start with water, then the solution, then the plant.

### Three Questions First

1. **Is it one bucket, one row, or everything?**
   - One bucket: a dripper, its spaghetti line, or its elbow.
   - One row: that row's main, its rail, or the bypass setting.
   - Everything: the pump, timer, power, float, or tank solution.
2. **When did it start?** After a hot day, a tank change, a storm, a power cut, or a new batch of perlite?
3. **What do the numbers say?** Tank EC, pH, solution temperature, runoff %, and runoff EC. Read them before you change anything.

Change **one thing at a time** and wait a day before you judge it. The perlite and the bucket reserve slow everything down, in both directions.

### Master Decision Tree

```mermaid
flowchart TD
    A["Something looks wrong"] --> B{"One bucket,<br/>one row, or all?"}
    B -- "One bucket" --> C["Check its 2 drippers<br/>with a catch-cup,<br/>then its elbow"]
    B -- "One row" --> D["Check that row's main,<br/>its rail fall,<br/>and the bypass"]
    B -- "All buckets" --> E{"Did the pump<br/>run on schedule?"}
    E -- "No" --> F["Go to<br/>Pump Did Not Run"]
    E -- "Yes" --> G{"Tank EC, pH,<br/>temperature in range?"}
    G -- "No" --> H["Go to<br/>Solution Problems"]
    G -- "Yes" --> I{"Runoff 10-20%,<br/>gap within +0.5?"}
    I -- "No" --> J["Go to<br/>Runoff Problems"]
    I -- "Yes" --> K["Plant problem:<br/>pests, disease, heat.<br/>See Guide 07 and 10"]
```

---

[↑ Back to TOC](#table-of-contents)

## Wilting

Wilting is the symptom you will see most. **When** it happens tells you **why**.

### Morning Wilt Versus Afternoon Wilt

| Pattern | What it means |
|---------|---------------|
| **Wilted in the morning**, before 09:00, after a cool night | **Roots or supply.** The plant could not refill overnight. A missed cycle, a dry bucket, a blocked elbow drowning the roots, or root rot |
| **Wilts in the afternoon, recovers by evening** | **Heat.** Leaves lose water faster than even healthy roots can pull it. Normal for a few days a summer; worrying if every day |
| Afternoon wilt that is **worse each day** and recovers less | **Turning into a root problem.** Check roots, solution temperature, and runoff EC now |
| One vine wilts, its neighbors stand | **That bucket.** Drippers, line, or elbow |
| A whole row wilts | That row's main, or the bypass starving it |
| Everything wilts at once | Pump, timer, power, float, or a very salty root zone |

### Wilt Decision Tree

```mermaid
flowchart TD
    A["Plant wilting"] --> B{"Time of day?"}
    B -- "Morning, before 09:00" --> C{"Perlite under<br/>the drippers wet?"}
    C -- "Dry" --> D{"Other buckets<br/>dry too?"}
    D -- "Yes" --> E["Missed cycles.<br/>See Pump Did Not Run"]
    D -- "No" --> F["Dripper or line blocked.<br/>Catch-cup both,<br/>swap and hand-water"]
    C -- "Wet, or water standing" --> G{"Water standing<br/>above the reserve?"}
    G -- "Yes" --> H["Elbow or rail blocked.<br/>See Drainage Problems"]
    G -- "No" --> I["Check roots:<br/>brown and slimy?<br/>See Guide 07 Pythium"]
    B -- "Afternoon, recovers by evening" --> J{"Air above<br/>90°F (32°C)?"}
    J -- "Yes" --> K["Heat. Shade cloth,<br/>5-minute cycles,<br/>check solution temp"]
    J -- "No" --> L["Check runoff %<br/>and runoff EC gap"]
    B -- "Afternoon, does not recover" --> M["Root or wilt disease.<br/>See Guide 07"]
```

### Wilt Table

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| All plants limp at 08:00, perlite dry | Pump did not run overnight or this morning | Restore the pump. Hand-water 1–2 qt (1–2 L) of tank solution per bucket. See [Pump Did Not Run](#pump-did-not-run) |
| One plant limp at 08:00, perlite dry by its stem | Both drippers clogged or line pulled off its barb | Swap the drippers, push the line home, hand-water that bucket |
| One plant limp, perlite soggy, water above the perlite | Blocked elbow; roots drowning | Lift the bucket, clear the elbow. See [Siphon Elbow Will Not Drain](#siphon-elbow-will-not-drain) |
| One plant wilts in the afternoon, then each morning too; lower stem streaked brown | Wilt disease | See [Guide 07 — Wilts and Root Disease](07-pests-and-disease.md#wilts-and-root-disease) |
| Whole row droops in the afternoon, other row fine | That row's main under-fed, or the bypass open too far | Catch-cup the far drippers on that row. Close the bypass a little |
| Every plant droops at 15:00 on a 95°F (35°C) day, fine by 20:00 | Heat | Shade cloth, 5-minute summer cycles, solution below 77°F (25°C). See [Guide 10](10-climate-management.md) |
| Droop worsens over a week of heat; runoff EC well above tank | Salt building in the perlite | Leach. See [Guide 02 — Leaching With Extra Cycles](02-nutrient-solution.md#leaching-with-extra-cycles) |
| Droop worsens; roots brown, slimy, sour | Pythium root rot | See [Guide 07 — Wilts and Root Disease](07-pests-and-disease.md#wilts-and-root-disease) |
| Young transplant droops for 2–3 days | Root block not yet into the perlite | Both drippers on the block for 7–10 days; 30–40% cloth for a week |

---

[↑ Back to TOC](#table-of-contents)

## Pump Did Not Run

The main risk in this system. On a 90–100°F (32–38°C) afternoon, the perlite and the 1 in (25 mm) reserve last **6–12 hours**. The missed-cycle alert fires after **2 scheduled cycles** with no pump draw.

### Missed-Cycle Alert Response

```mermaid
flowchart TD
    A["Missed-cycle alert"] --> B{"Tank above the<br/>20 US gal line?"}
    B -- "No" --> C["Float cut the pump.<br/>Look for a leak or<br/>popped line. Refill"]
    B -- "Yes" --> D{"Smart plug on?<br/>GFCI not tripped?"}
    D -- "Plug off or<br/>GFCI tripped" --> E["Reset. Find why:<br/>wet box, failing pump,<br/>plug schedule"]
    D -- "Both on" --> F{"Timer display<br/>and program OK?"}
    F -- "No" --> G["Reprogram or swap<br/>the timer"]
    F -- "Yes" --> H{"Pump runs when<br/>plugged in directly<br/>to the GFCI?"}
    H -- "No" --> I["Pump failed or<br/>intake blocked.<br/>Clean or replace"]
    H -- "Yes" --> J["Float switch or its<br/>plug failed.<br/>Test and replace"]
    C --> K["Run one cycle by hand.<br/>Watch both rails return"]
    E --> K
    G --> K
    I --> K
    J --> K
```

If you cannot restore the pump within a few hours on a hot day, hand-water each bucket with **1–2 qt (1–2 L)** of tank solution every 2–3 hours. Never bypass the float to get the pump running: fix the level instead.

### Stuck-OFF Causes

| Cause | Sign | Fix |
|-------|------|-----|
| Tank fell to 20 US gal (76 L) | Float down, pump silent, tank low | Refill. Then find why: heat-wave use, a leak, a split line, a rail outlet missing the tank |
| GFCI tripped | GFCI button out | Reset. If it trips again, unplug each device in turn to find the fault. Never replace it with a plain outlet |
| Smart plug off | App shows off; app schedule or firmware update | Turn off any schedule in the plug app. It must stay **on** all the time |
| Timer lost its program | Blank or flashing display after a power cut | Reprogram. Replace the backup battery |
| Timer switch worn | Clicks but no power out | Replace the timer |
| Pump seized or burned | Hums, hot, or silent on direct power | Clean the impeller. Replace if it does not run |
| Pump intake blocked | Runs, but little or no flow | Clean the intake screen. Look for perlite or a bag in the tank |
| Float jammed down | Tank full, pump silent | Free it. Clear roots or algae around it |
| Float wiring fault | Tank full, float up, pump silent | Test with a meter; replace |

### Pump Runs Without Stopping

Low risk to the plants: the buckets keep draining through their elbows. The risks are a dry-running pump and a warm tank.

| Cause | Sign | Fix |
|-------|------|-----|
| Timer stuck ON or set wrong | Pump runs between cycles | Reprogram or replace the timer |
| Timer on manual override | Override light on | Return to auto |
| Pump plugged in past the timer | — | Rewire in the order in [Guide 13](13-automation.md) |

If the pump ran a long time and the tank is low, look for spray from a popped line. The float cuts the pump at 20 US gal (76 L) to stop it running dry; the missed-cycle alert then fires.

---

[↑ Back to TOC](#table-of-contents)

## Drippers and Supply

### Clogged Drippers

| Symptom | Cause | Fix |
|---------|-------|-----|
| One dripper more than 15% below the row average | Partial clog: scale, slime, grit | Swap in a spare; clean at the bench. See [Guide 03 — Cleaning a Clogged Dripper](03-water-quality.md#cleaning-a-clogged-dripper) |
| White crust at the outlet | Scale from hard water or pH above 6.5 | Vinegar soak. Hold pH at 5.8–6.2 |
| Green slime | Light on the lines or tank | Opaque lines, tank lid, cover any clear parts |
| Brown jelly | Bacterial slime, warm stale tank | Change the tank sooner; keep it under 77°F (25°C) |
| Orange sludge | Iron from well water | See [Guide 03 — Well Water](03-water-quality.md#well-water) |
| White grit | Perlite dust | Rinse new perlite. Clean the intake and filter |
| Roots in the outlet | Dripper laid on the perlite | Stake the dripper just above the perlite |
| Many drippers falling slowly over weeks | System-wide scale or slime | Monthly mains flush; check pH and mixing order; full clean at season end |

### Uneven Flow Along a Row

| Symptom | Cause | Fix |
|---------|-------|-----|
| Far drippers weaker than near ones | Bypass too open; pump lift too high | Close the bypass until the far drippers match. Mark the handle |
| One row weaker than the other | Uneven split at the tee, or a kink in one main | Check the main for kinks. Add a ½ in valve per row at Tier 2+ to balance |
| All drippers weak after a few weeks | In-line filter or intake screen clogged | Clean both |
| Drippers keep dribbling after the pump stops | Non-PC drippers, or diaphragms failed | Use PC drippers. Replace worn ones |
| Far end of main sputters with air | Main drains between cycles | PC drippers should hold it. Check the end closure is tight |

### Leaks and Pops

| Symptom | Cause | Fix |
|---------|-------|-----|
| Spaghetti line blown off a barb | Pressure with bypass closed; old line | Push back on; trim the end. Open the bypass slightly |
| Main split | Sun-damaged poly; frost | Cut out and fit a coupling. Store mains indoors in winter |
| Wet ground under a rail joint | Joint not cemented, or end cap knocked | Re-seat or re-cement. End caps are push-fit and stay unglued |
| Tank drops faster than plants could drink | Any leak, or a rail outlet missing the tank | Walk the whole loop during a cycle |

---

[↑ Back to TOC](#table-of-contents)

## Runoff Problems

Target: **10–20%** of each cycle. Measure with the method in [Guide 01 — How to Measure Runoff](01-dutch-bucket-basics.md#how-to-measure-runoff).

### Runoff Too Low

Under 10%, and worse in summer. This is the one that hurts.

| Cause | Sign | Fix |
|-------|------|-----|
| Plants grew and the weather warmed | Midsummer, schedule unchanged since May | Add 1 minute, up to 5. Then 60 → 30-minute interval |
| Partly clogged drippers | Catch-cup below the row average | Clean or swap |
| Perlite channelling (water runs down one path) | Dry patches in the perlite; runoff arrives fast and stops | Move drippers 2–3 in (5–8 cm) from the stem, on opposite sides. Rake the top inch |
| Root mat filling the bucket | Late season, roots circling the base | Normal by August. Run 5-minute cycles |
| Measured wrong | Bucket moved off the rail mid-cycle; jug not under the spigot for 15 min | Repeat the test |

Low runoff in summer drives EC creep and blossom-end rot. Fix it before chasing either.

### Runoff Too High

Over 20%.

| Cause | Sign | Fix |
|-------|------|-----|
| Young plants, cool weather | May, small vines | Take 1 minute off, down to 3. Above 20% at 3 minutes is acceptable while plants are small |
| Cloudy run | Week of rain | Leave it. Drop to 3 minutes for a long spell |
| Elbow pushed out or broken | That bucket alone runs a lot; reserve gone | Refit the elbow. See [Guide 05 — Siphon Elbow Installation](05-growing-media.md#siphon-elbow-installation) |
| Dripper diaphragm torn | One dripper far above the rest | Replace it |
| Perlite settled, fines washed out | Low perlite level, fast drain | Top up with rinsed perlite |

---

[↑ Back to TOC](#table-of-contents)

## Drainage Problems

### Siphon Elbow Will Not Drain

**Signs:** solution stands above the 1 in (25 mm) reserve after the cycle ends. The perlite surface stays shiny. Water spills over the rim. The bucket smells sour.

| Cause | Fix |
|-------|-----|
| Roots grown into the elbow | Lift the bucket, tip out the reserve, reach down and pull the roots from the elbow. Cut them flush |
| Perlite or fines packed around the elbow mouth | Clear them. Put a handful of LECA or a mesh square around the elbow |
| Elbow turned or fitted wrong | Refit it so the open end points **straight up**, per [Guide 05](05-growing-media.md#siphon-elbow-installation) |
| Drain hole sitting on the rail pipe, not in its hole | Re-seat the bucket so its spigot drops into the rail hole |
| Rail under the bucket full | See [Rail Backing Up](#rail-backing-up) |

A bucket that stood waterlogged for a day may lose root tips. Clear it, then watch that vine for pythium for two weeks.

### Rail Backing Up

**Signs:** runoff spills out of the rail holes around the bucket spigots, the rail stays full after a cycle, or the first buckets from the outlet end sit in water.

| Cause | Fix |
|-------|-----|
| Rail sagging between supports | Add or shim supports. About every 32 in (81 cm) |
| Rail level or uphill toward the tank | Reset the fall: 1:100, about 1 in over 8 ft, high (west) end capped, low (east) end at the tank |
| Support sunk after rain | Reset on a paver or a wider base |
| Root mat in the rail | Lift the buckets, pull the end cap, flush with a hose from the high end. Snake it if needed |
| Outlet tail blocked or kinked | Clear it. Keep the outlet above the tank's full line so it never runs uphill |
| Leaves or debris at the outlet | Fit a screen over the tank inlet, not inside the rail |

### Drainage Decision Tree

```mermaid
flowchart TD
    A["Water standing<br/>in a bucket"] --> B{"Rail under it<br/>full after the cycle?"}
    B -- "Yes" --> C{"All buckets on<br/>that row affected?"}
    C -- "Yes" --> D["Check outlet tail,<br/>then rail fall<br/>with a level"]
    C -- "No, just the<br/>low spot" --> E["Sag between supports.<br/>Shim or add a support"]
    B -- "No, rail dry" --> F["Elbow or drain hole<br/>blocked. Lift bucket,<br/>clear roots and perlite"]
    D --> G["Flush rail from the<br/>high (west) end"]
```

---

[↑ Back to TOC](#table-of-contents)

## Solution Problems

### EC Creep

The tank EC rises day after day even though you top up with plain water.

| Cause | Sign | Fix |
|-------|------|-----|
| Plants drink water faster than salts | Summer; EC up 0.1–0.3 a day | Top up with plain water only. Change on time: 7–10 days in summer |
| Salts flushed back from the perlite | Runoff EC gap above +0.5; EC jumps after a leach | Leach, then change the tank |
| Hard source water | Source EC above 0.5 | Use the low end of the EC range; mix with rainwater or RO. See [Guide 03 — Source EC Bands](03-water-quality.md#source-ec-bands) |
| Topping up with nutrient stock out of habit | EC above the combination cap | Read EC **before** each top-up. Plain water if EC is at or above target |
| Evaporation from an open tank | Lid off, tank in sun | Lid on. Shade the tank |

Stay at or below the combination cap: **EC 3.0** for tomato with pepper or eggplant. See [Guide 02 — Tank EC by Crop Combination](02-nutrient-solution.md#tank-ec-by-crop-combination).

### EC Falling Fast

| Cause | Sign | Fix |
|-------|------|-----|
| Plants feeding hard (fruit load) | EC down 0.2+ a day with normal water use | Raise by doses. See [Guide 02 — Raising EC in a Running Tank](02-nutrient-solution.md#raising-ec-in-a-running-tank) |
| Rain into the tank or rails | After storms | Keep the lid on. Cover the rail outlets. See [Guide 10 — Rain Dilution](10-climate-management.md#rain-dilution) |
| Runoff EC more than 0.5 below the tank | Plants taking salts faster than water | Raise toward the cap in 0.2 steps |

### pH Rising Fast

pH rising 0.2–0.5 a day is normal for a fruiting summer tank.

| Cause | Fix |
|-------|-----|
| Nitrate uptake by fast vines | Correct daily in the morning with 0.1–0.25 ml pH Down per US gal (0.03–0.07 ml/L) |
| Hard water | Pre-acidify top-up water. See [Guide 03 — Hard Water and pH Creep](03-water-quality.md#hard-water-and-ph-creep) |
| Old pH meter reading low | pH 7.0 buffer check |
| More than 1.0 a day | Change the tank. Check for limestone gravel, concrete, or a cement-lined tank touching the solution |

### Phosphorus Lockout at High pH

When the tank sits above **pH 6.5** for days, phosphorus combines with calcium and drops out of solution. Iron and manganese go the same way.

| Symptom | What you see |
|---------|--------------|
| Phosphorus short | Older leaves dull, dark blue-green, purple undersides and veins; slow growth; poor flowering |
| Iron short | Youngest leaves yellow between green veins |
| In the tank | White sludge on the tank floor; white crust on drippers |

**Fix:**

1. Bring pH back to **5.8–6.2** in steps of no more than 0.3 a day.
2. If the tank held high pH for more than 3–4 days, do a full change: the dropped-out phosphorus will not redissolve easily.
3. Clean the drippers that crusted.
4. Purple leaves in **cold** spring weather (nights under 55°F, 13°C) are the same color for a different reason: roots cannot take phosphorus when cold. That clears as it warms. Check pH first.

### Hot Solution

| Reading | Action |
|---------|--------|
| 72–77°F (22–25°C) | Watch |
| **Above 77°F (25°C)** | Shade the tank, add a lid, white wrap, shade the last few feet of rail. See [Guide 10 — Tank and Bucket Temperature](10-climate-management.md#tank-and-bucket-temperature) |
| Above 86°F (30°C) | Root disease is likely. Add insulation; consider a chiller at Tier 3; Hydroguard after the next change |

Do not cut cycles to cool the tank. The plants need the water more.

### Cloudy, Slimy, or Smelly Tank

| Sign | Cause | Fix |
|------|-------|-----|
| White cloudy just after mixing | Calcium and phosphate meeting in concentrate | Wrong mixing order. Change and mix calcium nitrate first, in about half the water |
| Green water | Light reaching the tank | Opaque tank, close-fitting lid, cover the rail inlets |
| Brown, foamy, sour smell | Bacterial growth; root rot | Full change. Check roots. Disinfect between crops |
| Milky after Hydroguard | Normal for a day or two | None |

---

[↑ Back to TOC](#table-of-contents)

## Fruit and Plant Problems

### Blossom-End Rot

A sunken, leathery, black-brown patch at the blossom end of tomatoes, or on the side or bottom of peppers. BER is a **water-delivery** problem far more often than a recipe problem.

```mermaid
flowchart TD
    A["Blossom-end rot"] --> B{"Many plants,<br/>or one or two?"}
    B -- "One or two" --> C["Catch-cup their drippers.<br/>Check their elbows"]
    B -- "Many" --> D{"Any missed cycles<br/>in the last 2-3 weeks?"}
    D -- "Yes" --> E["Cause found.<br/>Check the alert works"]
    D -- "No" --> F{"Runoff under 10%,<br/>or gap above +0.5?"}
    F -- "Yes" --> G["Add minutes.<br/>Leach"]
    F -- "No" --> H{"Tank EC above<br/>the 3.0 cap?"}
    H -- "Yes" --> I["Plain-water top-ups.<br/>Change the tank"]
    H -- "No" --> J["Heat or variety.<br/>Shade cloth,<br/>round or cherry types"]
```

Fruit already marked will not recover. Pick it. The full cause table is in [Guide 02 — Blossom-End Rot Causes and Fixes](02-nutrient-solution.md#blossom-end-rot-causes-and-fixes).

### Flowers Drop, No Fruit Set

| Cause | Fix |
|-------|-----|
| Days above about 86–90°F (30–32°C) | 40% shade cloth. Heat-set varieties |
| Nights above about 75°F (24°C) | Heat-set varieties; wait for cooler nights |
| No pollination (tomato) | Tap the flower trusses at midday, or use an electric toothbrush on the truss stem |
| Too much nitrogen early | Leafy, thick stems, no flowers: move to the fruiting EC and recipe |
| Bee-pollinated cucumber, no bees | Hand-pollinate, or grow parthenocarpic types |
| Too little light | Spring, fall, or under cloth on cloudy days: take the cloth off |

More detail: [Guide 06 — When Fruit Will Not Set](06-crops.md#when-fruit-will-not-set).

### Leaf Symptoms

| Symptom | First suspect | Check |
|---------|---------------|-------|
| Yellow between veins, **old** leaves | Magnesium | EC and the Epsom dose. [Guide 02](02-nutrient-solution.md#magnesium-deficiency-in-tomatoes) |
| Yellow between veins, **new** leaves | Iron, from pH above 6.5 | pH |
| Purple undersides, dark leaves | Phosphorus: high pH or cold roots | pH, night temperatures |
| Brown, crispy leaf edges | High EC or salt in the perlite | Runoff EC gap |
| Upward leaf roll, plant fine | Heat, strong sun | None, or shade cloth |
| Whole leaves yellowing from the bottom | Nitrogen short, or normal aging under a heavy fruit load | EC; strip lower leaves |
| Spots, rings, fuzz | Disease | [Guide 07 — Foliar Disease](07-pests-and-disease.md#foliar-disease) |
| Stippling, webbing | Mites | [Guide 07 — Pests](07-pests-and-disease.md#pests) |

### Fruit Defects

| Defect | Cause | Fix |
|--------|-------|-----|
| White or tan papery patch on the sunny side | Sunscald | Keep the leaves above the fruit; shade cloth |
| Cracks around the shoulder | Uneven water: a dry spell then heavy watering | Keep cycles steady; pick at breaker stage after rain |
| Green or yellow shoulders that never ripen | Heat and sun on the shoulders | Shade cloth; keep leaf cover |
| Hollow, light fruit | Poor pollination; heat | Tap trusses; heat-set varieties |
| Bitter cucumbers | Water stress; heat | Steady cycles; pick young |
| Curled, misshapen cucumbers | Poor pollination or water stress | Check drippers; pick misshapen fruit early |

---

[↑ Back to TOC](#table-of-contents)

## Structure Problems

| Symptom | Cause | Fix |
|---------|-------|-----|
| Trellis wire sagging more than about 2 in (5 cm) | Fruit load; turnbuckle loose; post leaning | Tighten the turnbuckle. Check the post and its knee braces |
| Post leaning after a storm | Gravel base loosened; wind on the shade cloth | Re-tamp or re-set in concrete. Take the cloth off before gusts of 35–40 mph (56–64 km/h) |
| Vines slipping down the twine | Clips missing; heavy trusses | Clip every 8–12 in (20–30 cm). Twine around the stem clockwise as you look down |
| Twine broke | UV-damaged twine | Use UV-stable polypropylene twine. Replace frayed lengths |
| Buckets tilt or rock | Rail support sunk | Re-shim. Check the spigot is in its hole |
| Shade cloth flapping or torn | Clips pulled out; no bracing | Re-clip every 12–24 in (30–61 cm). Add bracing. See [Guide 10 — Wind Loading on Tall Vines](10-climate-management.md#wind-loading-on-tall-vines) |

---

[↑ Back to TOC](#table-of-contents)

## Electrical and Alert Problems

| Symptom | Cause | Fix |
|---------|-------|-----|
| Missed-cycle alert every morning, pump fine | Alert window starts before the first cycle | Align the alert window with the timer's day window |
| No alert when you test it | Notification off; plug offline; wrong threshold | Check the app; set the threshold below the pump's draw; test again. See [Guide 13 — Monthly Test](13-automation.md#monthly-test) |
| Alert fires during a tank change | Expected | Clear it after you restore the timer |
| Smart plug offline | Wi-Fi drop at the box | Move the router or add an extender. An offline plug cannot alert |
| GFCI trips in rain | Water in the box or a plug connection | Dry it. Use an in-use (bubble) cover and drip loops |
| Pump draw shown far below 25 W | Intake blocked; pump failing | Clean; replace if it stays low |

---

[↑ Back to TOC](#table-of-contents)

## Meter Problems

| Symptom | Cause | Fix |
|---------|-------|-----|
| pH reading drifts and will not settle | Dirty or aging probe | Clean, recalibrate, replace after 1–2 seasons |
| pH 7.0 buffer reads 7.3 | Needs calibration | Two-point calibration |
| pH reads near 7 in every sample | Probe dried out | Soak in storage solution 24 h; often dead |
| EC reads 0 in a known solution | Battery; dirty or dry contacts | New battery; clean the probe |
| EC differs from the 1.413 standard | Calibration drift | Calibrate. Check ATC is on |
| Readings in the tank and a cup disagree | Tank not mixed | Read from a cup after a cycle or bypass stir |

See [Guide 03 — Meters and Calibration](03-water-quality.md#meters-and-calibration).

---

[↑ Back to TOC](#table-of-contents)

## Zone B Problems

| Symptom | Cause | Fix |
|---------|-------|-----|
| White fuzz on the coco at the stem base | Mold, or root hairs | Root hairs vanish when misted. Mold stays: more air, less water, thinner sowing |
| Seeds not germinating | Old seed; coco too wet or dry; too cold | Fresh seed; blackout lid at 64–72°F (18–22°C) for 2–4 days |
| Long, pale, falling over | Blackout too long or too little light | Uncover on time. Move to a brighter tier |
| Crisp, scorched tops in July | Too much sun and heat on the top tier | 40% cloth June to August (SA: December to February). Fast crops to lower tiers |
| Sunflower hulls stuck on leaves | Normal | Mist and brush off; weight the tray during blackout |
| Pea or sunflower yellowing on a long grow | Plain water only | EC 0.4–0.8 mS/cm for those crops only |

---

[↑ Back to TOC](#table-of-contents)

## Zone C Problems

| Symptom | Cause | Fix |
|---------|-------|-----|
| Radish all leaves, no root | Too much nitrogen; too crowded; heat | Thin to 1¼ in (3 cm). Feed lighter. Sow in spring and fall, not midsummer |
| Woody, split radish | Left too long | Pick at 25–35 days |
| Forked carrots | Stones, clumps, or uneven mix | Sieve the mix; no garden soil |
| Hairy carrots | Overfeeding; EC too high | Stay at or below EC 2.0 |
| Small beets | Not thinned | Thin to 4 in (10 cm) |
| Bags dry by afternoon | Small bag in heat | Water twice a day in summer; saucers |
| White crust on the coco | Salt build-up | Flush with plain water at pH 6.0 until runoff EC falls |

---

[↑ Back to TOC](#table-of-contents)

## When to Start Over

Sometimes a fix costs more than a restart.

| Situation | Restart |
|-----------|---------|
| A confirmed wilt disease (bacterial, fusarium, verticillium) | Remove that plant and its perlite to the trash. Disinfect the bucket and elbow. Watch its neighbors |
| Pythium in more than a third of the buckets | Pull the sick plants. Full disinfection of tank, lines, rails. New tank. Hydroguard 24–48 h after any peroxide |
| Tank held pH above 7 for a week | Full change. Clean drippers |
| Runoff EC gap above +1.0 after two leaches | Full change, then two more leaches |
| A heat-wave failure that cooked roots | If new white roots appear within a week, keep going. If not, replant if there are 10+ weeks of season left |

---

[↑ Back to TOC](#table-of-contents)

## Quick Reference

| Symptom | Check first |
|---------|-------------|
| Morning wilt | Pump ran? Dripper? Elbow? Roots? |
| Afternoon wilt that recovers | Heat. Shade, 5-minute cycles, solution temperature |
| One bucket bad | Its two drippers, then its elbow |
| One row bad | Its main, its rail, the bypass |
| Missed-cycle alert | Tank level, GFCI, smart plug, timer, pump |
| Runoff under 10% | Add minutes, then shorten the interval |
| Water standing in a bucket | Elbow, then rail fall |
| EC creeping up | Plain-water top-ups; change on time; runoff gap |
| pH above 6.5 for days | Phosphorus and iron lockout: correct and change |
| Blossom-end rot | Missed cycles, low runoff, EC above cap, heat |
| Solution above 77°F (25°C) | Shade and insulate the tank |

| Number | Value |
|--------|-------|
| Stuck-OFF window, hot afternoon | 6–12 hours |
| Missed-cycle alert | No draw for 2 scheduled cycles |
| Tank minimum, float cutoff | 20 US gal (76 L) |
| Dripper flow | About 4.3 fl oz (126 ml) per minute |
| Runoff target | 10–20% |
| Leach at | Gap more than +0.5 |
| pH window | 5.8–6.2 |
| EC cap, tomato with pepper or eggplant | 3.0 |
| Hand-water in an outage | 1–2 qt (1–2 L) per bucket every 2–3 hours |

---

> **Previous:** [Guide 08 — System Maintenance](08-system-maintenance.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 10 — Climate Management](10-climate-management.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
