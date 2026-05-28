#!/usr/bin/env python3
"""Quick should-cost calculator for molded/painted/assembled parts."""

from __future__ import annotations

import argparse
import json


def money(value: float) -> str:
    return f"{value:,.2f}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Estimate manufacturing should-cost per good part.")
    parser.add_argument("--part-weight-g", type=float, required=True)
    parser.add_argument("--runner-weight-g", type=float, default=0.0)
    parser.add_argument("--loss-weight-g", type=float, default=0.0)
    parser.add_argument("--resin-jpy-kg", type=float, required=True)
    parser.add_argument("--cycle-sec", type=float, required=True)
    parser.add_argument("--machine-rate-jpy-h", type=float, required=True)
    parser.add_argument("--cavities", type=float, required=True)
    parser.add_argument("--yield-rate", type=float, default=1.0)
    parser.add_argument("--tooling-jpy", type=float, default=0.0)
    parser.add_argument("--trial-jpy", type=float, default=0.0)
    parser.add_argument("--jig-jpy", type=float, default=0.0)
    parser.add_argument("--program-volume", type=float, default=1.0)
    parser.add_argument("--painting-jpy", type=float, default=0.0)
    parser.add_argument("--assembly-jpy", type=float, default=0.0)
    parser.add_argument("--inspection-jpy", type=float, default=0.0)
    parser.add_argument("--purchased-parts-jpy", type=float, default=0.0)
    parser.add_argument("--packing-logistics-jpy", type=float, default=0.0)
    parser.add_argument("--overhead-profit-rate", type=float, default=0.0, help="Decimal rate, e.g. 0.15")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    args = parser.parse_args()

    if args.cavities <= 0:
        raise SystemExit("--cavities must be > 0")
    if not 0 < args.yield_rate <= 1:
        raise SystemExit("--yield-rate must be > 0 and <= 1")
    if args.program_volume <= 0:
        raise SystemExit("--program-volume must be > 0")

    shot_weight_kg = (args.part_weight_g + args.runner_weight_g + args.loss_weight_g) / 1000
    material_per_good = shot_weight_kg * args.resin_jpy_kg / args.cavities / args.yield_rate
    molding_per_good = args.machine_rate_jpy_h * args.cycle_sec / 3600 / args.cavities / args.yield_rate
    amortized_per_good = (args.tooling_jpy + args.trial_jpy + args.jig_jpy) / args.program_volume
    direct = (
        material_per_good
        + molding_per_good
        + amortized_per_good
        + args.painting_jpy
        + args.assembly_jpy
        + args.inspection_jpy
        + args.purchased_parts_jpy
        + args.packing_logistics_jpy
    )
    overhead_profit = direct * args.overhead_profit_rate
    total = direct + overhead_profit

    result = {
        "material_per_good_jpy": material_per_good,
        "molding_per_good_jpy": molding_per_good,
        "amortized_tooling_trial_jig_jpy": amortized_per_good,
        "painting_jpy": args.painting_jpy,
        "assembly_jpy": args.assembly_jpy,
        "inspection_jpy": args.inspection_jpy,
        "purchased_parts_jpy": args.purchased_parts_jpy,
        "packing_logistics_jpy": args.packing_logistics_jpy,
        "direct_cost_jpy": direct,
        "overhead_profit_jpy": overhead_profit,
        "total_should_cost_jpy": total,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for key, value in result.items():
            print(f"{key}: {money(value)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
