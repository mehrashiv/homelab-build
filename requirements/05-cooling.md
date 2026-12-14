# 05: Cooling

> **REVISIT:** the owner is changing the cooling approach. Below is the v0 baseline for traceability.

## v0 baseline
| ID | Requirement | Status | Source |
|---|---|---|---|
| COOL-001 | v0: 2× 120 mm fans mounted outside the rack on the side faces of the front posts, one blowing in and one out (cross-flow). | REVISIT | v0 ([ADR-0003](../decisions/0003-3u-with-side-fans.md)) |
| COOL-002 | v0: solid faceplate, so the fans push air across the rack instead of out the front; slotted side walls on the MeLE mount. | REVISIT | v0 |
| COOL-003 | v0: MeLEs stacked flat with 7.8 mm air gaps, which is acceptable only with forced airflow. | REVISIT | v0 |
| COOL-004 | v0: fans were Noctua NF-A12x25 5V with the USB power adaptor, on a dedicated USB charger. | REVISIT | v0 |
| COOL-005 | Fans shall have guards. | Baseline | v0 |

## New requirements
_To be added from the owner's input._
- TBD: target max temperatures (CPU / NVMe / ambient).
- TBD: noise limit.
- TBD: fan control (fixed, PWM, temperature-driven).
