# 06: Networking and cabling

## Cable topology (owner, 2026-12-13)

There are two kinds of patch panel ([ADR 0005](../decisions/0005-one-patch-panel-per-switch.md)):

1. **Switch panel unit** (one per switch), in the style of the reference image (`local: inbox/patachPanelinspiration.png`): a 1U tray with keystone jacks at **both ends**. A cable runs
   straight through the tray from each front keystone to its rear keystone.
   - **Front face:** switch connections only.
   - **Rear face:** in-wall runs, and the Ethernet keystones on the PC trays.
2. **KVM rear panel:** a regular patch panel at the rack's rear: just a faceplate with keystone jacks, no tray, no through-cables. KVM cables land on it, and the PCs' HDMI/USB connect to it.

```mermaid
flowchart LR
    subgraph FRONT[Rack front]
      U[UniFi switch<br/>GEAR-001]
      S[Sodola 2.5G switch<br/>GEAR-004]
    end
    subgraph PU[UniFi panel unit, 1U]
      PUf[front keystones] == straight through ==> PUr[rear keystones]
    end
    subgraph PS[Sodola panel unit, 1U]
      PSf[front keystones] == straight through ==> PSr[rear keystones]
    end
    S -- fiber SFP+, direct --- U
    U --- PUf
    S --- PSf
    PUr --- NAD9[Minisforum NAD9<br/>PC tray keystone]
    PUr --- WALL[Wall runs: APs, cameras,<br/>external NAS]
    PSr --- MELE[3x MeLE<br/>PC tray keystones]
    PSr --- NUC[Intel NUC<br/>PC tray keystone]
    FW[Jetway firewall<br/>GEAR-013] -. uplink route TBD .- U
    K[KVM<br/>GEAR-008] --- KP[KVM rear panel]
    KP --- PCIO[PC HDMI / USB]
```

Rack zones: switches and KVM in the middle; PCs above and below, each near its own switch (LAY-004, LAY-005).

## Port assignment

| Device | Switch | Path | Status |
|---|---|---|---|
| 3× MeLE Quieter2 (GEAR-002) | Sodola | PC tray keystone → Sodola panel unit rear → front → switch | New |
| Intel NUC (GEAR-006) | Sodola | PC tray keystone → Sodola panel unit rear → front → switch | New |
| Minisforum NAD9 (GEAR-005) | UniFi | PC tray keystone → UniFi panel unit rear → front → switch | New |
| External NAS (outside the rack) | UniFi | Wall run → UniFi panel unit rear → front → switch | New |
| Access points, cameras (count TBD) | UniFi (PoE) | Wall run → UniFi panel unit rear → front → switch | New |
| Sodola ↔ UniFi | — | Fiber SFP+ directly between the switches, not through a panel | New |
| Jetway firewall (GEAR-013) | UniFi uplink | TBD (Q25) | TBD |

## Requirements

| ID | Requirement | Status | Source |
|---|---|---|---|
| NET-001 | PC network/display/USB I/O shall face the rear of the rack. | Baseline | SYS-002 |
| NET-002 | A rear keystone patch panel shall collect the rear Ethernet runs; a front keystone panel shall provide front Ethernet access. | REVISIT (replaced by NET-008..NET-010, [ADR 0005](../decisions/0005-one-patch-panel-per-switch.md)) | v0 |
| NET-003 | Mount features that press on a device (stops, screws) shall avoid port areas. v0 needed the outer 3–4 mm of the MeLE rear corners to be free of ports. | Baseline | v0 |
| NET-004 | Power and data cables should be routed on separate sides where practical. | New | |
| NET-005 | Each module should provide zip-tie points for strain relief. | Baseline | v0 |
| NET-006 | KVM access to every node is planned (GL.iNet GL-RM4PE). How it switches between nodes is TBD. | TBD | v0 |
| NET-007 | The rack shall have two switches: the UniFi USW-Pro-XG-8-PoE (GEAR-001) and the Sodola 9-port 2.5G (GEAR-004). The Sodola shall be a downlink of the UniFi over a fiber (SFP+) link run **directly between the switches**, not through a panel. The UniFi shall uplink to the firewall (GEAR-013). | New (fiber type TBD, Q19) | Owner, 2026-12-13 |
| NET-008 | Each switch shall have its own panel unit: a 1U tray with keystone jacks at both ends and a cable running straight through from each front keystone to its rear keystone. The front face shall carry switch connections only. | New | Owner, 2026-12-13 |
| NET-009 | Panel unit openings shall take standard keystones, both **Ethernet (RJ45)** and **fiber**. | New (fiber keystone type TBD, Q19) | Owner, 2026-12-13 |
| NET-010 | A PC's Ethernet shall reach its switch through that switch's panel unit (PC tray keystone → rear face), never by a direct PC-to-switch cable. PCs connect at the rear only. | New | Owner, 2026-12-13 |
| NET-011 | Each PC mount (tray) should have its own keystone jacks at the rear: one each for Ethernet, USB and HDMI. | New ("ideally") | Owner, 2026-12-13 |
| NET-012 | In-wall cable runs (access points, cameras, the external NAS) shall land on the rear face of the **UniFi** panel unit. | New | Owner, 2026-12-13 (Q17) |
| NET-013 | Cabling shall be neat and tidy, with cables going straight through the panel units (see [patch-panels PP-001..PP-004](../modules/patch-panels/requirements.md)). | New | Owner, 2026-12-13 |
| NET-014 | Node-to-switch assignment shall follow the port-assignment table above: MeLEs and NUC on the Sodola; NAD9, external NAS, APs and cameras on the UniFi. | New | Owner, 2026-12-13 (Q18) |
| NET-015 | The KVM shall have its own patch panel at the rear of the rack: a regular faceplate with keystone jacks (no tray). KVM cables land on it, and the PCs' HDMI/USB connect to it. | New | Owner, 2026-12-13 (Q21) |
| NET-016 | A firewall (Jetway fanless mini PC, GEAR-013) shall be added to the rack as the UniFi's uplink. | New (model, size and cable route TBD) | Owner, 2026-12-13 (Q20) |
