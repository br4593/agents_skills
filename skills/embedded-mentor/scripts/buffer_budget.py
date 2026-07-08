#!/usr/bin/env python3
"""Estimate buffer depth for producer/consumer embedded data paths."""

from __future__ import annotations

import argparse
import math


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--producer-rate", type=float, required=True, help="Producer rate in items/s")
    parser.add_argument("--consumer-rate", type=float, required=True, help="Consumer sustained rate in items/s")
    parser.add_argument("--stall-ms", type=float, default=0.0, help="Worst consumer stall in ms")
    parser.add_argument("--burst-items", type=float, default=0.0, help="Additional burst items")
    parser.add_argument("--item-bytes", type=float, default=1.0, help="Bytes per item")
    parser.add_argument("--margin-percent", type=float, default=25.0, help="Extra capacity margin")
    args = parser.parse_args()

    if args.producer_rate < 0 or args.consumer_rate <= 0 or args.item_bytes <= 0:
        parser.error("rates and item bytes must be valid positive values")

    stall_items = args.producer_rate * args.stall_ms / 1000.0
    rate_gap = max(0.0, args.producer_rate - args.consumer_rate)
    if rate_gap > 0:
        print("warning=consumer slower than producer; finite buffer will eventually overflow")

    required_items = stall_items + args.burst_items
    with_margin = required_items * (1.0 + args.margin_percent / 100.0)
    capacity_items = max(1, math.ceil(with_margin))
    capacity_bytes = math.ceil(capacity_items * args.item_bytes)

    print(f"producer_rate_items_s={args.producer_rate:g}")
    print(f"consumer_rate_items_s={args.consumer_rate:g}")
    print(f"stall_items={stall_items:.3f}")
    print(f"burst_items={args.burst_items:g}")
    print(f"margin_percent={args.margin_percent:g}")
    print(f"recommended_capacity_items={capacity_items}")
    print(f"recommended_capacity_bytes={capacity_bytes}")
    if args.producer_rate > 0:
        print(f"buffer_time_ms={1000.0 * capacity_items / args.producer_rate:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
