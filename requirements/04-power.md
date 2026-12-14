# 04: Power

> **REVISIT:** the owner is changing the power approach. Below is the v0 baseline for traceability.

## v0 baseline (AC bricks in the rack)
| ID | Requirement | Status | Source |
|---|---|---|---|
| PWR-001 | Each MeLE shall have its own power path so it can be switched individually. | REVISIT | v0 decision ([ADR-0002](../decisions/0002-separate-power-per-node.md)) |
| PWR-002 | v0: 3 wall-wart bricks housed in the rack, each fed by its own short extension cord (3–6 ft, 18 AWG is enough) from an outlet on the remote power strip. | REVISIT | v0 |
| PWR-003 | v0: the brick pocket allowed sockets up to ~38 × 38 mm; the cords exit through rear notches with zip-tie slots and do not cross. | REVISIT | v0 |
| PWR-004 | Fans shall be powered independently of any compute node, so cooling continues when a node is off. | Baseline | v0 |
| PWR-005 | Remote per-outlet switching: the existing 19" strip's capability is unknown. Candidates: Ubiquiti USP-PDU-Pro, TP-Link Kasa HS300 (Home Assistant), CyberPower PDU41001. | REVISIT | v0 open item |

## Alternative considered in v0 (DC distribution)
- One 12 V / 8 A supply feeding a DeskPi DC PDU Lite 7-CH (0.5U, 3 A/ch, 8 A total, manual per-channel switches).
- Passive DC-barrel-to-USB-C cables pass 12 V through. They must be checked with a USB-C meter and labelled "12V MeLE only".
- Without switched outlets, remote control is limited to Wake-on-LAN plus OS shutdown, which **cannot hard-reset a frozen node**.
- Would remove the brick tier and allow 12 V fans from the PDU.

## New requirements
_To be added from the owner's input._
