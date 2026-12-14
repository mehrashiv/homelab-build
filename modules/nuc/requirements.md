# Intel NUC mount requirements

Module-specific requirements. Reference system IDs (e.g. `PRT-006`) rather than restating them.

| ID | Requirement | Status | Source |
|---|---|---|---|
| NUC-001 | Hold the Intel NUC (GEAR-006) with its I/O toward the rack rear (NET-001), near the Sodola (LAY-005). | New | Owner, 2026-12-13 |
| NUC-002 | Rear keystones on the mount for Ethernet, USB and HDMI (NET-011). Ethernet goes to the Sodola panel unit (NET-014). | New | Owner, 2026-12-13 |
| NUC-003 | Model **D54250WYKH**, 116.6 × 112 × 45 mm (footprint spec, height measured). Taller than a 1U panel (43.66 mm, RACK-004) when lying flat. | New | Label photo, Intel spec, owner measurement, 2026-12-13 |
| NUC-004 | Rear I/O faces the rack rear (NET-001): 2× USB 3.0, Ethernet, Mini HDMI, Mini DP, 19 V DC jack. The **rear vent grille** shall stay unobstructed (COOL). Front ports (2× USB 3.0, audio, IR) stay reachable or are deliberately covered. | New (rear confirmed; front-port handling TBD) | Owner photo, 2026-12-13 |
| NUC-005 | The rear keystones (NUC-002) shall suit **Mini HDMI** and **Mini DisplayPort**, e.g. by a short adapter cable to a full-size HDMI keystone. | TBD (confirm approach) | Intel spec |

## Verification checklist (before printing)
- [ ] Watertight / collision / overhang checks pass (PRT-011)
- [ ] All gear dimensions traced to [measurements](../../reference/measurements.md)
- [ ] Test print of critical fit features
