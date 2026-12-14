# 00: Overview

## Purpose
A 10-inch mini rack homelab (Kubernetes cluster, networking, storage) with custom 3D-printed mounts,
documented well enough for someone else to reproduce it.

## Goals
| ID | Requirement | Status | Source |
|---|---|---|---|
| SYS-001 | The rack front shall be clean and uncluttered; no PC I/O cables shall be visible from the front. | Baseline | v0 |
| SYS-002 | All PC I/O (Ethernet, HDMI, USB, power) shall exit at the **rear**. | Baseline | v0 |
| SYS-003 | Ethernet shall route from a rear keystone patch panel to a front patch panel. | REVISIT (now one panel per switch: NET-008..NET-010, [ADR 0005](../decisions/0005-one-patch-panel-per-switch.md)) | v0 |
| SYS-004 | Each compute node shall be individually power-controllable (on/off/hard reset). | REVISIT | v0 decision, see [04-power](04-power.md) |
| SYS-005 | All mounts shall be 3D-printable on the target printer without buying extra hardware beyond common M3/M4/M5 fasteners. | Baseline | v0 |
| SYS-006 | The design shall be reproducible by others: parametric source, STLs, BOM, print settings and assembly steps published per module. | New | Owner: public repo |

## Non-goals
- Not a 19" rack design.
- No commercial or off-the-shelf mounts where a printed part is practical (the point is the hands-on build).
- TBD: add any further non-goals.

## Success criteria
- [ ] Every module printed, test-fitted and installed.
- [ ] Every node can be power-cycled remotely and individually.
- [ ] Steady-state temperatures are within limits (see COOL requirements).
- [ ] The repo contains everything needed to rebuild: requirements → decisions → design → STL → build log.
