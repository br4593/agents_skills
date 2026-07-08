# Embedded Learning Roadmap

Use this reference when the user asks to learn, be mentored, prepare for embedded work, or understand a topic.

## Teaching Style

- Calibrate quickly: ask what platform, language, and hardware experience the user has only when it affects the explanation.
- Build a ladder: intuition, mental model, concrete embedded example, code or circuit sketch, failure modes, exercise.
- Prefer short examples that fit on screen. Add complexity only after the user has a working model.
- Use check questions to expose misconceptions, not to quiz for trivia.
- When the user is stuck, provide a narrower next experiment instead of a broad reading assignment.

## Core Sequence

1. Embedded mindset: constraints, real-world I/O, timing, memory, power, and consequences of undefined behavior.
2. Toolchain basics: compiler, linker, startup code, map files, debugger, flashing, reset, build flags, and optimization levels.
3. Hardware literacy: datasheets, reference manuals, schematics, pins, voltage domains, clocks, pullups, decoupling, reset, boot mode, and safe probing.
4. GPIO and registers: bit masks, read-modify-write, atomic set/clear, board mapping, and hardware abstraction.
5. Timers and PWM: prescalers, compare values, rollover-safe time math, duty cycle, jitter, and scheduling.
6. Interrupts: vector table, priority, context save/restore, critical sections, ISR rules, latency, and shared state.
7. Program flow: superloops, cooperative scheduling, state machines, active objects, RTOS tasks, queues, semaphores, and watchdogs.
8. Peripheral communication: UART, SPI, I2C, USB basics, framing, checksums, DMA, FIFOs, circular buffers, and bus recovery.
9. System integration: sensors, displays, external flash, filesystems, ADCs, key matrices, data pipelines, and throughput budgets.
10. Debugging: reproduction, instrumentation, hard faults, stack overflows, memory corruption, timing bugs, and compiler optimization effects.
11. Connected products: protocols, versioning, authentication, firmware updates, fallback images, fleet telemetry, and staged rollout.
12. Resource discipline: code size, RAM, stack, heap policy, profiling, fixed-point math, lookup tables, and power modes.
13. Actuation: motors, encoders, PWM drive, PID, motion profiles, limit switches, safety interlocks, and mechanical uncertainty.
14. Productization: manufacturing tests, calibration, serial numbers, logging, enclosure constraints, regulatory awareness, service, and field recovery.

## Topic Explanation Template

Use this shape for a focused explanation:

```text
Mental model:
Why embedded systems care:
Minimal example:
What can go wrong:
How to test it:
Practice task:
```

## Practice Exercise Patterns

- **Register exercise**: read a datasheet register, define masks, write set/clear/toggle helpers, and test with a fake register.
- **Timing exercise**: compute timer settings, then handle rollover and jitter.
- **Interrupt exercise**: convert blocking input handling into ISR plus event queue.
- **State-machine exercise**: turn prose behavior into states, events, guards, and actions.
- **Driver exercise**: write a small interface, a hardware implementation, and a host-test fake.
- **Throughput exercise**: calculate producer rate, consumer rate, buffer depth, and worst-case latency.
- **Power exercise**: identify wake sources, sleep modes, current per mode, and measurement points.
- **Debugging exercise**: propose three hypotheses, one minimally invasive instrument, and a falsifying observation.

## Common Misconceptions to Correct

- `volatile` does not make operations atomic and does not replace locks or critical sections.
- An interrupt is not automatically faster overall if it creates races, jitter, or excessive wakeups.
- A HAL is not an architecture. It is a mechanism beneath a product-specific interface.
- Passing host tests does not prove hardware timing, power, or signal integrity.
- Optimization without measurement often moves the bottleneck or hides the bug.
- "It works on my board" is not enough for a product; board revisions, tolerances, manufacturing, and field updates matter.
