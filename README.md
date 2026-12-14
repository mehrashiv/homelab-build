# 10" Homelab Rack: 3D-Printed Mounts

A compact 10-inch rack homelab (Kubernetes cluster, 10G/2.5G networking, storage) with **custom parametric
3D-printed mounts**, designed so anyone with a 250 mm-bed printer can reproduce it.

<!-- Hero photo goes here once built: docs/images/rack-front.jpg -->

## Highlights
- **Clean front, all I/O to the rear:** rear keystone panel feeds a front patch panel.
- **Parametric CAD in Python** (`manifold3d` + `trimesh`). Every STL is regenerated from source and checked automatically for watertightness, collisions and overhangs.
- **Support-free PETG prints:** 254 mm faceplates are split to fit a Prusa MK3 bed.
- **Requirements-driven:** every design traces to numbered requirements and recorded decisions (ADRs).

## Hardware
| Device | Role |
|---|---|
| 3× MeLE Quieter2 | Fanless Kubernetes nodes |
| UniFi USW-Pro-XG-8-PoE | 10G PoE switch |
| Sodola 9-port 2.5G | Secondary switch |
| Minisforum NAD9 | Storage / services |
| Intel NUC | Services |
| GL.iNet GL-RM4PE | KVM (planned) |

Full list: [bom/bom.csv](bom/bom.csv) · Rack: DeskPi RackMate TL1 (10U)

## Modules
| Module | Status |
|---|---|
| [UniFi switch](modules/unifi-switch/) | Requirements |
| [MeLE cluster](modules/mele-cluster/) | Requirements |
| [Power](modules/power/) | Requirements |
| [Cooling](modules/cooling/) | Requirements |
| [Sodola switch](modules/sodola-switch/) · [NAD9](modules/nad9/) · [NUC](modules/nuc/) · [Patch panels](modules/patch-panels/) · [KVM](modules/kvm/) | Not started |

## Repo map
| Path | Contents |
|---|---|
| [requirements/](requirements/) | What the build must do, with IDs |
| [decisions/](decisions/) | Why: architecture decision records |
| [modules/](modules/) | Per-mount design source, STLs, renders, assembly |
| [reference/](reference/) | Measurement photos and dimensions |
| [docs/](docs/) | Build guide and build log |
| [prior-art/](prior-art/) | First-iteration designs (superseded) |
| [PROGRESS.md](PROGRESS.md) | Current status and next steps |

## Build it yourself
See [docs/build-guide.md](docs/build-guide.md) (in progress).

## License
- **Designs, models, images and docs:** [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0). Share and remix them with attribution, under the same license.
- **Code:** [MIT](LICENSE-MIT).

See [LICENSE](LICENSE) for which applies to what.
