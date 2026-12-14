# 0001: Stack MeLEs flat with power in the same mount

- **Status:** Under review (redesign: power approach changing)
- **Date:** 2026-12-13 (recorded from v0)
- **Requirements:** GEAR-002, GEAR-003, PWR-002

## Context
3 MeLE nodes plus 3 wall-wart bricks with their extension sockets all need rack space.

## Options considered
1. 2U side-bay (PCs in one column, power beside them): **rejected**, three brick-plus-socket pairs didn't fit ([prior-art](../prior-art/10in-rack-homelab-v0/archive/mele-2U-sidebay-superseded/)).
2. 4U with PCs upright, passive cooling.
3. 3U with PCs flat on ledges above a power tier: **chosen in v0**.

## Decision
v0: option 3.

## Consequences
Tight 7.8 mm gaps between PCs need forced airflow (see [0003](0003-3u-with-side-fans.md)); only 2 mm between bricks and the lowest PC ledge.
