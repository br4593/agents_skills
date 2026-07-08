# Bring-Up Checklist

## Identity

- Board revision:
- MCU/SoC:
- Firmware image:
- Debugger/programmer:
- Power source/current limit:

## Before Power

- Visual inspection:
- Schematic revision checked:
- Shorts check on main rails:
- Boot straps checked:
- Debug connector orientation checked:

## First Power

- Input current:
- Rail voltages:
- Reset pin:
- Clock source:
- Boot mode:

## First Firmware

- Flash succeeds:
- Reset cause readable:
- One GPIO toggles:
- Console/diagnostic transport works:
- Version command works:

## Peripheral Bring-Up

| Peripheral | Power/enable | Bus pins | Interrupt/DMA | Diagnostic | Result |
| --- | --- | --- | --- | --- | --- |

## Production Hooks

- Self-test command:
- Calibration storage:
- Serial number/device identity:
- Fault counters:
- Recovery path:
