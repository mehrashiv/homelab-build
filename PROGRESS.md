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
| nuc | Not started | Identify model, measure (Q9) |
| patch-panels | Not started | Decide keystone count |
| kvm | Not started | Confirm purchase |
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
