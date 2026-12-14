# Sodola 9-port 2.5G switch mount notes

Working notes: test fits, print problems, measurements taken, ideas. Date each entry.

## 2026-12-13: specs from the vendor listing
Source: `local: inbox/Screenshot 2026-12-13 214520.png`, `local: inbox/Screenshot 2026-12-13 214551.png`.
- 190 × 100 × 28 mm (W × D × H), vendor figures (confirmed by measurement, see below).
- Ports: 8× 10M/100M/1G/2.5G RJ45 + 1× 1G/2.5G/10G SFP+, all on the front with the reset pin hole and the SYS/PWR LEDs.
- Rear: DC 12 V / 2 A barrel jack plus a grounding screw. The included adapter takes AC 100–240 V.
- Vent slots on both short sides: a shelf or cradle must keep them open.
- The case is 28 mm tall, so it fits in 1U (44.45 mm) with ~16 mm to spare. Visible case screws sit low on the sides near the corners.
- Design idea for the power decision: being 12 V DC, it could run from a 12 V DC PDU (see the alternative in [04-power](../../requirements/04-power.md)) instead of its own wall-wart, at up to 2 A on one channel.

## 2026-12-13: user manual
Source: [manuals.plus user manual](https://manuals.plus/m/c0cef4040f1eab492dca38798dcace95aa6d9dd10a0f25c66ff05b03c095379a), read from the owner's screenshot of the page.
- Model **SL-SWTG018AS** (9-port: 8× 2.5G + 1× 10G SFP). The screenshot was low resolution, so check the model on the device label.
- **Fan-free** (passive cooling through the side vents). Operating 10–50 °C (the lower limit may be −10 °C), 10–90 % RH non-condensing. Storage −40–70 °C.
- Weight 0.49 kg (0.71 kg packed). Package 245 × 190 × 60 mm.
- **The bottom panel supports wall and desktop mounting.** The keyhole/screw positions are not given, so measure them. They could anchor the switch to a printed shelf instead of a clamp or strap.
- Power: switch DC 12 V / 2 A, adapter AC 100–240 V. **Power draw and barrel-jack size are not stated.** 12 V × 2 A = 24 W is the adapter's rating, not what the switch actually draws.
- Other specs (not mount-relevant): 60 Gbps backplane, 44.64 Mpps, 12K MAC, 4096 VLANs, 12 KB jumbo frames, store-and-forward, MTBF 100,000 h, FCC Part 15 class A.

## 2026-12-13: case measured
The owner measured the case and it matches the vendor's 190 × 100 × 28 mm. No exact readings or tolerance were recorded, so allow fit clearance in the design.
