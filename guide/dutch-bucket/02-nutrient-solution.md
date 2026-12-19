# Guide 02 — Nutrient Solution
## EC, pH, Mixing, Runoff Checks, and Changes for a Shared Dutch Bucket Tank

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [Why Feeding a Dutch Bucket Tank Is Different](#why-feeding-a-dutch-bucket-tank-is-different)
- [The Essential Nutrients](#the-essential-nutrients)
  - [Macronutrients](#macronutrients)
  - [Secondary Nutrients](#secondary-nutrients)
  - [Micronutrients](#micronutrients)
- [Feeding by Growth Stage](#feeding-by-growth-stage)
- [EC in a Shared Tank](#ec-in-a-shared-tank)
  - [What EC Measures](#what-ec-measures)
  - [Tank EC by Crop Combination](#tank-ec-by-crop-combination)
  - [First Fill and Transplant EC](#first-fill-and-transplant-ec)
  - [EC by Stage, Capped by Combination](#ec-by-stage-capped-by-combination)
- [pH](#ph)
  - [Target Range](#target-range)
  - [pH Drift in a Perlite System](#ph-drift-in-a-perlite-system)
- [Masterblend Trio](#masterblend-trio)
  - [Safety Gear and Storage](#safety-gear-and-storage)
  - [Components](#components)
  - [Recipe per US Gallon](#recipe-per-us-gallon)
  - [Dose Scaling](#dose-scaling)
  - [Doses for the 40 US Gal Tank](#doses-for-the-40-us-gal-tank)
  - [Raising EC in a Running Tank](#raising-ec-in-a-running-tank)
- [General Hydroponics Flora Series](#general-hydroponics-flora-series)
- [Runoff EC Monitoring](#runoff-ec-monitoring)
  - [Collecting a Runoff Sample](#collecting-a-runoff-sample)
  - [Reading the Gap](#reading-the-gap)
  - [Leaching With Extra Cycles](#leaching-with-extra-cycles)
- [Top-Up and Full Change](#top-up-and-full-change)
  - [Top-Up Rule](#top-up-rule)
  - [Daily Water Use](#daily-water-use)
  - [Full Change Interval](#full-change-interval)
  - [Full Change Steps](#full-change-steps)
- [Solution Temperature](#solution-temperature)
- [Calcium, Magnesium, and Blossom-End Rot](#calcium-magnesium-and-blossom-end-rot)
  - [Why Fruit Runs Short of Calcium](#why-fruit-runs-short-of-calcium)
  - [Blossom-End Rot Causes and Fixes](#blossom-end-rot-causes-and-fixes)
  - [Magnesium Deficiency in Tomatoes](#magnesium-deficiency-in-tomatoes)
- [Deficiency and Toxicity Quick Guide](#deficiency-and-toxicity-quick-guide)
- [Root-Zone Biologicals and Peroxide](#root-zone-biologicals-and-peroxide)
- [Organic Nutrients and Drippers](#organic-nutrients-and-drippers)
- [Quick Reference](#quick-reference)

## Why Feeding a Dutch Bucket Tank Is Different

Three things set this tank apart from the other Zone A options.

1. **It feeds only fruiting vines.** Tomato, cucumber, pepper, and eggplant (aubergine) all want a stronger solution than leafy crops. Leafy crops are not grown in this Zone A, so you never have to dilute the tank for lettuce.
2. **The plants drink hard.** In summer, 12 vines use about **6–10 US gal (23–38 L) a day** from a 40 US gal (151 L) tank. That is 15–25% of the tank every day. The EC and pH move fast, and the tank needs daily attention.
3. **Runoff comes back.** Every cycle returns 10–20% of what the drippers delivered, carrying whatever the perlite released. The runoff EC is your window into the root zone. See [Runoff EC Monitoring](#runoff-ec-monitoring).

All doses in this guide are **per US gallon**, then per liter in brackets. Every number comes from [design constants](../design-constants.md#nutrients-and-water).

---

[↑ Back to TOC](#table-of-contents)

## The Essential Nutrients

Plants take carbon, hydrogen, and oxygen from air and water. Everything else comes from the tank.

### Macronutrients

| Nutrient | Role | Fruit-crop note |
|----------|------|-----------------|
| Nitrogen (N) | Leaves, stems, protein | Too much late in the season gives leaves instead of fruit |
| Phosphorus (P) | Roots, flowers, energy transfer | Needed through flowering |
| Potassium (K) | Fruit fill, sugar, flavor, water control | Demand peaks while fruit swells |

### Secondary Nutrients

| Nutrient | Role | Fruit-crop note |
|----------|------|-----------------|
| Calcium (Ca) | Cell walls, root tips, fruit skin | Moves only with water. The blossom-end rot nutrient |
| Magnesium (Mg) | Center of the chlorophyll molecule | Heavy-fruiting tomatoes often run short |
| Sulfur (S) | Proteins, flavor compounds | Comes with Epsom salt |

### Micronutrients

| Nutrient | Role | Shortage sign |
|----------|------|---------------|
| Iron (Fe) | Chlorophyll formation | Yellow new leaves with green veins. Often a high-pH lockout |
| Manganese (Mn) | Photosynthesis enzymes | Mottled young leaves |
| Zinc (Zn) | Growth hormones | Small, crowded new leaves |
| Copper (Cu) | Enzymes, lignin | Twisted young leaves |
| Boron (B) | Cell walls, pollen, fruit set | Poor fruit set, hollow or cracked stems |
| Molybdenum (Mo) | Nitrate use | Rare; pale older leaves |
| Chlorine (Cl) | Water balance | Almost never short |
| Nickel (Ni) | Urea use | Almost never short |

A complete hydroponic fertilizer such as Masterblend or the Flora Series supplies all of them. You do not add micronutrients separately.

---

[↑ Back to TOC](#table-of-contents)

## Feeding by Growth Stage

Fruiting vines move from building leaves to building fruit. The feed moves with them, mainly by raising EC and, with the Flora Series, by shifting bottle ratios.

```mermaid
flowchart LR
    S1["Transplant<br/>EC 1.4-1.6<br/>roots establishing"] --> S2["Vegetative<br/>EC 1.8-2.0<br/>leaves and stems"]
    S2 --> S3["First flowers<br/>EC 2.0-2.5<br/>by combination"]
    S3 --> S4["Full fruiting<br/>combination EC<br/>K and Ca demand peak"]
    S4 --> S5["After topping<br/>hold EC<br/>ripen what is set"]
```

With the Masterblend trio you keep one ratio all season and raise the whole recipe. That works well for tomato, pepper, and eggplant because Masterblend 4-18-38 is already potassium-rich.

---

[↑ Back to TOC](#table-of-contents)

## EC in a Shared Tank

### What EC Measures

Electrical conductivity (EC) measures how well the solution carries a current. Dissolved fertilizer salts carry current, so EC tracks how strong the solution is. It does not say which nutrients are present. The unit here is **mS/cm**.

Always use a meter with **automatic temperature compensation (ATC)**. An outdoor tank swings 10–15°F (6–8°C) in a day, and EC reads about 2% higher for each 1.8°F (1°C) of warming without compensation.

### Tank EC by Crop Combination

All 12 buckets share one tank, so they share one EC. Pick the tank EC from **what is planted together**, not from one crop. This table comes from the [design constants](../design-constants.md#tank-ec-by-crop-combination).

| Planted together | Tank EC (mS/cm) |
|------------------|-----------------|
| Tomato with pepper and/or eggplant (aubergine) | **2.5–3.0** |
| Tomato only (for example, a second wave) | **2.5–3.0**, the same band |
| Pepper and/or eggplant (aubergine), no tomato | **2.0–2.5** |
| Cucumber and/or zucchini (courgette) | **2.0–2.4** |
| Tomato with cucumber or zucchini (courgette) | **2.2–2.5**, a compromise |

**3.0 mS/cm is the ceiling for this tank.** Higher EC can sharpen tomato flavor, but in a tank shared with peppers and eggplant it raises blossom-end rot risk and stresses the other plants. Tomato 2.5–3.5 is the range for the NFT set's dedicated 10 US gal tank. It is not a Dutch bucket tank target.

Leafy crops are not grown in this Zone A. If you want lettuce or herbs, grow them in the NFT or Kratky set, or in a container on separate feed.

### First Fill and Transplant EC

New transplants have their roots in a small stonewool block. A strong solution burns those roots before they reach the perlite.

- **First fill:** EC **1.4–1.6 mS/cm** (the base vegetative recipe).
- **First 7–10 days:** both drippers on the block. Hold the EC.
- **Then:** move drippers out to 2–3 in (5–8 cm) from the stem and start raising EC toward the stage target.

If you plant in waves (tomatoes in early May, peppers mid-May, cucumbers late May), run the tank at the transplant EC until the **last** wave is through its first week. The first wave loses nothing from a week of mild feed.

### EC by Stage, Capped by Combination

Raise EC in steps of about 0.2 mS/cm every few days. Stop at the combination cap.

| Stage | Tomato + pepper/eggplant | Tomato + cucumber | Pepper/eggplant only | Cucumber only |
|-------|-------------------------|-------------------|----------------------|---------------|
| First fill, transplant weeks | 1.4–1.6 | 1.4–1.6 | 1.4–1.6 | 1.4–1.6 |
| Vegetative, before first flowers | 1.8–2.0 | 1.8–2.0 | 1.8–2.0 | 1.8–2.0 |
| First flowers and fruit set | 2.2–2.5 | 2.2–2.5 | 2.0–2.5 | 2.0–2.4 |
| Full fruiting | **2.5–3.0** | **2.2–2.5** | **2.0–2.5** | **2.0–2.4** |
| After topping in September | Hold | Hold | Hold | Hold |

In a heat wave, run the **low end** of the cap. Plants drink more water relative to salts in heat, so the root zone concentrates faster, and runoff EC climbs.

---

[↑ Back to TOC](#table-of-contents)

## pH

### Target Range

Working window **5.8–6.2**. Acceptable band **5.5–6.5**.

| pH | What happens |
|----|--------------|
| Below 5.5 | Calcium and magnesium uptake falls. Root tips can be damaged |
| 5.5–5.8 | Acceptable. Correct at the next check |
| **5.8–6.2** | **Working window. Every nutrient available** |
| 6.2–6.5 | Acceptable. Iron and manganese start to lock out |
| Above 6.5 | Iron chlorosis on new leaves. Phosphorus and micronutrients less available |

### pH Drift in a Perlite System

Rinsed perlite is close to neutral and barely moves pH. The drift comes from the plants.

- **pH rises** most days. Fruiting vines take up nitrate, the main nitrogen form in these recipes, and release alkalinity from their roots in exchange. A fast-growing summer tank can climb 0.2–0.5 in a day.
- **Hard tap water** pushes pH up with every top-up. See [Guide 03 — Water Quality](03-water-quality.md#hard-water-and-ph-creep).
- **pH falls** if the tank goes stale, if organic matter decomposes in it, or after a big dose of pH Down that was not stirred in.

Correct pH in the morning, after the top-up, and before the first cycle runs. Use **pH Down at 0.1–0.25 ml per US gal (0.03–0.07 ml/L)** to start, or pre-dilute it 1:10 in water. For the full 40 US gal (151 L) tank, that is about **4–10 ml**. Stir, wait 5 minutes, measure, repeat. Handling rules are in [Guide 03 — pH Up and pH Down](03-water-quality.md#ph-up-and-ph-down).

---

[↑ Back to TOC](#table-of-contents)

## Masterblend Trio

The lowest-cost professional nutrient system in these guides. The ratio is the same one the NFT and Ebb and Flow tanks use. Only the target EC and the tank volume change.

### Safety Gear and Storage

Dry salts and the pH chemicals are the hazards here.

- **Gloves**, **eye protection**, and a **dust mask** when you handle dry Masterblend, calcium nitrate, or Epsom salt.
- The same three for **pH Down (phosphoric acid)** and **pH Up (potassium hydroxide)**.
- Add acid or hydroxide to water. Never water to a jug of concentrate.
- Store nutrients, acids, and any pesticides in a **latched box**, away from children and pets.
- If you describe this garden as a good project for children, also say the chemicals stay locked.

Weigh salts on a digital scale that reads to 0.1 g. Do not scoop by eye.

### Components

| Component | Chemical | Analysis |
|-----------|----------|----------|
| Masterblend 4-18-38 | Potassium and phosphate salts plus trace elements | N-P-K plus complete micronutrients |
| Calcium nitrate | Ca(NO₃)₂ | 15.5-0-0 plus 19% Ca |
| Magnesium sulfate | MgSO₄ (Epsom salt) | 10% Mg, 13% S |

### Recipe per US Gallon

Per **1 US gal (3.8 L)**, vegetative base, EC about 1.4–1.6 mS/cm:

- Masterblend 4-18-38: **2.4 g (0.63 g/L)**
- Calcium nitrate: **2.4 g (0.63 g/L)**
- Epsom salt: **1.2 g (0.32 g/L)**

The 2.4 g figure belongs with one US gallon. Per liter, it is 0.63 g.

**Mixing order:**

1. Fill the tank with about half the water.
2. Dissolve the **calcium nitrate** completely.
3. Add the rest of the water, so the calcium is diluted before sulfate and phosphate arrive.
4. Dissolve the **Epsom salt**.
5. Dissolve the **Masterblend**.
6. Run the pump on the bypass for 5–10 minutes to mix.
7. Adjust pH to 5.8–6.2.
8. Read EC. Adjust the whole recipe up or down to the target.

**Never put calcium nitrate and Masterblend in the same dry cup or the same small jug of concentrate.** Calcium reacts with the phosphate and sulfate and drops out as a white sludge that the plants cannot use and the drippers do not like. Dissolve each in the full tank, in the order above.

**Source water counts.** Fertilizer EC sits on top of what is already in the tap. If your tap reads 0.3 mS/cm and the target is 2.5, the salts need to add about 2.2. Read the meter after mixing, not the arithmetic.

### Dose Scaling

Keep the **2 : 2 : 1** ratio (Masterblend : calcium nitrate : Epsom). Raise or lower the **whole** recipe to hit the target EC. Do not change the ratio to chase one element except as a deficiency correction (see [Magnesium Deficiency in Tomatoes](#magnesium-deficiency-in-tomatoes)).

Doses per 1 US gal (3.8 L):

| Target EC | Masterblend | Calcium nitrate | Epsom salt |
|-----------|-------------|-----------------|------------|
| 1.4–1.6 mS/cm (first fill) | 2.4 g (0.63 g/L) | 2.4 g (0.63 g/L) | 1.2 g (0.32 g/L) |
| 2.0 mS/cm | 3.2 g (0.85 g/L) | 3.2 g (0.85 g/L) | 1.6 g (0.42 g/L) |
| 2.5 mS/cm (early fruit) | 4.0 g (1.06 g/L) | 4.0 g (1.06 g/L) | 2.0 g (0.53 g/L) |
| 3.0 mS/cm (tank ceiling) | 4.8 g (1.27 g/L) | 4.8 g (1.27 g/L) | 2.4 g (0.63 g/L) |

### Doses for the 40 US Gal Tank

For a full **40 US gal (151 L)** tank:

| Target EC | Masterblend | Calcium nitrate | Epsom salt |
|-----------|-------------|-----------------|------------|
| 1.4–1.6 mS/cm | 96 g | 96 g | 48 g |
| 2.0 mS/cm | 128 g | 128 g | 64 g |
| 2.2–2.5 mS/cm | 140–160 g | 140–160 g | 70–80 g |
| 2.5 mS/cm | 160 g | 160 g | 80 g |
| 3.0 mS/cm | 192 g | 192 g | 96 g |

Mix at the low end of the target. Then add more in small steps and read the meter. Source water and the runoff from the buckets both add EC.

### Raising EC in a Running Tank

From the scaling table, each **0.1 mS/cm** in a full 40 US gal (151 L) tank needs roughly:

- Masterblend about **6–7 g**
- Calcium nitrate about **6–7 g**
- Epsom salt about **3 g**

Dissolve the calcium nitrate in one jug of tank water and pour it in. Then dissolve the Epsom salt and Masterblend in a second jug and pour that in. Run the pump on the bypass for 5 minutes, then read EC and pH. Scale down if the tank is at its 20 US gal (76 L) minimum.

---

[↑ Back to TOC](#table-of-contents)

## General Hydroponics Flora Series

The liquid option. Doses per US gallon, with the per-liter figure in brackets. Always add **FloraMicro first**, stir, then the others.

| Stage | FloraGro | FloraBloom | FloraMicro | EC target |
|-------|----------|-----------|-----------|-----------|
| Seedling/clone | 4.7 ml (1.25 ml/L) | 4.7 ml (1.25 ml/L) | 1.9 ml (0.5 ml/L) | 0.6–0.8 |
| Early vegetative | 11.4 ml (3 ml/L) | 3.8 ml (1 ml/L) | 7.6 ml (2 ml/L) | 1.0–1.4 |
| Late vegetative | 15.1 ml (4 ml/L) | 7.6 ml (2 ml/L) | 11.4 ml (3 ml/L) | 1.4–1.8 |
| Pre-flower / transition | 11.4 ml (3 ml/L) | 11.4 ml (3 ml/L) | 11.4 ml (3 ml/L) | 2.0–2.5 |
| Early bloom | 7.6 ml (2 ml/L) | 15.1 ml (4 ml/L) | 11.4 ml (3 ml/L) | 2.0–2.5 |
| Mid bloom (fruiting crops) | 3.8 ml (1 ml/L) | 18.9 ml (5 ml/L) | 11.4 ml (3 ml/L) | 2.5–3.0 |
| Late bloom / ripening | 0 | 22.7 ml (6 ml/L) | 11.4 ml (3 ml/L) | 2.5–3.0* |

\*Land inside the [tank EC by crop combination](#tank-ec-by-crop-combination). The bottle chart is written for one crop. In this shared tank, dilute the bottle doses to hit the combination EC: a tomato-and-cucumber tank stops at **2.5** even in "mid bloom," and a cucumber-only tank stops at **2.4**.

**For the 40 US gal (151 L) tank**, multiply the per-gallon dose by 40. Mid bloom, for example: FloraGro 152 ml, FloraBloom 756 ml, FloraMicro 456 ml. That is a lot of bottle every 7–10 days. Over a summer, the Masterblend trio costs much less per tank.

**Indeterminate vines do not get a "flush week."** They flower and ripen at the same time for months. Keep feeding at the combination EC until the season ends.

---

[↑ Back to TOC](#table-of-contents)

## Runoff EC Monitoring

The tank EC tells you what the plants are offered. The **runoff EC** tells you what is happening in the perlite.

### Collecting a Runoff Sample

- **Row sample (weekly):** at the end of a midday cycle, catch the stream from each rail outlet into a clean cup as it falls into the tank. That is the average of six buckets.
- **Bucket sample (when one plant looks wrong):** use the runoff test in [Guide 01 — How to Measure Runoff](01-dutch-bucket-basics.md#how-to-measure-runoff) and read the jug.
- Read the tank EC from the same cycle. Read both samples in a cup with the same meter. Never push a probe into the perlite.

### Reading the Gap

**Gap = runoff EC − tank EC**

| Gap | Meaning | Action |
|-----|---------|--------|
| Within ±0.3 | Normal | No action |
| +0.3 to +0.5 | Salts starting to build | Watch. Recheck in 3 days. Use plain-water top-ups if the tank EC is also high |
| **More than +0.5** | **Salts building in the perlite** | **Leach** (below) |
| +1.0 or more | Root zone much saltier than the tank | Change the tank the same day, then leach |
| More than −0.5 (runoff weaker than tank) | Plants taking salts faster than water | Raise the tank EC toward the cap, in 0.2 steps |

A rising gap is most common in **heat waves**, when plants pull water and leave salts behind, and when runoff has fallen below 10%. Fix the runoff first. See [Guide 01 — Reading the Result](01-dutch-bucket-basics.md#reading-the-result).

### Leaching With Extra Cycles

Leaching pushes extra solution through the perlite to wash the excess salt out to the rail.

1. **Check the tank.** If it is more than half-way to its next change, do the full change first. Leaching with a tired tank just moves salt around.
2. **Run 2–3 extra cycles by hand** (timer override), 5 minutes each, about 15 minutes apart, during the morning.
3. **Read runoff EC** on the last extra cycle. It should be falling toward the tank EC.
4. **Recheck the next day.** If the gap is still above +0.5, change the tank and repeat the extra cycles with the new solution.
5. **Correct the cause:** low runoff, a dose mistake, or EC set above the combination cap.

All that salt goes back to the tank, so expect the tank EC to rise a little after a leach. Top up by the meter, and bring the full change forward if the tank will not hold its target.

---

[↑ Back to TOC](#table-of-contents)

## Top-Up and Full Change

### Top-Up Rule

Read EC **before** you add anything. The meter chooses.

- **EC at or above target:** add plain water, pH-adjusted to 5.8–6.2.
- **EC below target:** add nutrient stock (see [Raising EC in a Running Tank](#raising-ec-in-a-running-tank)), then recheck EC and pH.

A falling level with a **rising** EC means the plants took water faster than salts. Plain water is the right top-up. A falling level with a **falling** EC means they took salts too. Stock is the right top-up.

### Daily Water Use

| Season | Use per vine | Use for 12 buckets |
|--------|--------------|--------------------|
| May, young plants | Well under 0.25 US gal (1 L) a day | 1–3 US gal (4–11 L) a day |
| Summer, full size | About 0.5–0.8 US gal (2–3 L) a day | **6–10 US gal (23–38 L) a day** |
| September, after topping | Falling | 3–6 US gal (11–23 L) a day |

**Top up daily in summer.** If you skip a day, the tank can drop by 20 US gal (76 L) in two days and reach its **20 US gal (76 L) minimum**. At that line the float cuts the pump, the missed-cycle alert fires, and the plants start their 6–12 hour countdown. A float valve on a mains supply is not part of this design: it adds plain water blind, without the meter.

### Full Change Interval

| Season | Interval |
|--------|----------|
| Summer | Every **7–10 days** |
| Spring and fall | Every **10–14 days** |
| Any time | Sooner if EC will not hold, runoff EC gap stays above +0.5, the solution smells, or roots slime |

The reason is arithmetic. At 6–10 US gal (23–38 L) a day, a summer week of top-ups adds more than the whole tank volume. Ions the plants do not use (sodium and chloride from tap water, extra sulfate) keep building, and the EC meter cannot tell them from food.

### Full Change Steps

Do it in the morning, between cycles. The buckets carry the plants for hours, so there is no rush.

1. **Timer off.** Note the time; the missed-cycle alert will fire if the change runs past 2 cycles. That is expected.
2. **Pump the old solution out.** Put a hose on the pump outlet. Spread it thinly on a lawn or ornamental bed. Never pour it into a storm drain.
3. **Wipe the tank.** Remove sludge and any film with a clean sponge. If the tank needs disinfecting, that is a cleaning step with plants protected. See [Guide 03 — Full Change and Cleaning](03-water-quality.md#full-change-and-cleaning).
4. **Rinse the pump intake screen.**
5. **Refill and mix** in the order above. Adjust pH, then EC.
6. **Add Hydroguard** (optional) at about **2 ml per US gal (0.5 ml/L)**: about 80 ml for 40 US gal.
7. **Timer back on.** Watch one full cycle: both rails return, tank level steady.
8. **Log** the date, EC, pH, and volume.

---

[↑ Back to TOC](#table-of-contents)

## Solution Temperature

Aim for **64–72°F (18–22°C)**. Above **77°F (25°C)**, dissolved oxygen falls and pythium risk rises. **77°F (25°C) is the action line.**

```mermaid
flowchart LR
    T1["Under 59°F (15°C)<br/>slow roots"] --> T2["64-72°F (18-22°C)<br/>TARGET"]
    T2 --> T3["72-77°F (22-25°C)<br/>watch"]
    T3 --> T4["Above 77°F (25°C)<br/>ACTION: shade, insulate"]
    T4 --> T5["Above 86°F (30°C)<br/>root disease likely"]
    style T2 fill:#1a5a1a,color:#cfc
    style T3 fill:#4a3a00,color:#fec
    style T4 fill:#5a2a00,color:#fca
    style T5 fill:#5a0000,color:#fcc
```

Why a Dutch bucket tank heats:

- Solution spends each cycle in thin lines and on the rail in the sun, then returns warmer.
- Summer cycles every 30 minutes mean the whole tank passes through those warm parts many times a day.
- The tank holds only 20–40 US gal (76–151 L), and it loses 15–25% a day.

What to do:

- Keep the tank in **shade**, with a lid. Its body is black (no light, no algae); its outside is white or wrapped in reflective insulation.
- Shade the rails' last few feet before the tank, and keep the ½ in mains under the plant canopy or under cover where you can.
- Top up in the morning, when tap water is coolest.
- If the solution still holds above 77°F (25°C) on 90–100°F (32–38°C) afternoons, add insulation, and consider a small aquarium chiller at Tier 3. Do not cut cycles to cool the tank. The plants need the water more.

---

[↑ Back to TOC](#table-of-contents)

## Calcium, Magnesium, and Blossom-End Rot

### Why Fruit Runs Short of Calcium

Calcium moves only in the water stream from root to leaf. Leaves transpire far more water than fruit, so they win the calcium. A fruit tip that is swelling fast in hot weather can run short even while the tank has plenty. That shortage kills the cells at the blossom end, which turn into a sunken, leathery black-brown patch: **blossom-end rot** (BER).

BER is a **water-delivery and growth-rate problem far more often than a recipe problem.** The Masterblend trio and the Flora Series both supply ample calcium.

### Blossom-End Rot Causes and Fixes

| Cause | Why it causes BER | Fix |
|-------|-------------------|-----|
| Missed cycles, dry perlite | No water flow, no calcium to the fruit | Missed-cycle alert; check runoff stays at or above 10% |
| A clogged dripper on one bucket | That bucket alone runs dry | Catch-cup checks; two drippers per bucket |
| EC above the combination cap | Salty root zone slows water uptake | Stay at or below 3.0. Run the low end in heat |
| Runoff EC far above the tank | Root zone much saltier than you think | Leach. See [Runoff EC Monitoring](#runoff-ec-monitoring) |
| Heat, 90–100°F (32–38°C) | Leaves take the water, fruit expands fast | 40% shade cloth. Morning cycles running before the heat |
| Damaged or rotting roots | Less water uptake | Keep solution under 77°F (25°C). See [Guide 07](07-pests-and-disease.md) |
| Too much potassium, magnesium, or ammonium | They compete with calcium at the root | Keep the 2 : 2 : 1 ratio. Do not add extra Epsom without a reason |
| Susceptible variety | Long paste types are prone | Grow round or cherry types, or accept some loss on paste tomatoes |

Fruit already marked will not recover. Pick it so the plant puts its effort into the next truss. Calcium sprays on fruit do little, because calcium barely moves into the fruit from outside.

Peppers get BER too, on the side or bottom of the fruit. Same causes, same fixes.

### Magnesium Deficiency in Tomatoes

A heavy crop of tomatoes pulls magnesium from the older leaves to the new growth. The sign is **yellowing between the veins of the lower and middle leaves**, with the veins staying green, spreading upward through midsummer.

1. **Check pH first.** Below 5.5, magnesium uptake falls. Bring pH into 5.8–6.2.
2. **Check the ratio.** Confirm the Epsom salt went in at its full share.
3. **Deficiency correction:** for the next tank, raise the Epsom salt by 25–50% while keeping Masterblend and calcium nitrate where they are. Go back to the 2 : 2 : 1 ratio once new leaves come out green.
4. **Quick help:** an evening foliar spray of Epsom salt at about 1 tablespoon (about 15 g) per US gallon (about 4 g/L) greens the leaves while the root feed catches up. Not in full sun.

Yellowing of the oldest leaves at the very bottom of a lowered-and-leaned vine is normal age. Strip those leaves as the vine is lowered.

---

[↑ Back to TOC](#table-of-contents)

## Deficiency and Toxicity Quick Guide

Mobile nutrients (N, P, K, Mg) show on **older** leaves first. Immobile ones (Ca, Fe, B, Mn, Zn, Cu) show on **new** growth first.

| Symptom | Where | Likely cause | First check |
|---------|-------|--------------|-------------|
| Even pale yellowing | Older leaves | Nitrogen | Tank EC low? Raise toward target |
| Purple undersides, dark dull leaves | Older leaves | Phosphorus, or cold roots | Solution under 59°F (15°C)? |
| Brown, scorched leaf edges | Older leaves | Potassium | EC low during heavy fruiting? |
| Yellow between veins | Older and middle leaves | Magnesium | pH, then Epsom share |
| Yellow between veins | New leaves | Iron | pH above 6.5? |
| Blossom-end rot, tip burn, curled new leaves | Fruit, new growth | Calcium transport | Water delivery, runoff, EC cap, heat |
| Poor fruit set, hollow stems | Flowers, stems | Boron, or heat | Heat first. Complete mix supplies boron |
| Dark green, leathery, burned tips, wilting at midday | Whole plant | EC too high | Runoff EC gap. Leach |
| White crust on perlite surface | Bucket surface | Salt build-up, evaporation | Runoff EC gap. Leach |

Rule out the system before blaming the recipe: pH, EC, runoff, solution temperature, and a working dripper explain most symptoms.

---

[↑ Back to TOC](#table-of-contents)

## Root-Zone Biologicals and Peroxide

**Hydroguard and similar *Bacillus* products** colonize roots and compete with pythium. Use the label rate, about **2 ml per US gal (0.5 ml/L)**: about 80 ml per fresh 40 US gal (151 L) tank, and a smaller dose with large top-ups as the label says.

**Hydrogen peroxide** kills those beneficial bacteria along with pathogens. A **3% hydrogen-peroxide flush is a cleaning step**: plants out, or hand-watered on a tray, and not run through live roots. After any peroxide step, wait **24–48 hours** before adding a *Bacillus* product.

**Never mix peroxide with bleach.** See [Guide 03 — Bleach Safety](03-water-quality.md#bleach-safety).

---

[↑ Back to TOC](#table-of-contents)

## Organic Nutrients and Drippers

Organic liquid feeds (fish emulsion, seaweed, compost teas) are hard on a drip system:

- They carry particles and feed bacterial films that **clog ¼ in spaghetti lines and dripper diaphragms**.
- They break down in a warm recirculating tank, drop oxygen, and smell within days.
- Their EC does not track their nitrogen well, so the meter is a poor guide.

If you want to grow organically, the Ebb and Flow or a drain-to-waste container setup handles organic feeds better. In this Zone A, stay with a mineral hydroponic fertilizer. A small dose of seaweed extract at label rate is the most a drip line tolerates, and only with a screen filter.

---

[↑ Back to TOC](#table-of-contents)

## Quick Reference

| Item | Value |
|------|-------|
| Masterblend base, per US gal | 2.4 g Masterblend (0.63 g/L), 2.4 g calcium nitrate (0.63 g/L), 1.2 g Epsom (0.32 g/L), EC about 1.4–1.6 |
| Full 40 US gal tank at 2.5 | 160 g, 160 g, 80 g |
| Tank EC, tomato with pepper/eggplant | 2.5–3.0 |
| Tank EC, pepper/eggplant only | 2.0–2.5 |
| Tank EC, cucumber only | 2.0–2.4 |
| Tank EC, tomato with cucumber | 2.2–2.5 |
| Transplant EC | 1.4–1.6 |
| pH | 5.8–6.2 working, 5.5–6.5 acceptable |
| pH Down start dose | 0.1–0.25 ml per US gal (0.03–0.07 ml/L), about 4–10 ml for 40 US gal |
| Runoff EC gap that triggers a leach | More than +0.5 above the tank |
| Same-day tank change | Gap of +1.0 or more |
| Full change | 7–10 days summer, 10–14 days spring and fall |
| Summer use | 6–10 US gal (23–38 L) a day. Top up daily |
| Reservoir minimum | 20 US gal (76 L) |
| Solution temperature | 64–72°F (18–22°C). Act above 77°F (25°C) |
| Hydroguard | About 2 ml per US gal (0.5 ml/L) |

---

> **Previous:** [Guide 01 — Dutch Bucket Basics](01-dutch-bucket-basics.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 03 — Water Quality](03-water-quality.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
