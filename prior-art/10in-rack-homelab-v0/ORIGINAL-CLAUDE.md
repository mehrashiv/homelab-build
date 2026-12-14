# 10-inch rack homelab: 3D-printed mounts

Project context for new sessions. Read this first. Last updated 2026-12-13.

## Goal
Build out a 10" mini rack with 3D-printed mounts for homelab gear. The front should be clean and uncluttered. All PC I/O (Ethernet, HDMI, USB, power) exits at the **rear** to a rear keystone patch panel, which connects to a front patch panel for Ethernet.

## Fixed constraints
- **Rack:** DeskPi RackMate **TL1**, 10U, open aluminium frame. Every face of each corner post has the same hole pattern, so front, back and sides are interchangeable. Standard 10" EIA: rail holes 236.525 mm centre to centre, 1U = 44.45 mm, about 222 mm clear between posts. Screws are reportedly M5 (cage nuts); faceplate slots are 5.5 mm wide, which also takes 10-32.
- **Printer:** Prusa i3 MK3. Bed 250 × 210 mm, Z height 210 mm. Anything wider than 250 mm (every 10" faceplate is 254 mm) is split into two parts bolted together.
- **Material:** PETG. Prusament PETG, bought from Printed Solid (US reseller, free shipping over $50). Settings: 5 perimeters, 40% gyroid infill, 5 top/bottom layers, brim. Dry the filament before printing.
- **Print sheets:** owns a smooth PEI sheet (use glue stick as a release agent for PETG). If buying a second sheet, get Textured for PETG and keep the smooth one for PLA.
- **Design approach:** parametric Python (`manifold3d` + `trimesh`). Every script regenerates its STLs and is checked for watertight meshes, collisions and overhangs. Parts print floor-down with 45° chamfers so no supports are needed (one exception, noted below).

## Gear
| Item | Size (mm) | Notes |
|---|---|---|
| UniFi USW-Pro-XG-8-PoE | 210.4 × 173.8 × 43.7 | Taller than a 1U panel (43.66 mm), so it needs 2U |
| 3× MeLE Quieter2 (2D/2Q), Kubernetes nodes | 131 × 81 × 18.3 | Fanless. 12 V / 2 A over USB-C, **not USB-PD**: a PD charger won't power them. Main I/O on one long edge (faces rear); USB on the other long edge |
| 3× MeLE power bricks | about 70 × 49 × 29 | Wall-wart type. US prongs on a removable "PUSH" clip at one end of a large face; DC cable leaves the opposite short end |
| Other rack gear (mounts not designed yet) | — | Sodola 9-port 2.5G switch, Minisforum NAD9, Intel NUC, keystone patch panel(s), planned GL.iNet GL-RM4PE KVM, 19" remote-controlled power strip (outside the rack) |

## 01-unifi-switch-2U: done, ready to print
- 2U shelf split at the centre into left and right halves, joined by 5× M3 × 12–16 mm bolts and nuts through flanges.
- **Prints flat** (floor on the bed) for strength. The one exception to no-supports: use PrusaSlicer "Supports: Everywhere" with "Don't support bridges" on, so it only supports the strip above the switch opening.
- The front opening is 207 mm, narrower than the switch, so the faceplate lip acts as a front stop. Rear corner stops; the top is open.
- Files: `UniFi_10in_2U_mount_left/right.stl`, `rackmount.py`, `mount_parts_flat.png`.

## 02-mele-3U-power-and-fans: current design, not printed yet
- **3U**, split at x = 30 into a left part (157 × 150 × 132.5) and a right part (97 × 150 × 132.5). Joined by 8× M3 × 12 mm bolts and nuts through a double wall.
- **Faceplate:** solid, so the side fans push air across the rack instead of out the front.
- **PC tier (top):** 3 PCs flat on 45° chamfered ledges, 7.8 mm air gaps, sliding in from the rear. Rear stops: 3× M3 × 8 mm (outer wall) and 3× M3 × 10 mm (through the double wall) per the hole layout.
- **Power tier (bottom):** 3 bricks standing on their long side, prongs facing the rear.
  - Left brick A and right brick B sit at the front corners with the socket end outboard.
  - Middle brick C sits further back with its socket on the right.
  - Each extension cord's socket plugs on from behind; the cord exits a rear-panel notch with zip-tie slots. Pocket space allows sockets up to about 38 × 38 mm. The cords don't cross.
- **Side walls:** slotted for cross-flow.
- **Fans:** 2× 120 mm, mounted **outside** the rack on the side faces of the front posts (`Fan_bracket_A` on one side, `Fan_bracket_B_mirrored` on the other; 3 rack screws each). One blows in, the other blows out. `Fan_guard_120mm` goes on the outside of each fan, held with 4× M4 × 40 mm bolts and nuts through guard, fan and bracket.
  - Planned fan: Noctua NF-A12x25 **5V**, with its USB power adaptor cable, powered from a separate USB charger on its own outlet (not from a MeLE, so the fans keep running when a node is off).
- Files: STLs, `mele_3u.py` (geometry), `mele3u_render.py` (preview; uses `../tools/zrender.py`), `mele_3u.png`.
- **Check before printing:**
  - Bricks must be 50 mm or less standing on their long side. Only 2 mm separates them from the lowest PC ledge.
  - Hold a fan bracket up to a post to confirm the side-face holes line up.
  - Confirm no PC ports sit in the outer 3–4 mm of each PC's rear corners, where the stop screws press.

## Decisions made (and why)
- **Stacking the PCs flat with power in the same mount**, chosen over standing them upright in 4U. The 2U side-bay version (`archive/`) was dropped because three brick-plus-socket pairs don't fit beside the PCs.
- **Separate cord per PC**, so each node can be powered off individually from the power strip.
- **3U with side fans**, chosen over 4U passive cooling. The fans make the 7.8 mm gaps acceptable.
- **No USB-PD multi-port charger.** The MeLEs need fixed 12 V without negotiation.

## Open items
1. **Extension cords:** buy 3 short cords of equal length (3–6 ft). The candidate PLUGTUL 16/3 is heavier than needed; 18 AWG (18/3 SJT or 18/2 SPT-2) is plenty. If the power strip has IEC C13 outlets, buy C14-to-NEMA 5-15R cords instead. **Still unknown: the strip's outlet type, and the socket size of the chosen cord.**
2. **Per-outlet power control:** does the existing 19" remote power strip switch outlets individually? If not, options:
   - Ubiquiti USP-PDU-Pro: 16 switched outlets, managed in the UniFi app, $279, 2U 19", sits outside the rack. Its USB-C ports can't run the MeLEs.
   - TP-Link Kasa HS300: 6 outlets, works with Home Assistant, about $80.
   - CyberPower PDU41001.
3. **DC alternative (not chosen):** one 12 V / 8 A supply feeding a DeskPi DC PDU Lite 7-CH (0.5U, 3 A per channel, 8 A total, manual per-channel toggle switches, sold out at last check), with passive DC-barrel-to-USB-C cables that pass 12 V straight through.
   - Test those cables with a USB-C meter and label them "12V MeLE only".
   - Remote control would then come from Wake-on-LAN plus OS shutdown, which can't hard-reset a frozen node.
   - Choosing this would mean redesigning the mount: the power tier shrinks, and 12 V fans could run from the PDU.
4. **Printing:** nothing printed yet.
5. **Next mounts to design:** Sodola switch, NAD9, NUC, keystone patch panels, KVM.

## Folder layout
- `01-unifi-switch-2U/`: switch shelf (final)
- `02-mele-3U-power-and-fans/`: MeLE + power + fan design (current)
- `archive/`: superseded designs, kept for reference
- `reference/photos/`: measurement photos (switch spec sheet, MeLE, bricks, cord, rack frame)
- `tools/zrender.py`: z-buffer renderer used by the preview scripts

To regenerate a design: `pip install manifold3d trimesh shapely opencv-python`, then run the design script from its own folder.
