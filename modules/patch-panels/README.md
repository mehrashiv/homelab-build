# Keystone patch panels (switch panel units + KVM rear panel)

- **Status:** Requirements drafted (PP-001..015); design not started. Two straight-through switch panel units (tray style, like the reference) + one regular faceplate-only KVM panel at the rear.
- **Rack position:** U?–U? (see [rack layout](../../requirements/03-rack-layout.md))
- **Requirements:** [requirements.md](requirements.md)
- **Prior art (reference only):** none
- **Gear:** GEAR-007 (×2 switch units, ×1 KVM panel)

![render](images/render.png)

## Parts to print
| STL | Qty | Orientation | Supports | Est. time / filament |
|---|---|---|---|---|

## Hardware (BOM)
| Item | Qty | Notes |
|---|---|---|

## Print settings
Default per [PRT-004](../../requirements/01-constraints.md). List exceptions here.

## Assembly
1. …

## Regenerate
```bash
pip install manifold3d trimesh shapely opencv-python
python design/<script>.py   # writes ../stl/*.stl and ../images/render.png
```
