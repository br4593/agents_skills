# Firmware Design Patterns

Use this reference for code architecture, module design, firmware implementation, and pattern selection.

## Contents

- Module Boundary Rules
- Useful Embedded Patterns
- Execution Model Selection
- Driver API Shape
- Firmware Test Strategy
- Code Smells

## Module Boundary Rules

- Put board-specific pin, clock, and peripheral selections in a board layer.
- Put vendor HAL or register access behind a narrow driver or adapter.
- Keep application policy above hardware mechanisms.
- Make ownership explicit: one module initializes, configures, and mutates each hardware resource.
- Define initialization order, failure behavior, concurrency assumptions, and shutdown or low-power behavior.
- Keep interfaces small enough to fake in host tests.

## Useful Embedded Patterns

### Facade

Use a simple product-level API over scattered hardware details.

Example: `status_led_set(LED_STATE_ERROR)` instead of exposing GPIO port, pin, polarity, and timer configuration to application code.

### Adapter

Use when vendor APIs, board revisions, or chip variants differ but the application behavior is stable.

Example: an `imu_bus` adapter with SPI and I2C implementations.

### Command

Use for diagnostic shells, manufacturing tests, bootloader commands, protocol handlers, and repeatable hardware checks.

Keep parsing separate from command execution. Include permissions, timeouts, and result codes for product commands.

### Dependency Injection

Use when a module needs test substitutes, board variants, or optional services.

In C, pass function tables, handles, or explicit dependencies at init time. Avoid global hidden dependencies unless the project is deliberately tiny.

### State Machine

Use when behavior depends on history, modes, events, timeouts, or invalid transitions.

Prefer an explicit state/event table for review-critical behavior. Include entry actions, exit actions, guards, timeout events, and error states.

### Strategy

Use when algorithms vary while data flow remains stable.

Example: selectable filtering, calibration, control mode, compression, or sensor-fusion algorithm.

### Pipeline and Filter

Use for sampled data: acquire, validate, calibrate, filter, classify, publish, store.

Record units, sample rates, latency, precision, saturation behavior, and buffer ownership at each stage.

### Circular Buffer

Use between interrupt/DMA producers and foreground consumers, or between tasks with bounded rates.

Define full/empty behavior, overflow policy, atomicity, memory barriers where required, and whether operations are single-producer/single-consumer.

### Active Object

Use when a subsystem owns state and processes events serially from a queue.

This often avoids broad locks while keeping concurrency explicit.

## Execution Model Selection

- **Superloop**: best for small systems with simple polling and loose deadlines.
- **Cooperative scheduler**: good for periodic work with bounded task runtimes.
- **Interrupt plus event queue**: good for external events, deadlines, wakeups, and data capture.
- **RTOS**: justified by blocking I/O, independent activities, isolation, middleware, or scheduling needs.
- **DMA**: justified by throughput, CPU budget, or precise timing, but it adds cache, ownership, and completion-state complexity.

Choose the simplest model that meets measured latency, power, and maintainability requirements.

## Peripheral Communication Review

Before implementing or reviewing a bus driver, define:

- electrical layer: voltage, pullups, termination, distance, idle state, and speed;
- transaction layer: framing, chip select/addressing, command/response shape, endian, CRC/checksum, and timeout;
- ownership layer: which module owns the bus, DMA channel, FIFO, buffer, and callback;
- recovery layer: stuck bus, missing device, overrun, partial transfer, retry, reset, and error counters;
- observability layer: logic-analyzer decode, GPIO timing marks, counters, and diagnostic commands.

Use FIFO or DMA only after the ownership and completion rules are explicit. DMA adds buffer lifetime, cache coherency, alignment, half/full completion, abort, and error-path complexity.

## Driver API Shape

Prefer APIs that expose product intent and failure behavior:

```c
typedef enum {
    SENSOR_OK = 0,
    SENSOR_ERR_TIMEOUT,
    SENSOR_ERR_CRC,
    SENSOR_ERR_NOT_PRESENT,
} sensor_status_t;

typedef struct {
    int32_t temperature_mdeg_c;
    uint32_t timestamp_ms;
} sensor_sample_t;

sensor_status_t sensor_init(void);
sensor_status_t sensor_read(sensor_sample_t *sample);
```

Clarify whether functions block, can be called from ISR context, are thread-safe, and preserve data on failure.

For file-like, stream-like, or bus-like devices, define the semantics before copying an `open`, `close`, `read`, `write`, or `ioctl` shape:

- ownership of handles and buffers;
- blocking, timeout, and partial-transfer behavior;
- whether reads consume data or peek;
- what errors are retryable;
- what state remains valid after a timeout, reset, or bus fault.

## Firmware Test Strategy

- Unit test pure logic on the host: state machines, parsers, filters, math, ring buffers, and protocol framing.
- Fake hardware-facing interfaces; do not fake the vendor HAL directly unless that is the project boundary.
- Use hardware-in-loop tests for timing, electrical behavior, power, boot, reset, watchdog, update, and bus recovery.
- Add command-driven diagnostics for board bring-up and manufacturing.
- Keep regression tests for every fixed hard fault, buffer overflow, protocol edge case, and update failure.

## Code Smells

- Application code manipulates registers or board pins directly.
- Multiple modules initialize or reconfigure the same peripheral.
- ISRs allocate memory, log slowly, block, parse large messages, or call non-ISR-safe APIs.
- Shared data crosses ISR/task boundaries without a clear synchronization rule.
- Magic delays replace readiness checks or timeouts.
- Error codes are ignored, collapsed, or logged without recovery behavior.
- Heap allocation appears in long-running control paths without bounds and fragmentation analysis.
- Driver code has no way to run without the board, making logic untestable.
