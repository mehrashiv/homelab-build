# 0002: Separate power path per node

- **Status:** Under review
- **Date:** 2026-12-13 (recorded from v0)
- **Requirements:** SYS-004, PWR-001

## Context
Each Kubernetes node must be hard-resettable on its own, including when it's frozen.

## Decision
v0: one extension cord per brick, each on its own switched outlet of a remote power strip.

## Consequences
Needs a strip with per-outlet switching (unknown for the existing strip, Q5). Wake-on-LAN alone cannot hard-reset a frozen node.
