#!/usr/bin/env python3
"""Summarize common GNU linker map-file section and symbol sizes."""

from __future__ import annotations

import argparse
import re
from collections import defaultdict


SECTION_RE = re.compile(r"^\s*(\.[A-Za-z0-9_.$]+)\s+0x[0-9A-Fa-f]+\s+(0x[0-9A-Fa-f]+|\d+)")
SYMBOL_RE = re.compile(r"^\s*(\.[A-Za-z0-9_.$]+)\s+0x[0-9A-Fa-f]+\s+(0x[0-9A-Fa-f]+|\d+)\s+(.+)$")


def parse_size(value: str) -> int:
    return int(value, 0)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map_file")
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()

    section_totals: dict[str, int] = defaultdict(int)
    symbols: list[tuple[int, str, str]] = []

    with open(args.map_file, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            section_match = SECTION_RE.match(line)
            if section_match:
                section_totals[section_match.group(1)] += parse_size(section_match.group(2))
            symbol_match = SYMBOL_RE.match(line)
            if symbol_match:
                section = symbol_match.group(1)
                size = parse_size(symbol_match.group(2))
                name = symbol_match.group(3).strip()
                if size > 0 and name:
                    symbols.append((size, section, name))

    if not section_totals:
        print("No GNU-style section sizes found. Map format may need a custom parser.")
        return 1

    print("section bytes")
    for section, size in sorted(section_totals.items(), key=lambda item: item[1], reverse=True):
        print(f"{section} {size}")

    print()
    print("largest_entries bytes section name")
    for size, section, name in sorted(symbols, reverse=True)[: args.limit]:
        print(f"{size} {section} {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
