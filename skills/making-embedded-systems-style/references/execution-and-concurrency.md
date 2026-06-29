# Execution and Concurrency

## Contents

1. Interrupt decisions
2. ISR and critical-section rules
3. Time and scheduling
4. State machines and main loops
5. Watchdogs

## Interrupt decisions

An interrupt adds context-switch cost, jitter, portability constraints, and difficult interleavings. Use one when:

- a deadline cannot tolerate polling latency;
- a rare event is expensive to poll;
- a peripheral needs short background service;
- DMA/FIFO completion must be captured;
- an event must wake a sleeping processor;
- a fault requires immediate handling.

Polling is often clearer when the main loop is already active and the check is cheap. Always put a timeout on hardware waits unless an infinite wait is itself a safe, specified state.

Calculate:

- interrupt rate;
- entry/exit and handler cycles;
- maximum time interrupts are disabled;
- longest higher-priority handler;
- worst-case response latency;
- stack consumed by worst-case nesting.

Avoid nested interrupts unless a measured deadline requires them and the priority model is documented.

## ISR and critical-section rules

In an ISR:

- identify and acknowledge every active source;
- capture only the data required to prevent loss;
- set a flag, increment a counter, enqueue an event, rotate a DMA buffer, or unblock a task;
- avoid allocation, formatted I/O, filesystem work, long copies, non-reentrant libraries, waits, and unbounded loops;
- make execution time bounded and observable.

Assume an interrupt occurs at the worst instruction.

`volatile` prevents stale compiler assumptions but provides neither atomicity nor ordering between cores/tasks. Use architecture atomics, RTOS primitives, or critical sections.

For a bare-metal critical section:

1. Save the current interrupt-enable state.
2. Disable the required interrupt scope.
3. Access the shared resource.
4. Restore the saved state.

Keep the section short. Naming or API structure should make interrupt-disabling behavior visible. If priorities are used, check for priority inversion around shared resources and debug/communication tasks.

## Time and scheduling

Use an unsigned monotonic tick. Write all elapsed-time and deadline logic to survive rollover. Decide whether a delay means "at least" or "no more than" the requested duration; tick boundaries and jitter prevent both simultaneously.

A cooperative scheduler is appropriate when tasks:

- run periodically or from queued events;
- are short and bounded;
- do not need preemption;
- can tolerate the worst-case sum of ready tasks.

Store next deadline, period, callback/context, and enabled state. Analyze all-tasks-ready behavior and watchdog timeout. If the scheduler grows priorities, blocking, dynamic task creation, and complex synchronization, use an RTOS instead of growing an accidental one.

For RTOS designs:

- define task ownership and stack size;
- prefer message queues over shared writable state;
- bound queue depth and blocking time;
- specify priority and mutex policy;
- measure stack high-water marks and worst-case response;
- keep ISR-to-task APIs appropriate for interrupt context.

## State machines and main loops

State machines represent behavior as state plus event. Document:

- initial and safe states;
- entry, ongoing, and exit actions;
- every event in every state, including invalid events;
- guarded transitions and timeouts;
- recovery and reset behavior.

Keep transition logic and hardware effects testable independently. Use tables for review even if the implementation uses control flow.

Choose a main-loop model deliberately:

- Polling loop: simplest, but blocking work delays everything.
- Interrupt-assisted loop: hardware handles precise trivial work; main handles policy.
- Event loop: ISRs set/queue events, main drains them in an explicit order.
- Cooperative scheduler: main runs due bounded tasks.
- Sleep/event loop: main drains all pending work atomically, then sleeps without a check-to-sleep race.
- Active objects: RTOS tasks own state and receive messages through one queue.

Flags coalesce repeated events. Use a counter or queue when losing repetitions is unacceptable.

## Watchdogs

A watchdog is the last recovery path, not normal error handling.

- Service it in one place reached only after required subsystems demonstrate progress.
- Do not service it from a periodic ISR; an otherwise dead system would appear healthy.
- Set the timeout above the proven worst-case healthy interval, including all cooperative tasks.
- Capture reset cause and enough persistent context to distinguish watchdog resets.
- Make debugging behavior explicit, but ensure production builds enable and verify the watchdog.
- Define the safe state after restart and prevent endless destructive reboot loops.
