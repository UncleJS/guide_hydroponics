# Guide 09 — Troubleshooting
## Symptom, Cause, Fix: Decision Charts for a Passive Tote System

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Numbers in this guide follow [Design Constants](../design-constants.md). The zone map is in [zones.md](../../zones.md).

---

## Table of Contents

- [1. How to Use This Guide](#1-how-to-use-this-guide)
- [2. First Checks for Any Problem](#2-first-checks-for-any-problem)
- [3. Wilting](#3-wilting)
  - [Morning Wilt vs Afternoon Wilt](#morning-wilt-vs-afternoon-wilt)
  - [Wilting Decision Chart](#wilting-decision-chart)
- [4. Root Problems](#4-root-problems)
  - [Brown, Slimy Roots](#brown-slimy-roots)
  - [Roots Not Reaching the Solution](#roots-not-reaching-the-solution)
  - [No Air Roots](#no-air-roots)
- [5. EC Problems](#5-ec-problems)
  - [EC Creep](#ec-creep)
  - [EC Falling](#ec-falling)
- [6. pH Problems](#6-ph-problems)
  - [pH Drift Up](#ph-drift-up)
  - [Phosphorus Lockout at High pH](#phosphorus-lockout-at-high-ph)
  - [pH Falling](#ph-falling)
- [7. Leaf Symptoms and Deficiencies](#7-leaf-symptoms-and-deficiencies)
  - [Leaf Symptom Chart](#leaf-symptom-chart)
  - [Symptom Table](#symptom-table)
- [8. Bolting and Tip Burn](#8-bolting-and-tip-burn)
- [9. Fruiting Problems](#9-fruiting-problems)
- [10. Tote, Lid and Water Problems](#10-tote-lid-and-water-problems)
- [11. Seedling and Transplant Problems](#11-seedling-and-transplant-problems)
- [12. Zone B and Zone C Problems](#12-zone-b-and-zone-c-problems)
- [13. When to Start Over](#13-when-to-start-over)
- [14. Quick Reference](#14-quick-reference)

---

## 1. How to Use This Guide

1. Find the symptom in the table of contents.
2. Run the [first checks](#2-first-checks-for-any-problem). Most Kratky problems are heat, pH or EC.
3. Follow the chart or table to a likely cause.
4. Change **one thing at a time**, and log it with the date as yyyy-MM-dd.
5. Give a fix 3–5 days before you judge it. Plants recover slowly.

Kratky has no pump, timer or power, so there is no "pump failed" branch. The usual failures are slow: heat, an over-full tote, a light leak, a long run of high pH, or a tote that ran dry.

[↑ Back to TOC](#table-of-contents)

---

## 2. First Checks for Any Problem

| Check | How | Good | Act |
|-------|-----|------|-----|
| Solution temperature | Probe through a lid gap or the check port, mid-afternoon | 64–72°F (18–22°C) | **At or above 77°F (25°C)** |
| Level | Lift-and-look (greens); dowel through the port (fruiting) | Between first fill and one-third | Below one-third on fruiting: top up |
| EC | Sample cup, calibrated pen | Within the [range in Section 5](#5-ec-problems) | Above the restart line |
| pH | Calibrated pen or drop kit | 5.8–6.2 | Above 6.5 |
| Roots | Lift a greens lid; look through the fruiting port with a torch | White, firm, air roots in the gap | Brown, slimy |
| Smell | Nose at the gap | Earthy or none | Rotten, sour |
| Light | Phone torch inside a dim tote; look for green | Dark | Green film |

If two things are wrong, fix **temperature first**, then pH, then EC.

[↑ Back to TOC](#table-of-contents)

---

## 3. Wilting

### Morning Wilt vs Afternoon Wilt

The time of day tells you where the problem is.

| Pattern | Meaning | Action |
|---------|---------|--------|
| Wilts at 14:00–17:00, **recovers by evening**, upright next morning | **Heat.** Leaves lose water faster than healthy roots can supply it | Shade cloth, skirts, check the solution temperature. Usually no damage |
| **Wilted in the morning** at 07:00, or does not recover by evening | **Roots.** They are rotten, drowned, cooked, or out of water | Check roots, level and temperature today |

Morning wilt that does not recover means roots. Treat it as urgent.

### Wilting Decision Chart

```mermaid
flowchart TD
    S(["Plant wilting"]) --> T{"When?"}
    T -->|"Afternoon only,<br/>upright by morning"| H["Heat stress"]
    H --> H1["Shade on when highs<br/>hold above 85°F (29°C).<br/>West and south skirts"]
    T -->|"Wilted in the morning,<br/>or does not recover"| L{"Level below the<br/>root tips?"}
    L -->|Yes| L1["Tote ran low.<br/>Top up to at most half depth.<br/>Check every 2–3 days"]
    L -->|No| R{"Roots brown<br/>and slimy?"}
    R -->|Yes| R1["Pythium root rot.<br/>See Section 4 and Guide 07"]
    R -->|No| W{"Solution at or<br/>above 77°F (25°C)?"}
    W -->|Yes| W1["Roots short of oxygen.<br/>Shade, foam wrap, white tote,<br/>move off dark paving"]
    W -->|No| D{"Was the tote<br/>refilled high?"}
    D -->|Yes| D1["Air roots drowned.<br/>Siphon down to the<br/>current water roots"]
    D -->|No| E{"EC above the<br/>restart line?"}
    E -->|Yes| E1["Salt stress.<br/>Plain pH water top-up<br/>or restart"]
    E -->|No| X["Check stem for damage,<br/>borers, cutworms,<br/>or a cut tie"]
```

[↑ Back to TOC](#table-of-contents)

---

## 4. Root Problems

### Brown, Slimy Roots

| Cause | Sign | Fix |
|-------|------|-----|
| Pythium root rot | Brown, slimy, outer layer slips off; rotten smell | Cool the tote. Scrap it if more than half the roots are gone ([Guide 07](07-pests-and-disease.md#3-pythium-and-root-rot)) |
| Solution too warm | Above 77°F (25°C) for days | Shade, foam wrap, skirts |
| Air roots drowned | Refilled to the first-fill line | Siphon down. Never refill above half depth |
| Algae coating | Green slime on roots | Close the light leak |
| Nutrient staining | Tan color, but firm and white inside | Not a problem |

**Peroxide is never dosed into a live tote.** It cleans empty totes only.

```mermaid
flowchart TD
    A["Roots not white"] --> B{"Pinch a root.<br/>Outer layer slides off?"}
    B -->|"No, firm and<br/>white inside"| C["Staining. No action"]
    B -->|Yes| D{"Rotten smell or<br/>cloudy solution?"}
    D -->|Yes| E{"Over half<br/>the roots?"}
    E -->|Yes| F["Scrap the tote.<br/>Harvest usable leaves.<br/>Clean with bleach"]
    E -->|No| G["Cool the tote now.<br/>Hydroguard with next top-up.<br/>Watch for new white tips"]
    D -->|No| H{"Green slime?"}
    H -->|Yes| I["Light leak.<br/>Wrap, tape, cap"]
    H -->|No| G
```

### Roots Not Reaching the Solution

| Cause | Sign | Fix |
|-------|------|-----|
| First fill too low | Gap between pot bottom and solution at planting | Fill until the solution touches the bottom ½ in (13 mm) of the pot |
| Plug too short | Roots not out of the plug at transplant | Transplant when roots show at the base of the plug |
| Level fell faster than roots grew | Young plants in heat | Raise the level to touch the pot. This is the only time a higher level is right: **before** air roots form |

### No Air Roots

Air roots grow in the gap when the level falls. If the gap stays wet, there are none.

| Cause | Fix |
|-------|-----|
| Tote topped up too high, too often | Follow the one-third / one-half rule ([Guide 08](08-system-maintenance.md#4-top-up-procedure)) |
| Lid sweating heavily into the gap | Normal in cool mornings. Not a problem |
| Plant too young | Air roots form from week 2–3 |

[↑ Back to TOC](#table-of-contents)

---

## 5. EC Problems

### EC Creep

EC rises in every Kratky tote, because plants drink water faster than they take up salts. Some rise is normal.

| Tote | Fill EC | Normal rise | Restart line |
|------|---------|-------------|--------------|
| Lettuce | 1.0–1.2 | Up to about 0.6 | About 2.4 |
| Other greens | 1.2–1.6 | Up to about 0.6 | About 2.4 |
| Tomato | 2.0–2.5 (2.2 default) | Up to about 1.0 | About 3.5 |
| Pepper | 2.0–2.2 | Up to about 0.8 | About 3.0 |

```mermaid
flowchart TD
    A["EC higher than<br/>last week"] --> B{"Greens or fruiting?"}
    B -->|Greens| C{"Above about 2.4?"}
    C -->|Yes| C1["Harvest. Restart<br/>the tote"]
    C -->|No| C2{"Level below<br/>one-third?"}
    C2 -->|Yes| C3["Plain pH water<br/>to at most half depth"]
    C2 -->|No| C4["Normal creep.<br/>Leave it"]
    B -->|Fruiting| F{"More than about<br/>1.0 above fill EC?"}
    F -->|Yes| F1{"Above the<br/>restart line?"}
    F1 -->|Yes| F2["Restart: siphon, refill to<br/>current water roots at half EC,<br/>never above half depth"]
    F1 -->|No| F3["Next top-up is<br/>plain pH-adjusted water"]
    F -->|No| F4["Normal. Next top-up<br/>at half the fill EC"]
```

| Cause of fast creep | Fix |
|--------------------|-----|
| Heat wave: plants drink more water | Shade. Expect it in July and August |
| Top-ups at full EC | Always half the fill EC for fruiting; plain water when high |
| Hard source water | Check your water's baseline EC ([Guide 03](03-water-quality.md#2-baseline-ec-and-ph-of-your-water)). Count it in the fill |
| Meter drift | Calibrate with 1.413 |

### EC Falling

EC falling in a Kratky tote is unusual.

| Cause | Fix |
|-------|-----|
| Rain got in | Seat the lid; tape the seam; check the port cap |
| Large, fast-growing plant late in a long crop | Fruiting: half-EC top-up is due. Greens: harvest |
| Meter | Calibrate |

[↑ Back to TOC](#table-of-contents)

---

## 6. pH Problems

### pH Drift Up

pH drifts up 0.1–0.3 a week as plants take up nitrate. It is normal and expected.

| Reading | Action |
|---------|--------|
| 5.8–6.2 | Nothing |
| 6.2–6.5 | Watch. Set the next fruiting top-up at 5.6–5.8 |
| Above 6.5 | Correct with pH Down at 0.1–0.25 ml per US gal (0.03–0.07 ml/L), pre-diluted 1:10. 0.3 or less at a time. Stir, wait 5 minutes, measure |

### Phosphorus Lockout at High pH

Above pH 6.5, iron and manganese lock out first: pale new leaves with green veins. If pH stays high (about 7.0 and up), phosphorus and calcium also come out of solution as calcium phosphate. You may see:

- A fine white film or grit on the tote floor and on roots.
- Dull, dark leaves with a purple or bronze tinge underneath, slow growth.
- In tomato, poor flowering and fruit set.

| Step | Action |
|------|--------|
| 1 | Check the pen against pH 7.0 buffer |
| 2 | Bring pH down to 6.0 in steps of 0.3 or less, a day apart |
| 3 | Fruiting: the next top-up at half EC, pH 5.6–5.8, replaces what precipitated |
| 4 | Greens near harvest: harvest |
| 5 | Next fill: check weekly so it never gets there |

Purple undersides in April with pH fine are usually cold solution, not lockout. They pass as the tote warms.

```mermaid
flowchart TD
    A["Pale or purple leaves"] --> B{"pH above 6.5?"}
    B -->|Yes| C{"New leaves pale,<br/>veins green?"}
    C -->|Yes| C1["Iron lockout.<br/>Lower pH in small steps"]
    C -->|No| C2{"Dark leaves, purple<br/>undersides, white grit?"}
    C2 -->|Yes| C3["Phosphorus lockout.<br/>Lower pH, then a<br/>half-EC top-up"]
    C2 -->|No| C1
    B -->|No| D{"Solution under<br/>60°F (16°C)?"}
    D -->|Yes| D1["Cold. Passes<br/>as it warms"]
    D -->|No| D2["Check EC and<br/>the symptom table"]
```

### pH Falling

Rare in Kratky.

| Cause | Fix |
|-------|-----|
| Too much pH Down | Add pH Up a few drops at a time, pre-diluted |
| Root rot (decay can acidify) | Check roots |
| Rainwater top-ups | Rainwater has almost no buffer. Mix with tap water |

[↑ Back to TOC](#table-of-contents)

---

## 7. Leaf Symptoms and Deficiencies

### Leaf Symptom Chart

Check pH and EC first. Most "deficiencies" in a Kratky tote are pH or EC problems, not a missing element.

```mermaid
flowchart TD
    A["Yellow leaves"] --> B{"Which leaves?"}
    B -->|"New, top"| C{"Veins stay green?"}
    C -->|Yes| C1["Iron. pH above 6.5"]
    C -->|No| C2["Sulfur or calcium.<br/>Check the recipe"]
    B -->|"Old, bottom"| D{"Pattern?"}
    D -->|"All over"| D1["Nitrogen. Long crop.<br/>Fruiting: half-EC top-up.<br/>Greens: harvest"]
    D -->|"Between veins"| D2["Magnesium.<br/>Check Epsom went in"]
    D -->|"Edges brown"| D3["Potassium,<br/>or EC too high"]
```

### Symptom Table

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Pale new leaves, green veins | pH above 6.5, iron lockout | Lower pH to 5.8–6.2 |
| Old leaves yellow all over | Nitrogen running low late in a long crop | Fruiting: half-EC top-up. Greens: harvest |
| Yellow between veins on old leaves | Magnesium short | Check the Epsom went in. Check pH |
| Brown, crisp leaf edges, dark green leaves | EC too high after a hot spell | Plain pH water top-up within the half-depth rule |
| Brown edges on old leaves, weak stems | Potassium short, or high EC | Check EC first |
| Purple undersides, slow growth | Cold solution in spring, or phosphorus lockout at high pH | Check temperature and pH |
| Lettuce inner leaf tips brown | Tip burn | [Section 8](#8-bolting-and-tip-burn) |
| Bleached, papery patches on the sun side | Sunscald | 40% shade |
| Stippled, dull leaves | Spider mites | [Guide 07](07-pests-and-disease.md#spider-mites) |
| Holes | Caterpillars, flea beetles, slugs | [Guide 07](07-pests-and-disease.md#7-pests-of-the-greens-totes) |
| Curled, sticky tips | Aphids | [Guide 07](07-pests-and-disease.md#aphids) |
| Whole plant pale and slow | EC too low, or cold | Check EC against the fill target |

Deficiency pictures by element are in [NFT Guide 02](../nft/02-nutrient-solution.md).

[↑ Back to TOC](#table-of-contents)

---

## 8. Bolting and Tip Burn

| Problem | Sign | Cause | Fix |
|---------|------|-------|-----|
| Bolting | Center stretches, leaves narrow, flower stalk, bitter taste | Air above about 75°F (24°C) plus long days; cold nights below about 50°F (10°C) in spring for pak choi | Slow-bolting lettuce from late May (Jericho, Nevada, Ithaca, Muir). 40% shade. Harvest as soon as the center stretches |
| Spinach bolts in June | Flower stalk in long days | Photoperiod | Spinach spring and fall only |
| Cilantro bolts | Flower stalk | Heat and day length | Sow every 3 weeks; harvest young |
| Basil flowers | Flower spikes at tips | Normal in summer | Pinch tips weekly |
| Lettuce tip burn | Brown, dry edges on young inner leaves | Calcium cannot reach fast-growing inner leaves in heat | Keep fill EC 1.0–1.2, shade, harvest a few days earlier. Jericho and Nevada resist it |
| Bitter lettuce | Taste | Heat or bolting | Harvest earlier. Grow lettuce in G4's shade in July |

See [Guide 06](06-crops.md#6-bolting-and-heat) for the summer plan.

[↑ Back to TOC](#table-of-contents)

---

## 9. Fruiting Problems

| Problem | Cause | Fix |
|---------|-------|-----|
| Blossom-end rot | Uneven water, hot roots, high EC | Check every 2–3 days; top up near one-third; keep EC under about 3.0 with half-EC top-ups; keep under 77°F (25°C) |
| Flowers drop, no fruit | Days above about 90°F (32°C) or nights above about 75°F (24°C) | Shade. Fruit sets again when it cools |
| Cracked tomatoes | Uneven water; rain on ripe fruit | Steady level; pick at first color |
| Plant over 36 in (91 cm) above the lid | Wrong variety, or not topped | Top it 12–20 in (30–51 cm) below the shade cloth. Use a compact variety next year |
| Plant leans or lifts the lid | Stake not fixed to the stand or frame | Fix the stake or cage to the stand or shade frame. Never drive it into the tote |
| Lots of leaf, little fruit | EC too low; too much nitrogen early | Fill EC 2.2 for tomato. Half-EC top-ups, not plain water every time |
| Pepper fruit small, few | Heat, or too many fruit | Pick the first fruits green to push more |
| Sunscald on fruit | Leaves stripped, fruit exposed | Keep leaf cover. 40% shade |
| Tote runs dry in a heat wave | About 0.5 US gal (2 L) a day per plant | Check daily in heat waves. Top up near one-third |

[↑ Back to TOC](#table-of-contents)

---

## 10. Tote, Lid and Water Problems

| Problem | Cause | Fix |
|---------|-------|-----|
| Green film inside | Light leak | Foam wrap, foil tape, pebbles to the rim, cap empty sites |
| Larvae under the lid | Gap over a few millimeters | Screen or tape the gap. Skim larvae ([Guide 07](07-pests-and-disease.md#5-mosquitoes)) |
| Cloudy, smelly solution | Bacterial bloom or root rot | Check roots. Restart or scrap |
| Lid blew off | Wind | Weight it, strap it, or clip it ([Guide 10](10-climate-management.md#3-wind-and-lid-security)) |
| Rain in the tote | Lid unseated, port uncapped | Seat the lid, tape the seam, cap the port |
| Cracked tote | Frozen with water in it; UV | Replace. Empty before a 28°F (−2°C) low; store out of UV |
| Lid sagging | Thin lid in heat, heavy plant | Stiffen with a batten underneath, or use a rigid lid |
| Net pot dropped through | Hole too big | Tape a collar. Cut the next lid to fit ([Guide 05](05-growing-media.md#2-net-pots-and-lid-holes)) |
| Solution hot | Sun on tote walls | Shade, foam wrap, skirts. Frozen bottles in an emergency only |
| Level falls fast in one greens tote | Normal near harvest; or a leak | Check the floor under the tote for wet patches |

[↑ Back to TOC](#table-of-contents)

---

## 11. Seedling and Transplant Problems

| Problem | Cause | Fix |
|---------|-------|-----|
| Seedlings stretched, pale | Too little light | More light, closer to the lamp ([shared Guide 01](../shared/01-propagation.md)) |
| Damping off | Wet, cold, still air | Airflow, do not over-water plugs |
| Transplant shock: wilts for 2 days | Roots disturbed; sun on soft leaves | Harden off first ([shared Guide 01](../shared/01-propagation.md#hardening-off)). Transplant in the evening |
| Transplant does not grow | Roots not reaching the solution | Fill to touch the bottom ½ in (13 mm) of the pot |
| Plug falls through the pot | Pot slots too wide | Wrap the plug with a strip of rockwool, or add pebbles below it |

[↑ Back to TOC](#table-of-contents)

---

## 12. Zone B and Zone C Problems

| Zone | Problem | Cause | Fix |
|------|---------|-------|-----|
| B | Mold at the base | Too wet, still air | Water from below; thinner sowing |
| B | Uneven germination | Uneven sowing, dry patches | Mist twice a day in blackout |
| B | Leggy, yellow | Blackout too long | Uncover at 2–4 days |
| B | Burned leaves | Afternoon sun in heat | 40% shade cloth on the shelf |
| C | Forked carrots | Lumpy mix, stones | Sieve the mix |
| C | Radish all leaf, no bulb | Too much nitrogen, too little sun, crowding | Thin to spacing. Full sun |
| C | Cracked roots | Uneven watering | Water when the top 1 in (2.5 cm) is dry |
| C | Pale beets | Low magnesium; high pH | pH 6.0–6.5; check feed |

[↑ Back to TOC](#table-of-contents)

---

## 13. When to Start Over

There is **no scheduled solution change** in Kratky. Restart a tote only when it has gone wrong.

| Trigger | Greens | Fruiting |
|---------|--------|----------|
| EC | Above about 2.4 | Tomato above about 3.5; pepper above about 3.0 |
| Smell, slime, cloudy | Yes | Yes |
| Solution above 82°F (28°C) for several days with plants wilting | Yes | Yes |

| Tote | Restart |
|------|---------|
| Greens | Harvest anything usable. Empty and clean. Refill fresh |
| Fruiting, plant worth saving | Siphon the old solution through the check port. Wipe what you can reach. Refill only to the current water roots, never above half depth, at half the fill EC, pH 5.8–6.0, with Hydroguard |

Fix the cause first (heat, light leak, high top-ups), or it happens again. Details in [Guide 02](02-nutrient-solution.md#8-when-to-start-over).

[↑ Back to TOC](#table-of-contents)

---

## 14. Quick Reference

| Symptom | Most likely | First action |
|---------|-------------|--------------|
| Afternoon wilt, recovers | Heat | Shade, skirts |
| Morning wilt, no recovery | Roots | Check roots, level, temperature today |
| Brown, slimy roots | Pythium | Cool; scrap if over half gone |
| EC climbing | Normal creep; heat | Plain pH water if far above the fill EC |
| pH climbing | Nitrate uptake | Correct above 6.5, 0.3 or less at a time |
| Pale new leaves, green veins | Iron lockout at high pH | Lower pH |
| Purple, dull leaves, white grit | Phosphorus lockout at high pH | Lower pH, half-EC top-up |
| Lettuce stretching | Bolting | Harvest; slow-bolting varieties |
| Brown inner lettuce tips | Tip burn | Shade, EC 1.0–1.2, harvest earlier |
| Black fruit bottoms | Blossom-end rot | Steady level, cool roots |
| Green film | Light leak | Wrap and tape |
| Larvae | Gap in lid | Screen or tape |

---


> **Previous:** [Guide 08 — System Maintenance](08-system-maintenance.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 10 — Climate Management](10-climate-management.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
