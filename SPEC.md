# BriansSpringWater specification, v0.1

Draft of December 2026. US rules are assumed. Regulatory notes are research, not legal advice.

## 1. Product range

Every product starts as purified water in a 500 mL bottle, which is one serving.

| Line | Added | Flavor and sweetener | Acidified |
|---|---|---|---|
| **Essential** | Calcium, magnesium, bicarbonate, for taste | None | No |
| **Vitamin** | Vitamins C, B3, B5, B6, B12 | Yes | Yes |
| **Electrolyte** | Sodium, potassium, magnesium, chloride | Yes | Yes |
| **Complete** | Vitamin and Electrolyte together | Yes | Yes |

- **Carbonation:** still, lightly sparkling (2.5 volumes CO₂), sparkling (3.8 volumes).
- **Sweetener:** none, cane sugar, stevia, monk fruit, sucralose. All target the sweetness of 24 g/L sugar, about a quarter of a typical soda.
- **Flavor:** lemon-lime, orange, raspberry, black cherry, peach, cucumber-mint.

That makes 273 combinations. Doses are in [FORMULAS.md](FORMULAS.md).

Essential stays unflavored and unsweetened because it is not acidified. Sugar or flavor would feed microbes in water with no acid to restrain them.

## 2. Formula rules

1. **Daily-use limit.** Doses must stay under the limits below for an adult drinking 4 bottles a day and a child aged 4 to 8 drinking 2. This counts the product alone, not food or supplements.
2. **Acidity.** Flavored products target pH 3.8 or lower. Calculated values are 3.4 to 3.6. The calculation ignores ionic strength, so measured pH will differ somewhat.
3. **No benzoate.** Benzoate and vitamin C can react to form benzene. Benzoate is barred from every line, so one shared tank can never mix them. Flavor suppliers must certify benzoate-free.
4. **No bicarbonate in acidified lines.** It would cancel the acid and release CO₂ in the tank.
5. **Overage.** Vitamins are overdosed at filling so the label claim still holds at end of shelf life: C 40%, B12 40%, B5 30%, B6 10%, niacin 5%. These are starting guesses for the stability test to replace.
6. **Niacinamide, not nicotinic acid,** because nicotinic acid can cause flushing.

| Limit per day | Adult | Child 4–8 | Highest use in range (adult / child) |
|---|---:|---:|---:|
| Niacin, added | 35 mg | 15 mg | 16.8 / 8.4 mg |
| Magnesium, supplemental | 350 mg | 110 mg | 168 / 84 mg |
| Vitamin B6 | 100 mg | 40 mg | 1.9 / 0.9 mg |
| Vitamin C | 2,000 mg | 650 mg | 101 / 50 mg |
| Sodium | 2,300 mg | 1,500 mg | 920 / 460 mg |
| Added sugar | 50 g | 25 g | 48 / 24 g |
| Rebaudioside A | 12 mg/kg | 12 mg/kg | 3.2 / 4.8 mg/kg |
| Sucralose | 5 mg/kg | 5 mg/kg | 1.3 / 2.0 mg/kg |

Body weights assumed: 60 kg and 20 kg. Sugar and magnesium sit closest to their limits, so any increase there needs a new check.

Two groups need a caution on Electrolyte and Complete: people told to limit potassium, magnesium or sodium (for example with kidney disease), and anyone treating dehydration from illness. At about 20 mmol/L sodium these are sports-drink strength, not oral rehydration solution.

## 3. Water purification

| Step | Purpose | Control |
|---|---|---|
| 1. Source test | Know the feed | Full contaminant panel before design, then yearly |
| 2. Sediment filter, 5 µm | Protect later steps | Pressure drop |
| 3. Activated carbon | Remove chlorine, chloramine, organics | Chlorine not detected at outlet, checked every shift |
| 4. Antiscalant or softener | Protect the membrane | Hardness |
| 5. Reverse osmosis | Remove dissolved solids | Outlet conductivity, continuous |
| 6. Deionization polish | Reach purified-water grade | Conductivity, continuous |
| 7. UV, then 0.2 µm filter | Remove microbes | UV intensity; filter integrity test |
| 8. Closed storage loop | Prevent regrowth | Weekly microbial test |

The finished base must meet the USP purified water definition, which FDA uses for the name "purified water."

If ozone is used to sanitize storage, it must be fully destroyed before vitamins go in, because it oxidizes vitamin C and flavors. Ozone on water containing bromide also forms bromate, so test for it.

## 4. Production

1. Charge the tank with 80% of the purified water. Blanket with nitrogen or CO₂ to keep oxygen out.
2. Dissolve the salts one at a time, then the citric acid. Confirm pH.
3. Add sweetener.
4. Add vitamins from a **premix**. A 1,000 L batch needs only 1.7 mg of pure B12, too little to weigh safely by itself. Assay each premix lot.
5. Add flavor, bring to volume, mix, and sample for release.
6. For sparkling products, chill to about 2 °C and carbonate in line.
7. Fill, cap, and give the microbial kill step below.
8. Code each bottle with lot and date. Hold until tests pass.

