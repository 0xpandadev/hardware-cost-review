# Tooling And Trials

## Why Tooling Is Separate

Mold cost is not the same as part cost. It can be billed upfront, amortized into unit price, shared across parts, or treated as supplier-owned production infrastructure. Keep it separate until ownership and commercial treatment are clear.

## Mold Cost Breakdown

```text
mold cost =
  mold design and DFM/CAE
+ mold base
+ cavity/core steel
+ inserts
+ sliders/lifters/unscrewing mechanisms
+ ejector system
+ runner/gate system
+ hot runner system if any
+ cooling/temperature control circuit
+ venting
+ CNC roughing/finishing
+ EDM/wire EDM
+ heat treatment
+ surface treatment/coating
+ polishing/texture
+ assembly/fitting/spotting
+ trial and correction allowance
+ outside processing
+ project management
+ mold maker overhead/profit
```

## Mold Cost Drivers

- part size and projected area
- geometric complexity
- undercuts and side actions
- cavity count/取り数
- steel grade and hardness
- abrasive/corrosive resin
- transparent or optical surface
- appearance surface and texture
- tolerance requirements
- hot runner vs cold runner
- cooling sophistication
- delivery lead time
- expected mold life and shot guarantee

## Tooling Commercial Questions

- Is this a new mold, modified mold, replacement insert, or repair?
- Who owns the mold?
- Where is it stored?
- What is the guaranteed shot life?
- What is included in maintenance?
- Is the cost billed upfront or amortized into unit price?
- If amortized, over what volume and term?
- What happens if forecast volume is not reached?
- Are mold corrections included after T1?
- Are spare inserts or wear parts included?

## Cavity Count Logic

More cavities increase tool cost but reduce unit processing cost.

```text
tooling amortization per unit = tooling cost / program volume
molding cost per unit = machine hourly rate * cycle seconds / 3600 / cavities / yield
```

Decision rule:

- Low volume: fewer cavities may be economically rational.
- High volume: more cavities can reduce unit price if quality and balance are controlled.
- Appearance or precision parts: cavity-to-cavity variation can create quality cost.

## Trial Cost

Split trial fees:

```text
trial cost =
  setup/changeover
+ machine time
+ material
+ operator/technician
+ process engineer
+ measurement
+ appearance/optical evaluation
+ coating/painting evaluation
+ assembly confirmation
+ report preparation
+ mold correction if included
+ logistics/sample shipment
```

Ask for:

- T0/T1/T2 definition
- trial date and machine
- number of shots
- quantity of deliverable samples
- resin and paint used
- inspection report contents
- acceptance criteria
- responsible party if trial fails
- whether the fee is credited to mass production

## Trial Red Flags

- "trial fee" with no deliverables
- molding trial and painting trial charged twice for the same setup
- mold correction billed separately though the issue is supplier tooling design
- buyer charged for supplier learning curve without agreed process change
- upfront mold charge plus hidden amortization in piece price

## Process Change Gate

When supplier changes painting, resin, mold, machine, production site, cavity count, or inspection method, request:

- before/after process flow
- risk assessment
- sample plan
- measurement report
- appearance criteria
- PPAP/APQP-like evidence if applicable
- mass-production cutover plan
- old/new unit-cost bridge
