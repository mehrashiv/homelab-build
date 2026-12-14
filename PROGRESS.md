# Progress tracker

> **For every new session (human or AI): read this first, then [CLAUDE.md](CLAUDE.md).**
> Update it before ending a session: change "Current state" and "Next steps", and add a line to the session log.

## Current state (2026-12-13)
- **Phase:** Requirements gathering for the redesign.
- Repo scaffolded: requirements, decisions (ADRs), modules, reference, BOM, docs, prior-art.
- Everything from the v0 project (zip) has moved into `requirements/` and `decisions/`. Items expected to change are marked `REVISIT`.
- **Waiting on owner input:** new power approach, new cooling approach, gear-list changes, rack layout. See [open-questions.md](requirements/open-questions.md) Q1–Q4.

## Module status
| Module | Status | Next action |
|---|---|---|
| unifi-switch | Requirements | Confirm whether the v0 2U shelf approach still holds |
| mele-cluster | Requirements | Blocked on power + cooling decisions |
| sodola-switch | Specs recorded (vendor) | Measure barrel jack + bottom wall-mount holes; then agree module requirements |
| nad9 | Not started | Measure (Q9) |
| nuc | Requirements (NUC-001..005); D54250WYKH, 116.6 × 112 × 45 mm, 19 V / 3.42 A, rear I/O confirmed | Agree mount requirements (front ports, Mini HDMI/DP keystones) |
| patch-panels | Requirements drafted (PP-001..015): 2 straight-through switch units + KVM rear panel (ADR 0005) | Owner answers Q11, Q13, Q14, Q16, Q19, Q23, Q26 |
| kvm | Requirements: tray includes the rear KVM patch panel (ADR 0006, proposed) | Owner confirms ADR 0006; confirm purchase; port count (Q26) |
| firewall | Not started (GEAR-013, Jetway, case 116 × 110 × 49 mm) | Owner gives model, power draw, I/O side (Q24) |
| power | Requirements | Owner's new power requirements |
| cooling | Requirements | Owner's new cooling requirements |

## Next steps
1. Owner provides new requirements in chat → fold them into `requirements/04-power.md`, `05-cooling.md`, `02-gear-inventory.md`, `03-rack-layout.md`; resolve the `REVISIT` items; write new ADRs.
2. Measure the remaining gear (Q9) and add it to `reference/measurements.md`.

## Session log
| Date | Summary |
|---|---|
| 2026-12-13 | Scaffolded repo from the v0 zip. v0 designs archived read-only in `prior-art/10in-rack-homelab-v0/`. Requirements baseline written (IDs SYS/RACK/PRT/GEAR/LAY/PWR/COOL/NET). ADRs 0001–0004 recorded from v0 decisions. |
| 2026-12-13 | License chosen: CC BY-SA 4.0 (designs, models, docs) + MIT (code). `LICENSE` explains the split. |
| 2026-12-13 | git-lfs installed and verified (STL/images → LFS). Pushed to public repo github.com/mehrashiv/homelab-build (`main`); commits use GitHub noreply email. |
| 2026-12-13 | Added `inbox/` as the local-only reference library (gitignored; only extracted facts are committed), `reference/datasheets.md` (links), `reference/inspiration/` (links), `tools/check_photo_gps.py`. Existing photos verified: no GPS data. |
| 2026-12-13 | Sodola switch specs (190 × 100 × 28 mm, 8× 2.5G + 1× 10G SFP+, DC 12 V / 2 A, AC 100–240 V adapter) taken from inbox screenshots into measurements, GEAR-004, datasheets, BOM and module notes. Caliper check still to do. |
| 2026-12-13 | Sodola manual (manuals.plus, from owner's screenshot): model SL-SWTG018AS, fan-free, 0.49 kg, 10–50 °C, bottom wall-mount provision; power draw not stated. |
| 2026-12-13 | Owner measured the Sodola case: matches the vendor's 190 × 100 × 28 mm. |
| 2026-12-13 | MeLE and UniFi product images (inbox) → port layouts, MeLE power button on short end + VESA bracket, UniFi 54 V external adapter + wall-mount provision. `usw-pro-xg-8-poe-3.png` is AVIF, unread. |
| 2026-12-13 | UniFi box contents (inbox screenshot): 54 V adapter added as GEAR-012 (IEC C14 inlet, size TBD), wall-mount plates noted. |
| 2026-12-13 | Patch panel requirements PP-001..012 from owner's reference image: keystone panel with built-in cable tray, but cables go straight through (no sideways sweep) to keep cabling neat. Image not committed; described in module notes. New open questions Q11–Q16. |
| 2026-12-13 | Cable topology from owner: two switches (Sodola as a fiber downlink of the UniFi; UniFi uplinks to the firewall), one patch panel per switch with switch cables on the back, Ethernet and fiber keystones, PC trays with Ethernet/USB/HDMI keystones, wall runs (APs, cameras) to a panel. Switches + KVM in the middle, PCs above and below. NET-007..013, LAY-004/005, PP-010/012/013, ADR 0005; SYS-003 and NET-002 marked REVISIT. Q12, Q15 resolved; new Q17–Q22. |
| 2026-12-13 | Owner answered Q17–Q22: each switch panel unit is a 1U tray with keystones at both ends (front = switch only, rear = wall runs + PC tray keystones); MeLEs + NUC on the Sodola, NAD9 + external NAS + APs/cameras on the UniFi; switch-to-switch fiber direct; KVM gets its own rear panel; Jetway firewall added (GEAR-013, new `modules/firewall/`, specs from inbox images, size TBD). NET-007..016, LAY-005..007, PP-001..015, ADR 0005 updated (uncommitted draft). New Q23–Q26. |
| 2026-12-13 | Jetway firewall case size 116 × 110 × 49 mm (vendor spec, from owner) recorded in measurements, GEAR-013, FW-003. At 49 mm it exceeds a 1U panel lying flat. |
| 2026-12-13 | Clarified panel styles: switch panel units follow the reference image (tray, keystones both ends, straight-through); the KVM panel is a regular faceplate with keystone jacks at the rear, no tray (PP-014, NET-015, ADR 0005). |
| 2026-12-13 | Owner offered putting the KVM patch panel into the KVM tray mount. Recorded as ADR 0006 (Proposed, recommended): rear faceplate as a separate part bolted to the KVM tray; saves rack space. KVM-001/002 added; PP-014, GEAR-007, LAY-007 cross-referenced. |
| 2026-12-13 | NUC: owner estimates its size is very similar to the Jetway (≈ 116 × 110 × 49 mm); recorded as an unmeasured estimate in GEAR-006, measurements and NUC-003. NUC-001/002 added (rear I/O, Sodola). Shared NUC/firewall tray noted as an option. |
| 2026-12-13 | NUC identified from label photo: D54250WYKH (19 V ⎓ 3.42 A, 2014). Footprint 116.6 × 112 mm from spec; height not found (34.5 mm is the non-H model), to measure. Mini HDMI / Mini DP noted for tray keystones (NUC-005). Photo not committed (serial number). |
| 2026-12-13 | NUC height measured by owner: 45 mm. Rear I/O confirmed from photo (2× USB, RJ45, vent, Mini HDMI, Mini DP, DC). Exceeds a 1U panel lying flat. |
