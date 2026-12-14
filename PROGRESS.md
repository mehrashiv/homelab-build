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
| sodola-switch | Not started | Measure (Q9) |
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
