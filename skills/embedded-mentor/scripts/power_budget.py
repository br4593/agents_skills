#!/usr/bin/env python3
"""Compute average current and estimated battery life from operating modes."""

from __future__ import annotations

import argparse
import csv
import sys


def read_modes(path: str) -> list[dict[str, float | str]]:
    source = sys.stdin if path == "-" else open(path, newline="", encoding="utf-8")
    with source:
        rows = []
        for row in csv.DictReader(source):
            rows.append(
                {
                    "mode": row.get("mode", "").strip() or "unnamed",
                    "current_ma": float(row["current_ma"]),
                    "duration_ms": float(row["duration_ms"]),
                }
            )
        return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="CSV with mode,current_ma,duration_ms. Use - for stdin.")
    parser.add_argument("--battery-mah", type=float, default=None, help="Battery capacity in mAh")
    parser.add_argument("--usable-percent", type=float, default=80.0, help="Usable battery capacity percentage")
    args = parser.parse_args()

    rows = read_modes(args.csv)
    if not rows:
        parser.error("no rows found")

    total_ms = sum(float(row["duration_ms"]) for row in rows)
    if total_ms <= 0:
        parser.error("total duration must be positive")

    weighted_ma_ms = sum(float(row["current_ma"]) * float(row["duration_ms"]) for row in rows)
    avg_ma = weighted_ma_ms / total_ms

    print("mode current_ma duration_ms duty_percent")
    for row in rows:
        duty = 100.0 * float(row["duration_ms"]) / total_ms
        print(f"{row['mode']} {float(row['current_ma']):.6g} {float(row['duration_ms']):.6g} {duty:.6g}")
    print(f"average_current_ma={avg_ma:.6g}")
    if args.battery_mah is not None:
        usable_mah = args.battery_mah * args.usable_percent / 100.0
        hours = usable_mah / avg_ma if avg_ma > 0 else float("inf")
        print(f"usable_battery_mah={usable_mah:.6g}")
        print(f"estimated_life_hours={hours:.6g}")
        print(f"estimated_life_days={hours / 24.0:.6g}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
