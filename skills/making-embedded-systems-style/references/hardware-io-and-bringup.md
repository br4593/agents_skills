# Hardware, I/O, and Bring-Up

## Contents

1. Integration flow
2. Datasheets and schematics
3. Bring-up method
4. Registers and GPIO
5. Inputs, timers, and PWM

## Integration flow

Plan hardware and software work around dependencies, not an idealized sequence. Before custom boards arrive:

- establish the toolchain and debugger on a development board;
- exercise risky processor peripherals and external components;
- review the processor pin map and schematic;
- write component-level hardware tests;
- define test points, diagnostic interfaces, and manufacturing needs.

Prioritize tests for the least understood or highest-consequence hardware. Reuse the same underlying drivers in bring-up, product, and manufacturing tests.

## Datasheets and schematics

Treat each chip as a new software library with an electrical API.

On a first datasheet pass, study:

- functional description and block diagram;
- pin names, direction, active polarity, multiplexing, and reset state;
- communication protocol, timing diagrams, setup/hold limits, and transaction sequences;
- register map, reset values, reserved bits, access types, and side effects;
- initialization, reset, startup delay, data-ready, error, and low-power behavior.

Return to absolute ratings, electrical characteristics, package pinout, and detailed timing when selecting parts or diagnosing signals. Always use the exact ordering code and latest errata.

On a schematic:

- trace power rails, grounds, reset, boot straps, clocks, debug, and programming paths first;
- map every processor pin to its net, direction, voltage domain, pull, polarity, and alternate function;
- check level shifting, chip selects, interrupts, enables, reset lines, and test points;
- note shared buses and components powered from switchable domains;
- compare the schematic with the BOM and fitted board revision.

## Bring-up method

1. Let hardware staff verify rails and shorts before broad firmware activation.
2. Confirm reset, clock, debug attachment, and the exact image running.
3. Start with one observable pin or serial byte.
4. Enable one subsystem at a time from processor outward.
5. Use minimal operations: toggle before driving a motor profile; read an identity register before streaming sensor data.
6. Probe physical signals and compare them with datasheet timing diagrams.
7. Repeat on more than one board to distinguish design, assembly, and software faults.
8. Automate the successful checks and preserve them for new revisions and manufacturing.

Useful tools include a current-limited supply, DMM, oscilloscope, logic analyzer, debug probe, USB-to-UART adapter at the correct voltage, test leads, and known-good spare boards. Test pins provide low-disturbance timing markers when logging changes behavior.

## Registers and GPIO

- Use vendor register definitions or a carefully reviewed typed memory map; do not scatter raw addresses.
- Mark memory-mapped registers volatile. This does not make multi-step operations atomic.
- Preserve reserved bits and understand write-one-to-clear, read-to-clear, write-only, set/clear alias, and shadow-register behavior.
- Prefer hardware set/clear/toggle registers when they avoid read-modify-write races.
- Use unsigned masks of the correct width and parenthesize shifts.
- Keep active-low interpretation at the board/device boundary so application logic uses semantic true/false values.
- Let each subsystem configure the pins it owns; keep the mapping itself centralized.
- Put unused and unpowered-peripheral pins into a documented safe electrical state.

When a signal fails, check pin multiplexing, direction, pull, drive strength, voltage domain, polarity, net identity, component orientation, and physical waveform before blaming the driver.

## Inputs, timers, and PWM

### Buttons and noisy digital inputs

Use polling unless the response deadline, wake-up need, or polling cost justifies an interrupt. Debounce against a component specification where available. A common software debounce samples periodically and accepts a new state only after a required run of consistent samples. Keep raw state, consistency count/time, and accepted state separate.

### Timers

Derive settings from:

```text
output_frequency = input_clock / (prescaler × period_count)
```

Account for zero-based registers, integer-only settings, clock-tree changes, oscillator tolerance, counter width, compare behavior, and output toggling that may require two events per full cycle. Search legal prescaler/period combinations and report actual frequency plus error rather than assuming an exact solution.

Use hardware compare/output features before generating high-rate interrupts. For long intervals, extend a hardware timer in software or use a wider timer while preserving rollover behavior.

### PWM

Define frequency independently from duty cycle. Verify the selected pin supports the timer channel and the load accepts the chosen PWM mode. For LEDs consider visible flicker; for motors consider driver requirements, switching losses, current ripple, and safe direction/dead-time behavior. Never drive a motor directly from a processor GPIO.
