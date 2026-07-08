#!/usr/bin/env python3
"""Find timer prescaler/compare candidates for an embedded timer."""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    prescaler: int
    compare: int
    actual_hz: float
    error_percent: float


def parse_prescalers(value: str) -> list[int]:
    return [int(item.strip(), 0) for item in value.split(",") if item.strip()]


def find_candidates(
    clock_hz: float,
    target_hz: float,
    prescalers: list[int],
    bits: int,
    zero_based: bool,
) -> list[Candidate]:
    max_compare = (1 << bits) - 1
    min_compare = 0 if zero_based else 1
    candidates: list[Candidate] = []

    for prescaler in prescalers:
        if prescaler <= 0:
            continue
        ideal_counts = clock_hz / (prescaler * target_hz)
        ideal_compare = ideal_counts - 1 if zero_based else ideal_counts
        for compare in {int(ideal_compare), int(ideal_compare) + 1, round(ideal_compare)}:
            if compare < min_compare or compare > max_compare:
                continue
            divisor_counts = compare + 1 if zero_based else compare
            actual = clock_hz / (prescaler * divisor_counts)
            error = 100.0 * (actual - target_hz) / target_hz
            candidates.append(Candidate(prescaler, compare, actual, error))

    unique = {(c.prescaler, c.compare): c for c in candidates}
    return sorted(unique.values(), key=lambda c: (abs(c.error_percent), c.prescaler, c.compare))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--clock-hz", type=float, required=True, help="Timer input clock in Hz")
    parser.add_argument("--target-hz", type=float, required=True, help="Desired interrupt/output frequency in Hz")
    parser.add_argument("--bits", type=int, default=16, help="Timer counter width, default: 16")
    parser.add_argument(
        "--prescalers",
        type=parse_prescalers,
        default=parse_prescalers("1,2,4,8,16,32,64,128,256,1024"),
        help="Comma-separated allowed prescalers, supports 0x values",
    )
    parser.add_argument(
        "--one-based",
        action="store_true",
        help="Use compare directly as divisor instead of compare + 1",
    )
    parser.add_argument("--limit", type=int, default=10, help="Number of rows to print")
    args = parser.parse_args()

    if args.clock_hz <= 0 or args.target_hz <= 0:
        parser.error("clock and target must be positive")
    if args.bits <= 0:
        parser.error("bits must be positive")

    candidates = find_candidates(
        args.clock_hz,
        args.target_hz,
        args.prescalers,
        args.bits,
        zero_based=not args.one_based,
    )
    if not candidates:
        print("No candidate fits the timer width and prescaler list.")
        return 1

    print(f"clock_hz={args.clock_hz:g} target_hz={args.target_hz:g} bits={args.bits}")
    print("assumption=" + ("one-based compare divisor" if args.one_based else "zero-based compare: divisor=compare+1"))
    print("prescaler compare actual_hz error_percent")
    for candidate in candidates[: args.limit]:
        print(
            f"{candidate.prescaler} {candidate.compare} "
            f"{candidate.actual_hz:.9g} {candidate.error_percent:+.6f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
