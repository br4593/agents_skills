#!/usr/bin/env python3
"""Find embedded-firmware review candidates without claiming they are bugs."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


SOURCE_SUFFIXES = {".c", ".h", ".cc", ".hh", ".cpp", ".hpp", ".cxx", ".hxx"}
IGNORED_DIRS = {
    ".git",
    ".svn",
    ".hg",
    "build",
    "out",
    "dist",
    "vendor",
    "third_party",
    "external",
    "generated",
}


@dataclass(frozen=True)
class Finding:
    severity: str
    rule: str
    path: str
    line: int
    message: str
    excerpt: str


LINE_RULES = [
    (
        "high",
        "unbounded-string-write",
        re.compile(r"\b(?:gets|strcpy|strcat|sprintf|vsprintf)\s*\("),
        "Unbounded string operation can corrupt memory; prove the destination bound or use a bounded design.",
    ),
    (
        "medium",
        "dynamic-allocation",
        re.compile(r"\b(?:malloc|calloc|realloc|free)\s*\(|\bnew\s+(?!\()|\bdelete\b"),
        "Dynamic allocation needs a bounded lifetime, fragmentation, failure, and determinism analysis.",
    ),
    (
        "medium",
        "empty-busy-wait",
        re.compile(r"\b(?:while|for)\s*\([^)]*\)\s*;\s*(?://.*)?$"),
        "Empty busy-wait needs a timeout, watchdog, power, and compiler-optimization review.",
    ),
    (
        "low",
        "formatted-io",
        re.compile(r"\b(?:printf|fprintf|snprintf|scanf|sscanf|iostream)\b"),
        "Formatted I/O may add large code, stack, timing, and reentrancy costs; verify it is appropriate here.",
    ),
    (
        "low",
        "floating-math-library",
        re.compile(r"\b(?:sin|cos|tan|asin|acos|atan|sqrt|pow|exp|log|floor|ceil)\s*\("),
        "Math-library use may pull floating-point code; inspect the map file and target FPU support.",
    ),
    (
        "medium",
        "signed-shift-mask",
        re.compile(r"(?<![A-Za-z0-9_])1\s*<<"),
        "Use a width-appropriate unsigned mask and prove the shift count is in range.",
    ),
    (
        "low",
        "raw-memory-address",
        re.compile(r"\(\s*(?:volatile\s+)?(?:u?int(?:8|16|32|64)_t|void)\s*\*\s*\)\s*0x[0-9A-Fa-f]+"),
        "Raw address access should be isolated and checked against the exact memory map.",
    ),
    (
        "low",
        "interrupt-mask",
        re.compile(r"\b(?:__disable_irq|__enable_irq|cli|sei|taskENTER_CRITICAL|taskEXIT_CRITICAL)\b"),
        "Review critical-section scope, nesting, prior-state restoration, and worst-case interrupt latency.",
    ),
]

ISR_NAME = re.compile(
    r"\b(?P<name>[A-Za-z_][A-Za-z0-9_]*(?:IRQHandler|IRQ_Handler|_ISR|Isr|ISR|isr))\s*\([^;{}]*\)\s*\{"
)
ISR_UNSAFE_CALL = re.compile(
    r"\b(?:printf|fprintf|sprintf|snprintf|scanf|malloc|calloc|realloc|free|"
    r"sleep|usleep|DelayMs|delay|vTaskDelay|mutex_lock|pthread_mutex_lock)\s*\("
)


def discover(paths: Iterable[Path], include_vendor: bool) -> list[Path]:
    files: set[Path] = set()
    for path in paths:
        if path.is_file() and path.suffix.lower() in SOURCE_SUFFIXES:
            files.add(path)
            continue
        if not path.is_dir():
            continue
        for candidate in path.rglob("*"):
            if not candidate.is_file() or candidate.suffix.lower() not in SOURCE_SUFFIXES:
                continue
            if not include_vendor and any(part in IGNORED_DIRS for part in candidate.parts):
                continue
            files.add(candidate)
    return sorted(files)


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def excerpt_at(lines: list[str], number: int) -> str:
    if number < 1 or number > len(lines):
        return ""
    return lines[number - 1].strip()[:240]


def find_function_end(text: str, opening_brace: int) -> int:
    depth = 0
    state = "code"
    i = opening_brace
    while i < len(text):
        pair = text[i : i + 2]
        char = text[i]
        if state == "code":
            if pair == "//":
                state = "line_comment"
                i += 2
                continue
            if pair == "/*":
                state = "block_comment"
                i += 2
                continue
            if char == '"':
                state = "string"
            elif char == "'":
                state = "char"
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    return i + 1
        elif state == "line_comment":
            if char == "\n":
                state = "code"
        elif state == "block_comment":
            if pair == "*/":
                state = "code"
                i += 2
                continue
        elif state in {"string", "char"}:
            if char == "\\":
                i += 2
                continue
            if (state == "string" and char == '"') or (state == "char" and char == "'"):
                state = "code"
        i += 1
    return len(text)


def audit_file(path: Path) -> list[Finding]:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        print(f"warning: cannot read {path}: {error}", file=sys.stderr)
        return []

    lines = text.splitlines()
    findings: list[Finding] = []
    for number, line in enumerate(lines, start=1):
        code = line.split("//", 1)[0]
        for severity, rule, pattern, message in LINE_RULES:
            if pattern.search(code):
                findings.append(
                    Finding(severity, rule, str(path), number, message, line.strip()[:240])
                )

    for function in ISR_NAME.finditer(text):
        opening_brace = text.find("{", function.start(), function.end())
        end = find_function_end(text, opening_brace)
        body = text[opening_brace:end]
        for call in ISR_UNSAFE_CALL.finditer(body):
            offset = opening_brace + call.start()
            number = line_number(text, offset)
            findings.append(
                Finding(
                    "high",
                    "isr-unsafe-call",
                    str(path),
                    number,
                    f"Likely ISR {function.group('name')} calls an operation that may block, allocate, format I/O, or be non-reentrant.",
                    excerpt_at(lines, number),
                )
            )
    return findings


def sort_key(finding: Finding) -> tuple[int, str, int, str]:
    rank = {"high": 0, "medium": 1, "low": 2}
    return (rank[finding.severity], finding.path, finding.line, finding.rule)


def print_markdown(findings: list[Finding], scanned: int) -> None:
    print(f"# Firmware audit\n\nScanned {scanned} source files; found {len(findings)} review candidates.")
    if not findings:
        return
    print("\nThese are heuristic candidates, not confirmed defects.\n")
    for finding in findings:
        print(
            f"- **{finding.severity.upper()} `{finding.rule}`** "
            f"`{finding.path}:{finding.line}` — {finding.message}\n"
            f"  - `{finding.excerpt}`"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scan C/C++ firmware for candidates requiring embedded-specific review."
    )
    parser.add_argument("paths", nargs="+", type=Path, help="Source files or directories")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--include-vendor", action="store_true", help="Include common vendor directories")
    parser.add_argument(
        "--fail-on",
        choices=("never", "high", "medium", "low"),
        default="never",
        help="Return status 1 when a finding at or above this severity exists",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    files = discover(args.paths, args.include_vendor)
    findings = sorted(
        (finding for path in files for finding in audit_file(path)),
        key=sort_key,
    )

    if args.format == "json":
        print(json.dumps({"scanned_files": len(files), "findings": [asdict(item) for item in findings]}, indent=2))
    else:
        print_markdown(findings, len(files))

    if args.fail_on == "never":
        return 0
    threshold = {"high": 0, "medium": 1, "low": 2}[args.fail_on]
    return int(any({"high": 0, "medium": 1, "low": 2}[item.severity] <= threshold for item in findings))


if __name__ == "__main__":
    raise SystemExit(main())
