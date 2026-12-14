# 02: Gear inventory

> **REVISIT:** the owner is changing the gear list. Rows will be added or dropped once the new list arrives.

| ID | Item | Qty | Size W × D × H (mm) | Key facts | Module | Status | Evidence |
|---|---|---|---|---|---|---|---|
| GEAR-001 | UniFi USW-Pro-XG-8-PoE | 1 | 210.4 × 173.8 × 43.7 | Taller than a 1U panel (43.66 mm), so it needs 2U. Front: system LED, 8× 10GbE PoE++ RJ45 (155 W PoE total), 2× 10G SFP+, reset. Rear: **54 V DC input** from an included external AC adapter (GEAR-012). Bottom has desktop/wall-mount provision (hole positions TBD) | [unifi-switch](../modules/unifi-switch/) | Baseline | [spec](../reference/photos/unifi-switch-dimensions.png), `local: inbox/usw-pro-xg-8-poe-1.png`, `local: inbox/usw-pro-xg-8-poe-2.png` |
| GEAR-002 | MeLE Quieter2 (2D/2Q), Kubernetes nodes | 3 | 131 × 81 × 18.3 | Fanless. **12 V / 2 A over USB-C, not USB-PD.** Main I/O on one long edge (to the rear): USB-A 3.0, microSD, audio, 2× HDMI, reset pinhole, USB-C power, RJ45. Opposite long edge: 3× USB-A 3.0 and a Kensington slot. **Power button on a short end** (near the RJ45 corner, from a product image), so the mount must keep it reachable. Ships with a VESA bracket (VM-51) that screws to the case (screw points TBD) | [mele-cluster](../modules/mele-cluster/) | Baseline | [length](../reference/photos/mele-length.jpg), [width](../reference/photos/mele-width.jpg), [thickness](../reference/photos/mele-thickness.jpg), `local: inbox/MeLE_Quieter_2D.jpg`, `local: inbox/quieter2d_03.jpg` |
| GEAR-003 | MeLE power brick (wall-wart) | 3 | ≈ 70 × 49 × 29 | US prongs on a removable "PUSH" clip at one end of a large face; DC cable exits the opposite short end | [power](../modules/power/) | REVISIT | [length](../reference/photos/brick-length.jpg), [height](../reference/photos/brick-height.jpg), [cable end](../reference/photos/brick-cable-end-width.jpg), [clip](../reference/photos/brick-plug-clip.jpg), [on strip](../reference/photos/mele-bricks-on-strip.jpg) |
| GEAR-004 | Sodola 9-port 2.5G switch (8× 2.5G RJ45 + 1× 10G SFP+, web managed) | 1 | 190 × 100 × 28 (vendor spec, confirmed by measurement) | All ports, LEDs and reset on the front. Rear: **DC 12 V / 2 A barrel jack** (size TBD) + grounding screw; ships with an AC 100–240 V adapter. Vent slots on both short sides, so keep them clear. Fan-free, 0.49 kg. Operating 10–50 °C (lower limit possibly −10 °C), 10–90 % RH. Bottom panel has wall-mount provision (hole positions TBD). Power draw not stated | [sodola-switch](../modules/sodola-switch/) | Baseline | `local: inbox/Screenshot 2026-12-13 214520.png`, `local: inbox/Screenshot 2026-12-13 214551.png`, [manual](https://manuals.plus/m/c0cef4040f1eab492dca38798dcace95aa6d9dd10a0f25c66ff05b03c095379a) |
| GEAR-005 | Minisforum NAD9 | 1 | TBD | | [nad9](../modules/nad9/) | TBD | |
| GEAR-006 | Intel NUC (model TBD) | 1 | TBD | | [nuc](../modules/nuc/) | TBD | |
| GEAR-007 | Keystone patch panel(s), front + rear | TBD | TBD | | [patch-panels](../modules/patch-panels/) | TBD | |
| GEAR-008 | GL.iNet GL-RM4PE KVM (planned) | 1 | TBD | | [kvm](../modules/kvm/) | TBD | |
| GEAR-009 | 19" remote-controlled power strip (outside the rack) | 1 | n/a | Outlet type and per-outlet switching unknown | [power](../modules/power/) | REVISIT | |
| GEAR-010 | 120 mm fans (v0 plan: Noctua NF-A12x25 5V) | 2 | 120 × 120 × 25 | | [cooling](../modules/cooling/) | REVISIT | |
| GEAR-011 | Extension cords, short, equal length | 3 | Socket ≤ 38 × 38 mm (v0 pocket) | Candidate in photo | [power](../modules/power/) | REVISIT | [photo](../reference/photos/extension-cord-candidate.jpg) |
| GEAR-012 | UniFi USW-Pro-XG-8-PoE power adapter (54 V DC, supplies the 155 W PoE budget) | 1 | TBD (large brick: from the image, about as long as the switch is wide; measure) | **IEC C14 AC inlet** (detachable C13 cord with US plug, so a short C13 cord can replace it); fixed DC cable with barrel plug to the switch. Ships with its own wall-mount clip plate | [power](../modules/power/), [unifi-switch](../modules/unifi-switch/) | Baseline | `local: inbox/Screenshot 2026-12-13 215301.png` |

## Hard rules from the gear
| ID | Requirement | Status | Source |
|---|---|---|---|
| GEAR-100 | MeLE nodes shall be powered from a fixed 12 V source. A USB-PD charger shall **not** be used. | Baseline | v0 |
| GEAR-101 | The UniFi switch shall get 2U (body 43.7 mm > 1U panel 43.66 mm). | Baseline | GEAR-001 |
