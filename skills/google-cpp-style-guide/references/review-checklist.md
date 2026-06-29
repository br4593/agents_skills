# Google C++ review checklist

This is a compact review map, not a substitute for the official guide. The
official guide at https://google.github.io/styleguide/cppguide.html is
authoritative and may change. This map was checked against it on 2026-06-29,
when the target language version was C++20.

## Contents

- [Precedence and interpretation](#precedence-and-interpretation)
- [Files and headers](#files-and-headers)
- [Scope and lifetime](#scope-and-lifetime)
- [Classes and functions](#classes-and-functions)
- [Language features](#language-features)
- [Naming and comments](#naming-and-comments)
- [Formatting](#formatting)
- [Automation limits](#automation-limits)

## Precedence and interpretation

- Separate mandatory wording from recommendations and allowed exceptions.
- Prefer readable, unsurprising, maintainable code and local consistency.
- Do not modernize beyond the guide's current C++ target or project toolchain.
- Avoid broad rewrites of existing nonconforming code; make touched code better
  without creating inconsistency or excessive churn.
- Permit a documented rule exception only with a concrete technical reason.

## Files and headers

- Give a `.cc` file an associated `.h` file except for recognized cases such as
  tests and small programs containing only `main()`.
- Make each header self-contained. Include its dependencies directly.
- Use a full-path-derived `#define` guard ending in `_H_`; do not substitute
  `#pragma once` for a strict Google review.
- Keep public inline definitions short. Put longer implementation outside the
  public declaration and make header definitions ODR-safe.
- Avoid forward declarations when direct inclusion is practical. Never forward
  declare entities not owned by the project or declarations in `std`.
- Order includes as: related header, C/system `.h` headers, C++ standard
  headers, other library headers, then project headers. Separate groups and
  alphabetize within them.
- Use project-root-relative quoted paths for project headers and the required
  delimiter style for standard, system, and special third-party headers.

## Scope and lifetime

- Put code in an appropriately unique named namespace. Do not use
  `using namespace`; do not use inline namespaces.
- Use unnamed namespaces or `static` for internal linkage in `.cc` files, not
  headers.
- Keep declarations in the narrowest useful scope and initialize variables at
  declaration.
- Scrutinize namespace-scope, class-static, `thread_local`, and function-static
  objects for initialization-order, destruction, and thread-safety hazards.
- Allow static-storage objects only under the guide's lifetime and
  destructibility rules; prefer constant initialization.
- Avoid mutable global state.

## Classes and functions

- Keep constructors free of avoidable complex work and virtual dispatch.
- Mark single-argument conversion constructors `explicit`; inspect conversion
  operators and implicit conversions for surprise.
- Make copy/move support explicit and coherent. Delete unsupported operations.
- Use `struct` for passive data and `class` for types with invariants.
- Prefer composition to inheritance. Use public inheritance only for a genuine
  is-a relationship; mark overrides with exactly one of `override` or `final`.
- Overload operators only when the meaning is unsurprising and the type owns the
  operation. Avoid user-defined literals.
- Group declarations in a consistent logical order, generally public before
  protected before private.
- Prefer return values to output parameters. Make input/output and optionality
  evident in parameter types.
- Keep functions short and focused. Use overloads only when readers can
  understand behavior at the call site.
- Avoid default arguments on virtual functions and where call-site meaning or
  migration safety suffers.

## Language features

- Express ownership explicitly, normally with values or smart pointers. Use raw
  pointers for non-owning relationships.
- Use rvalue references primarily for move operations, forwarding, and
  move-aware overloads where their purpose is clear.
- Use exceptions, RTTI, streams, and other features according to the precise
  current guide and project environment; do not infer a blanket rule from old
  Google-style summaries.
- Prefer C++ casts and brace initialization for checked arithmetic conversion.
  Avoid C-style casts except the guide's narrow allowed cases.
- Use `const`, `constexpr`, `constinit`, and related features where they clarify
  invariants and satisfy the guide; avoid meaningless const decoration.
- Use `int` for ordinary integers and exact-width integer types when size
  matters. Audit signed/unsigned conversions and overflow.
- Avoid macros where language constructs work. Parenthesize macro parameters,
  use unique names, and account for repeated evaluation.
- Use `nullptr` for pointers and a character literal for null characters.
- Prefer preincrement when the result is unused.
- Use type deduction only when the type remains clear or avoiding repetition
  materially helps. Do not hide ownership or important conversions.
- Keep lambdas short and explicit about captures; avoid default capture when
  lifetime or ownership could be unclear.
- Restrict template metaprogramming, concepts, constraints, modules, coroutines,
  extensions, and third-party dependencies according to their current guide
  sections and project portability requirements.
- Use fallthrough annotations and exhaustive/default handling in switches as
  appropriate. Use inclusive language in identifiers and comments.

## Naming and comments

- Use lowercase filenames with underscores or dashes consistently. Use `.cc`
  for C++ source, `.h` for headers, and `.inc` only for files intentionally
  included textually at a specific point.
- Use `CamelCase` for types, aliases, concepts, and template parameters.
- Use `snake_case` for ordinary variables and data members with a trailing
  underscore for class data members.
- Use `kCamelCase` for constants with static storage duration or otherwise
  significant immutable values under the guide's rule.
- Use `CamelCase` for ordinary functions and lower-case accessors when they
  directly expose a variable-like property.
- Use lowercase namespace names and `ALL_CAPS` for macro names.
- Choose descriptive names proportional to scope; avoid obscure abbreviations.
- Apply documented naming exceptions for external APIs, generated code,
  standard-compatible interfaces, and required local conventions.
- Use `//` comments normally. Explain intent, invariants, ownership, thread
  safety, and non-obvious choices rather than restating syntax.
- Document public types and functions at their declarations. Keep implementation
  details near definitions.
- Write actionable `TODO` comments in the current guide's required form.
- Use correct punctuation, spelling, and grammar.

## Formatting

- Use spaces only and indent by 2 spaces.
- Keep lines at 80 columns except for the guide's explicit readability and
  unbreakable-content exceptions.
- Use UTF-8 and follow restrictions for non-ASCII text and identifiers.
- Put return type and function name on one line when possible; wrap parameters
  and arguments consistently.
- Follow Google brace, loop, branch, initializer-list, pointer/reference,
  boolean-expression, return-value, and preprocessor layout.
- Format classes with one-space access-specifier indentation and members one
  additional space beyond that.
- Do not indent namespace contents.
- Use horizontal whitespace to expose structure and restrained vertical
  whitespace; avoid trailing spaces and excessive blank lines.
- Use `clang-format` with Google style as a mechanical baseline, then inspect
  cases where formatting choices or guide exceptions require judgment.

## Automation limits

`clang-format` checks layout, not API design, lifetime, ownership, naming
meaning, include sufficiency, or justified exceptions. `cpplint` is useful but
does not encode every current rule and can produce false positives. A valid
review combines tools, compilation/tests, and manual inspection.
