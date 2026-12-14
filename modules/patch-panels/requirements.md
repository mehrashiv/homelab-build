# Keystone patch panels requirements

Module-specific requirements. Reference system IDs (e.g. `PRT-006`) rather than restating them.

**Goal (owner, 2026-12-13):** keep cable management neat and tidy. The panel follows the style of the owner's
reference image (a keystone panel with a cable tray built in, see [notes](notes.md#2026-12-13-reference-image)),
**but the cables go straight through** instead of being fanned out to the sides.

This file records *what* the panels must do. It deliberately does not choose a design yet; the open points are
listed in [open questions](../../requirements/open-questions.md) Q11, Q13, Q14, Q16, Q19, Q23, Q26.

**System context** ([cable topology](../../requirements/06-networking-cabling.md), [ADR 0005](../../decisions/0005-one-patch-panel-per-switch.md)).
This module covers two kinds of panel:
- **Switch panel unit** ×2 (UniFi, Sodola): a 1U tray with keystones at both ends. Front face: switch
  connections only. Rear face: in-wall runs and the Ethernet keystones on the PC trays.
- **KVM rear panel** ×1: a regular patch panel at the rack's rear, just a faceplate with keystone jacks and
  no cable tray. KVM cables land on it; the PCs' HDMI/USB connect to it.

| | Switch panel unit | KVM rear panel |
|---|---|---|
| Style | Like the reference image: faceplate + built-in tray | Regular patch panel: faceplate only |
| Keystones | Both ends (front and rear) | One face |
| Cable through it | Yes, straight through front → rear | No |
| Mounted | Near its switch | At the rack's rear |
| Count | 2 (UniFi, Sodola) | 1 |
| Module | patch-panels | kvm (proposed: part of the KVM tray, ADR 0006) |

## Switch panel units

| ID | Requirement | Status | Source |
|---|---|---|---|
| PP-001 | Cable management through the panel shall be neat and tidy: every cable follows a defined, repeatable path from its port, with no loose loops, tangles or crossing cables in view. | New | Owner, 2026-12-13 |
| PP-002 | Each switch panel unit shall be a single 1U tray with keystone jacks at **both** ends (front and rear), so panel and cable guidance form one unit. (The reference panel has keystones on the front only.) | New | Owner, 2026-12-13 |
| PP-003 | Cables shall go **straight through**: each cable shall run from its front keystone to the rear keystone directly behind it, along the rack's front-to-back axis, without being turned sideways. (The reference tray instead curves cables 90° out to the left and right.) | New | Owner, 2026-12-13 |
| PP-004 | Cables shall stay in port order and parallel through the tray; no cable shall cross another. | New | Follows from PP-001 + PP-003 |
| PP-005 | Each port shall carry a number or label that can be read with cables plugged in, on both faces. | TBD (proposed, confirm) | Reference image (numbered labels per port) |
| PP-006 | Cables shall be supported along the tray so they do not sag, with strain-relief points per NET-005. | TBD (proposed, confirm) | NET-005 |
| PP-007 | No cable shall be bent tighter than its minimum bend radius anywhere in the unit. | TBD (radius depends on cable choice, Q13) | Cable datasheet (TBD) |
| PP-008 | A single through-cable shall be removable or replaceable without unplugging or re-routing its neighbours. | TBD (proposed, confirm) | Follows from PP-001 |
| PP-009 | Keystone count per unit. Known demand: **Sodola unit** 4 (3× MeLE, NUC) of the switch's 8 RJ45. **UniFi unit**: NAD9, external NAS, APs and cameras (count TBD), and possibly the firewall uplink, of the switch's 8 RJ45. Plus spares. The switch-to-switch fiber does not use a unit (NET-007). | TBD (Q11, Q23, Q25) | NET-014 |
| PP-010 | Two switch panel units, one per switch (UniFi, Sodola), both meeting PP-001..PP-008. | New | Owner, 2026-12-13 (NET-008) |
| PP-011 | Rack position (U) and tray depth. The tray shall not collide with the gear or modules around it (PRT-011). | TBD (Q14, Q4 layout) | |
| PP-012 | Front face: switch connections only. Rear face: in-wall runs (UniFi unit only, NET-012) and patch cords to the Ethernet keystones on the PC trays (NET-010, NET-011). | New | Owner, 2026-12-13 (Q22) |
| PP-013 | Every opening shall take a standard keystone, Ethernet (RJ45) or fiber, so ports can be swapped without reprinting. | New (fiber type: Q19) | Owner, 2026-12-13 (NET-009) |

## KVM rear panel

| ID | Requirement | Status | Source |
|---|---|---|---|
| PP-014 | *(Proposed to move into the [kvm module](../kvm/requirements.md) as part of the KVM tray, KVM-001 / [ADR 0006](../../decisions/0006-kvm-panel-in-kvm-tray.md).)* The KVM panel shall be a regular patch panel mounted at the rack's rear: a faceplate with keystone jacks only, **no cable tray** and no straight-through cables (PP-002, PP-003 and PP-006 do not apply). KVM cables land on it, and the PCs' HDMI/USB connect to it. | New | Owner, 2026-12-13 (NET-015) |
| PP-015 | KVM panel port count and keystone types (HDMI, USB, other). It shall take standard keystones (as PP-013) and carry port labels (as PP-005). | TBD (Q26) | Owner, 2026-12-13 |

System requirements that also apply: NET-007..NET-016 (cable topology), NET-004 (power and data apart),
NET-005 (zip-tie points), RACK-003/004 (10" geometry, 1U ≈ 43.66 mm panel), PRT-002 (split parts wider than the bed),
PRT-006 (no supports), PRT-013 (dimensions from measurements only).

## Verification checklist (before printing)
- [ ] Watertight / collision / overhang checks pass (PRT-011)
- [ ] All gear dimensions traced to [measurements](../../reference/measurements.md)
- [ ] Test print of critical fit features (one keystone opening at each end + one cable lane)
- [ ] Every cable path is straight, in port order and uncrossed (PP-003, PP-004)
