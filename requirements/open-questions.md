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
| Q9 | Dimensions for the UniFi 54 V adapter (GEAR-012), NAD9, NUC, KVM, patch panels. Sodola: case size confirmed by measurement; still to measure the barrel-jack size and bottom wall-mount hole positions. | GEAR-004..008, GEAR-012 | Measure |
| Q10 | Are any MeLE ports within 3–4 mm of the rear corners? | NET-003 | Verify by measurement |
