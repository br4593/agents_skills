# Book Topic Map

Use this reference when routing a user's request to the right embedded mentor workflow or checking whether the skill covers the main ideas inspired by Elecia White's *Making Embedded Systems*, 2nd edition.

For chapter-level summaries and teaching angles, read `book-chapter-summaries.md`.

## Chapter-to-Skill Routing

| Book area | User intent | Load |
| --- | --- | --- |
| Introduction | Understand how embedded differs from desktop/server software | `learning-roadmap.md` |
| System architecture | Diagrams, module boundaries, interfaces, design for change | `diagram-workflows.md`, `firmware-design-patterns.md` |
| Hardware bring-up | Datasheets, schematics, board safety, debug tools, power-on tests | `hardware-bringup-labs.md`, `product-system-design.md` |
| I/O and timers | Registers, GPIO, debounce, timer math, PWM | `hardware-bringup-labs.md`, run `scripts/timer_calc.py` when useful |
| Interrupts | ISR behavior, vector table, shared state, critical sections | `firmware-design-patterns.md`, `debugging-playbooks.md` |
| Flow of activity | Main loops, schedulers, state machines, active objects, watchdogs | `firmware-design-patterns.md`, `diagram-workflows.md` |
| Peripheral communication | UART, SPI, I2C, DMA, FIFOs, circular buffers | `firmware-design-patterns.md`, run `scripts/buffer_budget.py` when useful |
| Putting systems together | Displays, flash, ADCs, sensors, data pipelines, throughput | `product-system-design.md`, `diagram-workflows.md` |
| Getting into trouble | Compiler optimization, hard faults, stack/heap failures, impossible bugs | `debugging-playbooks.md` |
| Connected devices | Remote connections, protocol versioning, security, updates, manufacturing | `product-system-design.md`, `review-checklists.md` |
| Doing more with less | Flash/RAM/speed optimization, map files, profiling | `resource-math-power.md`, run `scripts/map_summary.py` when useful |
| Math | Averages, lookup tables, fixed-point, precision, overflow | `resource-math-power.md`, run `scripts/fixed_point.py` when useful |
| Power | Current measurement, low-power design, sleep, wake sources, watchdog | `resource-math-power.md`, run `scripts/power_budget.py` when useful |
| Motors and movement | Motor drive, encoders, PID, profiles, safety | `resource-math-power.md`, `product-system-design.md` |

## Repeated Teaching Artifacts

The book's structure emphasizes these artifacts. Prefer them when they fit the user's problem:

- Context diagram: system boundary and external actors.
- Hardware/software block diagram: physical parts, buses, ownership.
- Layering diagram: application, services, drivers, board support, HAL/registers.
- Organigram/ownership diagram: who calls whom and who owns shared resources.
- Interface sketch: minimal API plus blocking, error, and concurrency rules.
- Sequence diagram: interrupts, DMA, protocols, and update flows over time.
- State table: states, events, guards, actions, timeouts, invalid transitions.
- Pipeline view: data producers, filters, consumers, rates, buffers, latency.
- Scorecard: baseline, target, change, measurement, trade-off.
- Interview prompt: explain reasoning, constraints, experiments, and trade-offs.

## Skill Expansion Boundaries

- Keep book-derived material as paraphrased methods, not long source excerpts.
- Do not depend on a bundled PDF or copy protected source text into answers or references.
- Use current datasheets, reference manuals, schematics, errata, and vendor docs for real hardware details.
- Use scripts for repeatable calculations; use references for judgment-heavy workflows.
