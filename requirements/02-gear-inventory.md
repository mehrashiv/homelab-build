# 02: Gear inventory

> **REVISIT:** the owner is changing the gear list. Rows will be added or dropped once the new list arrives.

| ID | Item | Qty | Size W × D × H (mm) | Key facts | Module | Status | Evidence |
|---|---|---|---|---|---|---|---|
| GEAR-001 | UniFi USW-Pro-XG-8-PoE | 1 | 210.4 × 173.8 × 43.7 | Taller than a 1U panel (43.66 mm), so it needs 2U | [unifi-switch](../modules/unifi-switch/) | Baseline | [spec](../reference/photos/unifi-switch-dimensions.png) |
| GEAR-002 | MeLE Quieter2 (2D/2Q), Kubernetes nodes | 3 | 131 × 81 × 18.3 | Fanless. **12 V / 2 A over USB-C, not USB-PD.** Main I/O on one long edge (to the rear); USB on the opposite long edge | [mele-cluster](../modules/mele-cluster/) | Baseline | [length](../reference/photos/mele-length.jpg), [width](../reference/photos/mele-width.jpg), [thickness](../reference/photos/mele-thickness.jpg) |
| GEAR-003 | MeLE power brick (wall-wart) | 3 | ≈ 70 × 49 × 29 | US prongs on a removable "PUSH" clip at one end of a large face; DC cable exits the opposite short end | [power](../modules/power/) | REVISIT | [length](../reference/photos/brick-length.jpg), [height](../reference/photos/brick-height.jpg), [cable end](../reference/photos/brick-cable-end-width.jpg), [clip](../reference/photos/brick-plug-clip.jpg), [on strip](../reference/photos/mele-bricks-on-strip.jpg) |
| GEAR-004 | Sodola 9-port 2.5G switch | 1 | TBD | | [sodola-switch](../modules/sodola-switch/) | TBD | |
| GEAR-005 | Minisforum NAD9 | 1 | TBD | | [nad9](../modules/nad9/) | TBD | |
| GEAR-006 | Intel NUC (model TBD) | 1 | TBD | | [nuc](../modules/nuc/) | TBD | |
| GEAR-007 | Keystone patch panel(s), front + rear | TBD | TBD | | [patch-panels](../modules/patch-panels/) | TBD | |
| GEAR-008 | GL.iNet GL-RM4PE KVM (planned) | 1 | TBD | | [kvm](../modules/kvm/) | TBD | |
| GEAR-009 | 19" remote-controlled power strip (outside the rack) | 1 | n/a | Outlet type and per-outlet switching unknown | [power](../modules/power/) | REVISIT | |
| GEAR-010 | 120 mm fans (v0 plan: Noctua NF-A12x25 5V) | 2 | 120 × 120 × 25 | | [cooling](../modules/cooling/) | REVISIT | |
| GEAR-011 | Extension cords, short, equal length | 3 | Socket ≤ 38 × 38 mm (v0 pocket) | Candidate in photo | [power](../modules/power/) | REVISIT | [photo](../reference/photos/extension-cord-candidate.jpg) |

## Hard rules from the gear
| ID | Requirement | Status | Source |
|---|---|---|---|
| GEAR-100 | MeLE nodes shall be powered from a fixed 12 V source. A USB-PD charger shall **not** be used. | Baseline | v0 |
| GEAR-101 | The UniFi switch shall get 2U (body 43.7 mm > 1U panel 43.66 mm). | Baseline | GEAR-001 |
