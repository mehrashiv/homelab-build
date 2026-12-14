# Open questions

Items that block requirements. When one is resolved, record the answer and link the requirement or ADR it produced.

| # | Question | Blocks | Status |
|---|---|---|---|
| Q1 | New power approach (AC bricks vs DC PDU vs other)? | PWR-*, power module, mele-cluster layout | Awaiting owner input |
| Q2 | New cooling approach? | COOL-*, cooling module | Awaiting owner input |
| Q3 | Final gear list (added/removed devices)? | GEAR-*, LAY-* | Awaiting owner input |
| Q4 | U-by-U rack layout? | LAY-* | Awaiting owner input |
| Q5 | Does the 19" remote power strip switch outlets individually? What outlet type does it have (NEMA 5-15 / IEC C13)? | PWR-005, GEAR-009 | Open (from v0) |
| Q6 | Extension cord choice and socket size (if AC bricks stay). | PWR-002/003 | Open (from v0) |
| Q7 | Are the rack screws really M5? | RACK-005 | Verify by measurement |
| Q8 | Do the post side-face holes line up for side-mounted brackets? | COOL (if side fans stay) | Verify by test fit |
| Q9 | Dimensions for the UniFi 54 V adapter (GEAR-012), NAD9, NUC D54250WYKH (done: 116.6 × 112 × 45), KVM, patch panels. Sodola: case size confirmed by measurement; still to measure the barrel-jack size and bottom wall-mount hole positions. | GEAR-004..008, GEAR-012 | Measure |
| Q10 | Are any MeLE ports within 3–4 mm of the rear corners? | NET-003 | Verify by measurement |
| Q11 | Patch panel: how many keystone ports per panel? (Today's switch ports: UniFi 8× RJ45 + 2× SFP+, Sodola 8× 2.5G + 1× SFP+.) | PP-009 | Awaiting owner input |
| Q12 | Patch panel: does the straight-through tray apply to the front panel, the rear panel, or both? | PP-010 | **Resolved 2026-12-13:** two panels, one per switch, both straight-through ([ADR 0005](../decisions/0005-one-patch-panel-per-switch.md)) |
| Q13 | Patch panel: which patch cable (category, round or slim/flat, outer diameter, boot size)? Sets lane width and bend radius. | PP-007 | Awaiting owner input |
| Q14 | Patch panel: rack position (U), panel height and how deep the tray may reach. | PP-011, LAY-* | Waits on Q4 |
| Q15 | Patch panel: where do the straight-through cables go after the tray? | PP-012 | **Resolved 2026-12-13:** to the switch, the PC trays above/below, and in-wall runs (NET-010, NET-012) |
| Q16 | Patch panel: which keystone jacks/couplers (model), so the opening can be measured? | PP-009, PRT-013 | Measure |
| Q17 | In-wall runs (APs, cameras): how many, and which panel do they land on? APs and cameras usually need PoE, and only the UniFi has it (the Sodola lists none), which points to the UniFi panel. | NET-012, PP-009 | **Resolved 2026-12-13:** UniFi panel unit (NET-012). Count moved to Q23 |
| Q18 | Which PCs connect to which switch (3× MeLE, NAD9, NUC)? This sets the PC positions (LAY-005) and the port count per panel. | LAY-005, PP-009 | **Resolved 2026-12-13:** 3× MeLE + NUC → Sodola; NAD9 + external NAS → UniFi (NET-014) |
| Q19 | Fiber: which keystone (e.g. LC duplex), single-mode or multi-mode? Does the Sodola↔UniFi fiber link go through the panels, or straight between the switches? | NET-007, NET-009, PP-013 | **Partly resolved 2026-12-13:** the fiber links the switches directly, not through panels (NET-007). Fiber/keystone type still TBD |
| Q20 | Firewall: where is it (in the rack or elsewhere), and does the UniFi uplink use fiber or copper? Does the uplink go through a patch panel? | NET-007 | **Resolved 2026-12-13:** a Jetway firewall joins the rack (GEAR-013, NET-016). Model/size → Q24, route → Q25 |
| Q21 | Do the HDMI and USB keystones on the PC trays run to the KVM? Directly, or through a panel? | NET-006, NET-011 | **Resolved 2026-12-13:** the KVM gets its own rear patch panel; PCs connect to it (NET-015) |
| Q22 | Patch panel faces: switch cables land on the back. Do PC and wall runs plug into the front of the same panel, or also into the back? Which way does each panel face in the rack? | PP-012, NET-008 | **Resolved 2026-12-13:** each switch unit is a 1U tray with keystones at both ends; front = switch only, rear = wall runs + PC tray keystones (NET-008, PP-012) |
| Q23 | How many in-wall runs land on the UniFi unit (APs, cameras, external NAS)? | PP-009 | Awaiting owner input |
| Q24 | Jetway firewall: model number, power draw, brick size, and which side holds the I/O face. | GEAR-013, FW-003, LAY-006 | **Partly resolved 2026-12-13:** case 116 × 110 × 49 mm (vendor spec). Rest awaiting owner |
| Q25 | Firewall cabling: does its LAN uplink reach the UniFi through the UniFi panel unit (like a PC), and where does the WAN (ISP) cable come in? | NET-016, PP-009 | Awaiting owner input |
| Q26 | KVM rear panel: how many ports, and which keystones (HDMI, USB, other)? How does one GL-RM4PE reach five nodes (NET-006)? | PP-015, NET-006 | **Partly resolved 2026-12-13:** it is a regular faceplate-only panel, no tray or straight-through (PP-014). Port count/types awaiting owner |
