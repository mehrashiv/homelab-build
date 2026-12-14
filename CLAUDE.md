# CLAUDE.md: homelab-build

Agent context for this repo. **At session start, read [PROGRESS.md](PROGRESS.md) to see where work left off.
Before ending a session, update PROGRESS.md** (current state, module status, next steps, one session-log line).

## What this is
A public, reproducible 10" mini-rack homelab with custom 3D-printed mounts (DeskPi TL1, Prusa MK3, PETG,
parametric Python CAD). The repo is also a portfolio piece, so keep docs clear, traceable and honest about failures.

## Where things live
- `requirements/`: system requirements with IDs. **This is the source of truth.** Read the files relevant to the task before designing.
- `decisions/`: ADRs. Any meaningful design choice gets an ADR. Supersede ADRs; never delete them.
- `modules/<name>/`: one per mount: `README.md`, `requirements.md`, `design/` (py), `stl/` (generated), `images/`, `notes.md`. Copy `modules/_template/` for new modules.
- `reference/`: `measurements.md` (plus the v0 measurement photos already published). Design scripts take dimensions from here only.
- `inbox/`: the owner's **local-only** reference library (gitignored except README). Never commit or move these files into tracked folders. Extract the facts into committed text (measurements.md, requirements, notes) and cite them as `local: inbox/<file>`.
- `reference/datasheets.md`, `reference/inspiration/`: links and notes only, no third-party files.
- `bom/bom.csv`: every purchasable part.
- `docs/`: build guide and dated build log.
- `prior-art/10in-rack-homelab-v0/`: earlier designs. **Read-only reference; do not modify, and do not reuse the designs unless the owner asks.**

## Rules
- Do not design before the relevant requirements are agreed. Record new requirements with IDs and a status.
- Dimensions must trace to `reference/measurements.md`; flag anything guessed as `TBD`.
- Design scripts regenerate all STLs and run watertight/collision/overhang checks (PRT-010..012).
- No personal info (emails, addresses) in committed files; the repo is public.
- Regenerate a design: `pip install manifold3d trimesh shapely opencv-python`, run the script from the module's `design/` folder.
