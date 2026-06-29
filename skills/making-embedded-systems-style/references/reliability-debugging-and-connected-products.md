# Reliability, Debugging, and Connected Products

## Contents

1. Error and test strategy
2. Debugging difficult failures
3. Fault capture
4. Connected-device protocols and security
5. Firmware update, fleet health, and manufacturing

## Error and test strategy

Choose failure behavior from product consequences:

- fail safe and loudly when continued operation is hazardous;
- degrade gracefully when partial service is more valuable than shutdown;
- retry only bounded, plausibly transient faults;
- reset only when local recovery cannot restore a known state.

Use one compact error vocabulary across layers and preserve detailed context in diagnostics. Assertions represent violated developer assumptions; define whether development stops, logs, breaks, resets, or enters a safe state. Do not use assertions for expected environmental failures.

Maintain three test classes:

- Power-on self-test: quick, nondestructive checks necessary for safe operation.
- Host/unit tests: logic, edge cases, parsers, algorithms, and state behavior.
- Target diagnostics: hardware/software integration, destructive tests, timing, and manufacturing.

Retain accessible firmware version, build identity, board revision, POST result, reset cause, update status, and critical errors.

Logging changes timing and power. Support severity/category filtering, deferred output, compact binary records, and a small RAM trace ring for timing-sensitive paths. Test pins are often better than text for precise timing.

## Debugging difficult failures

Begin with:

- power and clocks;
- exact board/component identity;
- exact image and build options;
- reproducibility on another unit;
- latest errata;
- minimum failing subsystem;
- optimization dependence;
- uninitialized state, bounds, stack, alignment, and timing.

Work two loops:

1. Reproduce: record all steps, minimize code and stimulus, locate the introducing revision, and make the failure happen on demand.
2. Explain: describe exact symptoms, enumerate causes that could produce them, take notes on each experiment, and explain the system aloud or in writing.

Do not accept "impossible." Do not assume an optimization-sensitive failure is a compiler defect. Check volatile access, undefined behavior, lifetime, initialization, aliasing, bounds, alignment, races, and timing.

Use compiler warnings and static analysis aggressively for project code. Isolate vendor warnings rather than normalizing warning noise. Keep vendor modifications small and traceable so upgrades remain possible.

## Fault capture

Deliberately exercise fault handling on development hardware: divide by zero where supported, invalid access, unaligned access, bad instruction, stack overflow, and watchdog reset. Learn the target's actual fault registers and stack frame before a field failure.

Capture, subject to platform support:

- fault and reset cause registers;
- stacked program counter, link register, stack pointer, status register, and general registers;
- active task/interrupt;
- build and firmware identity;
- recent compact trace events;
- stack bounds/high-water state.

Store a bounded crash record in retained RAM or nonvolatile memory with a validity marker and checksum. Avoid recursive faults while capturing it. Decode addresses against the exact ELF/map file. Clear or age records so one crash does not create an endless report/reset loop.

## Connected-device protocols and security

Document the host/device interface independently from either implementation. Every protocol needs:

- protocol and schema version;
- length and bounds;
- byte order and units;
- identity, sequence, and timestamp semantics;
- integrity check suitable for expected corruption;
- timeout, retry, replay, duplication, and compatibility behavior.

Checksums detect simple corruption; CRCs better detect common burst and ordering errors; cryptographic authentication protects against intentional modification. Do not treat a CRC as security.

Perform threat and privacy analysis across device, debug port, manufacturing, gateway, network, cloud, update pipeline, keys, source control, and support tools. Use current platform and vetted cryptographic libraries. Never invent cryptography. Plan key generation, storage, rotation, revocation, per-unit identity, debug locking, and recovery as lifecycle concerns.

Choose network topology deliberately. Direct Ethernet/Wi-Fi simplifies system shape but moves a full network stack onto the device. A gateway can absorb protocol, update, and cloud complexity but becomes a critical product component with its own software lifecycle. A mesh can extend reach but adds routing, loop prevention, reconfiguration, latency, sleep, and lost-node behavior. Prefer precertified radio modules until product scale and verified expertise justify custom radio work.

## Firmware update, fleet health, and manufacturing

Build update support early. A robust design commonly separates a minimal boot/update authority from the application and stages a complete candidate image before activation.

Before activation verify:

- target/product and hardware compatibility;
- version and rollback policy;
- complete length and cryptographic integrity/authenticity;
- sufficient power and storage;
- all coordinated firmware components.

Make activation power-loss-safe. Keep a known-good or recovery image when storage permits. Detect repeated boot failure and roll back or enter a serviceable recovery mode. Never allow a field update path that cannot itself be repaired or recovered.

Roll out in stages and compare health with a control population. Track:

- firmware/hardware version;
- boot/reset cause and crash signature;
- battery/voltage and active-versus-sleep time;
- update state and rollback count;
- bounded heartbeat and subsystem health.

At manufacturing, provide deterministic pass/fail tests, parallel programming support, serialization, calibration, secure provisioning, and traceability. Separate provisioning from customer onboarding. Design radio tests for a dense, noisy factory environment.
