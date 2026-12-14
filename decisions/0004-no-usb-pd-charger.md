# 0004: No USB-PD multi-port charger

- **Status:** Accepted
- **Date:** 2026-12-13 (recorded from v0)
- **Requirements:** GEAR-100

## Context
MeLE Quieter2 takes fixed 12 V / 2 A over USB-C and does not negotiate USB-PD.

## Decision
Never power MeLEs from a USB-PD charger or PDU USB-C ports (including the USP-PDU-Pro's).

## Consequences
Power has to come from the original bricks or a fixed 12 V DC source with passive pass-through cables.
