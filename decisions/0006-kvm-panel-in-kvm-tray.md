# 0006: KVM patch panel built into the KVM tray mount

- **Status:** Proposed (recommended by Claude; owner offered either option, awaiting confirmation)
- **Date:** 2026-12-13
- **Requirements:** NET-015, PP-014, PP-015, KVM-001, KVM-002, LAY-001, LAY-004, LAY-007

## Context
The KVM needs a regular faceplate patch panel at the rack's rear (PP-014). The owner offered two ways to do it:
a separate panel, or a panel that is part of the KVM tray mount.

## Options considered
1. **Separate panel:** a stand-alone faceplate with keystones at the rear.
   - Pros: it can be placed anywhere, and either part can be reprinted without the other.
   - Cons: it needs its own rack space, and the KVM cables run between two modules.
2. **Part of the KVM tray mount:** the rear faceplate belongs to the KVM tray.
   - Pros: no extra rack space (LAY-001 allows only 10U). The KVM-to-panel cables stay short and inside one module, which suits PP-001.
   - Cons: the KVM tray must reach from the KVM to the rack's rear, and the two parts are tied together.

## Decision
Option 2 (proposed). The rear faceplate should be a **separate printed part bolted to the KVM tray**, so it can be
changed (port count, keystone types) without reprinting the tray. This also suits PRT-002, because a 254 mm
faceplate has to be split to fit the printer bed anyway.

## Consequences
- The KVM panel moves from the patch-panels module to the [kvm module](../modules/kvm/requirements.md); PP-014 and PP-015 point there.
- The KVM tray's rack position sets where the KVM panel sits; LAY-007 follows LAY-004.
- The tray depth depends on the KVM size (Q9) and on the rack's usable depth, which is not yet recorded.
