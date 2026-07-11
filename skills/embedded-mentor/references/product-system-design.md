# Product and System Design

Use this reference for embedded product creation, hardware/software integration, electronics planning, bring-up, power, connected devices, and production readiness.

## Product Definition

Start with constraints and success criteria:

- users, use cases, physical environment, installation, service model;
- safety, security, privacy, regulatory, and reliability expectations;
- target cost, volume, lifetime, battery life, and update policy;
- sensors, actuators, displays, radios, connectors, mechanical constraints, and enclosure;
- timing, data rates, storage, precision, accuracy, latency, and failure tolerance.

Convert vague goals into measurable budgets.

Before selecting parts or writing firmware, define:

- what must be true for a prototype, engineering sample, production unit, and field update;
- what failure modes are acceptable, degraded, unsafe, or service-requiring;
- what evidence proves the product works: tests, measurements, logs, calibration data, and acceptance limits.

## System Views

Create only the views needed for the decision:

- **Context**: product boundary, user, cloud/app/gateway, power, environment, service tools.
- **Hardware blocks**: MCU/SoC, memories, sensors, actuators, buses, radios, power rails, protection, connectors.
- **Software layers**: application, services, drivers, board support, vendor HAL/registers, bootloader.
- **Ownership**: which module owns each bus, peripheral, buffer, file, state machine, and power mode.
- **Data flow**: source rates, processing stages, buffering, storage, transport, and latency.
- **State flow**: boot, normal operation, low power, fault, update, manufacturing, calibration, service.
- **Power flow**: operating modes, wake sources, current per mode, startup current, battery and charging assumptions.

## Electronics Integration

For part selection and circuit review:

- Check voltage ranges, logic thresholds, current draw, peak current, startup behavior, temperature, package, lifecycle, and availability.
- Read absolute maximum ratings and recommended operating conditions separately.
- Check pullups, pin multiplexing, boot straps, reset, decoupling, crystal requirements, ESD/protection, and connector pinout.
- Confirm bus electrical requirements: I2C pullup sizing, SPI mode and speed, UART levels, USB routing, ADC source impedance, motor driver current and thermal limits.
- Capture firmware-visible hardware facts in board definitions: pin mapping, active polarity, bus address/chip select, ADC scale, calibration constants, and power controls.
- Treat component choice as a requirements decision: availability, lifecycle, package, power, accuracy, calibration, firmware complexity, and testability all matter.

## Bring-Up Sequence

1. Verify power rails, current draw, reset, boot mode, clock, and programming/debug access.
2. Flash the smallest known firmware and prove reset-cause reporting and one observable output.
3. Bring up console or command channel.
4. Validate each peripheral alone with diagnostics.
5. Exercise buses with low speed first, then target speed.
6. Add production-style tests for each hardware feature while details are fresh.
7. Integrate data producers and consumers after measuring individual timing and failure modes.
8. Record board revisions, component variants, errata, and required firmware workarounds.

## Connected and Updateable Devices

- Version every protocol and stored format.
- Authenticate update images; protect rollback policy deliberately.
- Use a fallback image, recovery mode, or external rescue path for failed updates.
- Design staged rollout and fleet observability before mass deployment.
- Include device identity, build info, reset cause, health counters, error counters, and last-update status.
- Threat-model physical access, debug ports, credentials, firmware extraction, cloud credentials, and supply-chain risks.

## Manufacturing and Service

Plan these early:

- programming fixture and test points;
- serial number, calibration data, MAC/device ID, certificates, and labels;
- production test commands with clear pass/fail outputs;
- golden sample behavior and acceptable tolerances;
- field logs, fault counters, service commands, and safe reset/update paths;
- board revision compatibility and factory recovery.

## Design Output Template

```text
Assumptions:
Requirements and budgets:
Architecture:
Hardware/software boundary:
Execution model:
Module ownership:
Data and timing budgets:
Power modes:
Failure handling:
Bring-up plan:
Verification plan:
Manufacturing/service plan:
Risks and decisions:
```
