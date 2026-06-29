#!/usr/bin/env python3
"""Read-only baseline scanner for unambiguous ESP-IDF text-style signals."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Sequence


SOURCE_SUFFIXES = {
    ".c",
    ".cc",
    ".cpp",
    ".cxx",
    ".h",
    ".hh",
    ".hpp",
    ".hxx",
    ".cmake",
}
SKIP_DIRS = {
    ".git",
    ".idea",
    ".vscode",
    "__pycache__",
    "build",
    "dist",
    "managed_components",
    "node_modules",
}


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    column: int
    severity: str
    code: str
    message: str


def is_candidate(path: Path) -> bool:
    return path.is_file() and (
        path.name == "CMakeLists.txt" or path.suffix.lower() in SOURCE_SUFFIXES
    )


def iter_candidates(inputs: Sequence[str]) -> Iterable[Path]:
    seen: set[Path] = set()
    for raw_path in inputs:
        path = Path(raw_path)
        if not path.exists():
            raise FileNotFoundError(raw_path)
        candidates = [path] if path.is_file() else path.rglob("*")
        for candidate in candidates:
            if any(part in SKIP_DIRS for part in candidate.parts):
                continue
            if is_candidate(candidate):
                resolved = candidate.resolve()
                if resolved not in seen:
                    seen.add(resolved)
                    yield candidate


def scan_file(path: Path) -> list[Finding]:
    data = path.read_bytes()
    display_path = str(path)
    findings: list[Finding] = []

    if b"\r\n" in data or b"\r" in data:
        findings.append(
            Finding(
                display_path,
                1,
                1,
                "error",
                "IDF001",
                "Use LF line endings; CRLF or CR bytes found.",
            )
        )

    lines = data.splitlines()
    for line_number, raw_line in enumerate(lines, start=1):
        tab_column = raw_line.find(b"\t")
        if tab_column >= 0:
            findings.append(
                Finding(
                    display_path,
                    line_number,
                    tab_column + 1,
                    "warning",
                    "IDF002",
                    "Physical tab found; verify it is not indentation or alignment.",
                )
            )

        stripped = raw_line.rstrip(b" \t")
        if stripped != raw_line:
            findings.append(
                Finding(
                    display_path,
                    line_number,
                    len(stripped) + 1,
                    "error",
                    "IDF003",
                    "Trailing whitespace.",
                )
            )

        try:
            text = raw_line.decode("utf-8")
        except UnicodeDecodeError:
            text = raw_line.decode("utf-8", errors="replace")
        if len(text) > 120:
            findings.append(
                Finding(
                    display_path,
                    line_number,
                    121,
                    "warning",
                    "IDF004",
                    f"Line is {len(text)} characters; review the 120-character limit.",
                )
            )

    if data and not data.endswith(b"\n"):
        findings.append(
            Finding(
                display_path,
                len(lines),
                len(lines[-1]) + 1 if lines else 1,
                "warning",
                "IDF005",
                "Missing final newline.",
            )
        )

    return findings


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scan C, C++, header, and CMake files for ESP-IDF text-style signals."
    )
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text)",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    try:
        files = list(iter_candidates(args.paths))
    except FileNotFoundError as error:
        print(f"error: path does not exist: {error}", file=sys.stderr)
        return 2

    findings = [
        finding for path in files for finding in scan_file(path)
    ]

    if args.format == "json":
        print(
            json.dumps(
                {
                    "files_scanned": len(files),
                    "findings": [asdict(finding) for finding in findings],
                },
                indent=2,
            )
        )
    else:
        for finding in findings:
            print(
                f"{finding.path}:{finding.line}:{finding.column}: "
                f"{finding.severity}: {finding.code} {finding.message}"
            )
        print(f"Scanned {len(files)} file(s); found {len(findings)} issue(s).")

    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

