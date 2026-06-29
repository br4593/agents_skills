# Firmware Code Structure

## Contents

1. Layered project layout
2. Module contract
3. Portable C patterns
4. Event and time patterns
5. Test structure

## Layered project layout

Adapt names to the existing project; do not reorganize a working repository solely to match this example.

```text
firmware/
├── app/                 product policy and state behavior
├── services/            logging, storage, update, diagnostics
├── algorithms/          hardware-independent transforms and control
├── devices/             component drivers: sensor, display, motor
├── platform/            MCU peripherals, clocks, DMA, interrupts
├── board/               revision-specific pins, buses, polarity, power
├── startup/             vectors, reset, linker integration
├── tests/
│   ├── host/            pure logic with fakes
│   └── target/          hardware and integration diagnostics
└── tools/               generators, map parsers, production utilities
```

Dependency direction should generally move downward. Application code may call services and devices; device code may call platform interfaces; board configuration binds instances. Lower layers must not call product policy. Events or callbacks can report upward without importing the application.

## Module contract

Each public header should reveal:

- purpose and lifecycle;
- owned resources and caller-owned buffers;
- units, ranges, and valid enum values;
- blocking and timeout behavior;
- concurrency, ISR, and reentrancy rules;
- returned errors and recovery expectations.

Each implementation should keep hardware constants and state file-private. Put register manipulation in the lowest practical layer and semantic operations above it.

Use one project-wide error vocabulary with success equal to zero. Return an error only if a caller can act on it or diagnostics need it. Handle locally recoverable conditions locally; propagate unrecoverable conditions with context.

## Portable C patterns

### Driver operations

Use function tables when substitution is useful:

```c
typedef struct {
    int (*read)(void *ctx, uint8_t *dst, size_t len);
    int (*write)(void *ctx, const uint8_t *src, size_t len);
    int (*control)(void *ctx, unsigned command, void *argument);
} device_ops_t;

typedef struct {
    const device_ops_t *ops;
    void *ctx;
} device_t;
```

Initialize the structure once. Validate it at the composition boundary, not on every hot-path call unless corruption is a credible risk.

### Idempotent initialization

Initialization should establish a known state even after partial setup:

```c
int sensor_init(sensor_t *sensor)
{
    if (sensor == NULL) {
        return ERROR_BAD_PARAMETER;
    }
    sensor->ready = false;
    platform_sensor_disable();
    platform_sensor_clear_pending();
    if (platform_sensor_configure() != 0) {
        return ERROR_HARDWARE;
    }
    sensor->ready = true;
    return ERROR_NONE;
}
```

Order interrupt initialization as disable, configure source, clear pending state, install/verify handler, then enable.

### Board mapping

Keep revision-specific facts declarative:

```c
typedef struct {
    gpio_pin_t status_led;
    bool status_led_active_low;
    spi_bus_t sensor_bus;
} board_config_t;

extern const board_config_t g_board;
```

Generate this data from the electrical I/O map when the project can maintain one source of truth.

### Error flow

Keep the success path visible:

```c
int subsystem_start(subsystem_t *self)
{
    int error = dependency_a_start();
    if (error == ERROR_NONE) {
        error = dependency_b_start();
    }
    if (error != ERROR_NONE) {
        subsystem_enter_safe_state(self);
    }
    return error;
}
```

Do not ignore a return merely because handling it is tedious. If ignoring is correct, make that decision explicit.

## Event and time patterns

### ISR-to-main handoff

Use flags only when event coalescing is acceptable. Use a counter or queue when every occurrence matters.

```c
static volatile uint32_t g_pending_events;

void TIMER_IRQHandler(void)
{
    timer_acknowledge_irq();
    g_pending_events |= EVENT_SAMPLE_DUE;
}
```

Read-modify-write may not be atomic. Use an architecture-supported atomic operation or a short save/disable/restore critical section. Preserve the previous interrupt state so nested critical sections remain correct.

### Rollover-safe deadlines

For unsigned time types, compare signed differences within half the counter range:

```c
static bool deadline_reached(uint32_t now, uint32_t deadline)
{
    return (int32_t)(now - deadline) >= 0;
}
```

Document the half-range limitation and use periodic addition (`deadline += period`) when cadence matters; using `now + period` adds execution jitter.

### Cooperative task

Each task must run to completion within a stated budget and must not hide indefinite waits. Split long work into bounded steps or use DMA/interrupt completion events.

### State table

Use generated tables for large regular machines, but validate every state/event cell and generated index. Keep the table source (CSV/YAML/etc.) authoritative and deterministic.

## Test structure

- Host-test algorithms, parsers, state transitions, error paths, and overflow boundaries.
- Substitute hardware through adapters or injected operations.
- Target-test registers, pin polarity, buses, DMA, timing, and electrical behavior.
- Keep bring-up tests callable from a diagnostic command layer when product security permits.
- Separate destructive tests from power-on self-tests.
- Preserve version, reset cause, POST results, and critical diagnostics for later retrieval.
