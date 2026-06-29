---
name: esp-idf-code-style
description: Audit, review, and safely fix ESP-IDF C, C++, headers, and CMake code against Espressif's official coding style. Use for ESP-IDF style compliance checks, code review findings, formatting and naming cleanup, include and header organization, API documentation review, assertion usage, or behavior-preserving style fixes in ESP-IDF components and ESP-IDF-based projects.
---

# ESP-IDF Code Style

Use Espressif's guide as the authority and preserve program behavior. Treat style
as more than formatter output: naming, linkage, headers, comments, assertions,
class organization, CMake, and third-party boundaries require manual review.

## Select the operation

- **Verify**: inspect and run checks; return an assessment without editing.
- **Review**: report actionable findings with evidence and proposed fixes.
- **Fix**: patch applicable violations, format only in-scope code, and validate.
- **Write**: apply ESP-IDF style while creating or restructuring code.

Infer the operation from the request. Do not edit for review-only or verify-only
requests.

## Establish scope and authority

1. Identify the requested files, languages, component boundaries, generated
   files, vendored code, build commands, and relevant tests.
2. Read repository instructions and local style configurations before judging
   code.
3. Determine the target ESP-IDF version from the repository, environment, or
   user request. If none is available, use the current stable guide and state
   that assumption.
4. Exclude generated code, build output, submodules, and third-party sources
   unless explicitly requested. For third-party code, follow its upstream style.
5. Prefer version-matched repository formatter rules over a generic formatter
   profile. Report intentional local deviations instead of silently replacing
   them.
6. Read [references/official-style.md](references/official-style.md) before
   reviewing or changing code. Recheck the linked official guide when a rule is
   disputed, ambiguous, or likely to have changed.

Do not invent ESP-IDF requirements where the official guide is silent. Label
nearby-code consistency and general maintainability advice as recommendations.

## Run deterministic checks

Run the bundled read-only scanner for exact text-level signals:

```bash
python3 <skill-dir>/scripts/esp_idf_style_scan.py <paths...>
```

Use `--format json` when structured output helps. The scanner checks candidate
C, C++, header, and CMake files for CRLF endings, physical tabs, trailing
whitespace, lines over 120 characters, and missing final newlines. Treat tabs
and long lines as review signals because literals and readability exceptions
need human judgment. Never claim full compliance from scanner output alone.

Run repository-provided checks as well. In an ESP-IDF checkout, prefer its
configured pre-commit hook or version-matched `astyle_py` rules. Do not install
tools or copy a formatter profile from a different ESP-IDF release without
authorization.

## Perform the manual review

Review every applicable category in the reference:

- source-file linkage and names;
- indentation, whitespace, braces, comments, and line endings;
- typedefs, enums, and assertion semantics;
- public header guards, C++ linkage guards, and include grouping;
- C++ filenames, names, member ordering, and namespace spacing;
- CMake indentation, names, control statements, and line length;
- Doxygen/API documentation when upstream contribution requirements or the
  project's documentation policy make it applicable;
- formatter exclusions and third-party style boundaries.

Inspect declarations and definitions together. Assess symbol visibility and
names in context; do not mechanically rename public, ABI-bound, serialized,
generated, reflected, or externally consumed identifiers.

## Apply fixes safely

1. Record the baseline build or test result when practical.
2. Apply unambiguous text and layout fixes before naming or structural changes.
3. Keep changes scoped to requested files or touched regions when unrelated
   formatting drift exists.
4. Preserve behavior, API/ABI, linkage, evaluation order, side effects, timing,
   memory use, error handling, and license text unless the user explicitly
   authorizes a change.
5. Do not alter assertion expressions mechanically: calls inside `assert()` may
   have side effects, and `esp_err_t` checks have ESP-IDF-specific handling.
6. Do not add or rewrite copyright/SPDX headers based on style alone. Licensing
   requires provenance and legal context.
7. Run the version-matched formatter when available, then inspect its diff.
8. Build and run focused tests and configured linters. Inspect the final diff
   for churn and accidental semantic changes.

If a correct fix depends on API intent or compatibility policy, leave it as a
finding rather than guessing.

## Report results

Order findings by severity:

- **Error**: clear violation of an applicable explicit rule.
- **Warning**: recommendation, permitted exception, ambiguous applicability, or
  change that needs human judgment.
- **Note**: coverage limitation, excluded file, or local-policy conflict.

For each finding, include `file:line`, category, rule basis, explanation, and a
concrete fix. For fix requests, summarize changed files and validation results.
End with one assessment:

- **Pass**: no applicable violations found; state tool and manual coverage.
- **Pass with exceptions**: only documented exceptions or policy conflicts
  remain.
- **Fail**: applicable violations remain.
- **Inconclusive**: essential scope, version, tools, or build context is missing.

