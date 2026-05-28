# Should-Cost Model

## Master Equation

```text
Unit should-cost =
  resin/material cost
+ molding processing cost
+ secondary processing cost
+ painting/coating cost
+ purchased component cost
+ assembly labor cost
+ inspection/metrology cost
+ packing/logistics cost
+ amortized tooling/trial/jig cost
+ justified overhead/profit
+ risk adjustment
```

Keep recurring unit cost separate from one-time cost.

## Cost Composition

Always calculate quote composition before judging negotiation targets.

For each line:

```text
line share % = line amount / quote total * 100
```

For grouped categories:

```text
category share % = sum(category line amounts) / quote total * 100
```

Recommended grouping:

- resin/molded parts
- mold/tooling/trial/jig/initial
- painting/coating/printing/seal
- purchased electrical/electronic parts
- optical parts
- assembly/labor
- inspection/metrology
- packing/logistics/management
- small hardware/O-rings/fasteners
- overhead/profit if separately shown

Use cost composition to identify negotiation leverage:

- large share + weak evidence = priority challenge
- one-time cost + high share = separate from recurring unit price
- small share + clear evidence = usually not worth spending negotiation time
- purchased item + high share = request BOM or alternate quote

## Resin And Material

```text
shot weight kg = (part weight g + runner weight g + purge/loss allocation g) / 1000
material cost per shot = shot weight kg * resin JPY/kg
material cost per good part = material cost per shot / cavities / yield
```

Ask for:

- resin grade and maker
- colorant/masterbatch
- glass/carbon/filler content
- drying requirement
- part weight and runner weight
- regrind allowance
- scrap and purge allocation
- resin price basis and effective date

Red flags:

- material price increase claimed without resin grade, kg price, or weight
- runner/scrap charged as total loss when regrind is used
- expensive resin grade changed without design or spec approval

## Molding Processing

```text
molding processing cost per good part =
  machine hourly rate JPY/h * cycle seconds / 3600 / cavities / yield
```

Key drivers:

- clamp tonnage and machine size
- cycle time, especially cooling time
- cavities/取り数
- automation vs manual takeout
- insert loading
- defect and rework rate
- energy, maintenance, operator coverage

Ask for:

- machine tonnage
- cycle time before/after
- cavities before/after
- projected area and clamp force logic
- mold open/close/ejection time
- cooling time
- planned annual volume
- first-pass yield

## Secondary Processing

Include trimming, gate cut, deburring, drilling, tapping, ultrasonic welding, heat staking, insert press-fit, cleaning, masking, printing, marking, and special packaging.

Check whether secondary processing exists because of a low-cost mold choice. A cheaper 2-plate mold can increase gate processing labor; a more expensive mold can reduce recurring labor.

## Assembly

```text
assembly cost =
  standard labor minutes / 60 * labor rate
+ fixtures/tools amortization
+ purchased parts
+ inspection/rework
```

Ask for:

- work instruction or operation list
- labor time by step
- number of operators
- purchased component breakdown
- fixture/jig changes
- line yield and rework

## Inspection And Quality

Inspection cost depends on:

- dimensions and tolerance stack
- appearance standard
- optical performance
- sampling rate vs 100% inspection
- metrology equipment
- record retention and certificate requirements

Red flag: supplier raises unit price for "quality burden" without changing inspection frequency, acceptance criteria, defect rate, or equipment.

## Overhead And Profit

Overhead/profit is legitimate, but should be applied consistently. Challenge unexplained increases in markup when the increase is already covered by direct cost changes.

## Scenario Output

Always produce low/base/high:

- `low`: optimistic but technically plausible assumptions
- `base`: most likely current production assumptions
- `high`: conservative case including yield or trial risk

Do not imply the model is a market quote. It is a negotiation anchor.

## From Should-Cost To Negotiation Target

After calculating low/base/high, translate the model into a decision:

```text
buyer target = base should-cost + justified supplier margin/risk
first counter = lower of buyer target and quote minus unsupported items
expected settlement = buyer target to buyer target + small evidence-based premium
maximum acceptable = high should-cost only if supplier proves the drivers
```

If a quote lacks enough cost-driver data, create a `provisional target`:

```text
provisional target =
  quoted price
- clearly one-time charges embedded in unit price
- clearly duplicated charges
- buyer-supplied items mistakenly included
- unsupported management or initial fees
```

Use provisional targets to guide negotiation, but label them as conditional.

For future lots, remove non-recurring costs:

```text
future recurring unit price =
  current quoted unit price
- one-time setup/tooling/trial/jig/init fee per unit
```

State the lot or volume after which the adder expires.
