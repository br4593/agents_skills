# Hardware Bring-Up Labs

Use this reference when teaching or guiding practical embedded work on real boards, datasheets, schematics, GPIO, timers, buses, instruments, diagnostics, or manufacturing tests.

## Bring-Up Lab Sequence

1. Identify board revision, MCU/SoC, debugger, power source, and firmware image.
2. Inspect schematic for power, reset, boot straps, clock, debug connector, and one simple output.
3. Verify rails and current limit before flashing.
4. Flash minimal firmware that reports build info, reset cause, and toggles one observable output.
5. Bring up console or command transport.
6. Add diagnostics for one peripheral at a time.
7. Convert diagnostics into production-test commands where possible.

## Datasheet Reading Lab

Ask the user to find:

- absolute maximum ratings versus recommended operating conditions;
- supply voltage, current, temperature, startup timing;
- pinout, active polarity, reset behavior, and boot state;
- bus protocol, register map, timing diagrams, and status flags;
- application circuit, layout notes, errata, and package lifecycle.

Output:

```text
Part:
Firmware-visible pins:
Power and timing requirements:
Register/status model:
Initialization sequence:
Fault and timeout behavior:
Open questions:
```

## Schematic Reading Lab

Trace these paths:

- power input to regulators to MCU and peripherals;
- reset/debug/programming;
- MCU pins to external components;
- bus pullups, chip selects, interrupts, enables;
- analog front ends, dividers, filters, and reference voltages;
- motor, relay, LED, and high-current paths.

Check active polarity, connector orientation, protection, and test points.

## GPIO Lab

1. Confirm pin mux, direction, pullup/down, drive strength, and reset state.
2. Toggle with a slow visible rate.
3. Toggle with a scope-visible rate.
4. Wrap board-specific details behind a named product API.
5. Test active-high and active-low behavior explicitly.

## Register and Board-Mapping Lab

- Identify whether a register is read-only, write-only, read/write, write-one-to-clear, set/clear alias, or requires an unlock sequence.
- Prefer atomic set/clear registers where available instead of read-modify-write on shared hardware state.
- Capture board facts in one mapping layer: port, pin, mux, active polarity, reset state, pull resistor, drive strength, and product name.
- Test board revisions separately; do not let application logic depend on raw pin numbers or register layouts.

## Button and Debounce Lab

- Observe the raw signal on a scope or logic analyzer when possible.
- Choose polling, timer sampling, interrupt-plus-delay, or hardware debounce deliberately.
- Define press, release, long press, repeated press, and invalid bounce behavior.
- Test both clean and noisy input.

## Timer and PWM Lab

- Identify input clock and prescaler options.
- Calculate compare value and expected error.
- Confirm rollover behavior and zero-based counting.
- Use `scripts/timer_calc.py` for candidate settings.
- Measure output frequency and duty cycle on hardware.

## Bus Lab

For UART, SPI, I2C, or similar:

- verify voltage levels and pins first;
- start below target speed;
- decode transactions with a logic analyzer if available;
- add timeout and bus recovery behavior;
- check framing, endian, CRC/checksum, and register auto-increment behavior.
- define who owns chip select, transaction framing, retries, and error counters.

## Diagnostic Command Lab

Minimum commands:

- `version`: build, board, git/version, protocol version;
- `reset_cause`: last reset source and fault counters;
- `gpio`: read/write safe test pins;
- `self_test`: run power-on or manufacturing checks;
- `peripheral_test`: exercise one device at a time;
- `health`: report counters, queues, stack margin, storage state.

Keep dangerous commands gated by build, permission, or physical mode.
