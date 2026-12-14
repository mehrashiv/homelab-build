# 0005: One straight-through panel unit per switch, plus a KVM rear panel

- **Status:** Accepted
- **Date:** 2026-12-13
- **Requirements:** NET-007..NET-016, LAY-004, LAY-005, PP-002, PP-003, PP-010..PP-014; changes SYS-003 and NET-002 (now REVISIT)

## Context
v0 planned a rear keystone panel that collected the rear Ethernet runs, plus a front keystone panel for
front access (SYS-003, NET-002). The redesign has two switches (UniFi and Sodola). The owner wants tidy
cabling, the PCs grouped by the switch they use, and all PC connections at the rear.

## Options considered
1. Rear + front panel pair (v0): one panel for collection, one for access. It doesn't say which switch a run belongs to.
2. One panel unit per switch (owner): each switch has its own 1U unit with keystones at both ends, and its PCs sit nearby. Runs stay short and grouped.

## Decision
Option 2, the owner's decision:
- Two switch panel units, one per switch. Each is a 1U tray with keystone jacks at both ends; a cable runs straight through it, front keystone to rear keystone.
- The front face carries switch connections only. The rear face takes in-wall runs and the Ethernet keystones on the PC trays.
- Openings take Ethernet and fiber keystones.
- A separate KVM patch panel sits at the rack's rear. It is a regular patch panel (faceplate with keystone jacks, no tray). KVM cables land on it, and the PCs' HDMI/USB connect to it.
- Switches and KVM sit in the middle of the rack, with PCs above and below near their switch.
- The Sodola is a fiber downlink of the UniFi, linked directly between the switches. The UniFi uplinks to a firewall in the rack.

## Consequences
- SYS-003 and NET-002 are marked REVISIT; NET-007..NET-016 replace them.
- PC mounts need rear keystone openings (NET-011), which affects the mele-cluster, nad9, nuc and firewall mounts.
- The switch panel units follow the reference image's tray style, but the reference has keystones on the front only; ours need them at both ends (PP-002). The KVM panel is a plain faceplate, so it is much simpler to print.
- Still open: wall-run count, fiber type, firewall size and cable route, and the KVM panel's port count (Q19, Q23–Q26).
