# Guide 07 — Pests and Disease
## Scouting, Pests, Foliar Disease, Wilts, and Root Disease on Bucket-Grown Vines

[![Docs: Home Hydroponics](https://img.shields.io/badge/Docs-Home%20Hydroponics-2d6a4f)](../../README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## Table of Contents

- [How Vines in Buckets Get Sick](#how-vines-in-buckets-get-sick)
  - [What the Bucket Protects You From](#what-the-bucket-protects-you-from)
  - [What the Shared Tank Exposes You To](#what-the-shared-tank-exposes-you-to)
- [Integrated Pest Management](#integrated-pest-management)
  - [The Order of Control](#the-order-of-control)
  - [The Weekly Scouting Walk](#the-weekly-scouting-walk)
  - [Action Thresholds](#action-thresholds)
- [Pests](#pests)
  - [Tomato Hornworm](#tomato-hornworm)
  - [Whitefly](#whitefly)
  - [Aphids](#aphids)
  - [Spider Mites](#spider-mites)
  - [Thrips](#thrips)
  - [Cucumber Beetles](#cucumber-beetles)
- [Foliar Disease](#foliar-disease)
  - [Early Blight](#early-blight)
  - [Late Blight](#late-blight)
  - [Septoria Leaf Spot](#septoria-leaf-spot)
  - [Powdery Mildew on Cucumber](#powdery-mildew-on-cucumber)
  - [Telling the Leaf Spots Apart](#telling-the-leaf-spots-apart)
- [Wilts and Root Disease](#wilts-and-root-disease)
  - [Bacterial Wilt in Cucumber](#bacterial-wilt-in-cucumber)
  - [Fusarium and Verticillium Wilt](#fusarium-and-verticillium-wilt)
  - [Pythium in a Recirculating Tank](#pythium-in-a-recirculating-tank)
  - [Isolating a Sick Bucket](#isolating-a-sick-bucket)
- [Blossom-End Rot Is Not a Disease](#blossom-end-rot-is-not-a-disease)
- [Sprays and Pre-Harvest Intervals](#sprays-and-pre-harvest-intervals)
  - [The Label Comes First](#the-label-comes-first)
  - [Typical Products for Vines](#typical-products-for-vines)
  - [Sulfur and Oil Do Not Mix](#sulfur-and-oil-do-not-mix)
  - [Spraying Over Buckets and Rails](#spraying-over-buckets-and-rails)
- [Sanitation](#sanitation)
  - [During the Season](#during-the-season)
  - [After a Root Disease](#after-a-root-disease)
  - [Hydroguard After Peroxide](#hydroguard-after-peroxide)
- [Quick Reference](#quick-reference)

## How Vines in Buckets Get Sick

The Dutch bucket rows grow tomato, cucumber, pepper, and eggplant (aubergine) from May to October (SA: November to April). These are long-season plants. A tomato vine stands in its bucket for five months and grows 15–20 ft (4.5–6 m) of stem if you lower and lean it. Whatever finds it in June has all summer to build up.

At about 38°N the summer is hot, 90–100°F (32–38°C) from June to August (SA: December to February), with humid spells and thunderstorms. That favors mites in dry heat, blights in wet spells, and powdery mildew on cucumbers in the warm, humid nights of late summer.

### What the Bucket Protects You From

- **No garden soil.** Soil-borne pests and diseases that wait in the ground (cutworms, root-knot nematodes, most soil fungi) have no easy way in. Coarse perlite starts out clean.
- **Leaves off the ground.** Soil splash spreads early blight and Septoria in a garden. In buckets, the lowest leaves sit 12 in (30 cm) or more above the ground, and [leaf stripping](06-crops.md#leaf-stripping) keeps them there.
- **One plant per bucket.** A failed vine comes out with its bucket. The neighbors do not share its perlite.
- **Airflow.** Two rows on a single-stem system, trained up twine, with open sides under the shade cloth. Leaves dry fast after rain.

### What the Shared Tank Exposes You To

- **One solution feeds all 12 buckets.** Runoff from every bucket returns to the tank, and the pump sends that tank back to every dripper. A root pathogen in one bucket can reach the others through the solution. That is the main disease difference from soil.
- **Warm solution.** A tank above **77°F (25°C)** holds less oxygen and favors pythium. Above about **86°F (30°C)**, root disease is likely. See [Guide 02 — Solution Temperature](02-nutrient-solution.md#solution-temperature).
- **Stressed roots.** Missed cycles, a salty root zone, or a waterlogged bucket with a blocked elbow all weaken roots. Weak roots get infected first.

```mermaid
flowchart LR
    SICK["One bucket with<br/>infected roots"] --> ELB["Siphon elbow"]
    ELB --> RAIL["Drain rail"]
    RAIL --> TANK["Shared 40 US gal tank"]
    TANK --> PUMP["Pump"]
    PUMP --> DRIP["All 24 drippers"]
    DRIP --> ALL["All 12 buckets"]
    WARM["Solution above 77°F (25°C)"] -.-> TANK
    STRESS["Missed cycles, high runoff EC,<br/>blocked elbow"] -.-> ALL
```

The fixes follow from that picture: keep roots unstressed, keep the tank cool, catch a sick bucket early, and pull it out of the loop.

---

[↑ Back to TOC](#table-of-contents)

## Integrated Pest Management

Integrated pest management (IPM) means looking first, acting on what you find, and using the gentlest tool that works.

### The Order of Control

1. **Prevention.** Resistant varieties (the V, F, N, and TMV codes in [Guide 06 — Choosing Varieties](06-crops.md#choosing-varieties)), clean transplants, clean buckets and perlite, cool solution, steady runoff.
2. **Physical.** Hand-picking, hosing off, pruning out infested leaves, sticky cards, row cover on young cucumbers.
3. **Biological.** Predators that arrive on their own (lady beetles, lacewings, parasitic wasps, predatory mites), or bought ones. Do not spray broad-spectrum products that kill them.
4. **Low-risk sprays.** Insecticidal soap, horticultural oil, *Bacillus thuringiensis* (Bt), spinosad, sulfur, potassium bicarbonate, copper. Always label-first, see [Sprays and Pre-Harvest Intervals](#sprays-and-pre-harvest-intervals).
5. **Removal.** Pull the plant and its bucket out of the system.

### The Weekly Scouting Walk

Do it once a week, plus a quick look during the daily checks. It takes 10–15 minutes for 12 buckets. A hand lens (10×) helps.

| Where to look | What you are looking for |
|---------------|--------------------------|
| Undersides of the top and middle leaves | Whitefly adults and scales, aphid colonies, mite stippling and webbing, thrips |
| The newest growth at the top of each vine | Aphids, curled or distorted leaves, virus mosaic |
| Leaves with chewed edges or bare stems | Hornworm. Look for dark green droppings on the leaves below |
| The lowest remaining leaves | First spots of early blight and Septoria |
| Cucumber leaves, both sides | White powdery patches; beetles in the flowers; sudden wilting of one runner |
| Fruit | Blossom-end rot, sunscald, thrips scarring, worm holes |
| Base of each stem at the perlite | Brown, soft stem tissue; algae on wet perlite |
| A sample of roots (lift one bucket out of a row now and then) | White and firm is good. Brown, slimy, smelly is pythium |
| Yellow sticky cards, one per row at canopy height | Count whitefly, aphids, thrips, and fungus gnats each week |

Write down what you find, with the date as yyyy-MM-dd and the bucket number. A count that rises two weeks in a row matters more than a single bad day.

### Action Thresholds

These are home-garden thresholds, not commercial ones.

| Problem | Act when | First action |
|---------|----------|--------------|
| Hornworm | Any one seen | Hand-pick |
| Whitefly | Clouds rise when you brush the leaves, or sticky cards gain 20+ a week | Hose undersides, soap or oil |
| Aphids | Colonies on more than 2 vines, or curling at the growing tips | Hose off, soap |
| Spider mites | Stippling on more than a few leaves, or any webbing | Hose undersides daily, raise humidity locally, soap or oil |
| Thrips | Silvery scars on fruit or leaves, or rising card counts | Blue or yellow cards, spinosad by label |
| Cucumber beetles | Any on cucumber seedlings; more than 1 per plant later | Hand-pick, row cover on young plants |
| Early blight, Septoria | First spotted lower leaf | Remove it the same day, improve airflow |
| Late blight | Any suspicious lesion | Act the same day: remove, bag, check every vine |
| Powdery mildew | First spots on cucumber | Remove the worst leaves, potassium bicarbonate or sulfur by label |
| Wilting that does not recover by morning | One night | See [Guide 09](09-troubleshooting.md) before blaming disease |

---

[↑ Back to TOC](#table-of-contents)

## Pests

### Tomato Hornworm

| Item | Detail |
|------|--------|
| Looks like | Large green caterpillar, up to 4 in (10 cm), with white diagonal stripes and a horn at the rear |
| Damage | Whole leaves and young fruit gone overnight. Bare stems at the top of the vine |
| Sign | Dark green or black droppings on the leaves below the feeding site |
| When | June to September (SA: December to March) |
| Hosts here | Tomato, pepper, eggplant |

**Control:**

- **Hand-pick.** They are hard to see against green leaves. Look at dusk or with a UV flashlight after dark, when they glow. Follow the droppings upward.
- **Leave the parasitized ones.** A hornworm covered in small white cocoons carries parasitic wasps (*Cotesia*). It has stopped feeding. Leave it so the next wasps hatch.
- **Bt (*Bacillus thuringiensis kurstaki*)** works on young caterpillars that eat sprayed leaves. Label-first.
- **Spinosad** if Bt fails. Spray at dusk; it is toxic to bees while wet.

### Whitefly

| Item | Detail |
|------|--------|
| Looks like | Tiny white moth-like insects, 1/16 in (1.5 mm), that rise in a cloud when you touch the plant. Flat, oval, pale scales on leaf undersides |
| Damage | Sap loss, sticky honeydew, black sooty mold on the leaves and fruit. Some carry tomato viruses |
| When | Builds in hot weather, worst in July–September (SA: January–March) |
| Hosts here | Tomato, cucumber, eggplant (eggplant is a favorite) |

**Control:**

- Yellow sticky cards at canopy height, one per row. They count the adults and catch some of them.
- Hose the undersides of the leaves in the morning.
- Remove the lowest leaves on tomatoes as part of normal [leaf stripping](06-crops.md#leaf-stripping). Many scales sit there.
- Insecticidal soap or horticultural oil, applied to the undersides. Repeat by label, because eggs are not killed.
- Parasitic wasps (*Encarsia formosa*) are sold for greenhouses. Outdoors they work only in warm, calm weather.

### Aphids

| Item | Detail |
|------|--------|
| Looks like | Soft green, black, or pink insects in clusters on new growth and leaf undersides |
| Damage | Curled leaves, sticky honeydew, sooty mold. They spread cucumber mosaic and other viruses |
| When | Spring flushes in May–June (SA: November–December), again in the fall |
| Hosts here | All four crops, especially pepper and cucumber |

**Control:**

- Hose them off with a firm stream, every 2–3 days for a week.
- Pinch out heavily infested tips. Bag and bin them.
- Insecticidal soap if colonies hold.
- Lady beetles, lacewings, and aphid midges arrive by themselves once the aphids do. One week of patience often solves it.
- **Ants farm aphids.** If ants climb the twines, put a sticky barrier band on each twine above the bucket.
- Avoid high nitrogen late in the season. Soft, fast growth draws aphids. See [Guide 02 — Feeding by Growth Stage](02-nutrient-solution.md#feeding-by-growth-stage).

### Spider Mites

| Item | Detail |
|------|--------|
| Looks like | Tiny specks, red or pale, on the leaf undersides; fine webbing between leaves and stems in bad cases |
| Damage | Pale stippling, then bronzed, dry leaves. Whole vines can collapse in a hot, dry spell |
| When | Hot, dry weather: July and August (SA: January and February), and in dusty spots |
| Hosts here | Tomato, cucumber, eggplant |

**Control:**

- **Check with a white card.** Tap a leaf over white paper. Moving specks are mites.
- Hose the undersides every morning for a week. Mites hate humidity and water.
- Keep the vines well watered. Drought-stressed plants are hit harder, which is another reason to keep runoff at 10–20%.
- Soap or horticultural oil, undersides, by label. Not above about 90°F (32°C).
- Predatory mites (*Phytoseiulus persimilis*, or *Neoseiulus californicus* for heat) can be bought. Do not spray soap, oil, or sulfur for a week before and after releasing them.
- **Sulfur works on mites, but see [Sulfur and Oil Do Not Mix](#sulfur-and-oil-do-not-mix).**

### Thrips

| Item | Detail |
|------|--------|
| Looks like | Slender insects about 1/25 in (1 mm), yellow to dark brown. They hide in flowers and folded leaves |
| Damage | Silvery scars on leaves and fruit, distorted growth. Western flower thrips spread tomato spotted wilt virus (TSWV) |
| When | Warm, dry spells |
| Hosts here | Pepper and tomato especially |

**Control:**

- Blue or yellow sticky cards at flower height.
- Remove weeds near the site; thrips breed in them.
- Spinosad works well, by label, at dusk.
- **TSWV** shows as bronzed young leaves with dark rings, and fruit with pale rings. There is no cure. Pull the plant and its bucket out of the loop. See [Isolating a Sick Bucket](#isolating-a-sick-bucket).

### Cucumber Beetles

| Item | Detail |
|------|--------|
| Looks like | Small yellow-green beetles, about ¼ in (6 mm), with black stripes (striped) or black spots (spotted) |
| Damage | Chewed seedlings and flowers. **They carry bacterial wilt.** One beetle feeding on a young plant can infect it |
| When | From the moment cucumbers go in, May–June (SA: November–December), with a second generation in late summer |
| Hosts here | Cucumber and zucchini. Plan B only |

**Control:**

- Cover young cucumbers with floating row cover from transplant to first flowers. Then uncover for pollination, or leave it on for parthenocarpic varieties.
- Yellow sticky cards near the cucumber buckets.
- Hand-pick into soapy water in the cool of the morning, when they move slowly.
- Kaolin clay film on leaves deters them. Wash fruit well.
- Spinosad or pyrethrins only by label. Spray at dusk; both are toxic to bees while wet.
- Bacterial wilt is covered in [Bacterial Wilt in Cucumber](#bacterial-wilt-in-cucumber).

---

[↑ Back to TOC](#table-of-contents)

## Foliar Disease

All four leaf diseases below need **wet leaves**. Drip irrigation keeps water off the leaves; rain, dew, and hosing do not. Water and hose in the morning so leaves dry by noon.

### Early Blight

| Item | Detail |
|------|--------|
| Cause | Fungus *Alternaria* |
| Looks like | Brown spots up to ½ in (13 mm) with **concentric rings** like a target, often with a yellow halo. Starts on the **oldest, lowest leaves** |
| Spread | Spores on wind and splash. Survives on old plant debris and stakes |
| Favored by | Warm, humid weather with dew, plants under stress or heavy fruit load |
| Crops | Tomato; sometimes eggplant |

**Control:**

- Strip the lower leaves up to the first ripening truss. That is normal training and removes most early infections.
- Remove spotted leaves the same day. Bag and bin them; do not compost.
- Keep the vine fed at its combination EC. Nitrogen-starved older leaves get it first.
- Copper or other fungicides only by label, as protection on the leaves still clean.

### Late Blight

| Item | Detail |
|------|--------|
| Cause | Water mold *Phytophthora infestans* |
| Looks like | Large, greasy, gray-green to dark brown patches on leaves, often with white fuzz on the underside in damp mornings. **Dark, greasy lesions on stems.** Firm brown patches on green fruit |
| Spread | Spores travel miles on wind and storms. It arrives from outside |
| Favored by | Cool, wet spells: 60–70°F (16–21°C) with rain or fog for several days, often late summer |
| Crops | Tomato (and potato nearby) |

**Late blight is the one to act on the same day.** It can kill a row in a week.

- Bag the affected leaves and stems. Do not compost.
- If stems are hit, pull the whole vine. Harvest any sound fruit from it.
- Check every vine in both rows. Check your neighbors' tomatoes and potatoes.
- Copper fungicide by label can protect clean plants. It does not cure infected tissue.
- Late blight does not live in the perlite or the tank solution over winter, but it does live in potato tubers and volunteer plants. Remove those near the site.
- In some areas, late blight is a reportable disease. Your local extension service can confirm it.

### Septoria Leaf Spot

| Item | Detail |
|------|--------|
| Cause | Fungus *Septoria lycopersici* |
| Looks like | Many **small round spots**, ⅛ in (3 mm), with a dark border and a **gray-white center**. Tiny black dots (spore bodies) in the center under a hand lens. Starts low |
| Spread | Splash, hands, tools. Survives on debris and twine |
| Favored by | Warm, wet weather; long leaf wetness |
| Crops | Tomato |

**Control:**

- The same as early blight: strip low leaves, remove spotted ones the same day, keep the leaves dry.
- Do not work among the vines while the leaves are wet. You carry the spores from plant to plant.
- Replace the twine and clips each season, or sanitize the clips. Old twine carries spores.

### Powdery Mildew on Cucumber

| Item | Detail |
|------|--------|
| Cause | Fungi (*Podosphaera* and *Golovinomyces*) |
| Looks like | White, powdery patches on the upper side of leaves, spreading until the leaf is coated. Leaves yellow and die |
| Spread | Wind-borne spores. **It does not need wet leaves**; it likes humid air and dry leaves |
| Favored by | Warm days, humid nights, shade, crowded foliage: late July onward (SA: late January onward) |
| Crops | Cucumber and zucchini mainly. Tomato and pepper get their own powdery mildews, less often |

Powdery mildew is the main reason the cucumbers in Plan B decline by late July (SA: late January). See [Guide 06 — A Second Wave in Spent Buckets](06-crops.md#a-second-wave-in-spent-buckets).

**Control:**

- Grow resistant varieties (often coded PM or PMR).
- Keep the umbrella-trained canopy open. Remove old leaves below the fruit.
- Remove the worst leaves at the first spots.
- **Potassium bicarbonate** by label is a good first spray. **Sulfur** works as a protectant. **Horticultural oil** works too. Pick sulfur **or** oil for the season, not both. See [Sulfur and Oil Do Not Mix](#sulfur-and-oil-do-not-mix).
- Accept that late-season cucumbers will get it. Plan the second wave of rooted tomato suckers around it.

### Telling the Leaf Spots Apart

```mermaid
flowchart TD
    A["Spots or patches<br/>on leaves"] --> B{"White powder<br/>on the upper surface?"}
    B -- "Yes" --> PM["Powdery mildew"]
    B -- "No" --> C{"Large, greasy,<br/>fast-spreading,<br/>stems dark?"}
    C -- "Yes" --> LB["Late blight<br/>ACT TODAY"]
    C -- "No" --> D{"Rings like a target,<br/>up to 1/2 in?"}
    D -- "Yes" --> EB["Early blight"]
    D -- "No" --> E{"Many small spots,<br/>gray-white centers,<br/>black dots?"}
    E -- "Yes" --> SE["Septoria leaf spot"]
    E -- "No" --> F["Check nutrition:<br/>Guide 02 deficiency guide"]
```

If the leaves are yellow between the veins with no spots, it is probably nutrition, not disease. See [Guide 02 — Magnesium Deficiency in Tomatoes](02-nutrient-solution.md#magnesium-deficiency-in-tomatoes).

---

[↑ Back to TOC](#table-of-contents)

## Wilts and Root Disease

**Check the water before you blame disease.** A vine that wilts in the afternoon and recovers by morning is usually heat. A vine that is still wilted in the morning has a root or supply problem: a clogged dripper, a blocked elbow, dry perlite, or diseased roots. Work through [Guide 09 — Troubleshooting](09-troubleshooting.md) first.

### Bacterial Wilt in Cucumber

| Item | Detail |
|------|--------|
| Cause | Bacterium *Erwinia tracheiphila*, carried by **cucumber beetles** |
| Looks like | One runner or leaf wilts, then the whole plant within days. Leaves stay green at first. No recovery overnight |
| Test | Cut a wilted stem. Touch the cut ends together and pull them apart slowly. Sticky threads that string out point to bacterial wilt |
| Spread | Beetle feeding. Not through the solution |
| Crops | Cucumber, zucchini (less often) |

**Control:**

- There is no cure. Pull the plant, bag it, and do not compost.
- The bucket and perlite are not the main source; the beetles are. Clean the bucket and replant if it is early enough.
- Prevention is beetle control: row cover on young plants, sticky cards, hand-picking. See [Cucumber Beetles](#cucumber-beetles).

### Fusarium and Verticillium Wilt

| Item | Detail |
|------|--------|
| Cause | Soil fungi (*Fusarium oxysporum*, *Verticillium dahliae*) |
| Looks like | Yellowing and wilting of lower leaves, often **one side of the plant** or one side of a leaf first. Brown streaks inside the stem when cut lengthwise |
| Spread | Infected transplants, soil on tools or shoes, dirty buckets or perlite. **Fusarium can move in a recirculating solution** |
| Crops | Tomato, eggplant (Verticillium), cucumber (its own *Fusarium*) |

**Control:**

- Resistant varieties: the V and F codes on tomato labels.
- Start from clean seed or a trusted transplant. Never put garden soil in a bucket.
- Pull the plant and its bucket out of the loop the day you see it. See [Isolating a Sick Bucket](#isolating-a-sick-bucket).
- **Do not reuse the perlite from that bucket.** See [Guide 05 — Reuse and Sterilization](05-growing-media.md#reuse-and-sterilization).
- Change the tank early and disinfect the system at the end of the season. See [After a Root Disease](#after-a-root-disease).

### Pythium in a Recirculating Tank

| Item | Detail |
|------|--------|
| Cause | Water mold *Pythium* (and *Phytophthora* root rots) |
| Looks like | **Roots brown, soft, and slimy**, with the outer layer sliding off when pulled. A sour or rotten smell. The plant wilts in heat even though the bucket is wet |
| Spread | Swimming spores move freely in the solution. One bucket can seed the tank |
| Favored by | Solution above **77°F (25°C)**, low oxygen, waterlogged buckets (blocked elbow or rail backing up), organic matter in the tank, stressed roots |
| Crops | All four |

**Prevention:**

1. **Keep the solution cool.** White outside, shaded tank, lid on, insulation at Tier 2. See [Guide 10 — Climate Management](10-climate-management.md).
2. **Keep buckets draining.** Clear elbows, rails at 1:100 fall, runoff 10–20%.
3. **Keep organic matter out.** Rinse the intake screen weekly. No organic feeds; they clog drippers and feed microbes.
4. **Change the tank on schedule**: 7–10 days in summer, 10–14 in spring and fall.
5. **Optional Hydroguard** (*Bacillus amyloliquefaciens*) at about **2 ml per US gal (0.5 ml/L)**, about 80 ml per fresh 40 US gal (151 L) tank, after each change. See [Hydroguard After Peroxide](#hydroguard-after-peroxide) for timing.

**When you find it:**

1. Lift the sick bucket and look at the roots. Lift two neighbors too.
2. If one bucket is bad and the others are white, **isolate that bucket** at once.
3. If several buckets are brown, change the tank the same day, check the solution temperature, and fix the cause (heat, blocked drainage).
4. Plants with more than about half their roots rotten rarely recover in summer. Pull them and use the bucket for a [second wave](06-crops.md#a-second-wave-in-spent-buckets) after cleaning.
5. Do not dose hydrogen peroxide through live roots in this system. It kills the beneficial bacteria along with the pathogen, and it is a cleaning step, not a treatment. See [Guide 02 — Root-Zone Biologicals and Peroxide](02-nutrient-solution.md#root-zone-biologicals-and-peroxide).

### Isolating a Sick Bucket

The point is to stop that bucket's runoff from reaching the tank.

```mermaid
flowchart TD
    A["Suspected root or wilt disease<br/>in one bucket"] --> B["Pull both drippers<br/>out of the bucket.<br/>Plug the spaghetti lines<br/>with goof plugs"]
    B --> C["Lift the bucket off the rail.<br/>Cover the rail hole<br/>with tape"]
    C --> D{"Plant worth<br/>saving?"}
    D -- "No: wilt, TSWV,<br/>more than half the roots rotten" --> E["Bag the plant.<br/>Discard the perlite.<br/>Clean the bucket and elbow"]
    D -- "Maybe: early pythium" --> F["Hand-water off the rail<br/>with fresh solution,<br/>runoff to waste, not the tank"]
    E --> G["Change the tank early.<br/>Watch the neighbors daily<br/>for 2 weeks"]
    F --> G
```

- A bucket off the rail is hand-watered with fresh solution from a watering can, 1–2 qt (1–2 L) every 2–3 hours in heat, with its runoff caught in a tray and poured on a lawn, never back into the tank.
- Wash your hands and tools after handling it, before you touch another vine.

---

[↑ Back to TOC](#table-of-contents)

## Blossom-End Rot Is Not a Disease

**Blossom-end rot (BER)** is a sunken, leathery, black-brown patch at the bottom of a tomato, or on the side or bottom of a pepper. It looks like rot, but no pathogen causes it. The fruit tip ran short of calcium while it was growing fast.

- Fungicides and pesticides do nothing for it.
- Calcium sprays on the fruit do little.
- The fix is steady water and a root zone that is not too salty: no missed cycles, runoff at 10–20%, runoff EC within +0.5 of the tank, and the tank at or below its combination cap.
- The success target for this station is **BER on under 5% of fruit**.

The full cause-and-fix table is in [Guide 02 — Blossom-End Rot Causes and Fixes](02-nutrient-solution.md#blossom-end-rot-causes-and-fixes). Pick marked fruit as soon as you see it. Molds that grow on the dead patch afterwards are secondary.

---

[↑ Back to TOC](#table-of-contents)

## Sprays and Pre-Harvest Intervals

### The Label Comes First

The label is the law. In the USA, using a pesticide in a way its label does not allow is illegal. In South Africa, use only products registered under Act 36 of 1947, with the registration number on the label.

Before you spray a vine, the product label must:

1. **List the crop**, or its group: "fruiting vegetables" for tomato, pepper, and eggplant; "cucurbits" for cucumber and zucchini.
2. **Allow the site**: home garden, outdoor.
3. Give the **rate**, the **re-entry interval (REI)**, the **pre-harvest interval (PHI)**, and the most applications per season. Follow all of them.

The full rule is in [Shared Guide 03 — The Label-First Rule](../shared/03-harvest-and-food-safety.md#the-label-first-rule). Typical PHIs are in [Shared Guide 03 — Pesticides and Pre-Harvest Intervals](../shared/03-harvest-and-food-safety.md#pesticides-and-pre-harvest-intervals).

**Vines are picked every 2–4 days for months.** A product with a 3-day PHI can lock you out of harvest for most of a week. Pick everything ripe or nearly ripe **before** you spray. Tag the sprayed row with the earliest harvest date.

### Typical Products for Vines

The figures are common examples only. **Your product's label overrides this table.**

| Product | Targets here | Typical PHI | Notes for the Dutch bucket rows |
|---------|--------------|-------------|---------------------------------|
| Insecticidal soap | Aphids, whitefly, mites | Often 0 days | Undersides. Evening. Can scorch in heat |
| Horticultural or neem oil | Mites, whitefly, powdery mildew | Often 0 days | Not above about 90°F (32°C). **Not with sulfur** |
| Bt (*kurstaki*) | Hornworm, other caterpillars | Often 0 days | Young caterpillars only |
| Spinosad | Hornworm, thrips, cucumber beetles | Commonly 1 day on many vegetables, longer on some | Dusk; toxic to bees while wet |
| Pyrethrins | Cucumber beetles, many insects | Often 0 days | Dusk; kills beneficials too |
| Sulfur | Powdery mildew, mites | Often 0–1 day | Burns above about 90°F (32°C). **Not with oil** |
| Potassium bicarbonate | Powdery mildew | Often 0 days | Good first choice on cucumber |
| Copper | Blights, bacterial spots | Often 0–1 day; check | Protective only. Builds up with repeat use |

Keep a spray log with the date (yyyy-MM-dd), time (24-hour), product, registration number, crop and row, rate, PHI, and earliest harvest. The template is in [Shared Guide 03 — Spray Log](../shared/03-harvest-and-food-safety.md#spray-log).

### Sulfur and Oil Do Not Mix

**Do not rotate sulfur with horticultural or neem oil.** Sulfur and oil on the same leaves, or one soon after the other, burn the foliage badly, especially in heat. The gap the labels require is commonly **2–4 weeks**; check both labels.

- Pick **one** protectant for powdery mildew and mites for the season: sulfur **or** oil.
- Potassium bicarbonate and soap can follow either, by label.
- Never apply either above about **90°F (32°C)**. In June–August (SA: December–February) that often means spraying only at dusk on a cooler day, or not at all.

### Spraying Over Buckets and Rails

The perlite surface, the drippers, and the drain rail all lead straight back to the shared tank.

- **Never add a pesticide to the nutrient solution** unless its label specifically allows root or hydroponic use.
- **Cover the bucket tops** with a towel or a sheet of plastic before spraying, so drift does not run into the perlite and back to the tank.
- **Pause the timer** for the spray and until the leaves are dry, typically 30–60 minutes. Note that the missed-cycle alert may fire if the pause runs past 2 cycles. Restart the timer as soon as the leaves are dry; in summer heat, do not skip more than 2 cycles.
- Spray on a calm evening, with your back to the wind.
- Mix only what you need. Never pour leftovers into the tank, the rail, or the ground near the system. Follow the label's disposal section.
- Keep one sprayer labeled **PESTICIDE**. Never use it for misting Zone B microgreens.
- Wear gloves and eye protection. Keep children and pets out until the spray dries, or for the label REI if longer.

More detail: [Shared Guide 03 — Spraying Without Contaminating the Solution](../shared/03-harvest-and-food-safety.md#spraying-without-contaminating-the-solution).

---

[↑ Back to TOC](#table-of-contents)

## Sanitation

### During the Season

| Task | When |
|------|------|
| Bag and bin diseased leaves, fruit, and plants. Never leave them in the aisle or compost them | Same day |
| Wash hands after handling a sick plant | Every time |
| Prune and pick with clean shears; wipe the blades between rows (70% alcohol) | Every session |
| Rinse the pump intake screen; clean the in-line filter at Tier 2 | Weekly / monthly |
| Change the tank on schedule | 7–10 days in summer, 10–14 in spring and fall |
| Keep the area under the buckets weed-free | Weekly |
| Pick up fallen fruit | Daily |

### After a Root Disease

If a bucket had a wilt disease, pythium, or a virus such as TSWV:

1. **Perlite from that bucket is discarded.** Do not reuse media after wilt diseases, root rot, or nematodes. See [Guide 05 — When Not to Reuse](05-growing-media.md#when-not-to-reuse).
2. **Bucket and elbow:** scrub out residue, then soak in a label-rate bleach dilution for 15–30 minutes in a separate container. Rinse until there is no smell.
3. **Tank:** do a full change. If several buckets were affected, drain, wipe, and disinfect the tank as a cleaning step with the plants protected. See [Guide 03 — Disinfecting Between Crops](03-water-quality.md#disinfecting-between-crops).
4. **Drippers and lines:** clean as in [Guide 03 — Cleaning a Clogged Dripper](03-water-quality.md#cleaning-a-clogged-dripper).
5. At the end of the season, disinfect everything before storage. See [Guide 08 — End of Season](08-system-maintenance.md#end-of-season).

**Bleach safety, every time:** never mix bleach with acid (pH Down), hydrogen peroxide, vinegar, or ammonia. Bleach plus acid releases chlorine gas. Use the label dilution. Rinse until there is no smell. Dispose of dilute bleach to the house drain (sanitary sewer), never to soil or a storm drain. Full rules: [Guide 03 — Bleach Safety](03-water-quality.md#bleach-safety).

### Hydroguard After Peroxide

Hydroguard and similar *Bacillus* products are live bacteria. Hydrogen peroxide and bleach kill them.

- **3% hydrogen peroxide is a cleaning step only**, with plants out or protected. It is not a root treatment in this system.
- After any peroxide or bleach step, rinse, refill, and wait **24–48 hours** before adding Hydroguard.
- Dose about **2 ml per US gal (0.5 ml/L)**: about 80 ml for a fresh 40 US gal (151 L) tank. Follow the label for top-ups.
- Never mix peroxide with bleach.

---

[↑ Back to TOC](#table-of-contents)

## Quick Reference

| Problem | Key sign | First action |
|---------|----------|--------------|
| Hornworm | Droppings, bare stems | Hand-pick at dusk; Bt |
| Whitefly | Cloud on touch, honeydew | Cards, hose undersides, soap or oil |
| Aphids | Clusters on tips | Hose off, soap |
| Spider mites | Stippling, webbing, hot dry spell | Hose undersides daily, soap or oil |
| Thrips | Silvery scars, ringed fruit | Cards, spinosad by label; pull TSWV plants |
| Cucumber beetles | Striped or spotted beetles in flowers | Row cover, hand-pick |
| Early blight | Target rings, low leaves | Strip and bin |
| Late blight | Greasy patches, dark stems | Act today: bag, pull, check every vine |
| Septoria | Many small gray-centered spots | Strip and bin, keep leaves dry |
| Powdery mildew | White powder on cucumber | Bicarbonate, or sulfur **or** oil |
| Bacterial wilt | Whole cucumber collapses, sticky threads | Pull; control beetles |
| Fusarium, Verticillium | One-sided yellowing, brown streaks in stem | Isolate, discard perlite |
| Pythium | Brown slimy roots, warm tank | Isolate, change tank, cool the solution |
| Blossom-end rot | Black leathery fruit base | Fix water and EC, not sprays |

| Number | Value |
|--------|-------|
| Solution action line | 77°F (25°C) |
| Root disease likely | Above 86°F (30°C) |
| Hydroguard | About 2 ml per US gal (0.5 ml/L), 24–48 h after peroxide |
| No sulfur or oil | Above about 90°F (32°C); never rotate one with the other |
| BER target | Under 5% of fruit |

---

> **Previous:** [Guide 06 — Crops](06-crops.md)

[↑ Back to TOC](#table-of-contents)

> **Next:** [Guide 08 — System Maintenance](08-system-maintenance.md)

<!-- copyright -->
*Copyright (c) 2026 UncleJS. Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — free to share and adapt for non-commercial purposes with attribution and ShareAlike.*