**Microbial kill step.** Acid stops dangerous spore-formers from growing but not yeast and mold, which can burst a sugared bottle. Acidified lines therefore need tunnel pasteurization, or flash pasteurization with aseptic filling. Time and temperature must come from a qualified process authority, not from this document. Essential relies on 0.2 µm filtration and clean filling, and needs the same expert review because it is not acidified.

**Packaging.** A sparkling bottle reaches about 75 psig at 38 °C, before any pasteurizer heat. Use only bottles and caps the supplier rates for 3.8 volumes and for the chosen heat step. Use light-blocking bottles or sleeves for lines with vitamins.

## 5. Release tests

| Test | Limit | When |
|---|---|---|
| pH, acidified lines | 3.8 or lower; reject above 4.2 | Every batch |
| Sodium, potassium, magnesium | ±10% of target | Every batch |
| Vitamin C | At or above label claim plus overage, less 5% | Every batch |
| B vitamins | Premix certificate; finished-product assay | Every premix lot; quarterly |
| CO₂ | ±0.2 volumes | Hourly |
| Total coliform and *E. coli* | None detected | Every batch |
| Yeast and mold | Below 1 per 100 mL | Every batch, acidified lines |
| Lead / arsenic / bromate | 0.005 / 0.010 / 0.010 mg/L | Quarterly |
| Benzene | Below 0.005 mg/L | Each new flavor, after heat and light storage |

The metal and bromate limits are FDA's bottled-water limits, adopted here for every line. The other limits are this project's own.

**Shelf-life test:** hold at 4, 25 and 35 °C for 12 months. Measure vitamins, pH, CO₂, color and taste at 0, 1, 2, 3, 6, 9 and 12 months.

## 6. Name and label

**The brand name needs a decision before labels are printed.** FDA reserves "spring water" for water from an underground formation that flows naturally to the surface. This product is defined by purification and additions, so it does not fit that name, and a brand called BriansSpringWater could be challenged as misleading. Options:

| Option | Effect |
|---|---|
| A. Keep the project name, sell under another brand | Lowest risk |
| B. Start from a real spring, then purify and fortify | Makes the name truer; still needs a food lawyer's view, plus a tested, permitted source |
| C. Keep the brand and print "purified water beverage" prominently | Cheapest; risk remains |

This spec works with any of them.

Other label points:

- **Statement of identity:** for example "Purified water beverage with vitamins and electrolytes, naturally flavored."
- **Do not call Essential "mineral water."** That name requires a natural source and no added minerals.
- **Fortified sparkling products** run against FDA's fortification policy, which says it is not appropriate to fortify carbonated beverages. The policy is guidance rather than a ban. Get advice before launching sparkling Vitamin or Complete.
- **No disease claims.** Say "contains vitamin C," not "prevents colds."
- Nutrition Facts must come from lab analysis, with FDA rounding applied. The calculator shows unrounded values.

## 7. Open decisions

1. Brand name: A, B or C above.
2. Production scale beyond the $10.0K level, which is in [LEVEL_10K.md](LEVEL_10K.md).
3. Which few products to pilot. Suggested: Essential still, Electrolyte lemon-lime still with stevia, and Vitamin raspberry lightly sparkling unsweetened. Together they cover all the main process risks except sugar. The $10.0K level makes the first two; the third needs the sparkling add-on.
4. Bottle material above the $10.0K level, which uses amber glass.

## 8. Next work

- Bench-mix the three pilot products at 1 L; compare measured pH with calculated, and taste.
- Replace the generic flavor dose of 0.8 mL/L with supplier values.
- Hire a process authority for the kill step.
- Write the hazard analysis (HACCP / preventive controls plan).

## Sources

- [21 CFR 165.110, bottled water](https://www.law.cornell.edu/cfr/text/21/165.110): water names; lead, arsenic and bromate limits
- [21 CFR 104.20, fortification policy](https://www.law.cornell.edu/cfr/text/21/104.20)
- [21 CFR 114.3, acidified foods](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-114/subpart-A/section-114.3): the pH 4.6 line
- [FDA Daily Values](https://www.fda.gov/food/nutrition-facts-label/daily-value-nutrition-and-supplement-facts-labels)
- [National Academies upper intake levels](https://www.nap.edu/read/6432/chapter/9): niacin, B6, magnesium
- [FDA on benzene in beverages](https://www.fda.gov/food/process-contaminants-food/questions-and-answers-occurrence-benzene-soft-drinks-and-other-beverages)
- [FDA sweetener daily intakes](https://fda.gov/media/168517/download)

Not yet traced to a source: the vitamin C, calcium and child sodium limits, the child sugar limit, acid constants, the pressure formula and the monk fruit potency. These are standard textbook values and should be confirmed in v0.2.
