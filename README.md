# Hardware Cost Review

Hardware Cost Review is a Codex skill for reviewing hardware manufacturing supplier quotes from a professional procurement, should-cost, and supplier negotiation perspective.

It is designed for situations where a supplier provides a quote for molded plastic parts, tooling, trial fees, painting or coating changes, optical or plastic components, electronic assemblies, packaging, management fees, or final assembled hardware, and the buyer needs to decide:

- Is this price reasonable?
- Which line items are suspicious or unsupported?
- What questions should we send to the supplier?
- What should our target price, first counteroffer, settlement range, and next-lot price be?
- How can we explain the decision internally?

## Why This Skill Exists

Many manufacturing quotes arrive as a final number or a shallow item list. That is not enough for serious procurement decisions.

A good buyer needs to convert a quote into an auditable set of cost drivers:

- material and resin
- molding cycle and cavities
- mold tooling and amortization
- trial shots and process setup
- painting, coating, printing, labels, and rework
- purchased parts and electronics BOM
- assembly labor and inspection
- packing, logistics, and management cost
- supplier margin and risk premium
- one-time versus recurring cost

This skill turns that messy quote into a negotiation-ready review package.

## What It Can Do

Hardware Cost Review can:

- Reconstruct quote facts: supplier, date, quantity, unit price, total, tax, payment, delivery, exclusions, and buyer-supplied parts.
- Build line-item and category composition tables with percentage share.
- Identify the top cost drivers and the best negotiation targets.
- Separate one-time fees from recurring unit cost.
- Detect double counting, vague management fees, unsupported pass-through, and hidden amortization.
- Review mold tooling, mold modification, trial fees, cavity count, and amortization logic.
- Review painting/coating process changes, yield, rework, fixtures, masks, and appearance criteria.
- Review electronics and purchased components by asking for BOM, assembly, testing, and setup details.
- Produce supplier-ready questions that force auditable evidence.
- Recommend concrete negotiation numbers: first counter, target, expected settlement, maximum acceptable, and future lot price.
- Draft supplier negotiation wording and internal approval memos.
- Provide a foresight radar for resin, naphtha, paint, solvent, labor, energy, FX, logistics, and regional supply risk.

## Core Strength

The skill does not merely say "this looks expensive."

It follows a buyer-side reasoning chain:

1. Normalize the quote into unit and total price.
2. Decompose line items into cost categories.
3. Calculate composition percentages to find leverage.
4. Separate recurring cost from one-time charges.
5. Identify unsupported or duplicate cost claims.
6. Translate red flags into target-price logic.
7. Produce supplier questions and negotiation wording.
8. Create an internal memo that can be used for approval or escalation.

That makes it useful not just for analysis, but for actual procurement action.

## Typical Use Cases

### Supplier Quote Review

Use when a supplier sends a quote for hardware parts or assemblies and the buyer needs a professional review before approval.

Example:

```text
Use $hardware-cost-review to review this quote for 100 assembled units. Tell me whether the price is reasonable, which lines are suspicious, what I should ask the supplier, and what target price I should negotiate toward.
```

### Price Increase Challenge

Use when a supplier says a price must increase due to material, labor, process change, painting change, tooling, or supply-chain conditions.

The skill will separate:

- valid input-cost movement
- supplier process inefficiency
- one-time setup or tooling
- recurring production cost
- unsupported pass-through

### Tooling And Trial Fee Review

Use when the quote includes mold tooling, mold repair, inserts, jigs, trial shots, T0/T1/T2, process setup, or sample approval.

The skill asks:

- Is it new tooling, modification, repair, or amortization?
- Who owns the mold?
- Is the cost upfront or embedded in the unit price?
- What volume is used for amortization?
- Are mold corrections included?
- Does the trial fee have clear deliverables?

### Painting And Coating Change Review

Use when a supplier changes painting method, coating material, surface finish, label, printing, curing, or appearance process.

The skill checks:

- before/after process flow
- coating material and number of coats
- jig and mask changes
- drying or curing conditions
- direct pass yield
- rework and scrap
- inspection and appearance criteria

### Supply Chain And Regional Cost Simulation

Use when comparing Japan, China, Southeast Asia, or Germany as manufacturing or sourcing locations.

The skill considers:

- labor
- electricity
- logistics
- FX
- supplier maturity
- process capability
- audit cost
- quality risk
- supply continuity

## Output Standard

For quote reviews, the skill aims to produce a full procurement review package:

1. Executive conclusion
2. Quote facts
3. Line-item table
4. Category composition table
5. Cost-driver diagnosis
6. Red flags and why they matter
7. Recommended negotiation numbers
8. Supplier questions
9. Negotiation script
10. Internal memo
11. Residual risk

The target-price layer is additive. It should not replace the diagnostic layer.

## Example Negotiation Output

The skill is expected to produce numbers like:

```text
Supplier quote: 2,850,000 JPY
First counter: 2,550,000 JPY
Expected settlement: 2,620,000-2,700,000 JPY
Maximum acceptable: 2,750,000 JPY
Future lot recurring unit price: 24,900 JPY/unit or lower
Logic: separate one-time initial fees from recurring production unit price.
```

It also explains why those numbers make sense, which line items drive them, and which supplier evidence could justify giving back part of the reduction.

## Repository Structure

```text
SKILL.md
references/
  should-cost-model.md
  tooling-and-trials.md
  optics-plastics-painting.md
  supplier-questionnaire.md
  negotiation-playbook.md
  foresight-source-map.md
  procurement-twin.md
  source-evidence.md
scripts/
  should_cost_calculator.py
assets/
  quote_intake_template.csv
  supplier_questionnaire_template.md
  negotiation_memo_template.md
agents/
  openai.yaml
```

## Quick Calculator

The bundled calculator can estimate a simple molded/painted/assembled part should-cost:

```bash
python scripts/should_cost_calculator.py \
  --part-weight-g 120 \
  --runner-weight-g 20 \
  --resin-jpy-kg 520 \
  --cycle-sec 42 \
  --machine-rate-jpy-h 6800 \
  --cavities 2 \
  --yield-rate 0.94 \
  --tooling-jpy 2500000 \
  --program-volume 60000 \
  --painting-jpy 180 \
  --assembly-jpy 90 \
  --inspection-jpy 35
```

## Important Boundary

This skill supports procurement judgment. It does not replace supplier audits, engineering review, legal review, contract review, or formal cost accounting. It is strongest when paired with drawings, BOMs, past quotes, production volumes, process flows, and supplier-provided evidence.
