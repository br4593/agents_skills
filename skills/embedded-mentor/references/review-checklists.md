# Embedded Review Checklists

Use this reference when reviewing code, architecture, electronics integration, debugging plans, or product readiness.

Lead with findings. Include evidence, failure mode, trigger, consequence, and smallest practical fix.

## Architecture Review

- Requirements and constraints are measurable.
- Hardware resources have clear software owners.
- Application policy is separated from drivers, board mapping, and vendor HAL.
- Interfaces document blocking behavior, ISR safety, thread safety, ownership, units, and lifetime.
- State machines define invalid events, timeout behavior, fault states, and recovery.
- Data-flow diagrams include rates, bursts, buffering, latency, and backpressure.
- The design has diagnostics, version reporting, reset-cause capture, and watchdog policy.

## Firmware Code Review

- No undefined behavior: invalid pointer lifetime, alignment, signed overflow assumptions, out-of-bounds access, uninitialized state, strict-aliasing traps.
- Integer math has defined units, ranges, saturation/rounding, and overflow handling.
- Shared state is protected across ISR/task/main contexts.
- `volatile` is used only for memory-mapped registers or variables changed outside compiler-visible flow.
- ISRs are bounded and call only ISR-safe functions.
- Blocking calls have timeouts and recovery paths.
- Error returns are checked and mapped to product behavior.
- Buffers have explicit capacities and overflow policy.
- Heap use is bounded or avoided in long-running firmware paths.
- Build flags, linker script, startup code, stack/heap, and map file are consistent with the target.

## Hardware Interface Review

- Pin mapping matches schematic, board revision, and pin mux constraints.
- Electrical levels, pullups, active polarity, reset states, and boot straps are correct.
- Bus addresses, chip selects, SPI modes, clock rates, and timing margins are verified.
- ADC conversion math includes reference voltage, divider ratio, source impedance, calibration, and units.
- Power sequencing and peripheral enable pins match firmware assumptions.
- Faults such as missing device, stuck bus, brownout, and timeout have recovery behavior.

## Concurrency and Timing Review

- Worst-case execution time is bounded for deadline paths.
- Critical sections are short and account for interrupt latency.
- Queue depth and buffer sizes cover worst-case bursts.
- Watchdog is serviced from system health, not from blind periodic code.
- Time math is rollover-safe.
- Priority inversion, deadlock, missed wakeups, and event loss have been considered.

## Resource Review

- Flash and RAM budgets include margin for field fixes.
- Stack depth is measured or bounded; task stacks have high-water checks where available.
- Map file is inspected for unexpected library pulls, duplicate tables, large strings, and dead code.
- Profiling evidence supports speed optimizations.
- Power claims are measured on representative hardware with debug artifacts removed.

## Connected Product Review

- Protocols and stored formats are versioned.
- Messages include framing, length, integrity checks, timeout, retry, and replay behavior where relevant.
- Update flow handles power loss, corrupted image, interrupted download, and bad new firmware.
- Credentials and keys are provisioned, stored, rotated, and revoked deliberately.
- Debug ports, factory commands, and service modes are secured according to product risk.

## Test and Production Review

- Unit tests cover pure logic, state machines, parsers, buffers, math, and error paths.
- Hardware tests cover boot, reset, watchdog, buses, sensors, actuators, power modes, and update recovery.
- Manufacturing tests are deterministic, scriptable, and report clear pass/fail data.
- Calibration data and serial identity survive update and reset.
- Field diagnostics can distinguish hardware fault, firmware fault, configuration issue, and environmental issue.

## Mentoring Feedback Review

When reviewing a user's answer or design as a mentor:

- Point out the strongest correct part briefly.
- Correct the highest-risk misconception first.
- Explain the underlying principle and a concrete failure mode.
- Offer one better design or experiment.
- Give a short next exercise that checks understanding.
