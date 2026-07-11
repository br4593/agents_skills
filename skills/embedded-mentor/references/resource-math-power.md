# Resource, Math, Power, and Motion

Use this reference for optimization, map files, memory budgets, profiling, fixed-point math, lookup tables, timer calculations, power budgets, low-power design, PID, and motion profiles.

## Optimization Rule

Optimize from a baseline, not from taste.

Scorecard:

| Metric | Baseline | Target | Change | Result | Trade-off |
| --- | --- | --- | --- | --- | --- |
| Flash | | | | | |
| RAM | | | | | |
| Cycles | | | | | |
| Current | | | | | |

## Flash and RAM

Flash checks:

- map file sections and largest symbols;
- unexpected library pulls;
- strings, lookup tables, duplicated constants;
- debug code and unused features;
- inline functions, macros, and templates.

RAM checks:

- `.data`, `.bss`, heap, stack, and task stacks;
- large local arrays and deep call chains;
- circular buffers and DMA buffers;
- globals that could be `const`;
- stack high-water measurements.

Use `scripts/map_summary.py` for a quick first pass over common GNU-style map files.

## Profiling

Choose measurement by question:

- GPIO pulse on a scope for exact region timing.
- Cycle counter for short hot paths.
- Timer profiler for longer code paths.
- Sampling profiler when code is too broad to instrument manually.
- Logic analyzer for bus timing and ISR-to-transaction delays.

Do not profile debug builds unless the debug build is the product.

## Fixed-Point and Lookup Tables

Define before coding:

- input range and units;
- output range and units;
- required resolution and tolerated error;
- overflow behavior;
- rounding and saturation policy.

Use `scripts/fixed_point.py` to estimate integer/fraction bits and quantization error. Use lookup tables when computation is expensive, input range is bounded, and memory cost is acceptable. Add interpolation only when the error budget requires it.

## Algorithm and Math Review

For averages, filters, control, sensor conversion, and approximations, ask for:

- sample rate and window length;
- accuracy versus precision requirement;
- maximum input, output, and intermediate values;
- allowed latency and CPU budget;
- overflow, saturation, rounding, and reset behavior;
- representative test vectors, including extremes and noisy data.

Prefer simpler integer math only when the range and error budget prove it is safe. For expensive operations, consider factoring polynomials, replacing constant division with multiply/shift after error analysis, lookup tables, or interpolation.

## Timer Math

Timer setup depends on input clock, prescaler, counter width, compare semantics, and whether counting is zero-based.

Use `scripts/timer_calc.py` to generate candidates, then verify against the target reference manual and hardware measurement.

## Power Budget

Power design needs measured current per mode and time spent in each mode:

- boot;
- active sensing/processing;
- radio transmit/receive;
- storage write;
- idle;
- sleep/deep sleep;
- fault and recovery.

Use `scripts/power_budget.py` for average current and battery-life estimates. Then validate with real current measurement on representative hardware with debug artifacts removed.

Measurement cautions:

- Account for meter burden voltage when measuring current in series.
- Capture both steady-state current and short high-current events such as radio transmit, flash write, motor start, and wakeup.
- Measure the product hardware, not only a development board with LEDs, USB bridges, and high-Iq regulators.
- Track wake frequency; frequent short wakeups can dominate energy even when sleep current is low.

## Low-Power Review

- Disable unused peripherals and pins.
- Prefer fewer wakeups with more useful work per wake when latency allows.
- Check wake sources, interrupt flags, watchdog behavior, and clock startup time.
- Account for pullups, sensors, regulators, level shifters, LEDs, radios, and leakage.
- Separate motor or high-current domains when noise or brownout risk exists.

## Motion and PID

Before tuning:

- define position, velocity, acceleration, units, limits, and update rate;
- verify encoder direction and scale;
- bound output command and integral accumulation;
- handle saturation, stall, limit switch, and emergency stop;
- choose triangular, trapezoidal, or S-curve profile based on speed, smoothness, and mechanical stress.

PID is not a substitute for understanding the plant. Start with safe output limits and a way to disable motion quickly.
