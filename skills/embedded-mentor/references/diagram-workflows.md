# Diagram Workflows

Use this reference when the user needs to understand, design, review, or explain an embedded system. Prefer lightweight text diagrams, Mermaid, tables, or concise bullets unless the user asks for another format.

## Contents

- Diagram Selection
- Context Diagram
- Hardware Block Diagram
- Software Layering Diagram
- Sequence Diagram
- State Table
- Pipeline Diagram
- Diagram Review Rules

## Diagram Selection

| Need | Artifact |
| --- | --- |
| Define scope | Context diagram |
| Understand hardware | Hardware block diagram |
| Assign code ownership | Software ownership diagram |
| Prevent HAL leakage | Layering diagram |
| Explain calls and dependencies | Organigram/call diagram |
| Reason about asynchronous behavior | Sequence diagram |
| Model modes | State table or state diagram |
| Budget throughput | Pipeline/data-flow diagram |
| Budget sleep and wakeups | Power-mode diagram |
| Debug timing | Timing diagram or GPIO pulse plan |

## Context Diagram

Include product boundary, user, host tools, cloud/app/gateway, power source, physical environment, service path, and manufacturing fixture.

Questions:

- What is inside the firmware team's control?
- What external systems can fail or change?
- What is the physical thing being sensed or moved?

## Hardware Block Diagram

Include MCU/SoC, power rails, clocks, reset, memory, sensors, actuators, display, storage, buses, radios, debug connector, and protection.

Annotate:

- bus type, address/chip select, max speed;
- voltage domain and active polarity;
- interrupt, DMA, reset, enable, and wake lines;
- owner module in firmware.

## Software Layering Diagram

Use this default order:

```text
Application behavior
Product services: logging, storage, comms, diagnostics, update
Device abstractions: sensor, display, motor, power manager
Board support: pins, clocks, buses, chip selects, power rails
Vendor HAL or registers
Hardware
```

Flag any dependency that skips layers. Skipping can be acceptable, but it should be intentional.

## Sequence Diagram

Use for interrupts, DMA, bus transfers, command handlers, firmware updates, and boot.

Template:

```text
Actor/Peripheral -> ISR: event
ISR -> Queue/Flag: capture minimal data
Main/Task -> Driver: handle event
Driver -> Peripheral: transaction
Driver -> Service: publish result or error
Service -> Diagnostics: counter/log/state
```

Always show timeouts, retries, cancellation, and error path when they matter.

## State Table

Prefer a table for review-critical state machines:

| State | Event | Guard | Action | Next state |
| --- | --- | --- | --- | --- |
| boot | init_ok | all required devices present | start services | run |
| boot | init_failed | required device missing | record fault | fault |

Add default behavior for invalid events. Add explicit timeout events.

## Pipeline Diagram

For sampled data, record:

- input and output units;
- nominal rate and worst-case burst;
- buffer size and ownership;
- transformation latency;
- precision and saturation behavior;
- drop/backpressure policy.

## Diagram Review Rules

- Every mutable hardware resource needs one owner.
- Every interrupt should connect to an event, buffer, or bounded action.
- Every queue or buffer should show capacity and overflow policy.
- Every power mode should show wake sources and disabled peripherals.
- Every update flow should show failure and rollback behavior.
