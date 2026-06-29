# Embedded Review Checklists

## Contents

1. Design review
2. Code review
3. Bring-up and defect review
4. Release and production review

## Design review

- [ ] Product boundary, users, environment, failure consequence, and service life are explicit.
- [ ] Processor, memory, peripherals, buses, power domains, and board revision are identified.
- [ ] Timing, bandwidth, RAM, flash, stack, power, accuracy, security, and cost budgets have margins.
- [ ] Hardware/software ownership and module dependencies are diagrammed.
- [ ] Shared resources have one owner or a documented arbitration policy.
- [ ] Likely changes are isolated behind interfaces; speculative flexibility is limited.
- [ ] Execution model is selected from measured/derived latency and power needs.
- [ ] State/event combinations, invalid events, timeouts, and safe states are documented.
- [ ] Data producers and consumers balance at nominal and worst case.
- [ ] Reset, watchdog, update, power-loss, and recovery behavior are designed.
- [ ] Test, observability, manufacturing, calibration, and provisioning needs are included.

## Code review

### Correctness and hardware

- [ ] Register access matches the exact manual, including reserved bits and side effects.
- [ ] Board mapping, pin polarity, voltage domain, and peripheral instance match the schematic.
- [ ] All waits have justified, tested timeout behavior.
- [ ] Integer widths, signedness, shifts, alignment, bounds, units, and conversions are safe.
- [ ] Initialization establishes a known state and clears stale interrupt/error state.
- [ ] Errors are handled, propagated, or explicitly ignored.

### Concurrency and time

- [ ] Shared state and hardware resources have defined ownership.
- [ ] `volatile` is not mistaken for atomicity.
- [ ] Critical sections preserve prior interrupt state and are bounded.
- [ ] ISRs acknowledge every source, remain bounded, and call only ISR-safe operations.
- [ ] Event flags may safely coalesce; otherwise a counter/queue is used.
- [ ] Time comparisons handle rollover and scheduling avoids drift where required.
- [ ] Task priorities, locks, queues, and stack sizes have worst-case analysis.
- [ ] Watchdog servicing proves whole-system progress.

### Structure and maintainability

- [ ] Application policy is separated from board/HAL mechanism.
- [ ] Public interfaces state lifecycle, ownership, units, errors, and blocking behavior.
- [ ] Mutable state is private and global state is justified.
- [ ] Pattern use solves a named problem and earns its resource/cognitive cost.
- [ ] Vendor code modifications are isolated and traceable.
- [ ] Comments explain intent, constraints, derivations, or hardware reasons—not syntax.
- [ ] Dead/commented prototype code is removed and recoverable through version control.

### Resources and verification

- [ ] Map-file, stack, timing, data-rate, and power evidence support resource claims.
- [ ] Dynamic allocation, recursion, formatted I/O, and floating point are deliberate.
- [ ] Buffers define full/empty, overflow, ownership, and lifetime.
- [ ] Optimizations have baselines, targets, and reference-result tests.
- [ ] Host tests cover logic; target tests cover hardware-dependent behavior.

## Bring-up and defect review

- [ ] Correct power, current limit, grounding, clocks, reset, debug, and boot mode are confirmed.
- [ ] Exact part numbers, board revision, firmware identity, and errata are confirmed.
- [ ] The issue reproduces with recorded steps and on known hardware.
- [ ] The smallest subsystem and last known-good revision are identified.
- [ ] Physical signals have been measured against timing diagrams.
- [ ] Logging/breakpoints have been considered as timing perturbations.
- [ ] Optimization, initialization, stack, heap, bounds, alignment, and race hypotheses were tested.
- [ ] Fault/reset registers and recent trace data were captured before being cleared.
- [ ] The fix is at the owning layer and includes a regression test or reusable diagnostic.

## Release and production review

- [ ] Warning-clean project build, static analysis, tests, and production optimization pass.
- [ ] Release image identity and reproducible build inputs are archived.
- [ ] RAM/flash/stack/time/power margins meet the release target.
- [ ] POST and manufacturing tests are deterministic, bounded, and return clear pass/fail.
- [ ] Debug/test interfaces have a production security policy.
- [ ] Reset cause, firmware version, board version, and useful diagnostics remain retrievable.
- [ ] Watchdog and brownout behavior are verified in the production configuration.
- [ ] Power loss is tested during storage writes and every update phase.
- [ ] Update compatibility, signature, rollback/recovery, and staged rollout are tested.
- [ ] Calibration, serialization, provisioning, keys, and traceability are controlled.
- [ ] Fleet-health metrics can distinguish regressions by firmware and hardware population.
