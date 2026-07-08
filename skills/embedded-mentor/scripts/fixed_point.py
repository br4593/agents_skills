#!/usr/bin/env python3
"""Suggest fixed-point integer/fraction bit allocation for a signed value range."""

from __future__ import annotations

import argparse
import math


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min", dest="min_value", type=float, required=True, help="Minimum represented value")
    parser.add_argument("--max", dest="max_value", type=float, required=True, help="Maximum represented value")
    parser.add_argument("--bits", type=int, default=32, help="Total storage bits")
    parser.add_argument("--signed", action="store_true", help="Use signed representation")
    parser.add_argument("--resolution", type=float, default=None, help="Desired value resolution")
    args = parser.parse_args()

    if args.bits <= 0:
        parser.error("bits must be positive")
    if args.max_value < args.min_value:
        parser.error("max must be >= min")

    max_abs = max(abs(args.min_value), abs(args.max_value))
    sign_bits = 1 if args.signed else 0
    if args.signed:
        integer_bits = 1 if max_abs < 1 else math.ceil(math.log2(max_abs + 1e-15)) + 1
    else:
        if args.min_value < 0:
            parser.error("unsigned representation cannot include negative min")
        integer_bits = 1 if args.max_value < 1 else math.ceil(math.log2(args.max_value + 1e-15))

    fraction_bits = args.bits - integer_bits
    if fraction_bits < 0:
        print("fits=false")
        print(f"required_integer_bits={integer_bits}")
        print(f"available_bits={args.bits}")
        return 1

    step = 2.0 ** (-fraction_bits)
    max_quantization_error = step / 2.0
    scale = 1 << fraction_bits

    print("fits=true")
    print(f"signed={str(args.signed).lower()}")
    print(f"total_bits={args.bits}")
    print(f"integer_bits_including_sign={integer_bits}")
    print(f"fraction_bits={fraction_bits}")
    print(f"scale={scale}")
    print(f"step={step:.12g}")
    print(f"max_quantization_error={max_quantization_error:.12g}")
    if args.resolution is not None:
        print(f"meets_resolution={str(step <= args.resolution).lower()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
