# State Machine Template

## Purpose

## States

| State | Meaning | Entry action | Exit action |
| --- | --- | --- | --- |
| boot | | | |
| run | | | |
| fault | | | |

## Events

| Event | Source | Payload | Notes |
| --- | --- | --- | --- |
| init_ok | | | |
| timeout | timer | | |
| fault_detected | | | |

## Transitions

| Current state | Event | Guard | Action | Next state |
| --- | --- | --- | --- | --- |
| boot | init_ok | | | run |
| boot | timeout | | record fault | fault |

## Review Points

- Invalid event behavior:
- Timeout behavior:
- Recovery behavior:
- Concurrency assumptions:
- Test cases:
