# 03: Rack layout (10U)

> **TBD:** the owner will provide the new layout. v0 used 2U for the UniFi switch and 3U for MeLE + power + fans.

| U (top = 10) | Front | Rear | Module | Status |
|---|---|---|---|---|
| 10 | | | | TBD |
| 9 | | | | TBD |
| 8 | | | | TBD |
| 7 | | | | TBD |
| 6 | | | | TBD |
| 5 | | | | TBD |
| 4 | | | | TBD |
| 3 | | | | TBD |
| 2 | | | | TBD |
| 1 | | | | TBD |

| ID | Requirement | Status | Source |
|---|---|---|---|
| LAY-001 | Total allocation shall be ≤ 10U, including patch panels and any power/fan units. | Baseline | RACK-001 |
| LAY-002 | Heavier gear should sit lower in the rack. | New | |
| LAY-003 | Airflow paths shall not be blocked by an adjacent module (see COOL). | New | |
| LAY-004 | The two switches and the KVM shall sit in the middle of the rack, with the PCs above and below them. | New | Owner, 2026-12-13 ([ADR 0005](../decisions/0005-one-patch-panel-per-switch.md)) |
| LAY-005 | Each PC shall sit on the side nearer the switch it connects to: 3× MeLE and the NUC near the Sodola; the NAD9 near the UniFi (NET-014). Each switch's panel unit sits near its switch. | New | Owner, 2026-12-13 (Q18) |
| LAY-006 | The Jetway firewall (GEAR-013) shall have a place in the rack. Position TBD (likely near the UniFi, its uplink). | TBD (Q24, Q25) | Owner, 2026-12-13 (Q20) |
| LAY-007 | The KVM rear panel shall sit at the rack's rear. If it is part of the KVM tray (ADR 0006, proposed), it takes the KVM's U position (LAY-004) and needs no extra rack space. | New (U position TBD) | Owner, 2026-12-13 (NET-015) |
