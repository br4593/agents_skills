# C adaptation

Google publishes an official C++ guide but no separate comprehensive C language
style guide on its index at https://google.github.io/styleguide/. Apply this
profile to C as an explicit, practical adaptation; never imply that it is an
official Google C standard.

## Apply directly

- Two-space indentation, spaces instead of tabs, restrained blank lines, and the
  80-column rule with documented readability exceptions.
- Lowercase source/header filenames, self-contained headers, full-path-derived
  `#define` guards, direct includes, grouped/alphabetized includes, and no
  reliance on transitive inclusion.
- Narrow variable scope, initialization at declaration where C semantics allow,
  limited mutable global state, internal linkage for file-private symbols, and
  clear ownership/lifetime documentation.
- Exact-width integer types when width matters; explicit signedness and overflow
  review; portable standard C unless the project documents extensions.
- Avoid function-like macros when functions or constants work. Parenthesize
  macro parameters and the complete expansion, prevent repeated evaluation, and
  use `ALL_CAPS` names.
- Clear comments, actionable TODOs, inclusive terminology, and behavior-focused
  documentation.
- Google brace/whitespace layout where `clang-format -style=Google` supports C.

## Adapt deliberately

- Use `.c` and `.h`; do not create a `.cc` companion for C.
- C has no namespaces. Prevent global collisions with a short project/module
  prefix on externally linked identifiers. Use `static` for file-private
  functions and objects.
- C has no classes, constructors, references, overloads, templates, exceptions,
  or C++ casts. Mark those checklist sections not applicable.
- Prefer `lower_snake_case` for C functions and variables and `CamelCase` for
  typedef names only if that matches the project. If the user explicitly wants
  literal Google C++ naming, use `CamelCase` function names and disclose the
  choice. Naming in C must prioritize existing public API and project
  consistency.
- Use `NULL` for null pointers when required by the project's C standard and
  established convention; use `'\0'` for the null character. `nullptr` is a C++
  rule and is not available in C before C23.
- Use C casts only when conversion is necessary and safe; there is no C++ cast
  syntax. Review narrowing, qualifier removal, alignment, and pointer
  provenance.
- Replace C++ RAII guidance with explicit acquire/release pairing and a clear,
  auditable cleanup path. A `goto cleanup` pattern can be appropriate in C.
- For headers consumed by both languages, add a correctly scoped `extern "C"`
  block guarded by `#ifdef __cplusplus`.

## Report

Label the assessment **Google C++ shared-rule adaptation for C**. Separate:

1. shared rules applied directly,
2. C-specific adaptations,
3. non-applicable C++ rules, and
4. project conventions that take precedence.
