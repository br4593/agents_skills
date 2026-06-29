# Resources, Math, Power, and Motion

## Contents

1. Optimization discipline
2. Code space and RAM
3. Execution speed
4. Numerical implementation
5. Power
6. Motors and control

## Optimization discipline

Correctness and measurement precede tuning. Set a quantified goal and preserve margin. For each experiment record baseline, change, compiler flags, result, secondary resource effects, and readability/reliability cost. Revert changes that do not earn their complexity.

Resources trade against each other: code, RAM, cycles, peripheral capability, power, unit cost, and engineering time. Optimizing one can create hidden coupling and fragility elsewhere.

## Code space and RAM

Read the linker map to identify:

- included object/library and the symbol that pulled it in;
- function and read-only-data sizes;
- strings, floating-point support, formatted I/O, division helpers, and C++ runtime cost;
- `.data`, `.bss`, heap, stack, retained, DMA, and external-memory regions;
- padding and discarded sections.

Use map diffs and a size scorecard. Start with the largest consumers. Compiler size optimization and section garbage collection may help, but verify behavior.

Avoid replacing well-tested libraries merely to save a small amount. When a library is genuinely disproportionate, use a tested constrained alternative or a narrow project-owned operation.

For RAM:

- avoid unbounded/dynamic allocation on small deterministic systems unless the design proves bounded lifetime and fragmentation behavior;
- prefer static pools, circular buffers, or ping-pong buffers for known patterns;
- measure each task/interrupt stack with watermark/canary and worst-case execution;
- avoid recursion unless bounded depth is proven;
- minimize live variable scope and deep call chains;
- pass small native values by value and larger structures by pointer;
- use overlays/unions only with explicit ownership and mutual-exclusion proof.

Global state can reduce repeated stack passing in rare cases, but costs permanent RAM, reentrancy, testability, and clarity. Make such trades explicit.

## Execution speed

Profile the real bottleneck with:

- GPIO markers and an oscilloscope/logic analyzer;
- cycle counter or hardware timer;
- trace hardware;
- repeated timing with profiler overhead subtracted;
- asynchronous program-counter sampling.

Focus on repeated hot paths, not one-time initialization. Consider:

- compiler optimization and native-width values;
- memory wait states, cache, and executing critical code from faster memory;
- fewer conversions, divisions, branches, and unnecessary copies;
- FIFO/DMA and hardware accelerators;
- loop unrolling only when its code-space cost is acceptable;
- lookup tables when RAM/flash can buy speed.

Inspect compiler-generated assembly before hand-writing assembly. If hand assembly is unavoidable, constrain it to a proven hot function, derive it from compiler output, document the high-level intent, and regression-test it.

## Numerical implementation

Define input range, units, signedness, required output accuracy, tolerated error, intermediate range, overflow policy, and reference implementation.

General cost tendencies must be verified on the target: add/subtract and constant shifts are cheap; division and floating point can be expensive without hardware support; multiplication varies by core.

Useful transformations:

- choose block, rolling, cumulative, or median filters from response, RAM, and outlier needs;
- use known online variance/mean algorithms instead of inventing numerically unstable forms;
- factor polynomials with Horner-style evaluation;
- approximate functions with a bounded series over a stated input range;
- replace constant division with multiply/shift only after proving error and intermediate width;
- scale integers or use a tested fixed-point/Q-format library;
- use lookup tables with bounds checks, centered bins, and optional interpolation;
- use power-of-two buffer sizes or intervals only when that trade improves the real target.

Avoid premature truncation: perform multiplication before division when safe, use wider intermediates, and test extremes. Avoid overflow while trying to avoid underflow. Compare any fixed-point, approximated, or TinyML implementation with a trusted model across boundary, randomized, and recorded field inputs.

## Power

Create a power budget from operating modes, not a single current number:

```text
average_current = Σ(mode_current × fraction_of_time_in_mode)
battery_life_estimate = usable_capacity / average_current
```

Account for regulator efficiency, battery chemistry, peak current, temperature, aging, self-discharge, and radio/motor bursts.

Measure with one controlled power/ground path and remove debugger/serial back-power. Use a power analyzer or suitable shunt/instrument when active and sleep currents span orders of magnitude. Measure current over time, including wake and startup energy.

Reduce energy by:

- powering down unused external components;
- disabling unused clocks and processor peripherals;
- placing unused/connected-to-off-domain GPIOs in safe low-leakage states;
- selecting the deepest sleep compatible with RAM retention, wake source, and latency;
- batching low-priority work to avoid frequent wakeups;
- choosing between race-to-sleep and slower execution from measured energy;
- calibrating low-power clocks when timing accuracy requires it.

Use an interrupt/event main loop that drains pending work and then enters sleep atomically. Let modules veto sleep states through a power manager if they own active operations. Reconcile watchdog coverage with sleep rather than silently disabling safety.

## Motors and control

Choose motor and driver from required torque, speed, position accuracy, duty cycle, lifetime, noise, cost, supply, and feedback. Use a driver/FET/H-bridge; never connect a motor directly to GPIO.

Plan:

- separate or adequately isolated motor and logic power;
- inrush, stall, regenerative current, flyback paths, heat, and brownout;
- hardware current limits, limit switches, emergency stop, and safe outputs at reset;
- home sensor and absolute or incremental encoder behavior;
- startup homing, lost-position recovery, jam/stall detection, and watchdog response.

Open-loop control is acceptable only when missed motion is tolerable or inherently detectable. Closed-loop control uses feedback and must be analyzed for stability.

For PID:

- define fixed loop period and units;
- clamp actuator output;
- prevent or unwind integral accumulation during saturation;
- handle derivative noise, often with filtering or derivative-on-measurement;
- define behavior on sensor failure and set-point jumps;
- log set point, measurement, error, terms, and output for tuning.

Start with proportional behavior, add damping/derivative as justified, then integral for steady-state error. Use a recognized tuning method and verify across load, voltage, temperature, friction, and mechanical extremes.

Use triangular, trapezoidal, or S-curve motion profiles to control velocity, acceleration, and jerk. A fastest move is not necessarily safe for the mechanism, payload, supply, or control loop.
