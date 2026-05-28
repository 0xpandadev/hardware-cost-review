# Negotiation Playbook

## Buyer Position

Use a neutral, evidence-seeking posture:

```text
We understand that process conditions and market inputs may have changed.
Before approving the new price, we need to separate one-time trial/tooling costs
from recurring unit costs and confirm the calculation basis for each driver.
```

## Red Flag Checklist

- final price increased but no cost bridge
- one-time tooling/trial cost also embedded in piece price
- resin increase claimed without grade, weight, kg price, or date
- painting method change claimed without before/after flow
- yield loss passed through without defect data
- mold correction charged to buyer when caused by supplier design/process issue
- cavity count or cycle time changed without explanation
- overhead/profit applied twice
- purchased parts bundled with no itemized price
- regional labor/FX claim without source or contract mechanism

## Decision Matrix

| Finding | Interpretation | Action |
| --- | --- | --- |
| Evidence complete and model aligns | Increase may be reasonable | Negotiate terms and effective date |
| Direction plausible, amount unsupported | Partial acceptance possible | Request bridge and cap increase |
| One-time and recurring costs mixed | Double-counting risk | Separate PO lines |
| Supplier changed process unilaterally | Commercial responsibility unclear | Require approval gate |
| Yield loss due to supplier process | Not automatically buyer cost | Challenge pass-through |

## Target Price Logic

Do not stop at "this line looks high." Convert issues into a negotiation number.
Do not replace the diagnostic review with negotiation numbers. Always preserve the cost composition, red flags, supplier questions, and internal memo, then add target-price logic.

Use this order:

1. `Normalize`: calculate quote per unit and total.
2. `Composition`: calculate line-item and category share percentages.
3. `Separate`: split recurring unit cost from one-time charges.
4. `Remove`: subtract items that should not be in the recurring price.
5. `Cap`: cap unsupported cost increases until evidence is provided.
6. `Amortize`: spread legitimate one-time tooling/trial/jig costs across an agreed volume only if both parties agree.
7. `Set range`: create target, expected settlement, maximum acceptable.

Recommended formulas:

```text
recurring target unit price =
  quoted unit price
- one-time charges embedded in unit price
- unsupported or duplicate charges
- buyer-supplied components mistakenly included
- supplier-owned learning/yield loss not caused by buyer spec

first counter =
  recurring target unit price * 0.95
  or target total minus the most clearly unsupported items

expected settlement =
  recurring target unit price to recurring target unit price * 1.03
  depending on supplier evidence and schedule urgency

maximum acceptable =
  recurring target unit price + clearly justified risk premium
```

For initial lots:

```text
initial lot acceptable total =
  recurring target unit price * initial quantity
+ approved one-time charges
```

For future lots:

```text
next-lot price =
  recurring target unit price
```

If the supplier insists on amortization:

```text
amortized unit adder =
  approved one-time charge / agreed amortization quantity
```

Require the amortization adder to expire automatically after the agreed quantity.

## Negotiation Number Types

Always distinguish these:

| Number | Meaning | Use |
| --- | --- | --- |
| Supplier quote | What supplier asks for | Baseline |
| Clean recurring price | Price after removing one-time and unsupported items | Future PO target |
| Buyer target | What buyer should aim to approve | Internal target |
| First counter | Opening negotiation number | Supplier discussion |
| Expected settlement | Realistic landing point | Planning |
| Maximum acceptable | Highest approval point before escalation | Decision control |
| One-time approved amount | Trial/tooling/jig/init cost allowed once | Separate PO line |

## Reclassification Rules

- One-time setup, tooling, trial, jig, data creation, stencil, screen, mask, or initial inspection fees should be separate PO lines unless deliberately amortized.
- If one-time fees are included in the unit price, state the future unit price after removal.
- If the supplier changed process for its own production reason, do not automatically accept full pass-through.
- If buyer specification changed, accept a higher share of the incremental cost but still require calculation basis.
- If schedule urgency is high, accept some premium only in exchange for expiration date, next-lot price, or evidence commitment.

## Logic Patterns

Use these patterns in the answer:

- `This line is not necessarily wrong, but it is commercially one-time. Therefore it should be paid separately and removed from the recurring unit price.`
- `This amount can be accepted only as a capped provisional charge until the supplier provides the process bridge.`
- `Our counter should not be a round discount request. It should be the supplier quote minus the specific unsupported items.`
- `If they provide evidence, we can give back part of the reduction; if they do not, the lower number is the defensible approval price.`

## Negotiation Levers

- approve trial fee but require deliverables and credit against mass production
- split one-time tooling from unit price
- amortize tooling over agreed volume with true-up rules
- cap resin/paint pass-through to documented index or invoice
- require open-book review for changed process
- ask for alternative options: lower cavity tooling, higher cavity tooling, no paint change, different coating, alternate resin
- request VA/VE proposal to offset increase
- stage approval: sample approval first, then mass-production price

## Memo Template

```text
Subject: Supplier quote review - [part/supplier/date]

Conclusion:
- Recommendation: Accept / Negotiate / Reject / Escalate
- Main reason:
- Supplier quote:
- Buyer target:
- First counter:
- Expected settlement:
- Maximum acceptable:

Quote facts:
- Quantity:
- Total:
- Unit price:
- Payment/delivery:
- Exclusions:

Cost composition:
- Line-item table:
- Category table:
- Top 3 cost drivers:

Supplier claim:
- 

Our should-cost view:
- Low/Base/High:
- Main assumptions:

Target price logic:
- One-time items to separate:
- Unsupported items to cap/remove:
- Next-lot recurring price:
- Conditions to give back money:

Supported increases:
- 

Unsupported or risky items:
- 

Questions to supplier:
- 

Negotiation proposal:
- 

Decision needed from internal stakeholders:
- 
```

## Tone

Be firm but non-accusatory. The goal is not to prove the supplier is wrong; it is to make the economics auditable and prevent unsupported cost transfer.
