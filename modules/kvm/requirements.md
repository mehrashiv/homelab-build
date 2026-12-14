# GL.iNet GL-RM4PE KVM mount requirements

Module-specific requirements. Reference system IDs (e.g. `PRT-006`) rather than restating them.

| ID | Requirement | Status | Source |
|---|---|---|---|
| KVM-001 | The KVM tray mount should include the KVM's rear patch panel: a regular faceplate with keystone jacks at the rack's rear (PP-014, NET-015), as a separate printed part bolted to the tray. | New (proposed, [ADR 0006](../../decisions/0006-kvm-panel-in-kvm-tray.md)) | Owner offered, 2026-12-13 |
| KVM-002 | KVM cables run from the KVM to the back of that faceplate inside the tray; the PCs' HDMI/USB connect to its rear face. Port count and keystone types per PP-015. | New (count TBD, Q26) | NET-015 |

## Verification checklist (before printing)
- [ ] Watertight / collision / overhang checks pass (PRT-011)
- [ ] All gear dimensions traced to [measurements](../../reference/measurements.md)
- [ ] Test print of critical fit features
