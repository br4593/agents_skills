# Official ESP-IDF style reference

This reference summarizes rules for audit work; the linked Espressif
documentation remains authoritative.

Verified against ESP-IDF stable v6.0.2 and latest/master documentation on
2026-06-29:

- [ESP-IDF stable style guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/contribute/style-guide.html)
- [ESP-IDF latest style guide](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/contribute/style-guide.html)
- [Documenting code](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/contribute/documenting-code.html)
- [Install the ESP-IDF pre-commit hook](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/contribute/install-pre-commit-hook.html)
- [Copyright header guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/contribute/copyright-guide.html)
- [v6.0.2 Astyle rules](https://github.com/espressif/esp-idf/blob/v6.0.2/tools/ci/astyle-rules.yml)
- [v6.0.2 EditorConfig](https://github.com/espressif/esp-idf/blob/v6.0.2/.editorconfig)

## Scope and interpretation

- Apply the target branch's guide and checked-in tooling when reviewing a
  versioned ESP-IDF checkout.
- Apply the third-party project's existing style when modifying vendored or
  upstream code embedded in ESP-IDF.
- The guide explicitly permits bending simple rules when readability,
  maintainability, or robustness requires it. Record the exception.
- The official `Structure` and `Language Features` sections are currently
  placeholders. Do not attribute general C/C++ design preferences to ESP-IDF.
- A project's written local policy can intentionally differ. Report the
  conflict and follow the policy selected by the user or repository.

## C source

### Naming and linkage

- Declare a variable or function `static` when it is used only in one source
  file.
- Prefix non-static public names by component or unit to prevent collisions.
  An `esp_` prefix is optional for Espressif-specific names but must be
  consistent within the component.
- Prefix static variables with `s_`.
- Avoid unnecessary abbreviations.
- Write typedef names in `snake_case` with a `_t` suffix.
- Define enums through a typedef and namespace their enumerators.

Treat a rename as potentially API-, ABI-, configuration-, reflection-, or
serialization-affecting until usage proves otherwise.

### Layout

- Indent by four spaces. Do not use tabs for indentation or alignment.
- Put exactly one empty line between functions. Do not start or end a function
  body with an empty line.
- Keep lines at or below 120 characters unless wrapping would seriously harm
  readability.
- Put one space after conditional and loop keywords.
- Put one space around binary operators. Spaces around multiplication and
  division may be omitted; unary operators and `.`/`->` need no surrounding
  space.
- Use horizontal alignment sparingly and never use tabs for it.
- Do not leave trailing whitespace.
- Put a function definition's opening brace on its own line.
- Put opening braces for conditionals and loops on the statement line. Format
  an `else if` on the same line as the preceding closing brace.
- Commit LF line endings.

### Comments

- Use `//` for a single-line comment. Use either repeated `//` or `/* ... */`
  for a multiline comment.
- Remove dead commented-out code. If code is disabled temporarily, add a nearby
  explanation of why and the intent to restore it.
- Apply the same rule to `#if 0` blocks.
- Do not add authorship or change-history comments that version control already
  provides.

### Assertions

- Use standard C `assert()` only for unrecoverable internal logic errors or
  corruption. Return an error for recoverable failures and invalid external
  input.
- Use the ESP-IDF unrecoverable-error macro rather than `assert(err == ESP_OK)`
  for an `esp_err_t` result.
- Never depend on side effects inside `assert()` because assertions can be
  disabled.
- Avoid unused-variable warnings when assertions are disabled. The guide shows
  `(void)variable` after the assertion for a declaration initialized in one
  statement, or `__attribute__((unused))` for a separately declared value used
  by several assertions.

## Headers and includes

- Give every public-facing header a preprocessor guard. Prefer `#pragma once`
  over a macro guard.
- Give every C header an `extern "C"` guard for C++ consumers.
- Order a C header as: guard, includes, `extern "C"` opening, declarations, and
  `extern "C"` closing.
- Group includes in this order:
  1. C standard library;
  2. POSIX and common POSIX extensions;
  3. common ESP-IDF headers;
  4. other components such as FreeRTOS;
  5. current component's public headers;
  6. private headers.
- Use angle brackets for C and POSIX headers. Use double quotes for all other
  headers.

The guide says to "try to maintain" the include ordering, so classify uncertain
group boundaries as warnings rather than unconditional errors.

## C++

Apply the C rules plus these rules:

- Use `.hpp` for C++ headers and `.cpp` for C++ sources.
- Write class and struct names in initial-capital `CamelCase`. An underscore is
  permitted where acronym-heavy names become materially less readable.
- Write member variables and methods in `snake_case`.
- Write namespace names in lowercase `snake_case`.
- Put a template declaration on the line above its function or class
  declaration.
- Do not suffix an OOP interface name with `Interface`.
- Order access sections `public`, `protected`, `private`, omitting empty
  sections.
- Within each access section, order constructors/destructors, member functions,
  then member variables.
- Do not indent declarations merely because they are inside a namespace.
- Align `public:`, `protected:`, and `private:` with the corresponding `class`
  keyword.
- A constructor whose body only initializes values through its initializer list
  may use a one-line body.

## CMake

- Indent by four spaces.
- Keep lines at or below 120 characters, splitting for readability.
- Leave optional parentheses empty in `endforeach()`, `endif()`, and similar
  closing commands.
- Use lowercase `snake_case` for commands, functions, macros, and local
  variables.
- Use uppercase `SNAKE_CASE` for globally scoped variables.
- Otherwise follow the defaults of `cmake-lint`.

Scope matters for variable naming. Do not classify a name until its effective
CMake scope is understood.

## Formatter and automated checks

ESP-IDF uses Astyle through `astyle_py`. The official guide gives these forms:

```bash
pre-commit run --files <paths...> astyle_py
astyle_py --rules="$IDF_PATH/tools/ci/astyle-rules.yml" <path>
```

Match the `astyle_py` version in the target checkout's
`.pre-commit-config.yaml`. The v6.0.2 default Astyle rule uses OTBS, attached
namespaces/classes, four-space indentation, tab conversion, name-aligned
references, one-line statement preservation, header/operator padding,
un-padded parentheses, and a 120-column continuation-indent cap.

The v6.0.2 root `.editorconfig` additionally sets UTF-8, LF endings, four-space
indentation, trailing-whitespace trimming, and a final newline for source files.
It defines intentional exceptions for documentation, Makefiles, certificates,
Python, CMake, shell, YAML, and INI files. Apply the target checkout's file-type
overrides rather than treating the root defaults as universal.

Formatting coverage in ESP-IDF is not universal: the checked-in rules exclude
submodules, generated files, permanent upstream-style directories, and
temporarily unformatted components. Passing Astyle therefore does not prove
style compliance, and an excluded file must not be reformatted blindly.

FreeRTOS kernel sources use their own style and the version-matched
`uncrustify.cfg`; the current guide documents Uncrustify v0.69.0 for those
files.

## API documentation

Apply this section strictly for upstream ESP-IDF contributions. For downstream
projects, first confirm that the project adopts ESP-IDF's documentation policy.

- Use Doxygen comments.
- Document code building blocks with purpose, behavior, and limitations.
- Describe each function, input parameter, and return value. Omit `@param` or
  `@return` when the function has no corresponding inputs or value.
- Do not put a type before a parameter name in `@param`.
- Place member-specific documentation after `#define`, struct members, and enum
  members as shown by the official guide.
- Put a Doxygen command's list on following lines when documenting multiple
  return cases.
- Put an API or library overview in a same-directory `README.rst`, or use
  `apiname-readme.rst` when a directory contains several APIs.

The documentation guide also supports `@code{c}`/`@endcode`, `@attention`,
`@note`, Doxygen groups, conditional documentation, Markdown, and complete
examples. These are techniques, not requirements for every API.

## Licensing boundary

ESP-IDF uses SPDX headers, but copyright and license correctness depends on
provenance. The style audit may detect a missing or malformed header only when
the repository's configured checker establishes the rule. Never replace a
third-party license or assert Apache-2.0 ownership from formatting context.
