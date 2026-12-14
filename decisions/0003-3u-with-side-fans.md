# 0003: 3U with side fans instead of 4U passive

- **Status:** Under review (redesign: cooling approach changing)
- **Date:** 2026-12-13 (recorded from v0)
- **Requirements:** COOL-001..004, LAY-001

## Context
Saving 1U by stacking the fanless MeLEs tightly needs forced airflow.

## Decision
v0: 2× 120 mm fans on the outer side faces of the front posts, cross-flow, solid faceplate.

## Consequences
Fans sit outside the rack footprint; they need independent power (PWR-004) and a check that the post holes line up (Q8).
