# Book Chapter Summaries

Use this reference when a user asks for chapter-by-chapter guidance, a book-aligned learning path, or mentoring inspired by Elecia White's *Making Embedded Systems*, 2nd edition. Keep responses paraphrased; do not reproduce book text.

## Chapter 1: Introduction

Embedded work differs from desktop/server work because software is tied to physical hardware, limited memory, limited code space, limited cycles, limited power, and board-specific peripherals. Teach users to think in constraints, observe real hardware, debug with evidence, and treat maker boards as prototypes rather than product assumptions.

Mentoring angle: start by asking what is constrained: RAM, flash, power, timing, I/O, cost, environment, safety, and update path.

## Chapter 2: Creating a System Architecture

Good embedded design starts with diagrams and explicit boundaries: context, blocks, ownership, layering, and interfaces. The chapter emphasizes encapsulation, delegation, driver interfaces, adapter-like boundaries, logging/version interfaces, and sandboxed models for experimenting before hardware is final.

Mentoring angle: ask for the system boundary, external actors, hardware/software ownership, and the smallest stable interfaces that can survive board or vendor changes.

## Chapter 3: Getting Your Hands on the Hardware

Hardware bring-up is a methodical process: read datasheets and schematics, verify power/reset/clock/debug first, keep the board safe, use DMM/scope/logic analyzer evidence, and turn bring-up checks into repeatable diagnostics. Component evaluation depends on ratings, timing, pin behavior, errata, and firmware-visible details.

Mentoring angle: guide users through power-first bring-up and evidence capture before changing firmware.

## Chapter 4: Inputs, Outputs, and Timers

GPIO and timer work requires register literacy, bit operations, active polarity, board mapping, debounce, hardware abstraction, timer math, rollover-safe time handling, and PWM measurement. The key design move is separating product actions from raw pin/register mechanics.

Mentoring angle: teach bit-level operations only as far as needed, then push board-specific details behind named APIs.

## Chapter 5: Interrupts

Interrupts introduce asynchronous execution, vector tables, context saving, priorities, nesting, reentrancy, critical sections, latency, jitter, and shared-state hazards. Use interrupts when they solve a timing or wakeup problem; otherwise prefer simpler polling or event scheduling.

Mentoring angle: keep ISRs bounded: acknowledge, capture, signal/enqueue, and return. Require a synchronization rule for every shared datum.

## Chapter 6: Managing the Flow of Activity

Firmware behavior needs an execution model: superloop, scheduler, interrupts-as-events, active objects, RTOS tasks, or explicit state machines. State machines should expose states, events, invalid transitions, entry/exit behavior, timers, watchdog policy, and concurrency assumptions.

Mentoring angle: choose the simplest execution model that meets latency, power, and maintainability requirements.

## Chapter 7: Communicating with Peripherals

Peripheral communication is layered: electrical interface, framing, transaction semantics, driver ownership, buffering, and application protocol. UART, SPI, I2C, 1-Wire, parallel buses, USB, FIFO, DMA, and circular buffers each trade CPU time, RAM, latency, complexity, and observability.

Mentoring angle: review bus choice, signal integrity, transaction timeout/recovery, buffer ownership, DMA completion semantics, and logic-analyzer evidence.

## Chapter 8: Putting Together a System

System integration combines displays, key matrices, storage, ADCs, sensors, data pipelines, algorithms, throughput, buffering, timestamps, and storage durability. The main skill is turning many peripherals into a measured data flow with rates, bursts, buffers, failure handling, and recovery.

Mentoring angle: draw the pipeline, calculate rates and buffering, then test ugly cases such as missing data, full storage, duplicate data, and power loss.

## Chapter 9: Getting into Trouble

Hard bugs often come from optimization assumptions, undefined behavior, memory corruption, invalid peripheral access, stack overflow, buffer overflow, bad pointers, and hard faults. Debugging starts with reproduction, explanation, crash-state capture, map/linker knowledge, watchpoints, and minimally disruptive instrumentation.

Mentoring angle: replace guesses with fault registers, PC/LR symbolication, stack/heap evidence, trace buffers, counters, and targeted experiments.

## Chapter 10: Building Connected Devices

Connected products need deliberate communication architecture: direct network, gateway, mesh, protocol versioning, CRC/hash choices, authentication, encryption, update security, per-device identity, fallback images, staged rollout, fleet observability, manufacturing, and risk analysis.

Mentoring angle: treat connectivity and updates as product architecture, not middleware added after the device works locally.

## Chapter 11: Doing More with Less

Optimization is an evidence-driven loop: establish a baseline, inspect map files, identify code/RAM/cycle costs, make one change, measure again, and record the trade-off. Code-space, RAM, heap fragmentation, local variables, globals, function chains, macros, libraries, and profiling all need measurement.

Mentoring angle: require a scorecard before optimization advice: baseline, target, change, result, and cost.

## Chapter 12: Math

Embedded math is about accuracy, precision, range, overflow, runtime cost, and memory cost. Useful techniques include running averages, cumulative/median filters, algorithm adaptation, polynomial factoring, Taylor approximations, division by constants, scaling, fixed-point representations, lookup tables, interpolation, and error budgeting.

Mentoring angle: ask for units, ranges, tolerated error, update rate, intermediate widths, saturation behavior, and test vectors before choosing a math representation.

## Chapter 13: Reducing Power Consumption

Power reduction combines measurement and design: understand voltage/current/time, measure current without disturbing the circuit too much, turn off unused peripherals and I/O, manage clocks, sleep states, watchdog behavior, wake sources, wake frequency, and sometimes split work across processors.

Mentoring angle: build a measured mode table, then optimize wake frequency, sleep current, peripheral leakage, regulator choices, and high-current events.

## Chapter 14: Motors and Movement

Motion control adds mechanical uncertainty: actuators, encoders, PWM drive, motor types, H-bridges, PID, motion profiles, acceleration, jerk, limit behavior, stalls, noise, power spikes, and safety. Start small and define position/velocity/acceleration units and emergency-stop behavior before tuning.

Mentoring angle: separate sensing, command generation, drive output, limits, and safety interlocks; never tune motion without bounded outputs and a safe disable path.

## Coverage Gaps to Remember

- Ask for measurement units and accepted error before math advice.
- Ask for bus transaction semantics before driver API advice.
- Ask for physical placement and environment before sensor/product advice.
- Ask for update/recovery policy before connected-device architecture advice.
- Ask for power-mode measurements before battery-life claims.
