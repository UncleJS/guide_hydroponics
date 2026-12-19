# Guide 01 — Dutch Bucket Basics
## How Recirculating Drip-to-Drain Hydroponics Works

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [Where Dutch Buckets Come From](#where-dutch-buckets-come-from)
- [The Core Principle](#the-core-principle)
  - [Drip, Drain, Return](#drip-drain-return)
  - [Why Recirculate](#why-recirculate)
- [Anatomy of One Bucket](#anatomy-of-one-bucket)
- [Siphon Elbow Physics](#siphon-elbow-physics)
  - [How the Reserve Forms](#how-the-reserve-forms)
  - [Why the Bucket Never Drains Dry](#why-the-bucket-never-drains-dry)
  - [Keeping the Elbow Clear](#keeping-the-elbow-clear)
- [The Drain Rail and Why Fall Matters](#the-drain-rail-and-why-fall-matters)
  - [What 1 to 100 Means on the Ground](#what-1-to-100-means-on-the-ground)
  - [What Goes Wrong Without Fall](#what-goes-wrong-without-fall)
- [The Supply Side](#the-supply-side)
  - [Flow Budget](#flow-budget)
  - [Pressure and the Bypass Valve](#pressure-and-the-bypass-valve)
  - [Pressure-Compensating Drippers at Low Pressure](#pressure-compensating-drippers-at-low-pressure)
- [Runoff Percentage](#runoff-percentage)
  - [What Runoff Tells You](#what-runoff-tells-you)
  - [How to Measure Runoff](#how-to-measure-runoff)
  - [Reading the Result](#reading-the-result)
- [Cycle Timing](#cycle-timing)
  - [Starting Schedule From the Constants](#starting-schedule-from-the-constants)
  - [Adjusting for Weather](#adjusting-for-weather)
  - [Adjusting for Plant Size](#adjusting-for-plant-size)
  - [The Optional Night Cycle](#the-optional-night-cycle)
  - [Pump Energy](#pump-energy)
- [Root Zone Dynamics in Perlite](#root-zone-dynamics-in-perlite)
- [Failure Modes](#failure-modes)
  - [Failure A — Timer or Pump Stuck OFF](#failure-a--timer-or-pump-stuck-off)
  - [Failure B — Clogged Dripper](#failure-b--clogged-dripper)
  - [Failure C — Timer Stuck ON](#failure-c--timer-stuck-on)
  - [Failure D — Blocked Elbow or Rail](#failure-d--blocked-elbow-or-rail)
  - [Emergency Protocol](#emergency-protocol)
- [Dutch Bucket Compared With Ebb and Flow and NFT](#dutch-bucket-compared-with-ebb-and-flow-and-nft)
- [Pros and Cons](#pros-and-cons)
- [Key Numbers Reference Card](#key-numbers-reference-card)

## Where Dutch Buckets Come From

The Dutch bucket comes from greenhouse vegetable growing in the Netherlands. Commercial tomato and cucumber houses moved off soil in the 1970s and 1980s, first into rockwool slabs and then, for many smaller growers, into individual containers of inert media fed by drip lines. The **Bato bucket**, named after its Dutch maker, became the standard shape: a squat, square-ish pot with a recess in the back of the floor that takes a drain fitting and a short elbow.

The idea suits a home grower for the same reason it suited greenhouses. Each vine has its own root zone, the media is cheap and inert, and every bucket drains into one shared pipe. You can feed a row of large plants from one small pump and one tank.

---

[↑ Back to TOC](#table-of-contents)

## The Core Principle

### Drip, Drain, Return

A Dutch bucket system repeats one short cycle many times a day.

```mermaid
sequenceDiagram
    participant T as Timer
    participant P as Pump
    participant D as Drippers
    participant B as Bucket (perlite)
    participant R as Drain rail
    participant K as Reservoir
    T->>P: Power on (3-5 min)
    P->>D: Solution up the 1/2 in main
    D->>B: 2 drippers wet the perlite
    B->>B: Perlite fills, reserve tops up to about 1 in
    B->>R: Excess spills through the siphon elbow
    R->>K: Gravity return, 1:100 fall
    T->>P: Power off
    B->>B: Roots draw from perlite and reserve until next cycle
```

1. **Drip.** The timer starts the pump. Solution climbs the ½ in (13 mm) main and comes out of two drippers on each bucket.
2. **Soak.** The perlite wets from the top down. Water collects in the base until it reaches the elbow.
3. **Drain.** What the perlite and reserve cannot hold spills through the siphon elbow into the drain rail.
4. **Return.** The rail falls back to the reservoir. The runoff mixes with the tank again.
5. **Rest.** Between cycles the roots live in moist perlite with air in its pores, over a shallow pool in the base.

### Why Recirculate

Commercial growers often run Dutch buckets **drain-to-waste**: the runoff goes to the ground and every cycle uses fresh solution. That keeps the root zone chemistry exact, but it throws away 10–30% of every feed. A home station at 38°N would lose many gallons of nutrient solution a week to the soil.

Recirculating keeps that water and fertilizer. The price is that whatever the plants leave behind comes back to the tank. Runoff can carry salts the vines did not take, and a root disease in one bucket can reach the others through the shared solution. That is why this set relies on:

- **Full tank changes** every 7–10 days in summer and 10–14 days in spring and fall.
- **Runoff EC checks**, so salt build-up in the perlite shows before it hurts. See [Guide 02 — Runoff EC Monitoring](02-nutrient-solution.md#runoff-ec-monitoring).
- **Clean starts**: rinsed perlite, clean buckets, and healthy seedlings.

---

[↑ Back to TOC](#table-of-contents)

## Anatomy of One Bucket

| Part | What it does | In this build |
|------|--------------|---------------|
| Bucket | Holds the media and the root ball | Bato type, about 3 US gal (11 L) |
| Media | Holds the plant up, holds water and air | Coarse perlite, or perlite/LECA 70/30 |
| Drain recess | Low pocket in the floor where water gathers | Part of the bucket mold |
| Drain spigot | Takes water out through the floor into the rail | Sits in a hole in the top of the rail |
| Siphon elbow | Sets how much water stays in the base | About 1 in (25 mm) reserve |
| Drippers | Deliver solution to the media surface | Two 2 US gph (8 L/h) pressure-compensating drippers |
| Stakes | Hold each dripper where you put it | Near the block at first, then 2–3 in (5–8 cm) from the stem |
| Twine and clips | Hold the vine up | One twine per vine from the overhead wire |

```mermaid
flowchart TB
    DRIP["Two drippers on stakes<br/>2-3 in (5-8 cm) from stem"] --> TOP["Perlite surface<br/>wets first"]
    TOP --> MID["Perlite body<br/>moist, with air in the pores"]
    MID --> BASE["Base reserve<br/>about 1 in (25 mm) of solution"]
    BASE --> ELBOW["Siphon elbow<br/>sets the reserve level"]
    ELBOW --> SPIGOT["Drain spigot<br/>through the floor"]
    SPIGOT --> RAIL["Drain rail, 1-1/2 in PVC"]
```

Two drippers per bucket is deliberate. If one clogs, the other still wets half the root zone. Two points of wetting also spread the water across a wider part of the perlite.

---

[↑ Back to TOC](#table-of-contents)

## Siphon Elbow Physics

### How the Reserve Forms

The elbow is a short 90° fitting pushed onto the bottom drain fitting (the spigot) from inside the bucket. It turns **up**: its open mouth faces straight up, and its rim stands about **1 in (25 mm)** above the floor of the recess. Water can only leave the bucket by rising over that rim and falling down through the elbow and the spigot.

- During a cycle, solution soaks down through the perlite and gathers in the recess.
- The level rises until it reaches the elbow's rim. Then it spills over the rim, down the elbow and spigot, and into the rail.
- When the cycle stops, the spill stops. The water below the rim stays where it is. That pool is the **reserve**, about **1 in (25 mm)** deep.

How much the reserve holds depends on the bucket's floor area. For a 3 US gal (11 L) Bato bucket it is roughly 1–2 qt (1–2 L). The moist perlite above it holds more.

### Why the Bucket Never Drains Dry

The name says "siphon," and on a strong flush the elbow acts as one for a moment. Water pouring over the rim fills the elbow and spigot, and the falling column in the rail hole pulls it through faster than a plain overflow would. As soon as the bucket level drops back to the rim, air gets in at the open mouth, the siphon breaks with a gurgle, and flow stops.

With the gentle flow from two 2 US gph (8 L/h) drippers, the elbow mostly behaves as a short standpipe and simply spills over its rim. Either way the bucket keeps water up to the rim, never less, because the mouth faces up and the level cannot be drawn below it. That is why a Dutch bucket is forgiving of a short power cut and why a stuck-ON timer does not drown roots: the elbow keeps a pool, but it never lets the bucket fill.

```mermaid
stateDiagram-v2
    [*] --> Resting
    Resting: Reserve about 1 in, perlite moist
    Resting --> Filling: Pump on
    Filling: Perlite wets, level rises in the recess
    Filling --> Spilling: Level reaches the elbow rim
    Spilling: Excess runs to the rail
    Spilling --> Siphoning: Strong flow fills the elbow and spigot
    Siphoning: Brief siphon drains the excess
    Siphoning --> Resting: Level back at the rim, air enters, siphon breaks
    Spilling --> Resting: Pump off, spill stops
```

### Keeping the Elbow Clear

The elbow is the one fitting in the bucket that can block, and a blocked elbow turns the bucket into a pot without a drain hole.

- **Seat it firmly** on the spigot so it cannot float off or twist.
- **Keep the mouth pointing straight up.** A tipped or sideways elbow loses the reserve or lets perlite pour in. Check it after you fill the perlite.
- **Use coarse perlite.** Fine perlite and dust wash into the recess and can bridge the mouth. Rinse the perlite before filling. See [Guide 05 — Growing Media](05-growing-media.md#rinsing-and-pre-wetting).
- **Optional:** a handful of rinsed LECA around the elbow keeps perlite and roots off its mouth.
- **Check outlets weekly.** Look into the rail holes and at each spigot for root tips. By late summer, roots will try to follow the water into the rail.

---

[↑ Back to TOC](#table-of-contents)

## The Drain Rail and Why Fall Matters

### What 1 to 100 Means on the Ground

Each row sits on a **1½ in (40 mm) PVC drain rail**. The bucket spigots drop into holes in the top of the pipe. The rail falls **1:100** toward the reservoir: for every 100 units of length, it drops 1. Over an 8 ft (2.4 m) row, that is about **1 in (25 mm)**.

| Rail length | Drop at 1:100 |
|-------------|---------------|
| 4 ft (1.22 m) | About ½ in (12 mm) |
| 8 ft (2.44 m) | About 1 in (24 mm) |
| 10 ft (3.05 m) | About 1¼ in (30 mm) |

The high (west) end is capped. The low (east) end is open over the reservoir. Check the fall with a level and a 1 in (25 mm) block under the low end of the level: on an 8 ft rail, the bubble should center when the block is under the low end.

### What Goes Wrong Without Fall

A 1½ in pipe carries the runoff from six buckets easily. The fall matters for what happens **after** the flow stops.

| Rail condition | What you see | Why it matters |
|----------------|--------------|----------------|
| Even 1:100 fall | Rail runs dry within minutes of the cycle ending | Nothing stands, nothing warms, nothing grows in the pipe |
| Flat or level | A long shallow pool along the rail | Standing solution warms in the sun, grows algae, and slimes |
| Sag between supports | A pool in each low spot | Roots that reach the rail find standing water and mat the pipe. Stagnant pockets favor root disease |
| Back-fall (rises toward the tank) | Runoff backs up under the first buckets | Bucket spigots sit in water. The elbow cannot drain the bucket properly |
| Too steep | Fast, noisy return; splashing at the tank | Works, but aerosol and splash around the tank lid. Lower the high end |

Supports at every second bucket (about every 32 in, 81 cm) stop the pipe from sagging under the weight of wet buckets. A full bucket of wet perlite and a grown vine weighs roughly 15–25 lb (7–11 kg). Twelve of them put a real load on a thin pipe in summer heat, when PVC is softer.

---

[↑ Back to TOC](#table-of-contents)

## The Supply Side

### Flow Budget

| Item | Value |
|------|-------|
| Drippers | 24, each 2 US gph (8 L/h) at full rating |
| Total dripper demand | 48 US gph (182 L/h), about 0.8 US gal (3.0 L) a minute |
| Per bucket | 4 US gph (15 L/h) from two drippers |
| Per bucket, 3-minute cycle | About 0.2 US gal (0.76 L) at full rating |
| Per bucket, 5-minute cycle | About 0.33 US gal (1.26 L) at full rating |
| All 12 buckets, 3–5 minutes | About 2.4–4 US gal (9.1–15 L) per cycle |
| Pump | 400 US gph (1,500 L/h) rated, about 25 W |

The drippers can take only a fraction of what the pump moves. That is fine. The pump's rated flow is at zero lift; lifting solution from the tank to the top of the buckets costs some of it, and the rest returns through the bypass.

During a cycle, a few gallons of solution are out of the tank: in the lines, wetting the perlite, and running down the rails. That is one reason the reservoir has a **20 US gal (76 L) minimum**. Below it, the pump can suck air near the end of a cycle.

### Pressure and the Bypass Valve

The ½ in (13 mm) bypass valve sits on a tee right after the pump and returns flow straight to the tank.

- **Bypass wide open:** most flow goes back to the tank, line pressure is low, the far drippers run weakly.
- **Bypass closed:** all of the pump's push goes to the mains. Pressure is as high as this pump can make.
- **Set point:** close the bypass until the farthest dripper on each row runs as strongly as the nearest. Then mark the handle.

The bypass also keeps the pump from working against a near-closed outlet, and its return stream stirs the tank so the EC and pH reading at the surface match the bottom.

### Pressure-Compensating Drippers at Low Pressure

A pressure-compensating (PC) dripper has a small rubber diaphragm that holds its flow steady across a range of pressures. Most PC drippers need around 10 psi (0.7 bar) before they start compensating. A small submersible pump lifting a few feet does not reach that.

What this means in practice:

- The drippers behave more like plain emitters. Each one may give **less than its 2 US gph label**, and the near ones may give more than the far ones.
- The diaphragm still helps: it closes when the pump stops, so the main does not drain out through the lowest drippers between cycles.
- You set the cycle from what the drippers **actually** deliver, measured with a cup. Never from the label.

The catch-cup test: hold a cup under one dripper for exactly 1 minute. At its full rating, a 2 US gph dripper gives about **4.3 fl oz (126 ml)** a minute. Record all 24. Any dripper more than 15% below its row average needs cleaning or replacing.

---

[↑ Back to TOC](#table-of-contents)

## Runoff Percentage

### What Runoff Tells You

**Runoff percentage** is the share of a cycle's solution that runs out of the bucket instead of staying in the perlite.

Runoff % = solution that drained out ÷ solution the drippers delivered × 100

The design target is **10–20% of each cycle**. Runoff proves three things at once:

- The dripper is delivering. No runoff from a bucket that should have it means a clogged dripper or a kinked line.
- The perlite is full. Some solution passed all the way through, so the bottom of the root zone was wetted too.
- Salts are moving. Runoff carries salt out of the perlite and back to the tank, where the tank change removes it.

Too little runoff means the root zone is drying between cycles and salts are concentrating. Far too much means the perlite has less time to drain air back into its pores, solution spends longer warming on the rail, and the pump runs more than it needs to.

### How to Measure Runoff

Do this on one bucket per row, at a midday cycle, on a normal day for the season. You need a measuring jug and two cups.

1. **Measure what the drippers deliver.** On one cycle, pull both dripper stakes of the test bucket out and put them in a cup. Measure the total for the whole cycle. Put the stakes back.
2. **Lift the test bucket off the rail** onto two bricks beside it, with a jug under its spigot. Keep the elbow in place.
3. **Catch the runoff.** On the next cycle, catch everything that comes out of the spigot during the cycle and for 15 minutes after it ends.
4. **Calculate.** Runoff ÷ delivered × 100.
5. **Put the bucket back** on the rail and check its spigot is seated.

Example: the two drippers deliver 24 fl oz (710 ml) in a 4-minute cycle. The jug catches 3½ fl oz (104 ml). Runoff = 3.5 ÷ 24 × 100 ≈ **15%**. On target.

### Reading the Result

| Runoff | Meaning | Action |
|--------|---------|--------|
| 0% | Dripper or line blocked, or the perlite is dry and channelling | Check both drippers with a cup. Hand-water the bucket. Clean or replace |
| Under 10% | Root zone dries between cycles | Add 1 minute to the cycle, up to 5. At 5 minutes, check the drippers, then move to the next schedule up (60 → 30 minutes) |
| 10–20% | On target | No change |
| Over 20% | More than the plant needs | Take 1 minute off, down to 3 |
| Over 20% at 3 minutes | Small plants, cool weather, or strong drippers | Acceptable in a recirculating system. It falls as the vines grow and the weather warms |

**The low side is the rule that matters.** The timer cannot go below its 3-minute minimum, and a young plant cannot drink a 3-minute cycle. High runoff in May is normal. Runoff under 10% in August is a problem.

---

[↑ Back to TOC](#table-of-contents)

## Cycle Timing

### Starting Schedule From the Constants

| Season | On time | Interval | Window |
|--------|---------|----------|--------|
| Spring and fall | 3–5 minutes | Every 60 minutes | From 1 hour after sunrise to 1 hour before sunset |
| Summer | 3–5 minutes | Every 30 minutes | 07:00 to 19:00 |
| Summer night (optional) | 3–5 minutes | One cycle | For example 02:00 |

In mid-May at 38°N, sunrise is about 06:00 and sunset about 20:00 (daylight saving time), so the spring window runs about 07:00 to 19:00, about 13 cycles. In late September it shrinks to about 08:00 to 18:00. Reprogram the window once a month in spring and fall. The summer schedule gives 25 cycles from 07:00 to 19:00.

**When to switch to summer:** when afternoon highs hold above **85°F (29°C)**, or when midday runoff stays under 10% at 5 minutes on the 60-minute schedule. In this climate that is usually early to mid-June (SA: early to mid-December). Switch back in September (SA: March) when highs fall and runoff climbs.

### Adjusting for Weather

| Weather | Plant water use | Adjustment |
|---------|-----------------|------------|
| Cool, overcast, or rainy day | Low | Leave the schedule. Runoff rises; that is fine. Drop to 3 minutes for a long cloudy spell |
| Normal sunny day | Medium | Schedule as set |
| Hot, windy day | High | 5 minutes on the summer schedule |
| Heat wave, 90–100°F (32–38°C) | Very high | 5 minutes every 30 minutes, 40% shade cloth, and the optional night cycle |
| Rain on the perlite | Adds water | No change. Rain is low EC and dilutes the tank slightly |

Do not chase every cloud. One schedule a week, set from the runoff test, is enough. The perlite and reserve carry the plants across a day of misjudged weather.

### Adjusting for Plant Size

| Plant stage | Roots | Cycle |
|-------------|-------|-------|
| Transplant, first 7–10 days | Still in the block | Spring schedule, 3–5 minutes, both drippers on the block. Runoff runs high |
| Established, below the wire | Through the perlite | Move drippers 2–3 in (5–8 cm) from the stem. Adjust by runoff |
| Full size, fruiting | Matting the base | Summer schedule in heat. 5 minutes on hot days. Check runoff weekly |
| After topping in September | Use falls | Back to the fall schedule |

Peppers and eggplant (aubergine) use less water than a fruiting tomato or cucumber. They share the same timer, so their buckets run a little more runoff. That is acceptable. Do not fit bigger drippers to the tomato buckets to compensate. Unequal drippers make the catch-cup check meaningless.

### The Optional Night Cycle

Plants use little water at night, so the summer schedule stops at 19:00. On heat-wave nights when the air stays above about 75°F (24°C), large vines keep drawing water. One cycle around 02:00 refills the reserve before the morning. Skip it the rest of the time. Wet perlite on cool nights only feeds fungus gnats and algae.

### Pump Energy

The pump draws about 25 W whether the bypass is open or closed.

| Schedule | Minutes a day | Energy a day | Energy a month | Cost a month at $0.15/kWh (R2.70/kWh) |
|----------|---------------|--------------|----------------|------------------------------------|
| Summer, 25 cycles × 3–5 min | 75–125 | 31–52 Wh | 0.9–1.6 kWh | $0.14–$0.23 (R3–R4) |
| Spring and fall, about 13 cycles × 3–5 min | 39–65 | 16–27 Wh | 0.5–0.8 kWh | Under $0.15 (R3) |

The smart plug and timer add a few watts of standby. Power is not a reason to run fewer cycles.

---

[↑ Back to TOC](#table-of-contents)

## Root Zone Dynamics in Perlite

Perlite is expanded volcanic glass. Coarse grades have large air spaces between the grains and fine pores inside each grain. After a cycle drains, the big spaces fill with air and the small pores hold water. A root in coarse perlite always has both.

```mermaid
flowchart LR
    C1["During cycle<br/>pores fill<br/>air pushed out"] --> C2["0-15 min after<br/>excess drains<br/>air drawn back in"]
    C2 --> C3["Between cycles<br/>moist grains, air between<br/>reserve below"]
    C3 --> C4["Next cycle<br/>fresh solution<br/>fresh air exchange"]
    C4 --> C1
```

Three layers form in every bucket:

| Layer | Depth | Conditions | Roots there |
|-------|-------|------------|-------------|
| Top | 1–2 in (2.5–5 cm) | Dries fastest, warm, bright at the surface | Few. Algae can grow if light reaches it |
| Body | Most of the bucket | Moist, airy, the best root zone | Most of the feeding roots |
| Base | The 1 in (25 mm) reserve and just above | Wet, less air | Thick roots that draw water. White and firm when healthy |

Each cycle does two jobs: it brings water and nutrients, and as it drains, it pulls fresh air down into the perlite. That is why a few short cycles beat one long one, and why a bucket that stops draining (blocked elbow) suffers fast even though it has plenty of water.

Healthy roots in a Dutch bucket are white to cream and firm, filling the base by midsummer. Brown, slimy roots with a sour smell mean root rot. See [Guide 07 — Pests and Disease](07-pests-and-disease.md).

---

[↑ Back to TOC](#table-of-contents)

## Failure Modes

### Failure A — Timer or Pump Stuck OFF

**The main risk in this system.** The timer fails, the pump seizes, a breaker or GFCI trips, the smart plug drops power, or the float holds the pump off because the tank is low.

| Time after the last cycle, 90–100°F (32–38°C) afternoon | What happens |
|---------------------------|--------------|
| 0–2 hours | Nothing visible. Plants draw from the moist perlite |
| 2–6 hours | Top perlite dry. Reserve falling. Large vines may droop in the hottest hour |
| 6–12 hours | Perlite and reserve exhausted in the largest buckets. Wilting that does not recover in shade |
| Beyond 12 hours | Leaf scorch, flower and fruit drop, blossom-end rot in the weeks after |

On a mild day the store lasts much longer. Plan for the hot-afternoon number.

**Protection:** the **missed-cycle alert**, required from Tier 1. The smart plug watches the pump's power draw. No draw for **2 scheduled cycles** sends a phone alert: within about an hour on the summer schedule, or two hours in spring and fall. That is far inside the 6–12 hour window. See [Guide 13 — Automation](13-automation.md).

### Failure B — Clogged Dripper

A single dripper clogs with perlite dust, algae, a root tip, or hard-water scale. Its bucket gets half its water from the other dripper. If both clog, the bucket gets nothing, while the timer, pump, and smart plug all report normal.

**Signs:** one vine wilting while its neighbors stand. Dry perlite under one dripper. No runoff from that bucket.

**Protection:** two drippers per bucket, the weekly catch-cup rotation, a daily walk past every bucket, and filtering. [Guide 03 — Water Quality](03-water-quality.md#dripper-clogging) covers causes and cleaning.

### Failure C — Timer Stuck ON

The pump runs without stopping. The buckets keep draining through their elbows, so roots are **not** flooded. The plants are fine for days.

The risks are elsewhere:

- **Pump runs dry.** If a fitting splits or a spaghetti line pops off, solution sprays out and does not return. The tank falls. A submersible pump that runs dry overheats and fails, and can melt.
- **Solution warms.** Continuous running through sun-warmed lines and rails heats the tank.
- **Perlite never drains to air.** Over many hours, less oxygen in the root zone.

**Protection:** the **low-level float** that cuts pump power below the 20 US gal (76 L) minimum, required from Tier 1. When it cuts the pump, the missed-cycle alert follows, so you hear about it.

### Failure D — Blocked Elbow or Rail

Roots or perlite block an elbow, or roots mat a rail. The bucket stops draining and fills up like a pot without a drain hole. Roots in standing water lose oxygen within hours in summer heat.

**Signs:** water standing at the perlite surface after a cycle. Overflow over the bucket rim. A rail that stays full.

**Protection:** coarse, rinsed perlite; the weekly outlet check; a 1:100 fall with supports so nothing sags.

### Emergency Protocol

```mermaid
flowchart TD
    A["Alert or wilting seen"] --> B{"Is the pump running<br/>when it should?"}
    B -- "No" --> C{"Tank above<br/>20 US gal line?"}
    C -- "No" --> D["Float has cut the pump.<br/>Find the leak, refill,<br/>pump restarts on next cycle"]
    C -- "Yes" --> E{"Power at the timer?"}
    E -- "No" --> F["Reset GFCI or breaker.<br/>Check smart plug state"]
    E -- "Yes" --> G["Timer or pump fault.<br/>Run the pump by hand.<br/>Swap the timer"]
    B -- "Yes" --> H{"Every bucket getting<br/>water?"}
    H -- "No" --> I["Clean or replace the<br/>blocked drippers"]
    H -- "Yes" --> J{"Water standing<br/>in a bucket?"}
    J -- "Yes" --> K["Clear the elbow and<br/>the rail hole"]
    J -- "No" --> L["Heat stress: shade,<br/>5-minute cycles,<br/>check solution temperature"]
    D --> M["Hand-water dry buckets:<br/>1-2 qt (1-2 L) of tank solution each"]
    F --> M
    G --> M
```

If you cannot restore the pump within a few hours on a hot day, hand-water each bucket with a jug of tank solution, 1–2 qt (1–2 L) slowly over the perlite, every 2–3 hours until the pump is back.

---

[↑ Back to TOC](#table-of-contents)

## Dutch Bucket Compared With Ebb and Flow and NFT

| Factor | Dutch bucket | Ebb and Flow | NFT |
|--------|--------------|--------------|-----|
| Best crops | Indeterminate tomato, cucumber, pepper, eggplant | Mixed fruiting and leafy | Lettuce, herbs, compact fruiting on a dedicated channel |
| Root zone | 3 US gal (11 L) of perlite per vine | Shared flood table of LECA | Thin film in a channel |
| Water delivery | Drip, 3–5 minutes every 30–60 minutes | Flood and drain a few times a day | Continuous film |
| Main failure | Timer **stuck OFF** | Timer **stuck ON** | Pump stops |
| Buffer when water stops | 6–12 hours on a hot afternoon | 8–24 hours in moist LECA | 15–30 minutes in warm weather |
| What a stuck-ON timer does | Low root risk; pump dry-run risk if the tank falls | Root rot in 2–4 hours | Normal operation |
| Required safety device | Low-level float cutoff plus missed-cycle alert | Stuck-ON cutoff | Fast pump-stop alert (see the NFT set) |
| Media | Coarse perlite | LECA | Almost none |
| Trellis | Overhead wire per row | Posts above tables | Limited |
| Replacing one plant | Lift one bucket | Dig into the table | Swap one net pot |
| Disease spread | Through the shared tank | Through the shared table and tank | Through the shared film |
| Small parts that clog | 24 drippers | None small | Inlet fittings |

A Kratky tote has no pump at all, so it has no timer fault. It is also limited to one fruiting plant per large tote and is hard to keep topped up for a big vine in summer.

---

[↑ Back to TOC](#table-of-contents)

## Pros and Cons

| Pros | Cons |
|------|------|
| Each vine has its own large root zone | 24 drippers to keep clean |
| Ideal for tall, long-season vines | The main fault (stuck OFF) is silent without an alert |
| Rides through short power cuts | Shared tank spreads root disease |
| Buckets drain, so a stuck-ON timer does not drown roots | More hardware than Ebb and Flow: rails, mains, spaghetti, drippers |
| Coarse perlite is light, cheap, and inert | Perlite dust needs a mask; light perlite can blow when dry |
| One plant can be swapped without disturbing the rest | Leafy crops are not grown in this Zone A |
| Recirculates, so little water or fertilizer is wasted | Runoff returns salts to the tank; changes every 7–14 days |

---

[↑ Back to TOC](#table-of-contents)

## Key Numbers Reference Card

| Item | Value |
|------|-------|
| Buckets | 12, about 3 US gal (11 L), 2 rows of 6 |
| Spacing | 16 in (41 cm) along the row, rows 36 in (91 cm) apart |
| Reserve per bucket | About 1 in (25 mm) |
| Drain rail | 1½ in (40 mm) PVC, 1:100 fall, about 1 in over 8 ft |
| Reservoir | 40 US gal (151 L), minimum 20 US gal (76 L) |
| Pump | 400 US gph (1,500 L/h), about 25 W, ½ in (13 mm) bypass |
| Drippers | 24 × 2 US gph (8 L/h) PC, two per bucket |
| Catch-cup at full rating | About 4.3 fl oz (126 ml) per dripper per minute |
| Spring and fall cycle | 3–5 min every 60 min, 1 hour after sunrise to 1 hour before sunset |
| Summer cycle | 3–5 min every 30 min, 07:00–19:00, one night cycle optional |
| Runoff target | 10–20% of each cycle |
| Summer water use | 0.5–0.8 US gal (2–3 L) per vine a day, 6–10 US gal (23–38 L) for 12 |
| Dry-out if cycles stop | About 6–12 hours on a 90–100°F (32–38°C) afternoon |
| Missed-cycle alert | No pump draw for 2 scheduled cycles |
| Dry-run cutoff | Low-level float below 20 US gal (76 L) |
| Trellis wire | 6½–7 ft (2.0–2.1 m) |

---

> **Previous:** [Guide 00 — System Overview](00-system-overview.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 02 — Nutrient Solution](02-nutrient-solution.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
