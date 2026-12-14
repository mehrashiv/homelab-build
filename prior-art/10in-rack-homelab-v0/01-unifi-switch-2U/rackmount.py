"""10-inch 2U rack mount for a 210.4 x 173.8 x 43.7 mm UniFi switch.
Printed flat (floor down). Split into left/right halves (mirror images) joined by M3 bolts through seam flanges.
Coords: X = width (0 = seam), Y = depth (0 = front face), Z = height (0 = panel bottom).
"""
import manifold3d as m3d
import numpy as np, trimesh

# --- Switch & rack ---
SW_W, SW_D, SW_H = 210.4, 173.8, 43.7
PANEL_W, PANEL_H, PANEL_T = 254.0, 88.1, 5.0       # 10" x 2U panel
HOLE_X = 236.525 / 2                               # rail hole spacing
HOLE_Z = [6.35 - 0.4, 82.55 - 0.4]                 # EIA holes, panel 0.4 above U edge
SLOT_D, SLOT_LEN = 5.5, 4.0                        # fits M5 or 10-32, +/-2 mm horizontal play

CLR = 0.5                                          # side clearance per side
FLOOR_Z0, FLOOR_T = 12.0, 4.0
FLOOR_TOP = FLOOR_Z0 + FLOOR_T                     # switch sits here (Z=16)
WIN_W, WIN_Z0, WIN_Z1 = 207.0, FLOOR_TOP, 62.0     # window narrower than switch -> front stop
WALL_T, WALL_H = 2.4, 20.0
IN_X = SW_W / 2 + CLR                              # 105.7
OUT_X = IN_X + WALL_T                              # 108.1 (tray 216.2 wide < ~222 between posts)
REAR_Y = PANEL_T + SW_D + 0.7                      # rear stop face
DEPTH = REAR_Y + 4.0
RIB_T = 4.0
BOLT_D = 3.4

def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def cyl_x(x0, x1, y, z, d):  # cylinder along X
    c = m3d.Manifold.cylinder(x1 - x0, d / 2, d / 2, 48)
    return c.rotate([0, 90, 0]).translate([x0, y, z])

def cyl_y(y0, y1, x, z, d):  # cylinder along Y
    c = m3d.Manifold.cylinder(y1 - y0, d / 2, d / 2, 48)
    return c.rotate([-90, 0, 0]).translate([x, y0, z])

L = -PANEL_W / 2
# Faceplate (left half)
part = box(L, 0, 0, PANEL_T, 0, PANEL_H)
part -= box(-WIN_W / 2, 0.1, -1, PANEL_T + 1, WIN_Z0, WIN_Z1)
for z in HOLE_Z:  # horizontal slots
    for dx in (-SLOT_LEN / 2, SLOT_LEN / 2):
        part -= cyl_y(-1, PANEL_T + 1, -HOLE_X + dx, z, SLOT_D)
    part -= box(-HOLE_X - SLOT_LEN / 2, -HOLE_X + SLOT_LEN / 2, -1, PANEL_T + 1, z - SLOT_D / 2, z + SLOT_D / 2)

# Floor (bridges between ribs when printed flat; vents run along X so bridges stay intact)
floor = box(-OUT_X, 0, 0, DEPTH, FLOOR_Z0, FLOOR_TOP)
RIBS = [(-OUT_X, -OUT_X + RIB_T), (-82, -78), (-56, -52), (-30, -26), (-RIB_T, 0)]
for (a0, a1), (b0, b1) in zip(RIBS[:-1], RIBS[1:]):      # vent slots in each bay
    for y in np.arange(35, 160, 12):
        floor -= box(a1 + 4, b0 - 4, y, y + 5, FLOOR_Z0 - 1, FLOOR_TOP + 1)
part += floor
for r0, r1 in RIBS:
    part += box(r0, r1, 0, DEPTH, 0, FLOOR_Z0)
# Side wall + rear corner stop
part += box(-OUT_X, -IN_X, 0, DEPTH, FLOOR_TOP, FLOOR_TOP + WALL_H)
part += box(-IN_X, -80, REAR_Y, DEPTH, FLOOR_TOP, FLOOR_TOP + 12)
# Faceplate-to-wall gusset (triangle in Y-Z behind faceplate, outer side)
g = m3d.CrossSection([[(0, 0), (45, 0), (0, PANEL_H - FLOOR_TOP - WALL_H)]]).extrude(WALL_T)  # in XY, extrude Z
g = g.rotate([90, 0, 90]).translate([-OUT_X, PANEL_T, FLOOR_TOP + WALL_H])
part += g
# Top seam flange behind faceplate (above window)
part += box(-RIB_T, 0, 0, PANEL_T + 14, WIN_Z1 + 2, PANEL_H)
# Bolt holes through seam flanges
for y in (25, 95, 165):
    part -= cyl_x(-RIB_T - 1, 1, y, 6.0, BOLT_D)
for z in (70.0, 81.0):
    part -= cyl_x(-RIB_T - 1, 1, PANEL_T + 8, z, BOLT_D)

def to_tm(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(np.array(mesh.vert_properties)[:, :3], np.array(mesh.tri_verts))

left = part
right = part.mirror([1, 0, 0])

# Print orientation: faceplate face-down on bed (Y -> up). Rotate so front face is at z=0.
def print_orient(m):
    # Printed flat: ribs + faceplate bottom edge on the bed, as assembled (Z up)
    b = m.bounding_box()
    return m.translate([-b[0], -b[1], -b[2]])

out = {}
for name, m in (("left", left), ("right", right)):
    pm = print_orient(m)
    tm = to_tm(pm)
    # ensure front face is on bed: front face (Y=0) should map to min Z
    tm.export(f"UniFi_10in_2U_mount_{name}.stl")
    out[name] = tm
    print(name, "extents", tm.extents.round(1), "watertight", tm.is_watertight, "vol cm3", round(tm.volume / 1000, 1))

full = to_tm(left + right)
full.export("assembled_preview.stl")
print("assembled extents", full.extents.round(1))
