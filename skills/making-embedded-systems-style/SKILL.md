---
name: making-embedded-systems-style
description: Design, implement, debug, optimize, and review embedded systems and firmware using the architecture, hardware-integration, concurrency, data-flow, reliability, resource, power, and motion-control principles distilled from Elecia White's Making Embedded Systems, 2nd edition. Use for bare-metal or RTOS C/C++ firmware; embedded architecture and module boundaries; drivers, registers, GPIO, timers, PWM, interrupts, state machines, schedulers, buffers, DMA, sensors, storage, connected-device updates, manufacturing support, hard-fault diagnosis, memory/timing/power optimization, fixed-point math, motor control, and embedded code or design reviews.
---

# Make Embedded Systems

Apply the book's principles as an engineering method, not as rigid rules. Prefer current processor manuals, peripheral datasheets, schematics, errata, safety requirements, and measured behavior whenever they conflict with a general heuristic.

## Start with evidence

Inspect the available repository and artifacts before proposing a design or patch:

1. Identify the target processor, board revision, toolchain, language, runtime model, and build system.
2. Find schematics, I/O maps, datasheets, linker scripts, map files, startup code, logs, traces, tests, and production constraints.
3. Record the system's required timing, memory, code-space, bandwidth, power, safety, security, cost, and service-life limits.
4. Separate known facts, measurements, assumptions, and unanswered questions.
5. Reproduce a reported defect with the smallest practical system before changing code.

Ask only for missing facts that materially change the design. Make conservative, clearly stated assumptions for the rest.

## Load only the needed references

- Read [architecture-and-patterns.md](references/architecture-and-patterns.md) for system decomposition, interfaces, diagrams, change isolation, and design-pattern selection.
- Read [code-structure.md](references/code-structure.md) before creating modules, APIs, project layouts, event loops, or portable C/C++ firmware.
- Read [hardware-io-and-bringup.md](references/hardware-io-and-bringup.md) for board bring-up, datasheets, schematics, registers, GPIO, debounce, timers, PWM, and test equipment.
- Read [execution-and-concurrency.md](references/execution-and-concurrency.md) for interrupts, critical sections, tasks, state machines, schedulers, main-loop styles, and watchdogs.
- Read [data-communications-and-storage.md](references/data-communications-and-storage.md) for buses, FIFO/DMA/circular buffers, sensors, displays, flash, filesystems, pipelines, and throughput.
- Read [reliability-debugging-and-connected-products.md](references/reliability-debugging-and-connected-products.md) for errors, tests, hard faults, logging, protocols, security, updates, fleet health, and manufacturing.
- Read [resources-math-power-and-motion.md](references/resources-math-power-and-motion.md) for map-file analysis, optimization, fixed-point math, power budgets, sleep, encoders, PID, and motion profiles.
- Read [review-checklists.md](references/review-checklists.md) when reviewing a design, codebase, defect fix, release, or manufacturing package.
- Read [book-topic-map.md](references/book-topic-map.md) only when checking coverage or tracing a principle to the source's chapter structure.

## Design the system before filling in code

Create the smallest set of views that exposes the important relationships:

- Context view: system boundary, people, hosts, power, physical inputs, and physical outputs.
- Hardware block view: processor, memories, sensors, actuators, buses, radios, and power domains.
- Software ownership view: which module controls each resource and which modules call it.
- Layer view: application behavior above services, device drivers, board mapping, and vendor HAL.
- Data-flow view: producers, rates, transformations, buffers, consumers, and accumulated latency.
- State/event view: valid states, events, transitions, actions, timeouts, and invalid combinations.
- Timing/power view: deadlines, worst-case execution, wake sources, operating modes, and current per mode.

Mark shared resources and cross-layer dependencies as risk points. Assign one clear owner to each mutable hardware or memory resource where possible.

## Shape module boundaries

