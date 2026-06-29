# Architecture and Pattern Selection

## Contents

1. Architecture method
2. Interfaces and ownership
3. Pattern catalog
4. Selection rules

## Architecture method

Treat firmware as one part of a physical product with a lifecycle: prototype, board bring-up, verification, production, deployment, update, maintenance, and retirement. The architecture must accommodate likely change without spending resources on hypothetical flexibility that has no credible use.

Use several small diagrams because each exposes different risks:

- A context diagram defines the system boundary and external actors.
- A hardware block diagram exposes physical interfaces, power domains, and bandwidth paths.
- An ownership or organigram view exposes call direction and shared resources.
- A layering diagram exposes abstraction boundaries and modules that should be joined or separated.
- A data-flow diagram exposes throughput, buffers, transformations, and latency.
- A state table exposes unhandled event/state pairs.

Shared resources increase complexity even if their driver is simple. Mark every shared bus, flash device, buffer, DMA engine, timer, and power rail. Define ownership, arbitration, priority, and behavior when unavailable.

## Interfaces and ownership

- Model a driver with a familiar lifecycle where it fits: initialize/open, close, read, write, control, status, and test.
- Do not force a device into that model when a domain-specific interface is clearer.
- Let a higher-level module initialize the dependencies it owns. Make repeated initialization safe where possible.
- Keep one authoritative board I/O map separate from functional modules.
- Pass the least data needed across a boundary.
- Keep mutable state private. Expose operations or immutable snapshots, not writable internals.
- State units, ranges, ownership, blocking behavior, ISR safety, thread safety, timeout behavior, and error semantics in the API contract.
- Prefer compile-time composition for fixed products; use runtime composition where variants, tests, or field configuration justify RAM and indirect-call costs.

## Pattern catalog

### Adapter

Use a driver or wrapper to translate a hardware/vendor interface into an application-owned interface. It isolates component or platform changes. Stacked adapters are reasonable, but measure their code, call, and latency overhead.

### Facade

Expose the intent of a subsystem instead of its low-level controls: `status_led_set()` rather than raw GPIO operations. Use it to reduce caller knowledge. A facade simplifies; an adapter primarily translates.

### Dependency injection

Supply a function table, object interface, callback, or context at initialization. Use it for host tests, alternative hardware, or runtime selection. Avoid injecting every small dependency; the resulting configuration can be harder to understand than direct composition.

### Singleton-like module context

Use one file-private instance when the hardware exists only once and explicit context passing adds no value. Do not expose writable globals. Prefer an explicit context when multiple instances, tests, or reentrancy matter.

### Model-view-controller sandbox

Separate the core algorithm/model from the physical view and user/control inputs. Run the model on a host with simulated inputs and visible outputs before hardware exists. This is especially effective for algorithms, displays, and state behavior.

### Command

Map decoded requests to handlers through a table. Keep transport/parsing, dispatch, and receiver logic separate. Use it for diagnostic consoles, manufacturing tests, and host protocols. Validate lengths, permissions, and parameters before dispatch.

### Publish/subscribe

Let publishers announce typed events without knowing individual consumers. Use it for time ticks, system events, or message routing. Bound queue depth and define delivery, ordering, overflow, and lifetime semantics.

### State machine and state pattern

Use when behavior depends on current state plus an event. Choose among:

- state-centric switch logic for simple systems;
- separated transition logic when transitions are regular;
- event-centric handling when few events drive many states;
- state objects when polymorphism is already appropriate;
- table-driven machines when many similar states/events benefit from dense review and generated data.

Always document invalid combinations and entry/exit actions. Prefer the implementation with the least duplicated code that remains easy to test and read.

### Strategy and template

Use Strategy to swap a family of algorithms behind one interface. Use Template to keep a processing skeleton fixed while replacing selected stages. Strategy favors composition and flexibility; Template favors a stable sequence.

### Pipeline / pipes and filters

Break a data stream into testable transformations. For each stage, state input/output type, rate, window, buffer, latency, and failure behavior. Remember that buffered-stage latency accumulates.

### Factory and flyweight

Use Factory to create or select implementations without coupling callers to concrete types. Use Flyweight to share repeated immutable assets such as glyphs or display resources. Keep ownership and lifetime explicit; avoid heap-heavy textbook implementations on constrained targets.

### Active object / actor

Give an RTOS task private state and one message queue, with a single message-wait point and event dispatch loop. Use for strong isolation or vendor frameworks. Avoid blocking elsewhere in the task and define queue-overflow behavior.

## Selection rules

1. Name the change or coupling the pattern addresses.
2. Compare it with a direct implementation.
3. Quantify code, RAM, cycles, latency, and cognitive cost.
4. Prefer the simpler solution until requirements justify the pattern.
5. Keep the pattern recognizable; a half-implemented pattern can obscure ownership.
6. Remove prototype flexibility that no longer serves the shipping product, using version control to retain history.
