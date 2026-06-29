#!/usr/bin/env python3
"""Run practical Google-style checks over C and C++ source files."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable, Sequence


SOURCE_SUFFIXES = {
    ".c",
    ".cc",
    ".cpp",
    ".cxx",
    ".c++",
    ".cu",
    ".h",
    ".hh",
    ".hpp",
    ".hxx",
    ".h++",
}
HEADER_SUFFIXES = {".h", ".hh", ".hpp", ".hxx", ".h++"}
SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".cache",
    ".idea",
    ".vscode",
    "bazel-bin",
    "bazel-out",
    "bazel-testlogs",
    "build",
    "cmake-build-debug",
    "cmake-build-release",
    "node_modules",
    "third_party",
    "vendor",
}
USING_NAMESPACE_RE = re.compile(r"^\s*using\s+namespace\s+[\w:]+\s*;")
IFNDEF_RE = re.compile(r"^\s*#\s*ifndef\s+([A-Za-z_][A-Za-z0-9_]*)")
DEFINE_RE = re.compile(r"^\s*#\s*define\s+([A-Za-z_][A-Za-z0-9_]*)")


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Check C/C++ files with baseline checks plus clang-format and "
            "cpplint when available."
        )
    )
    parser.add_argument(
        "paths",
        nargs="+",
        type=Path,
        help="source files or directories to inspect",
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="apply clang-format Google style and remove trailing whitespace",
    )
    parser.add_argument(
        "--skip-cpplint",
        action="store_true",
        help="do not run cpplint even when it is installed",
    )
    parser.add_argument(
        "--require-clang-format",
        action="store_true",
        help="fail when clang-format is unavailable",
    )
    return parser.parse_args(argv)


def source_files(paths: Iterable[Path]) -> tuple[list[Path], list[str]]:
    found: set[Path] = set()
    errors: list[str] = []
    for raw_path in paths:
        path = raw_path.expanduser()
        if not path.exists():
            errors.append(f"{path}: path does not exist")
            continue
        if path.is_file():
            if path.suffix.lower() in SOURCE_SUFFIXES:
                found.add(path.resolve())
            else:
                errors.append(f"{path}: unsupported source-file extension")
            continue
        for candidate in path.rglob("*"):
            if any(part in SKIP_DIRS for part in candidate.parts):
                continue
            if candidate.is_file() and candidate.suffix.lower() in SOURCE_SUFFIXES:
                found.add(candidate.resolve())
    return sorted(found), errors


def read_lines(path: Path) -> list[str] | None:
    try:
        return path.read_text(encoding="utf-8").splitlines(keepends=True)
    except UnicodeDecodeError:
        print(f"ERROR {path}: file is not valid UTF-8")
        return None
    except OSError as error:
        print(f"ERROR {path}: cannot read file: {error}")
        return None


def remove_trailing_whitespace(path: Path, lines: list[str]) -> bool:
    cleaned: list[str] = []
    changed = False
    for line in lines:
        body = line.rstrip("\r\n")
        ending = line[len(body) :]
        stripped = body.rstrip(" \t")
        changed |= stripped != body
        cleaned.append(stripped + ending)
    if changed:
        path.write_text("".join(cleaned), encoding="utf-8")
    return changed


def baseline_check(path: Path, fix: bool) -> tuple[int, int]:
    lines = read_lines(path)
    if lines is None:
        return 1, 0
    if fix and remove_trailing_whitespace(path, lines):
        print(f"FIXED {path}: removed trailing whitespace")
        lines = read_lines(path) or []

    errors = 0
    warnings = 0
    for number, line in enumerate(lines, 1):
        content = line.rstrip("\r\n")
        if content.endswith((" ", "\t")):
            print(f"ERROR {path}:{number}: trailing whitespace")
            errors += 1
        if "\t" in content:
            print(f"ERROR {path}:{number}: tab character; use spaces")
            errors += 1
        if len(content) > 80:
            print(
                f"WARN  {path}:{number}: {len(content)} columns; "
                "review the guide's 80-column exceptions"
            )
            warnings += 1
        if path.suffix.lower() != ".c" and USING_NAMESPACE_RE.search(content):
            print(f"ERROR {path}:{number}: using-directive is forbidden")
            errors += 1

    if path.suffix.lower() in HEADER_SUFFIXES:
        header_errors, header_warnings = check_header_guard(path, lines)
        errors += header_errors
        warnings += header_warnings
    return errors, warnings


def check_header_guard(path: Path, lines: Sequence[str]) -> tuple[int, int]:
    significant = [
        (number, line)
        for number, line in enumerate(lines, 1)
        if line.strip() and not line.lstrip().startswith(("//", "/*", "*"))
    ]
    for number, line in significant[:12]:
        if line.strip() == "#pragma once":
            print(
                f"WARN  {path}:{number}: strict Google style uses a #define "
                "guard, not #pragma once"
            )
            return 0, 1

    guard_name: str | None = None
    guard_line = 1
    for number, line in significant[:12]:
        match = IFNDEF_RE.match(line)
        if match:
            guard_name = match.group(1)
            guard_line = number
            break
    if guard_name is None:
        print(f"WARN  {path}:1: no #ifndef header guard found near file start")
        return 0, 1

    has_matching_define = any(
        DEFINE_RE.match(line) and DEFINE_RE.match(line).group(1) == guard_name
        for _, line in significant[:16]
    )
    warnings = 0
    if not has_matching_define:
        print(
            f"ERROR {path}:{guard_line}: guard {guard_name} has no matching "
            "#define near file start"
        )
        return 1, 0
    if not guard_name.endswith("_H_"):
        print(
            f"WARN  {path}:{guard_line}: guard {guard_name} should be derived "
            "from the full path and end in _H_"
        )
        warnings += 1
    return 0, warnings


def run_command(command: Sequence[str]) -> int:
    try:
        completed = subprocess.run(command, check=False)
    except OSError as error:
        print(f"ERROR could not run {command[0]}: {error}")
        return 1
    return completed.returncode


def run_clang_format(files: Sequence[Path], fix: bool) -> tuple[int, bool]:
    executable = shutil.which("clang-format")
    if executable is None:
        print("SKIP  clang-format: executable not found")
        return 0, False
    command = [executable, "-style=Google"]
    if fix:
        command.append("-i")
    else:
        command.extend(["--dry-run", "--Werror"])
    command.extend(str(path) for path in files)
    result = run_command(command)
    if result:
        action = "formatting failed" if fix else "format violations found"
        print(f"ERROR clang-format: {action}")
    else:
        action = "applied Google formatting" if fix else "Google formatting passed"
        print(f"PASS  clang-format: {action}")
    return int(result != 0), True


def run_cpplint(files: Sequence[Path], skip: bool) -> tuple[int, bool]:
    if skip:
        print("SKIP  cpplint: disabled by command line")
        return 0, False
    executable = shutil.which("cpplint")
    if executable is None:
        print("SKIP  cpplint: executable not found")
        return 0, False
    result = run_command([executable, "--quiet", *(str(path) for path in files)])
    if result:
        print("ERROR cpplint: violations or tool errors found")
    else:
        print("PASS  cpplint")
    return int(result != 0), True


def main(argv: Sequence[str]) -> int:
    args = parse_args(argv)
    files, path_errors = source_files(args.paths)
    for error in path_errors:
        print(f"ERROR {error}")
    if not files:
        print("ERROR no supported C/C++ source files found")
        return 2

    print(f"INFO  checking {len(files)} source file(s)")
    errors = len(path_errors)
    warnings = 0
    for path in files:
        file_errors, file_warnings = baseline_check(path, args.fix)
        errors += file_errors
        warnings += file_warnings

    format_errors, has_clang_format = run_clang_format(files, args.fix)
    errors += format_errors
    cpplint_errors, _ = run_cpplint(files, args.skip_cpplint)
    errors += cpplint_errors

    if args.require_clang_format and not has_clang_format:
        print("ERROR clang-format is required but unavailable")
        errors += 1

    print(f"SUMMARY errors={errors} warnings={warnings} files={len(files)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
