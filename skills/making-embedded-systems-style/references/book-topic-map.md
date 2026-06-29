# Book Topic Map

This map verifies coverage of the source's engineering domains. It is a paraphrased index, not a substitute for the book.

| Chapter | Domain carried into this skill |
|---|---|
| 1. Introduction | Purpose-built systems, lifecycle constraints, modularity, encapsulation, testability, documentation, evidence-led optimization |
| 2. Creating a System Architecture | Context/block/ownership/layer diagrams, designing for change, driver interfaces, adapters, logging, singleton-like context, MVC sandbox |
| 3. Getting Your Hands on the Hardware | Hardware/software workflow, datasheets, schematics, bring-up, instruments, POST/unit/target tests, commands, consistent error handling |
| 4. Inputs, Outputs, and Timers | Register/bit operations, board maps, GPIO facade, input/debounce, dependency injection, timer calculations, PWM, prototype cleanup |
| 5. Interrupts | IRQ mechanics, priorities, vector table, reentrancy, critical sections, latency, polling, rollover-safe time, tiny scheduler, publish/subscribe |
| 6. Managing the Flow of Activity | Tasks, races, priority inversion, state-machine forms, watchdog, polling/event/scheduler/active-object main loops |
| 7. Communicating with Peripherals | Protocol selection, UART/SPI/I2C and related buses, data-ready flow, FIFO, DMA, ping-pong and circular buffers |
| 8. Putting Together a System | Displays/assets, flyweight/factory, external flash/filesystems, sensors, Strategy/Template/Pipeline, bandwidth and buffer budgets |
| 9. Getting into Trouble | Warnings and optimizations, reproducible/explainable bugs, undefined behavior, hard faults, core dumps, avoiding clever fragility |
| 10. Building Connected Devices | Network topology, robust/versioned protocols, CRC versus security, risk analysis, secure update/recovery, staged rollout, fleet and manufacturing |
| 11. Doing More with Less | Map files, libraries, code/RAM/stack, allocation, profiling, memory/cycle trade-offs, lookup tables, constrained assembly |
| 12. Math | Accuracy versus precision, cost of operations, averages/variance, known algorithms, factoring/series/scaling, lookup/interpolation, fixed-point, embedded ML verification |
| 13. Reducing Power Consumption | Power/current/energy measurement, operating-mode budgets, peripherals/GPIO/clocks, sleep event loop, watchdog and wake batching |
| 14. Motors and Movement | Actuator/motor selection, encoders/homing, drivers and power hazards, open/closed loop, PID, motion profiles, mechanical safety |

The book emphasizes bare-metal systems, but the principles transfer to RTOS firmware. When an RTOS or current security/safety standard applies, combine these principles with that platform's authoritative documentation and project requirements.
