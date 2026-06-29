# Data, Communications, and Storage

## Contents

1. Protocol evaluation
2. Multiplexed and less-common interfaces
3. FIFO, DMA, and circular buffers
4. Sensors and data pipelines
5. Displays and storage
6. Speeds-and-feeds calculations

## Protocol evaluation

For any local or remote protocol, identify:

- physical voltage and number of lines;
- explicit or implicit clock;
- controller/peripheral symmetry;
- full- or half-duplex operation;
- point-to-point, chip-select, or addressed topology;
- framing, byte/bit order, clock phase/polarity, and flow control;
- nominal and maximum clock/baud rate;
- payload throughput after overhead;
- distance, noise, pull, termination, and level-shifting limits;
- timeout, retry, duplication, ordering, and error-detection behavior.

Use a logic analyzer or oscilloscope to match observed transactions with timing diagrams. Review vendor examples for error handling, timeout behavior, reentrancy, and production suitability.

UART is simple and valuable for diagnostics but has framing overhead and requires both sides to agree on timing. SPI is fast and simple on-board but consumes chip-select lines and is always clocked by the controller. I2C saves pins and provides addressing but depends on pull-ups, bus capacitance, open-drain behavior, and recovery from a stuck participant. Select from product constraints, not protocol preference.

## Multiplexed and less-common interfaces

Treat 1-Wire, dual/quad SPI, USB, parallel buses, and vendor-specific links with the same layered analysis. Bit banging can fill a missing hardware feature, but quantify its interrupt rate, jitter, CPU load, electrical timing, and portability before accepting it.

For a key matrix, scan rows and read columns in a deterministic cadence. Debounce logical keys, not raw scan edges. Analyze ghosting and rollover; add diodes or restrict simultaneous keys when hardware cannot disambiguate them.

For segmented displays, multiplex shared segment lines while enabling one digit/common at a time. Refresh fast enough to avoid visible flicker, keep duty cycle/brightness consistent, and update a shadow frame atomically to prevent torn digits. Charlieplexing saves pins but sharply increases scan and high-impedance-state complexity.

For pixel displays, separate immutable assets from changeable state. Decide whether the system uses a full frame buffer, partial tiles, line buffers, or direct writes from the RAM and bandwidth budgets.

## FIFO, DMA, and circular buffers

Prefer, in increasing throughput efficiency:

1. hardware peripheral over bit banging;
2. peripheral FIFO over one interrupt per byte;
3. DMA over CPU-managed transfer for large or continuous blocks;
4. ping-pong DMA buffers when processing and transfer must overlap.

Set FIFO interrupt thresholds from bus data rate and worst-case service latency. Leave margin for higher-priority work.

For DMA define:

- source, destination, direction, width, count, and increment mode;
- ownership before, during, and after transfer;
- cache coherency/alignment requirements;
- half/full/error interrupts;
- behavior when the next buffer is not ready.

A circular buffer decouples a producer's instantaneous rate from a consumer's chunking. Define:

- storage and element size;
- read and write ownership;
- empty/full representation;
- overrun and underrun policy;
- atomicity of indices;
- whether zero-copy references remain valid.

Power-of-two capacity can replace modulo with masking, but only when the representation and arithmetic are proven correct. Leaving one element unused often makes single-producer/single-consumer ownership safer than sharing a count variable.

## Sensors and data pipelines

Separate event-driven behavior from continuous data flow. A data pipeline should state for every stage:

- sample type, units, width, and valid range;
- nominal, burst, and worst-case rate;
- input window and output cadence;
- processing budget and accumulated latency;
- buffer ownership and capacity;
- calibration, clipping, missing-data, and restart behavior.

Digital sensors offload conversion and sometimes compensation, but still require throughput, timing, and failure analysis. Analog systems require sample-rate, resolution, signal-to-noise, anti-aliasing, calibration, temperature, and numerical-error analysis.

Use Strategy for replaceable algorithms, Template for a fixed acquisition/process/output sequence, and Pipeline for independently testable stages. Test every optimized algorithm against a trusted reference over boundary and randomized inputs.

## Displays and storage

For displays, calculate asset size, frame/update bandwidth, tearing constraints, and whether rendering needs a full frame, tiles, lines, or direct draw. Share immutable glyphs/assets rather than duplicating them.

For flash:

- distinguish read, program, and erase granularity/time;
- account for erase-before-write and endurance;
- buffer data produced during worst-case erase;
- serialize shared access and analyze priority inversion;
- choose raw records, key-value storage, emulated EEPROM, or a power-loss-tolerant filesystem from access needs;
- version stored formats.

Metadata is part of the storage budget: timestamps, sequence numbers, units, calibration version, validity, source, and checksums. Prefer UTC for absolute time and define behavior before time is synchronized.

Power can fail during every state transition. Make updates recoverable with append/commit records, dual copies, journaling, or checksummed records. On boot, distinguish committed, incomplete, duplicate, and corrupt data. Decide whether the oldest or newest data is discarded when storage fills.

## Speeds-and-feeds calculations

Start with:

```text
payload_rate = sample_rate × channels × bytes_per_sample
bus_rate_required = payload_rate × framing_and_protocol_factor
burst_storage = payload_rate × maximum_disconnected_or_busy_time
pipeline_latency = sum(stage_processing + stage_buffering + queue_delay)
```

For every shared bus and memory, calculate nominal and worst-case utilization. Include command bytes, addresses, gaps, retries, erases, display traffic, and simultaneous acquisition/readout. Do not operate a continuous resource at theoretical 100% utilization; preserve measurable margin.

Check:

- Can acquisition continue during storage erase, radio transfer, display refresh, and firmware update?
- What happens when producer average rate exceeds consumer average rate?
- What data may be dropped, compressed, summarized, or processed in reduced mode?
- How long can each backpressure condition persist?
- Are units bits versus bytes and decimal versus binary prefixes consistent?
