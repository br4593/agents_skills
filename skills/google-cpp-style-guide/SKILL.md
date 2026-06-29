---
name: google-cpp-style-guide
description: Review, verify, and safely fix C++ and C source code against the current Google C++ Style Guide. Use for Google-style compliance audits, code reviews, formatting and naming checks, header/include organization, API and class structure review, modernization within the guide's supported C++ version, or behavior-preserving style cleanup of .c, .cc, .cpp, .cxx, .h, .hh, .hpp, and .hxx files. Apply the documented shared-rule adaptation to C without presenting it as an official Google C standard.
---

# Google C/C++ Style Guide

Use the official guide as the authority:
https://google.github.io/styleguide/cppguide.html

Treat the guide as a readability and design standard, not merely a formatter
profile. Optimize for readers, preserve behavior, and keep changes scoped.

## Select the operation

- **Verify**: inspect and run checks; return a pass/fail assessment without edits.
- **Review**: report findings with evidence, severity, and proposed fixes.
- **Fix**: inspect, patch violations, format affected files, and validate behavior.
- **Structure new code**: organize new files and declarations according to the
  guide from the start.

Infer the operation from the request. Do not edit during a review-only or
verify-only request.

## Establish scope

1. Identify the language, requested files, build system, test commands, C++
   standard, and generated or vendored code.
2. Read repository instructions and existing formatter/linter configuration.
3. Exclude generated files, third-party code, build outputs, submodules, and
   files outside the requested scope unless explicitly included.
4. Prefer the project's documented constraints where they intentionally differ.
   State each conflict with strict Google style rather than silently overriding
   it.
5. For C++, consult [references/review-checklist.md](references/review-checklist.md).
   Read the current official guide when a rule is ambiguous, disputed, or likely
   to have changed.
6. For C, also read [references/c-adaptation.md](references/c-adaptation.md).

## Run deterministic checks

Use the bundled checker for an initial signal:

```bash
python3 <skill-dir>/scripts/google_style_check.py <paths...>
```

Use `--fix` only when edits are authorized. It applies `clang-format` with the
built-in Google style and removes trailing whitespace; it does not perform
semantic refactors.

```bash
python3 <skill-dir>/scripts/google_style_check.py --fix <paths...>
```

The checker uses `clang-format` and `cpplint` when installed and always performs
small baseline checks. Treat line-length and header-guard diagnostics as review
signals because legitimate exceptions exist. Do not claim full compliance from
tool output alone. If tools are unavailable, report the reduced verification
coverage.

Also run project-provided linters. Run configured `clang-tidy` checks when a
compilation database and project configuration are already available; do not
invent a generic `clang-tidy` policy and call it Google style.

## Perform the manual review

Review every applicable checklist category, including semantic rules that
formatters cannot prove. Follow these principles:

- Distinguish explicit requirements from preferences and context-dependent
  guidance.
- Check declarations and definitions together, including public API effects.
- Confirm ownership, lifetime, conversion, global-state, and portability rules;
  these can affect correctness.
- Verify headers are self-contained and include what they use.
- Assess names in context; do not mechanically rename public APIs or serialized,
  reflected, generated, ABI-bound, or externally consumed symbols.
- Respect documented exceptions and existing nonconforming code rules.
- Avoid unrelated cleanup.

## Apply fixes safely

1. Record the baseline build/test result when practical.
2. Apply mechanical changes first: whitespace, layout, include groups, and
   comments.
3. Apply semantic or structural changes one rule at a time. Preserve behavior,
   public interfaces, ABI, ownership, evaluation order, and error handling
   unless the user explicitly authorizes changes.
4. Do not convert casts, ownership types, globals, macros, exceptions, or output
   parameters mechanically; inspect semantics first.
5. Format only in-scope files. Prefer touched files or touched regions when the
   repository contains unrelated formatting drift.
6. Build and run the most relevant tests and linters after editing.
7. Inspect the final diff for churn and accidental behavior changes.

Do not make speculative fixes when the correct change depends on product or API
intent. Report them as findings.

## Report results

List findings before a summary, ordered by severity:

- **Error**: violates an applicable explicit rule.
- **Warning**: violates a preference, has an exception, or needs human judgment.
- **Note**: coverage limitation, local-policy conflict, or optional improvement.

For each finding include `file:line`, the rule/category, a concise explanation,
and a concrete fix. For fix requests, summarize changed files and validation
commands/results. Use one of these final assessments:

- **Pass**: no applicable violations found, with manual and tool coverage stated.
- **Pass with exceptions**: only documented exceptions or project-policy
  conflicts remain.
- **Fail**: unresolved applicable violations remain.
- **Inconclusive**: essential files, tools, build context, or rule context were
  unavailable.

Never describe C code as certified against an official Google C style guide;
label the result **Google C++ shared-rule adaptation for C**.
