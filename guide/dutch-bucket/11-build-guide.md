# Guide 11 — Build Guide
## Frame, Rails, Buckets, Plumbing, Safety Wiring, Commissioning, and Zones B and C

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [What You Are Building](#what-you-are-building)
  - [Build Summary](#build-summary)
  - [Build Order](#build-order)
- [Tools](#tools)
- [Safety and Materials Rules](#safety-and-materials-rules)
- [Step 1 — Site Layout](#step-1--site-layout)
  - [Mark Out](#mark-out)
  - [Ground Preparation](#ground-preparation)
- [Trellis and Shade Frame](#trellis-and-shade-frame)
  - [Frame Plan](#frame-plan)
  - [Why One Combined Frame](#why-one-combined-frame)
  - [Loads](#loads)
  - [Step 2 — Setting the Posts](#step-2--setting-the-posts)
  - [Step 3 — Crossbars and Stringers](#step-3--crossbars-and-stringers)
  - [Step 4 — Row Wires](#step-4--row-wires)
  - [Step 5 — Top Frame and Knee Braces](#step-5--top-frame-and-knee-braces)
  - [Step 6 — Wind Mesh](#step-6--wind-mesh)
- [Step 7 — Reservoir](#step-7--reservoir)
- [Step 8 — Drain Rails](#step-8--drain-rails)
  - [Cutting and Drilling](#cutting-and-drilling)
  - [Supports and Fall](#supports-and-fall)
  - [Outlets](#outlets)
- [Step 9 — Buckets and Siphon Elbows](#step-9--buckets-and-siphon-elbows)
- [Step 10 — Pump and Supply Plumbing](#step-10--pump-and-supply-plumbing)
  - [Pump and Bypass](#pump-and-bypass)
  - [Row Mains](#row-mains)
  - [Spaghetti Lines and Drippers](#spaghetti-lines-and-drippers)
  - [Filter](#filter)
- [Step 11 — Power and Safety Wiring](#step-11--power-and-safety-wiring)
  - [Wiring Order](#wiring-order)
  - [Float Switch](#float-switch)
  - [Timer Program](#timer-program)
- [Step 12 — Commissioning](#step-12--commissioning)
  - [Water-Only Tests](#water-only-tests)
  - [Dripper Catch-Cup Audit](#dripper-catch-cup-audit)
  - [Perlite and Runoff](#perlite-and-runoff)
  - [Safety Tests Before Planting](#safety-tests-before-planting)
  - [Commissioning Record](#commissioning-record)
- [Step 13 — Shade Cloth](#step-13--shade-cloth)
- [Step 14 — Zone B Microgreens Station](#step-14--zone-b-microgreens-station)
  - [Materials for Zone B](#materials-for-zone-b)
  - [Coco Coir Preparation](#coco-coir-preparation)
  - [Filling and Seeding Trays](#filling-and-seeding-trays)
  - [Shelf Layout](#shelf-layout)
- [Step 15 — Zone C Root Vegetable Grow Bags](#step-15--zone-c-root-vegetable-grow-bags)
  - [Materials for Zone C](#materials-for-zone-c)
  - [Growing Medium Mix](#growing-medium-mix)
  - [Sowing Root Vegetables Direct](#sowing-root-vegetables-direct)
  - [Grow Bag Layout](#grow-bag-layout)
- [Common Build Mistakes](#common-build-mistakes)
- [Build Checklist](#build-checklist)

## What You Are Building

### Build Summary

| Part | Spec |
|------|------|
| Site | 13 ft × 10 ft (4.0 m × 3.0 m), long axis east–west, aisle on the south side (SA: north side) |
| Zone A | 9 ft × 6 ft (2.7 m × 1.8 m), 2 rows of 6 Bato buckets, 16 in (41 cm) centers along the row, rows 36 in (91 cm) apart |
| Frame | Six 4×4 posts, 8½ ft (2.59 m) above grade. Row wires at 7 ft (2.13 m), shade roof at 8½ ft |
| Rails | 1½ in (40 mm) PVC, one per row, 1:100 fall (about 1 in over 8 ft) to the tank |
| Reservoir | 40 US gal (151 L) tote below the rail outlets, 20 US gal (76 L) line marked |
| Pump | 400 US gph (1,500 L/h), about 25 W, ½ in (13 mm) bypass back to the tank |
| Supply | ½ in (13 mm) main per row, ¼ in (6 mm) spaghetti, two 2 US gph (8 L/h) PC drippers per bucket |
| Power | GFCI → smart plug → timer → float → pump |
| Zone B | Three-tier outdoor shelf, 6 trays |
| Zone C | 6 fabric grow bags |

Every number comes from [design constants](../design-constants.md#dutch-bucket-zone-a). Costs are in [Guide 12 — Budget and Sourcing](12-budget-and-sourcing.md).

### Build Order

```mermaid
flowchart TD
    S1["1. Site layout<br/>and ground"] --> S2["2-6. Frame:<br/>posts, crossbars,<br/>wires, top, mesh"]
    S2 --> S7["7. Reservoir<br/>set in place"]
    S7 --> S8["8. Drain rails<br/>1:100 fall"]
    S8 --> S9["9. Buckets<br/>and elbows"]
    S9 --> S10["10. Pump and<br/>supply plumbing"]
    S10 --> S11["11. Power and<br/>safety wiring"]
    S11 --> S12["12. Commissioning<br/>water only"]
    S12 --> G{"Float cutoff and<br/>missed-cycle alert<br/>both pass?"}
    G -- "No" --> S11
    G -- "Yes" --> P["Plant out"]
    S12 --> S13["13. Shade cloth<br/>in June"]
    S1 --> S14["14-15. Zones B and C<br/>any time"]
```

The plan in [Guide 00 — First-Season Week-by-Week Plan](00-system-overview.md#first-season-week-by-week-plan) spreads this over three weekends in April (SA: October): frame in week 1, rails and plumbing in week 2, commissioning in week 3.

---

[↑ Back to TOC](#table-of-contents)

## Tools

| Tool | Use |
|------|-----|
| Tape measure, 25 ft (7.5 m) | Layout |
| String line, stakes, marking paint | Layout and post positions |
| Post-hole digger or auger | Six holes, 10–12 in (25–30 cm) wide, about 3¾ ft (1.14 m) deep |
| Digging bar | Rocks and clay |
| 4 ft (1.2 m) level and a post level | Posts plumb; rail fall |
| A 1 in (25 mm) block | Rail fall check |
| Circular saw or handsaw | Lumber |
| Cordless drill and driver | Screws, pilot holes |
| ½ in (13 mm) spade or auger bit, 6 in (15 cm) long | Carriage bolt holes |
| Socket set | Bolts |
| **Hole saw sized to the bucket's drain spigot**, commonly 1–1¼ in (25–32 mm) | Rail holes. Measure your spigot first |
| Hole saw, ¾ in (19 mm), and a 2 in (51 mm) | Tank lid: riser and rail outlets |
| PVC cutter or hacksaw, deburring tool or 120-grit paper | Rails |
| Poly tubing cutter | ½ in main |
| ¼ in barb punch (hole punch for poly tubing) | Spaghetti barbs |
| Cable cutter, crimp tool or wrenches for wire-rope clips | Trellis cable |
| Step ladder, 6 ft (1.8 m) | Wires and top frame. A helper to hold it |
| Wheelbarrow, mixing hoe | Gravel or concrete |
| Measuring cups, 1 qt (1 L) jug, timer, notebook | Commissioning |
| Safety glasses, work gloves, dust mask, hearing protection | Throughout |

Tools are not in the Guide 12 bill of materials. Borrow or rent the post-hole auger.

---

[↑ Back to TOC](#table-of-contents)

## Safety and Materials Rules

1. **Call before you dig.** In the US, call 811 a few days before digging post holes. In SA, check with the municipality and your plans for buried services.
2. **Safety glasses for every cut and drill.** Gloves for PVC edges and cable ends.
3. **Mains power:** 120 V with an outdoor GFCI (SA: 230 V with a 30 mA earth-leakage device). Every connection in a weatherproof box with an in-use cover. Drip loops on every cord.
4. **Dust mask and eye protection** whenever you open or pour dry perlite.
5. **Test with plain water** before any nutrients.
6. **Materials in contact with solution:**

| Material | In contact with solution? |
|----------|---------------------------|
| HDPE or polypropylene tote, buckets, fittings | Yes |
| PVC pipe and fittings (rails) | Yes |
| Polyethylene irrigation tubing | Yes |
| Galvanized steel | **No.** Zinc leaches. Keep cable and hardware out of the water path |
| Pressure-treated lumber | **No.** Keep posts and cradles out of the water path; buckets sit on the rail, not on the lumber |
| Copper | **No** |

Ground-contact treated posts are fine for the frame. Nothing that drips into a bucket or the tank should run off treated wood.

---

[↑ Back to TOC](#table-of-contents)

## Step 1 — Site Layout

### Mark Out

```mermaid
flowchart TB
    subgraph N["North edge (SA: south edge)"]
        WM["Wind mesh, 12 in (30 cm) clear of the frame"]
    end
    subgraph SITE["Site 13 ft x 10 ft (4.0 m x 3.0 m)"]
        direction LR
        subgraph ZA["Zone A 9 ft x 6 ft (2.7 m x 1.8 m), west part"]
            R1["North row: 6 buckets on rail<br/>tall vines"]
            R2["South row: 6 buckets on rail<br/>36 in (91 cm) from the north row"]
        end
        T["Tank at the rail<br/>low (east) end"]
        BC["East end: Zone B shelf north,<br/>Zone C bags south-east"]
    end
    subgraph S["South side (SA: north side)"]
        AI["Aisle 24 in (61 cm)"]
    end
    N --> SITE --> S
    ZA --> T
    T --- BC
```

1. Stake the 13 ft × 10 ft (4.0 m × 3.0 m) site with the long axis east–west. Square it: the diagonals must match.
2. Mark the 12 in (30 cm) wind-break gap along the north edge and the 24 in (61 cm) aisle along the south edge (SA: mirror both).
3. Mark the 9 ft × 6 ft (2.7 m × 1.8 m) Zone A rectangle in the **west** part of the site. The tank sits at the **low (east) end** of the rails, inside that 9 ft.
4. Mark the two row center lines, **36 in (91 cm)** apart, each 18 in (46 cm) in from the long sides of Zone A.
5. Place Zone B and Zone C at the **east** end, past the tank: Zone B on the north side, Zone C in the south-east corner (SA: north-east). Never north of the vines. See [Guide 04 — Zone B and Zone C Placement](04-lighting.md#zone-b-and-zone-c-placement).
6. Mark the six post centers: the four corners of Zone A, plus the middle of each long side.

### Ground Preparation

- Clear weeds. Level the strip under each rail roughly; the fall is set with shims later.
- Lay **weed fabric** over Zone A, overlapped 6 in (15 cm), pinned. Light-colored fabric or gravel runs cooler than black.
- Dig the **tank pit** at the low end: see [Step 7](#step-7--reservoir).
- Confirm the outdoor GFCI receptacle is within reach of the tank. No extension-cord runs across the aisle.

---

[↑ Back to TOC](#table-of-contents)

## Trellis and Shade Frame

Guide 04 asks for shade posts at **8½ ft (2.59 m)**, braced, with the cloth about 2 ft (0.6 m) past the south edge, sides open, and never hung from the trellis wire. Guide 06 asks for a wire at **6½–7 ft (2.0–2.1 m)** over each row. This build does both with **one frame**.

### Frame Plan

```mermaid
flowchart LR
    subgraph NORTH["North long side, 2x6 stringer at 7 ft"]
        P1["Post NW"] --- P2["Post N-mid"] --- P3["Post NE"]
    end
    subgraph SOUTH["South long side, 2x6 stringer at 7 ft"]
        P4["Post SW"] --- P5["Post S-mid"] --- P6["Post SE"]
    end
    P1 -- "2x6 crossbar<br/>at 7 ft" --- P4
    P2 -- "2x6 crossbar<br/>at 7 ft" --- P5
    P3 -- "2x6 crossbar<br/>at 7 ft" --- P6
```

| Member | Size | Count | Where |
|--------|------|-------|-------|
| Posts | 4×4 × 12 ft, ground-contact rated | 6 | Zone A corners and long-side centers, 4½ ft (1.37 m) apart along each long side, 6 ft (1.83 m) across. Set **3½ ft (1.07 m)** deep, **8½ ft (2.59 m)** above grade |
| Crossbars | 2×6 × 8 ft | 3 | North–south, top edge at **7 ft (2.13 m)**, one at each post pair. They carry the row wires |
| Stringers | 2×6 × 10 ft | 2 | East–west along each long side at 7 ft. They tie the end posts to the center post, so wire tension stays inside the frame |
| Top plates | 2×4 × 10 ft | 2 | East–west along the post tops at 8½ ft |
| Top joists | 2×4 × 10 ft | 3 | North–south over each post pair, overhanging **2 ft (0.6 m) south** to carry the cloth past the south edge |
| Knee braces | 2×4, cut to about 24 in (61 cm) at 45° | 16–20 | Every post-to-crossbar, post-to-stringer, and post-to-top joint |
| Row wire | ⅛ in (3 mm) galvanized steel cable, 7×7 or 7×19 | 2 runs of about 10 ft (3 m) | Over each row center line, crossing all three crossbars. Spans of 4½ ft (1.37 m) |
| Wire hardware | Wire-rope clips, thimbles, one eye-and-eye turnbuckle per wire | 2 sets | Turnbuckle at the east end |

### Why One Combined Frame

- **Wire on two end posts alone** needs big end posts with diagonal earth anchors, because a 9 ft (2.7 m) wire carrying 150 lb (68 kg) of vines pulls hard on its ends. The center crossbar halves the span and the stringers take the pull.
- **A separate shade frame** would need another four to six posts in the same 9 ft × 6 ft footprint.
- **Posts at 8½ ft** clear the wire by 1½ ft (46 cm), so the cloth sits 12–20 in (30–51 cm) above the canopy, as Guide 04 asks.
- The center posts on each long side are **required** here, not optional: they carry the middle crossbar.

The frame is the same at every tier. Tier 1 sets the posts in tamped gravel; Tiers 2 and 3 set them in concrete. See [Guide 12](12-budget-and-sourcing.md#i-frame-trellis-and-shade).

### Loads

| Load | Planning figure |
|------|-----------------|
| One tomato vine with fruit, wet | About **25 lb (11 kg)** |
| One row wire, 6 vines | About **150 lb (68 kg)**, about 75 lb (34 kg) per 4½ ft span |
| Wire tension at a 2 in (5 cm) sag over a 4½ ft span | About **250 lb (113 kg)** |
| ⅛ in galvanized cable breaking strength | Around 1,700–2,000 lb (770–900 kg), by construction. Several times the working load |
| Turnbuckle | Eye-and-eye, ⁵⁄₁₆–⅜ in (8–10 mm), rated at least **500 lb (227 kg)** working load |
| Shade cloth in a 40 mph (64 km/h) gust | Roughly 250 lb (113 kg) on the whole roof. Cloth off before gusts of 35–40 mph (56–64 km/h) |

Tension: T ≈ w × L² ÷ (8 × sag), with w the load per foot. 16.7 lb/ft × 4.5² ÷ (8 × 0.167 ft) ≈ 250 lb. A tighter wire (less sag) means more tension, so do not crank the turnbuckle to make the wire bar-straight: 1–2 in (2.5–5 cm) of sag under full load is right. Wind loads are worked in [Guide 10 — Wind Loading on Tall Vines](10-climate-management.md#wind-loading-on-tall-vines).

### Step 2 — Setting the Posts

At 38°N the frost line is usually 24–30 in (61–76 cm). A 3½ ft (1.07 m) embedment is below it and gives the frame its stiffness.

1. Dig each hole **10–12 in (25–30 cm)** wide and about **3¾ ft (1.14 m)** deep.
2. Put **4 in (10 cm) of gravel** in the bottom. Tamp it. This drains the post end.
3. Stand the post on the gravel. It should stand **8½ ft (2.59 m)** above grade. Trim later if needed; set by the string line.
4. Brace it plumb in two directions with temporary stakes.
5. **Tier 1, gravel:** fill in 4–6 in (10–15 cm) layers of crushed gravel, tamping each layer hard with the digging bar. Re-check plumb every layer.
6. **Tiers 2 and 3, concrete:** fill with concrete mix, about **4 bags of 80 lb (36 kg)** per hole. Slope the top away from the post. Leave the bracing on for 48 hours before you load the post.
7. Check: all six posts in two straight lines, 4½ ft (1.37 m) apart along each line, 6 ft (1.83 m) between lines, plumb, and the tops level within ½ in (13 mm). Snap a level line at **7 ft (2.13 m)** on every post.

### Step 3 — Crossbars and Stringers

1. **Crossbars:** bolt one 2×6 across each north–south post pair, top edge on the 7 ft (2.13 m) line, on the inside faces. Two ½ in (13 mm) galvanized carriage bolts per post.
2. **Stringers:** bolt a 2×6 along each long side on the outside faces, top edge on the same line, crossing all three posts. Two bolts per post.
3. Mark the two **row center lines** on each crossbar, 18 in (46 cm) in from each end. These are the wire positions, directly over the rails.

### Step 4 — Row Wires

1. On the west crossbar, drill a ¼ in (6 mm) hole at each row mark, or fit a closed eye bolt. Thread the cable, loop it around a **thimble**, and clamp it with **two wire-rope clips** ("never saddle a dead horse": the saddle sits on the live end).
2. Run the cable east over the center crossbar. Sit it in a shallow saw notch or a screw-in hook so it cannot slide sideways.
3. At the east crossbar, fit an **eye-and-eye turnbuckle**, opened out fully, to an eye bolt. Clamp the cable to the turnbuckle's other eye the same way.
4. Tighten the turnbuckle until the empty wire has about ½ in (13 mm) of sag per span. It sags more as the vines load it.
5. The wire stands at **7 ft (2.13 m)**. The optional fall cover is film over this frame, so the wire height does not change for it. See [Guide 10 — Fall Cover on This Frame](10-climate-management.md#fall-cover-on-this-frame).
6. Keep the galvanized wire and clips **above** the buckets only, never over the open tank.

### Step 5 — Top Frame and Knee Braces

1. Screw or bolt a 2×4 top plate along each line of post tops at 8½ ft (2.59 m).
2. Lay the three 2×4 north–south joists across the plates, one over each post pair, each overhanging **2 ft (0.6 m) south** of the south plate. Fix with structural screws or hurricane ties.
3. Cut 2×4 knee braces about 24 in (61 cm) long, 45° on both ends. Fit one each side of the post at every crossbar, stringer, and top-plate joint. Two structural screws at each end.
4. Shake the frame by hand at a corner. It should not rack. Add braces where it does.
5. Drive cloth hooks or screw eyes every 18–24 in (46–61 cm) along the outer edges of the top frame for the shade cloth clips.

### Step 6 — Wind Mesh

- 50% wind-break mesh, about 4 ft (1.2 m) tall, on its own short posts or stand-off brackets, 12 in (30 cm) clear of the frame, along the **north and east** edges (SA: south and east), as in [Guide 00 — Week 1](00-system-overview.md#week-1--site-and-frame).
- Never tie mesh to the trellis wire.
- Keep it low enough at the east end not to shade the rows in the early morning.

---

[↑ Back to TOC](#table-of-contents)

## Step 7 — Reservoir

The tank sits at the low (east) end of the rails, **below the rail outlets**, so the rails drain into it by gravity.

| Item | Spec |
|------|------|
| Tote | 40 US gal (151 L) or a little larger, HDPE, black or dark inside, with a close-fitting lid |
| Outside | White paint or reflective wrap. Tier 2 and up: plus 1 in (25 mm) foam board on the sides and lid |
| Position | In shade, or shaded by its own lid board and the south row's canopy |
| Height | The lid sits at least **2 in (5 cm) below** the rail outlets |

**Getting the height right.** The rails sit low on their supports, with the outlet end about 6 in (15 cm) above grade. A tote 18–22 in (46–56 cm) tall will not fit below that standing on the ground. Sink it:

1. Dig a pit to the tote's footprint, deep enough that the lid ends up about **2 in (5 cm) above grade**.
2. Put 2 in (5 cm) of gravel in the bottom so it drains. The ground around the pit also keeps the tank cooler in summer.
3. Set the tote level in the pit. Backfill around it lightly; do not let soil wash in.
4. If your ground is wet or rocky, set the tote on grade and raise the rails on taller cradles instead, keeping the 1:100 fall and the 2 in drop into the tank.

**Mark the lines.** Fill with measured water and mark the inside wall with a paint pen. Read every line with the pump off and the buckets drained back:

- **20 US gal (76 L): MINIMUM**. The float cuts the pump here.
- **25 US gal (95 L)**: top up now. Below this, the float soon cuts cycles short.
- **28 US gal (106 L)**: top up today.
- **40 US gal (151 L): FULL**.

**Lid holes:**

- Two holes of about 2 in (51 mm) for the rail outlet tails, one per rail.
- One ¾ in (19 mm) hole for the pump riser and power cord, with a grommet or split hose.
- A small notch for the float cable.
- Everything else light-tight. Light in the tank grows algae.

---

[↑ Back to TOC](#table-of-contents)

## Step 8 — Drain Rails

### Cutting and Drilling

| Item | Value |
|------|-------|
| Pipe | 1½ in (40 mm) PVC, two 10 ft (3.05 m) lengths |
| Length | About 9 ft (2.74 m) each: 8 ft (2.44 m) under the buckets plus the tail to the tank |
| Holes | One per bucket, **16 in (41 cm) centers**, the first 8 in (20 cm) from the high (west) end |
| Hole size | Sized to the bucket's drain spigot, commonly 1–1¼ in (25–32 mm). Snug, not tight |

1. Measure your bucket's drain spigot. Cut a test hole in a scrap and check the fit.
2. Lay each rail on a flat surface. Snap a chalk line along the top so all six holes sit in a straight line on top dead center.
3. Mark holes at 8, 24, 40, 56, 72, and 88 in (20, 61, 102, 142, 183, and 224 cm) from the high end.
4. Drill with the hole saw at low speed. Deburr every hole and both cut ends. Shake out the chips.
5. **High end:** push-fit end cap, **not glued**. You pull it off to flush the rail and drain it for winter.
6. **Low end:** a 1½ in elbow pointing down, cemented, with a short tail into the tank lid hole.

### Supports and Fall

```mermaid
flowchart LR
    H["High end, west<br/>end cap, push-fit<br/>about 7 in (18 cm) above grade"] --> S1["Support"] --> S2["Support"] --> S3["Support"] --> L["Low end, east<br/>about 6 in (15 cm) above grade<br/>elbow down into the tank"]
```

| Item | Value |
|------|-------|
| Fall | **1:100**: about **1 in (25 mm) over 8 ft (2.44 m)** |
| Supports | **4 per rail**, about every **32 in (81 cm)**, one at every second bucket |
| Tier 1 | Concrete pavers, shimmed with offcuts of paver or plastic shims |
| Tier 2 | Timber cradles: a short 2×4 block with a 1½ in notch, on a paver |
| Tier 3 | Adjustable supports (screw jack pedestals or threaded-rod cradles) on pavers |

1. Set the low-end support so the outlet elbow sits **at least 2 in (5 cm) above the tank lid**.
2. Set the high-end support **1 in (25 mm) higher** for an 8 ft run.
3. Set the two middle supports on a string line pulled tight between the end supports.
4. Check the fall. Lay a straight 8 ft (2.4 m) board on the rail with the level on it and a **1 in (25 mm) block** under the board's low end: the bubble should center. With a 4 ft (1.2 m) level alone, use a **½ in (13 mm) block** and check each half of the rail.
5. Pour a bucket of water in at the high end. It must all run out at the low end, with none standing anywhere. A sag shows as a puddle when you tilt the pipe slightly and look in with a flashlight.

The reasons are in [Guide 01 — The Drain Rail and Why Fall Matters](01-dutch-bucket-basics.md#the-drain-rail-and-why-fall-matters).

### Outlets

- Each outlet tail drops through its lid hole into the tank, ending **above the full line** so it never runs uphill or siphons back.
- Fit a coarse screen (a cut square of mesh held with a hose clamp) over the tail end to catch leaves and stray perlite.
- Cement only the outlet elbow and tail. Keep the high-end cap push-fit.

---

[↑ Back to TOC](#table-of-contents)

## Step 9 — Buckets and Siphon Elbows

Follow [Guide 05 — Siphon Elbow Installation](05-growing-media.md#siphon-elbow-installation):

1. Check each bucket's drain recess and hole are clean, with no molding flash.
2. Push the elbow firmly into the hole from the inside. Snug enough not to lift when the bucket fills.
3. Turn it so the **open end points straight up**. Its rim sets the reserve at about **1 in (25 mm)**; water over the rim siphons down and drains.
4. Put a **handful of LECA** around the elbow, or wrap the open end with a square of plastic mesh, so perlite cannot wash in.
5. Seat each bucket on the rail with its drain spigot in its rail hole. All twelve should sit level side to side, with the rail carrying them.
6. Do **not** add perlite yet. Perlite goes in during commissioning, after the water-only tests.

---

[↑ Back to TOC](#table-of-contents)

## Step 10 — Pump and Supply Plumbing

```mermaid
flowchart LR
    PUMP["Pump on the tank floor<br/>400 US gph, about 25 W<br/>intake screen on"] --> TEE["Tee just above the pump"]
    TEE --> BYP["1/2 in bypass valve<br/>back into the tank"]
    TEE --> FIL["In-line 150-mesh filter<br/>Tier 2 and up"]
    FIL --> RISER["1/2 in riser<br/>out through the lid"]
    RISER --> SPLIT["Tee to the two rows"]
    SPLIT --> MN["North row main, 1/2 in"]
    SPLIT --> MS["South row main, 1/2 in"]
    MN --> DN["12 spaghetti lines<br/>12 PC drippers"]
    MS --> DS["12 spaghetti lines<br/>12 PC drippers"]
```

### Pump and Bypass

1. Stand the pump on the tank floor on a small paver, so it does not draw sludge.
2. Fit a ½ in (13 mm) adapter and a tee right above it, inside the tank.
3. On one branch of the tee: the **½ in ball valve**, discharging back into the tank below the water. This is the **bypass**.
4. Other branch: the riser up through the lid. At Tier 2 and up, fit the in-line filter in the riser, outside the tank where you can reach it. At Tier 3, fit a 0–15 psi (0–1 bar) pressure gauge after the filter.
5. Leave enough slack in the riser to lift the pump out for cleaning.

### Row Mains

1. At the top of the riser, a ½ in tee splits to the two rows.
2. Run each ½ in poly main along its row at bucket-rim height, on the **north side** of each row's buckets (SA: south side), so it sits under the canopy, out of the noon sun.
3. Clip it to the bucket rims or to short stakes. No kinks; long, easy bends.
4. Close the far (west) end with a figure-8 end closure. You open it monthly to flush.
5. Total: about 20 ft (6 m) of main. Keep the rest of the 50 ft roll as spare.

### Spaghetti Lines and Drippers

1. With the barb punch, make **two holes per bucket** in the main, opposite each bucket.
2. Push a ¼ in barb into each hole, and a ¼ in spaghetti line on each barb. Cut each line so it reaches the far side of its bucket with a little slack: about 12–18 in (30–46 cm).
3. **Leave the drippers off** for the first flush (see commissioning).
4. Then fit one **2 US gph (8 L/h) pressure-compensating dripper** on a stake to each line. 24 in total, plus four spares in the box.
5. Stake each dripper so the outlet sits just above where the perlite surface will be.

### Filter

- **All tiers:** the pump's intake screen. Rinse it weekly.
- **Tier 2 and up:** an in-line 150-mesh screen filter in the riser. Clean it monthly, every two weeks in July and August.

---

[↑ Back to TOC](#table-of-contents)

## Step 11 — Power and Safety Wiring

### Wiring Order

```mermaid
flowchart LR
    G["Outdoor GFCI 120 V<br/>(SA: 230 V, 30 mA earth-leakage)"] --> SP["Power-monitoring smart plug<br/>always ON"]
    SP --> T["Digital timer<br/>1-minute steps"]
    T --> F["Float switch, piggyback plug<br/>open below 20 US gal"]
    F --> P["Pump"]
    SP -. "no draw for 2 cycles" .-> PH["Phone alert"]
```

1. Mount the weatherproof box on a post near the tank, at least 12 in (30 cm) off the ground, away from splash.
2. Plug the **smart plug** into the GFCI. It stays **on** all the time. Turn off any schedule in its app.
3. Plug the **timer** into the smart plug.
4. Plug the **float switch's piggyback plug** into the timer, and the **pump** into the piggyback plug.
5. Drip loops on every cord. Close the box. In-use (bubble) cover on the GFCI.

The smart plug must sit **upstream** of the timer, so it sees the pump draw on every cycle and notices when a cycle does not come. Alert setup is in [Guide 13 — Automation](13-automation.md#tier-1--required-safety).

### Float Switch

| Spec | Value |
|------|-------|
| Type | Piggyback float switch, **pump-down (emptying) mode**: closed when the float is up, **open when it falls** |
| Rating | At least the pump's current. A 25 W pump draws about 0.2 A at 120 V; any listed float switch covers that |
| Set point | Opens when the tank falls to **20 US gal (76 L)** |

1. Clamp the float cable to the pump riser or a PVC stake so the float hangs clear of the pump, the tank wall, and the bypass stream.
2. Set the tether length so the float tips down at the 20 US gal line. Adjust while you drain the tank past the line with the pump running.
3. A tethered float switches over a few inches of level change. Set it so it is fully off by 20 US gal, and back on by about 22–23 US gal (83–87 L).

### Timer Program

| Season | Program |
|--------|---------|
| Spring and fall | 3–5 minutes every 60 minutes, from 1 hour after sunrise to 1 hour before sunset |
| Summer | 3–5 minutes every 30 minutes, 07:00 to 19:00. Optional 02:00 cycle on heat-wave nights |

Start at 4 minutes and set the final minutes from the runoff test. See [Guide 01 — Cycle Timing](01-dutch-bucket-basics.md#cycle-timing). Use 24-hour times on the timer if it allows.

---

[↑ Back to TOC](#table-of-contents)

## Step 12 — Commissioning

Plain water only. No plants. Do it the week before planting.

### Water-Only Tests

1. **Fill** the tank to 40 US gal (151 L) with plain water.
2. **Flush the lines.** With the drippers off and the spaghetti ends open, run the pump 2 minutes to blow out punch chips and dust. Open both main end closures for the last 30 seconds.
3. **Leak test.** Fit the drippers. Run 10 minutes with the bypass fully open, then half closed. Fix every drip at barbs, tees, and the riser.
4. **Set the bypass.** Close it slowly until the farthest dripper on each row runs as strongly as the nearest. Mark the handle position with a paint pen.
5. **Rail test.** Pour water into each empty bucket. It must run through the elbow, down the rail, and into the tank, and the rail must run dry within minutes.

### Dripper Catch-Cup Audit

1. During a cycle, hold each dripper over a cup for **exactly 1 minute**.
2. At its full rating, a 2 US gph (8 L/h) dripper gives about **4.3 fl oz (126 ml)** a minute. At this low pump pressure, expect less; what matters is evenness.
3. Write down all 24, by row and position.
4. Work out each row's average. **Clean or replace any dripper more than 15% below its row average.**
5. Repeat until every dripper passes. Keep the list: it is your baseline for the weekly audit.

### Perlite and Runoff

1. **Rinse and pre-wet** 36 US gal (136 L) of coarse perlite, dust mask and eye protection on. See [Guide 05 — Rinsing and Pre-Wetting](05-growing-media.md#rinsing-and-pre-wetting). Tier 3, or a Tier 2 upgrade: mix 70% perlite with 30% LECA.
2. **Fill** each bucket to about 1 in (25 mm) below the rim. Do not pack. Make a hollow in the center for the transplant block.
3. **Run 3–4 cycles** on pH-adjusted water (5.8–6.2). Watch the rail outflow turn from milky to clear.
4. **Measure runoff %** on one bucket per row with the method in [Guide 01 — How to Measure Runoff](01-dutch-bucket-basics.md#how-to-measure-runoff). Target **10–20%**. With empty perlite and no plants, it runs high. That is fine at this stage.
5. **Drain** the tank, rinse the intake screen and filter, and refill with nutrient solution at the transplant EC. See [Guide 02 — First Fill and Transplant EC](02-nutrient-solution.md#first-fill-and-transplant-ec).

### Safety Tests Before Planting

**Do not plant until both pass.**

| Test | How | Pass |
|------|-----|------|
| **Float cutoff** | With the pump running, lift the float down by hand, or drain the tank past the 20 US gal (76 L) line | Pump stops within a second. It restarts only when the float rises and the timer calls for it |
| **Missed-cycle alert** | Switch the timer off, or let the float hold the pump off, for **2 scheduled cycles** | The phone alert arrives. Restore the timer and clear the alert |
| GFCI | Press TEST | It trips. Reset |

Settings for the alert are in [Guide 13 — Automation](13-automation.md#tier-1--required-safety).

### Commissioning Record

Write this in the logbook. Dates as yyyy-MM-dd.

| Item | Result |
|------|--------|
| Date | 2027-04-18 |
| Leaks fixed | Riser tee, N4-b barb |
| Bypass mark | Handle at 45°, painted |
| Dripper flow, north row average | 118 ml/min, range 109–124 |
| Dripper flow, south row average | 121 ml/min, range 112–127 |
| Drippers replaced | S2-a (96 ml/min, 21% low) |
| Runoff % at 4 minutes | N3 31%, S4 28% (no plants yet) |
| Float cutoff | Stopped at 20 gal mark. Pass |
| Missed-cycle alert | Alert at 09:04 after 2 missed cycles. Pass |
| GFCI test | Pass |

---

[↑ Back to TOC](#table-of-contents)

## Step 13 — Shade Cloth

| Item | Spec |
|------|------|
| Cloth | 40% knitted, about 10 × 12 ft (3.0 × 3.7 m), with grommets or clip-on edges |
| On | When afternoon highs hold above 85°F (29°C): usually June (SA: December) |
| Off | Late August or early September (SA: late February or early March), and for any run of cloudy days |

1. Lay the cloth over the top frame, the 12 ft (3.7 m) side east–west.
2. Pull it **about 2 ft (0.6 m) past the south edge** over the joist overhangs.
3. Clip it to the screw eyes every 18–24 in (46–61 cm). Tie or fold the spare; do not let it hang down the sides.
4. **Sides open.** Do not make a tent.
5. **Never** hang it from the trellis wire.
6. Take it off before gusts of 35–40 mph (56–64 km/h).

See [Guide 04 — Shade Cloth](04-lighting.md#shade-cloth) and [Guide 10 — Shade Cloth in Practice](10-climate-management.md#shade-cloth-in-practice).

---

[↑ Back to TOC](#table-of-contents)

## Step 14 — Zone B Microgreens Station

Place the shelf per [Guide 04 — Zone B and Zone C Placement](04-lighting.md#zone-b-and-zone-c-placement).

### Materials for Zone B

| Item | Qty | Notes |
|------|-----|-------|
| Trays, 10 in × 20 in (25 cm × 50 cm) | 6 | The design count. A pack of 10 covers breakage |
| Solid tray liners | 6 | One under each tray |
| Coco coir brick (500 g) | 2–3 | Expands to about 2.1–2.6 US gal (8–10 L) each; enough for several fills. Zone B is coco only, no perlite |
| Microgreens seed | Assorted | Sunflower, pea, radish, broccoli, amaranth, wheatgrass |
| Shelf | 1 | 24 in × 20 in (61 cm × 51 cm), three tiers, about 48 in (122 cm) tall. Outdoor-rated wire or coated steel. Two trays per tier |
| Shade cloth, 40% | 1 | About 6 ft × 4 ft (1.8 m × 1.2 m), clipped over the shelf in June to August (SA: December to February) |
| Straps or anchors | 1 set | Tie the shelf to a post or peg it down. A loaded shelf catches wind |
| Spray bottle | 1 | Misting |
| Watering can, fine rose | 1 | Bottom-watering and rinsing |

### Coco Coir Preparation

1. Put a brick in a large tub.
2. Add about **1.3–1.6 US gal (5–6 L)** of water. It expands over 5–10 minutes. Break it apart by hand.
3. Target: it clumps when squeezed, but no water drips out.
4. **No perlite.** Zone B trays are coco only.

### Filling and Seeding Trays

1. Fill each tray with **1–1¼ in (2.5–3 cm)** of prepared coco. Level and firm lightly.
2. Soak large seed (sunflower, pea) for **8–12 hours** first.
3. Spread seed densely and evenly: touching, not piled.
4. Cover with an inverted solid tray as a **blackout lid**. Keep at **64–72°F (18–22°C)** for **2–4 days** on the bottom tier.
5. When the sprouts lift the lid, uncover and move the tray up into light: full sun, or 40% shade in June to August (SA: December to February).

**Watering:** mist twice a day. Standard crops get **plain water at pH 5.8–6.2**, no nutrients. **Sunflower and pea only** may take **EC 0.4–0.8 mS/cm** if the grow runs long. After germination, bottom-water with ½–¾ in (1–2 cm) in the liner so the surface stays drier.

Sow a fresh tray every 3–5 days. Use potable water only: microgreens are eaten raw.

### Shelf Layout

```mermaid
block-beta
    columns 2
    SUN["Outdoor shelf, 24 in x 20 in, about 48 in (122 cm) tall<br/>Full sun, or 40% shade in June to August (SA: December to February)"]:2
    block:tier3["TOP TIER, about 44 in (112 cm): growing, most light"]:2
        T3A["tray"] T3B["tray"]
    end
    block:tier2["MIDDLE TIER, about 28 in (71 cm): growing"]:2
        T2A["tray"] T2B["tray"]
    end
    block:tier1["BOTTOM TIER, about 12 in (30 cm): blackout, 2 to 4 days"]:2
        T1A["tray, covered"] T1B["tray, covered"]
    end
```

Full growing method: [Guide 06 — Zone B Microgreens](06-crops.md#zone-b-microgreens).

---

[↑ Back to TOC](#table-of-contents)

## Step 15 — Zone C Root Vegetable Grow Bags

Place the bags per [Guide 04 — Zone B and Zone C Placement](04-lighting.md#zone-b-and-zone-c-placement).

### Materials for Zone C

| Item | Qty | Notes |
|------|-----|-------|
| Fabric bags, 5 US gal (19 L) | 3 | Two radish, one beet (beetroot) |
| Fabric bags, 10 US gal (38 L) | 3 | Carrot |
| Coco coir | 60% of about 45 US gal (170 L) of mix | No garden soil |
| Perlite | 30% of the mix | |
| Vermiculite | 10% of the mix | |
| Slow-release fertilizer | 1 | Synthetic, for example Osmocote; or liquid feeds only |
| Saucers or drip trays | 6–8 | Catch runoff |
| Watering can, fine rose | 1 | Shared with Zone B |

### Growing Medium Mix

Same ratio in every bag: 60% coco, 30% perlite, 10% vermiculite by volume.

| Component | Share | 5 US gal bag | 10 US gal bag |
|-----------|-------|--------------|---------------|
| Coco coir | 60% | 3.0 US gal (11 L) | 6.0 US gal (23 L) |
| Perlite | 30% | 1.5 US gal (6 L) | 3.0 US gal (11 L) |
| Vermiculite | 10% | 0.5 US gal (2 L) | 1.0 US gal (4 L) |

Six bags: 2 × 5 US gal radish, 1 × 5 US gal beet, 3 × 10 US gal carrot. About **45 US gal (170 L)** of mix in total. Fertigation **EC ceiling 2.0 mS/cm** for every bag, beet included. **No garden soil.**

1. Expand the coco.
2. Mix coco, perlite, and vermiculite 60/30/10 by volume. Dust mask on for dry perlite and vermiculite.
3. Moisten slightly before filling. Dry coco sheds water.
4. Fill to about **1 in (25 mm) below the top**. Firm gently; do not pack.
5. Set each bag in a saucer, on gravel or slats, not sealed concrete.

### Sowing Root Vegetables Direct

Root crops do not transplant well. Sow direct.

| Crop | Bags | Depth | Spacing | Harvest |
|------|------|-------|---------|---------|
| Radish | Two 5 US gal | ½ in (13 mm) | About 1¼ in (3 cm) apart | 25–35 days |
| Carrot | Three 10 US gal | ½ in (13 mm) | Sow 1¼–2 in (3–5 cm), thin to about **2 in (5 cm)** | 70–80 days |
| Beet (beetroot) | One 5 US gal | ¾ in (19 mm) | Sow about 2 in (5 cm); each "seed" is a cluster. Thin to **4 in (10 cm)** | 55–70 days |

**Watering:** finger test about ¾ in (2 cm) into the mix. Dry: water until a little drains from the bag. Moist: wait. Even moisture; neither soggy nor bone dry. Feeding stages are in [Guide 06 — Zone C Root Vegetables](06-crops.md#zone-c-root-vegetables).

### Grow Bag Layout

```mermaid
block-beta
    columns 3
    block:layout["ZONE C, top-down, 4 ft x 2 ft (1.22 m x 0.61 m)"]:3
        BR1["5 US gal<br/>Radish"] BR2["5 US gal<br/>Radish"] BB["5 US gal<br/>Beet"]
        BC1["10 US gal<br/>Carrot"] BC2["10 US gal<br/>Carrot"] BC3["10 US gal<br/>Carrot"]
    end
    note2["Each bag in a saucer. Gravel or slats underneath, not sealed concrete"]:3
```

Put the shorter radish and beet bags on the sunnier side, so the carrot tops do not shade them.

---

[↑ Back to TOC](#table-of-contents)

## Common Build Mistakes

| Mistake | What happens | Avoid it |
|---------|--------------|----------|
| Rail laid level or with a sag | Standing solution, slime, roots matting the rail | 1:100 fall, 4 supports per rail, string line, water test |
| Rail holes off center or too big | Buckets tilt; spigots leak | Chalk line on top; test-cut the hole saw size |
| Glued high-end cap | Cannot flush or winterize the rail | Push-fit cap, unglued |
| Tank lid above the rail outlets | Rails back up into the buckets | Sink the tank; outlet 2 in (5 cm) above the lid |
| Skipping the perlite rinse | Milky tank, clogged drippers in week one | Rinse and pre-wet. See [Guide 05](05-growing-media.md#rinsing-and-pre-wetting) |
| Elbow turned sideways or missing | No reserve, or a waterlogged bucket | Open end straight up; LECA or mesh around it |
| Smart plug downstream of the timer, or on a schedule | No missed-cycle alert | GFCI → smart plug (always on) → timer → float → pump |
| Float in pump-up (filling) mode | Pump runs only when the tank is **low**, stops when full | Pump-down (emptying) mode: closed when up |
| Wire tied to two end posts with no center support | Posts lean in by July | Three crossbars, stringers, knee braces |
| Shade cloth hung from the trellis wire | Wire overloaded, cloth on the vines | Cloth on the top frame at 8½ ft |
| Posts in loose fill | Frame leans after the first storm | Tamped gravel in layers, or concrete |
| Planting before the safety tests | A silent failure on the first hot day | Float and alert tests pass first |

---

[↑ Back to TOC](#table-of-contents)

## Build Checklist

**Frame**

- [ ] Six posts, 3½ ft (1.07 m) deep, 8½ ft (2.59 m) above grade, plumb, in line
- [ ] Three crossbars and two stringers at 7 ft (2.13 m), bolted
- [ ] Two row wires over the row center lines, turnbuckles at the east end, about ½ in sag empty
- [ ] Top plates, joists with 2 ft (0.6 m) south overhang, knee braces at every joint
- [ ] Wind mesh on the north and east edges, 12 in (30 cm) clear

**Water path**

- [ ] Tank set, lid 2 in (5 cm) below the rail outlets, lines marked at 20, 25, and 40 US gal
- [ ] Rails drilled at 16 in (41 cm) centers, 1:100 fall, 4 supports each, push-fit high-end caps
- [ ] Twelve buckets seated, elbows open end up, LECA or mesh around them
- [ ] Pump, bypass, riser, filter (Tier 2+), gauge (Tier 3), two row mains, 24 lines, 24 drippers, 4 spares

**Power and safety**

- [ ] GFCI → smart plug (always on) → timer → float → pump, in the weatherproof box
- [ ] Float in pump-down mode, opens at 20 US gal (76 L)
- [ ] Timer programmed for the season

**Commissioning**

- [ ] Leak test, line flush, bypass marked
- [ ] All 24 drippers within 15% of their row average
- [ ] Perlite rinsed, pre-wet, filled, 3–4 water cycles run clear
- [ ] Runoff measured on one bucket per row
- [ ] **Float cutoff test passed**
- [ ] **Missed-cycle alert test passed**
- [ ] GFCI test passed
- [ ] Tank refilled with nutrient solution at transplant EC

**Zones B and C**

- [ ] Shelf placed per Guide 04, strapped down; trays and liners ready
- [ ] Six bags filled with 60/30/10, in saucers, sown

---

> **Previous:** [Guide 10 — Climate Management](10-climate-management.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 12 — Budget and Sourcing](12-budget-and-sourcing.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
