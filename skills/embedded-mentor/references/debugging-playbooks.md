# Debugging Playbooks

Use this reference when diagnosing embedded failures, reviewing a debugging plan, or mentoring a user through a fault.

## Universal Debugging Loop

1. State the symptom precisely.
2. Confirm hardware revision, firmware image, build flags, power source, and reproduction steps.
3. Separate known facts from assumptions.
4. List at least three plausible causes.
5. Pick the next observation that would rule out the most causes.
6. Instrument with the least timing disturbance.
7. Fix at the owning layer and add regression coverage or a diagnostic.

## Evidence Intake Checklist

Ask for only the items that can change the next debugging step:

```text
Target MCU/SoC and board revision:
SDK, toolchain, optimization level, and RTOS:
Firmware version, build flags, and linker/map file:
Exact symptom and reproduction sequence:
Power source, rails, reset cause, and fault registers:
Relevant schematic pages, datasheets, and errata:
Logs, counters, trace buffer, scope, or logic-analyzer captures:
Minimal code around the failing owner module and its callers:
Recent changes and conditions that make the symptom disappear:
```

If the user has no evidence yet, give the smallest measurement or instrumented build that would rule out the largest set of causes.

## Timing Bugs

Evidence to collect:

- GPIO pulse timing around suspect code;
- cycle counter/timer profiler data;
- interrupt rate and latency;
- queue depths and missed deadlines;
- compiler optimization level.

Likely causes:

- blocking call in deadline path;
- ISR doing too much;
- priority inversion;
- timer math or rollover bug;
- logging or debugger changing timing.

## Hard Faults and Exceptions

Capture:

- stacked PC/LR/xPSR or equivalent architecture state;
- fault status registers;
- stack pointer, active task, reset cause;
- map file symbol near fault address;
- recent trace/circular log.

Check:

- invalid pointer, null pointer, use-after-return;
- stack overflow or corrupt task stack;
- unaligned access;
- bad function pointer or vector table;
- access to unclocked or nonexistent peripheral;
- linker script/startup mismatch.

## Stack, Heap, and Memory Corruption

- Inspect map file, `.bss`, `.data`, heap, stack, task stacks, and large locals.
- Enable stack sentinels or high-water checks where available.
- Avoid returning pointers to stack storage.
- Replace unbounded `sprintf`, memcpy, parser, and protocol paths.
- Treat heap fragmentation as a product risk unless bounded and measured.

## Compiler Optimization Issues

- Compare failing and passing optimization levels.
- Look for undefined behavior before blaming the compiler.
- Check missing `volatile` on memory-mapped registers or ISR-updated flags.
- Check data races, aliasing assumptions, and non-atomic shared access.
- Inspect generated assembly only after source-level causes are considered.

## Bus and Peripheral Failures

- Verify power, reset, enable, pin mux, bus address, chip select, and clock first.
- Decode actual wire traffic.
- Add transaction timeouts and error counters.
- Recover stuck I2C, failed SPI transfers, DMA completion timeouts, and missing interrupts.
- Confirm status flags that clear on read or require write-one-to-clear behavior.

## Firmware Update Failures

- Identify which stage failed: download, verify, install, boot, mark-good, rollback.
- Log image version, slot, hash/signature result, reset cause, and boot attempts.
- Test power loss at every stage.
- Keep a recovery path independent of the failing application when product risk requires it.

## Instrumentation Choices

- GPIO pulses: best for timing and ISR latency.
- Counters: best for rare events, overflows, retries, and watchdog near-misses.
- Circular trace buffer: best for last events before crash.
- Hardware watchpoint: best for memory corruption when address is known.
- Core dump: best for postmortem fault analysis.
- Deferred logging: safer than printing directly from ISR or deadline paths.
