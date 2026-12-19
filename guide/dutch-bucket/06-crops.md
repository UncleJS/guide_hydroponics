# Guide 06 — Crops
## Tomatoes, Cucumbers, Peppers, and Eggplant in Buckets, Plus Zone B and Zone C

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [Crops That Suit a Dutch Bucket](#crops-that-suit-a-dutch-bucket)
- [How to Read the Crop Tables](#how-to-read-the-crop-tables)
- [Bucket Assignment for 12 Buckets](#bucket-assignment-for-12-buckets)
  - [Plan A — Tomatoes With Peppers and Eggplant](#plan-a--tomatoes-with-peppers-and-eggplant)
  - [Plan B — Tomatoes With Cucumbers](#plan-b--tomatoes-with-cucumbers)
  - [Plan C — No Tomatoes](#plan-c--no-tomatoes)
  - [Combinations to Avoid](#combinations-to-avoid)
  - [A Second Wave in Spent Buckets](#a-second-wave-in-spent-buckets)
- [Tank EC by Combination](#tank-ec-by-combination)
- [Indeterminate Tomato](#indeterminate-tomato)
  - [Tomato Parameters](#tomato-parameters)
  - [Choosing Varieties](#choosing-varieties)
  - [Single Leader and Suckering](#single-leader-and-suckering)
  - [Clipping to the Twine](#clipping-to-the-twine)
  - [Lowering and Leaning](#lowering-and-leaning)
  - [Leaf Stripping](#leaf-stripping)
  - [Topping](#topping)
  - [Tomato Harvest](#tomato-harvest)
- [Cucumber](#cucumber)
  - [Cucumber Parameters](#cucumber-parameters)
  - [Parthenocarpic or Bee-Pollinated](#parthenocarpic-or-bee-pollinated)
  - [Umbrella Training](#umbrella-training)
  - [Cucumber Harvest](#cucumber-harvest)
- [Pepper](#pepper)
  - [Pepper Parameters](#pepper-parameters)
  - [Two Plants per Bucket](#two-plants-per-bucket)
  - [Support and Pruning](#support-and-pruning)
  - [Pepper Harvest](#pepper-harvest)
- [Eggplant](#eggplant)
  - [Eggplant Parameters](#eggplant-parameters)
  - [Training Eggplant](#training-eggplant)
  - [Eggplant Harvest](#eggplant-harvest)
- [Pollination](#pollination)
  - [Tomatoes](#tomatoes)
  - [Peppers and Eggplant](#peppers-and-eggplant)
  - [Cucumbers](#cucumbers)
  - [When Fruit Will Not Set](#when-fruit-will-not-set)
- [Planting Calendar](#planting-calendar)
- [Yields and Planning](#yields-and-planning)
- [Common Crop Problems](#common-crop-problems)
- [Zone B Microgreens](#zone-b-microgreens)
  - [Shelf, Trays, and Crops](#shelf-trays-and-crops)
  - [Growing Protocol](#growing-protocol)
- [Zone C Root Vegetables](#zone-c-root-vegetables)
  - [Bags and Feeding](#bags-and-feeding)
  - [Radish](#radish)
  - [Beet](#beet)
  - [Carrot](#carrot)
- [Harvest and Food Safety](#harvest-and-food-safety)
- [Quick Reference](#quick-reference)

## Crops That Suit a Dutch Bucket

Dutch buckets are built for **vines**: the large, long-season fruiting crops that a channel cannot hold and that crowd a flood table.

| Crop | Plants per bucket | Why it suits |
|------|-------------------|--------------|
| **Indeterminate tomato** | 1 | Grows all season on one stem up a twine. Needs a deep, steady root zone |
| **Cucumber** | 1 | Fast, thirsty vine. Fruit hangs clean off the ground |
| **Pepper** (sweet or chili) | Up to 2 | Long season, wants steady water and calcium |
| **Eggplant (aubergine)** | Up to 2 | Heat-loving, heavy-fruiting bush |

**Leafy crops are not grown in this Zone A.** The tank runs at fruiting EC all season, far too strong for lettuce. Grow greens in the NFT or Kratky set, or in a container fed separately.

Zucchini (courgette) is in the tank EC table and grows in a bucket, but one plant fills two bucket spaces with leaves. It is not part of the standard plans here.

---

[↑ Back to TOC](#table-of-contents)

## How to Read the Crop Tables

Each crop has a parameter table with these rows:

| Row | Meaning |
|-----|---------|
| **EC** | The crop's own comfortable range, for choosing a combination. The tank runs one EC; see [Tank EC by Combination](#tank-ec-by-combination) |
| **pH** | Same for every crop here: 5.8–6.2 working, 5.5–6.5 acceptable |
| **Plants per bucket** | From the design: 1 or up to 2 |
| **Temperature** | Air temperature for good growth and fruit set |
| **Light (DLI)** | Daily light integral in mol/m²/day. See [Guide 04](04-lighting.md#what-the-fruiting-crops-need) |
| **Days to first harvest** | From transplant unless stated |
| **Harvest** | What ripe looks like |

---

[↑ Back to TOC](#table-of-contents)

## Bucket Assignment for 12 Buckets

The 12 buckets stand in **two east–west rows of six**, 16 in (41 cm) apart along the row and 36 in (91 cm) between rows. The reservoir is at the low (east) end. The working aisle is on the south side (SA: north). Why the tall crop goes on the north row is in [Guide 04 — Row Orientation](04-lighting.md#row-orientation).

Every bucket shares one tank, so **the plan is chosen as a whole**. Pick one plan for the season.

### Plan A — Tomatoes With Peppers and Eggplant

**The default.** Tank EC **2.5–3.0**.

```mermaid
flowchart LR
    subgraph N["North row (SA: south row): 6 x indeterminate tomato, 1 per bucket"]
        direction LR
        N1["T"] --- N2["T"] --- N3["T"] --- N4["T"] --- N5["T"] --- N6["T"]
    end
    subgraph S["South row (SA: north row): peppers and eggplant, up to 2 per bucket"]
        direction LR
        S1["P P"] --- S2["P P"] --- S3["P P"] --- S4["P P"] --- S5["E"] --- S6["E"]
    end
    N6 --> R["Reservoir<br/>low end, east"]
    S6 --> R
```

| Row | Buckets | Plants |
|-----|---------|--------|
| North | 6 | 6 indeterminate tomatoes, 1 per bucket |
| South | 4 | 8 peppers, 2 per bucket (sweet, chili, or a mix) |
| South | 2 | 2–4 eggplant (aubergine), 1–2 per bucket |

Why it works:

- One EC band suits all three crops.
- The tall row is north, so the short row gets full sun and does not shade the tomatoes (see [Guide 04 — Does the Pepper Row Shade the Tomatoes?](04-lighting.md#does-the-pepper-row-shade-the-tomatoes)).
- All three share a season: out in May, picking from July to frost.

Two eggplant per bucket crowds them. If you want bigger plants and fruit, use one eggplant per bucket.

### Plan B — Tomatoes With Cucumbers

Tank EC **2.2–2.5**, a compromise. Tomatoes accept it with slightly softer flavor; cucumbers sit at the top of their comfort range.

| Row | Buckets | Plants |
|-----|---------|--------|
| North | 6 | 6 indeterminate tomatoes |
| South | 6 | 6 cucumbers, 1 per bucket, umbrella-trained |

Points to watch:

- **Both rows are tall.** In late April, and again from September, the cucumber row's noon shadow reaches the lower 1–3 ft (0.3–0.9 m) of the tomato row. In midsummer it does not. Keep cucumbers to their own wire, trained as an umbrella; do not let them sprawl north.
- **Cucumbers drink the most.** Runoff in the south row drops first in a heat wave. Measure it.
- **Cucumbers finish first.** Most outdoor cucumber vines decline by August. That frees six buckets for a second wave (below).

### Plan C — No Tomatoes

| Option | Plants | Tank EC |
|--------|--------|---------|
| Peppers and eggplant | Up to 2 per bucket in all 12 | **2.0–2.5** |
| Cucumbers only | 1 per bucket, 12 vines | **2.0–2.4** |

A pepper-and-eggplant tank is the easiest to run: short plants, one EC, no lowering, and the plants can go in both rows. Put the taller eggplant on the north row.

### Combinations to Avoid

| Combination | Why |
|-------------|-----|
| Lettuce, herbs, or other leafy crops with any of these | The tank runs well above 2.0. Leafy crops belong in another set |
| Cucumber with peppers or eggplant, no tomato | Not in the tank EC table. The crops want different bands. Choose Plan A or Plan C |
| A tall vine on the south row with short crops behind it | The short crops sit in shade in spring and fall |
| Two tomatoes or two cucumbers in one bucket | Not enough root room or water. Lower yield from both |
| Determinate (bush) tomatoes in place of indeterminates | They stop at 3–4 ft and finish in a few weeks. The bucket stands empty for the rest of the season |

### A Second Wave in Spent Buckets

In Plan B, the cucumbers usually decline by late July. Replace them with a **second wave of tomatoes**:

1. In **mid-June to early July** (SA: mid-December to early January), cut 4–6 in (10–15 cm) suckers from the healthiest tomatoes and root them. See [Shared Guide 01 — Tomato Suckers](../shared/01-propagation.md#tomato-suckers).
2. In **late July** (SA: late January), pull the spent cucumbers. Remove the root balls, top up each bucket with rinsed perlite, and check the elbows.
3. Plant one rooted sucker per bucket. Both drippers on the cube for a week.
4. The tank becomes **tomatoes only**. Run it at **2.5–3.0**, the same band as tomato with pepper, with 3.0 as the ceiling.
5. Second-wave tomatoes ripen in **September and October**, often clean of the disease that builds on the main crop by then.

---

[↑ Back to TOC](#table-of-contents)

## Tank EC by Combination

| Planted together | Tank EC (mS/cm) |
|------------------|-----------------|
| Tomato with pepper and/or eggplant (aubergine) | **2.5–3.0** |
| Tomato only (for example, a second wave) | **2.5–3.0** |
| Pepper and/or eggplant (aubergine), no tomato | **2.0–2.5** |
| Cucumber and/or zucchini (courgette) | **2.0–2.4** |
| Tomato with cucumber or zucchini (courgette) | **2.2–2.5**, a compromise |

Start every plan at EC **1.4–1.6** for the transplant weeks, then step up. Mixing, stage steps, and the runoff check are in [Guide 02 — EC in a Shared Tank](02-nutrient-solution.md#ec-in-a-shared-tank).

---

[↑ Back to TOC](#table-of-contents)

## Indeterminate Tomato

The main crop of this set. One vine per bucket, one stem up one twine, all season.

### Tomato Parameters

| Parameter | Value |
|-----------|-------|
| **Zone and system** | Zone A, north row, 1 per bucket |
| **EC** | Tank 2.5–3.0 with peppers or eggplant, 2.2–2.5 with cucumbers |
| **pH** | 5.8–6.2 |
| **Temperature** | Day 68–82°F (20–28°C); night 59–68°F (15–20°C) |
| **Light (DLI)** | Minimum 20; good 25–35 mol/m²/day |
| **Days to first harvest** | About 60–80 days from transplant |
| **Trellis** | Twine to the overhead wire at 6½–7 ft (2.0–2.1 m) |
| **Planning yield** | 10–15 lb (4.5–6.8 kg) per vine per season |
| **Harvest** | At breaker stage (first blush) or full color |

### Choosing Varieties

| Type | Notes |
|------|-------|
| Cherry and grape | Most forgiving. Highest yield in number of fruit. Least blossom-end rot and cracking |
| Round slicers | Good all-round choice. Pick varieties sold as "indeterminate" |
| Beefsteak | Large fruit, slower, more cracking and catfacing in heat swings |
| Paste (Roma types) | Prone to blossom-end rot. Choose indeterminate paste types |
| Heat-set types | Set fruit in hotter nights. Worth one or two vines at 38°N |

Look for disease codes on the seed packet: **V** (verticillium), **F** (fusarium), **N** (nematodes), **TMV** or **ToMV** (mosaic virus). Resistance is worth more than any spray.

### Single Leader and Suckering

A **sucker** is the side shoot that grows in the angle between a leaf and the main stem. Left alone, each sucker becomes a second stem with its own flowers. In a bucket, that means a crowded, shaded tangle and smaller fruit.

1. Check every vine **once a week**.
2. Find each sucker in a leaf angle. Do not confuse it with a flower truss, which grows from the stem between leaves, not inside a leaf angle.
3. Snap it off by hand at **2–4 in (5–10 cm)**, in the morning when stems are crisp.
4. Missed one that has grown long? Cut it with clean snips rather than tearing.
5. Keep healthy suckers in mid-June to early July if you plan a second wave.

Disinfect snips between plants if any vine looks unhealthy.

### Clipping to the Twine

- On **planting day**, tie a twine from the overhead wire to the base of the stem with a loose, non-slip loop, or use a twine roller hook with spare twine wound on it.
- Clip the stem to the twine with tomato clips every 8–12 in (20–30 cm), just under a leaf or truss.
- Or twist the stem around the twine once per week, always in the same direction.

### Lowering and Leaning

When the growing tip reaches the wire at 6½–7 ft (2.0–2.1 m), the vine still has months to grow.

**Option 1 — Lower and lean** (needs spare twine on a roller hook or a long loop):

1. Unwind 12–20 in (30–50 cm) of twine.
2. Lower the whole vine by that much, so the bare lower stem curls down to lie along the top of the bucket line.
3. Slide the hook 16 in (41 cm) along the wire, all six vines in the same direction.
4. Repeat every 1–2 weeks. The fruiting zone stays at 3–6 ft (0.9–1.8 m).

A six-bucket row is short, so you get only a few lowerings before the stems pile up at the end. That is enough to take most vines through August.

**Option 2 — Over the wire:** let the tip arch over the wire and grow down the other side 2–3 ft (0.6–0.9 m). Simpler, but the top trusses end up shaded and harder to reach.

Either way, top the vines in September (below).

### Leaf Stripping

- Remove leaves **below the lowest ripening truss** once its fruit start to color.
- Never more than **2–3 leaves per vine per week**.
- Keep leaves above ripening fruit on the south face: they shade the fruit from sunscald in July and August.
- Strip in dry weather, in the morning, with clean hands or snips.
- Bare lower stems improve airflow and keep leaves off the wet perlite, which cuts disease.

### Topping

Fruit set after mid-September will not ripen before frost. About **4 weeks before the first frost date**, in the **third week of September** (SA: third week of March), pinch out the growing tip of every vine, one leaf above the top truss. The plant then puts its effort into the fruit already set.

### Tomato Harvest

- Pick at **breaker stage** (the first blush of color) or later. Fruit picked at breaker ripens fully indoors with no loss of flavor and is less likely to crack or be eaten by birds.
- Twist and lift, or cut the stem above the calyx.
- In a heat wave, pick at breaker. Tomatoes ripen poorly on the vine above about 85–90°F (29–32°C).
- Store ripe tomatoes at room temperature, not in the refrigerator, unless cut.
- At the first frost warning, pick every mature green fruit and ripen it indoors.

---

[↑ Back to TOC](#table-of-contents)

## Cucumber

### Cucumber Parameters

| Parameter | Value |
|-----------|-------|
| **Zone and system** | Zone A, 1 per bucket |
| **EC** | Tank 2.0–2.4 alone, 2.2–2.5 with tomatoes |
| **pH** | 5.8–6.2 |
| **Temperature** | Day 72–82°F (22–28°C); night 61–72°F (16–22°C) |
| **Light (DLI)** | Minimum 20; good 25–35 mol/m²/day |
| **Days to first harvest** | About 50–65 days from sowing |
| **Trellis** | Twine to the overhead wire, umbrella-trained |
| **Harvest** | Firm, dark, uniform; before the seeds harden |

Cold nights below about 64°F (18°C) can make fruit bitter. Do not plant out until nights stay above that.

### Parthenocarpic or Bee-Pollinated

| Type | How it fruits | Notes |
|------|---------------|-------|
| **Parthenocarpic** (often sold as "greenhouse," "seedless," or "all-female") | Sets fruit **without pollination** | Highest yield per vine. Best choice for buckets. Fruit can be misshapen if bees pollinate it from nearby bee-pollinated cucumbers |
| Bee-pollinated (monoecious, standard garden types) | Needs pollen from male to female flowers | Outdoors, bees usually do it. Hand-pollinate if fruit withers at the tip |

Female flowers have a tiny cucumber behind the petals. Male flowers have a thin stem only.

### Umbrella Training

```mermaid
flowchart TB
    A["Transplant<br/>clip to twine"] --> B["Bottom 2 ft (0.6 m)<br/>remove all side shoots<br/>and flowers"]
    B --> C["Main stem to the wire<br/>one fruit per leaf node<br/>side shoots removed"]
    C --> D["At the wire<br/>pinch the main tip"]
    D --> E["Keep the top 2 side shoots<br/>let them hang over the wire"]
    E --> F["Pinch each one<br/>at 2-3 ft (0.6-0.9 m)<br/>fruit forms along them"]
```

1. **Bottom 2 ft (0.6 m):** remove every side shoot and every flower. Fruit this low stunts the young vine.
2. **Main stem:** clip it to the twine. Let **one fruit per leaf node** develop; remove side shoots.
3. **At the wire:** pinch out the main growing tip.
4. **Umbrella:** keep the top **two** side shoots. Drape them over the wire and let them hang down.
5. **Pinch** each hanging shoot at 2–3 ft (0.6–0.9 m). Fruit forms along them; later side shoots can be kept with one fruit and one leaf each.
6. Strip old yellow leaves from the bottom as the vine ages.

### Cucumber Harvest

- Pick **every 1–2 days** in summer. Cucumbers grow fast; an overgrown fruit slows the whole vine.
- Cut the stem with snips. Do not pull: the vines are brittle.
- Pick slicers at 7–9 in (18–23 cm), long greenhouse types at 12–14 in (30–36 cm), and pickling types at 3–5 in (8–13 cm).
- Store at about 50°F (10°C). Colder chills them; they turn soft and pitted.

---

[↑ Back to TOC](#table-of-contents)

## Pepper

### Pepper Parameters

| Parameter | Value |
|-----------|-------|
| **Zone and system** | Zone A, up to 2 per bucket |
| **EC** | Tank 2.5–3.0 with tomatoes, 2.0–2.5 without |
| **pH** | 5.8–6.2 |
| **Temperature** | Day 72–82°F (22–28°C); night 61–68°F (16–20°C) |
| **Light (DLI)** | Minimum 20; good 25–35 mol/m²/day |
| **Days to first harvest** | Sweet about 70–90 days from transplant; chili about 65–85 |
| **Support** | Stake or one twine per plant |
| **Harvest** | Green when full-size and firm; colored for sweetness and heat |

Flowers drop above about **86°F (30°C)** or below about **59°F (15°C)**. Plant out in mid-May, when nights stay above **50°F (10°C)**.

### Two Plants per Bucket

- Plant two transplants about 4–6 in (10–15 cm) apart in the center of the bucket.
- Put one dripper beside each plant after the first week.
- Two compact varieties do best. A large bell type can be grown one per bucket for bigger fruit.

### Support and Pruning

- Peppers are brittle. A fruit-loaded branch snaps in wind. Tie each plant to a twine from the wire, or to a stake pushed into the perlite.
- Remove the **first flower** (in the first fork) so the plant grows more leaves before it fruits.
- Remove leaves and shoots below the first fork.
- Do not prune the canopy otherwise. Pepper leaves shade the fruit from sunscald.

### Pepper Harvest

- Cut, do not pull. Leave a short stem.
- Picking green fruit early keeps the plant setting more. Leave some to color for flavor.
- Wear gloves to pick hot chilies, and keep hands away from the eyes.

---

[↑ Back to TOC](#table-of-contents)

## Eggplant

### Eggplant Parameters

| Parameter | Value |
|-----------|-------|
| **Zone and system** | Zone A, 1–2 per bucket |
| **EC** | Tank 2.5–3.0 with tomatoes, 2.0–2.5 without |
| **pH** | 5.8–6.2 |
| **Temperature** | Day 72–86°F (22–30°C); night 64–72°F (18–22°C). Fruit set slows below 68°F (20°C) |
| **Light (DLI)** | Minimum 18; good 22–30 mol/m²/day |
| **Days to first harvest** | About 70–90 days from transplant |
| **Support** | Stake or twine. Fruit is heavy |
| **Fruit** | About 4–6 per plant for large types; more for small Asian types |
| **Harvest** | Glossy, firm, springs back when pressed |

### Training Eggplant

- Plant out mid–late May, after the peppers; eggplant is the most cold-sensitive crop here.
- Let **2–3 main stems** grow from the first fork. Remove shoots below it.
- Tie each stem to its own twine or a stake.
- One plant per bucket gives larger fruit; two give more, smaller fruit.

### Eggplant Harvest

- **Glossy skin** means ready. Dull skin means overripe and seedy.
- Cut with snips. The calyx is often **spiny**: wear gloves.
- Pick regularly. An overripe fruit slows the plant.

---

[↑ Back to TOC](#table-of-contents)

## Pollination

Outdoors, wind and bees do most of the work. A little help raises fruit set, especially in heat or still weather.

### Tomatoes

Tomato flowers pollinate themselves, but the pollen only falls when the flower **vibrates**. Bumblebees do this by buzzing; wind does it a little.

- **Shake the trusses** or **tap each twine and the overhead wire** every 2–3 days while flowers are open.
- Or touch an electric toothbrush to the truss stem (not the flower) for 1–2 seconds.
- Do it **mid-morning to midday**, about 10:00–13:00, when the flowers are dry and the pollen is loose.
- Above about 90°F (32°C) by day, pollen is often sterile. Pollinate earlier in the morning, and keep the shade cloth on.

### Peppers and Eggplant

Both are self-pollinating. A gentle shake of each plant every few days during flowering helps. Eggplant flowers hang downward; a brief vibration on the flower stem works like it does for tomatoes.

### Cucumbers

- **Parthenocarpic:** no pollination needed.
- **Bee-pollinated:** if bees are scarce, pick a male flower in the morning, peel back its petals, and dab its pollen onto the center of a female flower. Or use a small soft brush.

### When Fruit Will Not Set

| Cause | Sign | Fix |
|-------|------|-----|
| Heat by day | Flowers drop in July heat waves | Shade cloth, morning pollination, heat-set varieties |
| Hot nights | Flowers drop even with shade | Nights above about 75°F (24°C). Wait for cooler nights |
| Cold nights | Flowers drop in May or October | Peppers and eggplant below 59°F (15°C). Plant out later |
| Too much nitrogen | Lush leaves, few flowers | Check EC and recipe; do not add extra nitrogen |
| Low light | Pale, stretched growth | Check for shade. See [Guide 04](04-lighting.md) |
| Water stress | Flowers drop after a missed-cycle day | Check the timer, alert, and drippers |

---

[↑ Back to TOC](#table-of-contents)

## Planting Calendar

At 38°N, with a last frost about April 15 (SA: October 15) and a first frost about October 20 (SA: April 20). Seed starting and transplant details are in [Shared Guide 01 — Seed Start Calendar](../shared/01-propagation.md#seed-start-calendar).

```mermaid
gantt
    title Dutch bucket crop calendar, 38°N, 2027 (SA: shift six months)
    dateFormat YYYY-MM-DD
    axisFormat %Y-%m-%d
    section Pepper
    Sow indoors           :p1, 2027-02-25, 2027-03-08
    Grow on               :p2, 2027-03-08, 2027-05-15
    In buckets            :p3, 2027-05-15, 2027-10-20
    section Eggplant
    Sow indoors           :e1, 2027-03-01, 2027-03-08
    Grow on               :e2, 2027-03-08, 2027-05-20
    In buckets            :e3, 2027-05-20, 2027-10-20
    section Tomato
    Sow indoors           :t1, 2027-03-15, 2027-03-22
    Grow on               :t2, 2027-03-22, 2027-05-05
    In buckets            :t3, 2027-05-05, 2027-10-20
    Top the vines         :milestone, 2027-09-18, 0d
    section Cucumber
    Sow in blocks         :c1, 2027-04-28, 2027-05-05
    In buckets            :c2, 2027-05-20, 2027-08-01
    section Second wave tomato
    Root suckers          :s1, 2027-06-15, 2027-07-10
    In spent buckets      :s2, 2027-07-25, 2027-10-20
```

| Crop | Sow (SA) | Into buckets (SA) | First picking (SA) |
|------|----------|-------------------|---------------------|
| Pepper | Late February–early March (late August–early September) | Mid-May, nights above 50°F (10°C) (mid-November) | Late July–August (late January–February) |
| Eggplant (aubergine) | Early March (early September) | Mid–late May (mid–late November) | August (February) |
| Tomato | Mid-March (mid-September) | Early–mid May (early–mid November) | July (January) |
| Cucumber | Late April–early May, straight into a block (late October–early November) | Mid–late May at 2–3 true leaves (mid–late November) | Late June–July (late December–January) |
| Second-wave tomato | Suckers rooted mid-June–early July (mid-December–early January) | Late July (late January) | September (March) |

Transplant into the buckets as described in [Shared Guide 01 — Dutch bucket](../shared/01-propagation.md#dutch-bucket): block pressed ½–1 in (13–25 mm) into the perlite, both drippers on the block for 7–10 days, then moved 2–3 in (5–8 cm) from the stem.

---

[↑ Back to TOC](#table-of-contents)

## Yields and Planning

| Crop | Planning figure | Per plan |
|------|-----------------|----------|
| **Indeterminate tomato** | **10–15 lb (4.5–6.8 kg) per vine per season** | Plan A or B: 6 vines, 60–90 lb (27–41 kg) |
| Cucumber | Rough guide: 15–25 fruit per vine | Plan B: 6 vines, about 90–150 fruit by August |
| Sweet pepper | Rough guide: 6–10 fruit per plant | Plan A: 8 plants, about 50–80 fruit |
| Eggplant (aubergine) | About 4–6 fruit per plant (large types) | Plan A: 2–4 plants, about 8–24 fruit |

Only the tomato figure is a design number. The others vary widely with variety and summer heat; use them to plan meals, not budgets. [Guide 12 — Budget and Sourcing](12-budget-and-sourcing.md) uses the tomato figure.

What lowers yield most, in order:

1. Missed cycles and dry buckets in heat.
2. Late planting or an early end to the season.
3. Disease that runs unchecked in August.
4. Too many stems: unsuckered tomatoes, unpruned cucumbers.
5. Shade from a nearby tree or fence.

---

[↑ Back to TOC](#table-of-contents)

## Common Crop Problems

| Problem | Crop | Likely cause | Where to look |
|---------|------|--------------|---------------|
| Black, sunken patch at the blossom end | Tomato, pepper | Calcium transport: missed cycles, high EC, heat | [Guide 02 — Blossom-End Rot](02-nutrient-solution.md#blossom-end-rot-causes-and-fixes) |
| Cracks around the stem end | Tomato | Uneven water; big swings in uptake after rain or heat | Steady cycles; pick at breaker |
| White papery patch on the sunny side | Tomato, pepper | Sunscald | [Guide 04 — Shade Cloth](04-lighting.md#shade-cloth) |
| Yellowing between veins of lower leaves | Tomato | Magnesium | [Guide 02](02-nutrient-solution.md#magnesium-deficiency-in-tomatoes) |
| Wilting that does not recover overnight | Any | Root disease, wilt disease, dry bucket | [Guide 09 — Troubleshooting](09-troubleshooting.md) |
| Bitter fruit | Cucumber | Cold nights, water stress | Plant out later. Check runoff |
| Flowers drop | Pepper, eggplant, tomato | Heat or cold | [When Fruit Will Not Set](#when-fruit-will-not-set) |
| Pests: aphids, whitefly, spider mites, hornworms | Any | Outdoor pressure | [Guide 07 — Pests and Disease](07-pests-and-disease.md) |
| Leaf spots, early blight, powdery mildew | Tomato, cucumber | Wet leaves, crowding | [Guide 07](07-pests-and-disease.md) |

---

[↑ Back to TOC](#table-of-contents)

## Zone B Microgreens

Zone B is the same in every set: a small outdoor shelf for fast microgreens. It does not use the Dutch bucket tank.

### Shelf, Trays, and Crops

| Item | Value |
|------|-------|
| Shelf | 24 in × 20 in (61 cm × 51 cm), three tiers, about 48 in (122 cm) tall |
| Tier heights | About 12 in (30 cm), 28 in (71 cm), and 44 in (112 cm) |
| Trays | 6, each 10 in × 20 in (25 cm × 50 cm), two per tier |
| Media | Coco, 1–1¼ in (2.5–3 cm) |
| Crops | Sunflower, pea, radish, broccoli, amaranth, wheatgrass |
| Placement | East end of the site, beside the reservoir. See [Guide 04](04-lighting.md#zone-b-and-zone-c-placement) |

### Growing Protocol

1. Fill a tray with **1–1¼ in (2.5–3 cm)** of moist coco coir.
2. Broadcast seed. Press it in with a flat board.
3. **Blackout** for 2–4 days: an empty tray on top with a light weight.
4. Uncover when the shoots are about **1 in (2.5 cm)** tall. Full sun, or 40% shade in June–August (SA: December–February).
5. **Mist twice a day.** Bottom-water after the blackout.
6. Standard crops get **pH 5.8–6.2 water only**. Sunflower and pea may take EC **0.4–0.8 mS/cm** if the grow runs long. No other nutrients.
7. **Cut** at the coco when the first true leaves show, usually **7–14 days** from sowing.
8. **Sow a fresh tray every 3–5 days** for a steady supply.

| Tray | Crop | Sow rhythm |
|------|------|------------|
| 1 | Sunflower | Week 1 |
| 2 | Pea | Week 1 |
| 3 | Radish | Week 2 |
| 4 | Broccoli | Week 2 |
| 5 | Amaranth | Week 3 |
| 6 | Wheatgrass | Week 3 |

Full details in [zones.md — Zone B](../../zones.md#zone-b--microgreens).

---

[↑ Back to TOC](#table-of-contents)

## Zone C Root Vegetables

Zone C is the same in every set: six grow bags for root crops, at the south-east corner of the site.

### Bags and Feeding

| Bags | Size | Crop | Root depth to allow |
|------|------|------|---------------------|
| 2 | 5 US gal (19 L) | Radish | 8–10 in (20–25 cm) |
| 1 | 5 US gal (19 L) | Beet (beetroot) | 8–10 in (20–25 cm) |
| 3 | 10 US gal (38 L) | Carrot | 12–16 in (30–41 cm) |

- **Media:** 60% coco, 30% perlite, 10% vermiculite. See [Guide 05](05-growing-media.md#zone-c--coco-perlite-and-vermiculite-bags).
- **Feeding:** by hand or a small separate drip, **never from the Dutch bucket tank**, which runs far above the Zone C ceiling.
- **EC ceiling:** **2.0 mS/cm** for every Zone C crop, including beet (beetroot).
- **Stage EC, frequency, and pH:** follow the stage table in [zones.md — Zone C](../../zones.md#zone-c--root-vegetable-grow-bags).
- **Runoff:** water until about 20% runs out the bottom.
- **Bags** stand on a pallet or gravel so they never sit in water.

Planning yields for one season: radish **15 lb (6.8 kg)**, beet (beetroot) **8 lb (3.6 kg)**, carrot **20 lb (9.1 kg)**, **43 lb (20 kg)** in all.

### Radish

- Sow direct, ½ in (13 mm) deep, thinned to about 2 in (5 cm) apart.
- Ready in about **22–35 days**. Pick promptly: they turn woody and hot if left.
- Sow a few every 1–2 weeks in spring and fall. In July and August heat, radishes bolt and turn pithy; pause or grow them in light shade.

### Beet

- Each "seed" is a cluster of 2–4 seeds. Sow ½ in (13 mm) deep and **thin each cluster to one** seedling.
- Ready in about **50–70 days**. Pick at 1½–3 in (4–8 cm) across.
- Black, corky patches inside the root point to **boron** shortage. A complete hydroponic fertilizer supplies boron; check that the feed is complete and pH is in range.
- Young beet leaves are good as greens.

### Carrot

- Choose short or medium types for bags: **Nantes, Amsterdam, or Paris Market**.
- Sow shallow, about ¼ in (6 mm), and keep the surface moist until they come up, which can take 1–3 weeks.
- **Thin to about 2 in (5 cm)** apart.
- Ready in about **70–90 days**.
- Forked or stunted roots mean stones, clumps, or a crust in the media. Keep the mix loose.

---

[↑ Back to TOC](#table-of-contents)

## Harvest and Food Safety

Pick into clean bins, keep fruit off the ground, and wash hands before harvest. Harvest timing for fruiting crops, washing, storage temperatures, waiting times after cleaning or spraying, and what to throw away are in [Shared Guide 03 — Harvest and Food Safety](../shared/03-harvest-and-food-safety.md).

Points that matter most for Dutch buckets:

- Never harvest fruit that has touched spilled nutrient solution or runoff, and never fruit lying in the drain rail. Wash it or discard it.
- Respect the label waiting time after any spray. See [Guide 07](07-pests-and-disease.md).
- Do not eat fruit from vines that have just had a bleach or peroxide cleaning step run near them until the waiting time in Shared Guide 03 has passed.

---

[↑ Back to TOC](#table-of-contents)

## Quick Reference

| Item | Value |
|------|-------|
| Default plan (A) | North row 6 tomatoes; south row 8 peppers and 2–4 eggplant. EC 2.5–3.0 |
| Plan B | North row 6 tomatoes; south row 6 cucumbers. EC 2.2–2.5 |
| Plan C | Peppers and eggplant only, EC 2.0–2.5; or cucumbers only, EC 2.0–2.4 |
| Plants per bucket | Tomato 1, cucumber 1, pepper up to 2, eggplant up to 2 |
| Transplant EC | 1.4–1.6 |
| pH | 5.8–6.2 |
| Tomato training | Single leader. Sucker weekly at 2–4 in (5–10 cm). Lower and lean from the wire |
| Leaf stripping | Below the ripening truss, 2–3 leaves a week at most |
| Topping | Third week of September (SA: third week of March) |
| Cucumber training | Umbrella: bottom 2 ft bare, main stem to the wire, top 2 laterals down |
| Pollination | Shake trusses or tap the wire every 2–3 days, about 10:00–13:00 |
| Tomato yield | 10–15 lb (4.5–6.8 kg) per vine |
| Second wave | Rooted suckers into spent cucumber buckets in late July (SA: late January) |
| Zone B | 6 trays, coco 1–1¼ in, water only, cut at 7–14 days |
| Zone C | 6 bags, 60/30/10 mix, EC ceiling 2.0, 43 lb (20 kg) a season |

---

> **Previous:** [Guide 05 — Growing Media](05-growing-media.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 07 — Pests and Disease](07-pests-and-disease.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
