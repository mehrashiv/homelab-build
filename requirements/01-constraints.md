# 01: Fixed constraints

## Rack
| ID | Requirement | Status | Source |
|---|---|---|---|
| RACK-001 | Rack: DeskPi RackMate **TL1**, 10U, open aluminium frame. | Baseline | v0, [photo](../reference/photos/deskpi-rack-frame.png) |
| RACK-002 | Every face of each corner post has the same hole pattern, so front, back and sides are interchangeable mounting faces. | Baseline | v0 |
| RACK-003 | 10" EIA geometry: rail holes 236.525 mm c-c; 1U = 44.45 mm; about 222 mm clear between posts. | Baseline | v0 / EIA-310 |
| RACK-004 | Faceplate width 254 mm; panel height per U is 44.45 mm minus clearance (1U panel ≈ 43.66 mm). | Baseline | v0 |
| RACK-005 | Rack screws are reportedly M5 with cage nuts. Faceplate slots shall be 5.5 mm wide, which also takes 10-32. | Baseline (verify M5) | v0 |

## Printer and material
| ID | Requirement | Status | Source |
|---|---|---|---|
| PRT-001 | Printer: Prusa i3 MK3, bed 250 × 210 mm, Z 210 mm. | Baseline | v0 |
| PRT-002 | Any part wider than the bed (every 254 mm faceplate) shall be split into parts bolted together with M3 bolts and nuts. | Baseline | v0 |
| PRT-003 | Material: PETG (Prusament). Dry the filament before printing. | Baseline | v0 |
| PRT-004 | Print settings: 5 perimeters, 40% gyroid infill, 5 top/bottom layers, brim. | Baseline | v0 |
| PRT-005 | Bed: smooth PEI with glue stick as release agent (a textured sheet is preferred for PETG if one is bought). | Baseline | v0 |
| PRT-006 | Parts should print floor-down with 45° chamfers and **no supports**. Any exception shall be documented in the module README with exact slicer settings. | Baseline | v0 |

## Design method
| ID | Requirement | Status | Source |
|---|---|---|---|
| PRT-010 | Geometry shall be parametric Python (`manifold3d` + `trimesh`). One script per module regenerates all of its STLs. | Baseline | v0 |
| PRT-011 | Every generated mesh shall be checked: watertight, no part-to-gear collisions, no unsupported overhangs > 45°. | Baseline | v0 |
| PRT-012 | Each module shall have a preview render checked into `images/`. | Baseline | v0 |
| PRT-013 | Dimensions shall come from measurements or datasheets recorded in [`reference/measurements.md`](../reference/measurements.md), never guessed. | New | |
