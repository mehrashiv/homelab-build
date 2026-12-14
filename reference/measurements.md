# Measurements

Single source of truth for dimensions used in design scripts. Each value names its evidence.
Measure with calipers where possible and record the tolerance.
Evidence for new measurements is usually a local-only file, written as `local: inbox/<file>`.

| Item | Dimension | Value (mm) | Method | Evidence |
|---|---|---|---|---|
| UniFi USW-Pro-XG-8-PoE | W × D × H | 210.4 × 173.8 × 43.7 | Spec sheet | [unifi-switch-dimensions.png](photos/unifi-switch-dimensions.png) |
| MeLE Quieter2 | Length | 131 | Measured | [mele-length.jpg](photos/mele-length.jpg) |
| MeLE Quieter2 | Width | 81 | Measured | [mele-width.jpg](photos/mele-width.jpg) |
| MeLE Quieter2 | Thickness | 18.3 | Measured | [mele-thickness.jpg](photos/mele-thickness.jpg) |
| MeLE brick | Length | ≈ 70 | Measured | [brick-length.jpg](photos/brick-length.jpg) |
| MeLE brick | Height (standing on long side) | ≈ 49, must be ≤ 50 for v0 fit | Measured | [brick-height.jpg](photos/brick-height.jpg) |
| MeLE brick | Cable-end width | ≈ 29 | Measured | [brick-cable-end-width.jpg](photos/brick-cable-end-width.jpg) |
| MeLE brick | Prong clip | n/a | Photo | [brick-plug-clip.jpg](photos/brick-plug-clip.jpg) |
| MeLE bricks on power strip | Spacing | n/a | Photo | [mele-bricks-on-strip.jpg](photos/mele-bricks-on-strip.jpg) |
| Extension cord (candidate PLUGTUL 16/3) | Socket | TBD | Photo | [extension-cord-candidate.jpg](photos/extension-cord-candidate.jpg) |
| Sodola 2.5G switch (8× 2.5G + 1× 10G SFP+) | W × D × H | 190 × 100 × 28 | Vendor spec; owner measured 2026-12-13 and it matches (tolerance not recorded) | local: inbox/Screenshot 2026-12-13 214520.png |
| Sodola 2.5G switch | Weight | 0.49 kg | Manual spec | [manual](https://manuals.plus/m/c0cef4040f1eab492dca38798dcace95aa6d9dd10a0f25c66ff05b03c095379a) |
| Sodola 2.5G switch | Rear: DC 12 V barrel jack + grounding screw; barrel size | TBD | Vendor listing image | local: inbox/Screenshot 2026-12-13 214551.png |
| Jetway firewall (GEAR-013) | Case L × W × H | 116 × 110 × 49 (4.6 × 4.3 × 1.9 in) | Vendor spec, given by owner 2026-12-13. Not yet measured; which side holds the I/O face is TBD | Owner (chat), listing `local: inbox/JetwayPC.png` |
| Intel NUC D54250WYKH (GEAR-006) | Footprint L × W | 116.6 × 112 | Spec (Intel / reviews; same chassis footprint as D54250WYK) | [Intel spec](https://www.intel.com/content/www/us/en/products/sku/81164/intel-nuc-kit-d54250wykh/specifications.html) |
| Intel NUC D54250WYKH (GEAR-006) | Height | 45 | Measured by owner 2026-12-13 (stated as 4.5 cm; tolerance not recorded) | Owner (chat) |
| Intel NUC D54250WYKH (GEAR-006) | Power input | 19 V ⎓ 3.42 A | Device label | Owner's label photo (chat, 2026-12-13) |
| DeskPi TL1 frame | Hole pattern | 236.525 c-c, 1U = 44.45 | Spec / EIA | [deskpi-rack-frame.png](photos/deskpi-rack-frame.png) |