- Split components that change independently; combine components that always change and are used together.
- Keep policy separate from mechanism: application intent must not depend on register layouts or board pin numbers.
- Hide hardware behind a small driver or facade. Use a board-specific mapping layer for pin and peripheral assignments.
- Give each module explicit ownership of state, initialization, error behavior, and concurrency assumptions.
- Make initialization idempotent when practical and capable of restoring a known state after partial failure.
- Prefer narrow, typed interfaces. Avoid leaking vendor HAL types beyond the hardware-facing layer unless the project deliberately accepts that coupling.
- Add seams for host tests or hardware substitutes with function tables, interfaces, callbacks, or dependency injection. Pay the runtime cost only when the flexibility is useful.

## Choose an execution model deliberately

Use the least complex model that meets latency and power requirements:

1. Poll in a clear main loop when checks are cheap and response time permits.
2. Add a rollover-safe system tick and cooperative scheduled tasks for periodic work.
3. Use interrupts for deadlines, rare expensive-to-poll events, wake-up sources, or background transfer support.
4. Keep ISRs bounded: acknowledge the source, capture minimal data, set an event or advance a buffer, then return.
5. Use state machines for behavior that depends on history and events.
6. Use RTOS tasks or active objects when independent activities, blocking I/O, isolation, or scheduling requirements justify them.

Treat `volatile` as an optimization constraint, not synchronization. Prove atomicity, protect shared state, bound critical sections, and account for worst-case interrupt latency. Service the watchdog at one system-health convergence point, never from an unconditional periodic interrupt.

## Build and fix incrementally

For new systems:

1. Establish build, flash, reset, debugger, and one observable output.
2. Bring up clocks and board mappings.
3. Test one hardware component at a time from the lowest layer upward.
4. Add command-driven diagnostics and reusable production tests.
5. Integrate producers and consumers only after measuring their independent behavior.
6. Add fault handling, reset-cause capture, update support, and power modes early enough to receive real testing.

For defects:

1. Confirm power, board identity, component part number, firmware image, build flags, and reproduction steps.
2. Reduce the reproducer; compare with the last known-good version.
3. Form several causes that explain the evidence.
4. Instrument without destroying timing: use test pins, trace buffers, hardware watchpoints, counters, or deferred logs.
5. Fix the root cause at its owning layer.
6. Add a regression test or diagnostic and remeasure timing, memory, and power where the fix could affect them.

Do not rewrite adjacent code unless the requested fix requires it.

## Quantify before optimizing

Keep a scorecard with baseline, target, change, result, and trade-off.

- Code space: inspect map-file symbols, sections, strings, library pulls, and dead code.
- RAM: inspect `.data`, `.bss`, heap policy, static buffers, task stacks, call depth, and measured stack high-water marks.
- Time: profile the real hot path with hardware pins, cycle counters, timers, traces, or sampling.
- Data: calculate nominal and worst-case rates, protocol overhead, burst size, buffer capacity, and end-to-end latency.
- Power: measure current over time in each operating mode with debug connections removed.
- Numerical behavior: define input ranges, units, required accuracy, precision, overflow limits, and error budgets.

Preserve margin for field fixes. Prefer a larger suitable component over a fragile optimization when engineering cost and product volume make that the better trade.

## Review and patch code

Run the bundled scanner for an initial candidate list:

```bash
python scripts/firmware_audit.py <file-or-directory> [--format markdown|json]
```

Treat scanner results as prompts for inspection, never proof of a bug. Then perform a semantic review using the relevant references and the project's actual target documentation.

Rank findings by consequence:

1. Safety, corruption, security, undefined behavior, or unrecoverable update risk.
2. Missed deadline, race, deadlock, stack/heap exhaustion, power failure, or data loss.
3. Portability, testability, maintainability, observability, and resource margin.
4. Style only when it creates a concrete engineering risk.

For every finding, name the evidence, failure mode, triggering condition, consequence, and smallest defensible correction. Apply requested fixes, build them, run relevant tests, and report residual risks.

## Produce decision-ready outputs

For a design, provide:

- assumptions and constraints;
- selected architecture and execution model;
- interfaces, ownership, and data flow;
- resource and failure budgets;
- bring-up and verification sequence;
- explicit trade-offs and unresolved risks.

For a review, lead with findings ordered by severity and link to exact files and lines. For implementation, summarize changed files, verification performed, measured effects, and any hardware-only checks still required.

Never claim a real-time, safety, security, power, or hardware property without evidence appropriate to that claim.
