# Requirements

System-level requirements for the 10" homelab rack. Module-specific requirements live in each
`modules/<name>/requirements.md` and reference the IDs defined here.

## Conventions
- **ID prefixes:** `SYS` system/goals · `RACK` rack geometry · `PRT` printing/manufacturing · `GEAR` equipment ·
  `LAY` rack layout · `PWR` power · `COOL` cooling · `NET` networking & cabling · `DOC` documentation.
- **Wording:** "shall" = mandatory, "should" = desired, "may" = optional.
- **Status:**
  - `Baseline`: carried over from v0 and still believed valid.
  - `REVISIT`: carried over from v0, but changing in the redesign.
  - `New`: added in the redesign.
  - `TBD`: needs input.
- **Source:** where the requirement came from (v0 notes, measurement, datasheet, owner decision).
- IDs are never reused. If a requirement is dropped, set its status to `Dropped` and keep the row.

## Files
| File | Scope |
|---|---|
| [00-overview.md](00-overview.md) | Goals, non-goals, success criteria |
| [01-constraints.md](01-constraints.md) | Rack, printer, material, design method |
| [02-gear-inventory.md](02-gear-inventory.md) | Every device, with measured dimensions |
| [03-rack-layout.md](03-rack-layout.md) | U-by-U allocation |
| [04-power.md](04-power.md) | Power distribution and per-node control |
| [05-cooling.md](05-cooling.md) | Airflow and fans |
| [06-networking-cabling.md](06-networking-cabling.md) | Rear I/O, patch panels, cable management |
| [open-questions.md](open-questions.md) | Unresolved items blocking requirements |
